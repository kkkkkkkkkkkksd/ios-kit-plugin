# The Screen Module

## Roles, not files

A screen is a set of roles. Which types carry them, and how many files they occupy, is the
project's answer: a role may collapse into a neighbour, and a role may be absent entirely.

| Role | Owns | Must not |
|------|------|----------|
| Renders | turning current state into visible output; forwarding each user action onward | reach a service, start async work, decide a transition (-> B7) |
| Holds state | the values the rendering role reads; surface is `PROJECT.SCREEN_STATE_SURFACE` | be written by anyone but the deciding role |
| Decides | state, logic, injected services, reporting outward | know a host, a window, or a view (-> B9) |
| Hosts | placing the rendering role on screen, bar configuration, system presentations | perform app navigation itself (-> B10) |
| Navigates | transitions and child-flow lifecycle | be constructed or reached from inside a screen (-> D32) |

## Shapes

`PROJECT.SCREEN_SHAPES` lists the shapes this project allows and the criterion selecting
each; `PROJECT.SCREEN_FILE_SET` gives the files and their creation order per shape. Pick
the shape by its criterion, then create exactly that shape's set. A file the chosen shape
does not include is not a missing file (-> A2); adding one the project does not use leaves
a symbol nothing references, which the project's own gates will flag. A static screen, a
nested page with no hosting role, or a shape with no separate state surface is an ordinary
shape when the project lists it, not a degraded one.

## Contract

Invariant whatever the names: the chain runs one way, and each link has exactly one channel.

renders -> `PROJECT.INPUT_ENTRY` -> decides -> `PROJECT.OUTPUT_CHANNEL` -> hosts ->
`PROJECT.CONTROLLER_CHANNEL` -> navigates.

- Every discrete user action enters through `PROJECT.INPUT_ENTRY`; a public method added for
  one control is a second entry point (-> B8).
- The deciding role reports outward only through `PROJECT.OUTPUT_CHANNEL`; the hosting role
  forwards only through `PROJECT.CONTROLLER_CHANNEL` and grows no parallel channel beside
  it (-> B11).
- Any of these keys may hold a list of accepted idioms; then the shape you are editing
  decides by proximity (`conventions.md`), not the first entry in the list.
- Screen input parameters travel as an explicit value type, supplied by whoever owns the
  transition (-> D33).

## State

Loading, empty, error and content are explicit, expressed through `PROJECT.PAGE_STATE` and
changed only the way that mechanism permits: where it exposes operations, call them instead
of assigning the state field, and never re-derive the same condition as loose flags in the
rendering role (-> B12). `PROJECT.CONTENT_STATE_SHAPE` says whether a non-content state
*replaces* the content or *overlays* it; with an overlay the two legitimately coexist — do
not flatten one into the other, and do not add an ad-hoc flag to the state surface to
simulate the missing case. Failures enter through `PROJECT.ERROR_ENTRY`, inline variants
through `PROJECT.INLINE_ERROR_ENTRY`; a screen offering retry uses `PROJECT.RETRY`. Where
such a key is `n/a`, that requirement does not apply.

A new visual section does not by itself own a new loading lifecycle. Decide whether it
loads independently or participates in the owning screen's state before adding a nested
state enum or skeleton (E43, E87). A display projection is data on the existing state surface,
not another decision layer (E86).

## Modals

Sheets, dialogs and other transient presentations belong to `PROJECT.MODAL_OWNER`. Whoever
owns them, the presented screen's parts still come from `PROJECT.DI_REGISTRY` and
`PROJECT.DI_ACCESSOR` — a modal is not licence to build another screen's deciding role
inline (-> B15, D32).

## Layout

- Respect safe areas and the keyboard — the ban list covers size classes, scrolling and text
  settings (C58), not these two.
- Design for the empty, single-item and long-list cases in the same pass as the design's own
  case; compose private subviews and place them by `PROJECT.SUBVIEW_LEVELS` (-> C27, E72).

## Boundaries

Which `PROJECT.DOC_MAP` role owns which fact, and in what order to read them: `reading-order.md`
— prohibitions stated once in `anti-patterns.md` (dependency direction still decides reach,
-> A5), verification in `checklists/`.
