# Change or remove a screen

Read the navigation role for transitions and the components role before adding visual elements.

1. **Read the changed part and its dependencies** before patching: affected view/subviews,
   state, actions and bindings as relevant. For a copy-only edit, inspect its source and
   rendering context; do not read unrelated services or recount channels. Expand to the
   whole screen folder when behavior, structure or unclear dependencies require it.
   When data or an entry point changes, apply the adaptation pass in
   [engineering.md](../../../rules/engineering.md#adapting-an-existing-feature): trace the old
   preparation/opening path and identify the behavior the task actually changes.
   Before editing, write or update the [task plan by user flow](../../../rules/screen-task-plan.md)
   in the application repository, identifying the exact point where the requested behavior diverges.
2. **Follow this screen's convention, not the newest one in the codebase.** Apply
   [conventions.md](../../../rules/conventions.md) — it owns proximity resolution and the
   mid-migration case. It covers the channel names, the state surface, how data is loaded,
   how errors surface, where subviews live, and how far actor isolation is adopted here
   (`PROJECT.MAIN_ACTOR_ADOPTION`). Name the convention and the counts in the summary.
3. **Do not convert untouched code** (E43). Renaming a channel, swapping the base type,
   introducing or removing a state surface, or moving a screen to a newer shape is a
   migration: describe it, and leave it as a separate task with its own approval.
4. **Map the change onto the contract**: which values on `PROJECT.SCREEN_STATE_SURFACE`
   change, which cases join `PROJECT.INPUT_ENTRY`, which leave on `PROJECT.OUTPUT_CHANNEL`,
   which states go through `PROJECT.PAGE_STATE` and which failures through
   `PROJECT.ERROR_ENTRY`. Add no second channel beside an existing one (B11).
5. **Map every new visual element onto something that exists** before writing a view: search
   `PROJECT.COMPONENT_SOURCES` by behaviour and by name, open the declaration of each near
   candidate, and carry the `file:line` that rules it out (C20, C77). A new style-token variant
   of an existing component belongs here, with its factory in `PROJECT.TOKENS_DIR` and its
   registry row in the same change; a new view type goes through [component selection](component.md).

6. **Implement the smallest change** that satisfies the requirement, touching only the files
   that must change. Reuse before building: search all of `PROJECT.COMPONENT_SOURCES` and
   take copy, styles and assets from the project's own layers (C20, C22-C25).
7. **If a transition was added**, apply every point of `PROJECT.NAV_WIRING` — the count
   differs per project — plus the case that triggers it. Then walk the path end to end in
   code, from the calling case through the transition to the registration, confirming each
   link by reading it rather than counting from memory.
   For a removed screen, trace those same links before editing. Remove its dedicated call
   sites, navigation wiring and DI registration, then search for remaining references
   and verify any shared routes still work.

Use [existing screen checks](../../../checklists/update-screen.md) in the shared verification step.
