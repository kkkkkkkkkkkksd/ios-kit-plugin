# Plan a screen task by user flow

For every create-screen or update-screen implementation, write a Markdown plan in the
**application repository before the first implementation edit**. Reuse the task's existing
plan across screens, skills and review rounds. Otherwise use the project's task-plan location,
falling back to `docs/plans/<task-id-or-short-slug>.md`. Write in the task's language.
A copy-only change needs just the route to the visible text, its source, the edit and its check.

## Trace the interaction

1. Start at a screen the user can reach. Give the starting conditions, visible control or
   supported event, and the steps to reach it. Distinguish the screen where the user acts
   from the screen or service that actually starts the operation.
2. Follow the binding into the relevant methods in execution order. Give the actual symbol,
   repository-relative file and a short verb phrase for each relevant hop (checks a file,
   requests a link, starts a download, presents a screen). End with what the user sees,
   including the return destination when it matters. Split paths where the behavior changes.
3. Apply the [reachability evidence labels](engineering.md#reachability-before-defensive-behavior).
   Cite the interaction observed on a device, simulator, recording or executed UI test when
   available. For a source trace, identify the control, its enabled/visible conditions and
   the route or event producer. Record what still needs a runtime check. For a new screen,
   trace the existing route up to the proposed entry and identify the new interactions as
   required or proposed. For example, to plan around an account change while a nested screen
   stays open, show how a user or supported event changes the account with that screen alive.
4. Compare current and requested results. At each divergence name the file and method to
   edit (label proposed symbols as new), the smallest change and why it belongs there.
   Mark an already working path as covered by existing behavior and give its regression
   check. Keep unconfirmed scenarios as questions until evidence or a requirement justifies them.

## Resolve product decisions at each stage

Anchor each changed outcome to a ticket criterion, design annotation or explicit user
decision. Code shows current behavior. A mockup can establish which controls appear.
Follow the handler to find what starts a request or where dismissing the screen leads.
Distinguish constructing a service from calling the method that actually performs I/O.

When a flow includes an initial load, a pending action or a refresh, compare what
stays visible and which controls remain usable at each stage. A loading indicator
alone does not settle whether the user can still interact with the content.

During planning, put any conflicting requirements, missing reachable outcome or flaw in the
specified flow beside the affected stage. Record the decision needed and which work depends
on it. At the start of **each** stage, check its open questions against the latest decisions.
Reuse an answer already given for that flow. If a new material gap appears during
implementation or review, update the plan at that point.

Before editing the affected behavior, open the client's structured question dialog when
available. Otherwise ask directly in chat. Describe the starting screen, action and exact
point of uncertainty. Give the plausible choices and what the user would see for each.
For example, if the ticket says “return to the previous screen” and a loader covered the
origin, name both screens and ask which one the user should see on dismissal. If a proposal
hides a control, identify which action becomes unreachable before asking for a decision.

Wait for the answer on that branch. Approval of an earlier stage, silence or “I'll ask the
analyst” leaves the question open. Continue independent work within the requested stage.
Record the answer and amend the affected steps and acceptance checks before resuming.
Routine implementation details with the same observable result follow project conventions.

## Write the plan and use it for review

Use this outline, combining rows for a small task. Order the slices by dependency so each
has one observable result a reviewer can check. Include dates only if the task supplies or
requests a schedule.

```md
# <Task and expected user-visible result>

## <Flow name>
- Start and action — <screen, preconditions, steps, control label>
- Current path — <file + method (what it does)> → <next operation> → <visible result>
- Evidence — <observed interaction or source trace, reference, remaining uncertainty>
- Change — <requirement or agreed decision, exact decision point and reason, or already covered>
- Open decision (only if needed) — <question, affected stage, pending or agreed answer>

## Implementation order
| Stage / flow | Depends on | Change and reason | User steps and expected result |
| --- | --- | --- | --- |
```

Repeat the flow section for materially different paths. Implement the stages in order,
respecting any limit the user placed on this iteration. After each stage, record the actual
change, why it was needed and the result of its check (or what remains unverified).
For a question about a stage, lead with its visible effect. Give one reachable path in
order: starting screen and conditions → tap or automatic trigger → operation and its
owner → result and destination. Use the actual control label. If the user asks “why
this code?”, show what happens today, what removing it would change, and which flow
needs that difference. Check the producer and callers before answering. If the user asks
again, use a concrete contrasting case or a small table instead of repeating the same
class names. Distinguish source evidence, a runtime observation and a deployment setting
whose live value is unknown.

Link the plan in the handoff. Update this file when the scope or evidence changes.
