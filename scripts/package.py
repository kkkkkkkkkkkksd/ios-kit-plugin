#!/usr/bin/env python3
"""Build a deterministic plugin ZIP with its manifests and required resources."""
import argparse
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent.parent
INCLUDE = ("plugin.json", ".codex-plugin", ".claude-plugin", "skills", "rules", "checklists",
           "hooks", "agents", "templates", "docs", "README.md", "scripts")


def build(output):
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        files = []
        for name in INCLUDE:
            path = ROOT / name
            files.extend(path.rglob("*") if path.is_dir() else [path])
        for path in sorted(files):
            if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc" or path.name == ".DS_Store":
                continue
            info = zipfile.ZipInfo("ios-layout-kit/" + path.relative_to(ROOT).as_posix(),
                                   date_time=(2026, 10, 5, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (path.stat().st_mode & 0xFFFF) << 16
            archive.writestr(info, path.read_bytes())
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / ("dist/ios-layout-kit-" + json.loads((ROOT / "plugin.json").read_text())["version"] + ".zip"))
    print(build(parser.parse_args().output.resolve()))
