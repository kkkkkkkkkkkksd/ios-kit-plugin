# UI Test Checklist

Use with [testing-core.md](testing-core.md). Select relevant lifecycle and system checks;
this checklist does not require every journey to test every permission or keyboard mode.

- [ ] Initial state, user actions and expected postcondition are explicit; the scenario
      exercises the production UI runner rather than calling view-model methods (T1, T16).
- [ ] Launch/seed/reset controls have actual consumers in the launched target and a
      deliberate build/runtime scope. Starting state was verified, not inferred from
      launch tokens. Runner settings and app settings are distinguished (T9).
- [ ] Fixtures, accounts, persistence and ports cannot collide between cases/workers.
      Required reset/cleanup is scoped; a return/relaunch case preserves the state it
      must observe instead of resetting on every launch (T4).
- [ ] Queries follow `PROJECT.UI_TEST_SELECTORS`; they are semantically scoped and do
      not depend on incidental position/copy unless that is deliberate. Added identifiers
      preserve usable accessibility and production behavior (T10).
- [ ] Each action follows a bounded readiness condition appropriate to it. Visibility,
      scrolling, keyboard focus and obstruction were handled where relevant; no sleep or
      repeated tap hides an unmet precondition (T5, T11).
- [ ] Actions end in meaningful assertions: selected state, content, navigation, error,
      persistence or lifecycle result. A helper's readiness check does not replace the
      scenario's postcondition (T2, T11).
- [ ] Helpers preserve caller location and failure diagnostics; page objects are reused
      where useful without hiding scenario expectations or creating a generic framework.
- [ ] Permission/system interactions use observed platform queries and controlled initial
      conditions where needed. Results are not claimed for unexercised real services or
      accessibility usability (T9, T16).
- [ ] Focused scenarios really executed on the reported destination; failures/skips and
      relevant ordering/parallel limits are visible. Useful diagnostics are retained;
      intermittent failure is not erased by the final green retry (T14, T15).
