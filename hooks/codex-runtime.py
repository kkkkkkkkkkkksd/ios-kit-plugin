#!/usr/bin/env python3
"""Codex hook adapter and explicit local scan. Uses only the Python standard library."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

PLUGIN = Path(__file__).resolve().parent.parent
REPORT = re.compile(r"^\s*(?:[-*]\s+)?(?:\*\*)?(?:(?:Layout|Test) checklist|Code review):\s*(verified|incomplete)\b", re.M | re.I)


def git(project, *args):
    result = subprocess.run(["git", "-C", str(project), *args], capture_output=True)
    if result.returncode:
        raise RuntimeError(result.stderr.decode(errors="replace").strip() or "Git query failed")
    return result.stdout


def project_root(cwd):
    cwd = Path(cwd).resolve()
    try:
        return Path(os.fsdecode(git(cwd, "rev-parse", "--show-toplevel")).strip()), True
    except RuntimeError:
        return cwd, False


def swift_files(project, base=None):
    """NUL-delimited paths handle spaces, tabs, non-ASCII names and Git quoting."""
    paths = set()
    diff = ("diff", "--name-only", "-z", "--diff-filter=ACMR")
    comparisons = [(*diff, base)] if base else [diff, (*diff, "--cached")]
    for args in [*comparisons, ("ls-files", "--others", "--exclude-standard", "-z")]:
        paths.update(os.fsdecode(p) for p in git(project, *args).split(b"\0") if p)
    return {str((project / p).resolve()) for p in paths
            if p.endswith(".swift") and (project / p).is_file()}


def digest(file):
    return hashlib.sha256(Path(file).read_bytes()).hexdigest()


def snapshot(project, versioned):
    return {f: digest(f) for f in swift_files(project)} if versioned else {}


def explicit_files(payload, project):
    inputs = payload.get("tool_input") or {}
    if not isinstance(inputs, dict):
        inputs = {"command": inputs} if isinstance(inputs, str) else {}
    paths = []
    for key in ("file_path", "path"):
        if isinstance(inputs.get(key), str):
            paths.append(inputs[key])
    command = inputs.get("command", "")
    if payload.get("tool_name") == "apply_patch" and isinstance(command, str):
        paths += re.findall(r"^\*\*\* (?:Add File|Update File|Move to): (.+)$", command, re.M)
    cwd = Path(payload.get("cwd") or project)
    workdir = inputs.get("workdir")
    if isinstance(workdir, str):
        cwd = cwd / workdir
    result = set()
    for p in paths:
        file = (cwd / p).resolve()
        # This adapter only inspects this checkout; a remote path needs its remote shell.
        try:
            file.relative_to(project)
        except ValueError:
            continue
        if file.suffix == ".swift" and file.is_file():
            result.add(str(file))
    return result


def scan(project, files, base="HEAD"):
    env = dict(os.environ, IOS_LAYOUT_KIT_PROJECT_DIR=str(project),
               IOS_LAYOUT_KIT_SKIP_MARKER="1", IOS_LAYOUT_KIT_DIFF_BASE=base, PLUGIN_ROOT=str(PLUGIN))
    hard, soft, inspected = [], [], []
    for file in sorted(files):
        with tempfile.TemporaryDirectory(prefix="ios-layout-scan-") as folder:
            receipt = Path(folder) / "inspected"
            result = subprocess.run(["bash", str(PLUGIN / "hooks/style-guard.sh")],
                                    input=json.dumps({"tool_input": {"file_path": file}}),
                                    text=True, capture_output=True, cwd=str(project),
                                    env=dict(env, IOS_LAYOUT_KIT_INSPECTED_FILE=str(receipt)))
            if receipt.exists():
                inspected.append(file)
        if result.returncode == 2:
            hard.append(result.stderr.strip())
        elif result.returncode:
            raise RuntimeError(result.stderr.strip() or "Style guard failed")
        if result.stdout.strip():
            soft.append(result.stdout.strip())
    return hard, soft, inspected


def emit(event, context="", block=""):
    result = {}
    if context:
        result["hookSpecificOutput"] = {"hookEventName": event, "additionalContext": context}
    if block:
        result.update(decision="block", reason=block)
    print(json.dumps(result, ensure_ascii=False))


def state_path(project, payload):
    # Host-provided writable data keeps local state out of installed package files.
    base = Path(os.environ.get("PLUGIN_DATA") or project / ".agents/ios-layout-kit")
    key = hashlib.sha256((str(project) + "\0" + str(payload.get("session_id", "unknown"))
                          + "\0" + str(payload.get("agent_id", "main"))).encode()).hexdigest()
    base.mkdir(parents=True, exist_ok=True)
    return base / (key + ".json")


def save(path, data):
    # Replace atomically; hook callbacks for one session run synchronously.
    with tempfile.NamedTemporaryFile(mode="w", dir=str(path.parent), delete=False) as tmp:
        json.dump(data, tmp)
        name = tmp.name
    os.replace(name, path)


def run_hook(payload):
    event = payload.get("hook_event_name")
    project, versioned = project_root(payload.get("cwd") or os.getcwd())
    path = state_path(project, payload)
    try:
        state = json.loads(path.read_text())
    except FileNotFoundError:
        state = {"files": {}, "pending": []}
    turn = str(payload.get("turn_id") or "current")

    if event == "SessionStart":
        # Resuming/compacting must not discard an outstanding checklist reminder.
        state["files"] = snapshot(project, versioned)
        save(path, state)
        emit(event, "iOS Layout Kit local hooks are running. For production UI changes, use "
             "create-screen, update-screen, add-component or bug-fix as appropriate. Finish with "
             "code-review. Report Layout checklist: verified or incomplete. "
             "For test work, follow create-test or update-test with the user's family scope; "
             "report Test checklist: verified or incomplete for actual review/execution. "
             "No-tests update is a no-op; missing diff coverage needs a creation question. "
             "Mixed tasks keep both reports. Include evidence and unrun applicable gates; "
             "hooks do not verify test quality or baseline review.")
        return

    if event == "PostToolUse":
        current = snapshot(project, versioned)
        files = {f for f, h in current.items() if state["files"].get(f) != h}
        # Explicit file inputs cover non-Git projects and edits to a previously scanned file.
        files.update(f for f in explicit_files(payload, project)
                     if state["files"].get(f) != digest(f))
        hard, soft, inspected = scan(project, files)
        current.update({f: digest(f) for f in files})
        state["files"] = current
        if inspected and turn not in state["pending"]:
            state["pending"].append(turn)
        save(path, state)
        emit(event, "\n\n".join(soft), "\n\n".join(hard))
        return

    if event == "Stop":
        if turn not in state["pending"]:
            emit(event)
            return
        # Only the current assistant response counts; old transcript/tool/user text does not.
        if REPORT.search(payload.get("last_assistant_message") or ""):
            state["pending"].remove(turn)
            save(path, state)
            emit(event)
        elif payload.get("stop_hook_active"):
            state["pending"].remove(turn)
            save(path, state)
            emit(event)  # At most one continuation; never trap the conversation in a loop.
        else:
            emit(event, block="Swift source changed in this turn. Use code-review and the "
                 "layout checklists for production UI, or testing-core and the relevant "
                 "test-family checklist for test work. Report Layout checklist: verified or "
                 "incomplete, Code review: verified/incomplete for non-UI fixes, or the Test checklist status; "
                 "mixed tasks keep both. Include evidence and unrun applicable gates. "
                 "A skipped check must not be reported as passed.")
        return
    emit(event)


def main():
    if len(sys.argv) > 1:
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("mode", choices=["check"])
        parser.add_argument("--project", required=True)
        parser.add_argument("--file", action="append", default=[])
        parser.add_argument("--base", help="Review the current tree against its merge base with this local ref")
        args = parser.parse_args()
        project, versioned = project_root(args.project)
        base = None
        if args.base is not None:
            if not versioned:
                parser.error("--base requires a Git checkout")
            try:
                target = git(project, "rev-parse", "--verify", "--end-of-options",
                             args.base + "^{commit}").decode().strip()
                base = git(project, "merge-base", "HEAD", target).decode().strip()
            except RuntimeError as error:
                parser.error(f"Cannot determine merge base for {args.base!r}: {error}")
        files = {str((Path(args.project) / f).resolve()) for f in args.file}
        if not files:
            if not versioned:
                parser.error("Without Git, provide --file for each changed Swift file")
            files = swift_files(project, base)
        hard, soft, _ = scan(project, files, base or "HEAD")
        print("\n\n".join(hard + soft) or "iOS Layout Kit: mechanical scan clean")
        return 2 if hard else 0
    try:
        run_hook(json.load(sys.stdin))
        return 0
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print("ios-layout-kit hook failed: " + str(error) +
              "; run code-review manually.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
