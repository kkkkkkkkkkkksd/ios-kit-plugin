# Create a screen

1. **Intake.** Apply [intake](intake.md) to the request and any project intake result.
   Check the screen-module, navigation, components and relevant data-layer roles.
2. **Read the neighbourhood.** Read the nearest existing screen of the same kind end to end,
   then settle every disputed convention by the procedure in
   [conventions.md](../../../rules/conventions.md), or by a live `PROJECT.CONVENTION_CENSUS` row.
   Report the counts you used and the choice they support.
   Before creating any module files, write the [task plan by user flow](../../../rules/screen-task-plan.md)
   in the application repository. Record the shape, inventory and contract below in that plan.
3. **Choose the shape.** Pick one entry of `PROJECT.SCREEN_SHAPES` by its own criterion. The
   list holds more than one, and a shape with no separate state surface, no hosting part or
   one file is ordinary, not degraded.
4. **Take the file set from the shape.** Create exactly what `PROJECT.SCREEN_FILE_SET` lists
   for that shape, in the order it gives; there is no kit-wide order. A file the shape does
   not require leaves a symbol nothing references, which the project's dead-code gate
   reports — and one it does require is not optional (A2).
5. **Inventory.** Name the component, style token, copy key and asset each visual element
   maps to, searching all of `PROJECT.COMPONENT_SOURCES` by behaviour as well as by name.
   Open the declaration of every near candidate before rejecting it and carry the `file:line`
   that rules it out (C77). Only unmatched elements may be built, through
   [component selection](component.md) (C20, C21); a token variant of an
   existing component is not a new component and stays here.
6. **Plan the contract** before coding: `PROJECT.SCREEN_STATE_SURFACE`, the cases entering
   `PROJECT.INPUT_ENTRY` and leaving on `PROJECT.OUTPUT_CHANNEL` /
   `PROJECT.CONTROLLER_CHANNEL`, states through `PROJECT.PAGE_STATE` and
   `PROJECT.CONTENT_STATE_SHAPE`, failures through `PROJECT.ERROR_ENTRY`, abstractions
   through `PROJECT.DI_ACCESSOR`.
7. **Implement** in the project's own idioms — its DI, its state surface, its degree of
   actor isolation (`PROJECT.MAIN_ACTOR_ADOPTION`, `PROJECT.MAIN_HOP`) — adding no second
   mechanism beside one that exists (B11, B15, D37).
8. **Wire navigation.** Apply every point of `PROJECT.NAV_WIRING`; the count differs per
   project. Then walk the path end to end in code, from the case on the calling screen
   through the transition to the registration that builds this screen, confirming each link
   by reading it. Counting the edits from memory leaves dead code.

Use [new screen checks](../../../checklists/create-screen.md) in the shared verification step.
