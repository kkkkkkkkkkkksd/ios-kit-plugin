---
name: update-docs
description: >
  Detect and fix drift between the project's fact documents and its code — stale paths, type
  names that no longer exist, dead commands, counts that moved, patterns the code uses
  everywhere and no document mentions. Use when the user says "update the agent
  documentation", "the docs disagree with the code", "check whether docs are still accurate",
  "refresh project bindings", after a rename or a tooling change, or "обнови документацию для
  агентов", "доки разошлись с кодом".
---

Read [runtime.md](../../rules/runtime.md) for resource paths, repository access and verification.

# Update Docs

Documents drift silently — they compile against nothing. In a real audit the fact documents of a
live project named a target that had been renamed away and a dependency manager that had been
deleted from the repository; both had been read as truth for months because no one ever checked a
document against code. That is the failure this skill catches, and it recurs on every rename.

Read [conventions.md](../../rules/conventions.md), then the documents themselves through
`PROJECT.DOC_MAP` and the `bindings` document. If the set does not exist yet, this is
`create-docs`: **it owns the first fill of a key, this skill owns every later change to a filled
one** — including a value its own counts already contradicted.

## Priority rule

Write new or revised generated documentation prose in English, including project notes
and entry-point additions, per [create-docs](../create-docs/SKILL.md). Preserve exact
identifiers and quoted source material. Keep user-facing reports in the user's language.
Do not mass-translate untouched documents or overwrite manual notes; a requested translation
must preserve their meaning and policy scope.

Code outranks stale descriptive facts about existing mechanisms. Correct those documents,
not the source (E43). Explicitly adopted policies are not disproved by unmigrated legacy
code: preserve their new-code scope and report the difference. If the source needs a change,
report it as a separate implementation task.

Read `PROJECT.DOC_MAP.project-notes` as team-owned instructions, not generated survey output.
Preserve manual entries and their intended policies; do not regenerate this file or remove
an instruction because legacy usage differs. Check references, declarations and target scope;
report stale APIs or conflicting policies separately, and change the team's intended policy
only on explicit instruction. Add newly requested local conventions without duplicating
component inventories. If an older documentation set lacks this role, use the project-notes
creation procedure in [create-docs](../create-docs/SKILL.md) and register its path, preserving
existing dedicated notes when present.

Check the mapped code-style entry against its policy links, lint configuration and cited
source examples. Refresh affected observations in place. For a missing role apply the
[code-style entry criteria](../../rules/project-documentation.md#code-style-for-reviews)
and update the map; preserve manual decisions in their owning document.

## Procedure

First read [project-documentation.md](../../rules/project-documentation.md). Check the
agent-docs root, topic groups, canonical paths and process/fact ownership. Ordinary drift repair preserves
manual owners; a user-requested consolidation also authorizes the documented moves and
redundant-entry cleanup. Update all consumers together; do not preserve parallel active
document sets or move a duplicate skill into another client folder. Do not generate a
historical notebook by default; retire an authorized redundant archive after accounting
for active policies and updating its consumers.

1. **Existence pass.** Collect every path and type name quoted in the documents and test each:
   `test -e <path>`, and `grep -rn '\(class\|struct\|enum\|protocol\) <Name>'` per name.
   Resolve a quoted path against the document's own subtree before calling it drift; what
   resolves nowhere is a rename, a move or a deletion.

2. **Recount the census.** Re-harvest the candidates before recounting them — a spelling the
   old census never listed is the commonest form of drift — then re-run every count behind
   `PROJECT.CONVENTION_CENSUS` and the keys it feeds: a minority spelling becomes the majority,
   a shape gains members, a legacy mechanism drops to zero. Compare with the commit recorded
   beside the old counts, and update both the numbers and the conclusion drawn from them. Where
   history no longer supports a "which is legacy" claim — shallow clone, squashed migration —
   re-rank without it and say the ranking is history-free.

3. **Command pass.** Check every command in `PROJECT.REGEN_CMDS`, `PROJECT.LINT_CMD` and the
   `build` role against the real task manifests and scripts (A6): a task referenced by another
   task but never defined is a broken command that reads as valid in a document.
   Also check `PROJECT.TEST_COMMANDS` and the `testing` role: actual target/host/framework,
   membership, enabled plans/filters, environment and result/failure propagation. Separate
   discovered commands from execution evidence and job presence from required gating.

4. **Undocumented-pattern pass** — the most valuable one. Rank what the code does at scale and
   read the top of each list against the documents: modifiers and wrappers
   (`grep -rhoE '\.[a-zA-Z]+\(' <screen root> | sort | uniq -c | sort -rn | head -40`), base
   types (`grep -rhoE ': *[A-Z][A-Za-z]+' <screen root> | sort | uniq -c | sort -rn | head -40`),
   and what recent history added (`git log --diff-filter=A --name-only -n 200 -- <screen root>`,
   where a convention change shows up first). Anything used across many files and named in no
   document is the next agent's wrong guess; document it under the role that owns it.

5. **Ghost pass.** The reverse: mechanisms, files, folders or steps a document describes and
   the code no longer has. Confirm zero occurrences before deleting a claim — the mechanism
   may have been renamed rather than dropped.

   Distinguish stale descriptive facts from adopted policies. Do not delete a new-code policy
   because old code has not migrated. For a design-system version change, re-open declarations
   behind the project's adopted UI mappings and update signatures, target coverage and
   behavior, including accessibility. Keep these policies in the owning project documents;
   do not infer mandatory replacements from dependency presence or copy them into the plugin.

6. **Fix.** Edit the documents, keeping each fact in the role that owns it and moving rather
   than duplicating it, and mark what changed. Where a value is now genuinely absent set the key
   to `n/a` (`conventions.md`) — unless the template lists it among the keys with no right to
   `n/a`, where the answer is a fact or a blocking open question. Never fill a gap with a value
   from another project, and leave no `TODO` or `<fill:` behind (`grep -n 'TODO\|<fill:'`).

After editing role entries/maps or performing authorized consolidation, run the installed
[structural validator](../../scripts/validate-project-docs.py) as described in
project-documentation.md. Pass retired paths with --retired. Use --existing-layout only
when preserving a surveyed maintained layout; do not use it to conceal new naming drift.
This read-only check does not broaden ordinary drift repair into deleting local workflows.

## Testing facts pass

Update current facts in place. Do not append execution history to TESTING.md, bindings
or family guides. Follow project-documentation.md for task responses/ignored artifacts
and explicitly requested durable reports; a documentation refresh alone is not a request
for a new historical record. Preserve active policies when moving historical evidence.

Ensure the required project `TESTING.md` exists using the Step 4 procedure in
[create-docs](../create-docs/SKILL.md). Reuse/preserve its manual content and detailed
testing guides; repair the `DOC_MAP.testing` and root-entry links. A differently named
guide or `n/a` does not satisfy the required entry document. Keep its conditional AI
verification policy, including temporary-test cleanup before any commit/MR.

When testing facts are affected, re-open helpers and actual consumers behind
`TEST_SUPPORT`, `TEST_ISOLATION`, `TEST_ASYNC`, `UI_TEST_SETUP`, `UI_TEST_SELECTORS`,
`SNAPSHOT_ENVIRONMENT` and `SNAPSHOT_BASELINES`. Trace launch tokens into the app; compare
snapshot record defaults, readiness, references and runtime settings with docs. Planned
UI/snapshot infrastructure and previews do not establish existing coverage. Backfill
uncovered testing facts through `create-docs`; preserve the owning project test policies.
No long test run or baseline recording is required just to verify descriptive source facts.
Recheck `TEST_PRESENCE` against real first-party cases and runners, including local packages
and scripts. Distinguish absent from unresolved or a missing family. Update the active
policy/status and root-entry reminder when maintained tests are introduced or removed;
do not infer presence from dependencies, previews, known temporary probes or planned targets. An explicit request
for permanent tests retains them; the temporary policy never deletes existing tests.
Verify generated kit routes use `create-test`/`update-test` and preserve family restrictions,
no-tests no-op behavior and the question before creating missing diff coverage. Replace
obsolete references to retired kit entrypoints. Retain distinct project-local testing
workflows; for explicitly requested consolidation, move facts/policies into neutral owners
and remove only the redundant facts-only entry under project-documentation.md. Keep unit/UI/snapshot guides and example links separate where they exist.

In generated UI routes, replace the retired `ui-layout` skill with the relevant
implementation skills and use `code-review` for layout reviews.

## Report

One table, no prose: `claim → reality → edit`, a row per divergence, plus the patterns documented
for the first time and any question the code did not settle. If nothing drifted, say so and give
the commit the census was verified at.

## When to run this

- After a rename of anything a document names: a target, a folder, a base type, a channel.
- After a change of dependency manager, project generator, lint or generation tooling.
- After a design-system library upgrade — token and modifier names move with it.
- Before onboarding a new developer or a new agent to the repository.
- Periodically, and whenever a layout task found a document wrong: fix it there, so the next
  task does not re-derive the same fact.
**Description pass.** For every component the `components` role describes, open its declaration
and compare. A description that contradicts the source is the most expensive drift this kit
has produced in practice: a strip of selectable text chips recorded as page dots was skipped by
a role search and rebuilt by hand, while two call sites for it already existed in the same
repository. Check three things per row: the interaction model, what the token can express, and
whether the recorded call sites still exist. Where the name and the declaration disagree, make
the row start with what the component is not.

## What this skill may not touch

It owns documents. It does not change, move or delete source, configuration, project or
build files — not even one it has just proved to be dead. A file the documents describe as
unused may still be read by something the survey did not see, and removing it is a code
change: it belongs in its own commit, with its own review, raised as a finding here instead.
The same holds for scripts written while measuring — either keep them in the repository, so
a citation to them resolves, or cite the command inline and delete them.
