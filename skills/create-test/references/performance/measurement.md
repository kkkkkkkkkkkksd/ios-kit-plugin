# Measurement design and mechanics

Read for creation or adaptation of selected performance coverage. Follow project scope,
platform support and the parent workflow; this reference does not authorize new coverage
in update mode. Verify API availability and execution settings in the actual toolchain.

## Decide what the number means

Latency is elapsed time until the promised result is ready; throughput is completed work
per defined interval or batch. CPU time measures computation, not all waiting. A fast
wrong/empty result is not an improvement. Pick the smallest real boundary that answers
the product risk, and retain a correctness oracle independent of its implementation.

| Risk | Candidate metric/boundary | Interpretation limit |
| --- | --- | --- |
| Search, parsing, transformation, store operation | XCTClockMetric; optionally XCTCPUMetric | A service measurement does not establish frame rate or end-to-end interaction latency |
| Allocation-heavy import/image processing | XCTMemoryMetric plus elapsed time | Memory growth/peak is not proof of a leak; use memory graph/Instruments to diagnose retention |
| Persistent write amplification | XCTStorageMetric, where supported; real owned persistence | An in-memory storage double cannot establish filesystem cost or durability |
| Launch until usable state | XCTApplicationLaunchMetric in an actual app/UI harness | Relaunch alone does not prove a cold OS/cache state; measure any extra readiness deliberately |
| Scrolling/animation responsiveness | Supported hitch/animation metrics in a controlled UI scenario | Screenshot or view construction time does not measure live frame delivery |
| One phase within a larger operation | XCTOSSignpostMetric with observed production signposts | Verify matching subsystem/category/name and that the intended interval really occurred |
| Sustained processing | Defined batch with completed item count and consumed output | Report time per batch; derive per-item throughput explicitly, including amortized overhead |

Select metrics for a question, not every metric for every case. Metric/platform support
differs; an unsupported metric is not a reason to silently substitute a different claim.
Use profiling to explain a regression after a benchmark exposes it. Field telemetry,
energy behavior and a leak investigation require their own evidence.

## Build and runner

Use production-representative optimization and verify the **measured modules**, not
just the test target, are optimized. Swift Testing may remain the functional framework;
XCTest performance classes can coexist without migrating existing tests. Prefer public
production APIs; only enable testability narrowly when a justified existing seam needs it.

For timing evidence, use a scheme/plan without an attached debugger, coverage or diagnostic
instrumentation. Keep ordinary diagnostic/unit schemes intact. Test execution should not
compete with other tests, indexing, builds or profiling runs. Build parallelism is distinct
from concurrent measurement. Record hardware/architecture, OS, Xcode/SDK, optimization,
destination, power/thermal conditions known at execution, locale when relevant and any
uncontrolled factors. For iOS hardware claims use a representative physical device;
simulator measurements remain valid for their named simulator environment only.

## Fixture lifetime and interval

- Make deterministic datasets with justified sizes/content/distribution. Include relevant
  miss/hit, long-input or boundary cases when they change cost. Do not turn every functional
  branch into a benchmark or blindly generate a Cartesian product of variants.
- Build seeds and expected results outside the interval. At every iteration restore any
  changed store/cache/query/cursor to the intended initial state. Avoid accidentally
  measuring a no-op after the first pass, or ever-growing work over later passes.
- Use the supported measurement controls, such as fresh XCTMeasureOptions with
  `invocationOptions = [.manuallyStart, .manuallyStop]`, and balanced `startMeasuring()` /
  `stopMeasuring()`. Keep result checking, fixture construction and unrelated teardown
  outside the interval. Include initialization/release only when that cost is the contract.
- Ensure optimized code still performs the work. Consume retained output and verify its
  content/count/effects outside timing on each invocation. Avoid volatile wrappers or
  disabling optimization merely to prevent dead-code elimination.
- Async boundaries must include actual completion and required readiness with a bounded
  failure path. No fire-and-forget Task, enqueue-only timing, sleep-based completion or
  continuation that can hang indefinitely. Failure/cancellation must reach the runner.
- Own temporary disk/database paths and substitute unrelated external effects. Real I/O
  belongs inside an I/O claim. Never flush system caches, rewrite user preferences or
  kill other applications merely to normalize a benchmark environment.

## Warm-up, repetition and interpretation

XCTMeasureOptions.iterationCount records that many measurements after an additional
discarded warm-up invocation. Check the connected harness rather than assuming this
rule applies to all frameworks. A test method has a separate per-iteration lifetime:
test setUp/tearDown alone does not restore each measured invocation.

For warm-cache cases, deliberately prime the required resource and name the case. A
new process, fresh object or temporary file does not automatically produce a cold disk
cache. Separate first-use behavior from steady state using an appropriate harness.
Short operations may need a meaningful fixed batch to dominate instrumentation overhead;
report the batch size and preserve its state semantics instead of adding arbitrary work.

Retain samples and summarize mean/median and dispersion/range as the evidence supports.
Do not interpret relative deviation for near-zero or signed memory growth as a useful
percentage; report absolute samples/range and units instead. Do not claim a reliable
tail percentile from a handful of samples. Small differences
within observed noise do not prove improvement. A fixed, predeclared small number of
independent runs can assess stability; preserve every run and explain any excluded data.
An unstable workload needs diagnosis before a tight regression baseline is accepted.

## Primary sources

Reviewed 2026-11-02. The metric choices and workflow above adapt these APIs to repository
work; they are not an Apple-mandated folder structure or universal numeric budget.

- [XCTest performance metrics](https://developer.apple.com/documentation/xctest/performance-tests): metric roles and supported API discovery.
- [Writing and running performance tests](https://developer.apple.com/documentation/xcode/writing-and-running-performance-tests): optimized scheme, debugger and measurement workflow.
- [XCTMeasureOptions.iterationCount](https://developer.apple.com/documentation/xctest/xctmeasureoptions/iterationcount): recorded iterations and discarded warm-up.
- [Manual measurement start](https://developer.apple.com/documentation/xctest/xctmeasureoptions/invocationoptions-swift.struct/manuallystart): interval controls; see linked manuallyStop.
- [Test setup and teardown](https://developer.apple.com/documentation/xctest/set-up-and-tear-down-state-in-your-tests): test-method lifecycle.
