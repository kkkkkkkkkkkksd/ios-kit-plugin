# Contributing to ios-kit-plugin

These conventions apply to development of this repository. Projects using the plugin follow their own workflow.

## Branches

Use `develop` for ongoing work. Changes can accumulate there across multiple commits while the three plugin manifests keep the current release version. Keep `main` as the default branch because the installation command in the README follows it. Advance `main` when shipping a release.

## Releases

1. On `develop`, review the changes since the previous release tag. Choose the next version and set it in `plugin.json`, `.codex-plugin/plugin.json` and `.claude-plugin/plugin.json` together.
2. Run `python3 -m unittest discover -s tests -v` and verify that the repository marketplace reports the intended version. Include the version change in the commits being released.
3. Merge the tested `develop` into `main`. Create an annotated tag named `v<version>` on the resulting release commit. Push `main` and that tag together.
4. Publish a GitHub Release for that tag. Under **Что нового**, describe the changes users will notice since the previous release. Include upgrade instructions when users need to take action.
5. Verify the remote tag points to the release commit and the release page is public to repository readers. Bring `develop` up to date with `main` and resume work on `develop`.

The tag identifies a specific version for users who pin their installation. The GitHub Release provides the release notes. The README installation continues to follow the latest published state of `main`.

## Commit messages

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
