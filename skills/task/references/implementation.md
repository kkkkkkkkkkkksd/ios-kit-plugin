# Non-UI implementation

Use for standalone changes and the non-view portion of a feature.

- Trace the caller, owner, dependencies and observable result. For existing flows apply
  [adaptation](../../../rules/engineering.md#adapting-an-existing-feature). Read relevant
  architecture, data-layer, imports, build and testing roles. Skip screen requirements
  for work with no UI impact.
- Follow the owning module's boundaries, naming and isolation. Use the project's
  data access path (`PROJECT.DATA_LAYER`) and existing abstractions (B15, D37). When a missing contract requires a
  material ownership or API decision, settle it before implementing dependent consumers.
- Check affected callers and compatibility with shipped data. For caching or async work
  trace keys, invalidation, cancellation and ownership across sessions where applicable.
  For tooling, inspect the source of generated artifacts and the actual invoking command.
- Verify the real owner with the relevant inputs, side effects and failure paths.
  For tooling, exercise the affected command and inspect its output. Return this evidence
  to the shared task review.
