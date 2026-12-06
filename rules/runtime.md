# Runtime and resource access

Links in this kit are relative to the file containing the link. Resolve them from the
installed skill/rule location, not the target project's working directory. Sibling skills
live at `../<skill-name>/SKILL.md` from a skill directory. Read and follow them in the
current conversation if no skill-invocation tool is available; never invent a tool name.
The plugin root contains `skills/`, `rules/`, `checklists/`, `templates/` and `hooks/`.

## Repository access

Use the filesystem and shell tools actually available in the current client. Search with
`rg` when available. Work on the checkout that contains the source, using a provided remote
shell only when the checkout is remote. Do not assume a particular MCP bridge is installed.
In Chat without repository tools, review only source supplied by the user and explain what
remains unverified. Do not claim to have edited files, run gates or measured a repository
without access to it. Missing access requires source or a local Codex/Work project.

## Project instructions and configuration

For a task in [mentor mode](../skills/mentor/SKILL.md), follow its coaching contract:
inspection and learner guidance by default, with implementation only when explicitly
requested. References to execution skills do not authorize their write steps. Do not
automatically bootstrap documents or configurations as part of a lesson. A requested
source review still uses applicable kit criteria and honest verification reporting.

Use root AGENTS.md as shared routing; a needed CLAUDE.md is a thin client adapter with
its native `@AGENTS.md` import, not a prose-only redirect.
Use the project-specific skill for the scope it owns. If older project instructions refer
to the retired `ui-layout` skill, follow the applicable screen, component or bug-fix skill
for implementation and [code-review](../skills/code-review/SKILL.md) for layout review.
New project facts belong in the agent-documentation root, not client settings/skills folders.
See [project-documentation.md](project-documentation.md) for root selection, canonical
basenames and authorized consolidation. Preserve existing manual instructions and
follow the current client's instruction hierarchy. Codex project skills can be in
`.agents/skills/` or `.codex/skills/`; Claude skills can be in `.claude/skills/`.
Inspect existing instruction and skill holders before creating new documents.

Before implementation or review, read the editable local instructions document mapped as
`PROJECT.DOC_MAP.project-notes`, if present, and apply its relevant entries. This also covers
direct skill invocation. Its creation and manual-content preservation are specified in
[create-docs](../skills/create-docs/SKILL.md) and [update-docs](../skills/update-docs/SKILL.md).

For changed UI, read the relevant [Apple guidance](apple-guidance.md) and the project's
adopted design-system/component policies through `PROJECT.DOC_MAP`. Verify applicable
declarations in the resolved target before choosing custom APIs. An installed SDK alone
does not mandate replacing platform APIs. This applies on direct invocation of a
screen/component skill too; keep project-specific mappings out of shared plugin rules.

Shared configuration is `.ios-layout-kit.conf` at the checkout root. Existing
`.claude/ios-layout-kit.conf` is supported as a fallback. The explicit
`IOS_LAYOUT_KIT_CONFIG` environment variable takes precedence. It is a trusted shell
configuration file, not a file to generate from untrusted pasted commands. Derive values
from this project's census. `LINE_LIMIT` comes from `PROJECT.FILE_LINE_LIMIT`.

## Verification

Before complex functional implementation and before a commit/MR, read the project's
`TESTING.md` through `PROJECT.DOC_MAP.testing` when present. If the project has no
maintained tests, follow [temporary verification](testing.md#temporary-tests-when-the-project-has-no-tests),
including actual execution, reporting and removal of task-owned temporary artifacts
before committing or opening/updating an MR. Missing documentation calls for deriving the
facts, not skipping verification or deleting existing tests.

For test creation/adaptation, use [create-test](../skills/create-test/SKILL.md) or
[update-test](../skills/update-test/SKILL.md). Read [testing.md](testing.md) and the relevant
checklists. Actual test changes finish with `Test checklist: verified` or `incomplete`
under that workflow's evidence criteria; a read-only no-op reports its scope/skip reason
without claiming a passing test run. Test-only work does not require the screen checklist. A mixed task
also reviews its production UI changes and keeps the layout report required below. Local
style hooks skip configured test paths; they do not enforce test correctness or reference
review. The report reminder accepts the scope-appropriate checklist or code review heading; it cannot prove scope or
review completeness. Do not label an unperformed layout review as verified.

Local Codex/Work supports the command hooks in [codex-hooks.json](../hooks/codex-hooks.json)
after the current definition is trusted. Claude uses [hooks.json](../hooks/hooks.json).
Ordinary Chat and cloud orchestration do not run these local command hooks. A local bridge
does not imply local orchestration. Treat hooks as active only after checking their status
and confirming a callback; missing/untrusted/disabled hooks require the manual workflow.

For every production UI source-writing task, run [code-review](../skills/code-review/SKILL.md) before
finishing. The bug-fix workflow also runs this review for non-UI production fixes. In the same conversation it is a review pass; resolve
violations introduced by your authorized implementation and rerun affected checks. Standalone review covers branches, commits and pending diffs, with edits only when requested. Hooks supplement this pass, never replace it.
Use the kit's own rules and checklists in every review, and the project's gates when available.
Select applicable checks by the scope guide in [layout-core.md](../checklists/layout-core.md).
Reuse still-valid evidence from this task instead of rerunning the same gate; repeat affected
checks after further edits or failures. Hooks never cancel the review requirement, and a
small edit needs only a concise report of its scope, checks, findings and unrun applicable gates.
The mechanical local scan can be run with:

```sh
python3 /absolute/installed/plugin/hooks/codex-runtime.py check --project /absolute/checkout
```

For a feature branch, add `--base <local-target-ref>` to scan committed and pending changes together.
Replace both absolute paths with observed locations. With no Git checkout, pass `--file`
for each changed Swift file. This command only scans and does not create hook markers.
It checks a subset of the ban list, so still complete the judgment and project-gate steps.
Bash, Python 3 and Git are needed for the Codex hooks; no pip packages or server are needed.

Classify evidence by what it actually exercised: source inspection, an isolated diagnostic
probe, a test of the real owner, or the rendered/lifecycle flow. A passing extracted-method
probe or independently recreated preview cannot establish the real owner's behavior;
a build cannot establish the reported navigation/return sequence. Reuse evidence only while
its relevant implementation and dependencies remain unchanged.

Report `Layout checklist: verified` only when applicable checks have evidence and no
acceptance-critical verification remains unrun. For a lifecycle defect, establish the relevant
event sequence at the actual owner/flow, or report `Layout checklist: incomplete` and name
the missing evidence. Do not combine `verified` with a disclaimer that the critical behavior
was never exercised. This does not require unrelated UI tests for a routine edit. Follow with
evidence for selected sections and applicable gate outcomes. Group unrelated sections as
outside scope, without claiming they passed. For a non-UI production fix use `Code review: verified` or `Code review: incomplete`.
These headings satisfy the reminder hook, which
checks reporting, not correctness. Keep the heading in English for the hook; the evidence
and the rest of the answer may use the user's language.

Explain material choices and exceptions per [conventions.md](conventions.md); do not justify
every line. Distinguish project policy, inspected SDK behavior, Apple guidance and an inference.
