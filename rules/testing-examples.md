# Testing patterns without a required framework

Read this when choosing meaningful cases or improving a weak test. The examples below
describe contracts in pseudocode; they are not APIs, required layers or files to generate.
Map them to declarations and helpers that exist in the target repository. Use Swift Testing,
XCTest or another adopted runner as found; a pure subject needs no DI/container setup.

## A small case table

For an operation that accepts text and may persist a value:

| Condition | Action | Observable result | Effect to exclude |
|---|---|---|---|
| Accepted content | Submit | The agreed value/state is returned or published | Duplicate persistence if one write is the contract |
| Whitespace-only input | Submit | The agreed rejection/unchanged state | Storage write |
| Storage rejects write | Submit | The agreed error and retention policy | Reporting success or losing last valid state |

Use literal or independently prepared expectations. Checking only that the result exists
would miss normalization errors; checking only that an error occurred could pass for the
wrong failure. Do not add all three cases if the subject has no corresponding behavior.

## Deferred results after changed intent

```text
arrange the production owner and a controlled callback source
start request A; wait for the source to confirm A started
start request B; wait for the source to confirm B started
deliver B's result; observe the agreed completion
deliver A's result even if A received cancellation
assert the visible/current result is still B
assert no forbidden A side effect was published
stop the owner and any remaining work
```

The source controls delivery at the existing seam. A virtual scheduler can drive delays;
a gate can control concurrent async operations. One yield, a tiny sleep or an assertion
that `cancel` was called does not establish this sequence. Test both orderings only when
they exercise different contracts. For time boundaries, advance just before and then to
the meaningful deadline instead of waiting wall-clock time.

## Persistence as the intended boundary

For serialization/disk semantics, give the real store a fresh test-owned location, write
known input, construct a second real store at that location and assert decoded content.
For corrupt data or a rejected write, assert the owner's intended preservation/error
policy. Clean up only that location. For a decision about whether to write, a small writer
spy can be cheaper and more precise. These tests answer different questions; do not mock
the filesystem in a test whose purpose is to prove disk roundtrip.

## A UI scenario with an observable outcome

```text
prepare the supported isolated fixture/reset mechanism
launch the real application with the verified scenario controls
assert the agreed initial screen and state
locate the control through its semantic identifier/query
wait for the action's actual precondition (existence alone may be insufficient)
perform the action
wait for the resulting condition with a bounded deadline
assert the scenario's changed value/state and required persisted result
clean up the scenario's resources
```

A page object can own a container, queries, actions and readiness checks. Keep meaningful
business expectations visible in the case, or in a clearly named assertion helper that
forwards caller location and failure details. Do not build a page-object framework for
one interaction. Typing/tapping without a resulting assertion is an automation script,
not evidence that the intended behavior occurred. A launch token absent from application
code is an unimplemented setup contract, regardless of its reassuring name.

When the contract spans relaunch, seed once, act, relaunch with reset disabled and assert
the result. Resetting at every launch would erase the behavior being tested. A mock-backed
app run proves that configured path; it does not prove the production remote system.

## A meaningful snapshot matrix

| Dimension | Include when it can reveal this defect |
|---|---|
| State | Content, empty, error, disabled or a deliberate stable loading frame |
| Data | Long/wrapped content, sparse/dense content, missing optional media |
| Environment | Relevant appearance, text size, locale/direction, viewport/device |

Select representative combinations; do not multiply every dimension without a reason.
Construct a fresh real component/screen per variant when state could leak. Configure
controlled resources before construction, host through the project's actual renderer,
complete layout and wait for a defined state. A preview/rebuilt approximation cannot
stand in for the production subject. A fixed delay does not prove fonts/images/data settled.

Record only the intended new/changed references in the repository's environment. Inspect
the rendered reference and any actual/diff images; confirm the intended detail is visible
and no unrelated region changed. Disable recording and run comparison on the final state.
Missing reference files, different runtimes or a recording-only result remain incomplete.
Use per-case names that identify state and environment; keep the existing naming convention.

## Reading a result honestly

- Command builds successfully but the filter selected no tests → discovery is unresolved.
- New image was recorded successfully → reference exists; comparison is still unverified.
- A hostless native-view test called hit-testing directly → production hit-test logic ran;
  actual click delivery and focus did not.
- Test passed only after an unexplained rerun → an intermittent failure remains a finding.
- Focused cases passed on the final code → report those cases; broader unrun gates remain named.
