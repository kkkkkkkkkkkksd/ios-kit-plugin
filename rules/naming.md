# Naming Rules

## Where a name comes from

Name templates are a project fact. Read them from `PROJECT.TYPE_NAME_PATTERNS`; this kit
supplies only the shape of that table and one rule for filling it: **count first, then
name** (`conventions.md`). Grep both candidate spellings, use the dominant one, and read a
handful of outliers as legacy rather than as a choice. Never carry a template over from
another codebase, however familiar.

| Role in the design | Where its pattern comes from |
|--------------------|------------------------------|
| Hosting type, rendering type, deciding type of a screen | `PROJECT.TYPE_NAME_PATTERNS` |
| State surface of a screen | `PROJECT.TYPE_NAME_PATTERNS`, per `PROJECT.SCREEN_STATE_SURFACE` |
| Input parameters of a screen | `PROJECT.CONFIG_SUFFIX` |
| Navigation owner, dependency registration unit | `PROJECT.TYPE_NAME_PATTERNS` |
| Abstraction standing in for an implementation, and that implementation | `PROJECT.ABSTRACTION_SUFFIX`, `PROJECT.TYPE_NAME_PATTERNS` |
| Style descriptor | `PROJECT.STYLE_TOKEN_TYPE` |
| Screen-local and reusable subview | `PROJECT.TYPE_NAME_PATTERNS`, placed by `PROJECT.SUBVIEW_LEVELS` |
| Action entry point and outward channels | `PROJECT.INPUT_ENTRY`, `PROJECT.OUTPUT_CHANNEL`, `PROJECT.CONTROLLER_CHANNEL` |

Where a pattern uses a screen placeholder, `<Screen>` is the feature name with no word for
"screen" attached (`Profile`, `Catalog`) even when the folder spells it out — unless the
project's own count says otherwise. Where a key holds several accepted spellings, the
nearest sibling of the same kind decides.

## What holds everywhere

- A name states what the thing is, in the fewest unambiguous words; prefer the vocabulary
  already in the project over a better synonym.
- No abbreviations beyond those already established here. No type-suffix noise
  (`dataObject`, `theView`), no Hungarian notation.
- Do not number a name to escape a collision; do not repeat the enclosing module, folder or
  screen inside a type name.
- Booleans read as assertions (`isValid`, `hasUnreadItems`, `shouldShowBanner`); collections
  plural, single values singular.
- Producing methods start with a verb; a helper that only splits a long method keeps its
  parent's vocabulary.
- A file is named after its main type. Extra top-level types share a file only as
  `PROJECT.SAME_FILE_TYPES` allows (-> A4).

## Clarity at the point of use

- Judge a name at the call site, not in the declaration: read the declaration back as the call
  spells it, and drop every word the receiver, the parameter type or the enclosing type already
  says.
- A member that changes something reads as an imperative phrase there; one that returns without
  changing anything reads as a noun phrase. Label an argument only where the call is otherwise
  ambiguous.
- Types and abstractions are nouns, and an abstraction naming an ability reads as one — unless
  `PROJECT.ABSTRACTION_SUFFIX` says otherwise, and then the project wins.

## Cases

- Input cases name user actions: `retryTapped`, `itemSelected(id:)`, `refresh`.
- Output and navigation cases name intents from the screen's point of view: `close`,
  `openDetails(config)`, `dismissRequested`.
- Never name a case after its implementation (`callApi`, `setStateLoading`).
- Cases are lowerCamelCase; label an associated value when the type alone is not
  self-explanatory.

## Resources

Localization keys follow `PROJECT.STRING_KEY_STYLE`, and the source of strings may live
outside the repository (`PROJECT.STRINGS_SRC`) — establish both before inventing a key
(-> C20). Asset names follow the convention of `PROJECT.ASSETS_SRC`. Analytics event names
follow the grouping already present in `PROJECT.ANALYTICS`, which may be `n/a`.

## Anti-examples

| Bad | Why |
|-----|-----|
| `CatalogCatalogView` | repeats the context it already sits in |
| `props1`, `tmpItems` | placeholder survived into the change |
| a suffix recalled from another codebase | never counted against the key that owns it |
