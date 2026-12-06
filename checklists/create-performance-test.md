# Performance Test Checklist

Use with [testing-core.md](testing-core.md) and selected performance mechanics. Report
the measured boundary; a microbenchmark, UI journey and field telemetry establish
different evidence. T19 governs collection versus regression claims.

## Contract and measurement

- [ ] Creation/update scope, real production owner and meaningful performance risk are
      explicit. A copied algorithm, mock or fixture generator is not the claimed subject.
- [ ] Each case names the operation, deterministic load/distribution, cache state,
      metric/unit and correctness oracle. Typical/stress loads have a reason; no quota
      or redundant Cartesian expansion substitutes for a useful workload.
- [ ] The actual measured modules use the intended optimization. Destination/runtime,
      hardware/architecture and influential environment are recorded. Debugger, coverage
      and diagnostic instrumentation are disabled for measurement, while normal safety
      workflows remain intact. Competing measurement/build jobs are avoided.
- [ ] The interval contains the promised work through completion. Setup, independent
      assertions and unrelated teardown are outside; actual I/O/initialization is inside
      only where that cost belongs. No enqueue-only or virtual-time performance claim.
- [ ] Every invocation restores mutable state. Cold/warm semantics are deliberate;
      setUp per method, process restart or a new file is not assumed to reset all caches.
- [ ] Optimized work produces consumed output and independently checked results/effects
      on each invocation. Errors cannot silently become empty fast results.
- [ ] Async readiness/completion is bounded and failures propagate; owned resources and
      pending work are cleaned up on failure too. No arbitrary delay establishes readiness.

## Idle, UI lifetime and retention (when selected)

- [ ] Idle has a defined observation interval after observable readiness; intended timers/
      watchers are active and panel/input state is verified. A disabled workload or sleeping
      unit runner is not reported as the app's background cost.
- [ ] The app's main loop can process real UI updates. Lifecycle drivers verify native
      window state and actual content readiness, not just an assigned selection value.
      Test probes are scoped, bounded and weak; their process/instrumentation cost is stated.
- [ ] Warm cached reopen is distinguished from creating/destroying an owner. Memory growth,
      absolute peak and expected retained cache have separate interpretations. Near-zero/
      negative growth is reported in absolute units, not misleading percentages.
- [ ] Ownership checks drain owned work and respect intentional owner lifetimes. Weak
      release assertions and heap/leak profiling are distinguished; neither small process
      growth nor a stable plateau alone certifies the absence of all leaks.

## Evidence and acceptance

- [ ] Actual executed cases and nonempty metric samples/units are inspected. Warm-up,
      iterations and independent runs are distinguished. Zero/skipped/build-only runs
      and functional assertions alone are not reported as passing performance evidence.
- [ ] Dispersion and all planned runs are retained; outliers/noise were investigated.
      No cherry-picked run, retry-until-green, arbitrary work or threshold relaxation
      hides instability. Tail percentiles are not inferred from insufficient samples.
- [ ] Baseline/budget status is explicit. Collection-only reports do not claim regression
      protection. An accepted comparison uses matching environment/workload/metric and
      reviewed provenance; changed machines/configurations are not silently interchangeable.
- [ ] For a promised hard gate, real comparison and wrapper failure propagation were
      demonstrated with a controlled breach, then the final intended state was restored
      and compared. A provisional table/file alone is not a tested gate.
- [ ] Baseline changes were diagnosed and reviewed; no fabricated native schema or
      ignored generated-project-only baseline is the maintained source of truth.
- [ ] Membership, final code, commands, case/sample counts, values/dispersion and useful
      artifacts are documented. Unmeasured UI, I/O, energy and leak claims stay excluded.
- [ ] Shared and performance checklists were reviewed. `Test checklist: verified` applies
      only to the achieved collection/comparison scope; a missing requested regression
      gate or critical execution remains `incomplete`.
