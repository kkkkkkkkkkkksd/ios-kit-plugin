# Snapshot Test Checklist

Use with [testing-core.md](testing-core.md). Image comparison proves only the represented
visual contract; interaction and accessibility usability need their own evidence.

- [ ] The actual production component/screen and intended visual risk are identified;
      no preview, copied view or approximate stand-in is asserted as the subject (T1, T16).
- [ ] The chosen state/data/environment matrix can reveal the defect and follows local
      gates. Variants have clear stable names; redundant Cartesian combinations were avoided.
- [ ] Input data, ordering, media and time are deterministic where they affect pixels.
      Dependencies are configured before construction and variants cannot leak mutable
      state/appearance into each other (T4, T5).
- [ ] `PROJECT.SNAPSHOT_ENVIRONMENT` is established: relevant runtime/toolchain,
      viewport/scale/host, safe areas, locale/direction, appearance, text size, fonts/assets
      and render strategy. Unmatched environments were not silently accepted (T12).
- [ ] Hierarchy loading/layout and async readiness have evidence. Animation/loading frames
      are deliberately controlled; a delay alone is not the readiness condition (T5, T12).
- [ ] The intended new/changed references were visually inspected, along with available
      actual/diff images. The relevant detail is visible; changes outside scope were diagnosed.
      Names/paths and removal of retired references match the cases (T13).
- [ ] Comparison tolerance/masks have a rendering justification and preserve the test's
      defect sensitivity. No bulk re-recording, widened threshold or hidden dynamic region
      accepted an unexplained mismatch (T13, T15).
- [ ] Recording is disabled in the final state and actual comparisons executed against
      the final relevant code and references. New images/record-only success, missing
      references, skips or zero cases were not reported as passes (T13, T14).
- [ ] Final report includes matrix/environment, baseline changes and inspection, command,
      compared cases/count, outcome and useful artifact paths; missing critical comparison
      or visual review is `Test checklist: incomplete` (T16).
