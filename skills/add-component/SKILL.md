---
name: add-component
description: >
  Create a new reusable iOS view and its style tokens for the project's design
  system, once nothing existing covers the design. Use when the user says "add a component",
  "make this reusable", "extract this view", "we need a new card/badge/cell", "promote this
  subview" or "новый компонент". A style-only variant of an existing view stays in the
  owning create-screen or update-screen workflow.
---

Read [runtime.md](../../rules/runtime.md) for resource paths, repository access and verification.

Scope against the screen skills: a **new style-token variant of a component that already
exists** stays inside `create-screen` or `update-screen` — it is a value in the project's token
layer, not a new component, and it needs the factory in `PROJECT.TOKENS_DIR` plus the registry
row in the same change. This skill is for a **new view type**, and for the placement gate that
decides whether one is warranted at all.

# Add Component

Use **only** after proving that nothing in `PROJECT.COMPONENT_SOURCES` covers the element and
that no style-token variant of an existing component produces it.

## Read first

[reading-order.md](../../rules/reading-order.md) (it starts you at `conventions.md`), then the
`PROJECT.DOC_MAP` roles `components` and `design-system` where they are covered, and
section C of [anti-patterns.md](../../rules/anti-patterns.md) — component reuse,
styling, placement, accessibility and adaptivity.

## Workflow

0. **Preflight.** Run [preflight.md](../../rules/preflight.md) for the `components` and
   `design-system` roles; it owns the census check, the `create-docs` offer and the
   once-per-task offer and task-scoped decline. Derive from code whatever is uncovered and continue.
1. **Prove absence by search, not by registry.** A component registry is optional. Grep every
   entry of `PROJECT.COMPONENT_SOURCES` — each internal folder and each external package,
   which you must not edit — for the element's role, for its behaviour ("one of N selected,
   horizontal, scrolls") and for its likely names, and record what you searched and what you
   found. Where the `components` role is covered, read it too, but the code decides (C20).
   **Open the declaration of every near candidate before rejecting it**, and carry the
   `file:line` that rules it out: a registry sentence or a folder label compresses a component
   to one visual word and that word is usually wrong (C77). A candidate nothing in this project
   uses yet is a candidate, not a risk — first use costs a token factory and a registry row,
   which is what this skill is for.
2. **Walk the placement gate**, stopping at the first "yes", and write down the answer that
   got you here:
   a. an existing component covers it -> use it;
   b. it differs only in colour, size, radius or typography -> add a variant of
      `PROJECT.STYLE_TOKEN_TYPE` in `PROJECT.TOKENS_DIR`, not a new view (C21, C28);
   c. it composes existing components -> build the composition, not a primitive;
   d. otherwise place it at the narrowest level of `PROJECT.SUBVIEW_LEVELS` that covers its
      consumers, on the terms C27 states — including what to do about a level this project
      does not have;
   e. it belongs to a shared library the project consumes rather than owns -> stop and raise
      it with the owner; do not fork the library locally.
3. **Match the conventions of the level you landed on** by the procedure in
   [conventions.md](../../rules/conventions.md), applied to how neighbouring components at
   that level are named, initialised, styled and isolated; report the counts and the choice.
   Do not import an idiom from elsewhere in the tree.
4. **Define the style token first** if the component has visual variants, then implement the
   view against that token and the project's semantic style and typography entries
   (`PROJECT.COLOR_ENTRY`, `PROJECT.FONT_ENTRY`) with copy from `PROJECT.STRINGS_SRC`.
5. **Use it from a real call site** in the same change, so nothing lands unreferenced.
6. **Record it only where a record exists**: add the row when the `components` role in
   `PROJECT.DOC_MAP` is covered, and report which branch held. Do not back-fill a registry as
   part of this task.
7. **Regenerate** with the row of `PROJECT.REGEN_CMDS` matching what you changed, verifying
   the command as A6 requires.
8. **Run the project's gates.** For each item of `PROJECT.EXTRA_CI_GATES` — snapshot tests
   for the new view, every `PROJECT.LOCALES` entry for new copy, the dead-code pass — satisfy
   it or state what remains required; follow an owning testing workflow in
   `PROJECT.PROJECT_SKILLS`, or [create-test](../create-test/SKILL.md) for authorized new
   coverage and [update-test](../update-test/SKILL.md) for adapting existing assertions.
   Preserve requested families, use applicable existing patterns, and follow the shared
   scope/coverage-gap rules rather than silently adding an excluded test family.
9. **Verify** against [add-component.md](../../checklists/add-component.md) for applicable items and
   report what you checked, including the search that proved absence (E45). Run [code-review](../code-review/SKILL.md) regardless of hook
   status, selecting applicable checks and reusing valid task evidence.
