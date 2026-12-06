---
name: bug-fix
description: >
  Diagnose and fix a defect: wrong behaviour, a crash, a state that does not clear, a
  regression, something that worked before. Use when the user reports a symptom rather than
  asking for a change — "it does not work", "it crashes", "the empty state stays", "after X
  it breaks", "не работает", "падает", "починить баг", or pastes a QA ticket or a crash
  report. Not for adding or changing a feature: that is create-screen or update-screen.
---

Read [runtime.md](../../rules/runtime.md) for resource paths, repository access and verification.

# Fix a Bug

A defect is not a small feature. The work is mostly diagnosis, and the most common failure
is editing the place where the symptom is visible instead of the place where the wrong
decision is made. So: establish the failure, name the cause, fix the cause, prove it.

Preflight per [preflight.md](../../rules/preflight.md). Conventions per
[conventions.md](../../rules/conventions.md) — a fix follows the code it lands in, and a
defect is never a licence to modernise the file around it.

## 1. Establish the failure before reading code

Write down, in the report: the steps, what is expected, what happens instead, and where —
which screen, which state, which data. If the report does not say, ask; a fix for a failure
you cannot state is a guess dressed as a change.

Many defects only exist under a condition that the reporter did not think to mention: a
specific data shape (empty list, one item, very long text), a locale from
`PROJECT.LOCALES` or a right-to-left one, appearance, text size, a slow or failing network,
a second entry into the same screen, or a cold start. If the plain path works, vary these
before concluding anything.

Use the [reachability trace](../../rules/engineering.md#reachability-before-defensive-behavior)
(E88) before introducing a fallback: name the action or writer that can produce the state.
If runtime reproduction is unavailable, distinguish a concrete source-level cause from a
hypothesis and state the missing runtime verification. Do not proceed to a speculative fix.

## 2. Find the cause, not the first place it shows

Read the whole path from the entry point to the observable effect — what changes state, who
writes it, in what order — before editing anything. Then **name the cause in one sentence,
with `file:line`**, in the report.

Treating the symptom is banned (E39): no added delay, no retry loop, no forced redraw, no
extra reset that happens to hide it. If a value arrives late, the data flow is wrong; if a
state persists, something does not clear it; find that.

Where the cause is a missing case rather than a wrong line, say which case: an unhandled
state, an unconsidered order of events, a boundary the code never met.

Hold at most two candidate causes at a time, and for each name the observation that would
rule it out. Never change both to see which one mattered: a fix that lands with the cause
unidentified is indistinguishable from a coincidence, and it will come back.

## 3. When the cause does not show itself: instrument, do not guess

If reading the path does not settle it, **stop editing.** Trying candidate fixes to see which
one helps is the most expensive way to debug: each attempt changes the system you are still
trying to understand, and a fix that works for an unknown reason is a coincidence you will
meet again.

Instead, collect the data:

1. **Pick the decision points, not every line.** Along the path from entry to symptom, name
   the three to six places where state changes hands: the input that starts it, the response
   that arrives, the mapping, the write that sets state, the read that renders it. More than
   six means the path is not understood yet — narrow it first.
2. **Log through `PROJECT.LOGGER`.** Raw printing is banned (E41) and the style guard blocks
   it in added lines, so instrumentation that uses it cannot even be written. If
   `PROJECT.LOGGER` is `n/a`, say so and use whatever the project reads instead.
3. **Log decisions, not presence.** A line proving the code ran is nearly worthless. Record
   the values a branch depends on, state before and after, order and which thread or actor,
   and the identity of the object where two instances may be confused. Tag every line with
   the same short marker so the run can be filtered out of everything else.
4. **Hand over a collection script.** Short, numbered, no prose: how to run, what to tap in
   what order, what to wait for, where the output appears, how to filter it by the marker,
   and what to send back. Assume the person doing it will not read anything longer.
5. **Read the result against the hypotheses.** Say which candidate it eliminates and which it
   supports. If it eliminates every candidate, the instrumentation was in the wrong layer —
   move it one layer up towards the source of the data, rather than adding more lines where
   you already looked.
6. **Remove the instrumentation and restore temporary logger configuration before delivering**
   (E41), unless a line turns out to be logging the project genuinely wants — then it stays deliberately, at the project's level and phrasing,
   and you say which lines those are and why.

A defect that needs a second collection round is normal. A defect that has had three
speculative fixes is a diagnosis that never happened.

## 4. Decide which layer owns the fix

The fix belongs where the wrong decision is made, not where it becomes visible. A view
rendering stale data is rarely a view bug. If the cause is outside this repository — in a
component shared with other consumers (`PROJECT.SHARED_LIB_SOURCES`) — do not patch it
locally: name the consumers, fix it at the source, raise the pin here, and say so.

If the cause sits in non-view code, the fix follows the `data-layer` role of
`PROJECT.DOC_MAP`; the ban list applies the same way, but the styling entries do not.

## 5. The smallest fix at the cause

Nothing renamed, moved, extracted or modernised on the way past (E43). No neighbouring
defect fixed silently. If the correct fix cannot be made without a refactor, describe the
refactor and ask instead of doing it.

If the cause is a missing state or a missing case, add it the way this project expresses
states (`PROJECT.PAGE_STATE`, `PROJECT.ERROR_ENTRY`), not with an ad-hoc flag.

## 6. Prove it

Re-run the steps from step 1 and state what you observed. Where the project can verify more
cheaply than by hand — a test, a lint or dead-code pass, one of `PROJECT.EXTRA_CI_GATES` —
run it and report the result. A check you could not run is reported as **not run, with the
reason**; never as passed, and never as "should be fixed now".

If the defect is the kind a test can hold — a decision in a view model, a mapping, a state
transition — add or extend that test. Where the project routes test work to a skill or agent
of its own (`PROJECT.PROJECT_SKILLS`), follow that workflow's scope. Otherwise use
[update-test](../update-test/SKILL.md) for adapting existing coverage and
[create-test](../create-test/SKILL.md) for authorized missing regression cases, following
the shared family-selection and coverage-gap consent rules. Reuse the evidence in this
task; a unit assertion does not replace required UI proof.
When the project has no maintained tests, use
[temporary verification](../../rules/testing.md#temporary-tests-when-the-project-has-no-tests)
for complex behavior and remove only its task-owned artifacts before any commit/MR;
an explicit user request for permanent tests retains those tests.

For a reactive/lifecycle regression, cover the relevant event sequence at the actual
owner: success, refresh with previous content/cache, failure and return/cancel as applicable.
A copied or extracted handler in a test host is a diagnostic probe, not a regression test
of the owner's subscriptions, lifecycle or navigation. Report that limit and apply the
evidence/status criteria in [runtime.md](../../rules/runtime.md#verification).

## 7. Regression and spread

Two sweeps, both reported:

- **The states you did not intend to touch** — content, loading, empty, error, and the path
  that shares the code you changed. Name what you re-checked and how.
- **The same defect elsewhere.** Grep for the pattern that caused it. If it occurs in other
  places, list them with `file:line` and **fix nothing extra without asking** — the list is
  the deliverable, the sweep is a separate task.

## 8. Verify

Walk [bug-fix.md](../../checklists/bug-fix.md). If the fix touched a screen, walk
`layout-core.md` as well; where a section does not apply because the change is not in view
code, say so rather than ticking it.

Finish with [code-review](../code-review/SKILL.md) on the task-owned fix, including non-UI fixes. Reuse the regression evidence above.
