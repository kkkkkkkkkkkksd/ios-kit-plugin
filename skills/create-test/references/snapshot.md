# Snapshot test mechanics

Use these mechanics from `create-test` or `update-test` after the parent skill selects
this family and its authorized scope. They preserve the full family-specific workflow.
In update mode, adapt existing covered contracts only; steps mentioning new cases,
subjects or references do not authorize creating missing coverage. The parent skill's
scope and consent rules take precedence. Read only selected families.

## Workflow

1. **Choose the visual contract.** Read the production view/screen, nearby snapshots,
   comparison helper, fixture builders and actual framework declarations. Identify the
   layout/state defect an image should reveal and the smallest real subject that renders
   it. A snapshot may run inside a unit bundle or UI runner: discover the target from
   `PROJECT.TEST_TARGETS`/`TEST_STACK`, not its folder suffix.
2. **Plan a small matrix.** Select relevant states, long/empty/dense data and environment
   variants that expose the risk: appearance, viewport, text size or locale/direction as
   needed. Follow adopted project gates; do not require every combination. A loading state
   can be snapshotted when its frame is defined and animation/time is controlled.
3. **Prepare deterministic inputs.** Reuse `PROJECT.TEST_SUPPORT`; fix result-affecting
   IDs, dates, media and data order. Configure dependencies/resources before constructing
   the real subject through the project's supported entry. Use real collaborators where
   they belong to the visual contract and doubles at external boundaries. Do not require
   a particular DI method, mocked layer or props-driven architecture. Rebuild per variant
   when mutable state could leak; scope and restore appearance/other overrides.
4. **Host and settle the render.** Follow `PROJECT.SNAPSHOT_ENVIRONMENT`: platform/runtime,
   device/viewport, scale, safe areas, locale/time zone, appearance, text size, fonts/assets
   and rendering strategy where relevant. Verify the production hierarchy is loaded and
   laid out in the appropriate host. Drive asynchronous state/media to a defined completion
   or wait for its condition. A fixed delay alone does not prove render readiness; a preview
   or recreated layout cannot replace the production component.
5. **Compare and diagnose.** Use `PROJECT.SNAPSHOT_BASELINES` for names, paths, tolerance,
   artifact collection and recording controls. Run comparison and inspect mismatches:
   expected intended UI change, wrong fixture/state, runtime/font drift or real regression.
   Preserve useful actual/diff images. Do not immediately re-record, mask content or widen
   tolerance to obtain green; any adjustment needs a concrete reason and defect sensitivity.
6. **Record only intended references.** New tests normally need a new reference; changed
   references must match the requested visual change. Scope recording to those variants,
   inspect each new/changed reference and any actual/diff images, and confirm the intended
   detail is visible without unrelated changes. Keep stable names/paths; remove references
   only when their cases are intentionally retired. Disable recording and run a comparison
   against the final code/environment. A recording-only run remains incomplete.
7. **Review and report.** Confirm source/resource/reference membership and the affected
   suite/gates through `PROJECT.TEST_COMMANDS`. Walk
   [testing-core.md](../../../checklists/testing-core.md) and
   [create-snapshot-test.md](../../../checklists/create-snapshot-test.md); production UI changes
   also receive `code-review`. Finish with `Test checklist: verified` or `incomplete`,
   listing covered states/environment, reference changes and visual inspection, actual
   comparison command/count/result, artifacts and unrun checks per `testing.md`.
