# UI test mechanics

Use these mechanics from `create-test` or `update-test` after the parent skill selects
this family and its authorized scope. They preserve the full family-specific workflow.
In update mode, adapt existing covered contracts only; steps mentioning new cases,
subjects or references do not authorize creating missing coverage. The parent skill's
scope and consent rules take precedence. Read only selected families.

## Workflow

1. **Define a user contract.** Name the initial state, user action and visible result.
   Trace the production flow and choose the smallest journey that exercises the real
   interaction/lifecycle boundary. Keep pure decision variants in unit tests when they
   add no UI evidence. For persistence/return/relaunch defects, preserve that exact sequence.
2. **Verify the executable setup.** Read nearby cases, base setup, helpers, app launch
   handling, active UI scheme/plan and `PROJECT.TEST_COMMANDS`. Trace every launch flag,
   environment value, seeded file, mock route and reset hook to its consumer in the launched
   application. Verify its build/runtime scope and the observable starting state. A test
   runner's environment is not automatically the launched app's environment. Do not copy
   an unconsumed flag or silently fall back to a real backend/account.
3. **Own the scenario.** Use `PROJECT.TEST_ISOLATION` and `UI_TEST_SETUP` to prepare
   independent, repeatable data through the existing supported mechanism. Establish the
   test's locale, permissions and relevant system state. Reset only what this scenario
   owns; avoid sharing a mutable account or port among parallel workers. Keep fixture/reset
   controls deliberate and scoped. If this is an intentional E2E environment, identify that
   boundary and prerequisites rather than describing it as an isolated mock-backed run.
4. **Use semantic queries.** Reuse `PROJECT.UI_TEST_SELECTORS` and existing page/screen
   objects when helpful. Prefer stable identifiers and scoped queries. If an identifier
   is missing, add the smallest appropriate production accessibility change, preserving
   labels, values, traits and element grouping. Use actual observed system UI queries;
   do not invent permission-alert selectors. A text query is appropriate for copy checks.
5. **Synchronize on state.** Bound waits and report the expected condition, caller location
   and useful failure context. Existence is not always visibility or action readiness;
   check the precondition the action needs and handle scrolling/obstruction deliberately.
   Use existing helpers before inventing wrappers. Do not add fixed sleeps, force taps or
   unbounded retries to conceal unreliable readiness.
6. **Act and assert.** Keep the journey readable: readiness → action → expected result.
   Page objects may return the destination after its readiness check; still assert the
   scenario-specific postcondition. Verify selected state, changed value, error or persisted
   outcome as required, rather than only tapping or finding any destination control. Do
   not reset away state before a relaunch/return assertion. Own teardown and diagnostics.
7. **Execute and review.** Include files/resources in the real build source and enabled
   plan, regenerate when needed, run the focused scenario then the affected gates using
   `PROJECT.TEST_COMMANDS`. Confirm actual executed cases; retain failure screenshot/tree/
   logs/result bundle as the harness supports. Investigate order/parallel/relaunch flakiness
   with a targeted check where indicated. Walk
   [testing-core.md](../../../checklists/testing-core.md) and
   [create-ui-test.md](../../../checklists/create-ui-test.md); review any production UI change
   through `code-review` too. Report `Test checklist: verified` or `incomplete` with actual
   command/environment, scenario/count, results and missing evidence per `testing.md`.
