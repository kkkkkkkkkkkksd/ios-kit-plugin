---
name: improve
description: >
  Review code iterations and developer feedback in the current conversation to
  improve shared plugin guidance («разбери диалог и улучши правила плагина»).
  Also handle explicit Codex requests to install a published iOS Layout Kit
  update («обнови плагин iOS Layout Kit»).
---

For an installed plugin update, use only [release installation](releases.md).
A notification alone never authorizes installation. Requests to improve the kit's
rules or develop a new version are separate from installing a published release.

# Improve the plugin from a development conversation

Read the [conventions](../../rules/conventions.md) for rule ownership. The working
material is the current conversation and the code it refers to. The write destination
is the plugin's **source checkout**. Resolve it from the request or repository evidence
and read its contributor instructions. Treat the installed copy as a way to locate and
read the workflow. Keep consumer repositories read-only during this retrospective.
For an explanation or assessment alone, report lessons without editing the plugin.
Keep project-specific conventions in the project and suggest `docs` for those changes.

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

For each candidate, reconstruct the original goal, the choice the assistant made,
the developer's feedback and the retained implementation. Identify who chose the
original approach even when someone else wrote the patch. A question asking for
a rationale alone leaves the decision open.

- **Changed goal.** If the developer changes the required behavior, design or scope,
  judge the earlier version against the requirement in force at the time. Keep that
  change in the private ledger. Apply the same exclusion to independent developer
  edits and uncertain attributions.
- **Implementation feedback.** When the developer improves how the assistant met
  the same goal, follow the iterations through the final code. A developer can
  supply the replacement code. Compare the original and final call sites as well
  as the implementation. Identify what became simpler and what stayed unchanged.

Split mixed requests by decision. Apply the same test to examples and earlier findings.
Treat a supported code-style lesson as a contextual preference. State when it helps,
test it on a second feature and name a simpler case where it would add ceremony.
Look for an existing owner in the [engineering rules](../../rules/engineering.md), [anti-pattern catalog](../../rules/anti-patterns.md), task checklists and the skill that made the decision (for example [screen changes](../task/references/changes.md) or [debugging](../task/references/debugging.md)). Inspect
both the text and the route by which the relevant skill loads it. Attribute actual skill
execution only to observed invocations or resource reads. A correct rule can be present
yet unused, or simply inapplicable.

Write the smallest useful change in the source checkout. A missing decision belongs
in its owning rule or skill. A missed verification belongs in the relevant checklist.
A repeated identifiable failure can warrant a tiered entry in the existing anti-pattern
catalog. Link to the owner when another workflow needs it. If the guidance already
covers the decision and illustrates it where needed, record the match without
editing it. Leave product choices, concrete values, private identifiers and raw
transcripts out of distributed resources.

During an ongoing conversation, apply supported improvements as a working-tree diff in
the source checkout. Keep open questions in the private ledger for the next pass.
If the developer asks only to collect evidence, stop at the ledger.

## Illustrate implementation corrections

For each reusable lesson, ask what a developer could still implement incorrectly
after reading the rule. When the answer depends on how the code works or is
structured, add one short **Before / After** example beside the owning guidance.
This also applies when an existing rule left that choice unclear. Reuse or refine
an equivalent example. A needless variable rename, formatting change or simple
scope restriction needs only a written rule.

1. Trace both versions to the failed or rejected implementation and the solution
   actually retained. Keep their revision references in the private ledger. If
   either side is unclear, record the gap and skip the example.
2. State the triggering condition and consequence. Show the same operation twice
   in minimal Swift using only the standard library. Use neutral names and strip
   unrelated edits, project types, frameworks and dependencies. Preserve the
   cause, the final design and the coding style that resolved the issue. If the
   mechanism cannot survive that simplification, keep only the supported prose.
3. Explain why the final version works and where the choice applies. Keep the
   example illustrative within the rule's tier. A project's preferred syntax or
   architecture stays local.

For example, [E50](../../rules/anti-patterns.md) covers a loader whose single
state must keep showing content after success. Both versions use the same
nonthrowing fetch.

```swift
// Before
func load() async {
    state = .loading
    defer { state = .idle }
    state = .content(await fetch())
}

// After
func load() async {
    state = .loading
    state = .content(await fetch())
}
```

The deferred write erased the result on return. Transitioning directly to content
ends loading and keeps the result visible. An independent busy flag can still use
`defer` when every exit should clear it.

## Verify the result

Use the [retrospective checklist](../../checklists/improve-plugin.md). Replay one real
correction through the changed guidance, then try the counterexample. Compare the
previous and new decisions. Run the plugin's relevant checks and follow its local
refresh instructions. Verify the installed files if claiming installation.

Report the evidence for material decisions, which files changed and why, existing
guidance that sufficed, excluded local choices, verification performed and remaining
gaps. A replay that yields zero edits is a valid result.
