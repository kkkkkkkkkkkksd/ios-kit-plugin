# Commit messages for ios-kit-plugin

These conventions apply to commits in the ios-kit-plugin repository.

Write the subject and optional body in English. Use `<type>: <description>` for the subject.

- Use 4–5 words in the description, excluding the prefix. Start with an imperative verb such as `add`, `fix`, `preserve`, `simplify` or `update`.
- Use lowercase for the prefix and first word. Preserve the casing of identifiers and product names. Omit a trailing period and emoji.
- Describe the concrete result. Avoid vague subjects such as `fix bugs`, `update files` or `make changes`. Add a body when the reason, impact or validation needs explanation.
- Choose one prefix for the primary result. Supporting tests and documentation take the production change's prefix.

| Prefix | Use when | Example |
| --- | --- | --- |
| `fix` | Correct broken or unintended behavior | `fix: preserve user notes during upgrades` |
| `feat` | Add a user-facing capability, reusable component or public API | `feat: add snapshot review support` |
| `update` | Adjust existing behavior, appearance, dependencies, configuration or tooling | `update: adjust default scan exclusions` |
| `create` | Establish initial scaffolding, an empty target or first-time infrastructure | `create: add initial plugin marketplace` |
| `refactor` | Improve internal structure while preserving observable behavior | `refactor: simplify plugin resource discovery` |
| `docs` | Change documentation only | `docs: clarify local installation steps` |
| `test` | Add or update tests, fixtures or references only | `test: cover missing plugin manifests` |
| `style` | Change source formatting, whitespace or import order only | `style: align Python import groups` |
| `revert` | Undo an earlier change and identify the original commit in the body | `revert: restore previous scan defaults` |

Use `feat` for a new feature or component and `test` for new coverage in an existing test target. Reserve `create` for initial setup. For visual UI changes, choose `fix`, `feat` or `update` according to the purpose. Prefer the more specific `fix` or `feat` whenever it applies.

Staging, committing, pushing, tagging and publishing still require the owner's authorization.
