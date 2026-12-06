# Preflight: check the project's fact set, then work either way

Every layout skill runs this before step 1. A few reads, and it decides whether the task reads
its facts or derives them.

For test-only work, use the targeted preflight in [testing.md](testing.md). It retains
the gap/offer policy below but does not require screen shapes, navigation, DI or style-hook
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

Offer `create-docs` — or `update-docs`, where documents exist but contradict the code — naming the
missing roles and keys in one line with three parts: what is missing, what it costs now, what it
costs to leave it. No second sentence, no persuasion. Then continue whatever the answer: derive
each missing fact from code by the procedure in `conventions.md` and record in the summary which
facts you derived and how. A missing document never blocks a task.

Offer once per user task, before work, when a relevant gap is first found. Remember an
explicit decline throughout that task, including nested skills, review, retries and
continuations; continue deriving facts from code without offering again. A new independent
task may merit a fresh offer. Do not persist this as a repository-wide preference or create
tracking files. This suppresses optional documentation offers, not a genuinely blocking
question under the hard floor below.

## The hard floor

Two facts cannot be replaced by a guess: which shapes a screen module may take
(`PROJECT.SCREEN_SHAPES`, `PROJECT.SCREEN_FILE_SET`), and how a new screen becomes reachable
(`PROJECT.NAV_WIRING`, `PROJECT.SCREEN_FACTORY`). Guessing the first yields a file set the
project's dead-code gate rejects; guessing the second yields code nothing reaches. Where the code
does not settle them either — no comparable sibling, or two mechanisms in comparable use — say so
plainly, propose `create-docs` first, and ask the one question that unblocks you instead of
starting the module. `n/a` is not an answer for anything on this floor; the full list of keys it
may not answer is in [PROJECT.template.md](../templates/PROJECT.template.md).
