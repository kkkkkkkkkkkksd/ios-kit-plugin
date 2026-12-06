# Reading Order

Neutral rules first — they say how to work. Project documents second — they say what
exists here.

Test-only work follows the targeted reading and preflight in [testing.md](testing.md)
instead of the screen-role sequence below. Mixed tasks apply each workflow to its part.

| Order | Source | For |
|-------|--------|-----|
| 1 | [conventions.md](conventions.md) | which rules bind, and how to read a convention out of this codebase |
| 2 | [engineering.md](engineering.md) | how to make a change at all |
| 3 | [ui-layout.md](ui-layout.md) | screen roles, shapes, layer contract |
| 4 | [anti-patterns.md](anti-patterns.md) | the ban list, cited by number |
| 5 | [naming.md](naming.md) | names |

For changed UI behavior/layout, read the relevant topics in [apple-guidance.md](apple-guidance.md).
For project-specific UI mappings, read the project's adopted design-system and component
policies and verify their scope and resolved APIs before implementing affected UI.

Then the project's own documents, addressed **by role** through `PROJECT.DOC_MAP`, never by
filename: `bindings` (every `PROJECT.*` value the rules cite), `screen-module` (placement
and file sets), `components` (what already exists — before writing any view),
`design-system` (styles, typography, copy, assets). On demand: `navigation` when wiring a
transition, `data-layer` when loading or sending data, `imports` for a symbol's module,
`architecture` for target and dependency questions, `build` for generation and tooling,
`testing` for test targets, harnesses, fixtures, isolation and reference-image workflows. One
file may fill several roles, and a role may be `n/a`.

The `testing` entry is an exception to optional role documents: `create-docs` always
provides `TESTING.md`, including the status and AI verification policy for projects without
tests. Read it before complex functional work and before commits/MRs as well as for test
tasks. Detailed testing guides can stay in other files linked from this entry document.

Read `PROJECT.DOC_MAP.project-notes` before implementation and review, including direct
skill invocation. It contains the team's local reminders and adopted instructions; apply
entries relevant to this task, verify referenced APIs and preserve manual content. An
unmigrated call site does not revoke a policy. Report real conflicts instead of silently
choosing one. For older projects without this role, continue using existing instructions
and offer its creation through `create-docs`; do not infer missing vendor requirements.

## When a role has no document

Do not stop at the missing document, and do not substitute another project's answer.
Derive the fact from the code by the procedure in `conventions.md` — nearest sibling first,
then count the candidates and take the dominant one — and state in your summary which fact
you derived and how you established it. Then offer `create-docs`, so the fact is written
down once instead of re-derived on every task
([preflight.md](preflight.md)).

## Project rules and project skills

- `PROJECT.REVIEW_RULES`, where the project has one: read it, as a claim about the code
  rather than as the code — where the two disagree the code wins, and you say so.
- `PROJECT.PROJECT_SKILLS`, where the project has any: they run before this kit's skills for
  the same task, intake especially; follow a project skill that explicitly owns the same scope before the kit workflow,
  rather than relying on identical skill names to establish client-specific precedence.

For document creation/reorganization, read [project-documentation.md](project-documentation.md):
it owns output locations, exact names, neutral entry points and skill/fact consolidation.

Each skill lists only the extra reading its own task needs.
