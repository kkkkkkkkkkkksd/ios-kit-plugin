# Layout Core Checklist

Every source change gets a review using the applicable sections here and its task checklist,
whether hooks are enabled or not. Each selected item is an action — a grep, a read, a
command — reported with the value behind each key it used. A key answered `n/a` retires its item
(`rules/conventions.md`); a check whose document is missing is run against the code and reported
as code-derived. Two report forms are mandatory wherever an item names one:

- **`run / not run because <reason>`** — anything needing a build, a device or a simulator, and
  every applicable gate item. "Not run: no simulator here" is a result; silence is not, and
  no key value retires an applicable item. Unrelated gates are outside scope, not failed checks.
- **`held / absent per PROJECT.<KEY>`** — items qualified "where covered", "where the project has
  one" and the like: name the branch and the key establishing it, or the item is skipped.

## Select the review scope

Always establish the diff/task boundary and read applicable project instructions (section 1);
review changed code for hygiene and relevant project gates (section 5). Select other items
by what changed, not the size of the file containing it:

| Change | Additional review |
|---|---|
| Copy/localization only | Section 3 copy/source/locale items; section 8 long copy, text scaling, labels or direction where affected |
| Styling, assets or layout | Sections 2–3 for new/replaced elements; section 8 relevant appearances, adaptive layout and accessibility |
| Actions, state, async work or navigation | Section 4 and section 8 affected behavior/lifetime; reuse if new controls were added |
| New screen/component or structural change | All applicable sections, plus the matching task checklist |
| Imports, symbols or dependencies | Section 7 module/dependency/build items; section 6 for changed structure |

An unchanged input channel, DI scheme or import block does not require a new census or full
audit for a copy edit. Consider indirect effects: longer copy can affect layout, and a changed
action can affect accessibility. Broaden review when the diff or a failure reveals such a link.
Each selected check still needs evidence; a runtime check that cannot run is reported as such.
Group remaining sections as outside scope with a brief reason. Keep the report proportional;
do not list every unaffected item or repeat a check already supported by current-task evidence.

## 1. Convention

- [ ] Relevant convention or adopted policy established for idioms this diff actually changes
      (procedure: `rules/conventions.md`) — `PROJECT.INPUT_ENTRY`, `PROJECT.SCREEN_STATE_SURFACE`,
      the channel names (`PROJECT.OUTPUT_CHANNEL` / `PROJECT.CONTROLLER_CHANNEL`),
      `PROJECT.ABSTRACTION_SUFFIX` when relevant. Cite an explicit policy, nearest precedent,
      or live census; count when usage is ambiguous. A copy-only edit does not require
      recounting DI or callback conventions. Nothing renamed, moved or converted in passing (E43).

## 2. Reuse

- [ ] Each visual element traced to a hit in `PROJECT.COMPONENT_SOURCES` — internal locations and
      external packages, searched by role and by likely name, terms and hits reported; the
      `components` role of `PROJECT.DOC_MAP` read, `held / absent`, code outranking it (C20, C21).
      For a change that required a reuse search, report one row per near candidate with its
      declaration, reuse decision and supporting `file:line`.
      **Every near candidate that was rejected is listed with the `file:line` in its own
      declaration that rules it out** — a description is not grounds for rejection (C77).
      Whatever the search left unmatched went through the component selection gate. Data a second
      screen needs or that must survive a transition comes through `PROJECT.CACHE_LAYER`,
      `held / absent`, not re-fetched per screen and with no local flag or keyed store (E66).

## 3. Styles, copy, assets

- [ ] Changed files grepped for raw colour (`PROJECT.RAW_COLOR_CTORS` included), system font API,
      ad-hoc size or weight, raw image name, appearance branch: none outside `PROJECT.TOKENS_DIR`
      (C22, C23, C25, C26); each system modifier chain checked against
      `PROJECT.MODIFIER_VOCABULARY`, `held / absent`, replaced where the project owns one (C64).
- [ ] New style and typography entries declared where `PROJECT.COLOR_ENTRY` / `PROJECT.FONT_ENTRY`
      declare theirs — `held / absent`, the site found by grep on the absent branch — new copy in
      `PROJECT.STRINGS_SRC` per `PROJECT.STRING_KEY_STYLE` for every `PROJECT.LOCALES` entry,
      never local where that source is external (C24, C31).
- [ ] Custom UI replacements follow the project's adopted mapping, with target scope and
      declarations verified (C20, C64, C71). An installed dependency alone does not prohibit
      platform counterparts; project-specific API policies stay in project documents.

## 4. Contract

- [ ] The rendering role reads only the surface `PROJECT.SCREEN_STATE_SURFACE` defines, writes
      nothing into it, calls no service and decides no transition (B7, B9); every action enters at
      `PROJECT.INPUT_ENTRY` (B8).
- [ ] Only channels legal for this shape exist — some shapes carry both
      `PROJECT.OUTPUT_CHANNEL` and `PROJECT.CONTROLLER_CHANNEL`, so the check is "nothing beyond
      that set" (B10, B11).
- [ ] Page state changed only as `PROJECT.PAGE_STATE` allows, arranged as
      `PROJECT.CONTENT_STATE_SHAPE` defines (grep for assignment to the state field outside the
      mechanism's own type — expect none) (B16, B17).
- [ ] Failures reach `PROJECT.ERROR_ENTRY` or `PROJECT.INLINE_ERROR_ENTRY`, none discarded (B14);
      long-lived closures capture weakly, state is mutated after `PROJECT.MAIN_HOP` and pushed no
      further than `PROJECT.MAIN_ACTOR_ADOPTION` reports (B13, D35, E49).
- [ ] Every subscription the diff adds is held for its owner's lifetime and released with it: grep
      the diff for each subscription and match it to the token kept per `PROJECT.SUBSCRIPTION_STORE`
      — report "N subscriptions / N tokens held", `held / absent` where that key is `n/a` (B74).
- [ ] Changed display projections carry prepared fields/action inputs rather than source
      resolution; source/config variants correspond to a real consumer difference (E86, D33).
      Intermediate events preserve or invalidate ready data according to policy (E87).
- [ ] For [actions that open another screen](../rules/ui-layout.md#action-availability-and-navigation),
      compare the availability check with the handler after a selection change or missing
      input. Verify who builds the destination config and which item supplies each field.
- [ ] The hosting role does the base setup the project requires of it — style-layer background,
      bar behaviour via `PROJECT.NAV_MARKERS`, embedding — read off the nearest sibling of the
      same shape: quote it as `file:line` and list the setup calls taken from it (C29, D36).

## 5. Placement, hygiene, gates

- [ ] `PROJECT.LINT_CMD` run with `PROJECT.LINT_CONFIGS` and clean on changed files, reported
      `run / not run because`: unused imports and length come from that run, not a document; a
      suppression carries its reason (E42); no file over `PROJECT.FILE_LINE_LIMIT` (`wc -l`).
- [ ] Nothing added under `PROJECT.LEGACY_DIRS`; no second top-level type unrelated to the file's
      own beyond `PROJECT.SAME_FILE_TYPES`; no unrelated declarations at the bottom of a view
      file; the view's own private extensions are allowed there (A1, A4, E82);
      nothing under `PROJECT.GENERATED_DIRS` hand-edited (A6).
- [ ] Each new file inside the tree `PROJECT.PROJECT_GENERATOR` picks up (read the manifest: a
      folder entry may cover it, else its file list needs a row), and the `PROJECT.REGEN_CMDS` row
      for what changed run, `run / not run because`, the command first verified per A6.
- [ ] Every applicable `PROJECT.EXTRA_CI_GATES` item — snapshot test for the changed layout, new
      keys in all `PROJECT.LOCALES`, dead-code pass — reported `run / not run because`. This item
      is never retired by a key value: an empty or `n/a` gate list is itself the reported reason.
- [ ] For complex functional changes when `PROJECT.TEST_PRESENCE` confirms no maintained
      tests, the temporary-test policy in project `TESTING.md` / `rules/testing.md` was
      followed: actual cases/results reported and task-owned verification artifacts/setup
      removed before any commit/MR, preserving existing and unrelated work (T17).
- [ ] Diff grepped for force unwrap, try or cast, debug printing, commented-out code, a marker
      naming no task, a catch-all over a project-owned enum, non-English comments (E40, E41, E48,
      E53).
- [ ] Ban list re-read against the diff, the report listing the ids checked (a section range where
      the whole section is inapplicable, with why); plus `PROJECT.REVIEW_RULES` `held / absent`,
      read as a claim the code can outrank; `PROJECT.BAN_COUNT` quoted where the project numbers
      its rules, `held / absent`. Nothing in the diff unasked for (E43), inventions named (E44).

## 6. Shape of the code

- [ ] Material added recovery branches and state have a reachable producer or an explicit
      requirement (E88); use the causal trace in `rules/engineering.md`. Report unproven
      scenarios as hypotheses, including during deletion reviews. A fixture alone is not evidence.
- [ ] Persisted-data changes compared with the supported release baseline and final branch
      state (E89); no compatibility for unshipped intermediate formats without a supported
      consumer. Report the baseline and final schema step when this check applies.

- [ ] Member order, the way any large view is split, and the name of its outermost part match
      `PROJECT.CODE_SHAPE_CONVENTIONS` — or, where that key is absent, the nearest sibling
      file, quoted as `file:line` (E72).
- [ ] New custom view keeps stored inputs, property wrappers, required initializer and `body`
      in its main declaration; private computed parts/helpers live in a same-file private
      extension below it, with only the necessary API exposed. Any material departure is
      explained; unchanged legacy members were not moved just to satisfy the preference (E82).
- [ ] New `static` members and initializer workflows in services/view models reviewed for
      a concrete need, dependency ownership and lifetime. No extra mapper/creator object,
      partially initialized state or redundant setup step introduced merely to avoid them
      (E83, E84). Routine dependency assignments need no individual justification.
- [ ] No platform primitive called directly where `PROJECT.MODIFIER_VOCABULARY` lists a wrapper
      for it, and no one-off layout number hoisted into a constant the project does not keep
      (C71, E73). Where either key is absent, say so.
- [ ] Simplicity measured against `PROJECT.SIZE_LIMITS`, not asserted: report the longest function
      and the deepest nesting you added in the form "function N lines against limit M, nesting K
      against limit L", limits quoted from that key's counted values and never from
      `PROJECT.LINT_CONFIGS` (E67, `rules/engineering.md`).

## 7. Imports
- [ ] Each symbol new to a changed file mapped to its declaring module, evidence per symbol — the
      `imports` role (`held / absent`) or the grep that found it, `file:line`; none by name (A62).
- [ ] Each changed file read against its import block: every symbol covered by a declared module,
      every declared module still used; imports added and removed listed, else "none changed" (A63).
- [ ] A type from an external package imported as the product that declares it, read off the
      dependency manifest, and that module legal for the target being edited (A62, A5).
- [ ] Import order, grouping and style copied from the nearest sibling file, quoted `file:line` (E43).
- [ ] Build, or at minimum a type check, run over the changed targets: `run / not run because
      <reason>` — no key value retires this item.

## 8. Apple behavior and accessibility

- [ ] Applicable topics in [apple-guidance.md](../rules/apple-guidance.md) used for the changed
      flow. Custom actions have accessible labels/roles/activation and correct disabled,
      selected and pressed behavior; hit regions checked, normally at least 44×44 pt for iOS
      custom actions, without overlap (C55, C56, C59, C85).
- [ ] For an actionable row with inline links, activating the row outside the links fires
      its action once. Each link, including a wrapped continuation, opens its own target
      without firing the row action. For positional mappings, check that a missing target
      cannot redirect a later link to the wrong destination.
- [ ] Large text/long copy, supported appearances, Increase Contrast, essential states without
      color alone, directional layout and Reduce Motion checked where affected (C54-C58, C85,
      E61). Device/simulator/Accessibility Inspector results are `run / not run because`;
      source inspection is identified separately and never reported as a runtime pass.
- [ ] Where the diff changes async loading/model ownership, lifetime/cancellation, expected
      cancellation errors and superseded-result handling verified; SwiftUI reference state
      ownership follows the supported observation mechanism (B13, C60, E51). No unowned Task
      or recreation of an owned model through repeated view construction.
- [ ] Material tradeoffs, exceptions or uncertain SDK/platform behavior explained with the
      applicable rule and source. Routine lines were not individually justified.
