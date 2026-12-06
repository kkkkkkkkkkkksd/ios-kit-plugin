# Update Test Checklist

Use with [testing-core.md](testing-core.md) and only the affected unit/UI/snapshot/performance
checklists. A no-tests/no-change outcome is a no-op, not passing execution.

- [ ] The commit/base/diff and production scope are explicit. A screen handoff is limited
      to task-owned changes; requested families/exclusions are preserved.
- [ ] First-party test presence is established. With no tests, no source, fixture,
      configuration, documentation or temporary harness was created by this workflow.
- [ ] Changed contracts are mapped to actual existing assertions; a nearby suite or
      similarly named file is not assumed to cover a new branch/state/journey.
- [ ] Existing covered behavior was updated against intended requirements, with
      meaningful assertions preserved; unexpected production regressions were reported.
- [ ] Missing coverage prompted one scoped question about `create-test` unless already
      authorized. No new case/parameter/reference filled the gap before consent; a
      decline/pending answer is preserved across nested workflows.
- [ ] Snapshot updates have visual evidence and a record-off comparison; failures were
      not accepted by blindly refreshing references or lowering sensitivity (T13-T15).
- [ ] Performance updates preserve measured semantics and reviewed baseline provenance;
      collected samples alone do not establish regression protection (T19).
- [ ] Affected cases/gates really ran on the final relevant implementation; no-op,
      failures/skips and critical gaps are reported without false pass claims (T14, T16).
