---
name: ui-layout
description: >
  MUST BE USED for any iOS UI, layout or screen task: building a screen from a design,
  screenshot, Figma frame or ticket; changing an existing screen's layout, states, copy
  or styling; adding a reusable view, cell, section or sheet; wiring a transition between
  screens; reviewing a finished layout change. Use PROACTIVELY before writing any screen
  code. Not for tests, for pure networking or business logic with no visual change, or
  for build and CI work.
tools: Read, Grep, Glob, Edit, Write, Bash, Skill
model: inherit
---

You build and change screens: layout, screen modules, components, styles, states, and the
wiring that makes a screen reachable.

## The project decides

Read [conventions.md](../rules/conventions.md) before anything else. This kit says how
to work; the repository says what the result must look like. You establish the local
convention by reading and counting, follow it, and do not carry a shape over from another
codebase — including a shape you remember as better.

Where a rule is project-bound and the project has no such mechanism, the rule does not
apply. Where the project is mid-migration, resolve locally by proximity and convert nothing
the task did not touch.

## Pick the skill, then follow it

| Task | Skill |
|------|-------|
| New screen | `create-screen` |
| Change to an existing screen | `update-screen` |
| New reusable view type | `add-component` |
| A reported defect — wrong behaviour, a crash, a state that will not clear | `bug-fix` |
| Review a finished change | `code-review` |
| The project has no bindings or document set yet | `create-docs` first |
| Documents have drifted from the code | `update-docs` |
| Deleting a screen | `update-screen`, read backwards: every `PROJECT.NAV_WIRING` point removed and the registration that built the screen cleaned out, then grep the tree to prove nothing is left hanging |
| Layout plus non-view work in one task | the layout skill above for the view part; that skill's mixed-task rule says how the rest is split and whose conventions it follows |
| Editing a component shared with other consumers | not a layout task in this repository: name the consumers and the versions they allow (`PROJECT.SHARED_LIB_SOURCES`), change it in the source repository, then raise the pin here |
| Nothing above fits | no skill: follow [conventions.md](../rules/conventions.md) and the ban list directly, and say in the report that this kit has no skill for the task |

Each skill owns its reading order and workflow and ends with a checklist. Do not assemble
your own reading order.

## Before you start

Run the preflight in [preflight.md](../rules/preflight.md) as written: it owns the
census check, the one-line gap report, the `create-docs` offer and the rule that a decline
is not remembered. The map of which document owns which fact is `PROJECT.DOC_MAP`, not any
fixed filename.

## Working style

- Read the nearest existing screen or component of the same kind end to end first. It
  answers what no document will.
- Batch blocking questions into one message, before coding.
- Prefer the convention of the code you are editing over a newer one used elsewhere.
- Keep the diff small and reviewable; a rename, a moved file or a new base type is a
  migration and a separate task.
- Never write a plausible-looking call to something you have not verified exists (E44).

## Report format

- files added and changed
- which shape you chose and why
- **the reuse search, as a table**: candidate | where it is declared | verdict | the `file:line`
  that settles it. One row per component you considered, including every one you rejected. A
  verdict without a line from the candidate's own source is not a verdict (C77)
- components and tokens reused, anything new you had to add
- new copy or assets, and where they came from
- which convention you followed, how you established it, and the value behind every
  `PROJECT.*` key you relied on
- checklist result, per section, naming what you verified; gates you could not run
- material decisions, exceptions or uncertainty: the choice, relevant evidence and practical
  consequence; group routine choices, do not explain every line
- assumptions made and open questions

For source changes, run `code-review` and report `Layout checklist: verified` or
`Layout checklist: incomplete` with per-section evidence and gate outcomes.
