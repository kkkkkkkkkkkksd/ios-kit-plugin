---
name: create-docs
description: >
  Survey this repository and create the project-fact documents the layout and testing skills read — the
  canonical grouped AI entries, project bindings, required TESTING.md, hook config and
  agent entry point; consolidate confirmed redundant facts-only skill wrappers. Use when the layout/testing skills have nothing to read
  or the user says "create documentation for agents", "set up the docs set", "there are no AI project docs", "onboard the kit",
  "adopt ios-layout-kit", "bootstrap project bindings", "подготовь проект к скилам вёрстки",
  "создай набор документов для агентов".
---

Read [runtime.md](../../rules/runtime.md) for resource paths, repository access and verification.

# Create Docs

Every name, path, command and count the kit cites is a `PROJECT.<KEY>` or a `PROJECT.DOC_MAP`
role; where nothing supplies them, every layout task re-derives the same facts and sometimes
differently. This skill derives them once and writes them down. Read
[conventions.md](../../rules/conventions.md) first — it owns the procedure this skill applies to
a whole repository — plus `reading-order.md` for the roles and
[project-documentation.md](../../rules/project-documentation.md) for output paths, exact
basenames, entry points and authorized consolidation. Follow that layout contract before writing.

## Not a template — a survey

Do not copy a document, a value, a file set or a count from another repository, including one
seen earlier in this session. Read this project, count, write what you found; a fact you did not
find is `n/a` or a named open question, never a plausible value (E44). Shared rules live in
the plugin, cited by number; project documents record observed facts and explicitly adopted
local policies, distinguishing the two. The editable `project-notes` file also provides a
place for the team's future instructions; an empty file invents no policy.

## Step 1 — Inventory the truth points that already exist

Write all newly generated project documentation in English: bindings, role documents,
project notes, agent entry-point additions, and explanatory comments in generated kit
configuration. Use concise English headings and prose regardless of the conversation's
language. Preserve exact identifiers, paths, commands, proper names and quoted source
material. User-facing reports follow the user's language. Preserve existing documents
and manual entries; do not mass-translate them as a side effect of onboarding.

Find where this project already keeps facts, before creating anything: agent entry points and
instruction files at the root, any documentation tree at any depth, project-local skills and
their reference folders, submodules or vendored repositories carrying review rules, the readme
and the setup scripts. Shapes: `find . -maxdepth 3 -name '*.md' -not -path './.git/*'`,
`cat .gitmodules` when present; inspect `.agents/skills/`, `.codex/skills/` and
`.claude/skills/`, including their references, when present.

For a new set, create the canonical entries from project-documentation.md for all applicable
roles. Existing facts stay single-owned: link detailed guides from those entries or migrate
facts out of a confirmed redundant holder. A root README/client file or local skill does not
replace the canonical AI entry tree. Preserve manual instructions and distinct project
workflows. Inspect every local skill and its scripts/references before classifying it;
first adoption also retires confirmed facts-only/obsolete kit duplicates after migration
and consumer updates. A preservation-only request or an unresolved responsibility keeps
the entry and is reported. Follow the exact retirement conditions in project-documentation.md;
do not delete custom automation or infer redundancy from names. Existing maintained agent-docs
layouts are reused unless relocation is requested.

## Step 2 — Convention census

No key arrives with a candidate list, and a spelling recalled elsewhere is invented (E44). Every
disputed point runs three steps — **harvest, count, choose** — none starting from an expected name:

1. **Harvest** from this code: `grep -rhoE '<shape pattern>' <tree> | sort -u`, matching the
   *shape* of the role — a declaration keyword, a call form, a conformance, a suffix — never a name.
2. **Count** the harvested set: `grep -rhoE '<harvested alternation>' <tree> | sort | uniq -c |
   sort -rn`, plus file coverage (`grep -rlF`) where one name repeats many times per file.
3. **Choose** by [conventions.md](../../rules/conventions.md), which owns the procedure; write the
   counts beside the choice, and two comparable candidates in different shapes make a **list**.

Explicitly adopted policies are recorded separately from the observed counts. Record
project-specific UI replacements in the project's `design-system` and `components` documents,
with bindings in `PROJECT.MODIFIER_VOCABULARY` / `PROJECT.COMPONENT_SOURCES`: resolved
module/version, applicable targets, exact declarations, replacement scope and behavior
(including accessibility for actions). Verify declarations; an installed library alone does
not make its APIs mandatory. Do not promote local policies into shared plugin rules.
Also record the requested private-extension organization and the static/initializer policy
in `PROJECT.CODE_SHAPE_CONVENTIONS`, distinguishing new-code policy from existing usage.

Establish `SCREEN_ROOT` first and treat it as a list: screens may live in several trees, test
trees mirror them, so exclude tests and generated output from every count. Where a step below
leans on history (`git log --diff-filter=A`) and history is unusable — shallow clone, fresh
import, squashed migration — rank by file count and by which form the most recently *modified*
files of that kind use, and report the ranking as history-free.

| Fact | How to establish it |
|------|---------------------|
| `SCREEN_SHAPES`, `SCREEN_FILE_SET` | Reduce every screen directory to the set of file-name suffixes it holds, then `sort \| uniq -c \| sort -rn`. Each set occurring more than once is a shape; write its file list and the criterion that selects it (loads data / has page states / static / nested page without a hosting part) |
| `SCREEN_STATE_SURFACE` | Harvest the file-name suffixes and the property-publishing forms that actually occur (step 1) before counting anything, then count directories holding a separate state file against those where published properties sit on the decision part. Record the ratio — a 3-in-30 minority is not the convention |
| `INPUT_ENTRY`, `OUTPUT_CHANNEL`, `CONTROLLER_CHANNEL` | Harvest the spellings first — every member name of the right shape on the decision part, every symbol the hosting part is called back on (`grep -rhoE '<declaration form> [a-zA-Z_][A-Za-z0-9_]*' <screen root> \| sort \| uniq -c \| sort -rn`) — then take file coverage per harvested name, and repeat across `<nav layer>` for the controller-to-navigation channel. Never score a list you brought with you. Keep every candidate that survives, say which shape each belongs to, and record how many screens use each — these are the channels B11 forbids adding another beside |
| `PAGE_STATE`, `CONTENT_STATE_SHAPE` | Read the base state type, harvest the methods that change it, then count direct assignment outside the base layer. Near-zero means "methods only"; write the methods by name. Whether those states **replace** the content or **overlay** it is only a fact if screens show it; where they do not, it is a process decision — `n/a` and an open question, never a guess |
| `DI_REGISTRY`, `DI_ACCESSOR`, `SCREEN_FACTORY` | Harvest registration forms and accessor forms separately (step 1 on the call shape), then count each set. Where two mechanisms exist, mark which is legacy by the newest file added to each (`git log --diff-filter=A`, with the history-free fallback above), and record whether an unregistered dependency fails at build time or at run time |
| `NAV_WIRING` | Take a recently added screen (`git log --diff-filter=A --name-only -- <screen root>`; without usable history, the screen whose file set matches the majority shape and whose registration sits latest in the navigation layer), grep its type name repository-wide and drop hits inside its own folder: every remaining site is one wiring point. Walk them from the calling screen to the registration and list them in that order. Do not carry over a count |
| `TOKENS_DIR`, `COLOR_ENTRY`, `FONT_ENTRY`, `STRINGS_SRC`, `ASSETS_SRC`, `GENERATED_DIRS` | Locate the files where raw colour and font values legitimately live and the modifier names screens apply; locate the copy source and whether it is fetched from outside the repository (`grep -rl 'strings\|localiz' <script dir>`); `find . -type d -name '<generated dir name>'` |
| `REGEN_CMDS` | Build the table "what changed → which generator" from the project's real task and script files (`ls`, then read the task manifest and the setup scripts), each command verified against those files per A6 |
| `TEST_TARGETS`, `TEST_STACK`, `TEST_COMMANDS` | Inventory actual tests per family, framework/version, platform/host, source/resource membership, enabled schemes/plans and wrappers/CI. A snapshot may use a unit bundle. Verify commands against scripts; distinguish discovered commands from executed evidence, actual CI gating from job presence, and planned targets from implemented ones. Use `n/a` per absent family |
| `TEST_PRESENCE` | Establish present / absent / unresolved for maintained first-party automated tests, including local packages and script-based tests. Inspect real test cases, build sources and runners; dependency tests, temporary probes, empty/planned targets and examples do not establish presence. Record scope, evidence and date/commit. Missing only one family does not mean the project has no tests |
| `TEST_SUPPORT`, `TEST_ISOLATION`, `TEST_ASYNC` | Read representative tests and helper declarations: construction/substitution seams, fixture scope, setup/cleanup, mutable resources, parallel settings, actor contracts, completion/clock/gate/wait mechanisms. Do not turn a project's DI/framework into a kit requirement or assume teardown reset makes shared state parallel-safe |
| `UI_TEST_SETUP`, `UI_TEST_SELECTORS` | Trace launch/seed/reset controls through both harness and app consumers; record actual initial-state/readiness checks and semantic query/helper sources. An unconsumed token is not implemented setup; record the gap |
| `SNAPSHOT_ENVIRONMENT`, `SNAPSHOT_BASELINES` | Read real subject/hosting/readiness helpers, relevant capture/runtime settings, baseline paths/names, record/compare controls, tolerance and artifact workflow. Distinguish configured axes from uncontrolled ones and adopted visual-review policy from unverified review history |
| `LINT_CMD`, `LINT_CONFIGS`, `FILE_LINE_LIMIT` | Find every lint config (there may be one per target), read the length rule's thresholds, and note the custom rules. Also count existing suppression directives (`grep -rl '<disable directive>' . \| wc -l`) — a large count means a blanket ban would freeze the codebase |
| `MAIN_ACTOR_ADOPTION`, `MAIN_HOP` | Count isolation annotations, explicit hops and legacy queue dispatches: full / partial / none is a fact, not a target, and it decides how hard E46 and E49 press |
| `LOCALES`, `EXTRA_CI_GATES` | Count locale directories or locale columns in the copy source and note any right-to-left one; read the CI job names — dead-code, snapshot, locale and review jobs fail builds and belong in the key. Two of these are process facts the code cannot hold: whether a new copy key **must** exist in every locale, and — where the CI configuration lives outside this repository — which jobs are mandatory. Set `n/a`, raise each as an open question, and do not infer a policy from the current file contents |

Write the result into `PROJECT.CONVENTION_CENSUS` as `<key>: <candidate> N / <candidate> M →
<chosen>`, with the commit the counts were taken at, so later tasks read instead of recount.

## Step 3 — Fill the `bindings` role document

The key registry is [PROJECT.template.md](../../templates/PROJECT.template.md) — the kit ships it in
no other form, so walk that file key by key. Each key gets a value, a list of values, or `n/a`;
what `n/a` switches off is defined in `conventions.md`. Two limits: never invent a value to
avoid an `n/a`, and never answer `n/a` for a key the template's "keys with no right to `n/a`"
section lists — those take a fact from this code or a blocking open question. Leave no `TODO`
and no `<fill:` placeholder behind.

## Step 4 — Create the role documents this project needs

For a new documentation set, create the canonical entry for every applicable role, including
when a detailed owner already exists elsewhere; link that owner instead of copying its
inventory. An absent optional role may be n/a with its reason. In a maintained set, preserve
existing entries and manual content. Role documents record what exists and what it is called,
without copying the ban list.
Select the agent-documentation root, topic groups and canonical paths using
[project-documentation.md](../../rules/project-documentation.md). A root README, client
instruction file or planning tree does not replace the default AI directory. Record
DOCS_ROOT and map existing detailed owners without duplication. Put new common entry files
at AI root and role documents in architecture/layout/testing/tooling as defined there.
Do not generate root-level role documents, a flat all-role directory, redundant history
archives or client-specific skill copies.

### Code style entry

Apply the code-style criteria in [project-documentation.md](../../rules/project-documentation.md#code-style-for-reviews)
during the survey and when filling a missing role in an existing set. Map the result in
`DOC_MAP.code-style`. Record only evidenced conventions and explicitly adopted preferences.

### Required testing entry document

Always ensure a project-owned file named exactly `TESTING.md` exists, including when the
project has no tests. In a new set, use the selected testing group (default
`AI/testing/TESTING.md`) and link any existing detailed testing guide. In a maintained set,
reuse its mapped TESTING.md and manual content. Use [TESTING.template.md](../../templates/TESTING.template.md).
Documentation with another filename does not satisfy this file requirement: preserve it
and link it from the new entry document. If several detailed testing documents exist,
`TESTING.md` is their concise entry point, not a replacement or duplicate inventory.
Apply the current-guidance/execution-record separation in project-documentation.md; do
not generate a run-history journal or reports tree merely to fill this entry.

Map `PROJECT.DOC_MAP.testing` to this exact file; it cannot be `n/a`, even when
`TEST_PRESENCE` is absent. Record the surveyed status/evidence and link actual examples,
bindings and existing owners. Preserve manual content on repeated runs, adding missing
sections without regenerating the file. Do not invent targets, helpers or commands for
absent families.

Include the template's conditional AI verification policy. When `TEST_PRESENCE` confirms
no maintained tests, explicitly mark the policy active: complex functionality must be
checked with temporary tests, which are run and removed with their task-owned setup
before any commit or merge request. Follow
[the temporary-test workflow](../../rules/testing.md#temporary-tests-when-the-project-has-no-tests).
An unresolved survey is not proof of absence; an explicit request for permanent tests
retains those tests. This kit policy is intentional content of the required entry file,
not an invented team preference or a reason to overwrite local instructions.

### Editable project notes

Always provide a discoverable, developer-editable document for the `project-notes` role,
even when the team has no additional policies yet. For a new set, create `CUSTOM-RULES.md`
in the selected root (default `AI/CUSTOM-RULES.md`), linking an existing dedicated owner or
preserving its manual content during authorized migration. In a maintained set, reuse its
mapped dedicated notes entry. Use
[CUSTOM-RULES.template.md](../../templates/CUSTOM-RULES.template.md). Write its guidance in
English, following the documentation language policy above. Map the actual path to
`PROJECT.DOC_MAP.project-notes`; link it from the bindings document and the root entry point.
A root routing file is not the new notes owner; preserve manual content and link detailed
owners when they remain distinct. First-adoption cleanup follows the shared retirement proof.
This editable entry is an intentional exception to creating only surveyed facts.

Populate it only with local instructions explicitly adopted by the team; verify APIs and
record applicability or an unresolved declaration rather than inventing a signature. Do not
preload vendor-specific requirements from the template, another project or this plugin.
Component inventories and declarations remain in their owning role documents; link them
instead of duplicating them. On a repeated run, do not regenerate or overwrite manual notes.

| Role | Must contain | Must not contain |
|------|--------------|------------------|
| `architecture` | targets, what each may depend on, where screens live versus shared UI, legacy areas closed to new code | any ban list — the plugin owns those |
| `screen-module` | one section per `SCREEN_SHAPES` entry: file set, creation order, base types, the contract between parts, a real example to read | a shape the project does not have, or a file the shape does not require |
| `navigation` | the wiring points in order, the transition mechanism, who owns modals, how bar behaviour is declared | a count carried over from anywhere else |
| `components` | the registry of what already exists, per source, with the variant knobs each takes | new components you intend to write |
| `design-system` | style and typography entry points, the modifier names, token type names, where raw values are legal, copy and asset access | colour values retyped by hand |
| `data-layer` | where non-view code lives, which models are generated versus hand-written, how errors surface | service implementation detail that the code states better |
| `imports` | which module a shared symbol comes from, and the pitfalls | a list you cannot regenerate |
| `build` | the `REGEN_CMDS` table, lint/generation entry points, actual CI gates, tracked baseline inputs versus disposable ignored build/cache outputs | a command without a verified source, or an unrun command presented as passing |
| `testing` | required `TESTING.md`: surveyed test presence, links to supported families, binding/command owners and real examples; the conditional AI policy for temporary verification in projects without tests | `n/a` for the entry document, duplicate inventories, a required DI/test framework, planned-only coverage or unexecuted commands presented as passing |
| `project-notes` | the editable team instructions file, its usage guidance, adopted local policies and links to their evidence; may start empty | invented policies, copied vendor defaults or duplicate component inventories |

## Step 5 — Hook config

Create `.ios-layout-kit.conf` from the census, preserving an existing shared or legacy
configuration and reporting drift rather than overwriting it. Use
`LINE_LIMIT` from `PROJECT.FILE_LINE_LIMIT`, `RAW_STYLE_DIRS` from the directories where raw
values are legal, `SKIP_PATHS` from generated, test, dependency and build output paths,
`RAW_COLOR_CTORS` from any project-specific colour constructor found in the token layer.
Add `.agents/ios-layout-kit/` (fallback hook state) and `.claude/.layout-touched-*`
to `.gitignore` when those runtimes are used. Keep shared `.ios-layout-kit.conf` versioned
when its values are project-wide; ignore only a deliberately local override.

## Step 6 — Entry point

Use root AGENTS.md as the shared routing entry point, following
[project-documentation.md](../../rules/project-documentation.md). Preserve unrelated manual
routing on ordinary onboarding; an authorized consolidation may move facts/policies into
their role owners and leave a concise router. Keep a needed CLAUDE.md as a client-specific
adapter with a native `@AGENTS.md` import, not a second fact owner; plain prose alone does
not load the shared file automatically. Route UI implementation directly through
create-screen, update-screen, add-component or bug-fix as appropriate. Route branch, code
and layout reviews through code-review, including the final production UI pass. Route
tests through create-test/update-test plus TESTING.md. Retain an existing local skill
only for its distinct owning workflow; do not duplicate installed test skills with local
facts-only wrappers. The plugin owns shared rules/numbers, bindings own project keys, role
documents own vocabulary and project-notes owns adopted local policies.
Describe the screen handoff: new screens use applicable existing test families for scoped
creation; changed screens update actual coverage and ask about gaps. With no tests the
handoff/update creates nothing, independently of implementation-time temporary verification.
Add a clear instruction to read the `project-notes` document before implementation and
review, applying entries relevant to the current task. Link its actual path so developers
can find where to add reminders; preserve unrelated entry-point routing.
Also link the actual `TESTING.md` and require reading its AI verification policy before
complex functional work and before a commit or merge request. When maintained tests are
absent, add an explicit routing reminder to create/run temporary tests and remove only
their task-owned artifacts before committing or opening/updating an MR; keep the full
policy in `TESTING.md`. This documentation task writes the instruction; it does not itself
create test infrastructure or temporary tests.
Verify the skills are installed before claiming the entry point is operational.

## Step 7 — Verify

- Apply the output-layout and consolidation cases in project-documentation.md. Run the
  installed [structural validator](../../scripts/validate-project-docs.py) on the actual tree;
  pass each retired path with --retired. A new set uses canonical mode; --existing-layout
  requires a surveyed maintained layout, not merely an old README or client file.
- Account for every discovered local skill and retired entry in the completion report,
  with migrated owners, replacement/evidence and remaining consumers. Keep distinct or
  unresolved automation and report it; do not claim cleanup from an empty search alone.
- Every path quoted in the documents resolves: extract the quoted paths and test each.
- Every type name quoted is declared: `grep -rn '\(class\|struct\|enum\|protocol\) <Name>'`.
- Nothing unfilled: `grep -n 'TODO\|<fill:'` over every document written — the template marks
  gaps with `<fill:`, a hand edit leaves `TODO`. Every unfilled key is `n/a` with its reason, or
  a no-`n/a` key raised as a blocking question.
- Every command in `REGEN_CMDS` and `LINT_CMD` exists in a real task or script file (A6).
- Testing facts distinguish actual targets/consumers from plans, commands discovered from
  execution performed, and uncontrolled environment from pinned settings. No long test
  run or reference recording is required merely to survey documents; report unexecuted commands.
- Run [preflight.md](../../rules/preflight.md) and show its result: which roles are now
  covered, which stay uncovered on purpose.
- The `project-notes` file exists, its map and entry-point links resolve, its guidance tells
  developers where to add instructions, and any existing manual entries are preserved.
- A project-owned `TESTING.md` exists, its `DOC_MAP.testing`, bindings and root-entry links
  resolve, and existing testing documentation/manual content is preserved. `TEST_PRESENCE`
  has evidence; confirmed absence activates the temporary-test policy and entry-point
  reminder, including cleanup before any commit/MR and honest execution reporting.

Report the census, what you created, what you left alone and why, and every open question. A
fact you could not establish is stated as such: a confident wrong value costs more than an
admitted gap.
Include a clickable path to the project-notes file and one sentence telling the developer
to put frequently missed local conventions there. Do not claim that reading guarantees
future compliance or that an unavailable SDK declaration has been verified.
Also link `TESTING.md` and state the surveyed test presence and whether the temporary-test
policy is active; unresolved presence remains an explicit discovery gap.

## Idempotence

A second run must not damage the first. Re-inventory, re-run the census, then fill
keys still open, create entries still missing, and report what was already covered. Preserve
manual content and do not repeat a completed migration. Confirmed redundant-entry cleanup
still follows the inventory/migration contract; it never authorizes deleting distinct work.
**This skill owns the first fill of a key; `update-docs` owns every later change to one** — so a value the new counts contradict is not corrected here: report it and hand it to
`update-docs`.
Ensuring the required `TESTING.md`, its conditional policy and entry-point links is an
exception to adding only uncovered roles. Repair `DOC_MAP.testing` to point to it even
when an older value points elsewhere, retaining the former document links in `TESTING.md`.
This registration repair does not authorize rewriting other filled facts or manual policies.
A component's description is derived from its **declaration**, never from its name, and it is
verified against the source before it is written down. Record, per component: what it renders,
what interaction model it has (one of N, multi, none), what its token can express (fill,
border, corner radius, font, per state), what its layout hardcodes, and **which files in this
repository already use it** — an existing call site is the pattern a later task will copy, and
a row without one sends the reader to invent instead.

Names mislead in one direction in particular: a component named after a shape or a metaphor
often plays a different role than the name suggests, and the entry that repeats the name
becomes worse than no entry at all, because a role search then rules it out on your authority.
When the name and the declaration disagree, say so in the row — start it with what the
component is *not*.

When the components document lists what exists but is **not yet used in this repository**,
frame that list as **first-use candidates, not as a cost warning**. "Zero call sites, no
pattern to copy, introducing one is a new pattern" reads as *avoid*, and an agent then extends
a familiar component instead of reading the unused one that fits — the duplicate that follows
is expensive, and the list caused it. Write instead: these exist and nothing here uses them
yet; read the declaration before ruling one out; first use costs a token factory and a registry
row. Record for each what it does and what its token can express — the fill, the border, the
indicator — because that, not the name, is what decides suitability (C77).

## What this skill may not touch

It owns documents and the kit configuration/ignore entries explicitly listed in Step 5.
New-set normalization, confirmed redundant-entry retirement and explicit relocation follow
project-documentation.md. This does not authorize production code changes, client setting
changes or removal of distinct/unresolved local automation.
It does not change, move or delete source, other configuration, project or build files — not even one it has just proved to be dead.
A file the documents describe as
unused may still be read by something the survey did not see, and removing it is a code
change: it belongs in its own commit, with its own review, raised as a finding here instead.
The same holds for scripts written while measuring — either keep them in the repository, so
a citation to them resolves, or cite the command inline and delete them.
