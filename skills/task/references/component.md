# Select or build a component

Read the components and design-system roles and section C of
[anti-patterns](../../../rules/anti-patterns.md). Reuse the parent screen's search
evidence. Only a new view type needs the full construction steps.

1. **Prove absence by search, not by registry.** A component registry is optional. Grep every
   entry of `PROJECT.COMPONENT_SOURCES` — each internal folder and each external package,
   which you must not edit — for the element's role, for its behaviour ("one of N selected,
   horizontal, scrolls") and for its likely names, and record what you searched and what you
   found. Where the `components` role is covered, read it too, but the code decides (C20).
   **Open the declaration of every near candidate before rejecting it**, and carry the
   `file:line` that rules it out: a registry sentence or a folder label compresses a component
   to one visual word and that word is usually wrong (C77). A candidate nothing in this project
   uses yet is a candidate, not a risk — first use costs a token factory and a registry row,
   where the project uses them.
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
   [conventions.md](../../../rules/conventions.md), applied to how neighbouring components at
   that level are named, initialised, styled and isolated; report the counts and the choice.
   Do not import an idiom from elsewhere in the tree.
4. **Define the style token first** if the component has visual variants, then implement the
   view against that token and the project's semantic style and typography entries
   (`PROJECT.COLOR_ENTRY`, `PROJECT.FONT_ENTRY`) with copy from `PROJECT.STRINGS_SRC`.
5. **Use it from a real call site** in the same change, so nothing lands unreferenced.
6. **Record it only where a record exists**: add the row when the `components` role in
   `PROJECT.DOC_MAP` is covered, and report which branch held. Do not back-fill a registry as
   part of this task.

Include [component checks](../../../checklists/add-component.md) and the reuse evidence
in the parent task's verification. Check affected consumers of shared views.

## Review the call site

**Preference.** When a screen assembles a recognizable control from formatting,
styling and interaction code, consider a component that owns that combination.
Compare a real caller before and after extraction. Keep a short one-off expression
inline if the wrapper would only forward arguments.

When callers reconstruct the same appearance, a named preset groups those choices.
If the same component supports both inherited and custom actions, keep that behavior
independent of its style.

```swift
// Before
Row(title: title, weight: .regular, accent: .strong, alignment: .leading)
    .onSelect { id in send(.selected(id)) }

// After
Row(
    style: .caption,
    title: title,
    selection: .custom { id in send(.selected(id)) }
)
```

Here the preset supplies the same three values. Omitting `selection` preserves the
inherited action. The component forwards custom selections to the caller, which still
owns navigation. A single supported action needs no mode selector.

Inside the component, a long local construction can obscure the one choice that
changes between branches. Consider naming the shared content separately.

```swift
// Before
var body: Row {
    let content = Row(style: style, title: title)
    switch selection {
    case .inherited: return content
    case .custom(let action): return content.onSelect(action)
    }
}

// After
var body: Row {
    switch selection {
    case .inherited: return content
    case .custom(let action): return content.onSelect(action)
    }
}

private var content: Row {
    Row(style: style, title: title)
}
```

The example abbreviates construction to show the split. Both branches use the same
appearance. Keep a short local value when that reads more clearly or when computing
it once matters.
