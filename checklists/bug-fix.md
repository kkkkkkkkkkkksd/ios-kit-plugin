# Bug Fix Checklist

Report in the two forms `layout-core.md` defines. If the fix touched a screen, run
`layout-core.md` too; where one of its sections does not apply because the change is not in
view code, say that instead of ticking it.

## A. Diagnosis

- [ ] The failure is stated: steps, expected, actual, and where — or explicitly reported as
      not reproduced, with what would be needed.
- [ ] Conditions varied before concluding: data shape, `PROJECT.LOCALES` and right-to-left,
      appearance, text size, failing network, repeat entry, cold start — as relevant. Say
      which you varied.
- [ ] The cause is named in one sentence with `file:line`, and it is a cause, not the place
      the symptom appears.
- [ ] No symptom treatment added: no delay, retry, forced refresh or extra reset that hides
      it (E39).
- [ ] The layer that owns the fix was chosen deliberately; a cause outside this repository
      was routed to its source (`PROJECT.SHARED_LIB_SOURCES`), not patched locally.

## B. Scope

- [ ] The diff contains only what the cause requires (E43).
- [ ] No incidental renames, moves, extractions or migrations. When the fix requires
      moving a member, compare its old and new declarations. Keep its name if it still
      describes the same role and fits the destination. Check that existing callers get
      the same result for the same input unless the fix requires a change (E43, E88).
- [ ] A missing state or case was added through `PROJECT.PAGE_STATE` / `PROJECT.ERROR_ENTRY`,
      not an ad-hoc flag.
- [ ] Where the correct fix needed a refactor, the refactor was described and asked, not done.

## C. Proof

- [ ] The reproduction steps were re-run and the result stated — or reported as not run, with
      the reason.
- [ ] If the fix changes which callers share an object, trace when each affected caller
      first obtains it. For a runtime comparison, exercise the entry points that create
      those callers and compare object identities within the same process. Name the
      callers actually observed on each revision.
- [ ] Cheaper verification the project offers was run: tests, `PROJECT.LINT_CMD`, the
      relevant `PROJECT.EXTRA_CI_GATES` — each reported as run with its result, or not run
      with its reason.
- [ ] A test was added or extended where the defect is testable, or handed to the project's
      own test workflow (`PROJECT.PROJECT_SKILLS`).
- [ ] If complex behavior was checked with temporary tests because maintained tests are
      absent, actual execution/results and scoped cleanup before any commit/MR are
      reported under `rules/testing.md`; no existing tests were deleted (T17).
- [ ] Evidence exercises the actual owner/lifecycle relevant to the defect; extracted or
      copied-method probes are labelled as diagnostic evidence. Missing acceptance-critical
      runtime evidence results in `Layout checklist: incomplete` (`rules/runtime.md`).

## D. If diagnosis stalled

- [ ] No speculative fixes were tried in place of diagnosis; at most two candidate causes were
      held at once, each with the observation that would rule it out.
- [ ] Instrumentation went to the decision points (three to six), through `PROJECT.LOGGER`,
      recording the values a branch depends on rather than the fact that code ran, and tagged
      with one marker.
- [ ] A numbered collection script was handed over: how to run, what to tap in order, where
      the output appears, how to filter it, what to send back.
- [ ] The result was read against the hypotheses: what it eliminates, what it supports.
- [ ] Temporary instrumentation was removed, or the lines kept were named as deliberate
      logging at the project's level.

## E. Regression and spread

- [ ] States not intended to change still behave — content, loading, empty, error — and the
      path sharing the changed code was re-checked. Name what you checked and how.
- [ ] The pattern that caused the defect was grepped for elsewhere; occurrences listed with
      `file:line`.
- [ ] Nothing beyond the reported defect was fixed without asking.
