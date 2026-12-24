# Preflight: check the project's fact set, then work either way

Check only the roles needed for the task. Reuse valid results across its stages.
Skip UI bindings and style configuration for work outside their scope.

For test-only work, use the targeted preflight in [testing.md](testing.md). It retains
the gap policy below but does not require screen shapes, navigation, DI or style-hook
configuration. Missing testing keys in older bindings are derived from the current code.

## Check

0. **Census.** Does `PROJECT.CONVENTION_CENSUS` hold a row for the idioms this task touches, and
   does the commit recorded beside it still describe this tree? A live row is a **legal
   substitute for recounting**: cite the row and its commit instead of re-deriving the count.
   Missing, undated, older than the code it describes, or contradicted by one confirming grep —
   count again by `conventions.md` and say you did.
1. **Roles.** For each `PROJECT.DOC_MAP` role the task needs: is a file mapped to it, and does
   that file exist? An uncovered role is not an error; one you did not notice is.
2. **Bindings.** Does the document holding the `bindings` role exist, and are the keys this task
   cites answered — a value, a list, or `n/a`? `TODO` counts as unanswered; `n/a` is answered and
   switches the dependent rules off.
3. **Hook config.** Is `.ios-layout-kit.conf` (or legacy `.claude/ios-layout-kit.conf`) present? Without it the style checks stay
   advisory and the token layer is not exempt, so clean code can still be flagged.

## On a gap

Derive missing facts from the checkout using [conventions](conventions.md). Mention
material gaps, evidence and the option to run `docs` once in the report. Continue without
a documentation prompt. Preserve prior decisions across implementation and review.

## The hard floor

Two facts cannot be replaced by a guess: which shapes a screen module may take
(`PROJECT.SCREEN_SHAPES`, `PROJECT.SCREEN_FILE_SET`), and how a new screen becomes reachable
(`PROJECT.NAV_WIRING`, `PROJECT.SCREEN_FACTORY`). Guessing the first yields a file set the
project's dead-code gate rejects; guessing the second yields code nothing reaches. Where the code
does not settle them either — no comparable sibling, or two mechanisms in comparable use — say so
plainly and ask the one question that unblocks you instead of
starting the module. `n/a` is not an answer for anything on this floor; the full list of keys it
may not answer is in [PROJECT.template.md](../templates/PROJECT.template.md).
