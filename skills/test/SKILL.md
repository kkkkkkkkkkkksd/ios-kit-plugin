---
name: test
description: >
  Inspect iOS test coverage, run tests, create unit, UI, snapshot or performance
  tests and adapt existing cases to a diff or commit («покрой экран», «только
  снепшоты», «обнови тесты по diff», «проверь покрытие»).
---

# Work with tests

Read [runtime](../../rules/runtime.md) and [testing rules](../../rules/testing.md).
Use the targeted testing preflight, the project's TESTING.md and its owning workflow.
Preserve the user's selected families, exclusions and prior decisions across all steps.
For explicit learning intent follow [mentoring](../task/references/mentoring.md).

Choose by the requested outcome. Carry the exact scope from a parent task.

- **Inspect or run** («проверь покрытие», «запусти тесты») keeps sources, fixtures,
  baselines and configuration unchanged. For a named feature map its contracts directly. For a diff use steps 1–3 of
  [diff analysis](references/adaptation.md) and report gaps. Run requested checks with
  recording disabled. A bare invocation inspects the current diff or the latest commit on a clean tree.
- **Adapt** («обнови по коммиту») follows [adaptation](references/adaptation.md).
  With no maintained tests report the skip. Obtain consent once for uncovered behavior
  unless creation is already authorized. Continue independent updates.
- **Cover or measure** («покрой», «замерь») follows [coverage](references/coverage.md).
  Reuse relevant cases and add missing ones within the request. For mixed work map the
  diff first, adapt existing assertions, then cover authorized gaps without duplication.

Use only the selected family guides linked by the procedure. Review actual results with
[testing-core](../../checklists/testing-core.md) and the applicable family checks.
Report the scope, evidence, unrun checks and remaining gaps. A skipped run is never a pass.
