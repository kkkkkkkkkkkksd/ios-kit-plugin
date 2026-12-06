---
name: improve
description: >
  Review code iterations and developer feedback in the current conversation to
  improve shared plugin guidance. Use for “improve plugin” or «разбери диалог
  и улучши правила плагина».
---

# Improve the plugin from a development conversation

Read the [conventions](../../rules/conventions.md) for rule ownership. The working
material is the current conversation and the code it refers to. The write destination
is the plugin's **source checkout**. Resolve it from the request or repository evidence
and read its contributor instructions. Treat the installed copy as a way to locate and
read the workflow. Keep consumer repositories read-only during this retrospective.

## Reconstruct the iterations

1. Freeze the scope before starting (thread, first and last item, unavailable pages).
   Read all pages, including steering messages inside turns. Use public messages,
   tool results and repository evidence. Attribute a rationale only when stated publicly.
2. **Inventory before selecting lessons.** Walk the timeline for edits to code, tests,
   examples, assets and documentation. Include abandoned versions and reverts. Use one
   row per identifiable revision of a deliverable. Group commands preparing and applying
   the same revision; split a new attempt after a failed check, correction or change of
   approach, even inside a single turn. Keep a separate list of uncertain candidates
   and excluded operations with reasons. Discussion, read-only inspection, build and
   publication alone do not introduce a revision. A message describing a change with a
   missing patch can still establish an iteration. Check these messages against the tool
   inventory, including edits made by helpers or in temporary working copies.
3. For each row, record its chronological ID, requirement at the time, the actual edit,
   subsequent **relevant** developer response and what happened to that version. Link
   evidence for each finding. Distinguish correction, changed requirement, explicit
   retention, verified final code and no relevant response found. A successful command
   proves execution only. Do not assign the next message to every edit in that turn.
4. **Before marking a row partial, reconstruct its local history.** Follow the
   [evidence procedure](coverage.md#reconstructing-a-revision) for each unresolved
   revision, including when there is no separate commit. On a rerun, take the
   unresolved IDs from the previous ledger and reconcile that same set at the end.
5. Use the [coverage ledger](coverage.md) to classify every row and calculate coverage
   before grouping recurring decisions. Return the inspectable ledger alongside the
   summary, outside the distributed plugin. Report open history boundaries and ambiguous
   candidates. Repeat the inventory if uncovered revisions surface during analysis.

## Decide what to change

For each correction, identify the decision a different developer could make differently
next time. Check whether the original requirement changed. Try the candidate on a
second, different feature and give a case where it should *not* apply. Look for an
existing owner in the [engineering rules](../../rules/engineering.md), [anti-pattern catalog](../../rules/anti-patterns.md), task checklists and the skill that made the decision (for example [update-screen](../update-screen/SKILL.md) or [bug-fix](../bug-fix/SKILL.md)). Inspect
both the text and the route by which the relevant skill loads it. Attribute actual skill
execution only to observed invocations or resource reads. A correct rule can be present
yet unused, or simply inapplicable.

Write the smallest useful change in the source checkout. A missing decision belongs
in its owning rule or skill. A missed verification belongs in the relevant checklist.
A repeated identifiable failure can warrant a tiered entry in the existing anti-pattern
catalog. Link to the owner when another workflow needs it. If the guidance already
works, record the match without editing it. Leave product choices, concrete values,
private identifiers and raw transcripts out of distributed resources.

## Verify the result

Use the [retrospective checklist](../../checklists/improve-plugin.md). Replay one real
correction through the changed guidance, then try the counterexample. Compare the
previous and new decisions. Run the plugin's relevant checks and follow its local
refresh instructions. Verify the installed files if claiming installation.

Report the evidence for material decisions, which files changed and why, existing
guidance that sufficed, excluded local choices, verification performed and remaining
gaps. A replay that yields zero edits is a valid result.
