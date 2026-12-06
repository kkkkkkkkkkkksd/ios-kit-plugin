# Testing

This is the current testing entry/policy, not an execution journal. Link detailed family
guides where present. Routine results belong in task responses and ignored artifacts;
selected dated reports, when requested/adopted, live separately under testing/reports/.
Do not append successive runs, benchmark tables or troubleshooting transcripts here.

## Status and sources

Maintained test status: `<fill: present / absent / unresolved, surveyed first-party scope,
evidence and date or commit; exclude dependency tests, examples, known temporary probes
and planned-only targets>`.

Bindings: `<fill: link to the project's bindings document, including TEST_PRESENCE,
TEST_TARGETS, TEST_STACK and TEST_COMMANDS>`.

| Family | Implemented coverage | Real examples and existing documentation |
|---|---|---|
| Unit / focused integration | `<fill: implemented scope or absent with evidence>` | `<fill: actual tests and owning docs, or n/a with reason>` |
| UI | `<fill: implemented scope or absent with evidence>` | `<fill: actual tests and owning docs, or n/a with reason>` |
| Snapshot | `<fill: implemented scope or absent with evidence>` | `<fill: actual tests and owning docs, or n/a with reason>` |
| Performance | `<fill: real measured workloads and metric/unit, or absent; distinguish collection from regression coverage>` | `<fill: cases, optimized runner/environment, per-iteration/cache policy, reviewed baseline/budget or collection-only status, commands and result artifacts>` |

## Local workflow

`<fill: link to the facts and real examples for construction/substitution, fixtures,
isolation/cleanup, async readiness and test execution; UI launch/seed/query consumers and
snapshot environment/reference workflow where present. Reuse existing owning documents;
keep inventories and exact commands in their existing owner instead of duplicating them.
If there are no tests, state that these mechanisms are absent, without inventing a harness>`.

## Test workflows and request scope

Follow the project's own testing workflow where present. Otherwise use the kit's
`create-test` for new coverage and `update-test` for current code diff/commit adaptation.
For performance, use `create-test` for requested benchmarks and `update-test` to adapt
existing benchmarks to a code change. Both follow the same measurement and baseline procedures. Unit, UI,
snapshot and performance are separate evidence families. An explicitly requested selection, such
as only snapshots, limits implementation to that selection; extra families may only be
suggested. Without a named selection, creation uses existing applicable project families.

`update-test` creates nothing when maintained tests are absent. When tests exist but a
changed contract lacks coverage, ask whether to run `create-test` before adding cases,
including in an existing file. Already explicit authorization suffices; silence or a
decline does not. Screen workflows hand off scoped changes under the same conditions.

## AI verification policy

Use the project's maintained tests when available. Recheck the status when source or
configuration contradicts the survey; a missing test family alone does not mean this
project has no tests.
The temporary checks below belong to complex feature implementation; they are not
initiated by an `update-test` no-op or an automatic end-of-work screen handoff.

When the project has no maintained automated tests, AI must create and run temporary
tests while developing complex functionality. This applies to interacting decisions or
invariants, multi-step state changes, asynchronous/concurrent work, and consequential
storage/network side effects. Choose the smallest useful boundary that exercises the
actual production implementation with meaningful assertions and controlled inputs.

Before creating any commit or opening/updating a merge request, remove the temporary
tests and their task-owned fixtures, runners, references, generated outputs and temporary
build/configuration changes. Keep an explicit inventory so cleanup cannot delete existing
or unrelated work. Verify the working tree and staged diff contain no temporary artifacts.
Do not commit them first and remove them in a later commit.
Useful diagnostics may be retained outside the versioned project or summarized in the
task report; temporary test code and setup must still be removed.

Record what was tested, the command/environment, executed cases and outcome, and cleanup
in the task report. Failures or unavailable execution remain incomplete verification;
deleting a temporary test does not turn it into a pass. If production code changes after
the run, repeat affected verification before cleanup. No persistent regression suite is
claimed after these tests are removed.

An explicit request to add permanent tests or establish maintained testing infrastructure
takes precedence: retain those requested tests. A standalone request to create tests
normally requests maintained tests unless temporary checks were specified.
Never delete existing tests under this temporary-test policy. The kit's shared testing
rules and applicable family checklist
also govern temporary tests; this document records the local status and entry points.
