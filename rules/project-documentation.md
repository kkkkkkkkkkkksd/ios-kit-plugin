# Project documentation layout and ownership

Use this contract when creating or reorganizing project documentation. It governs output
locations and ownership; derive the content from the current repository, not a reference
project. A reference may establish a requested layout, never this project's APIs or policies.

## Current facts, not implementation history

Project fact documents describe current contracts, behavior, constraints and adopted policies.
Write the final behavior directly; omit narratives such as "we fixed", "we removed", an
abandoned approach, or a bug-fix chronology. Keep durable rationale only when it explains a
current constraint. Verification dates/source revisions identify evidence, not a change log.
Describe implemented behavior separately from intended requirements and unresolved questions;
an unverified scenario must not become a documented fact. When updating a contract, replace
its old description instead of appending a correction. Store a separate decision record only
when the user requests it or it remains necessary to operate the current design.

## Select the documentation root

1. Reuse an established, maintained agent-documentation directory when one exists.
2. Otherwise use root `AI/`, even if the repository already has a root README, a long
   client instruction file, test guides, design notes or a development-plan tree. Those
   are sources to survey, not evidence of an agent-documentation directory.
3. An explicit user destination takes precedence. Record the chosen repository-relative
   directory in `PROJECT.DOCS_ROOT` and resolve roles through `PROJECT.DOC_MAP`.

Keep common entry documents at the AI root and group the remaining roles by topic.
Do not add an extra generic docs/AI wrapper inside AI. Do not scatter role files in the
repository root, planning tree or client-specific settings/skills directory. The default
paths below are relative to DOCS_ROOT; preserve exact basenames and group names for new
sets unless the user requests another structure. Existing maintained layouts are mapped
as they are until relocation is requested:

| Role | Path relative to DOCS_ROOT |
|---|---|
| bindings | PROJECT.md |
| project-notes | CUSTOM-RULES.md |
| code-style | CODE_STYLE.md |
| architecture | architecture/ARCHITECTURE.md |
| data-layer | architecture/DATA_LAYER.md |
| imports | architecture/IMPORTS.md |
| screen-module | layout/SCREEN_MODULE.md |
| navigation | layout/NAVIGATION.md |
| components | layout/COMPONENTS.md |
| design-system | layout/DESIGN_SYSTEM.md |
| testing | testing/TESTING.md |
| build | tooling/BUILD.md |

For a new documentation set, create the canonical entry file for each applicable role,
even when a README, client instruction file or testing guide already holds its details.
The entry can link to that maintained owner instead of duplicating its inventory. Map the
role to its canonical entry, not directly to a client file or skill. The table above is also
the path registry read by scripts/validate-project-docs.py; keep its role/path rows stable.
A genuinely absent optional role can remain n/a with its reason. TESTING.md and
the dedicated CUSTOM-RULES.md entry are required, even without tests or additional notes.
The root agent entry point is routing, not the new project-notes document.

## Code style for reviews

When review conventions span several owners or the project has useful recurring style
decisions, create the code-style entry. Link the actual lint configuration and commands,
adopted policies and representative source symbols by scope. Keep descriptive conventions
distinct from team requirements. Add a revision or date for observations that could drift.
The census stays in bindings and team decisions stay in project-notes. If one maintained
style guide already covers the project, link it from the entry (map it directly in an
existing layout). If there is no useful material, mark this optional role n/a with a reason.

## Separate process from project facts

The installed kit owns shared workflows, checklists and rule numbers. Project documents own
targets, commands, fixtures, APIs, examples and adopted local policies. Route test creation
and adaptation to installed create-test/update-test, with project facts in TESTING.md.
Do not create a project-local wrapper or copy of an installed skill just to repeat it.

Inspect existing local skills by their actual responsibility. Retain genuinely distinct
automation/workflows and map them in PROJECT.PROJECT_SKILLS. A file containing only local
testing facts and generic advice is not necessarily a separate workflow. First adoption
includes consolidation of a confirmed redundant documentation/skill entry:
move its unique facts to TESTING.md and adopted policies to CUSTOM-RULES.md, update consumers,
then remove only the redundant entry point. Confirm the installed replacement covers its
workflow and the local entry has no distinct scripts, resources or process. A matching name
alone is not evidence. When any unique responsibility is unresolved, keep it and report why.
Do not merely move the duplicate into another client's skills folder. If no local workflow remains, record
PROJECT_SKILLS as n/a with the reason.

New project-owned documentation/configuration is client-neutral: use the chosen docs root,
root AGENTS.md and root .ios-layout-kit.conf. Do not add dependencies on a client-specific
skills path. Actual client adapters and runtime compatibility fallbacks remain valid;
neutral project documents do not need to advertise a fallback they do not use.

Use AGENTS.md as the shared routing entry point. When another client needs an existing or
requested CLAUDE.md adapter, put `@AGENTS.md` on its own line outside a code fence so
Claude Code expands the shared instructions automatically. A prose request or Markdown
link is not an automatic import. Keep this native syntax in the client adapter, not the
shared AGENTS.md. The adapter owns no second architecture/testing rule set. Recent Claude
Code can also load AGENTS.md directly depending on its version/settings; do not create an
adapter merely because the plugin supports that client. See the
[Claude Code instruction-loading documentation](https://code.claude.com/docs/en/memory#share-one-file-with-other-coding-tools).

## Current test guidance and execution records

TESTING.md is the concise current entry/policy: supported families, commands/links,
isolation and verification obligations. Keep detailed current protocols in existing
family guides when useful; update stale facts in place. Do not turn TESTING.md, bindings
or family guides into an append-only execution journal. A request to update documentation
or preserve evidence does not mean append every run, failed attempt or troubleshooting
transcript to those documents.

Routine results belong in the task response and ignored runner artifacts. When the user
or an established project policy wants durable reports, keep a selected dated report per
task/investigation under the testing group's reports/ directory (default
AI/testing/reports/YYYY-MM-DD-topic.md), linked from a small index. Update its conclusion
instead of appending every retry. Do not create a reports tree automatically for every
checkout/run. Keep commands/policies in their current owners; reports hold environment,
selected cases, outcomes, useful artifact references and remaining risks. Raw logs,
xcresults and metric exports stay in the project's ignored artifact locations. Historical
success does not hide a current failure; surface unresolved acceptance in the active
status/report and final response. Distinguish retained results from an accepted baseline.

## Tooling inputs and generated state

The build role distinguishes maintained inputs from generated state. A baseline consumed by
lint/dead-code configuration is a reviewed project input, not a disposable cache; document
its maintenance and Git policy from the actual project. Build products, tool caches and
DerivedData are regenerable outputs and normally ignored. Report their real owners and
commands. Documentation onboarding does not install a toolchain, accept new baselines or
run a full build merely to survey facts; explicit integration work has its own scope.

## Existing files and authorized reorganization

First adoption preserves the meaning of manual instructions and keeps genuinely distinct
workflows. It also normalizes the new role entries and retires confirmed redundant facts-only
or superseded kit wrappers after their useful content and consumers have been migrated. This
is part of the documentation-onboarding request; tool/filesystem approvals still apply.
An explicit preservation-only request limits that cleanup; report the retained duplicates instead. Existing maintained agent-docs
layouts remain in place unless the user requests relocation; do not use an existing root
README/CLAUDE, planning directory or local skill as an excuse to skip the new AI entry tree.

Inventory every discovered local skill, including references/scripts, and record its decision
in the completion report: keep distinct / migrate facts and retire duplicate / keep unresolved,
with evidence, installed replacement where applicable and updated consumers. Do not remove a
whole skills directory, client settings or resource folder by pattern. Remove an empty folder
only after its retired entry is gone. An obsolete name alone is not grounds for deletion.

When the user requests consolidation, relocation or deduplication, that request authorizes
the document moves/removals necessary for it; do not ask for the same approval again.
Before deleting an old entry, map its unique policies/facts and consumers to their new
owners. Preserve adopted policy semantics, relevant request scope and unrelated local work.
Move active policies into their current owners before retiring old notes. Do not create
an ARCHITECTURE_NOTES-style archive or historical copy merely to retain every old paragraph:
superseded investigations normally belong in version history. Keep a separate decision
record only when its rationale remains useful and is not already covered, or the user
requests an archive. Preserve unique manual content when its status is unresolved; do not
silently delete or archive an active policy. An authorized cleanup may remove a redundant
task-generated archive once active facts/policies are accounted for. Do not migrate
production architecture in this workflow.

Update DOC_MAP, root entry points, README/test-guide links, configuration comments and other
affected documentation references together. Retain a short compatibility pointer when it
serves a real client/consumer; remove superseded generated role files instead of retaining
parallel active copies. Test-only source changes are not required for a documentation move.

## Verification cases

Verify the relevant cases against the actual resulting tree, not by matching prose:

- Root README/CLAUDE plus planning/test docs, without agent docs: choose root AI/ with
  common entry files and architecture/layout/testing/tooling groups matching the table.
  Do not flatten the roles or generate an AI/AI or AI/docs wrapper.
- Existing maintained agent docs: retain their root and manual owners unless relocation
  was requested; register deviations rather than generating parallel copies.
- Installed test workflows plus a confirmed local facts-only duplicate: first adoption
  moves unique facts/policies into their neutral owners, updates consumers and retires
  only the redundant entry. A preservation-only request or unresolved distinction keeps
  it with an explicit report; no silent cleanup is claimed.
- A custom project automation skill: keep its responsibility and discoverability; shared
  test workflow availability alone is not evidence that it is redundant.
- Required entries: DOC_MAP.testing resolves to TESTING.md; project-notes resolves to the
  dedicated editable notes entry; neither role resolves to a root routing file.
- Relocation: cross-group links resolve from their containing file, root entry links resolve
  from root, canonical files have one active owner, and manual content/unrelated edits survive.
- Retiring notes: current owners contain all active policies, no consumer points to a removed
  archive, and onboarding has not introduced a redundant historical notebook.

Check installed skills before claiming routing works. Keep runtime trust/callback evidence
separate from installed files. No source build or test run is implied by a document audit.

## Structural validation

Before declaring creation or consolidation complete, run the installed
[scripts/validate-project-docs.py](../scripts/validate-project-docs.py):

```sh
python3 <plugin-root>/scripts/validate-project-docs.py <project-root>
```

Use `--bindings <repository-relative-path>` for an explicit alternative root. Only for a
surveyed pre-existing maintained layout, add `--existing-layout`; this is not an escape
hatch for incorrectly named new files. The canonical layout is the default. Pass each
retired file/directory with `--retired <repository-relative-path>` so the check verifies
its removal and searches first-party Markdown consumers for remaining references.

The validator is read-only. It checks role paths/names/case, required entries, local links,
root routing, a present CLAUDE adapter's import and explicitly retired consumers. It does
not delete or classify skills, validate APIs or prove a survey's semantic accuracy. Complete
the inventory and declaration checks too; report an unavailable/failed check as incomplete.
Prompt instructions alone do not guarantee identical execution. Report actual validation
and any preserved-layout or optional-role exceptions instead of promising 100% compliance.
