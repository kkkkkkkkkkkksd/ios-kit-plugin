#!/usr/bin/env python3
"""Read-only validation of kit document locations, role links and retired consumers."""
import argparse
import os
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r'\[[^\]]*\]\(([^)]+)\)')
SKIP = {'.git', '.build', '.build-dmg', '.swiftpm', 'build', 'dist', 'DerivedData',
        'SourcePackages', 'node_modules', 'resurch', 'Packages', '__pycache__'}
REQUIRED = {'bindings', 'project-notes', 'testing'}


def rows(text):
    for line in text.splitlines():
        if line.startswith('|'):
            yield [cell.strip().strip('`') for cell in line.strip('|').split('|')]


def local_link(document, target):
    target = target.strip().strip('<>')
    if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith('#'):
        return None
    return (document.parent / unquote(target.split('#')[0])).resolve()


def exact_file(path):
    """Check spelling on case-insensitive macOS filesystems too."""
    if not path.is_file():
        return False
    current = Path(path.anchor)
    for part in path.parts[1:]:
        if part not in {entry.name for entry in current.iterdir()}:
            return False
        current /= part
    return True


def markdown_files(project):
    for directory, children, names in os.walk(project, followlinks=False):
        children[:] = [name for name in children if name not in SKIP
                       and not (Path(directory) / name).is_symlink()]
        for name in names:
            path = Path(directory) / name
            if path.suffix == '.md' and not path.is_symlink():
                yield path


def validate(project, bindings, existing_layout=False, retired=()):
    canonical = {row[0]: row[1] for row in rows((ROOT / 'rules/project-documentation.md').read_text())
                 if len(row) == 2 and row[1].endswith('.md')}
    errors = []
    if not exact_file(bindings):
        return [f'Missing bindings file: {bindings}']
    source = bindings.read_text()
    mapped = {}
    for row in rows(source):
        if row[0] in canonical:
            if row[0] in mapped:
                errors.append(f'Duplicate DOC_MAP role: {row[0]}')
            mapped[row[0]] = row[1]
    documents = {bindings}
    for role, relative in canonical.items():
        if existing_layout and role == 'code-style' and role not in mapped:
            continue  # Older maintained maps predate this optional role.
        cell = mapped.get(role, '')
        if re.fullmatch(r'n/a\s*[:—-]\s*\S.*', cell, re.IGNORECASE) and role not in REQUIRED:
            continue
        match = LINK.search(cell)
        target = local_link(bindings, match[1]) if match else None
        if target is None:
            errors.append(f'DOC_MAP.{role}: expected a local Markdown file link or an explained optional n/a')
            continue
        if not target.is_relative_to(project):
            errors.append(f'DOC_MAP.{role}: owner must be inside the project: {target}')
            continue
        if role == 'bindings' and target != bindings:
            errors.append('DOC_MAP.bindings must link the bindings file being validated')
        if role == 'project-notes' and target in {project / 'AGENTS.md', project / 'CLAUDE.md', bindings}:
            errors.append('DOC_MAP.project-notes needs a dedicated entry, not a root router or bindings')
        if not existing_layout and target != (bindings.parent / relative).resolve():
            errors.append(f'DOC_MAP.{role}: expected {bindings.parent / relative}, found {target}')
        if role == 'testing' and target.name != 'TESTING.md':
            errors.append('DOC_MAP.testing must name TESTING.md')
        if not exact_file(target):
            errors.append(f'DOC_MAP.{role}: missing file or incorrect case: {target}')
        else:
            documents.add(target)
    roots = [row[1] for row in rows(source) if row[0] == 'DOCS_ROOT']
    if len(roots) != 1 or not roots[0].split(';')[0].strip().strip('`') == bindings.parent.relative_to(project).as_posix():
        errors.append('DOCS_ROOT must match the bindings directory (description may follow a semicolon)')
    entry = project / 'AGENTS.md'
    if not exact_file(entry):
        errors.append('Missing root AGENTS.md')
    else:
        documents.add(entry)
        destinations = {local_link(entry, match) for match in LINK.findall(entry.read_text())}
        for role in REQUIRED:
            cell = mapped.get(role, '')
            match = LINK.search(cell)
            target = local_link(bindings, match[1]) if match else None
            if target and target not in destinations:
                errors.append(f'AGENTS.md must link DOC_MAP.{role}: {target}')
    if not (project / '.ios-layout-kit.conf').is_file():
        errors.append('Missing shared root .ios-layout-kit.conf')
    adapter = project / 'CLAUDE.md'
    if adapter.exists() and not re.search(r'^@AGENTS\.md\s*$', adapter.read_text(), re.MULTILINE):
        errors.append('CLAUDE.md must use native @AGENTS.md import')
    for document in sorted(documents):
        for target in LINK.findall(document.read_text()):
            path = local_link(document, target)
            if path is not None and not exact_file(path):
                # Directory links are valid too; roles themselves must resolve to files.
                if not path.is_dir():
                    errors.append(f'{document.relative_to(project)}: broken local link {target}')
    for old in retired:
        old_path = (project / old).resolve()
        if not old_path.is_relative_to(project):
            errors.append(f'Retired path must be inside the project: {old}')
            continue
        if old_path.exists() or old_path.is_symlink():
            errors.append(f'Retired path still exists: {old}')
        for document in markdown_files(project):
            text = document.read_text()
            linked = [local_link(document, link) for link in LINK.findall(text)]
            if old in unquote(text) or any(path is not None and path.is_relative_to(old_path) for path in linked):
                errors.append(f'{document.relative_to(project)} still references retired path: {old}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('--bindings', default='AI/PROJECT.md', help='Repository-relative bindings file')
    parser.add_argument('--existing-layout', action='store_true', help='Preserve a surveyed pre-existing role layout')
    parser.add_argument('--retired', action='append', default=[], help='Retired repository-relative file/directory; repeatable')
    args = parser.parse_args()
    project = args.project.resolve()
    bindings = (project / args.bindings).resolve()
    if not bindings.is_relative_to(project):
        parser.error('--bindings must be inside the project')
    errors = validate(project, bindings, args.existing_layout, args.retired)
    for error in errors:
        print('ERROR: ' + error)
    print(f'Project documentation: {"incomplete" if errors else "verified"} ({len(errors)} errors)')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
