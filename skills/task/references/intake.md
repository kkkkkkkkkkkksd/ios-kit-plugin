# Intake: turning a request into a screen spec

If `PROJECT.PROJECT_SKILLS` lists an intake skill, it runs first and this file only fills
the gaps its output leaves. Otherwise use the applicable fields in §2 to plan the screen.
Derive routine details from the project and skip unrelated fields.

## 1. Recognize the input shape

| What arrived | What to do |
|--------------|-----------|
| **Screenshot / design image** | Read the image, enumerate elements top to bottom. Treat pixel values as approximate — match sibling screens' spacing. Clarify only consequential details that remain unresolved. |
| **Design link** | Use available design tools. If inaccessible, ask for a screenshot or the missing details. Do not guess a layout from a URL. |
| **Design MCP available** | Pull the frame; read component, text-style and colour-style names, and map them to the project's semantic styles — never copy raw values. |
| **Ticket** | Extract goal, acceptance criteria, states, copy, analytics, entry points. Fetch it if a connector exists, otherwise ask for the text. |
| **"From screen A you go to screen B"** | Navigation task first: read A, find the case and channel it reports on, and its owner in `PROJECT.NAV_LAYER`. Check whether B exists before choosing the screen procedure. |
| **Plain description** | Read the requested outcomes and copy source. Use sibling screens for implementation conventions. Record missing product decisions in the plan. |
| **Existing screen + "add this block"** | Follow [existing screen changes](changes.md). |

## 2. Fill in the intake summary

```
Screen name:            <Screen>            (per PROJECT.TYPE_NAME_PATTERNS)
Module shape:           one entry of PROJECT.SCREEN_SHAPES + the criterion that selected it;
                        the file set then comes from PROJECT.SCREEN_FILE_SET for that shape
Screen target/folder:   per PROJECT.SCREEN_TARGET + PROJECT.SCREEN_ROOT
Shared-UI target:       per PROJECT.SHARED_UI_TARGET, for anything promoted out of the screen
Navigation entry point: calling screen + the route/case in its enum + who performs the
                        transition
Wiring points:          the PROJECT.NAV_WIRING list, each with the file that will change
Config (input params):  field: type - meaning, per PROJECT.CONFIG_SUFFIX; "none" is legal
Presentation:           push | modal | tab root | sheet, and the owner per PROJECT.MODAL_OWNER
Navigation bar:         per PROJECT.NAV_MARKERS / PROJECT.TOP_BAR: shown/hidden, title, items
States to implement:    which of content / loading / empty / error are real; replace or
                        overlay content, per PROJECT.CONTENT_STATE_SHAPE
Paged list:             is any list on this screen paged? if so, the mechanism per
                        PROJECT.PAGINATION, and how end-of-list differs from empty here
Shared component:       does the task touch a component shared from outside this repository? if
                        so, which version is resolved here and who else consumes it, per
                        PROJECT.SHARED_LIB_SOURCES; "no" is an answer
Data source:            abstraction(s) + method(s) taken through PROJECT.DI_ACCESSOR, or "static"
User actions:           list -> cases of PROJECT.INPUT_ENTRY
Outcomes:               list -> cases on PROJECT.OUTPUT_CHANNEL / PROJECT.CONTROLLER_CHANNEL
Copy:                   existing keys, or new keys + where they are added in PROJECT.STRINGS_SRC
Locales:                every PROJECT.LOCALES entry the new keys need, RTL included
Assets:                 existing entries, or new ones to add to PROJECT.ASSETS_SRC
Analytics:              events to log — optional; omit entirely where PROJECT.ANALYTICS is n/a
Snapshot test:          required by PROJECT.EXTRA_CI_GATES? which PROJECT.PROJECT_SKILLS
                        skill or agent writes it
Components to reuse:    element -> component found in PROJECT.COMPONENT_SOURCES
Unmatched elements:     nothing existing covers these (build only these)
Conventions followed:   the disputed ones, how you established each (count, sibling, document)
Open questions:         blocking unknowns
```

## 3. Clarify what blocks the current stage

Ask when copy is missing and cannot be derived from an existing key; a reachable state is
undefined; the data source is ambiguous; the owning flow or the entry point is unclear; two
shapes in `PROJECT.SCREEN_SHAPES` fit equally; or a component choice changes the requested behavior.

Do not ask about spacing that matches sibling screens, which base type or file names to use,
or whether to reuse an existing component (always yes).

## 4. Before coding

State the summary compactly. Start the agreed slice. Follow the [decision workflow](../../../rules/screen-task-plan.md#resolve-product-decisions-at-each-stage) for any dependent work.
