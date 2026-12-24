# Anti-Patterns and Prohibitions

Read `conventions.md` first: it defines the tiers used here. `[invariant]` holds in any
codebase. `[project-bound]` — the kit names the role, the project supplies the mechanism and
the name; where the project has none (`PROJECT.<KEY>` = `n/a`) the entry does not apply.
`[preference]` — a default; depart where the project fits better and say which you followed.
An `[invariant]` entry may still name a key: there the key supplies the *name* or the
*mechanism*, never permission to skip the entry — where it is `n/a`, the entry says what to
do instead.
Format: **Do not X** -> do this instead -> why, only where the mechanism is not obvious.

## A. Structure and Placement

- **A1** `[project-bound]` **Do not put an unrelated model, state object, config, or another
  type's extension at the bottom of a view file.** -> Establish the type's role first:
  display projections follow the `screen-module` placement convention; domain, API and
  storage models follow `data-layer` in `PROJECT.DOC_MAP`. Verify actual peer models and
  legal module dependencies, rather than placing every model in a views folder or shared
  core module. Extensions implementing the view's own private parts stay in the same file
  (A4, E82); where no placement is documented, use peers of the same role.
- **A2** `[project-bound]` **Do not create a screen with a file set incomplete for the shape you
  chose.** -> Pick one of `PROJECT.SCREEN_SHAPES` by its own criterion, then create exactly what
  `PROJECT.SCREEN_FILE_SET` lists for that shape — no fewer files, and no extra ones.
- **A3** `[invariant]` **Do not invent a folder layer beside the existing one.** -> Extend the
  tree that is there (`PROJECT.SCREEN_ROOT`).
- **A4** `[project-bound]` **Do not add a second top-level type unrelated to the one the file is
  named for.** -> A declaration that belongs to the main type — its extension, a small helper only
  it uses — stays beside it as `PROJECT.SAME_FILE_TYPES` describes; anything another role
  would reach for gets its own file. Where that key is `n/a`, take the pairing from the nearest
  sibling file rather than from a one-type-per-file default -> why: related declarations are kept
  together on purpose here, so splitting them reads as the mistake.
- **A5** `[invariant]` **Do not add code to a target that cannot legally depend on what it
  needs.** -> Emit an event upward instead of inverting the dependency graph.
- **A6** `[invariant]` **Do not edit generated output** (project file, localization, assets,
  API models). -> Change the source and run the row of `PROJECT.REGEN_CMDS` that matches what
  you changed; the table maps a change to its generator. Where the project names no generator
  for that output, still leave it untouched and report which source you changed.
- **A62** `[invariant]` **Do not add a symbol without establishing which module declares it, and
  do not infer that module from the symbol's name or from another codebase.** -> Read the
  `imports` role of `PROJECT.DOC_MAP` as a hint, never as the authority; where it is `n/a`, silent
  on that symbol, or contradicted by the code, grep the declaration in this repository and in the
  linked packages, and quote where it was found. Whether the symbol may be reached at all is still
  decided by dependency direction (-> A5).
- **A63** `[invariant]` **Do not leave an import nothing in the file uses, and do not leave a
  symbol whose declaring module is not imported.** -> Resolve both directions after the last edit:
  every symbol the file names is covered by a declared module, every declared module is used by
  something the file still names. Keep the block in the form and order the nearest sibling file
  uses -> why: an unused import is a dependency the module does not have, and a missing one fails
  on the first machine that builds it.

## B. Screen Contract

- **B7** `[invariant]` **Do not call a service, start a task, or navigate from a view.** ->
  Route it through `PROJECT.INPUT_ENTRY`.
- **B8** `[invariant]` **Do not bypass the input entry with a public view-model method for one
  control.** -> Add a case to `PROJECT.INPUT_ENTRY`. Two-way bindings for text or selection are
  exempt where the project uses them.
- **B9** `[invariant]` **Do not let a view model reference a controller, router, window, or
  view.** -> Emit on `PROJECT.OUTPUT_CHANNEL`.
- **B10** `[project-bound]` **Do not perform app navigation from a controller.** -> Forward an
  event on `PROJECT.CONTROLLER_CHANNEL`. Exempt: platform-owned presentations, and modals
  `PROJECT.MODAL_OWNER` keeps in the screen.
- **B11** `[invariant]` **Do not add a second channel out of a link in the chain** beside the
  one it already has, however that channel is named (`PROJECT.OUTPUT_CHANNEL`,
  `PROJECT.CONTROLLER_CHANNEL`). -> Extend the existing one -> why: one channel per link is
  what keeps the chain one-way; a parallel one splits ownership of the same event.
- **B12** `[preference]` **Do not store the same value twice.** -> Derive it. Exception: where
  `PROJECT.SCREEN_STATE_SURFACE` is an observable object a derived property publishes nothing,
  so a duplicate is correct as the published binding source.
- **B13** `[invariant]` **Do not consume an async result synchronously.** -> Run the work where
  the project runs it, hop once (`PROJECT.MAIN_HOP`) before mutating published state, and handle
  the failure path. Where `PROJECT.MAIN_ACTOR_ADOPTION` is partial, match the neighbours.
- **B14** `[invariant]` **Do not swallow an error** (discarded try, empty catch). -> Route it
  through `PROJECT.ERROR_ENTRY`, or `PROJECT.INLINE_ERROR_ENTRY` where those differ. Where the
  project has neither, the failure still reaches the user and the log — the form of it copied
  from the nearest neighbour.
- **B15** `[invariant]` **Do not build a screen's dependencies inline.** -> Depend on the
  abstraction and receive it from outside: registered in `PROJECT.DI_REGISTRY`, taken through
  `PROJECT.DI_ACCESSOR`. Where the project has no registry, take it in the initialiser rather
  than constructing it in place.
- **B16** `[invariant]` **Do not leave loading, empty and error unexpressed, and do not assign
  the state that expresses them directly.** -> A screen that loads has all three, and moves
  between them only through the operations `PROJECT.PAGE_STATE` exposes, in the shape
  `PROJECT.CONTENT_STATE_SHAPE` defines. Where the project names no mechanism, hold them as one
  explicit state value on the state surface, never as loose flags in the rendering role.
- **B17** `[project-bound]` **Do not publish a state property with a wider setter than the
  project's default.** -> Keep it as narrow as `PROJECT.SCREEN_STATE_SURFACE` does; where it
  must be open, say why in a comment on it.
- **B18** `[invariant]` **Do not declare a controller's view-model property as implicitly
  unwrapped.** -> Take it in the initialiser.
- **B19** `[project-bound]` **Do not reach a storage or session primitive directly.** -> Go
  through the `PROJECT.STORAGE` / `PROJECT.SESSION` abstractions.
- **B74** `[invariant]` **Do not create a subscription without keeping its token for the lifetime
  of the owner, and do not mutate published state on the delivery thread.** -> Subscribe the way
  this project subscribes, keep the token in the owner's collection (`PROJECT.SUBSCRIPTION_STORE`),
  and hop (`PROJECT.MAIN_HOP`) before mutating; where that key is `n/a` there is nothing reactive
  here to hold -> why: a subscription whose token is not held never fires at all, and neither the
  compiler nor a review sees that (-> B13, D35).
- **B75** `[project-bound]` **Do not load a paged list as a single page, and do not start the next
  page while the previous one is in flight.** -> Drive paging through `PROJECT.PAGINATION`: append
  to the list instead of replacing it, and keep "the end of the list" distinct from "empty" so the
  empty state is not shown at the end of a full list (-> B16).

## C. Components and Styling

- **C20** `[invariant]` **Do not write an element that plays a role the design system already
  covers before searching for it.** Roles, not shapes: button, text field, cell, tag, divider,
  sheet, checkbox, radio, **single-select strip, picker, tab group, chip row**, stepper, toggle
  row, shimmer, progress indicator, avatar, image container. -> Search every place in
  `PROJECT.COMPONENT_SOURCES`, including external packages you must not edit; where that key
  names none, search the tree you have. **Search by behaviour as well as by name** — "one of N
  selected, horizontal, scrolls" finds what "chip" does not — and report the terms and the hits.
- **C77** `[invariant]` **Do not reject a candidate component on its description.** -> Open its
  declaration and reject it on what the type can and cannot do; carry the `file:line` that shows
  it. -> A registry line or a folder name compresses a component to one visual word, and the
  word is usually the wrong one: a strip that scrolls a single selection into view reads as
  "tabs", a token that cannot express a fill reads as "close enough". Only the source settles it,
  and a rejection without a line from it is a guess that produces a duplicate.
- **C21** `[project-bound]` **Do not wrap a shared component to change a colour or a size.** ->
  Add or use a variant of `PROJECT.STYLE_TOKEN_TYPE`. When designing a component with
  presets, group visual choices that callers would otherwise have to reconstruct.
  If the same appearance supports both default and caller-defined actions, keep that
  choice separate from the style.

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
  inherited action, while the custom handler forwards the event to the caller. A single
  supported behavior needs no mode selector.
- **C22** `[invariant]` **Do not write a raw colour value outside `PROJECT.TOKENS_DIR`** — hex,
  channel initialiser, named system colour, or a constructor listed in
  `PROJECT.RAW_COLOR_CTORS`. -> Use `PROJECT.COLOR_ENTRY`; where the project declares no such
  entry, name the value once in the layer the nearest sibling uses and refer to that name.
- **C23** `[invariant]` **Do not use a system font API or an ad-hoc size or weight modifier
  outside `PROJECT.TOKENS_DIR`.** -> Use `PROJECT.FONT_ENTRY`.
- **C24** `[invariant]` **Do not hardcode a user-visible string.** -> Take it from
  `PROJECT.STRINGS_SRC`, keyed per `PROJECT.STRING_KEY_STYLE`. Literals in
  `PROJECT.STRING_LITERAL_EXCEPTIONS` — empty, or with no letters — are exempt, as are
  structural comments and debug logs.
- **C25** `[invariant]` **Do not reference an image by raw string.** -> Use the generated
  accessor for `PROJECT.ASSETS_SRC`; where nothing generates accessors, funnel the name through
  one declared constant instead of a literal at each use site.
- **C26** `[invariant]` **Do not branch on light/dark appearance for a colour or a font** — the
  style layer resolves it. -> Exempt: picking an asset or illustration, and reading appearance
  as application state where the project models it so (`PROJECT.THEME_ENTRY`).
- **C27** `[invariant]` **Do not copy a subview between screens.** -> On the second use promote
  it to the nearest shared level of `PROJECT.SUBVIEW_LEVELS`; there may be one level or several,
  and skipping to the widest is as wrong as copying. Where that key is `n/a`, promote it to the
  nearest directory both consumers already share.
- **C28** `[invariant]` **Do not change a shared component to fix one screen.** -> Add a token
  variant, or keep the change inside the screen.
- **C29** `[project-bound]` **Do not leave a screen's container view without a background from
  the style layer.** -> Set it via `PROJECT.COLOR_ENTRY` in the project's base screen setup.
- **C30** `[preference]` **Do not chain one inset modifier per edge.** -> Set all edges in a
  single call.
- **C31** `[project-bound]` **Do not add a string locally when `PROJECT.STRINGS_SRC` is
  external.** -> Reuse a key, or request the new one from the source's owner: a local key is
  erased on the next fetch.
- **C54** `[invariant]` **Do not fix the height of a container around text, and do not switch
  text scaling off.** -> Size it by its content and let it grow; where the design states a
  height, treat it as a minimum -> why: at the larger text settings a fixed box truncates or
  clips the line, and the copy is the screen.
- **C55** `[invariant]` **Do not make a tappable element smaller than the platform's minimum
  touch target.** -> Grow the hit area around the glyph rather than the glyph, and keep
  adjacent targets from overlapping each other.
- **C56** `[invariant]` **Do not leave an interactive element without a text alternative where
  its only content is an icon.** -> Give it an accessible label taken from
  `PROJECT.STRINGS_SRC`, and mark decorative images so they are skipped -> why: unlabelled, the
  control is announced as its type alone, or as the asset name.
- **C57** `[invariant]` **Do not set horizontal insets, alignment, or offsets by left and right
  in the code you add.** -> Use the leading and trailing edges, and mirror directional glyphs —
  arrows, chevrons, progress — with the writing direction. `PROJECT.LOCALES` says whether a
  right-to-left locale ships today; it does not license left and right where it does not. Existing
  left/right code the task does not touch is reported, never converted on the way past (E43).
- **C58** `[invariant]` **Do not assume a single size class, one orientation, or a fixed screen
  height.** -> Check the longest supported copy and the smallest and largest supported text
  settings in the available space. Keep actions reachable. Use scrolling or another
  adaptation when content can overflow after reflow and flexible spacing.
- **C59** `[invariant]` **Do not give an interactive element only its idle state.** -> Carry the
  disabled and pressed states too — as variants of `PROJECT.STYLE_TOKEN_TYPE` where the project
  expresses them there — and make a repeat tap during an in-flight action a no-op -> why:
  unguarded, a slow request is submitted twice and the second result wins.
- **C60** `[invariant]` **Do not identify list items by their position, and do not do work in a
  view body that is rebuilt on every frame.** -> Key each row by a stable identity the model
  carries; hoist formatting, sorting, filtering and date arithmetic out of the rendering path
  -> why: positional identity animates and reuses the wrong rows, and work in the body runs
  again on every rebuild.
- **C64** `[project-bound]` **Do not assemble out of a chain of system modifiers what the
  project's adopted modifier policy expresses as one modifier of its own.** -> Use the project's
  modifier; `PROJECT.MODIFIER_VOCABULARY` says which of them are preferred over their system
  counterparts and where they are declared. Where that key is `n/a`, write the chain as the
  nearest sibling writes it.
- **C65** `[invariant]` **Do not switch off a platform-provided gesture, or replace a standard
  control's behaviour, without a stated reason** (HIG). -> Keep the system behaviour and add yours
  beside it; where the screen must genuinely take the gesture over, leave an equally reachable
  visible action and say why in a comment at the site -> why: the gesture is the only exit some
  users have, and nothing announces that it stopped working.

- **C71** `[project-bound]` **Do not call a platform primitive directly where the project requires
  its own wrapper for that target and use case.** -> Use the verified wrapper listed in `PROJECT.MODIFIER_VOCABULARY`; it
  usually carries a decision the raw call omits. -> A file that mixes both forms teaches the
  next reader that either is fine, and the decision the wrapper encodes is silently dropped.
- **C76** `[invariant]` **Do not change a component shared with other consumers without first
  listing those consumers and the version each of them resolves.** -> Change it in the repository
  that owns it, raise the pin in the consumer you were asked to change, and check the API against
  the version that consumer resolves — not against the branch you have checked out
  (`PROJECT.SHARED_LIB_SOURCES`); where that key is `n/a` nothing here is shared outside. -> why: a
  call to an API absent from the resolved version fails on the first build, and a local copy of a
  shared component diverges silently (-> C28, A6).

- **C78** `[invariant]` **Do not leave the selected item of a scrollable selection off screen.**
  -> When selection changes, or when the view appears with a selection already made, scroll it
  into view. -> With more items than fit, the one that matters is the one the user cannot see;
  this is the defect a hand-rolled strip ships with and a design-system one does not.

- **C85** `[invariant]` **Do not communicate an essential state by color alone, or make a
  custom action reachable only by a touch gesture.** -> Keep a text/shape alternative,
  appropriate accessibility role, label, state and activation; verify foreground/background
  contrast in applicable appearances and Increase Contrast. Source inspection is not a
  VoiceOver or contrast test. Apply the relevant [Apple guidance](apple-guidance.md).

## D. Navigation

- **D32** `[invariant]` **Do not construct another screen's controller or view from a
  screen.** -> Let `PROJECT.SCREEN_FACTORY` assemble it — D38 is the same prohibition for its
  view model, and where the project names no factory the owner of the transition assembles it.
  Where `PROJECT.MODAL_OWNER` puts modals in the screen, present them there — the modal's view
  model still comes through DI.
- **D33** `[invariant]` **Do not pass a whole view model or controller as a navigation
  parameter.** -> Use the smallest explicit input the receiving operation needs: an existing
  identifier/value may be sufficient. Use a value-type config (`PROJECT.CONFIG_SUFFIX`)
  when several inputs or a real mode belong together; preserve existing configs that carry
  preparation guarantees. Check the inferred type of `.init(...)` before claiming that no
  model is passed. Reuse an existing compatible config; do not wrap it again. Neither a new
  source nor another caller alone justifies a wrapper.
- **D34** `[project-bound]` **Do not leave a child flow attached after it finishes.** -> Attach
  on start, detach in the finish handler, with the mechanism `PROJECT.NAV_LAYER` provides.
- **D35** `[invariant]` **Do not capture `self` strongly in a navigation, subscription, or task
  closure that outlives the call.** -> Capture it weakly.
- **D36** `[project-bound]` **Do not toggle the navigation bar imperatively from a screen.** ->
  Declare it with `PROJECT.NAV_MARKERS` or the transition options `PROJECT.NAV_LAYER` provides.
- **D37** `[invariant]` **Do not introduce a resolution path the project's DI cannot check at
  compile time** — a service locator, an untyped or string key, a container reached from inside
  a view model. -> Resolve what `PROJECT.DI_REGISTRY` declares, through `PROJECT.DI_ACCESSOR`,
  registered first.
- **D38** `[invariant]` **Do not create another screen's view model inside a view model.** ->
  Let the owner obtain it (`PROJECT.SCREEN_FACTORY`, `PROJECT.DI_ACCESSOR`) with a config.

## E. Craft

- **E39** `[invariant]` **Do not add a workaround for a symptom.** If a value arrives late, fix
  the producer/consumer ordering. A product-requested presentation delay has its own purpose.
  At delivery, recheck any eligibility that can change during the wait. Elapsed time alone
  cannot establish that the screen is active or its content ready.
- **E40** `[invariant]` **Do not use force unwrap, force try, or force cast in new code.** ->
  Bind, or throw. The one exception is a platform idiom this kit's own style check also recognises
  — a cast to a generic type parameter, the reuse of a list cell — named at the site; "the
  project's lint configuration permits it" is not grounds for any other -> why: these rules are
  among the first a project switches off, so a lint permission would exempt the whole entry.
- **E41** `[invariant]` **Do not leave commented-out code, debug printing, or placeholder copy
  in finished work.** Restore temporary logger levels, sinks and configuration overrides as
  well as diagnostic calls, unless explicitly retained by the user. A marker naming a concrete
  next task is allowed; a bare one is not.
- **E42** `[invariant]` **Do not disable a lint rule to make code compile.** -> Fix the code. A
  targeted single-line disable with its reason is legitimate; one a base type requires stays.
- **E43** `[invariant]` **Do not "improve" code the task did not touch, or change its behavior
  as a side effect of adapting UI/data.** -> Preserve existing loading/error/cache policies,
  lifecycle request triggers and caller preparation guarantees unless the requested behavior
  requires a change. Inspect inherited handlers before replacing them. Differences between
  callers are not by themselves defects to normalize; report unrelated improvements instead.
- **E44** `[invariant]` **Do not invent an API.** If a method, component, style, or string does
  not exist, say so and ask.
- **E45** `[invariant]` **Do not deliver without walking the task checklist or claim more
  verification than the evidence supports.** -> Tie evidence to the implementation/revision it
  exercised, distinguish source/probe/owner/runtime checks, and use the status criteria in
  `runtime.md`.
- **E46** `[project-bound]` **Do not add or remove actor isolation on a type to make one call
  site compile.** -> Cross the boundary there (`PROJECT.MAIN_HOP`) or annotate the single
  member: retyping a type moves every member and conformer with it. Where
  `PROJECT.MAIN_ACTOR_ADOPTION` is partial, leave it partial.
- **E47** `[invariant]` **Do not return a fallback from inside a cache-backed loader's
  fetch.** -> Throw, and substitute at the call site: a returned fallback is stored as a
  successful load and outlives the failure that produced it. Applies wherever the project has a
  loader that caches or reuses what it fetched.
- **E48** `[invariant]` **Do not write a catch-all case in a switch over an enum the project
  owns.** -> List the cases, so adding one breaks the build; mark a deliberate catch-all as
  partial in a comment.
- **E49** `[invariant]` **Do not hop to the main queue with a legacy dispatch call in new
  code.** -> Use structured concurrency and `PROJECT.MAIN_HOP`; where the project names no hop,
  use the form the nearest async neighbour uses.
- **E50** `[invariant]` **Do not leave a screen loading or erase its next state during
  cleanup.** -> Account for success, failure and cancellation. Use `defer` when every
  exit owns the same cleanup, such as clearing an independent busy flag. For mutually
  exclusive page states, move directly to the intended state. If another operation
  takes over loading, let that owner end it (E51).
- **E51** `[invariant]` **Do not leave a long-running task alive when its owner is torn down.**
  -> Tie cancellation to the actual owner/lifecycle; use deinitialization only when it can
  really occur. A task retaining its owner can prevent `deinit`, so cancellation there alone
  is not proof. A superseded request must not overwrite the current result: use the project's
  cancellation/request identity mechanism, and treat expected cancellation separately from
  a user-facing failure. Do not introduce a new coordinator just for this. A detached task
  needs a concrete lifetime and isolation reason.
- **E52** `[preference]` **Do not elide a type name where the type is not evident from the
  line.** -> Spell the type out.
- **E53** `[invariant]` **Do not write comments or identifiers in a language other than the one
  this code is already written in.** -> Establish which that is from the rule in
  `PROJECT.LINT_CONFIGS` that fixes it, else from the neighbouring files — never from another
  codebase's habit — and do not introduce a second language beside it.
- **E61** `[invariant]` **Do not animate unconditionally.** -> Honour the system reduce-motion
  setting: keep the state change and its completion, drop the movement.
- **E66** `[project-bound]` **Do not hand-roll caching** — an "already loaded" flag, a kept last
  value, a private dictionary keyed by request — **where the project has a layer of caching
  loaders.** -> Extend that layer (`PROJECT.CACHE_LAYER`) and set the lifetime or reuse policy
  where it provides for one; the screen asks, the layer decides whether to fetch (-> E47). Where
  the key is `n/a`, keep the store inside the deciding role and report that it is local.
- **E67** `[preference]` **Do not nest deeper, or write a function longer, than this code actually
  runs at.** -> Return, break or throw on each precondition so the main path stays at the outer
  level; the limits are the counted ones in `PROJECT.SIZE_LIMITS`, never the ones
  `PROJECT.LINT_CONFIGS` states, since a project commonly keeps the length and nesting rules
  switched off -> why: a limit read out of a disabled rule is empty, and "simple" stops being
  checkable.
- **E68** `[preference]` **Do not write a chain of conditions over one and the same value.** ->
  Handle that value exhaustively in one place, so a new case breaks the build instead of falling
  into the last branch (-> E48).
- **E69** `[invariant]` **Do not give a function two or more boolean parameters that select what
  it does** (Clean Code). -> Split it into the functions those combinations already name, or take
  one value that names the mode. A single clearly named on/off option may stay.
- **E70** `[invariant]` **Do not do long or unbounded work where the main actor runs it** (HIG) —
  decoding, file or database access, image resizing, sorting a whole collection. -> Do it off the
  main actor and hop back once to publish the result (`PROJECT.MAIN_HOP`; -> B13, C60).
- **E72** `[project-bound]` **Do not impose a member order or a way of splitting a large view
  that the file's neighbours do not use.** -> Follow `PROJECT.CODE_SHAPE_CONVENTIONS`: the
  order of sections, whether parts are computed properties or builder functions, and what the
  outermost part is called. -> These are the conventions most consistently followed and least
  often written down, so an imported alternative reads as a mistake to every reviewer.
- **E73** `[project-bound]` **Do not promote a one-off layout number into a shared constant,
  and do not introduce a constants layer the project does not have.** -> Leave the value where
  it is used unless `PROJECT.CONSTANTS` says such values are collected, or the same value is
  needed in a second place. -> Most projects keep layout numbers at the call site on purpose;
  hoisting them adds indirection and a file nobody else maintains.
- **E82** `[preference]` **Do not expose view implementation parts or scatter repeated
  `private var ...: some View` helpers through the main declaration.** -> Keep stored inputs,
  property wrappers, necessary initializers and `body` in the main type; put private computed
  view parts and helper methods in a same-file `private extension <ViewName>` immediately
  below it. They inherit the extension's access level. Do not move stored properties into
  an extension or hide a required public `body`/initializer. Keep an existing edited file's
  coherent shape when moving its untouched members would expand the diff (E43, E72).
- **E83** `[preference]` **Do not add `static` members to a service or view model merely to
  host a one-off helper or avoid choosing an owner.** -> Prefer a short instance operation
  where it belongs. Keep `static` only for a concrete type-level need, such as protocol
  conformance or a genuinely shared immutable value/pure operation with a clearer call site;
  state the reason when the choice is material. Do not create an extra factory, mapper or
  namespace type solely to avoid `static`, and do not move instance state into global storage.
- **E84** `[preference]` **Do not turn `init` into a hidden workflow of loading, subscriptions
  or substantial business transformations.** -> Prefer assigning injected dependencies and
  establishing a valid, cheap initial state. Put ongoing work in the existing explicit
  lifecycle/action operation. Small validation or a pure transformation needed to construct
  a valid object may stay in `init`; do not trade it for partially initialized objects,
  unnecessary optionals/lazy state, a mandatory second setup call or extra creator/mapper
  objects. Choose the simpler complete lifetime, not merely the shorter initializer.
- **E86** `[preference]` **Do not turn a display model into a source resolver or opening
  strategy.** -> Prefer a small immutable value of prepared display fields and necessary
  action identifiers, formed by the deciding role using the project's existing data owners.
  Keep business selection out of props/view getters and model initializers. A variant or
  source tag belongs only when a concrete consumer needs that distinction; do not add one
  merely because identical content can originate remotely or locally.
- **E87** `[invariant]` **Do not clear valid observable content before every loader event
  merely to assign it again on success.** -> Apply the existing retention/invalidation
  policy per transition, including loading with previous content and cache delivery. Publish
  a prepared replacement without an intermediate empty value unless the required behavior
  is to clear it; logout, a changed identity or a failure may require real invalidation.
  Reuse the owning loading state unless independent partial loading is required.

- **E88** `[invariant]` **Do not treat a defensive branch as proof of a reachable user
  scenario.** -> Establish a producer through an available action, a real external writer,
  a supported released data format or an explicit requirement before adding recovery/state.
  Trace navigation and mutation ownership; do not assume simultaneous actions on mutually
  exclusive screens. Keep hypotheses separate from observed or source-established behavior.
  Lack of reproduction alone is not proof that an existing guard is unnecessary. Use
  [engineering.md](engineering.md#reachability-before-defensive-behavior) for the trace.
- **E89** `[invariant]` **Do not migrate between intermediate formats of an unreleased
  branch without a supported consumer of those formats.** -> Base compatibility and schema
  versioning on supported released data and the final change, not development commits or
  simulator leftovers. Preserve real release migrations and state the baseline; see
  [engineering.md](engineering.md#persisted-data-in-an-unreleased-change).

## T. Tests: Unit, UI, Snapshot and Performance

These entries apply at the boundary described in [testing.md](testing.md). Production
view styling rules do not prescribe the shape of fixtures, doubles or assertion helpers.

- **T1** `[invariant]` **Do not test a copied subject or a substitute for the behavior you
  claim to verify.** -> Exercise the real production owner/renderer. Replace collaborators
  at explicit boundaries; label an extracted or recreated probe as diagnostic evidence.
- **T2** `[invariant]` **Do not make an assertion incapable of detecting the stated defect.**
  -> Derive expected results independently. Check the intended error/state/value/effect;
  existence, no crash or any error is sufficient only when that is the actual contract.
  Do not use the subject's own algorithm to calculate its expected result.
- **T3** `[project-bound]` **Do not import a test architecture, DI system, framework or base
  class from another project.** -> Read `PROJECT.TEST_STACK`, `TEST_SUPPORT` and actual
  neighbours. Reuse existing seams; add minimal infrastructure only for the requested
  boundary. Do not widen production API or add a protocol per type solely for mocking.
- **T4** `[invariant]` **Do not let tests depend on each other's mutable state or erase
  unrelated data during reset.** -> Own fixtures/overrides and resource namespaces per
  test/case, including failure paths. Resetting a global after each case does not isolate
  parallel execution; contain unavoidable shared resources explicitly and narrowly.
  Stop only owned harness processes; do not kill every listener on a port or overwrite
  another run's results as cleanup.
- **T5** `[invariant]` **Do not use elapsed sleeps, uncontrolled environment or scheduler
  luck as proof of readiness.** -> Drive a clock/event or wait for a bounded observable
  condition. Control result-affecting time, randomness and I/O unless they are the explicit
  integration boundary. A yield does not prove a race overlapped; use a handshake.
- **T6** `[invariant]` **Do not let async work or assertions outlive the test unnoticed.**
  -> Establish listeners before triggering work, await results, propagate failures, bound
  waits and stop tasks/streams/observers. Check forbidden effects after a defined completion
  or observation window; an immediate assertion can pass before the effect runs.
  Do not discard readiness results or continue into unsafe indexing after a nonfatal
  failed prerequisite; require it or guard the dependent operation. Clean owned work on
  early failure as well as on the successful path.
- **T7** `[invariant]` **Do not equate a cancellation request with safe cancellation.** ->
  Where stale work is possible, deliver it after cancellation/new intent and assert current
  state and effects remain correct. Exercise the actual owner/lifetime (E51).
- **T8** `[preference]` **Do not couple a test to arbitrary internal calls or hide the
  scenario in a large fixture factory.** -> Keep decisive inputs visible; check state,
  results and required effects. Assert call counts/order when they are a contract (for
  example no duplicate write), not merely today's implementation. Unconfigured doubles
  must not silently invent the success a scenario is supposed to establish.
- **T9** `[invariant]` **Do not assume a launch argument, seeded file or reset helper took
  effect because the test passed it.** -> Trace its consumer in the launched target and
  verify the intended initial state. Test controls must have a deliberate build/runtime
  scope; do not disable normal product behavior merely to make a test pass.
- **T10** `[preference]` **Do not locate UI by incidental index, coordinates or translated
  text when a stable semantic query exists.** -> Use `PROJECT.UI_TEST_SELECTORS`, scope to
  a meaningful container and handle actual system UI through observed queries. Text is a
  valid assertion when copy/localization is the contract; a coordinate fallback needs a
  reason and controlled geometry. Do not weaken real accessibility to obtain a selector.
- **T11** `[invariant]` **Do not count taps or navigation helper calls as a UI outcome.** ->
  Establish readiness, perform the action and assert the resulting screen/state/value.
  A page object that waited for one control proves only that control's condition; assert
  scenario-specific postconditions and guard against an off-screen or obstructed action.
- **T12** `[project-bound]` **Do not compare snapshots from an unspecified render state or
  environment.** -> Use `PROJECT.SNAPSHOT_ENVIRONMENT`: real subject, explicit state,
  deterministic resources, layout/hosting readiness and the relevant environment matrix.
  Represent a loading frame deliberately; no universal ban on loading-state snapshots.
- **T13** `[invariant]` **Do not accept failed images by bulk re-recording or weakening
  comparison.** -> Diagnose mismatch; record only new or intended changed references,
  inspect reference/actual/diff and keep names/paths stable. Tolerance/masking changes need
  a rendering reason and retained defect sensitivity. Finish with recording disabled and
  a successful comparison; recording success is not verification.
- **T14** `[invariant]` **Do not report a build, empty selection, disabled/skipped case or
  snapshot recording as passing test execution.** -> Confirm membership/plan/filter and
  inspect executed cases/count, failures, skips and exit status. Report missing execution
  as incomplete, including a new reference not yet compared.
- **T15** `[invariant]` **Do not hide a failure by retrying until green, extending delays
  or suppressing assertions.** -> Preserve diagnostics, distinguish environment/setup
  failure from behavior and correct the cause. A diagnostic rerun or adopted runner retry
  policy must leave the initial intermittent failure visible.
- **T16** `[invariant]` **Do not claim evidence beyond the boundary exercised.** -> A unit
  test of UI state does not establish real input delivery; a screenshot does not establish
  navigation, keyboard or accessibility usability. State what ran on which implementation
  and what remains unverified, using the test report criteria in `testing.md` (E45).
- **T17** `[invariant]` **Do not include task-owned temporary verification artifacts in a
  commit or merge request, or delete maintained tests as cleanup.** -> Follow the
  [temporary-test workflow](testing.md#temporary-tests-when-the-project-has-no-tests):
  inventory, run against real production code, report evidence, then remove only temporary
  tests/fixtures/runners/references/outputs and their setup changes before any commit/MR.
  Inspect both working-tree and staged changes. An explicit request for permanent tests
  retains them; deletion is neither a fix for a failed test nor proof of verification.
- **T18** `[invariant]` **Do not expand a test request's families or turn update into
  unapproved creation.** -> Carry the user's allowlist and exclusions through nested
  workflows. With no tests, `update-test` is a no-op; with uncovered diff behavior, ask
  whether to invoke `create-test` unless that creation is already authorized. A new case
  or parameter inside an existing file still creates coverage. Suggest additional
  families separately; silence, a CI gate or a nearby suite does not approve them.

- **T19** `[invariant]` **Do not report collected timings as verified regression protection.**
  -> Measure the real completed operation under the stated optimization/environment,
  consume and independently verify its output, and retain nonempty samples/dispersion.
  Use PERFORMANCE_ENVIRONMENT / PERFORMANCE_BASELINES for a matching reviewed budget
  and tested comparison. No baseline means collection only; green runner status, default
  percentages, fastest-run selection or a relaxed threshold do not establish a gate.
