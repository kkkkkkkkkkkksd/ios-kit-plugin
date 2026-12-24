---
name: docs
description: >
  Set up, audit or refresh iOS project documentation for agents, conventions,
  project notes and testing guidance («подготовь проект», «обнови документацию»,
  «проверь актуальность»). Use for project facts and policies.
---

# Maintain iOS project documentation

Read [runtime](../../rules/runtime.md), [conventions](../../rules/conventions.md) and
[document ownership](../../rules/project-documentation.md). Inspect root instructions,
existing role documents, bindings and their source evidence before choosing work.

- **Check only** («проверь», «покажи расхождения») follows the relevant
  [audit checks](references/audit.md) read-only. Report missing documents, drift and
  suggested repairs. Leave files, configuration and entry points untouched.
- **First use** with no bindings follows [setup](references/bootstrap.md). Reuse any
  existing project guides and preserve manual instructions.
- **Existing or partial set** follows [audit](references/audit.md). Fill missing roles or
  keys using just the relevant [setup steps](references/bootstrap.md) in the same pass.
  Correct stale descriptive facts in place. Preserve adopted policy and manual notes.
- A bare invocation maintains the whole set. A named topic restricts work to that topic
  and necessary links. Explicitly requested team rules go in the project notes.
  Do not initiate a broader migration or edit application code.

Validate affected links and the document map with the [validator](../../scripts/validate-project-docs.py)
using the appropriate layout mode. Report additions, corrections, unresolved facts and
checks in the user's language. A repeat run with unchanged evidence should leave files intact.
