# Reviewing edit coverage

Keep a private chronological ledger in any readable format. One row contains a
revision ID, turn/item references, original request, change evidence, feedback
or its documented absence, disposition and evidence for the disposition. For a
partial row name the specific missing evidence. Use these exclusive statuses:

| Status | Evidence |
| --- | --- |
| Full | The original change, review of subsequent relevant feedback, and disposition are supported. If nobody commented on the revision, record the scope searched and verify its disposition independently. |
| Partial | The revision was examined, but at least one of those links is missing or ambiguous. |
| Unexamined | The revision was identified and still awaits review. |

Let N be the number of unique inventoried revisions. Report inspected coverage as
(full + partial) / N and fully evidenced coverage as full / N, with the raw counts
and the rounding used. If N is zero report “no revisions” and no percentage.
Report history coverage separately. Missing pages or unclassified candidates make N
a known inventory rather than an exhaustive denominator for the conversation.
In that case a percentage for the whole conversation is unknown. A page count or
turn count cannot substitute for either fraction.

For example, one turn may contain an initial edit, a build and a corrective edit.
That gives two revisions. If only the correction can be traced to its final state,
two of two were inspected (100%) and one of two was fully evidenced (50%).
Preparing a patch and then applying it once gives one revision.

## Reconstructing a revision

1. Start at the edit. Read the requirement and any steering immediately before it,
   the actual patch or script, the tool result, and the next check or modification
   of that artifact. Expand in both directions across turn boundaries when needed.
   Keep the original instruction when an intervening question asks for an explanation;
   update the requirement only when the developer changes it.
   For overlapping commands, pair the result with its originating call, using its
   test, log, artifact path or run ID.
2. Follow the specific change forward. A later patch removing the exact lines, a
   printed diff showing the replacement, or a log with the diagnostic marker can
   establish what happened without an intermediate commit. A compound shell command
   may write the change successfully before its test fails. Check the output of the
   relevant operation. For visual or behavioral claims, match the check to the
   behavior and version it actually exercised.
3. Read the developer's subsequent messages by meaning as well as by symbol, including
   later corrections and references to the visible behavior. Record explicit approval
   only if expressed. If no response addresses that revision, record the scope searched.
   A known outcome includes a discarded experiment or a verified failure.
4. Save the evidence references and disposition in the row. When evidence covers
   only part of a grouped edit, or two variants could both explain a result, keep
   the row partial and name the missing observation. On a rerun, preserve the
   baseline, verify that each requested ID has one new decision, and report how
   many moved in addition to the overall coverage. Recheck the old row title against
   the actual edit. If the evidence establishes that a row was only setup or a test
   run, retain its original ID and reason in the exclusions and report both denominators.

When re-running a retrospective, compare findings to the earlier report and to the
guidance already reachable from the relevant skill. Report separate independent
examples of the same decision. Repeated complaints about the same implementation
strengthen its evidence but count as one occurrence.

For a TSV ledger, use columns `id` and `status` with values `full`, `partial`
or `unexamined`, alongside the evidence columns above. Run
`python3 skills/improve/scripts/coverage.py path/to/ledger.tsv` from the plugin
root to reproduce both fractions. The counter validates unique IDs and status
values. Reviewing the evidence and inventory boundaries remains part of the skill.
