# Add Component Checklist

Run [layout-core.md](layout-core.md) first and report in the two forms it
defines; the items below are the extra ones a new reusable view and its token variants need.

## A. Justification

- [ ] Absence proved by searching every entry of `PROJECT.COMPONENT_SOURCES` — internal
      locations and external packages the project consumes but does not own — with the search
      terms and results recorded; the `components` role of `PROJECT.DOC_MAP` read,
      `held / absent`, and the code outranks it (C20).
- [ ] A variant of `PROJECT.STYLE_TOKEN_TYPE` considered and rejected for a stated reason
      (C21, C28).
- [ ] Not a local fork of a shared library the project consumes: such a case is raised with that
      library's owner instead.

## B. Placement

- [ ] Placed at the narrowest level of `PROJECT.SUBVIEW_LEVELS` that covers its consumers, on the
      terms C27 states for a level the project does not have.
- [ ] Not in a target the consumer may not depend on, and not under `PROJECT.LEGACY_DIRS`
      (A3, A5).

## C. Implementation

- [ ] Visual variation carried by a token in `PROJECT.TOKENS_DIR`, not by parameters spread over
      the view (C21).
- [ ] No service call, transition, analytics or business logic inside, and no application state
      owned; state arrives from outside the way neighbours at that level pass it (B7).
- [ ] Naming and initialisation match `PROJECT.TYPE_NAME_PATTERNS` and the dominant form among
      neighbours at that level (counted per `rules/conventions.md`, count reported); public
      surface minimal, no screen prefix.
- [ ] Rendered against longest copy, empty copy, missing image, and every `PROJECT.LOCALES` entry
      including a right-to-left one (`held / absent`) — the rendering itself reported
      `run / not run because`, since reading the view is not rendering it.

## D. Landing

- [ ] Used from a real call site in the same change, so nothing lands unreferenced — confirmed by
      the dead-code item of `PROJECT.EXTRA_CI_GATES`, `held / absent` and `run / not run because`.
- [ ] New file inside the tree `PROJECT.PROJECT_GENERATOR` picks up, and the matching
      `PROJECT.REGEN_CMDS` row run, verified per A6, reported `run / not run because`.
- [ ] Recorded only where a record exists: the row added when the `components` role is covered;
      where it is not, the report says so and no registry is back-filled.
