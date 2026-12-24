# Conventions: the project decides, this kit only says how to work

Read this before any other rule. It governs how every other rule in the kit is applied.

**Existing code establishes what mechanisms are present.** This kit describes how to carry out a task —
the order of work, what to verify, what is never acceptable. It does not describe what a
project must look like. Two projects that both follow this kit correctly can look nothing
alike, and that is the intended outcome.

Projects also move. A pattern introduced six months ago on one project may already be
superseded on the next one. So the answer to "how is this done here" is never remembered
from another repository — it is read out of this repository, now.

Explicit user instructions and adopted project policies govern new choices. Distinguish a
descriptive document (what the code currently does) from a prescriptive policy (what new
code must do): old call-site counts can disprove the former, not revoke the latter. Verify
that the required API exists in the connected version; report a real conflict instead of
silently replacing policy with majority usage. Do not migrate untouched code in passing.

## Universality and ownership

Keep this plugin as universal as possible across iOS projects. Shared rules describe roles,
workflows and quality goals; they must not require a particular vendor SDK, component name,
modifier signature or project architecture. Concrete UI API choices belong in the project's
own `design-system` and `components` documents, addressed through `PROJECT.DOC_MAP`, with
their bindings in `PROJECT.MODIFIER_VOCABULARY` and `PROJECT.COMPONENT_SOURCES`.
The team's editable `project-notes` document holds frequently missed local instructions
and links to these API facts; it does not duplicate inventories or become a shared policy.

A dependency being installed does not by itself establish a mandatory replacement for a
platform API. Apply a replacement only when the project adopts that policy, its scope covers
the changed target, and the declaration exists in the resolved version. Do not add a library,
wrapper or abstraction merely to satisfy an example from this kit.

When maintaining the plugin, first decide whether a proposed rule is reusable guidance or a
fact about one project. Put the latter in that project's documents rather than copying its
policy into shared skills, checklists or rules. Defaults remain subject to the tiers below.

## Three tiers of rule

| Tier | What it means | Example | If the project disagrees |
|------|---------------|---------|--------------------------|
| **Invariant** | Holds in any codebase; violating it is a defect regardless of local habit | a view does not call a service; every user action has one entry point; do not invent an API | the invariant wins for the code you write — but you do not refactor untouched code to satisfy it; you report it |
| **Project-bound** | The kit names a *role*; the project supplies the *mechanism and the name* | how state reaches the view, which DI, what the input entry is called, which files a screen consists of | the project wins, always. The kit's example is an illustration, never a requirement |
| **Preference** | Applies when it fits, stated as a default you may depart from | extract on the third repetition; keep files short | the project wins; say in the summary which you followed |

Every entry in `anti-patterns.md` is tagged with its tier. When a rule is project-bound and
the project has no such mechanism, **the rule does not apply** — it is not a gap to fill.

## How to find out what the project does

Read the mapped code-style role first when available. Follow its links to the owning policy or nearby exemplar. Reuse current evidence; establish missing or stale patterns as follows.

1. **Read the neighbourhood first.** The nearest existing screen, component or service of
   the same kind, end to end. For a screen, follow one input into its first visible state
   and one user action back to the caller. Compare who prepares the values, who observes
   them, and where each layer connects or translates events. Use that evidence when
   choosing the new screen's interfaces and setup.
2. **Count occurrences before you decide.** `grep -rc` the two candidate spellings and use
   the dominant one. A pattern present in 3 files out of 30 is not the convention; it is
   either legacy or an experiment.
3. **Check the project's own documents** — the roles listed in `PROJECT.DOC_MAP`. Code
   outranks stale descriptive facts. An explicitly adopted policy can deliberately differ
   from legacy usage; apply it to the new change after verifying its API and scope.
4. **Ask when it is genuinely ambiguous** — two candidate mechanisms with comparable usage
   and no nearby precedent. One short question beats a confident wrong choice.

Compare declarations with the same role. A call with no arguments can hide a factory
with defaulted inputs. Counting that factory as a fixed preset can give equivalent
presets inconsistent call sites. Where fixed presets are properties, match their shape.

```swift
// Before
extension Spacing {
    static func compact() -> Self { Self(gap: 4) }
}

// After
extension Spacing {
    static var compact: Self { Self(gap: 4) }
}
```

The property keeps the same value and reads like its peers. Keep a factory when callers
can vary the input or the project's fixed presets already use functions.

## When the project is mid-migration

Mixed conventions are normal, not a defect to resolve. Resolve locally, by proximity:

1. the file you are editing,
2. the folder or flow it belongs to,
3. the most recently added code of that kind (`git log --diff-filter=A`),
4. the project-wide majority.

Then: **do not convert code the task did not touch.** Adopting a newer pattern across a
screen is a migration, and a migration is its own task with its own approval. State in your
summary which side you followed and why.

Three concrete cases, because they come up constantly:

- **State surface.** If screens carry a separate props object, add one. If state lives as
  published properties on the view model, do that instead — do not introduce a props file
  the project does not use, and do not remove one it does. The role is
  `PROJECT.SCREEN_STATE_SURFACE`; the shape is the project's.
- **Dependency injection.** Where production assembly uses a container, registry and
  accessor (`PROJECT.DI_REGISTRY`, `PROJECT.DI_ACCESSOR`), follow that mechanism; do not
  introduce another one or bypass its required lifetime/registration. A project without
  that mechanism need not add it. Tests follow the existing construction/substitution
  seams in `PROJECT.TEST_SUPPORT`; direct construction at a unit boundary need not use
  the production container. Never port another project's DI idiom.
- **Concurrency.** If the project has fully adopted actor isolation, follow it. If it has
  not, do not push it there — match the surrounding code and use the project's own hop to
  the main actor (`PROJECT.MAIN_HOP`) where state is mutated. Partial adoption is not a bug
  to fix on the way past.

## What "follow the project" does not license

Following local habit does not extend to the invariants. If the whole screen you are
editing hardcodes colours, your new code still uses the semantic style layer; you simply do
not rewrite the rest of the file, and you note the discrepancy in your summary. The same
for a view that calls a service, a swallowed error, a page state assigned directly instead of
through the operations its own mechanism exposes, or a second callback channel: match the
project's *names and mechanisms*, not its defects. The list is examples, not its own limit.

And the reverse: **do not "improve" onto a newer pattern** because you know one. A layout
task that quietly renames a callback, moves a file, introduces a props layer or bumps a
class to a new base is out of scope even when the new shape is better.

## Reporting

Explain a decision when a reviewer needs the rationale: alternatives have a material
tradeoff, a convention is ambiguous, a choice changes behavior/API/lifetime, a platform or
SDK constraint matters, or a requested design/rule needs an exception. Give the choice,
the relevant source (`file:line`, adopted policy, or official documentation) and its practical
consequence. If uncertain, name the unresolved fact and how it can be verified.

Do not narrate every line or justify routine syntax. Routine convention choices can be
grouped into one short evidence-backed line; unchanged facts need not be re-explained.
