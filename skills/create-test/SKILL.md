---
name: create-test
description: >
  Create tests for a feature or behavior using the project's existing unit, UI,
  snapshot and performance patterns. Use for "write tests", "cover this feature", "only snapshot tests",
  "напиши тесты", "только снепшот", performance benchmarks and "замеры производительности".
  Also use for explicitly requested revisions of selected benchmarks. Respect requested families
  and scope. Adapting existing coverage to a code diff belongs to update-test.
---

# Create Test

Read [runtime.md](../../rules/runtime.md), [conventions.md](../../rules/conventions.md)
and [testing.md](../../rules/testing.md), including its scope and screen-handoff rules.
Use the targeted testing preflight and project `TESTING.md`; screen/DI bindings are not
prerequisites. Follow an owning project testing workflow without relaxing this request's
scope. Explicit coaching intent retains the [mentor](../mentor/SKILL.md) contract.

## Select scope before cases

1. **Normalize the request.** Name the feature/production owner, required behavior,
   requested families and exclusions, and whether tests are maintained or temporary.
   Carry restrictions from the parent screen task and earlier user messages. A request
   for snapshots (especially "only snapshots") limits implementation to snapshots, even
   if unit/UI suites exist or additional coverage seems useful. An explicitly named
   selection is an allowlist, not a minimum. An explicit benchmark or resource measurement
   request selects performance.
2. **Inventory actual patterns.** Establish `PROJECT.TEST_PRESENCE`, `TEST_TARGETS`,
   `TEST_STACK`, `TEST_COMMANDS` and relevant support from real tests/configuration.
   Treat unit, UI and snapshot as distinct evidence families, independent of bundle type.
   When the user did not name families, select the existing families that meaningfully
   cover the requested behavior: unit for decisions/effects, UI for a user journey,
   snapshot for rendering, performance for an explicit cost/resource contract. Several applicable existing families can be selected together;
   a unit-only project stays unit-only, a snapshot-only project stays snapshot-only.
   Do not create unrelated cases merely to exercise every available family.
   If no existing family can prove the requested contract, report the limitation and
   propose a suitable boundary/setup separately rather than writing filler assertions.
3. **Handle missing setup deliberately.** Do not add an absent family/framework by default.
   For an explicitly requested family without a working harness, follow the shared minimal
   setup procedure; clarify an unresolved material choice instead of substituting another
   family. With no existing tests and no requested family, explain the absence and ask
   which boundary/setup to establish before introducing maintained infrastructure.
   An automatic screen handoff skips maintained creation when the project has no tests.
4. **Keep suggestions separate.** Additional families or unrelated cases may be proposed
   briefly with a reason. Do not implement them, invoke another workflow for them or treat
   silence as consent. A suggestion never blocks the requested in-scope test work.

## Implement the selected coverage

5. **Map cases to evidence.** Read the actual production owner and nearby tests. Write
   condition → action → observable expectation for the selected contracts. Reuse existing
   coverage where it already establishes the behavior rather than duplicating it. Keep
   fixture expectations independent of the subject algorithm and control external effects.
6. **Read the selected mechanics, in full.** Load only the relevant reference(s):

   | Family | Procedure | Review checklist |
   |---|---|---|
   | Unit / focused integration | [unit.md](references/unit.md) | [create-unit-test.md](../../checklists/create-unit-test.md) |
   | UI interaction | [ui.md](references/ui.md) | [create-ui-test.md](../../checklists/create-ui-test.md) |
   | Snapshot comparison | [snapshot.md](references/snapshot.md) | [create-snapshot-test.md](../../checklists/create-snapshot-test.md) |
   | Performance measurement | [performance workflow](references/performance/workflow.md) | [performance checklist](../../checklists/create-performance-test.md) |

   Match the nearest target's construction, framework, async/isolation, fixture and naming
   conventions. Preserve all selected-family safeguards: actual production code, meaningful
   UI postconditions and verified launch consumers, deterministic rendering and reviewed
   references, and record-off comparison. No DI, page-object or framework is mandatory.
7. **Run and review.** Include files/resources through the build source; regenerate when
   applicable. Run focused cases and affected gates, confirming executed cases/count and
   the final relevant code/environment. Walk [testing-core.md](../../checklists/testing-core.md)
   and selected-family checklists. Report `Test checklist: verified` or `incomplete` under
   `testing.md`, naming selected/excluded scope, files, actual results and missing checks.
   Temporary feature verification also follows its scoped cleanup policy; a standalone
   request for maintained tests retains those tests.
