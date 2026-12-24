# Idle resources, UI lifetimes and leak evidence

Read for explicitly selected idle CPU/memory, window/screen/tab cycling or retention
checks. Apply [measurement.md](measurement.md), [evidence.md](evidence.md) and project
scope; this guide does not add a new test family or a profiling campaign automatically.

## Choose the real process and workload

An app-level resource claim needs the real app/runtime owner, not a sleeping unit runner
or a copied screen. A hosted XCTest bundle or controlled app/UI runner can provide that
boundary. State which process the metric measures: a hosted process includes XCTest,
framework caches, drivers and probes. Do not label its entire footprint as standalone
shipping-app memory or subtract an invented constant for test overhead.

Use isolated preferences/storage, private pasteboard/accounts and owned temporary paths
when normal startup reaches external data. Establish those seams before app assembly.
Preserve the real timers/watchers/schedulers that define the workload; a mocked clock,
stopped poller or bypassed lifecycle cannot establish normal idle resource cost. Avoid
registering conflicting system effects unless they belong to the chosen boundary, and
document omitted effects. Test-only controls should be unreachable in shipping builds;
verify both configuration and actual consumer, not merely a launch-argument spelling.

For idle, define visible/closed panels, loaded data, pointer/input state, power/thermal
conditions known and the observation interval. Prove readiness first, then observe a
fixed interval while the app run loop remains free. That duration is the measured
workload, not a sleep used to assume asynchronous readiness. Verify intended background
work actually ran and input/panel changes did not turn the sample into an active case.

## Exercise actual lifecycles

Separate first construction, warm reopen with a retained owner, repeated tab/content
replacement, and complete owner teardown. Match what the product deliberately retains:
a controller may cache its window until application termination. Requiring that cached
window to deallocate after every close would assert the wrong contract.

Run a defined batch, restoring its initial state before each iteration. Drive real
controllers and views. A selected enum alone does not prove the screen was mounted or
the native transition completed. Wait for bounded observable lifecycle/content/layout
conditions and required deferred cleanup. Keep the main actor/run loop able to service
those events; synchronous measurement code must not prevent the completion it awaits.
Use the platform's supported runner/actor bridge, not private rendering or arbitrary
settling sleeps. Separate fixture/correctness work from measurement where feasible.

Prefer actual native readiness APIs or existing identifiers/hooks. A minimal test-only
render/lifecycle probe can be appropriate when those are unavailable: scope it to the
test configuration and process, retain only bounded values or weak references, reject
detached/hidden/unlaid-out content, verify the intended window/surface identity and keep
it out of production behavior. Account for
its overhead. Appearance callbacks may precede a rendered frame or vary with view type;
verify the condition actually needed rather than assuming a callback or bitmap is proof
of every UI boundary. Resource readiness is not a snapshot or an end-to-end input test.

Measure growth over the batch separately from its absolute peak. Keep autorelease/cache
policy explicit; a negative growth sample can reflect released memory, and a positive
sample can reflect caching. Use absolute samples/range for near-zero or signed growth.
Several short iterations do not establish long-session stability; add a defined soak
only when the selected risk calls for it, with bounded runtime and retained diagnostics.

## What leak checks prove

Memory metrics expose consumption/growth; they do not identify the ownership cause.
For selected ownership contracts, weak-reference assertions after legitimate teardown
can detect unexpectedly retained controllers, view models and other known objects.
Ensure the test/probe does not retain its subject; stop owned tasks/timers/observers,
drain required completion with a deadline and distinguish persistent product owners
from objects that should be released. Verify the same final implementation and retain
failure diagnostics. A failed weak check establishes retention at that boundary; it does
not by itself attribute a production retain cycle. Diagnose test/framework ownership
before changing product code or an assertion. These checks cover those objects, not
every allocation.

Do not invent an immediate deallocation contract for framework-managed windows/view
graphs merely because a close/hide operation completed. Check the real ownership contract
and use a minimal native control without product code when attribution is unclear. Keep
weak gates on objects with an established release boundary; expose framework lifetime
and unmeasured heap risks explicitly. A failing control does not certify product memory
as leak-free, and a changed test scope needs a recorded reason, not a silent green pass.

For a heap-wide investigation use supported memory graphs, Allocations/Leaks or platform
diagnostics, in a separate diagnostic configuration where needed. Unreachable leaked
memory and reachable-but-abandoned/cache memory have different signatures. A leak-tool
report needs source/ownership attribution; a zero-leak report does not certify that all
retained memory is useful. Keep instrumentation-heavy profiling out of timing baselines.
Restore diagnostic settings and clean only owned files/preferences/processes, including
normal test failures. State crash/forced-termination cleanup limits where relevant.

## Primary sources

- [Preventing memory-use regressions](https://developer.apple.com/documentation/xcode/preventing-memory-use-regressions): XCTest memory peak/growth measurement.
- [XCTCPUMetric](https://developer.apple.com/documentation/xctest/xctcpumetric): CPU time, cycles and completed instructions for the chosen process.
- [Making changes to reduce memory use](https://developer.apple.com/documentation/xcode/making-changes-to-reduce-memory-use): retain cycles, unreachable leaks and reachable unused memory.
- [Diagnosing running-app memory issues](https://developer.apple.com/documentation/xcode/diagnosing-and-resolving-bugs-in-your-running-app): memory graph and ownership diagnosis.
- [SwiftUI onAppear](https://developer.apple.com/documentation/swiftui/view/onappear(perform:)): callback timing depends on view type and precedes the first rendered frame.

The process/probe isolation and reporting policy here is the kit's engineering guidance;
these sources do not mandate a target name, polling interval or universal memory budget.
