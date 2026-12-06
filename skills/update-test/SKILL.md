---
name: update-test
description: >
  Update existing unit, UI, snapshot and performance coverage for the current code diff or an explicitly
  selected commit. Use for "update tests for these changes", "check tests for this commit"
  or "обнови тесты по diff". Creates nothing when the project has no tests; uncovered
  behavior requires asking whether to invoke create-test.
---

# Update Test

Read [runtime.md](../../rules/runtime.md), [conventions.md](../../rules/conventions.md)
and [testing.md](../../rules/testing.md), including scope and screen handoffs. Use the
targeted testing preflight and project `TESTING.md`; follow an owning local testing
workflow within the same scope. Explicit coaching intent retains [mentor](../mentor/SKILL.md).

This workflow adapts existing coverage. It does not bootstrap a suite, create missing
coverage inside an existing file, or invoke temporary verification when no tests exist.
Perform the read-only presence check before optional documentation offers or writes.

## Workflow

1. **Resolve the change set.** Honor an explicit commit/base/diff or supplied files.
   Otherwise inspect staged and unstaged production changes against HEAD, plus in-scope
   untracked production files. With a clean tree, use the current commit's change relative
   to its parent (root commit uses its initial diff). Resolve a materially ambiguous merge
   base or missing history instead of guessing. From a screen workflow, use only its
   task-owned production diff, carrying requested test-family restrictions; unrelated dirty
   files are not part of that handoff. Separate production changes from test/fixture edits.
2. **Check actual test presence before writing.** Survey real first-party tests/runners,
   including local packages/scripts; known task-owned temporary probes do not count as
   maintained tests. If none exist, report `no maintained tests; update
   skipped` and stop this workflow without creating any files, harness or temporary tests,
   without changing docs/configuration, and without automatically calling `create-test`.
   Unknown presence is a discovery gap, not a reason to assume absence or bootstrap.
   No relevant production change similarly needs only a scoped no-op report.
3. **Map contracts to coverage.** Read changed owners/callers and nearby actual assertions.
   Build a concise map: changed behavior → existing case/assertion (`file:line`) → update,
   run unchanged, retire intentionally obsolete coverage, or uncovered. File-name/owner
   similarity alone is not coverage. A new branch/state/journey with no assertions is
   uncovered even if a suite for the owner exists. Respect requested families: coverage
   in an excluded family does not authorize editing it.
4. **Update covered behavior.** Before edits read the selected family references linked
   in step 6. Adapt affected existing cases, expectations, setup/fixtures,
   selectors or references only where the requested production contract changed. Preserve
   useful assertions and untouched tests. A changed implementation is not itself a new
   oracle: if it appears to regress the agreed behavior, report the defect rather than
   weakening tests or re-recording images until green. Trace renames/moves to existing
   tests; remove cases/references only when their contract was intentionally retired.
5. **Ask about coverage gaps.** If tests exist but any in-scope changed contract lacks
   coverage, ask once whether to run [create-test](../create-test/SKILL.md), naming the gap
   and proposed family/scope. Do not add a new case, parameter row, suite or baseline to
   fill that gap before approval, including in an existing test file. Already explicit
   user authorization to create that coverage suffices; do not ask again. Continue useful
   covered updates, execution and review while awaiting the answer. Silence or a decline
   leaves the gap reported and creates nothing; carry that choice across nested skills.
   Approval authorizes only the named coverage and retains all family restrictions.
   Gaps outside the requested families are optional suggestions only; do not turn an
   excluded family into a blocking creation question for otherwise scoped work.
6. **Apply family mechanics.** Follow only the selected references from `create-test`:
   [unit.md](../create-test/references/unit.md), [ui.md](../create-test/references/ui.md),
   [snapshot.md](../create-test/references/snapshot.md), or
   [performance workflow](../create-test/references/performance/workflow.md) for existing benchmarks.
   Performance updates preserve the workload/environment and investigate baseline changes;
   unbaselined samples are collection only. Their creation steps do not widen
   update scope. For existing changed snapshots, diagnose, visually review intended
   reference changes and finish with recording disabled and a real comparison.
7. **Run and report.** Run affected existing cases plus relevant gates with the actual
   command/environment; confirm discovery/count and distinguish setup/assertion failures.
   Review [testing-core.md](../../checklists/testing-core.md),
   [update-test.md](../../checklists/update-test.md) and selected-family checklists linked
   by the references. Report the diff base/scope, coverage map, edits and execution, any
   proposed/approved/declined creation, remaining gaps and unrun checks.
   Use `Test checklist: verified` or `Test checklist: incomplete` only when a review/run
   actually occurred and its evidence fits
   the shared criteria; a no-op is not a passing test run. An unresolved critical gap or
   unrun acceptance check cannot be labelled verified.
