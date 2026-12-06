# Performance Tests

Use this procedure for repeatable performance measurements of real operations on the
project's Apple platforms. A performance test can use a unit or UI bundle. Follow the
project's profiling tools for a profiling-only request.

## Select a measurable contract

1. Preserve the requested owners, metrics and creation/update scope. Explicit performance
   creation includes minimal reversible target/fixture setup when absent. A call from
   `update-test` adapts existing covered benchmarks only; its no-tests and coverage-gap
   rules still apply. Do not add performance coverage automatically to every screen.
2. Read the real owner, callers and nearest benchmarks. Identify a user-visible or
   resource risk, then write a compact matrix: operation → input/load → measurement
   boundary → metric/unit → independent correctness result → environment/cache state.
   Prioritize a few meaningful paths, representative and justified stress loads. A
   benchmark of a copied algorithm, fixture generator or mock response proves neither
   the owner's cost nor production network latency.
3. Inspect target/scheme/plan, compiler flags, runner and CI. Reuse project conventions;
   a folder separates organization, a target/plan separates dependencies and execution.
   Derive `PROJECT.PERFORMANCE_ENVIRONMENT` and `PERFORMANCE_BASELINES` when missing;
   document absence or uncertainty without inventing acceptance criteria.

## Implement and measure

4. Read [measurement.md](measurement.md) before choosing metrics and boundaries.
   For idle CPU/memory, repeated UI lifecycles or retention, also read
   [resources.md](resources.md). Use the project's supported harness. XCTest metrics are the usual Apple-platform
   option; verify availability in the connected SDK. Prefer an optimized Release
   configuration for product claims, no attached debugger/coverage/sanitizers and a
   controlled runner. Keep diagnostic configurations separate and do not disable safety
   checks in normal product workflows.
5. Reuse existing seams and owned fixtures. Reset mutation before **each measured
   iteration**, retain/consume the real output and check independent postconditions
   outside the timed region. Measure completion of async work, not task submission.
   Keep required I/O inside the boundary; put unrelated preparation/assertions outside.
   Name cold/warm, cache-hit/miss and batch cases honestly. Use real monotonic elapsed
   time for cost; a virtual scheduler controls behavior, not real performance.
6. Run the intended selection on the final relevant implementation, without competing
   benchmark/build jobs. Inspect actual generated execution settings and result metrics,
   units, sample counts, failures/skips and variance. XCTest iterations and independent
   runner repetitions are different. Diagnose noise; never cherry-pick a passing run,
   trim unexplained outliers or add retries to claim stability.
7. Read [evidence.md](evidence.md) before accepting a baseline or reporting a
   regression. Use an existing reviewed environment-matched baseline/budget when one
   exists. With none, deliver useful initial measurements and explicitly report
   **collection only, no regression gate**. Do not infer acceptance from green XCTest
   status or fabricate thresholds. A request for a hard gate remains incomplete until
   its baseline/budget, comparison and failure propagation are actually verified.
8. Review [testing-core.md](../../../../checklists/testing-core.md) and
   [create-performance-test.md](../../../../checklists/create-performance-test.md). Update
   project facts with its documentation workflow, keeping generic guidance here.
   Report `Test checklist: verified` or `incomplete`, measured scope/environment,
   command, cases/samples, observed values/dispersion, artifacts, baseline status and
   excluded risks. A verified collection run does not certify a regression gate.

Optimization, production redesign, app UI testing, CI deployment, baseline relaxation
and Git publication remain scoped to the user's authorization. A benchmark finding can
justify a separate proposal; it is not permission to rewrite the measured code.
