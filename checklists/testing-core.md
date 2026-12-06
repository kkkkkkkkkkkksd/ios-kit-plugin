# Testing Core Checklist

Use with the selected family checklist. Apply only relevant items, naming excluded scope
once. Report checks as `run / not run because`, conventions as `held / absent / derived`,
and findings with file/line and section T rule ID. Status criteria live in
[testing.md](../rules/testing.md#execute-review-report).

## Contract and discovery

- [ ] Creation/update mode and requested behavior/families/exclusions are explicit and
      preserved across nested workflows. Extra coverage is only suggested; `update-test`
      creates nothing for no-tests and asks about uncovered diff contracts (T18).
- [ ] The real production owner, boundary and observable contract are named. Expected
      values have an independent basis; the test can distinguish the relevant defect (T1, T2).
- [ ] Nearby tests, helpers, agent instructions and relevant project notes/policies were
      read. Framework, target/platform/host, source/resource membership and active plan
      come from this repository; no DI or test framework was imposed (T3).
- [ ] Cases cover relevant success, failure, guard and boundary behavior. Parameterization
      preserves independent setup and meaningful failure names; no coverage quota drove filler tests.

## Isolation and lifetime

- [ ] Mutable fixtures/substitutions and persistent resources belong to each test/case;
      parallel execution cannot reset another case's state. Required serialization is
      narrow and explained. Cleanup affects only owned data/processes; ports and result
      paths cannot collide with or erase another run's resources (T4).
- [ ] Result-affecting time, random values, storage and external services are controlled,
      or explicitly part of a dedicated integration/E2E boundary (T5).
- [ ] Async assertions are awaited, failures reach the runner, waits are bounded and based
      on a signal/condition. Required ordering/overlap is established; pending tasks,
      observers, streams and servers are stopped/restored, including on early failure.
      Setup/wait results are checked before dependent access; a nonfatal failure cannot
      flow into unsafe indexing or an invalid measurement (T6, T7).
- [ ] Doubles exercise actual production seams; no duplicated subject algorithm, arbitrary
      private call order or silent success hides a missing interaction (T1, T8).

## Execution and review

- [ ] During execution, source/resources were included by the build source and selected runner. Applicable
      regeneration and project gates were run or listed with reasons (A6, T14).
- [ ] The final relevant implementation was tested: exact command/environment and executed
      selection/count are known; zero tests, disabled/skipped cases and build-only runs
      were not counted as passes (T14).
- [ ] Failures and intermittent results were investigated; diagnostics were retained.
      No arbitrary sleep, extra retry, widened tolerance or skipped assertion hid them (T5, T15).
- [ ] Family checklist and applicable T rules were reviewed. Production changes, if any,
      are necessary and scoped; production UI also received its layout review (T3, E43).
- [ ] Report distinguishes source inspection, diagnostic probe, real owner test, UI flow
      and snapshot comparison. Missing critical execution means `Test checklist: incomplete`;
      a test of one boundary does not claim another (T16, E45).

## Temporary verification in a project without maintained tests

- [ ] `PROJECT.TEST_PRESENCE` was established from first-party sources/runners, not a
      missing family or dependency examples. Complex functionality received temporary
      tests unless the user explicitly requested permanent testing infrastructure.
- [ ] Temporary tests exercised the actual production implementation and ran with
      meaningful assertions. Command/environment, cases, result and tested production
      state are reported; failures/unavailable execution remain incomplete (T1, T14).
- [ ] Before any commit/MR, only inventoried task-owned temporary tests, fixtures,
      runners, references, outputs and setup/configuration changes were removed.
      Existing tests and unrelated changes are preserved; working-tree and staged
      changes contain no temporary artifacts or dangling target references (T17).
- [ ] Relevant final build/lint checks followed cleanup. Tested production behavior did
      not change afterwards without renewed verification; the report states cleanup
      and does not claim maintained regression coverage after deletion (T16, T17).
