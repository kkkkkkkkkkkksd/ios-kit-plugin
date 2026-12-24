# Create Screen Checklist

Run [layout-core.md](layout-core.md) first and report in the two forms it
defines; the items below are the extra ones a new module needs.

- [ ] The [task plan](../rules/screen-task-plan.md) is linked in the handoff and records the
      implemented stages, the answers behind changed outcomes, their verification status and
      any deferred decisions that still block a flow.

## A. Shape and file set

- [ ] Shape picked from `PROJECT.SCREEN_SHAPES` by that entry's own criterion, and the criterion
      quoted in the report.
- [ ] The created files are exactly `PROJECT.SCREEN_FILE_SET` for that shape — list them against
      it: no file missing, and no extra one, since a file the shape does not include lands
      unreferenced and the project's dead-code gate reports it (A2).
- [ ] Optional parts only where the project has them: an input config type
      (`PROJECT.CONFIG_SUFFIX`) if the screen takes parameters, an analytics part where
      `PROJECT.ANALYTICS` is not `n/a` — each reported `held / absent`, never silently dropped.
- [ ] Files under `PROJECT.SCREEN_ROOT`, base types from `PROJECT.SCREEN_BASE` for the chosen
      shape, subviews at the level of `PROJECT.SUBVIEW_LEVELS` sibling screens use (A1, A3).

## B. State

- [ ] Loading, empty and error exist and are entered only through `PROJECT.PAGE_STATE`, arranged
      as `PROJECT.CONTENT_STATE_SHAPE` defines (B16).
- [ ] Failures go through `PROJECT.ERROR_ENTRY` with the project's content-preserved
      distinction, reusing `PROJECT.ERROR_PRESETS`; retry wired through `PROJECT.RETRY` where a
      retry affordance is reachable — `held / absent` (B14).
- [ ] Initial state cheap and side-effect free, and no value stored twice on the state
      surface (B12).
- [ ] A paged list pages through `PROJECT.PAGINATION` — appended, never replaced, with no request
      started while the previous page is in flight and end-of-list distinct from empty; report
      `held / absent` where no list here is paged (B75).

## C. Data and dependencies

- [ ] Every dependency taken as an abstraction (`PROJECT.ABSTRACTION_SUFFIX`) through
      `PROJECT.DI_ACCESSOR` and registered in `PROJECT.DI_REGISTRY` first — read the
      registration, since some registries fail at run time with a green build (B15, D37).
- [ ] No part of another screen constructed here: it is built by `PROJECT.SCREEN_FACTORY`, and
      modals are left to `PROJECT.MODAL_OWNER` (D32, D38).
- [ ] Data reached through `PROJECT.DATA_LAYER`, storage and session only via `PROJECT.STORAGE`
      / `PROJECT.SESSION` (B19); no hand-written model where `PROJECT.GENERATED_DIRS` already
      holds one (grep for the type there).

## D. Navigation

- [ ] Every point of `PROJECT.NAV_WIRING` applied — enumerate the list and mark each landed; the
      count is the project's, never a remembered one.
- [ ] Path walked end to end by reading code, from the case on the calling screen through the
      transition to the registration that builds this screen. Then exercised at run time,
      reported `run / not run because` — the read-through never substitutes for the run, and a
      session with no simulator says so instead of leaving the item blank.
- [ ] Child-flow attach and detach balanced where `PROJECT.NAV_LAYER` uses child flows at screen
      level; where an existing flow owns the screen's transitions there is nothing to attach —
      report which branch held, `held / absent` (D34).
- [ ] Bar behaviour declared via `PROJECT.NAV_MARKERS`, title through `PROJECT.TOP_BAR` where the
      project does not use the system bar (`held / absent`), never toggled imperatively (D36).

## E. Test handoff

- [ ] After implementation/generation, actual test presence and applicable existing
      families were established. With maintained tests, new cases covered requested
      screen contracts within the user allowlist; unrelated tests/families were not created.
- [ ] Changed existing/shared contracts went through adaptation where needed; missing
      coverage was offered once for creation unless already authorized. Valid evidence
      and earlier scope/approval/decline were reused across nested workflows.
- [ ] With no maintained tests, maintained creation/update was skipped without setup.
      Separate implementation-time temporary checks, if required, were reported and cleaned.
