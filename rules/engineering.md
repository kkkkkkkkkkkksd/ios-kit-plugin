# Engineering Defaults

`conventions.md` sets the order of authority: existing code establishes local mechanisms,
while user instructions and requirements govern intended behavior. Rules are tiered, and a
project-bound rule with no local mechanism does not apply. What follows
are defaults — apply them where they fit, depart where the task is better served, and name
which you did.

- **Simplicity.** Shortest solution that satisfies the requirement; introduce an
  abstraction at the second real consumer, not the imagined one.
- **Reuse.** Look for an existing component, helper or service first. Extract on the third
  repeat — the second if the logic is correctness-critical. Never across a module boundary
  to remove a few lines.
- **Scope.** Implement what was asked: no extra states, flags, parameters or future-proof
  hooks. In a staged change, check who calls each new public operation in the current
  step. An API explicitly requested as this step's deliverable can precede integration.
  If only a preview or test calls a method intended for a later step, introduce it with
  the production caller that needs it. Needs a refactor first? Describe it and ask (E43).
- **Responsibility.** One file, one type, except as `PROJECT.SAME_FILE_TYPES` allows. A type
  doing two of *renders / decides / navigates / loads* gets split.
- **Local convention.** Any "how is this done here" is answered by proximity and by
  counting, per `conventions.md` — never from memory of another codebase.
- **Readability.** Names and flow clear without a comment; a comment says why, not what
  (`naming.md`). Verify a symbol exists before using it (E44).
- **Tests.** Unit-test decisions, state transitions and error paths at their owner.
  Use the project's snapshot/UI tests where the defect or gate concerns rendered layout,
  accessibility, navigation or lifecycle; a view-model test cannot prove those behaviors.
  Do not invent redundant tests for routine reversible edits. Test doubles use existing
  production seams without requiring a protocol or DI container. For test work, follow
  [testing.md](testing.md) for scope, coverage gaps and projects without tests. The project's
  specialized testing workflow retains precedence for its documented scope.
  If `PROJECT.TEST_PRESENCE` confirms no maintained tests, complex functional development
  uses the [temporary-test policy](testing.md#temporary-tests-when-the-project-has-no-tests):
  create and run task-owned verification, then remove it before any commit/MR while
  reporting execution and cleanup. Explicitly requested permanent tests are retained.
- **Recorded exceptions.** Explain material choices per `conventions.md`. Leave a code comment
  only for a durable, non-obvious constraint a future reader needs (for example a platform
  workaround); routine choices belong in the report, not comments on every declaration.
- **Private view parts.** Prefer the same-file private-extension organization in E82 for new
  custom views; `body`, stored properties and necessary API remain in the main declaration.
- **Construction and static helpers.** Apply E83/E84: a small valid initializer and a clear
  owner are preferable to hidden work or extra factories/mappers introduced only to hide it.

## Simplicity as a checkable property

- **Early exit.** Handle each precondition and leave; the main path stays at the outer level
  instead of inside the last branch (-> E67).
- **One level of abstraction per function.** A function either decides or performs the steps, not
  both; a step needing its own vocabulary becomes its own function.
- **Exhaustive over sequential.** Where a decision turns on one value, handle that value
  exhaustively in one place rather than as a chain of conditions on it (-> E48, E68).
- **Choose the branch from the contract.** Start with the value the caller needs and
  identify what already distinguishes that outcome. Before adding another condition,
  hold that value fixed and ask what should change if only the condition changes.
  Keep the condition when it changes the required behavior or enforces an independent constraint.
- **Configuration fixed for the object's lifetime.** Pass it at initialization and store it
  immutably. A named `Bool` fits a single on/off option when its meaning is clear at the call
  site. Use an enum when naming the modes clarifies the contract (E69).
- **Comment says why, name says what.** A name needing a comment is the wrong name (`naming.md`).
- **The thresholds are `PROJECT.SIZE_LIMITS`** — function length, nesting depth, file length — and
  they are measured on what you wrote and reported as numbers, not felt: they come from
  counting this code, not from a lint configuration that commonly has those rules switched off.

Prohibitions: `anti-patterns.md`. Project values: the `bindings` role in `PROJECT.DOC_MAP`.

## Adapting an existing feature

When a task changes data, a control or an entry point, trace the existing path before
designing a replacement: input, preparation, request/cache lookup, state publication and
opening action. Inspect inherited/default handlers as well as local overrides. Separate
the requested change from behavior that must remain: request triggers and count, loading
ownership, cache/error policy and preparation already performed by each caller (E43).

- **Project the data, not its acquisition history.** Use the simplest display value that
  fits the screen's state convention (E86). Determine placement from the type's role and
  actual peer models (A1), not from the nearest view filename or an assumed shared module.
- **Use the existing action contract.** A different data source does not by itself require
  a different opening flow. Check cache/file/access/version as the existing operation
  requires. Equally, callers with different preparation guarantees need not be unified:
  an identifier and an already prepared value may legitimately enter at different stages.
  Trace who owns each check so a new entry does not repeat work or bypass required work
  (D33). A new config or enum needs a concrete contract difference, not just two callers.
- **Keep the exception at its trigger.** Identify the operation, user intent and state
  that select the new behavior. The same failure during a background check and during an
  explicit user action can have different consequences. Check the existing handler before
  broadening it. A new condition should make its exceptional case recognizable at the call
  site and leave existing cases on their established paths.
- **Trace the cost of a failed check.** If a catch-all can revoke access or delete
  local data, follow its observers through the next launch. Distinguish an explicit
  rejection from a missing answer. Compare an early transport failure with the caller
  timing out, including late results. If the contract leaves access, data retention
  or retry behavior open, surface those consequences before choosing a fallback.
- **Preserve what callers learn from a failure.** When moving a shared side effect to
  one owner, trace what the initiating caller receives and what it does next. Suppress
  duplicate presentation at the shared presentation entry when callers still need the
  failure. If an operation has already succeeded, check whether a failed follow-up
  changes that result or only prevents a refresh. Preserve the established completion
  timing and retry behavior unless the follow-up is required for success.
- **Trace the return before adding navigation plumbing.** Identify what remains underneath
  the presented screen, who owns dismissal and where each action ends. Use existing route
  events when they express those outcomes. For a new callback, flag or subscription, name
  its producer, consumer and the distinct outcome it enables. If there is no such
  difference, keep the current route. Keep optional infrastructure refactors in a separate
  change when the requested flow already has a suitable owner.
- **Verify adapter requirements.** Read the consumer's actual protocol before removing a
  computed alias or conformance as redundant. A required display property forwarding a
  domain value is often the smallest adapter; it is not duplicate storage. Do not change a
  shared component or add another wrapper merely to avoid its required property name.
- **Verify fallback feasibility.** Distinguish a confirmed requirement from the user's
  tentative implementation examples. Inspect available identifiers, fields and existing
  local storage before adding a fallback, request or persisted key. State a real data gap;
  do not build a new history/cache mechanism to implement an unconfirmed possibility.
- **Preserve observable continuity.** Follow E87 for intermediate loader events. An
  appearance callback can run again after navigation; check existing refresh triggers
  before adding another request there. Exercise return and immediate cancellation when
  an action opens a loader, reader, player or other destination.
- **Finish a replacement at its old entry.** When a request or screen is retired, follow
  its references through interfaces, implementation, routing/contexts and DI. Remove only
  hand-written plumbing with no remaining consumer; keep shared operations that still
  serve another flow. Generated contracts follow A6, not manual dead-code deletion.

### When a feature narrows a shared check

If the shared rule still applies in full, copying it into a stricter check lets the
two drift. Check the original callers and compare boundary cases before replacing it.
For example, suppose `isValidCount` already requires a positive count.

```swift
// Before
func acceptsPairs(_ count: Int) -> Bool {
    count.isMultiple(of: 2) && count > 0
}

// After
func acceptsPairs(_ count: Int) -> Bool {
    count.isMultiple(of: 2) && isValidCount(count)
}
```

Only the even-count constraint belongs to this feature. A later shared upper bound
now applies here too. If this feature explicitly allows zero, the positive-count
rule would reject valid input and cannot be reused as a whole.

### Forwarding a failure

When the caller only needs to report an error, trace what the shared handler actually
does with each reachable error type. A local fallback can turn an unclassified failure
into a diagnosis the operation never made.

```swift
// Before
func handle(_ error: Error) {
    let failure = error as? ServiceError ?? ServiceError.invalidResponse
    report(failure)
}

// After
func handle(_ error: Error) {
    report(error)
}
```

Forwarding preserves the original type for the handler. Check the visible result for
an unfamiliar error too. If the handler skips it and the contract requires feedback,
use the established mapping for that case or flag the missing policy.

### Checking a batch twice

Before carrying a second list of identifiers into recovery, identify an item it
should exclude. If the operation requires every item to be ready and recovery covers
the whole current batch, filtering by the original identifiers adds a second selection
rule that can silently skip work.

```swift
// Before
func retry(_ items: [Item], sentIDs: [Int]) {
    for item in items where sentIDs.contains(item.id) {
        restart(item)
    }
}

// After
func retry(_ items: [Item]) {
    for item in items {
        restart(item)
    }
}
```

The second version has one source of membership. Check for changes during suspension,
including late callbacks. If recovery applies only to the submitted subset, preserve
its identity even when the controls were disabled.

### When a dependency already handles part of the flow

Trace one working consumer and the connected dependency's entry point. Identify which
conditions the caller supplies and which the dependency checks when the operation takes
effect. For example, a screen knows whether its data is eligible, while its presenter may
already handle visibility, measurement or scrolling. Add a caller-side check when it
expresses a distinct requirement or covers a demonstrated limitation, such as a target
that the container has yet to materialize.

When the request is to simplify a shared API, compare an ordinary consumer call site
before and after the change. Verify which arguments, casts or lookups the next
consumer can omit. A demonstration wrapper is useful when it owns app-specific policy.

If a renderer or coordinator switches on an element ID to recover copy or presentation
policy already known when building the scenario, pass that value from the declaration.
An identity lookup is appropriate when it resolves information only available at runtime,
such as the current bounds of a native control.

### Resuming interrupted work

When progress must survive interruption, specify the event that makes one unit of work
count: displaying it, confirming it, or completing the whole operation can each be correct.
Pick a reachable interruption between display and confirmation and state exactly what the
next entry should show. Trace the write and read to the same owner. A navigation boundary
can change which screen may resume without changing what the user has completed.
Before introducing another stored marker, check whether the existing owner supports the
requested timing, identity and scope. Keep independent domain outcomes separate.

## Reachability before defensive behavior

Apply E88 when proposing or reviewing recovery paths, duplicate handling, retries,
revalidation, persisted markers or other extra branches. Use a short causal trace:
**starting state → available action/external event → state writer → affected consumer**.
Read actual navigation and ownership: what screen is visible, which actions it exposes,
when it closes or suspends, and which callbacks or background owners can still mutate data.
A full-screen reader and an unrelated list are not simultaneously actionable merely
because both objects remain allocated. Conversely, a retained screen or a real background
writer may matter even when it is not visible; verify the mechanism before removing a guard.

An existing branch proves only that the code handles an input. It does not prove that a
normal user can produce that input. A manually edited database or an injected test fixture
also does not establish a supported production path. A source-level trace is sufficient
where clear; runtime reproduction is stronger evidence, not a mandatory extra gate for every
ordinary check. Keep contract validation and established network, cancellation and I/O errors.

Report the evidence accurately: **observed**, **reachable by source trace**, **explicitly
required**, or **hypothesis**. An explicit requirement may justify behavior without a current
producer; name it as such. Do not turn an unresolved requirement into an invented transition,
a hidden control or a new recovery policy. For a staged change, follow the [product decision workflow](screen-task-plan.md#resolve-product-decisions-at-each-stage). If a guard's scenario is unproven, neither invent a producer nor claim impossibility:
trace it or report the gap. Remove task-added speculative branches and their unused state,
helpers and callbacks together when their purpose is ruled out or withdrawn.

For a branch-wide review, compare the full diff against the agreed base, including working
tree and new files. Inspect the producers and callers of each material added fallback or
persisted state, not just the latest patch. The report covers only paths actually traced.

## Persisted data in an unreleased change

Apply E89: identify the supported released baseline first (`main` only if it represents
that baseline). Compare its real persisted schema/formats with the final branch state.
For a single unreleased schema change, use one final version step according to the storage
engine's convention; preserve migrations needed by supported releases. Do not add per-commit
migrations, compatibility decoders or cleanup of development-only records. A distributed beta
or another supported producer may justify compatibility, but establish that evidence first.
Data in a developer simulator does not by itself justify production migration code. Do not
silently reset that data or add downgrade support to make a local run pass.

## A view's private implementation

For a new public custom view, keep the public interface small and group implementation
parts below it (E82). `TopicsView` and `image` here illustrate placement, not project names:

```swift
public struct TopicsView: View {
    public init() {}

    public var body: some View {
        image
    }
}

private extension TopicsView {
    var image: some View {
        Image(systemName: "photo")
    }
}
```

Use the project's real asset accessor in production (C25). Stored inputs/property wrappers
belong to the main type: Swift extensions cannot add stored instance properties. An extension
adding protocol conformance cannot itself be marked private. Access-control and initialization
constraints are documented in [apple-guidance.md](apple-guidance.md).
