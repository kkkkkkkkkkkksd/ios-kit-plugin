# Testing: contracts, boundaries and evidence

Read [conventions.md](conventions.md) first. This workflow applies to test creation and
extension on the Apple platforms the repository supports. It supplies quality criteria;
the repository supplies frameworks, targets, construction, isolation and commands. Neither
a DI system, a mock generator, a UI architecture nor a specific assertion library is required.

## Read and discover only what the task needs

Read the local agent instructions, `PROJECT.DOC_MAP.project-notes`, the `testing` role and
the relevant entries in the bindings document when present. Project-local testing skills
in `PROJECT.PROJECT_SKILLS` retain precedence for their stated scope. Read section T of
[anti-patterns.md](anti-patterns.md); apply engineering/placement rules to any production
changes, without imposing screen-module rules on test helpers.

## Workflow scope

The public workflows are [create-test](../skills/create-test/SKILL.md) for new coverage
and [update-test](../skills/update-test/SKILL.md) for adapting existing coverage to a code
diff/commit. Unit, UI, snapshot and performance each have their own mechanics and checklists.
Select [performance measurement](../skills/create-test/references/performance/workflow.md) for
a concrete cost or resource contract. If a project's testing guide names the former
`create-performance-test` skill, use `create-test` for the measurement and `update-test`
for diff-driven updates of existing benchmarks.

Carry the user's requested behavior, families and exclusions into nested workflows.
Explicitly named families form an allowlist: "only snapshot" never authorizes unit/UI
creation, even when those suites exist or seem useful. Without a named selection,
`create-test` uses the existing families relevant to the behavior; it may select several,
but does not introduce an absent family or unrelated assertions by default. Additional
coverage outside scope can be suggested once with a reason, not implemented without consent.

`update-test` checks presence before writes or documentation offers. With no maintained
tests it makes no files/config/docs changes, starts no temporary verification, does not
call `create-test` and reports a no-op. When tests exist, map changed contracts to real
assertions: update covered behavior, run unchanged relevant cases, and ask once whether
to invoke `create-test` for uncovered behavior. A nearby suite is not proof of coverage;
adding a case or parameter row for an uncovered contract is creation even in an existing
file. Explicit user authorization already given for that creation suffices. Continue
covered work while awaiting an answer; silence or a decline never authorizes creation.
Task-owned tests deliberately created as temporary verification do not establish
maintained coverage or activate a maintained screen handoff; use their recorded intent.

### Screen handoff

After implementation and relevant generation, both screen workflows perform the scoped
test handoff before final review; it is not conditional on CI already having a test gate.
Pass the task-owned production diff, behavior and family restrictions, not unrelated
pre-existing changes or an unconditional request for every family.

| Completed work / project state | Handoff |
|---|---|
| New screen, maintained tests exist | Invoke `create-test` for relevant new screen contracts using applicable existing families and the user's allowlist. Run `update-test` for changed existing/shared contracts when needed; reuse newly created coverage instead of asking twice |
| Existing screen change, maintained tests exist | Invoke `update-test` for the scoped diff. It adapts actual coverage and asks about invoking `create-test` only for gaps not already authorized |
| No maintained tests | Skip maintained test creation/update and report the absence. Do not bootstrap a family or turn this handoff into a temporary-test run |
| Presence unresolved | Finish the read-only inventory or report the unresolved fact; do not assume presence/absence or invent a harness |

An explicit user request to create tests or establish a missing family overrides the
default no-bootstrap branch within its scope. An explicit request to omit test work also
governs the handoff. Project-specific workflows retain ownership of their scope while
honoring these selection and consent limits. Reuse evidence and a declined/pending offer
through nested calls; do not ask about the same coverage again.

Temporary tests required during complex feature development in a project without tests
remain a separate implementation-time policy below. The end-of-work screen handoff and
`update-test` do not initiate it, create a maintained suite, or repeat completed checks.

## Documentation and results

TESTING.md and linked family guides hold current facts/policy, not a growing run log.
Report actual commands/results in the task response and keep raw runner artifacts ignored.
Retain selected dated reports only under the project's adopted reporting policy or user
request; see [project-documentation.md](project-documentation.md#current-test-guidance-and-execution-records).
Never append every retry to the entry guide or mistake recorded numbers for a baseline.

## Targeted preflight

The `testing` role points to the required project `TESTING.md` entry document. It links
existing detailed guides and states `PROJECT.TEST_PRESENCE`; read its AI verification
policy before complex functional development and before committing or opening/updating
an MR. Older projects without this file remain usable: derive facts and offer the required
entry document through `create-docs`, without blocking useful implementation on paperwork.

Use this targeted preflight instead of the layout preflight for test-only work:

1. Locate the real owner and its callers. State the input/action, observable result and
   boundary the test must exercise. Inspect nearby tests and their helpers before choosing
   a test family. A folder named UI or a test importing a view framework is not a test level.
2. Inspect manifests/project files, resolved dependencies, shared schemes/test plans, task
   scripts and relevant CI jobs. Establish `PROJECT.TEST_TARGETS`, `TEST_STACK` and
   `TEST_COMMANDS`: platform, host, source/resource membership, framework version, discovery,
   filters, destination and execution settings. A dependency's presence proves no target uses it.
   Establish `TEST_PRESENCE` from actual first-party tests, including local packages/scripts;
   exclude dependency tests, examples, known temporary probes and planned/empty targets. A missing family is not
   project-wide absence, and unavailable evidence is unresolved rather than absent.
3. Read the support actually used by neighbouring tests: `TEST_SUPPORT`, `TEST_ISOLATION`
   and `TEST_ASYNC`; for UI, `UI_TEST_SETUP` and `UI_TEST_SELECTORS`; for snapshots,
   `SNAPSHOT_ENVIRONMENT` and `SNAPSHOT_BASELINES`; for performance,
   `PERFORMANCE_ENVIRONMENT` and `PERFORMANCE_BASELINES`. Read the real production declarations
   behind the subject and substitution points. Do not infer an API from its name.
   When the developer names a reference implementation, trace one actual test from its
   test method through the shared helper to the assertion. Reuse the applicable parts;
   if a different host or test level needs an adapter, identify that specific boundary.
4. Derive missing facts from the current repository and cite the evidence. Missing documents
   do not block work. Apply the once-per-task documentation offer in
   [preflight.md](preflight.md#on-a-gap), without requiring UI bindings or hook configuration.
   A documented absent test family is not missing documentation.

When a requested family has no runnable target/harness, first establish the platform,
source of build configuration, compatible framework and smallest necessary setup. A request
to create tests includes ordinary target membership/fixtures and minimal reversible setup.
Do not introduce a dependency, new test architecture or broad production redesign merely
because it appears in an example. If a material choice remains unresolved by the request,
policy and code, ask the one question that settles it; continue independent discovery.
If execution tools are unavailable, preserve useful source work and report unverified setup.
This setup procedure applies only to authorized creation, never to an `update-test`
no-op or an unapproved coverage gap.

## Temporary tests when the project has no tests

When `PROJECT.TEST_PRESENCE` is confirmed absent, AI development of complex functionality
must include temporary tests. Complex means interacting decisions/invariants, multi-step
state, asynchronous/concurrent work or consequential persistence/network effects whose
correctness needs execution evidence. A routine copy/style edit does not trigger this
policy. Record the active policy in project `TESTING.md` and the root AI entry point
during documentation setup; follow it from implementation workflows too.

1. **Choose and inventory.** State the contract/cases and choose the smallest runnable
   boundary from the table below. Reuse available tools and real production modules or
   sources; a copied algorithm or approximate screen remains only a diagnostic probe.
   Before creating files or changing configuration, record the task-owned temporary
   tests, fixtures, runner/target, references and output locations in task context, plus
   any setup hunks that must later be removed. Prefer disposable locations where the
   build permits them. Do not install a permanent framework or redesign production merely
   to provide temporary verification.
2. **Run and resolve.** Follow the relevant test-family workflow and meaningful assertions,
   with controlled inputs and independent resources. Confirm actual executed cases and
   outcomes, fix discovered defects and rerun affected checks. Preserve the command,
   environment, result and tested production revision/diff in the task report. If the
   harness cannot run or a defect remains, report incomplete verification rather than
   treating source inspection, compilation or deletion as a passing test.
3. **Remove before delivery.** Before creating any commit or opening/updating an MR,
   remove the inventoried temporary tests and all task-owned verification-only fixtures,
   runners, references, generated outputs and configuration/dependency/target changes.
   Restore only the setup hunks introduced by this task, preserving existing tests and
   unrelated user changes. Never commit temporary artifacts first and remove them later;
   never clean by deleting an entire test directory or resetting the checkout.
   Useful diagnostics may be retained outside the versioned project or summarized in
   the task report; this does not permit retaining temporary test code or setup.
4. **Check the final state.** Inspect working-tree and staged changes for remaining
   temporary artifacts or broken test-target references; run relevant final build/lint
   checks. Removing the harness does not invalidate evidence for unchanged production
   code, but any later production change requires affected verification again. Report
   temporary verification and cleanup explicitly; no maintained regression coverage is
   claimed after removal. Missing cleanup or critical execution remains incomplete.

An explicit user request to add permanent tests or establish maintained testing
infrastructure takes precedence: keep those tests and update the surveyed presence.
A standalone request to create tests normally requests maintained tests unless temporary
checks were specified. Calling a test skill to verify a feature does not by itself turn
temporary checks into a request for permanent infrastructure. This policy never authorizes deleting existing
tests or rewriting team instructions that conflict with it; report a real policy conflict.

## Choose a boundary that can prove the contract

| Required evidence | Usual test boundary | What it cannot establish alone |
|---|---|---|
| A decision, mapping, state transition, error or side-effect policy | Unit of production behavior, with controlled collaborators as needed | OS event delivery or a complete user journey |
| Real serialization, persistence or cooperation of components | Focused integration with disposable resources | Behavior of a remote service replaced by a fixture |
| User actions, navigation, accessibility exposure, keyboard or lifecycle delivery | App/UI runner and a controlled scenario | Pixel/layout equivalence unless compared separately |
| Rendered appearance of a real component/screen/state | Snapshot using the production renderer and a reviewed reference | Interaction, VoiceOver usability or business correctness |
| Latency, throughput or resource cost of a defined operation | Performance measurement with consumed/correct output, controlled interval and explicit baseline status | A collection-only run does not establish a regression gate; microbenchmarks do not establish app responsiveness |

Use the cheapest boundary that actually proves the requirement. Combine families when a
task needs distinct evidence; avoid repeating the same assertion across levels without a
reason. A screenshot attached to a UI test is diagnostic evidence until an assertion compares
it against a defined reference. An accessibility tree assertion checks only what it asserts;
it is not an accessibility audit.

## Plan cases before construction

Make a small case table: condition → action → expected observable result → forbidden effect,
where relevant. Include the meaningful success, failure, guard and boundary cases the task
can break, rather than a fixed number of tests or a coverage percentage. A regression case
must distinguish the defect from intended behavior. Derive expected values from requirements,
known examples or independent fixture data; do not compute the oracle with the algorithm
under test. Parameterize independent cases only when it keeps failures understandable.

Apply the [reachability check](engineering.md#reachability-before-defensive-behavior) (E88)
to cases used to justify new production behavior. A fixture with duplicate records or an
artificially reordered callback tests that input; it does not establish that the application
can produce it. Derive upgrade fixtures from a supported released format (E89). This does
not exclude malformed-input tests at a real validation boundary.

Construct the real subject through existing seams: values, initializers, closures, protocols,
factories or the project's assembly mechanism. Do not require any one of them. Use real cheap
collaborators where their behavior belongs to the contract; substitute uncontrolled effects.
Keep decisive inputs visible at the test call site. Put a one-use double beside its consumer;
reuse support when it already exists or has real consumers. An unconfigured substitute must
not silently supply success for an interaction the scenario is meant to check.

## Own state and time

- Each test and parameter case owns its mutable doubles, fixture data and resources. Give
  files, databases, preferences and servers separate namespaces/locations as needed. Seed
  initial state deliberately; restore external overrides and clean test-owned resources on
  success, failure and cancellation. Never delete a developer's application data to reset a test.
- A teardown reset of a process-wide singleton does not isolate concurrent tests. Use an
  existing scoped override where supported, or document and narrowly contain genuinely
  unavoidable serialization. Follow the target's actor/thread contracts, not blanket isolation.
- Control dates, time zones, randomness, identifiers and external effects when they affect
  results. Fixed data is usually simplest; record a random seed if variability is intentional.
  A dedicated integration/E2E environment can use real services when that boundary is the
  explicit purpose; identify its data ownership and execution constraints.
- Wait for an observable condition with a bounded deadline, or drive a supported virtual
  clock/scheduler. A timeout is a failure guard, not a synchronization mechanism. A sleep or
  repeated scheduler yield does not establish that work reached the intended state.
- For asynchronous work, establish subscription/start before releasing the event. Await
  the assertion and completion; propagate child-task failures to the runner. Own and stop
  tasks, streams, observers and servers, including on early assertion/setup failure; release
  test-held gates and cancel/join owned work with a bounded failure path. Verify readiness
  results before dependent operations: a nonfatal assertion does not make later indexing
  or force access safe. Use a gate/handshake to establish required overlap;
  never rely on task scheduling luck. Assert absence after a defined completion/window,
  not immediately before deferred work could execute.
- When relevant, deliver older work after a newer request, cancellation or owner stop and
  assert the resulting state/effects. Merely counting cancellation calls misses late delivery.
  Do not add a clock or coordinator to production unless the task needs that seam.

## Execute, review, report

Add tests and resources to the real build source and enabled scheme/plan. Regenerate only
through the applicable `PROJECT.REGEN_CMDS` entry. Use the repository's wrapper when it owns
setup, result collection or environment. Run the narrowest meaningful selection, then the
affected suite/gates proportionate to the change; repeat after relevant changes or failures.
Investigate unexpected nondeterminism with a targeted repeat/ordering/parallel check when
it can resolve the uncertainty; do not run endless retries to obtain a green result.

Inspect relevant setup/reset/teardown scripts before invoking them. Use per-run output
paths where concurrent runs could overwrite diagnostics, and stop only processes/resources
the test harness owns. An occupied port is not permission to kill its listener; a missing
tool is not a reason for a test helper to install it globally without the applicable setup
authorization. Verify failed assertions propagate through wrappers/CI rather than assuming
that a present job is a required passing gate.

Inspect the runner output/result bundle for discovered and executed tests, skips, failures
and exit status. A successful build, zero matching cases, a disabled target or a snapshot
recording run is not a passing comparison/test run. Retain useful diagnostics on failure;
distinguish build/setup failure from a failed behavioral assertion. For a regression, show
the test detects the old defect when practical without damaging unrelated work; otherwise
state the discriminating assertion and the limit of the evidence.

A UI journey that reaches the next screen establishes navigation. If the reported
defect is visual, observe the property that distinguishes the old and expected
result: neighboring controls for a highlight's bounds, or frames *during* a motion
defect. A final screenshot can verify the resting state only. For a failed UI test,
identify the last successful setup action and the first failed action or assertion.

Review [testing-core.md](../checklists/testing-core.md) plus the selected family's checklist.
Resolve violations introduced by the implementation. Test-only work uses this review, not
`code-review`; production UI changes also require the applicable layout review. Existing
style hooks skip configured test paths and do not enforce test quality or baseline review.

Finish with `Test checklist: verified` only when applicable acceptance checks ran against
the final relevant code with evidence and no critical verification remains missing.
Otherwise use `Test checklist: incomplete`. Report the contract/boundary, changed tests and
fixtures, actual command and environment, executed selection/count and outcome, baseline
changes if any, and unrun checks with reasons. Keep the report proportional; a checklist
heading alone proves nothing. Mixed UI/test tasks retain both reports, reusing valid evidence.
For a read-only no-tests/no-change outcome, report the scope and reason for skipping;
no checklist heading or passing test run is claimed. A pending/declined creation offer is
reported as a coverage gap; it does not itself prove that critical behavior was verified.

For concrete patterns without framework-specific APIs, read
[testing-examples.md](testing-examples.md) when choosing cases or diagnosing a weak test.
