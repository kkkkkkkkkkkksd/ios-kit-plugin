# Update Screen Checklist

Run [layout-core.md](layout-core.md) first and report in the two forms it
defines; the items below are the extra ones an edit to an existing screen needs.

- [ ] The [task plan](../rules/screen-task-plan.md) is linked in the handoff and records the
      implemented stages, the answers behind changed outcomes, their verification status and
      any deferred decisions that still block a flow.

## A. Change discipline

- [ ] Changed part and relevant dependencies read before editing; expanded to the full screen
      where behavior/structure or unclear dependencies require it. Relevant local idioms kept
      (channel names, state, loading/error style, subviews and isolation when affected).
- [ ] Where conventions are mixed, the side this file is already on was followed, resolved by
      proximity per `rules/conventions.md`, and no untouched code was converted (E43).
- [ ] Diff confined to the files the change requires, plus the `PROJECT.NAV_WIRING` points if a
      transition was added.
- [ ] For adapted data/actions/entry points, the old path and inherited handlers were read;
      request triggers/count, preparation and loading/cache/error behavior were preserved
      except for the requested delta (E43, D33; `rules/engineering.md`).

## B. Effect on existing behaviour

- [ ] Existing states affected by the change, including shared rendering paths, re-exercised — list them, and per state
      `run / not run because`; a reading-only confirmation is reported as not run.
- [ ] New states go through `PROJECT.PAGE_STATE`, not new flags in the rendering role; new
      failure paths through `PROJECT.ERROR_ENTRY` (B14, B16).
- [ ] If failure handling changed after a loading state was set, follow every terminal
      result the loader can return, including failure without an error payload when its
      contract permits it. Identify who replaces the loading state and whether the
      previous retry action is still reachable. For initial load and refresh, where
      applicable, check the sequence of published states for unintended flashes of
      empty or stale content and for cleanup that overwrites an error (E50).
- [ ] No channel added beyond the set this shape legitimately has (B11).
- [ ] Intermediate loading/cache events and return from the new action do not remove and
      reinsert ready content unintentionally; no additional appearance-triggered request
      or nested loading lifecycle was introduced without a requirement (E87).
- [ ] Nothing new landed in `PROJECT.LEGACY_DIRS`, and a file that grew past
      `PROJECT.FILE_LINE_LIMIT` had a subview extracted instead of the limit ignored.

- [ ] For changed resume behavior, interrupt at the boundary that distinguishes the
      old and new requirements. Verify the next eligible entry against the
      [progress contract](../rules/engineering.md#resuming-interrupted-work).

## C. Transition and gates

- [ ] If a transition was added: every `PROJECT.NAV_WIRING` point landed plus the case that
      triggers it, each link confirmed by reading it; child-flow attach and detach balanced where
      the project uses child flows at screen level — `held / absent` (D34).
- [ ] If behavior depends on a screen being visible, exercise leaving it on its stack
      and returning, as well as closing it. When a presented child belongs to the same
      flow, verify whether the exception should continue while that child is visible.
- [ ] When an existing screen gains an entry point, compare the original and new routes.
      Follow user actions and automatic transitions (including completion) whose behavior
      depends on the entry point. Check which can occur, which destinations the requirements
      allow from each route, and whether that route supplies their handlers and dependencies.
      Flag unclear product intent before recommending a missing registration.
- [ ] `PROJECT.EXTRA_CI_GATES` items this change can break refreshed — a layout edit invalidates
      the recorded snapshot, changed copy needs every `PROJECT.LOCALES` entry — each reported
      `run / not run because`; an empty gate list is that reason, not a retired item.
- [ ] A `PROJECT.REGEN_CMDS` row run only if something the generator owns changed, the command
      verified per A6 and the run reported `run / not run because`.
- [ ] If an old entry/request was retired, its unreferenced hand-written service/interface,
      route/context and DI plumbing was traced and cleaned up; still-used operations and
      generated contracts were preserved or changed through their owning source (A6, E43).

## D. Test handoff

- [ ] After implementation/generation, test updates used only task-owned production
      changes and requested family restrictions, independently of test-gate presence.
- [ ] Existing coverage was mapped to real assertions before adapting it. If tests exist
      but a changed contract is uncovered, consent for new coverage was requested once unless
      already authorized; no new case/parameter/reference was added before consent.
- [ ] With no maintained tests, the update workflow created no files/configuration or
      temporary harness and reported a no-op. Existing/temporary evidence from implementation
      was not relabelled as new maintained coverage or an executed update run.
