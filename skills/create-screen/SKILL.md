---
name: create-screen
description: >
  Build a new iOS screen module — view, state, decision and hosting parts in whatever shape
  this project uses — from a design, screenshot, design-tool frame or MCP node, or a ticket,
  then wire it into navigation and dependency injection. Use when the user says "make a
  screen", "new screen", "build this design", "scaffold a module", "from screen A open
  screen B", "свёрстай экран", or pastes a design link or a UI screenshot.
---

Read [runtime.md](../../rules/runtime.md) for resource paths, repository access and verification.

# Create Screen

## Read first

[reading-order.md](../../rules/reading-order.md) (it starts you at `conventions.md`), then
`intake.md` here and the `PROJECT.DOC_MAP` roles `screen-module`, `navigation`, `components`,
plus `data-layer` if the screen loads or sends data. Roles, never filenames; a role may be
covered by any file, or by none.

## Mixed tasks

The screen's shape does not decide the shape of the non-view work. Name the split before writing
code: what belongs to the screen module and what does not. Do the non-view part by the conventions
of the `data-layer` role in `PROJECT.DOC_MAP`, reaching data through `PROJECT.DATA_LAYER`, never by
whatever this screen happens to do. Where the abstraction that part needs does not exist, that is a
blocking question — not a licence to add a service method shaped for one screen, and not something
proximity may settle: in a codebase where most deciding roles already reach a service directly,
"follow the neighbours" is an instruction to erase the boundary (-> B15, D37).

## Workflow

0. **Preflight.** Run [preflight.md](../../rules/preflight.md) as written — it owns the
   census check, the `create-docs` offer and task-scoped documentation offers and declines. For project conventions,
   ask if, after reading code, the module shape or the
   navigation entry point is still unknown.
   Record pre-existing changes so the later test handoff receives only task-owned production work.
1. **Intake.** If `PROJECT.PROJECT_SKILLS` lists an intake skill, run it first and treat its
   output as the request. Then normalize what arrived into the summary in `intake.md`.
   Group related intake questions. Apply the plan’s [decision workflow](../../rules/screen-task-plan.md#resolve-product-decisions-at-each-stage) again as each stage begins.
2. **Read the neighbourhood.** Read the nearest existing screen of the same kind end to end,
   then settle every disputed convention by the procedure in
   [conventions.md](../../rules/conventions.md), or by a live `PROJECT.CONVENTION_CENSUS` row.
   Report the counts you used and the choice they support.
   Before creating any module files, write the [task plan by user flow](../../rules/screen-task-plan.md)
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
   [SKILL.md](../add-component/SKILL.md) (C20, C21); a token variant of an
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
9. **Regenerate.** Take the row of `PROJECT.REGEN_CMDS` matching what you changed and run it,
   verifying the command as A6 requires.
10. **Run the test handoff.** Follow [screen handoff](../../rules/testing.md#screen-handoff)
    after implementation/generation. When maintained tests exist, invoke
    [create-test](../create-test/SKILL.md) for the new screen's relevant contracts, preserving
    the user's family allowlist and using existing project patterns. For changed existing
    shared behavior, also use [update-test](../update-test/SKILL.md) on only that diff,
    reusing valid/new coverage and authorization. When maintained tests are absent, skip
    this handoff without bootstrapping or automatically calling creation; implementation-time
    temporary verification remains governed separately. Report unresolved presence rather
    than guessing, and preserve owning project test workflows within these scope rules.
11. **Run the project's gates.** Satisfy applicable `PROJECT.EXTRA_CI_GATES` or state what
    remains unrun; reuse the test handoff's valid execution. A gate does not authorize
    edits/creation in an excluded family or approve missing coverage; relevant existing
    gates may still be run or reported. New copy goes to
    `PROJECT.STRINGS_SRC` for every `PROJECT.LOCALES` entry, never locally when external (C31).
12. **Verify** against [create-screen.md](../../checklists/create-screen.md) for applicable items and
    report what you checked, what you found and which conventions you followed (E45). Run [code-review](../code-review/SKILL.md)
    regardless of hook status, selecting checks relevant to the diff and reusing valid task evidence.
