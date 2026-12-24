"""Non-blocking Codex startup notification. Never install or run release content."""

import fcntl
import http.client
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
REPO = "kkkkkkkkkkkksd/ios-kit-plugin"
DAY = 24 * 60 * 60
MAX_BYTES = 256 * 1024


def version(value):
    if isinstance(value, str) and re.fullmatch(r"(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}", value):
        return tuple(map(int, value.split(".")))
    return ()


def latest_release():
    connection = http.client.HTTPSConnection("api.github.com", timeout=7)
    try:
        connection.request("GET", f"/repos/{REPO}/releases/latest",
                           headers={"User-Agent": "ios-layout-kit", "Accept": "application/vnd.github+json"})
        response = connection.getresponse()
        if response.status == 200:
            raw = response.read(MAX_BYTES + 1)
            if len(raw) <= MAX_BYTES:
                return json.loads(raw)
    finally:
        connection.close()


def highlights(body):
    """Show at most two short plain-text notes. Never put remote prose in model context."""
    if not isinstance(body, str):
        return []
    notes = []
    for line in body.splitlines():
        if line.startswith("## ") and line.strip() != "## Что нового":
            break
        if not line.startswith(("- ", "* ")):
            continue
        text = line[2:].replace("`", "").replace("**", "").strip()
        if not text or not text.isprintable() or re.search(r"https?://|[<>\[\]]", text, re.I):
            continue
        notes.append("• " + (text[:117].rstrip() + "…" if len(text) > 120 else text))
        if len(notes) == 2:
            break
    return notes


def save(path, state):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as tmp:
        json.dump(state, tmp)
    os.replace(tmp.name, path)


def check(directory, installed):
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "release-check.json"
    # Concurrent projects share one check. The OS releases the lock even on timeout.
    with (directory / "release-check.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            state = json.loads(path.read_text())
        except (FileNotFoundError, ValueError):
            state = {}
        if not isinstance(state, dict):
            state = {}
        now = int(time.time())
        last = state.get("checked")
        if type(last) is int and 0 <= now - last < DAY:
            return {}
        notified = state.get("notified")
        if not isinstance(notified, list):
            notified = []
        state = {"checked": now, "notified": [v for v in notified if version(v)]}
        save(path, state)  # Bound retries even when offline or rate limited.
        release = latest_release()
        if not isinstance(release, dict) or release.get("draft") is not False or release.get("prerelease") is not False:
            return {}
        tag = release.get("tag_name")
        if not isinstance(tag, str) or not tag.startswith("v"):
            return {}
        target = tag[1:]
        if version(target) <= version(installed) or target in state["notified"]:
            return {}
        lines = [f"iOS Layout Kit — доступно обновление {installed} → {target}"]
        lines.extend(highlights(release.get("body")))
        lines.append(f"https://github.com/{REPO}/releases/tag/{tag}")
        lines.append("Чтобы обновиться, напишите «обнови плагин iOS Layout Kit».")
        state["notified"].append(target)
        save(path, state)
        return {
            "systemMessage": "\n".join(lines),
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": (
                    f"iOS Layout Kit {target} is available. The notice is informational. "
                    "Only if the user requests installation, follow the installed ios-layout-kit:improve "
                    "release procedure for their existing marketplace."
                ),
            },
        }


def startup(payload):
    data = os.environ.get("PLUGIN_DATA")
    if (not data or not Path(data).is_absolute() or os.environ.get("IOS_LAYOUT_KIT_CHECK_UPDATES") == "0"
            or not isinstance(payload, dict) or payload.get("hook_event_name") != "SessionStart"
            or payload.get("source") != "startup"):
        return {}
    manifest = json.loads((ROOT / "plugin.json").read_text())
    installed = manifest.get("version") if isinstance(manifest, dict) else None
    if not version(installed):
        return {}
    return check(Path(data), installed)


def run(payload):
    try:
        return startup(payload)
    except (OSError, ValueError, http.client.HTTPException, RecursionError):
        return {}


if __name__ == "__main__":
    try:
        output = run(json.load(sys.stdin))
    except (ValueError, RecursionError):
        output = {}
    print(json.dumps(output, ensure_ascii=False))
