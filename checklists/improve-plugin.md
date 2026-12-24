# Plugin improvement checklist

- [ ] Freeze the cutoff, reconcile edit operations with developer messages and assistant change reports, and account for reversals inside turns.
- [ ] Recompute both coverage fractions from unique ledger rows. Show partial and unexamined IDs, the scope of the denominator and unresolved candidates. For each recurring finding cite at least two independent revisions; compare with the previous report when reporting new findings.
- [ ] For each accessible code iteration, connect the change, subsequent feedback and final disposition. Before leaving a row partial, inspect the neighboring discussion, edit and verification output, follow the artifact forward, and record the precise remaining gap. Silence and a passing test supply no evidence of developer preference.
- [ ] Separate an original mistake from a later change of requirements. For a question that ended in retaining the code, record the reason it stayed.
- [ ] For each proposed edit, name its existing owner or the gap, the decision it changes in another project and a counterexample. Merge equivalent guidance. Keep customer names, screenshots, paths and task history out of the plugin.
- [ ] Where the implementation matters, replay the same case through both Swift snippets. Check that the first exposes the original problem and the second preserves the verified solution and its style without project or library dependencies. Keep trivial edits such as unnecessary renames text-only.
- [ ] Check the actual route from the relevant skill to the rule or checklist. Distinguish an observed invocation from a retrospective simulation.
- [ ] Replay the correction and counterexample. Repeat the analysis against the updated plugin: an unchanged lesson should produce no further edit. Report semantic results separately from package validation.
