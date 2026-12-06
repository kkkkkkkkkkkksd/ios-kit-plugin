"""Exercise generated trees and real links, rather than matching instruction wording."""
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
CHECK = ROOT / 'scripts/validate-project-docs.py'
ROLES = {
    'bindings': 'PROJECT.md', 'project-notes': 'CUSTOM-RULES.md',
    'code-style': 'CODE_STYLE.md', 'architecture': 'architecture/ARCHITECTURE.md',
    'data-layer': 'architecture/DATA_LAYER.md', 'imports': 'architecture/IMPORTS.md',
    'screen-module': 'layout/SCREEN_MODULE.md', 'navigation': 'layout/NAVIGATION.md',
    'components': 'layout/COMPONENTS.md', 'design-system': 'layout/DESIGN_SYSTEM.md',
    'testing': 'testing/TESTING.md', 'build': 'tooling/BUILD.md',
}


class ProjectDocsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='kit-docs-')
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name) / 'Project with spaces'
        self.project.mkdir()
        self.create_tree()

    def create_tree(self):
        self.write('AGENTS.md', '[Bindings](AI/PROJECT.md)\n[Notes](AI/CUSTOM-RULES.md)\n[Tests](AI/testing/TESTING.md)\n')
        self.write('CLAUDE.md', '@AGENTS.md\n')
        self.write('.ios-layout-kit.conf', 'LINE_LIMIT=500\n')
        for relative in ROLES.values():
            self.write('AI/' + relative, '# Project facts\n')
        self.write('AI/PROJECT.md', '# Bindings\n\n| Key | Value |\n|---|---|\n| `DOCS_ROOT` | AI |\n\n## Document map\n\n| Role | File | Covered? |\n|---|---|---|\n' + ''.join(
            f'| `{role}` | [{Path(relative).name}]({relative}) | yes |\n'
            for role, relative in ROLES.items()))

    def write(self, relative, text):
        path = self.project / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def check(self, *args):
        return subprocess.run(['python3', str(CHECK), str(self.project), *args], text=True, capture_output=True)

    def test_canonical_tree_with_spaces_is_valid_and_unchanged(self):
        self.write('.claude/skills/release-automation/SKILL.md', '# Distinct release workflow\n')
        before = {p.relative_to(self.project): p.read_bytes() for p in self.project.rglob('*') if p.is_file()}
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        after = {p.relative_to(self.project): p.read_bytes() for p in self.project.rglob('*') if p.is_file()}
        self.assertEqual(before, after)

    def test_wrong_group_and_basename_are_rejected_even_with_valid_links(self):
        for relative in ['ARCHITECTURE.md', 'Architecture.md', 'docs/ARCHITECTURE.md']:
            with self.subTest(relative=relative):
                self.create_tree()
                self.write('AI/' + relative, '# Architecture\n')
                p = self.project / 'AI/PROJECT.md'
                p.write_text(p.read_text().replace('(architecture/ARCHITECTURE.md)', f'({relative})'))
                result = self.check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('architecture/ARCHITECTURE.md', result.stdout)

    def test_missing_required_testing_or_notes_is_rejected(self):
        for relative in ['testing/TESTING.md', 'CUSTOM-RULES.md']:
            with self.subTest(relative=relative):
                self.create_tree()
                (self.project / 'AI' / relative).unlink()
                self.assertNotEqual(self.check().returncode, 0)

    def test_optional_role_may_be_absent_with_reason(self):
        p = self.project / 'AI/PROJECT.md'
        p.write_text(p.read_text().replace('[IMPORTS.md](architecture/IMPORTS.md)', 'n/a: no separate module imports'))
        (self.project / 'AI/architecture/IMPORTS.md').unlink()
        self.assertEqual(self.check().returncode, 0)

    def test_legacy_map_without_code_style_is_supported_only_in_existing_layout(self):
        p = self.project / 'AI/PROJECT.md'
        p.write_text(''.join(line for line in p.read_text().splitlines(keepends=True)
                             if not line.startswith('| `code-style`')))
        (self.project / 'AI/CODE_STYLE.md').unlink()
        self.assertNotEqual(self.check().returncode, 0)
        self.assertEqual(self.check('--existing-layout').returncode, 0)

    def test_existing_layout_requires_explicit_mode(self):
        p = self.project / 'AI/PROJECT.md'
        p.write_text(p.read_text().replace('(architecture/ARCHITECTURE.md)', '(../manual/architecture.md)'))
        self.write('manual/architecture.md', '# Maintained manual architecture\n')
        self.assertNotEqual(self.check().returncode, 0)
        result = self.check('--existing-layout')
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_retired_skill_and_remaining_consumer_are_rejected(self):
        retired = '.claude/skills/local-tests/SKILL.md'
        self.write(retired, '# Duplicate facts\n')
        self.assertNotEqual(self.check('--retired', retired).returncode, 0)
        (self.project / retired).unlink()
        self.write('Tests/README.md', f'Read `{retired}`.\n')
        result = self.check('--retired', retired)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Tests/README.md', result.stdout)
        self.write('Tests/README.md', '[Tests](../AI/testing/TESTING.md)\n')
        self.assertEqual(self.check('--retired', retired).returncode, 0)

    def test_broken_cross_group_link_and_prose_only_adapter_fail(self):
        self.write('AI/layout/COMPONENTS.md', '[Architecture](architecture/ARCHITECTURE.md)\n')
        self.write('CLAUDE.md', 'Read AGENTS.md first.\n')
        result = self.check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('COMPONENTS.md', result.stdout)
        self.assertIn('@AGENTS.md', result.stdout)

    def test_actual_filename_case_must_be_portable(self):
        original = self.project / 'AI/architecture/IMPORTS.md'
        original.rename(original.with_name('Imports.md'))
        result = self.check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('incorrect case', result.stdout)

    def test_retired_link_is_resolved_from_its_own_directory(self):
        self.write('.claude/README.md', '[Old test skill](skills/local-tests/SKILL.md)\n')
        result = self.check('--retired', '.claude/skills/local-tests/SKILL.md')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('.claude/README.md', result.stdout)

    def test_existing_layout_cannot_use_router_as_project_notes(self):
        p = self.project / 'AI/PROJECT.md'
        p.write_text(p.read_text().replace('(CUSTOM-RULES.md)', '(../AGENTS.md)'))
        result = self.check('--existing-layout')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('dedicated entry', result.stdout)

    def test_canonical_entry_can_link_an_existing_detailed_owner(self):
        self.write('Tests/README.md', '# Detailed manual test guide\n')
        self.write('AI/testing/TESTING.md', '[Detailed guide](../../Tests/README.md)\n')
        self.assertEqual(self.check().returncode, 0)


if __name__ == '__main__':
    unittest.main()
