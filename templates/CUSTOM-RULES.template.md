# Project Instructions for AI

The team adds conventions and descriptions that AI frequently misses in this project here.
Read this file before implementation and review through the `project-notes` role in
`PROJECT.DOC_MAP`. These instructions apply only to this repository.

## How to add an instruction

Add a section with a clear title and describe:

- **Scope:** target, module or task type; exceptions where needed.
- **Action:** the concrete behavior, preferred API or prohibition for new code.
- **Evidence:** declaration, document or real call site; SDK version when relevant.
- **Reason:** a brief explanation when the choice is easy to misunderstand.
- **Verification:** behavior and accessibility checks when user interaction changes.

For example, describe a separator from the SDK, a custom view's tap handler or the adopted
padding API. An API name without scope and a verified declaration does not establish that
it exists or is suitable for every target. Write new instructions in English; preserve exact
identifiers and quoted source material.

## Team Instructions

No additional instructions yet. Add them below and remove this sentence when adding the
first one. Component inventories and signatures remain in the `components` / `design-system`
documents: link to them here and explain when to use them.

## How AI maintains this file

Preserve manual entries on repeated `create-docs` and `update-docs` runs. Do not remove an
instruction merely because legacy code differs, or promote it into shared plugin rules.
Verify links, declarations and applicability to the current target. If an API changes or a
conflict appears, report it separately; changing the team's intended policy requires an
explicit instruction. AI may add conventions the team explicitly requests, with verified
references. Do not automatically translate existing manual entries.
