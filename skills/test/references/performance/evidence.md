# Baselines, regressions and reporting

Read when collecting initial measurements, comparing changes or accepting a baseline.
Use [measurement.md](measurement.md) for the interval, workload and runner. Project facts
belong in its current testing guides and PERFORMANCE_ENVIRONMENT / PERFORMANCE_BASELINES
bindings. Those files are not append-only measurement logs. Routine execution results go
to the task response and ignored artifacts; a requested/adopted durable report goes in
a separate dated file under the project's reports directory. Do not append every runner
repetition or investigation attempt to TESTING.md. Keep current baseline policy there
and link selected evidence instead of duplicating its full history.

## Distinguish outcomes

| State | Evidence required | Permitted claim |
| --- | --- | --- |
| Collection only | Real operation, independent postconditions, intended optimized runner, nonempty samples and inspected variance | The named workload was measured; no accepted regression threshold exists |
| Regression comparison | Reviewed baseline/budget for a matching workload/environment and an actual comparison | The named metric met/exceeded that specific limit |
| Optimization comparison | Before/after results under the same protocol, unchanged correctness and considered dispersion | The observed difference for that protocol; do not generalize beyond it |

A green XCTest run with no baseline is collection, not an automatic regression guard.
Default percentages printed by the runner do not prove there is an accepted baseline.
Likewise a historical table is context until a maintained runner actually compares it.
Confirm the metric values, units, baseline identity/value and how failures reach CI.

## Accept deliberately

Prefer the project's native baseline workflow and existing review/storage format. With
XCTest, Xcode's performance report supports Set Baseline / Edit; preserve generated native
baseline files where the project generator will retain them. Never fabricate private
baseline structures, modify an ignored generated project as the sole source, or assume
baseline files are applied simply because they exist. An explicit comparison tool is also
valid when its schema/environment validation and failure behavior are actually tested.

Choose a limit from a product budget or a reviewed representative measurement campaign,
accounting for variance and the cost of missing a regression. There is no universal
"10%", "100 ms" or ten-sample rule for every operation. A mean regression threshold,
maximum variability and an absolute product budget have different meanings; document
which one is enforced, units, owner and the reason. Avoid a tiny unstable baseline, a
single fastest run or accepting a stress-only number as the normal-user budget.

Match machine/device class, architecture, OS/runtime/toolchain, compiler configuration,
dataset revision/size, metric, cache policy and any influential environment. Deliberate
environment changes need separate evidence and baseline review. Do not compare simulator
to device, Debug to Release, or a changed batch size as if they were the same benchmark.

Keep acceptance explicit. Investigate a mismatch before relaxing limits, suppressing
samples or replacing a baseline. Where a new hard gate is requested, demonstrate that a
controlled threshold breach fails the real comparison and wrapper, then restore the
final intended state and compare again. A diagnostic probe is not proof the production
operation itself regressed. Do not add a permanent slowdown or weaken product code.

## Preserve evidence

Use supported runner exports; inspect local help/schema for the installed version.
For current Xcode, `xcresulttool get test-results metrics --path <owned-result.xcresult>`
can expose individual measurements and baseline fields. Result bundles and actual metrics
normally belong in ignored per-run output directories; reviewed baseline inputs or a
short dated evidence summary can be versioned according to project policy. Do not commit
device identifiers, user data, binary traces or machine-specific output by default.

A useful report identifies:

- production owner/version and tested source state; selected/excluded performance scope;
- operation and input size/distribution, cache/state reset and included/excluded costs;
- metric/unit, recorded samples/warm-up, independent correctness outcome;
- command, optimized configuration, hardware/runtime/SDK and relevant uncontrolled factors;
- all planned runs, observed values and dispersion, failures/skips and artifact paths;
- accepted baseline/budget and comparison outcome, or explicit collection-only status;
- relevant unmeasured risks, such as UI delivery, disk durability, energy or leaks.

Use the shared Test checklist status. A requested collection suite can be verified with
no baseline if that limitation is explicit. A task that promises regression protection
cannot be verified while baseline application, comparison or failure propagation is missing.
Do not equate functional postconditions with a performance pass or rewrite the task's
acceptance goal merely because a benchmark ran successfully.

## Primary sources

- [Xcode performance reports and baselines](https://developer.apple.com/documentation/xcode/writing-and-running-performance-tests): native baseline configuration and reports.
- [Apple WWDC19: Improving Battery Life and Performance](https://developer.apple.com/videos/play/wwdc2019/417/): metrics, baseline regressions, instrumentation and profiling.
- [Xcode test execution and results](https://developer.apple.com/documentation/xcode/running-tests-and-interpreting-results): runner outcomes and controlled repetitions.

Environment matching, robust interpretation and the collection-only reporting contract
are this kit's engineering guidance, not a claim that Apple supplies a universal budget.
