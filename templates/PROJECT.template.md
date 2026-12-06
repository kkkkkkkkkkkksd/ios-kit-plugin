# Project Bindings — <fill: project name>

Every target, path, type name, command, threshold and count that the rules, checklists and skills
cite as `PROJECT.<KEY>` is indexed here, with detailed facts owned by the mapped role entries.
Porting the kit means surveying this repository and filling its project documents; shared
plugin rules are not copied into the project. It is filled by the `create-docs` skill, surveying and counting
**this** repository: a value is read out of this code now, never recalled from how another project
did it. `update-docs` re-runs the survey once the code has moved on and this file has drifted.

## How to fill it

- A value may be a **list** — several module shapes, several regeneration commands, two input
  entries. Write all of them and say which belongs where; the rules accept lists.
- **`n/a` is legal and final for most keys.** What it switches off is defined once, in
  `rules/conventions.md`; it is not a gap for a later run to fill. The keys it may **not** answer
  are listed under "Keys with no right to `n/a`" below.
- Never invent: either the value came from this code, or it is `n/a` plus an open question named in
  your report — a plausible value costs more than an admitted gap.
- **Mixed convention:** write both variants with their counts and add "follow the neighbour";
  resolution by proximity is in `rules/conventions.md`, and no rule may demand one variant.
- Third column says **how the fact was established** — a count (`24 / 2`), the file to read as the
  worked example, a lint config, a task file — so later tasks read instead of recount.
- Distinguish observed facts from an explicitly adopted new-code policy. Record the policy's
  source and target scope; conflicting legacy counts are reported, not used to erase it.
- Placeholders read `<fill: the fact to establish>`; none may survive into a finished file.

## Keys with no right to `n/a`

`rules/preflight.md` names a hard floor: facts no guess replaces. These keys sit on it, because
"this project has no such thing" is never true of them — every project that renders a screen has
each of them, spelled somehow. For these the only admissible answers are a fact read out of this
code, or a named open question that blocks the work until it is answered.

| Key | Why `n/a` cannot answer it |
|---|---|
| `SCREEN_SHAPES` / `SCREEN_FILE_SET` | a module is some set of files; no answer yields a set the dead-code gate rejects |
| `NAV_WIRING` / `SCREEN_FACTORY` | something makes a screen reachable and something assembles it; without both, new code is unreachable |
| `INPUT_ENTRY` | user actions enter somewhere; with no answer every task invents its own entry |
| `SCREEN_STATE_SURFACE` | state reaches the rendering role by some route — name the route |
| `TOKENS_DIR` / `COLOR_ENTRY` | raw style values are legal somewhere, even if that somewhere is one file |
| `STRINGS_SRC` | copy comes from somewhere; if it comes from literals in view code, that is the fact to write |
| `COMPONENT_SOURCES` | the set of places to search may be one directory, never nothing |

A detail *inside* one of them may still be `n/a` — a shape with no hosting part, an
`INLINE_ERROR_ENTRY` that is not separate, a shape whose state surface is one property. The key
itself may not: an `n/a` here is an unfinished survey, not a project without the mechanism.

## Identity and tooling

| Key | Value | Established by |
|---|---|---|
| `DOCS_ROOT` | `<fill: established agent-documentation root, default AI; canonical grouped role paths and migration conditions are owned by rules/project-documentation.md>` | `<fill: directory/entry-point survey or explicit user destination>` |
| `PLATFORM` | `<fill: minimum OS version, language mode, which UI stacks are in use and in what proportion>` | `<fill: build manifest>` |
| `APP_TARGETS` | `<fill: product targets incl. extensions, and the build configurations>` | `<fill: >` |
| `SCREEN_TARGET` / `SHARED_UI_TARGET` | `<fill: where screens actually live — may be an app target, may be several trees; and the layer of base UI types and tokens if it is separate, else n/a>` | `<fill: >` |
| `FRAMEWORK_TARGETS` / `TEST_TARGETS` | `<fill: remaining targets with their roles and allowed dependencies; test targets by kind — unit / UI / snapshot, n/a per kind absent>` | `<fill: >` |
| `LEGACY_DIRS` | `<fill: trees closed to new code — edited in place, never extended; n/a>` | `<fill: newest file added there>` |
| `TOOL_MANAGER` / `DEP_MANAGER` / `PROJECT_GENERATOR` | `<fill: how pinned tool versions are obtained; which dependency mechanisms are in use (may be several); whether the IDE project is generated from a manifest or committed>` | `<fill: >` |
| `LINT_CMD` / `LINT_CONFIGS` / `FILE_LINE_LIMIT` | `<fill: the command actually run (a list if one per target); every lint and format config with the custom rules a layout task can trip; the length threshold, its severity, and how many files already exceed it; n/a>` | `<fill: task or script file, the length rule>` |
| `SIZE_LIMITS` | `<fill: the thresholds this code actually runs at — typical and outer function length, nesting depth, view-file length, setup-method length — as p90 over the files you read. Not copied from the lint configuration, which commonly has the length and nesting rules switched off; where a lint rule is on and stricter, the stricter number wins>` | `<fill: files counted, the p90 values>` |
| `EXTRA_CI_GATES` | `<fill: what else fails a build — dead-code scan, snapshot tests, missing locale keys, review job; n/a. Where the CI configuration lives outside this repository, which jobs are mandatory is a process fact: n/a plus an open question, never inferred>` | `<fill: CI job names>` |

`REGEN_CMDS` — one row per kind of change, since one command rarely covers all. Verify each
against the real task or script file, per `rules/anti-patterns.md` A6.

| What changed | Regenerate with | Established by |
|---|---|---|
| `<fill: added / removed / moved a source file>` | `<fill: command>` | `<fill: task or script file>` |
| `<fill: added a copy key>` | `<fill: command; note if the source is outside this repo>` | `<fill: >` |
| `<fill: added an asset>` | `<fill: command>` | `<fill: >` |
| `<fill: API model changed; add a row per generator this project has>` | `<fill: command; n/a if models are hand-written>` | `<fill: >` |

## Document map

`DOC_MAP` resolves actual owners. Choose DOCS_ROOT and canonical new-file group paths through
[rules/project-documentation.md](../rules/project-documentation.md). A new set maps each
applicable role to its canonical entry; that entry may link existing detailed owners without
copying their inventory. Maintained agent-docs layouts retain their mapped owners unless
relocation is requested. A genuinely absent optional role is n/a with its reason. First
adoption consolidates confirmed redundant facts-only skill entries under the shared contract.
Validate the resulting tree with the installed scripts/validate-project-docs.py.

| Role | File | Covered? |
|---|---|---|
| `bindings` | `<fill: this file's path>` | `<fill: yes>` |
| `code-style` | `<fill: CODE_STYLE.md or existing style owner; n/a with reason if unnecessary>` | `<fill: scoped policy links and dated examples>` |
| `project-notes` | `<fill: editable local instructions document; dedicated CUSTOM-RULES.md in DOCS_ROOT, not the root router>` | `<fill: yes, even when no extra instructions have been added>` |
| `architecture` | `<fill: >` | `<fill: yes / no / partial — what is missing>` |
| `screen-module` | `<fill: >` | `<fill: >` |
| `navigation` | `<fill: >` | `<fill: >` |
| `components` | `<fill: registry of what already exists, if any>` | `<fill: >` |
| `design-system` | `<fill: >` | `<fill: >` |
| `data-layer` | `<fill: >` | `<fill: >` |
| `imports` | `<fill: which module a shared symbol comes from; n/a>` | `<fill: >` |
| `build` | `<fill: >` | `<fill: >` |
| `testing` | `<fill: required TESTING.md in DOCS_ROOT/testing, default AI/testing/TESTING.md; link existing detailed guides from it>` | `<fill: yes even when no tests exist; never n/a>` |
| `REVIEW_RULES` | `<fill: the project's own review-rule file; n/a>` — verify against the code before citing it: rule files outlive the code they describe, and the code wins | `<fill: >` |
| `PROJECT_SKILLS` | `<fill: distinct project-local workflows, not copies of installed skills or facts-only wrappers; n/a with reason when none remain>` | `<fill: >` |

`TESTING.md` is always created or reused with that exact basename. It records test presence
and the conditional temporary-test policy, even in a project without test infrastructure;
existing testing guides with other names stay linked from it. Map `DOC_MAP.testing` to
this entry file and link it from the root AI instructions. Use
[TESTING.template.md](TESTING.template.md) and preserve manual content on repeated runs.

`project-notes` is created even when initially empty: it is the team's discoverable place
for frequently missed local instructions, not an inferred convention. Read it before
implementation and review; preserve manual entries during documentation updates. Link the
actual file here and from the root agent entry point. Other roles keep ownership of their
inventories and API facts; project notes link to them when needed.

## Testing

Survey each existing family separately. A snapshot target may be a unit bundle; classify
by what is asserted. Absent families/support are `n/a` with evidence, not requirements to
install a framework. Older bindings remain usable: derive missing keys for the current
test task and add facts only through the documentation workflow. No screen/DI key is a
prerequisite for a test-only task.

`TEST_PRESENCE` uses present / absent / unresolved, never `n/a`. An unresolved survey
does not activate the absence policy and does not excuse required verification.

| Key | Value | Established by |
|---|---|---|
| `TEST_PRESENCE` | `<fill: present / absent / unresolved for maintained first-party automated tests; include actual cases in local packages/scripts, exclude dependency tests/examples/known temporary probes/planned-only targets; record surveyed scope and whether the no-tests temporary verification policy is active>` | `<fill: test sources, build/runners, date/commit; absence must be established, not guessed from a missing family>` |
| `TEST_STACK` | `<fill: per family, source/resource roots, actual framework and resolved version, platform/host, manifest, enabled scheme/test plan and discovery/membership rules; link TEST_TARGETS rather than duplicate it>` | `<fill: nearby tests, dependency lock, manifest and plan>` |
| `TEST_COMMANDS` | `<fill: per family, actual wrapper/command, setup/regeneration, focused filter syntax, destination/runtime/toolchain, execution/parallel settings, result paths and CI failure propagation; distinguish discovered commands from executed results; n/a per absent family>` | `<fill: task/scripts, plans, CI jobs; date/environment and result for commands actually run>` |
| `TEST_SUPPORT` | `<fill: existing fixture builders, assertion helpers and doubles; construction/substitution seams; scope/location of local vs shared support, caller-location forwarding and unconfigured-double behavior; n/a>` | `<fill: declarations and representative consumers>` |
| `TEST_ISOLATION` | `<fill: ownership/reset/restoration of mutable state, files/databases/preferences, overrides, accounts, ports/processes and per-run outputs; parallel constraints and justified serialization; n/a>` | `<fill: setup/teardown, harness and parallel configuration>` |
| `TEST_ASYNC` | `<fill: actor/thread contracts, subscription/start/completion signals, clock/scheduler/gates, bounded waits and cancellation/cleanup conventions; n/a for synchronous-only tests>` | `<fill: actual helpers and async consumers>` |
| `UI_TEST_SETUP` | `<fill: launched app/runner boundary, implemented launch/seed/reset consumers, local mock or dedicated E2E environment, permissions, lifecycle and diagnostic collection; n/a>` | `<fill: both harness and application handling; starting-state evidence>` |
| `UI_TEST_SELECTORS` | `<fill: semantic identifier/query source, scoping, existing page/screen helpers and readiness conditions; n/a>` | `<fill: app declarations and actual test consumers>` |
| `SNAPSHOT_ENVIRONMENT` | `<fill: real renderer/hosting/layout readiness, capture viewport/scale/traits and relevant runtime/toolchain, fonts/assets, locale/time zone, appearance/text size, async media and animation controls; distinguish known from uncontrolled axes; n/a>` | `<fill: helper declarations, plan, CI and representative tests>` |
| `SNAPSHOT_BASELINES` | `<fill: reference/actual/diff paths, naming, source/resource handling, recording scope and default mode, compare command, tolerance/masks, visual-review process and artifact retention; n/a>` | `<fill: helper, references, scripts and adopted policy; do not infer review history from image presence>` |
| `PERFORMANCE_ENVIRONMENT` | `<fill: implemented workload/metric boundaries, dataset sizes, per-iteration reset/cache policy, optimized measured modules, hardware/architecture/runtime/SDK, host, debugger/diagnostics/coverage and execution concurrency; n/a when absent>` | `<fill: actual cases, generated scheme/plan, compiler flags and runner evidence>` |
| `PERFORMANCE_BASELINES` | `<fill: collection-only or reviewed regression gate; baseline/budget provenance, environment/workload key, acceptance/storage/comparison command, variance policy, failure propagation and result artifacts; never infer acceptance from a green timing run>` | `<fill: observed measurements, applied baseline and tested comparison; n/a when absent>` |

## Where code goes

| Key | Value | Established by |
|---|---|---|
| `SCREEN_ROOT` | `<fill: path template(s); a list if screens live in several trees>` | `<fill: >` |
| `SUBVIEW_LEVELS` | `<fill: placement levels from local to shared, in order; a project may have 1, 2 or 3, and the most local one may be empty>` | `<fill: count per level>` |
| `COMPONENT_SOURCES` | `<fill: every place to search before writing a component, incl. external packages and do-not-extend legacy>` | `<fill: >` |
| `TOKENS_DIR` | `<fill: the token layer — the only place raw style values are legal>` | `<fill: >` |
| `NAV_LAYER` / `DATA_LAYER` / `ANALYTICS` | `<fill: where navigation and screen registration live (may be another target); where non-view code lives and which models are generated vs hand-written; where events are declared and how a screen reports them, n/a if the screen layer has none>` | `<fill: count in screen tree>` |

## Screen shape

One row per shape that occurs more than once here. Several shapes is the normal case, and both the
file set and the state surface belong to the shape, not to the project — add or drop rows to match
what the count found.

| `SCREEN_SHAPES` | Applies when | `SCREEN_FILE_SET` (creation order) | `SCREEN_STATE_SURFACE` |
|---|---|---|---|
| `<fill: name>` | `<fill: criterion — loads data, has page states>` | `<fill: files>` | `<fill: separate state object / properties published on the decision part / …>` |
| `<fill: name>` | `<fill: criterion — no remote state>` | `<fill: files>` | `<fill: >` |
| `<fill: name>` | `<fill: criterion — static or nested page, no hosting part>` | `<fill: files>` | `<fill: >` |

| Key | Value | Established by |
|---|---|---|
| `SCREEN_BASE` | `<fill: base types, per shape>` | `<fill: >` |
| `PAGE_STATE` / `CONTENT_STATE_SHAPE` | `<fill: the loading/empty/error mechanism, the methods that change it, whether direct assignment is allowed, and whether those states replace the content or overlay it — the last is a process fact where no screen shows it: n/a plus an open question>` | `<fill: assignment count outside the base layer>` |
| `INPUT_ENTRY` | `<fill: the single entry point for user actions; a list if shapes differ>` | `<fill: count per spelling>` |
| `OUTPUT_CHANNEL` / `CONTROLLER_CHANNEL` | `<fill: the channel out of the decision part, and the hosting part → navigation channel; a shape may legally have both, and no second one is ever added beside them>` | `<fill: counts>` |
| `ERROR_ENTRY` / `INLINE_ERROR_ENTRY` / `ERROR_PRESETS` / `RETRY` | `<fill: the one error entry point; the inline/transient surface if separate, else n/a; where ready-made error states are declared; the retry contract, n/a if there is none>` | `<fill: >` |
| `NAV_MARKERS` / `TOP_BAR` / `MODAL_OWNER` | `<fill: how bar behaviour is declared; what draws the title when the system bar does not, else n/a; who owns sheets and modals — navigation layer or the screen itself>` | `<fill: >` |

`NAV_WIRING` — the edits that make a new screen reachable, in the order they are made. **Their
number differs between projects — 2, 3, 6 — so establish it by walking one recently added
screen:** grep its type name repository-wide, drop hits inside its own folder, and each remaining
site is one point. Never carry a count over from another project or from a document.

1. `<fill: first edit — file and what is added>`
2. `<fill: second edit>`
3. `<fill: add or drop rows to match the walk>` — established by `<fill: screen walked, commit>`

## Mechanisms

| Key | Value | Established by |
|---|---|---|
| `DI_REGISTRY` / `DI_ACCESSOR` / `SCREEN_FACTORY` | `<fill: where dependencies are registered and how they are obtained at the point of use, marking which mechanism is legacy if there are two; what assembles a screen with its dependencies, and whether a missing registration fails at build or at run time>` | `<fill: counts, last-added dates>` |
| `MAIN_HOP` / `MAIN_ACTOR_ADOPTION` | `<fill: the accepted way back to the main actor before mutating state; and adoption as full / partial / none — a fact, not a target, setting how hard the isolation rules press>` | `<fill: count per idiom>` |
| `PAGINATION` | `<fill: the pagination mechanism; n/a>` | `<fill: >` |
| `CACHE_LAYER` | `<fill: the layer of caching loaders — how an existing one is extended and a new one added, and how the lifetime or cache-use policy is set where it provides for one; n/a if every screen loads for itself>` | `<fill: count of loaders that cache vs ad-hoc stores in the screen tree>` |
| `SUBSCRIPTION_STORE` | `<fill: how a subscription's token is kept for the owner's lifetime — the cancellation collection, the subscribe helper the project uses — and where both are declared; n/a if nothing here is reactive>` | `<fill: count of the helper vs the raw subscribe call, and of stored tokens>` |
| `SHARED_LIB_SOURCES` | `<fill: components and helpers that live outside this repository: where the source is, how the version is pinned here, which other consumers exist and what each of them resolves; n/a>` | `<fill: dependency manifest and lock entry, consumers named by their owner>` |
| `LOGGER` | `<fill: the type or facade the project logs through, its levels, where output lands and how a developer reads it; n/a and what replaces it>` | `<fill: harvest logging call sites and count the spellings; raw printing does not count — it is banned and blocked>` |
| `SESSION` / `STORAGE` / `THEME_ENTRY` | `<fill: the only accepted way to reach session state, persisted state, and the theme if it is app state; n/a each>` | `<fill: >` |

## Resources

| Key | Value | Established by |
|---|---|---|
| `COLOR_ENTRY` / `FONT_ENTRY` | `<fill: where semantic colour styles and typography are declared, and which modifiers screens apply>` | `<fill: >` |
| `STYLE_TOKEN_TYPE` / `RAW_COLOR_CTORS` | `<fill: what the style token types are called; and any project-specific raw-colour constructor — the hook cannot guess it, copy it into the hook config>` | `<fill: token layer file>` |
| `STRINGS_SRC` / `STRING_KEY_STYLE` / `STRING_LITERAL_EXCEPTIONS` | `<fill: the copy source, whether it is fetched from outside this repository and must not be edited locally; key style hierarchical or flat and the accessor used in view code; when a bare literal is acceptable — empty string, no letters>` | `<fill: >` |
| `ASSETS_SRC` / `GENERATED_DIRS` | `<fill: asset catalogues and their accessor; generated trees and whether committed — edit the source, never the output>` | `<fill: >` |
| `LOCALES` | `<fill: the locales and whether any is right-to-left. Whether a new key must exist in all of them is a process fact — n/a plus an open question unless the copy source or a gate enforces it>` | `<fill: >` |
| `CONSTANTS` | `<fill: where shared numeric constants live; n/a if the convention is a local per-file group>` | `<fill: >` |
| `MODIFIER_VOCABULARY` | `<fill: the project's own modifiers that are preferred over their system counterparts, each with the file it is declared in and what it replaces; n/a>` | `<fill: harvest first — declarations extending the view and image types and public modifier-returning functions in the design-system layer — then count applications per name across the screen tree and keep the ones that occur>` |

Concrete component/modifier replacement policies belong in this project's `design-system`
and `components` documents via `DOC_MAP`, not in shared plugin rules. Record the resolved
module/version and applicable targets via `SHARED_LIB_SOURCES`/`COMPONENT_SOURCES`.
In `MODIFIER_VOCABULARY`, include verified signatures, replacement scope and behavior;
for actions, identify who supplies accessibility, pressed and disabled behavior. Distinguish
observed usage from adopted policy: neither installation alone nor an API name supplied by
a request proves a mandatory mapping or a valid declaration. Legacy usage does not revoke
an explicitly adopted policy for new code.

## Naming

| Key | Value | Established by |
|---|---|---|
| `CONFIG_SUFFIX` / `ABSTRACTION_SUFFIX` / `SAME_FILE_TYPES` | `<fill: suffix of a screen's input config and how common it is — parameters may instead go to the factory; suffix of an abstraction protocol; which types legally share a file with the main type; n/a each>` | `<fill: counts>` |
| `CODE_SHAPE_CONVENTIONS` | `<fill: order of members; placement/access level of computed view helpers and same-file private extensions; required public API and stored properties; initializer responsibilities and type-level helper policies; whether view parts are properties or builder functions; placement of one-off layout numbers>` | `<fill: adopted policy and its scope distinguished from observed legacy usage; nearest files and counts where needed>` |

| `TYPE_NAME_PATTERNS` role | Name pattern | Established by |
|---|---|---|
| `<fill: hosting part>` | `<fill: pattern>` | `<fill: matches vs alternatives>` |
| `<fill: view>` | `<fill: >` | `<fill: >` |
| `<fill: decision part>` | `<fill: >` | `<fill: >` |
| `<fill: state / props object>` | `<fill: >` | `<fill: >` |
| `<fill: user-action, outward and navigation enums; add a row per role named distinctly here>` | `<fill: >` | `<fill: >` |

## Counters

`BAN_COUNT`: `<fill: how many numbered rules the project's own list has; n/a if it does not number
them — "re-check all N" is then meaningless and the item reads "the project's review rules were
run">`. Established by `<fill: >`.

`CONVENTION_CENSUS` holds the counts behind the disputed keys above, so no later task recounts them
and a reader sees when the census went stale. One row per point actually disputed; re-run it when
the date is old or a value contradicts the code.

| Convention | Candidates with counts | Conclusion | Established by | Date / commit |
|---|---|---|---|---|
| `<fill: key>` | `<fill: candidate N / candidate M>` | `<fill: chosen / list / mixed — follow the neighbour>` | `<fill: count command or files read>` | `<fill: >` |
| `<fill: key>` | `<fill: >` | `<fill: >` | `<fill: >` | `<fill: >` |

## Fill checklist

- [ ] No `<fill:` remains anywhere; no `TODO`; every `n/a` carries its reason.
- [ ] No key from "Keys with no right to `n/a`" is answered `n/a` — each holds a fact or a
      blocking open question.
- [ ] Every path quoted resolves, and every type name quoted is declared, in this repository.
- [ ] Every `REGEN_CMDS` and `LINT_CMD` command exists in a real task or script file (A6).
- [ ] Every `CONVENTION_CENSUS` count carries the date or commit it was taken at.
- [ ] `NAV_WIRING` and `SCREEN_SHAPES` came from walking real screens, not from another project.
- [ ] `DOC_MAP` maps this file to `bindings`, and every uncovered role is `n/a` on purpose.
- [ ] `DOC_MAP.testing` maps to an existing project-owned `TESTING.md`, never `n/a`;
      its test presence/evidence, conditional temporary-test policy and root AI-entry link
      are present, including when there are no maintained tests.
