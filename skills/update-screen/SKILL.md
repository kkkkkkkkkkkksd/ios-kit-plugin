---
name: update-screen
description: >
  Modify an existing iOS screen: add or move a block, add a state, add a user action, change
  copy or styling, adapt it to new data, connect a new transition, or remove the screen.
  Use when the user says "change this screen", "add a block/state/button here", "fix the layout on",
  "update the text", "поправь экран", or points at an existing screen folder.
---

Read [runtime.md](../../rules/runtime.md) for resource paths, repository access and verification.

# Update Screen

A reported defect goes to `bug-fix` instead: there the work is diagnosis, and the fix
belongs where the wrong decision is made rather than where it shows.

## Read first

[reading-order.md](../../rules/reading-order.md) (it starts you at `conventions.md`), then the
whole screen folder, and the `PROJECT.DOC_MAP` roles `navigation` if the change adds a
transition and `components` before adding any visual element.

## Mixed tasks

The screen's shape does not decide the shape of the non-view work. Name the split before writing
code: what belongs to the screen module and what does not. Do the non-view part by the conventions
of the `data-layer` role in `PROJECT.DOC_MAP`, reaching data through `PROJECT.DATA_LAYER`, never by
whatever this screen happens to do. Where the abstraction that part needs does not exist, that is a
blocking question — not a licence to add a service method shaped for one screen, and not something
proximity may settle: in a codebase where most deciding roles already reach a service directly,
"follow the neighbours" is an instruction to erase the boundary (-> B15, D37).

## Workflow

0. **Preflight.** Run [preflight.md](../../rules/preflight.md) for the roles this change
   touches; it owns the census check, the once-per-task documentation offer and task-scoped
   decline. For project conventions, clarify a screen shape or navigation entry that remains
   unknown after reading the code. For product choices, use the
   [decision workflow](../../rules/screen-task-plan.md#resolve-product-decisions-at-each-stage) at every stage.
   Record pre-existing changes so the later test handoff receives only task-owned production work.
1. **Read the changed part and its dependencies** before patching: affected view/subviews,
   state, actions and bindings as relevant. For a copy-only edit, inspect its source and
   rendering context; do not read unrelated services or recount channels. Expand to the
   whole screen folder when behavior, structure or unclear dependencies require it.
   When data or an entry point changes, apply the adaptation pass in
   [engineering.md](../../rules/engineering.md#adapting-an-existing-feature): trace the old
   preparation/opening path and identify the behavior the task actually changes.
   Before editing, write or update the [task plan by user flow](../../rules/screen-task-plan.md)
   in the application repository, identifying the exact point where the requested behavior diverges.
2. **Follow this screen's convention, not the newest one in the codebase.** Apply
   [conventions.md](../../rules/conventions.md) — it owns proximity resolution and the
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
   registry row in the same change; a new view type goes through the `add-component` gate.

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
8. **Regenerate** with the row of `PROJECT.REGEN_CMDS` matching what you changed — sources,
   copy, assets — verifying the command as A6 requires.
9. **Run the test handoff.** Invoke [update-test](../update-test/SKILL.md) after implementation/
   generation on the task-owned production diff, following
   [screen handoff](../../rules/testing.md#screen-handoff) and the user's family restrictions.
   Existing affected assertions are adapted. If tests exist but this change lacks coverage,
   ask whether to invoke [create-test](../create-test/SKILL.md), unless that creation is
   already authorized; do not add cases silently or repeat a declined/pending offer.
   With no maintained tests, the update workflow creates nothing and reports the skip.
   Do not turn the handoff into new infrastructure or a temporary-test run; honor owning
   project workflows within the same scope/consent boundaries.
10. **Run the project's gates.** Satisfy applicable `PROJECT.EXTRA_CI_GATES`, copy locale
   coverage and dead-code checks or report what remains unrun. Reuse valid test results;
   a gate does not authorize edits/creation in excluded families or unapproved creation
   for a coverage gap. Relevant existing gates may still be run or reported.
11. **Verify** against [update-screen.md](../../checklists/update-screen.md) for applicable items and
   report what you checked, which untouched states you re-confirmed, and which convention
   you followed (E45). Run [code-review](../code-review/SKILL.md) regardless of hook status, selecting
   applicable checks and reusing valid task evidence.
