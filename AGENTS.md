# Working on ios-layout-kit

This repository owns the shared plugin workflows, rules and package. Read README.md and
the relevant skill/rule before changes. Keep project-specific facts in project documents.

When drafting or reviewing commits to this repository, follow [COMMITS.md](COMMITS.md).
Projects using the plugin follow their own commit conventions.

## Validation and local refresh

- Validate documentation links and changed skill metadata. Run the relevant existing
  tests; the full local command is `python3 -m unittest discover -s tests -v`.
- Keep the three plugin manifests' versions consistent when distributed resources change.
  Verify that the Git marketplace entry resolves to the plugin root. Build a ZIP only
  when an archive is requested for manual import or transfer.
- After authorized plugin edits and validation, run `python3 scripts/install-local.py`
  from this repository yourself. The owner has requested this as the normal workflow;
  do not delegate routine local refresh back to them. Tool/sandbox approvals still apply.
- The installer updates the local source and marketplace catalog. Check the installed
  plugin separately; copying the source alone does not prove its runtime cache is current.
  When Codex is available and this plugin is already installed, refresh it with
  `codex plugin add ios-layout-kit@personal-local --json` for this local marketplace,
  then verify its version and changed files. Derive the actual marketplace name from the
  installer/catalog if working with another local setup.
- Preserve unrelated catalog entries, local settings and user-added support files. Report
  validation and actual installation results; keep hook trust/callback status separate.
