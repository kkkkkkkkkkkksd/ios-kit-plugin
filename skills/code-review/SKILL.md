---
name: code-review
description: >
  Review iOS project code in a branch, task, commit or working diff, including another
  developer’s changes. Use for code and iOS layout review, including “ревью ветки”,
  “проверь чужую задачу” and “проверь вёрстку”. Run as the final review for
  create-screen, update-screen, add-component and bug-fix.
---

# Code Review

Read [runtime.md](../../rules/runtime.md). In standalone mode, report findings first and
edit only when the user requests fixes. In an implementation workflow, run this review
before reporting completion, fix issues introduced by the task and repeat affected checks.

If the request also calls for implementation that has yet to happen, use
[create-screen](../create-screen/SKILL.md) for a new screen, [update-screen](../update-screen/SKILL.md)
for changes to an existing screen, [add-component](../add-component/SKILL.md) for a reusable view,
or [bug-fix](../bug-fix/SKILL.md) for a reported defect. Apply this review to the resulting diff.
When the user wants coaching, follow [mentor](../mentor/SKILL.md) and use the review criteria for feedback.

## Establish the scope

- For a named commit or range, inspect that exact change. For a branch or task use the
  requested target branch, or infer and state the base from local integration refs/history.
  Use the merge base (for example `git diff BASE...HEAD`), even with a clean working tree.
  A tracking ref for the same feature branch is not its integration base. Ask about the
  base only when plausible choices materially change the review.
- Inspect status, staged/unstaged changes, deletions and relevant untracked files. For a
  branch review with pending task edits, compare the final tracked tree with the merge base
  and read new files separately. Distinguish pending edits from committed changes. A final
  pass after implementation covers task-owned changes and their affected callers.
- Use the checkout that owns the code and locally available task context. Open external
  tickets only when within the user's requested scope.

## Required review of the diff

1. Trace changed behavior through production entry points and dependencies. For each
   material edge case, apply the [reachability and release-baseline rules](../../rules/engineering.md#reachability-before-defensive-behavior).
   Identify the starting state, who can enter it (including session, permissions and feature
   gates), the available action or real external event, the state writer and the observable
   result. For a non-UI path, follow the service caller, job, callback or supported stored
   format. Record whether the scenario was observed, traced in source, explicitly required
   or remains a hypothesis. When a path is ruled out, cite what prevents it.
2. Check project code style on every review. Read the mapped `code-style` and `project-notes`
   roles, the relevant formatter/linter configuration and the nearest comparable implementation.
   Use the recorded examples under [conventions.md](../../rules/conventions.md). Re-survey only
   a missing, stale or contradicted convention. Cite the actual policy or precedent and its
   scope for each style finding. Identify personal preferences as suggestions.
3. Check correctness, regressions, failure handling, scope and affected tests. Run applicable
   project gates or give the concrete reason a gate was unrun. For tests, use the relevant
   criteria in [testing.md](../../rules/testing.md). Reviewing tests does not request test creation.
4. For production UI, also complete the UI checks below. For a service, storage or build
   change, use the corresponding project owners and checks. Mixed diffs receive both passes.

### UI checklist

Run [preflight.md](../../rules/preflight.md) for the roles touched by this change.
For a branch, run `hooks/codex-runtime.py check --project <checkout> --base <target-ref>`
from the plugin with Python 3. It scans the final tree against the merge base and includes
untracked Swift files. For an isolated historical commit, inspect that revision’s patch;
the working-tree scanner reads the currently checked-out source.

1. [conventions.md](../../rules/conventions.md) — which tier each rule is, and how a
   convention is established in this codebase.
2. Select applicable sections using the scope guide in
   [layout-core.md](../../checklists/layout-core.md), then applicable items of `create-screen.md`,
   `update-screen.md`, `add-component.md` or `bug-fix.md` by what the diff contains.
   More than one may apply; a narrow change does not require a full-screen audit.
3. [anti-patterns.md](../../rules/anti-patterns.md) — the ban list, cited by id.
4. The `bindings` role of `PROJECT.DOC_MAP` for the real value behind every key a check cites —
   `n/a` retires its check per `conventions.md`, except gate and run-time items, reported
   `run / not run because` — plus `PROJECT.REVIEW_RULES` on the terms `reading-order.md` sets.
5. Relevant [Apple guidance](../../rules/apple-guidance.md) and the project's adopted UI
   mappings in its design-system/component documents. Check changed UI against verified,
   applicable declarations (C20, C64, C71), without inventing mandatory SDK replacements;
   inspect same-file
   view helpers and static/initializer responsibilities (E82-E84). These are contextual
   review checks, not unconditional scanner failures.

### Mechanical sweep

Cheap greps over the changed source files only: the set the hook blocks, plus the grep items of
sections 3-5 of `checklists/layout-core.md`, which own the wording and the key behind each —
C22-C26, C31, B11, B14, B16, E40-E42, E48, E53, A62, A63, and file length against
`PROJECT.FILE_LINE_LIMIT`. Four of them no hook checks at all, so run those by hand even where
hooks run: a copy key added locally where `PROJECT.STRINGS_SRC` is external (C31), a channel beside
`PROJECT.OUTPUT_CHANNEL` / `PROJECT.CONTROLLER_CHANNEL` (B11), and both import directions (A62,
A63). Exempt `PROJECT.TOKENS_DIR`, skip `PROJECT.GENERATED_DIRS` and test targets, matching skip
paths by path component, not substring.

### Tools and judgement

6. **Run `PROJECT.LINT_CMD`** with the project's configs, plus every `PROJECT.EXTRA_CI_GATES`
   item this diff can break — snapshot tests, locale coverage, dead-code pass — each reported
   `run / not run because`, never as passed by default.
7. **Read the diff** for what greps cannot see: each visual element maps to something found in
   `PROJECT.COMPONENT_SOURCES` and nothing existing was re-implemented (C20); the contract
   holds for this screen's shape — one entry at `PROJECT.INPUT_ENTRY`, only the channels that
   shape legitimately has, no service call or transition from a view (B7-B11); the files match
   `PROJECT.SCREEN_FILE_SET` for that shape, none extra and none missing (A2); every
   `PROJECT.NAV_WIRING` point exists and the path from the calling screen to the registration
   is complete; untouched states still behave; nothing is present that the task did not ask
   for (E43). For a new entry into an existing screen, apply the
   [route comparison](../../checklists/update-screen.md#c-transition-and-gates) to its onward transitions.
   Review added recovery branches and persisted state through the reachability
   and release-baseline checks in [engineering.md](../../rules/engineering.md#reachability-before-defensive-behavior)
   (E88/E89). Distinguish a handled input from a reachable flow; include callers and writers
   outside the diff when they are the evidence for an added guard.
8. **Measure the change against an adopted policy or the relevant local convention.** Cite
   the policy and its scope when explicit; otherwise establish the relevant local pattern
   per `conventions.md`, using a live census or counts when needed. Flag a foreign idiom
   and a conversion of untouched code; do not treat intentional new-code policy as drift.

## Report

Lead with actionable findings in severity order. Give a file/line, the trigger, consequence
and supporting evidence. Cite a rule ID when one applies. If no issues were found, say so
and name the scope and remaining verification gaps. For a branch, identify the base and
whether pending changes were included. For hypothetical risks, identify the missing evidence.
For UI and test work retain the checklist headings and evidence criteria in [runtime.md](../../rules/runtime.md).
For a production-only non-UI fix, use `Code review: verified` or `Code review: incomplete`
with the same evidence standard. A short review can be a few sentences.
