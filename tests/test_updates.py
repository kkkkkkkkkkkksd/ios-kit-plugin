"""Exercise the standalone startup hook without network or a real Codex profile."""

import fcntl
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "hooks/check-updates.py"
SPEC = importlib.util.spec_from_file_location("updates", SCRIPT)
updates = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(updates)
START = {"hook_event_name": "SessionStart", "source": "startup"}


def release(tag="v0.0.10", **fields):
    return dict({"tag_name": tag, "draft": False, "prerelease": False}, **fields)


class UpdateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="kit updates ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.data = self.root / "shared state"
        (self.root / "plugin.json").write_text(json.dumps({"version": "0.0.9"}))
        for context in (patch.object(updates, "ROOT", self.root),
                        patch.dict(os.environ, {"PLUGIN_DATA": str(self.data),
                                               "IOS_LAYOUT_KIT_CHECK_UPDATES": "1"})):
            context.start()
            self.addCleanup(context.stop)
        connection = patch.object(updates.http.client, "HTTPSConnection")
        self.connect = connection.start()
        self.addCleanup(connection.stop)
        self.response = self.connect.return_value.getresponse.return_value
        self.response.status = 200
        self.response.read.return_value = json.dumps(release()).encode()

    def run_at(self, day=0):
        with patch.object(updates.time, "time", return_value=1000000 + day * 86400):
            return updates.run(START)

    def test_notice_only_for_newer_numeric_release_and_static_context(self):
        body = "## Что нового\n- Яркая тема\n- Новый экран\n- Лишний пункт\n## Как обновиться\n- Команда"
        self.response.read.return_value = json.dumps(release(body=body)).encode()
        result = self.run_at()
        message = result["systemMessage"]
        self.assertIn("0.0.9 → 0.0.10", message)
        self.assertIn("Яркая тема", message)
        self.assertIn("Новый экран", message)
        self.assertNotIn("Лишний пункт", message)
        self.assertIn("обнови плагин", message)
        self.assertIn("/releases/tag/v0.0.10", message)
        self.assertNotIn("Яркая тема", result["hookSpecificOutput"]["additionalContext"])
        self.assertEqual(set(result), {"systemMessage", "hookSpecificOutput"})
        self.connect.assert_called_once_with("api.github.com", timeout=7)
        self.connect.return_value.request.assert_called_once_with(
            "GET", "/repos/kkkkkkkkkkkksd/ios-kit-plugin/releases/latest",
            headers={"User-Agent": "ios-layout-kit", "Accept": "application/vnd.github+json"})
        self.assertEqual(json.loads((self.data / "release-check.json").read_text()),
                         {"checked": 1000000, "notified": ["0.0.10"]})

    def test_daily_check_and_one_notice_per_release_across_sessions(self):
        self.assertIn("systemMessage", self.run_at())
        self.assertEqual(self.run_at(0.99), {})
        self.assertEqual(self.connect.call_count, 1)
        self.assertEqual(self.run_at(1), {})
        self.assertEqual(self.connect.call_count, 2)
        self.response.read.return_value = json.dumps(release("v0.1.0")).encode()
        self.assertIn("0.1.0", self.run_at(2)["systemMessage"])
        self.response.read.return_value = json.dumps(release()).encode()
        self.assertEqual(self.run_at(3), {})

    def test_invalid_or_unpublished_release_is_silent(self):
        cases = [release("v0.0.9"), release("v0.0.8"), release("v1.0.0-rc.1"),
                 release(prerelease=True), release(draft=True), release("v1.0.0\ncommand"),
                 release("1.0.0"), release("v1.0"), release("v01.0.0"), release(None),
                 {"tag_name": "v1.0.0"}, [], None]
        for day, value in enumerate(cases):
            with self.subTest(value=value):
                self.response.read.return_value = json.dumps(value).encode()
                self.assertEqual(self.run_at(day), {})

    def test_no_project_fallback_or_unrelated_requests(self):
        for source in ("resume", "compact", "clear", None):
            self.assertEqual(updates.run(dict(START, source=source)), {})
        self.assertEqual(updates.run(dict(START, hook_event_name="Stop")), {})
        for env in [{"IOS_LAYOUT_KIT_CHECK_UPDATES": "0"}, {"PLUGIN_DATA": ""},
                    {"PLUGIN_DATA": "relative"}]:
            with patch.dict(os.environ, env):
                self.assertEqual(self.run_at(), {})
        self.connect.assert_not_called()
        self.assertFalse(self.data.exists())

    def test_recover_corrupt_state_and_clock_rollback(self):
        self.data.mkdir()
        state = self.data / "release-check.json"
        state.write_text("{bad")
        self.assertIn("systemMessage", self.run_at(2))
        self.assertEqual(self.run_at(0), {})
        self.assertEqual(self.connect.call_count, 2)

    def test_bad_release_content_does_not_inject_context_or_urls(self):
        body = "- https://invalid.example\n- \x1b[31mred\n- " + ("д" * 1000)
        self.response.read.return_value = json.dumps(release(body=body)).encode()
        output = self.run_at()
        self.assertNotIn("invalid.example", str(output))
        self.assertNotIn("red", output["systemMessage"])
        self.assertLess(len(output["systemMessage"]), 400)

    def test_rate_limit_and_oversized_response(self):
        self.response.status = 429
        self.assertEqual(self.run_at(), {})
        self.assertEqual(self.run_at(0.3), {})
        self.connect.return_value.close.assert_called_once()
        self.response.status = 200
        self.response.read.return_value = b" " * updates.MAX_BYTES + json.dumps(release()).encode()
        self.assertEqual(self.run_at(1), {})

    def test_offline_timeout_and_invalid_json_never_interrupt_work(self):
        self.connect.side_effect = [OSError("offline"), TimeoutError(), self.connect.return_value]
        self.response.read.return_value = b"{broken"
        for day in range(3):
            self.assertEqual(self.run_at(day), {})
            self.assertEqual(self.run_at(day + 0.1), {})
        self.assertEqual(self.connect.call_count, 3)

    def test_missing_manifest_or_unusable_state_skips_network(self):
        self.data.write_text("unrelated file")
        self.assertEqual(self.run_at(), {})
        self.assertEqual(self.data.read_text(), "unrelated file")
        (self.root / "plugin.json").unlink()
        self.assertEqual(self.run_at(), {})
        self.connect.assert_not_called()

    def test_async_hook_silent_when_another_chat_holds_lock(self):
        config = json.loads((ROOT / "hooks/codex-hooks.json").read_text())
        groups = config["hooks"]["SessionStart"]
        handlers = [h for group in groups if group.get("matcher") == "^startup$" for h in group["hooks"]]
        self.assertEqual(len(handlers), 1)
        hook = handlers[0]
        self.assertIs(hook["async"], True)
        self.assertIn(SCRIPT.name, hook["command"])
        self.data.mkdir()
        with (self.data / "release-check.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            proc = subprocess.run(["python3", "-I", str(SCRIPT)], input=json.dumps(START),
                                  text=True, capture_output=True, timeout=3, cwd=self.root)
        self.assertEqual((proc.returncode, proc.stderr, json.loads(proc.stdout)), (0, "", {}))
        self.assertFalse((self.data / "release-check.json").exists())
