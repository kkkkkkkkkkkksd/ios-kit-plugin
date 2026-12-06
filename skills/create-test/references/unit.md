# Unit test mechanics

Use these mechanics from `create-test` or `update-test` after the parent skill selects
this family and its authorized scope. They preserve the full family-specific workflow.
In update mode, adapt existing covered contracts only; steps mentioning new cases,
subjects or references do not authorize creating missing coverage. The parent skill's
scope and consent rules take precedence. Read only selected families.

## Workflow

1. **Locate the behavior.** Read the production owner and callers plus nearby tests end
   to end. Identify observable inputs/results and which effects belong to the contract.
   Use `PROJECT.TEST_TARGETS`, `TEST_STACK`, `TEST_COMMANDS` and the `testing` role when
   present; derive missing facts from manifests, schemes/plans and source.
2. **Plan discriminating cases.** Write a compact condition → action → expected result
   table. Cover the behavior the task can break: meaningful success, error, invalid input,
   boundaries, idempotence or ordering as relevant. For a regression, explain what assertion
   would fail with the old defect. Do not chase a percentage or test each private helper.
3. **Construct the real subject.** Reuse `PROJECT.TEST_SUPPORT` and neighbouring setup.
   Keep decisive inputs explicit; choose real cheap collaborators or small doubles at
   existing seams. A pure type needs no DI setup. A constructor/closure is as valid as an
   existing protocol or factory; do not add a second assembly mechanism to satisfy the skill.
   If the behavior requires real disk/database cooperation, use disposable resources and
   identify the integration boundary.
4. **Control time and lifetime.** Follow `PROJECT.TEST_ISOLATION` and `TEST_ASYNC`. Scope
   mutable state per test/parameter. For asynchronous or deferred behavior, arrange the
   listener/start signal, drive the event, await completion and assert. Use the existing
   clock/scheduler or an explicit gate where needed. Exercise late results after changed
   intent/cancellation and stop owned work when the contract requires it. Check prerequisites
   before dependent access; arrange gate release and task cleanup on early failure too.
5. **Assert the outcome.** Check externally observable values, state, errors and relevant
   effects/absence. Interaction count/order belongs only when it is part of correctness.
   Await failures from asynchronous assertions; do not allow a callback to run after the
   runner has finished. Prefer independent fixture expectations over computed copies of
   the production algorithm.
6. **Include and run.** Add file/resource membership through the actual build source;
   regenerate with the relevant `PROJECT.REGEN_CMDS` entry if needed. Run the new cases
   with `PROJECT.TEST_COMMANDS`, confirm discovery/count, then the affected suite/gates.
   A focused regression should demonstrate the old defect where practical; label missing
   execution honestly. Do not treat a source-only or copied-method probe as a production test.
7. **Review and report.** Walk [testing-core.md](../../../checklists/testing-core.md) and
   [create-unit-test.md](../../../checklists/create-unit-test.md), fixing introduced violations.
   Finish with `Test checklist: verified` or `Test checklist: incomplete` and the contract,
   files, actual execution evidence and unrun checks. Follow the status limits in `testing.md`.
