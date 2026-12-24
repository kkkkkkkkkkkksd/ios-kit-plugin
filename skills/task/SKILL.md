---
name: task
description: >
  Implement iOS features, screens from Figma, navigation, components and non-UI logic,
  diagnose crashes and regressions, review branches or diffs, or coach a developer
  («сверстай экран», «исправь баг», «ревью ветки», «хочу написать сам»).
---

# Work on an iOS task

Read [runtime](../../rules/runtime.md) and the project instructions. Select by intent.
Keep one scope, plan, set of decisions and verification record across all steps.
Load only the applicable references in this conversation.

- **Coaching** («направляй меня», «хочу сам») takes priority even for a bug or a learner's
  diff. Follow [mentoring](references/mentoring.md). Give hints and feedback. Leave edits
  to the learner unless explicitly requested.
- **Review** («проверь вёрстку», «ревью коммита») uses [review](references/review.md)
  directly. Report findings without changing files. For an explicit request to fix findings,
  run the implementation steps below for the authorized fixes.
- **Implementation** is the default for a requested change. For investigation or planning
  alone, stop at the requested evidence or plan. With no goal in context, ask for the task.

## Implementation

1. **Inspect.** Identify the expected outcome, current behavior, owner and existing local
   changes. Apply [conventions](../../rules/conventions.md), [engineering](../../rules/engineering.md)
   and [preflight](../../rules/preflight.md) once for the affected roles. Run any owning
   project intake first. For UI use the [reading order](../../rules/reading-order.md).
   For defects establish the failure and cause before planning the fix.
2. **Plan.** Explain the smallest change and how to verify it. Use one [flow plan](../../rules/screen-task-plan.md)
   for screen creation or modification, including multiple screens in one request. Group
   questions only for material choices unresolved by the request, project and code.
   Proceed with independent work. Reuse earlier decisions.
3. **Implement.** Combine the relevant procedures below, in dependency order.
   Handle non-view dependencies before their consumers.
   A component inside a screen shares its parent task. Never require another user invocation.

   | Work | Procedure |
   |---|---|
   | Wrong behavior, regression or crash | [Debugging and regression evidence](references/debugging.md) |
   | Data, services, persistence, business logic or tooling | [Non-UI implementation](references/implementation.md) |
   | New screen | [Intake](references/intake.md) and [screen creation](references/screen.md) |
   | Change or remove a screen | [Existing screen](references/changes.md) |
   | Reuse, compose or extract a view | [Component selection](references/component.md) |

4. **Verify.** Run affected generation commands from the project. Apply the
   [screen handoff](../../rules/testing.md#screen-handoff) for screens. For other changes
   run relevant existing tests and adapt affected assertions within scope. Use the
   [test workflow](../test/SKILL.md) internally for test work, preserving restrictions and
   any prior approval. Apply temporary verification during complex implementation as
   defined in runtime. Run applicable project gates, including locale and dead-code checks.
5. **Review and report.** Apply [final review](references/review.md) to the task-owned
   production diff, including non-UI changes. Resolve introduced issues, repeat affected
   checks and give one concise report with evidence and outstanding checks per runtime.
