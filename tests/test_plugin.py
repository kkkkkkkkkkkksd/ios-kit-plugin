import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = {"docs", "test", "task", "improve"}
RUNTIME = ROOT / "hooks/codex-runtime.py"


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


class HookTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="ios-kit-test-")
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name) / "Project with spaces"
        self.project.mkdir()
        self.env = dict(os.environ, PLUGIN_DATA=str(Path(self.tmp.name) / "state"))
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        (self.project / ".ios-layout-kit.conf").write_text('RAW_STYLE_DIRS="Tokens"\n')
        (self.project / "View.swift").write_text("struct View {}\n")
        self.git("add", ".")
        self.git("commit", "-qm", "Initial fixture")
        self.hook("SessionStart")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.project), *args],
                              check=True, capture_output=True)

    def hook(self, event, turn="t1", **extra):
        payload = dict(hook_event_name=event, session_id="session-a", turn_id=turn,
                       cwd=str(self.project), **extra)
        proc = subprocess.run(["python3", str(RUNTIME)], input=json.dumps(payload),
                              text=True, capture_output=True, env=self.env)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def change(self, name="View.swift", source="let value = try! operation()\n"):
        file = self.project / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(source)
        return file

    def test_session_routes_to_current_skills(self):
        message = self.hook("SessionStart")["hookSpecificOutput"]["additionalContext"]
        self.assertEqual(set(re.findall(r"\$([a-z-]+)", message)), PUBLIC)

    def test_patch_multiple_files_and_spaces(self):
        self.change("My Screen.swift")
        self.change("Another.swift", "let colour = UIColor.red\n")
        output = self.hook("PostToolUse", tool_name="apply_patch", tool_input={"command":
            "*** Begin Patch\n*** Add File: My Screen.swift\n+...\n"
            "*** Add File: Another.swift\n+...\n*** End Patch"})
        self.assertEqual(output["decision"], "block")
        self.assertIn("force try", output["reason"])
        self.assertIn("raw colour", output["reason"])
        self.assertIn("My Screen.swift", output["reason"])

    def test_shell_changes_are_checked(self):
        self.change()
        output = self.hook("PostToolUse", tool_name="Bash", tool_input={"command": "some shell write"})
        self.assertEqual(output["decision"], "block")
        self.assertIn("E40", output["reason"])

    def test_mcp_local_write_is_checked(self):
        self.change()
        output = self.hook("PostToolUse", tool_name="mcp__fs__write", tool_input={})
        self.assertEqual(output["decision"], "block")

    def test_advisory_uses_structured_context(self):
        self.change(source='let name = Image("raw_asset")\n')
        output = self.hook("PostToolUse", tool_name="Bash", tool_input={})
        self.assertNotIn("decision", output)
        self.assertIn("C25", output["hookSpecificOutput"]["additionalContext"])

    def test_literal_contents_and_nested_comments_do_not_trigger_code_checks(self):
        samples = [
            'let text = "try! UIColor.red as! print() // /*"\n',
            'let text = #"try! \\" UIColor.red"#\n',
            'let text = """\ntry! operation()\n#if !DEBUG\nUIColor.red\n"""\n',
            '/* outer /* nested */ try! */\nlet text = "safe"\n',
            'let text = "escaped \\" try!"\n',
        ]
        for source in samples:
            with self.subTest(source=source):
                self.change(source=source)
                output = self.hook("PostToolUse", tool_name="Bash", tool_input={})
                self.assertNotIn("decision", output)

    def test_executable_interpolations_and_code_after_literals_are_checked(self):
        samples = [
            'let text = "value: \\(try! operation())"\n',
            'let text = #"value: \\#(try! operation())"#\n',
            'let text = "safe // comment"; let value = try! operation()\n',
            'let text = "\\(format("inner \\(try! operation())"))"\n',
        ]
        for source in samples:
            with self.subTest(source=source):
                self.change(source=source)
                output = self.hook("PostToolUse", tool_name="Bash", tool_input={})
                self.assertEqual(output["decision"], "block")
                self.assertIn("force try", output["reason"])

    def test_release_conditions_and_elseif_keep_real_violations(self):
        samples = [
            '#if !DEBUG\nlet value = try! operation()\n#endif\n',
            '#if DEBUG\nprint("debug")\n#elseif !DEBUG\nlet value = try! operation()\n#endif\n',
            '#if DEBUG\nprint("debug")\n#else\n#if !INTERNAL\nlet value = try! operation()\n#endif\n#endif\n',
            '#if DEBUG || INTERNAL\nprint("debug")\n#else\nlet value = try! operation()\n#endif\n',
        ]
        for source in samples:
            with self.subTest(source=source):
                self.change(source=source)
                output = self.hook("PostToolUse", tool_name="Bash", tool_input={})
                self.assertEqual(output["decision"], "block")
                self.assertIn("force try", output["reason"])

    def test_debug_only_branches_and_nested_else_are_excluded(self):
        self.change(source='#if DEBUG\n#if !INTERNAL\nlet value = try! operation()\n'
                           '#else\nprint("debug")\n#endif\n#else\nlet clean = 1\n#endif\n')
        self.assertNotIn("decision", self.hook("PostToolUse", tool_name="Bash", tool_input={}))

    def test_unknown_target_conditions_are_advisory_and_parent_state_is_restored(self):
        for expression in ('FEATURE_FLAG', 'canImport(SomeSDK)', 'DEBUG || FEATURE_FLAG'):
            with self.subTest(expression=expression):
                self.change(source=f'#if {expression}\nlet value = try! operation()\n'
                                   '#else\nlet other = source as! Other\n#endif\n')
                output = self.hook("PostToolUse", tool_name="Bash", tool_input={})
                self.assertNotIn("decision", output)
                self.assertIn("unresolved compilation branch", output["hookSpecificOutput"]["additionalContext"])
        self.change(source='#if FEATURE_FLAG\nlet clean = 1\n#endif\nlet value = try! operation()\n')
        output = self.hook("PostToolUse", tool_name="Bash", tool_input={})
        self.assertEqual(output["decision"], "block")
        self.assertIn("4:let value", output["reason"])

    def test_preexisting_dirty_file_does_not_mark_new_turn(self):
        self.change()
        self.hook("SessionStart")
        self.assertEqual(self.hook("PostToolUse", tool_name="Bash", tool_input={}), {})
        self.assertEqual(self.hook("Stop", last_assistant_message="No source edits"), {})
        self.change(source="let second = try! different()\n")
        self.assertEqual(self.hook("PostToolUse", tool_name="Bash", tool_input={})["decision"], "block")

    def test_report_is_turn_scoped_and_stop_cannot_loop(self):
        self.change(source="struct NewView {}\n")
        self.hook("PostToolUse", tool_name="Bash", tool_input={})
        self.assertEqual(self.hook("Stop", last_assistant_message="Done")["decision"], "block")
        self.assertEqual(self.hook("Stop", last_assistant_message="Layout checklist: incomplete\n"
                                  "Build not run because simulator unavailable"), {})
        self.change(source="struct NextView {}\n")
        self.hook("PostToolUse", turn="t2", tool_name="Bash", tool_input={})
        history = self.project / "transcript.jsonl"
        history.write_text('Layout checklist: verified\n')
        output = self.hook("Stop", turn="t2", transcript_path=str(history), last_assistant_message="Done")
        self.assertEqual(output["decision"], "block")
        self.assertEqual(self.hook("Stop", turn="t2", stop_hook_active=True, last_assistant_message="Done"), {})

    def test_read_only_and_skipped_files_do_not_require_report(self):
        self.change("Tests/Bad.swift")
        self.change("Generated/Bad.swift")
        self.assertEqual(self.hook("PostToolUse", tool_name="Bash", tool_input={}), {})
        self.assertEqual(self.hook("Stop", last_assistant_message="Done"), {})

    def test_non_ui_fix_can_report_code_review(self):
        self.change("Sources/Service.swift", source="struct Service {}\n")
        self.hook("PostToolUse", tool_name="Bash", tool_input={})
        self.assertIn("Code review:", self.hook("Stop", last_assistant_message="Done")["reason"])
        self.assertEqual(self.hook("Stop", last_assistant_message="Code review: verified"), {})

    def test_test_report_satisfies_current_turn_reminder(self):
        # Test targets may live outside the configured Tests skip path.
        for index, status in enumerate(("verified", "incomplete")):
            with self.subTest(status=status):
                turn = f"test-{index}"
                self.change("FeatureChecks/Case.swift", source=f"struct Case{index} {{}}\n")
                self.hook("PostToolUse", turn=turn, tool_name="Bash", tool_input={})
                self.assertEqual(self.hook("Stop", turn=turn, last_assistant_message="Done")["decision"], "block")
                self.assertEqual(self.hook("Stop", turn=turn, last_assistant_message=
                                          f"Test checklist: {status}\nFocused execution evidence"), {})

    def test_force_try_in_token_layer_still_blocks(self):
        self.change("Tokens/Palette.swift")
        self.assertEqual(self.hook("PostToolUse", tool_name="Bash", tool_input={})["decision"], "block")

    def test_raw_style_in_token_layer_is_exempt(self):
        self.change("Tokens/Palette.swift", "let colour = UIColor.red\n")
        self.assertEqual(self.hook("PostToolUse", tool_name="Bash", tool_input={}), {})

    def test_staged_changes_are_checked(self):
        self.change()
        self.git("add", "View.swift")
        self.assertEqual(self.hook("PostToolUse", tool_name="Bash", tool_input={})["decision"], "block")

    def test_staged_and_unstaged_line_numbers_use_working_tree(self):
        self.change(source="struct View {}\nlet value = try! operation()\n")
        self.git("add", "View.swift")
        self.change(source="// inserted\nlet clean = 0\nstruct View {}\nlet value = try! operation()\n")
        output = self.hook("PostToolUse", tool_name="Bash", tool_input={})
        self.assertEqual(output["decision"], "block")
        self.assertIn("4:let value", output["reason"])

    def test_parent_build_folder_does_not_exempt_checkout(self):
        project = Path(self.tmp.name) / "build" / "Checkout"
        project.mkdir(parents=True)
        (project / "View.swift").write_text("let value = try! operation()\n")
        output = subprocess.run(["python3", str(RUNTIME), "check", "--project", str(project),
                                 "--file", "View.swift"], text=True, capture_output=True)
        self.assertEqual(output.returncode, 2, output.stderr)
        self.assertIn("force try", output.stdout)

    def test_subdirectory_cwd_resolves_shared_project_config(self):
        file = self.change("Screens/View.swift", "let colour = UIColor.red\n")
        payload = dict(hook_event_name="PostToolUse", session_id="session-a", turn_id="t1",
                       cwd=str(file.parent), tool_name="apply_patch",
                       tool_input={"command": "*** Update File: View.swift\n"})
        output = subprocess.run(["python3", str(RUNTIME)], input=json.dumps(payload),
                                text=True, capture_output=True, env=self.env)
        self.assertEqual(output.returncode, 0, output.stderr)
        self.assertIn("raw colour", json.loads(output.stdout)["reason"])

    def test_legacy_force_try_does_not_block_clean_added_line(self):
        self.change()
        self.git("add", "View.swift")
        self.git("commit", "-qm", "Legacy issue")
        self.hook("SessionStart")
        with (self.project / "View.swift").open("a") as file:
            file.write("let clean = 1\n")
        output = self.hook("PostToolUse", tool_name="Bash", tool_input={})
        self.assertNotIn("decision", output)

    def test_branch_scan_uses_merge_base_on_clean_and_dirty_trees(self):
        self.git("branch", "integration")
        self.change()
        self.git("add", "View.swift")
        self.git("commit", "-qm", "Feature change")
        command = ["python3", str(RUNTIME), "check", "--project", str(self.project)]
        self.assertEqual(subprocess.run(command, capture_output=True).returncode, 0)
        branch = subprocess.run(command + ["--base", "integration"], capture_output=True, text=True)
        self.assertEqual(branch.returncode, 2, branch.stderr)
        self.assertIn("force try", branch.stdout)
        self.change(source="struct View {}\n")
        self.change("New File.swift", "let colour = UIColor.red\n")
        branch = subprocess.run(command + ["--base", "integration"], capture_output=True, text=True)
        self.assertEqual(branch.returncode, 2, branch.stderr)
        self.assertNotIn("force try", branch.stdout)
        self.assertIn("New File.swift", branch.stdout)
        invalid = subprocess.run(command + ["--base", "missing"], capture_output=True, text=True)
        self.assertNotEqual(invalid.returncode, 0)
        self.assertIn("Cannot determine merge base", invalid.stderr)

    def test_manual_scan_has_no_hook_state(self):
        self.change()
        env = dict(os.environ)
        env.pop("PLUGIN_DATA", None)
        output = subprocess.run(["python3", str(RUNTIME), "check", "--project", str(self.project)],
                                text=True, capture_output=True, env=env)
        self.assertEqual(output.returncode, 2, output.stderr)
        self.assertIn("force try", output.stdout)
        self.assertFalse((self.project / ".agents").exists())
        self.assertFalse((self.project / ".claude").exists())

    def test_non_git_patch_and_legacy_config(self):
        project = Path(self.tmp.name) / "Non Git"
        (project / ".claude").mkdir(parents=True)
        (project / ".claude/ios-layout-kit.conf").write_text('RAW_STYLE_DIRS="Tokens"\n')
        (project / "View.swift").write_text("let colour = UIColor.red\n")
        payload = dict(hook_event_name="PostToolUse", session_id="other", turn_id="t1",
                       cwd=str(project), tool_name="apply_patch",
                       tool_input={"command": "*** Add File: View.swift\n"})
        output = subprocess.run(["python3", str(RUNTIME)], input=json.dumps(payload), text=True,
                                capture_output=True, env=self.env)
        self.assertEqual(output.returncode, 0, output.stderr)
        self.assertIn("raw colour", json.loads(output.stdout)["reason"])

    def test_claude_guard_still_marks_and_blocks(self):
        file = self.change()
        env = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.project), CLAUDE_PLUGIN_ROOT=str(ROOT))
        output = subprocess.run(["bash", str(ROOT / "hooks/style-guard.sh")],
                                input=json.dumps({"session_id": "legacy", "tool_input": {"file_path": str(file)}}),
                                text=True, capture_output=True, env=env)
        self.assertEqual(output.returncode, 2, output.stderr)
        self.assertTrue((self.project / ".claude/.layout-touched-legacy").exists())

    def test_claude_test_reports_clear_reminder(self):
        marker = self.project / ".claude/.layout-touched-test-work"
        marker.parent.mkdir(exist_ok=True)
        transcript = Path(self.tmp.name) / "test-transcript.jsonl"
        env = dict(self.env, CLAUDE_PROJECT_DIR=str(self.project), CLAUDE_PLUGIN_ROOT=str(ROOT))
        payload = {"session_id": "test-work", "transcript_path": str(transcript)}
        for status in ("verified", "incomplete"):
            with self.subTest(status=status):
                marker.touch()
                transcript.write_text(json.dumps({"content": f"Test checklist: {status}"}) + "\n")
                result = subprocess.run(["bash", str(ROOT / "hooks/checklist-gate.sh")],
                                        input=json.dumps(payload), text=True, capture_output=True, env=env)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertFalse(marker.exists())


class PackageTests(unittest.TestCase):
    def test_public_skills_and_reachable_references(self):
        skills = ROOT / "skills"
        entries = {skills / name / "SKILL.md" for name in PUBLIC}
        self.assertEqual(set(skills.rglob("SKILL.md")), entries)
        for entry in entries:
            metadata = entry.read_text().split("---", 2)[1]
            self.assertIn(f"name: {entry.parent.name}\n", metadata)
            self.assertTrue(metadata.partition("description:")[2].strip(" >\n"))
            self.assertTrue((entry.parent / "agents/openai.yaml").is_file())
            pending, visited = [entry], set()
            while pending:
                current = pending.pop()
                if current in visited:
                    continue
                visited.add(current)
                for link in re.findall(r"\]\(([^)#]+)", current.read_text()):
                    if "://" in link:
                        continue
                    target = (current.parent / link).resolve()
                    if entry.parent in target.parents and target.suffix == ".md":
                        pending.append(target)
            self.assertFalse(set(entry.parent.rglob("*.md")) - visited)


    def test_git_marketplace_resolves_plugin_manifest(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        self.assertEqual(catalog["name"], "ios-kit-git")
        entry = next(plugin for plugin in catalog["plugins"] if plugin["name"] == "ios-layout-kit")
        self.assertEqual(entry["source"]["source"], "local")
        plugin_root = (ROOT / entry["source"]["path"]).resolve()
        self.assertEqual(plugin_root, ROOT)
        manifest = json.loads((plugin_root / "plugin.json").read_text())
        self.assertEqual(manifest["name"], entry["name"])

    def test_readme_links_each_skill_and_supporting_docs(self):
        readme = (ROOT / "README.md").read_text()
        for entry in (ROOT / "skills").glob("*/SKILL.md"):
            self.assertIn(f"({entry.relative_to(ROOT)})", readme)
        for page in [ROOT / "README.md", *(ROOT / "docs").glob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                if "://" not in link:
                    self.assertTrue((page.parent / link.split("#")[0]).exists(), (page, link))

    def test_manifests_and_links_resolve(self):
        version = json.loads((ROOT / "plugin.json").read_text())["version"]
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        for manifest in ("plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json"):
            self.assertEqual(json.loads((ROOT / manifest).read_text())["version"], version)
        for directory in ("skills", "rules", "agents", "checklists"):
            for file in (ROOT / directory).rglob("*.md"):
                self.assertNotIn("${CLAUDE_PLUGIN_ROOT}", file.read_text())
                for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                    if "://" not in link:
                        self.assertTrue((file.parent / link.split("#")[0]).exists(), (file, link))
        config = json.loads((ROOT / "hooks/codex-hooks.json").read_text())
        self.assertEqual(set(config["hooks"]), {"SessionStart", "PostToolUse", "Stop"})

    def test_installer_preserves_catalog_and_is_repeatable(self):
        installer = module("installer", ROOT / "scripts/install-local.py")
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            catalog = home / ".agents/plugins/marketplace.json"
            catalog.parent.mkdir(parents=True)
            existing = {"name": "my-local", "plugins": [{"name": "other", "source": {"path": "./other"}}]}
            catalog.write_text(json.dumps(existing))
            installer.install(home)
            installer.install(home)
            data = json.loads(catalog.read_text())
            self.assertEqual(data["name"], "my-local")
            self.assertEqual(data["plugins"][0], existing["plugins"][0])
            self.assertEqual(len(data["plugins"]), 2)
            source = home / data["plugins"][1]["source"]["path"]
            self.assertTrue((source / ".codex-plugin/plugin.json").exists())
            for resource in ("skills/improve/SKILL.md", "skills/improve/agents/openai.yaml",
                             "checklists/improve-plugin.md"):
                self.assertEqual((source / resource).read_bytes(), (ROOT / resource).read_bytes())
            performance = Path("skills/test/references/performance/workflow.md")
            self.assertEqual((source / performance).read_bytes(), (ROOT / performance).read_bytes())
            self.assertTrue(catalog.with_suffix(".json.bak").exists())

    def test_zip_contains_all_resources_and_executable_guard(self):
        packager = module("packager", ROOT / "scripts/package.py")
        with tempfile.TemporaryDirectory() as directory:
            path = packager.build(Path(directory) / "plugin.zip")
            with zipfile.ZipFile(path) as archive:
                self.assertIsNone(archive.testzip())
                names = set(archive.namelist())
                for resource in ("plugin.json", ".codex-plugin/plugin.json", "rules/runtime.md",
                                 "agents/ui-layout.md", "hooks/codex-runtime.py",
                                 "checklists/improve-plugin.md", "checklists/create-performance-test.md",
                                 "checklists/update-test.md",
                                 "rules/testing.md", "rules/testing-examples.md", "docs/development.md",
                                 "templates/TESTING.template.md", "rules/project-documentation.md",
                                 "scripts/validate-project-docs.py",
                                 "checklists/testing-core.md", "checklists/create-unit-test.md",
                                 "checklists/create-ui-test.md", "checklists/create-snapshot-test.md"):
                    self.assertIn("ios-layout-kit/" + resource, names)
                resources = {"ios-layout-kit/" + str(file.relative_to(ROOT))
                             for file in (ROOT / "skills").rglob("*")
                             if file.suffix in {".md", ".yaml", ".py"}}
                self.assertTrue(resources <= names, resources - names)
                self.assertTrue(archive.getinfo("ios-layout-kit/hooks/style-guard.sh").external_attr >> 16 & 0o111)
                self.assertFalse(any("__pycache__" in name or "/tests/" in name for name in names))
                for name in names:
                    if not name.endswith("/"):
                        relative = Path(name).relative_to("ios-layout-kit")
                        self.assertEqual(archive.read(name), (ROOT / relative).read_bytes(), name)

    def test_upgrade_retires_layout_entries_and_preserves_user_notes(self):
        installer = module("installer_review_upgrade", ROOT / "scripts/install-local.py")
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            skills = home / ".codex/plugins/ios-layout-kit/skills"
            previous_review = "previous-review"
            installer.RETIRED_REVIEW_NAME_SHA256 = hashlib.sha256(previous_review.encode()).hexdigest()
            retired = [skills / name for name in ("check-layout", "ui-layout", previous_review)]
            for old in retired:
                (old / "agents").mkdir(parents=True)
                (old / "SKILL.md").write_text("Previous entry")
                (old / "agents/openai.yaml").write_text("interface: {}")
                (old / "notes.md").write_text("Keep")
            installer.install(home)
            installer.install(home)
            for old in retired:
                with self.subTest(skill=old.name):
                    self.assertFalse((old / "SKILL.md").exists())
                    self.assertFalse((old / "agents/openai.yaml").exists())
                    self.assertEqual((old / "notes.md").read_text(), "Keep")
            self.assertTrue((skills / "task/references/review.md").is_file())

    def test_upgrade_from_003_retires_only_distributed_files(self):
        installer = module("installer_004", ROOT / "scripts/install-local.py")
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            skills = home / ".codex/plugins/ios-layout-kit/skills"
            previous = ("create-docs", "update-docs", "create-screen", "update-screen",
                        "bug-fix", "add-component", "mentor", "code-review", "create-test", "update-test")
            for name in previous:
                old = skills / name
                (old / "agents").mkdir(parents=True)
                (old / "SKILL.md").write_text("Old skill")
                (old / "agents/openai.yaml").write_text("interface: {}")
                (old / "notes.md").write_text("Keep")
            retired = ["create-screen/intake.md", "mentor/references/teaching-methods.md",
                       "create-test/references/unit.md", "create-test/references/performance/workflow.md"]
            note = skills / "create-test/references/performance/local.md"
            for file in [*(skills / path for path in retired), note]:
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text("Original")
            installer.install(home)
            installer.install(home)
            self.assertEqual({f.parent.name for f in skills.rglob("SKILL.md")}, PUBLIC)
            self.assertEqual(note.read_text(), "Original")
            for path in retired:
                self.assertFalse((skills / path).exists())
            for name in previous:
                self.assertFalse((skills / name / "agents/openai.yaml").exists())
                self.assertEqual((skills / name / "notes.md").read_text(), "Keep")

    def test_upgrade_leaves_linked_reference_directory_untouched(self):
        installer = module("installer_linked", ROOT / "scripts/install-local.py")
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            old = home / ".codex/plugins/ios-layout-kit/skills/create-test"
            old.mkdir(parents=True)
            external = home / "personal"
            (external / "performance").mkdir(parents=True)
            note = external / "performance/workflow.md"
            note.write_text("Personal")
            (old / "references").symlink_to(external, target_is_directory=True)
            installer.install(home)
            self.assertEqual(note.read_text(), "Personal")

    def test_upgrade_removes_retired_profile_and_preserves_local_files(self):
        installer = module("installer_upgrade", ROOT / "scripts/install-local.py")
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            rules = home / ".codex/plugins/ios-layout-kit/rules"
            rules.mkdir(parents=True)
            retired = rules / "retired-example.md"
            installer.RETIRED_PROFILE_NAME_SHA256 = hashlib.sha256(retired.name.encode()).hexdigest()
            retired.write_text("Old distributed profile")
            local = rules / "local-notes.md"
            local.write_text("Personal notes")
            installer.install(home)
            self.assertFalse(retired.exists())
            self.assertEqual(local.read_text(), "Personal notes")
            self.assertTrue((rules / "conventions.md").exists())

    def test_upgrade_replaces_test_entrypoints_and_preserves_local_support(self):
        installer = module("installer_test_upgrade", ROOT / "scripts/install-local.py")
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            skills = home / ".codex/plugins/ios-layout-kit/skills"
            families = ("unit", "ui", "snapshot", "performance")
            for family in families:
                old = skills / f"create-{family}-test"
                (old / "agents").mkdir(parents=True)
                (old / "SKILL.md").write_text("Retired distributed skill")
                (old / "agents/openai.yaml").write_text("interface: {}")
                (old / "local-notes.md").write_text("Keep my project notes")
            old_references = skills / "create-performance-test/references"
            old_references.mkdir()
            documents = ("measurement.md", "evidence.md", "resources.md")
            for document in documents:
                (old_references / document).write_text("Previous distributed guide")
            (old_references / "local-notes.md").write_text("Keep my measurement notes")
            installer.install(home)
            installer.install(home)
            for family in families:
                old = skills / f"create-{family}-test"
                self.assertFalse((old / "SKILL.md").exists())
                self.assertFalse((old / "agents/openai.yaml").exists())
                self.assertEqual((old / "local-notes.md").read_text(), "Keep my project notes")
            for family in ("unit", "ui", "snapshot"):
                self.assertTrue((skills / "test" / "references" / f"{family}.md").exists())
            performance = skills / "test/references/performance"
            for document in documents:
                self.assertFalse((old_references / document).exists())
                self.assertTrue((performance / document).exists())
            self.assertTrue((performance / "workflow.md").exists())
            self.assertEqual((old_references / "local-notes.md").read_text(), "Keep my measurement notes")
            self.assertTrue((skills / "test/SKILL.md").exists())
            self.assertTrue((skills / "test/references/adaptation.md").exists())


if __name__ == "__main__":
    unittest.main()
