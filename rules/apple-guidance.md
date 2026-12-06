# Apple guidance for the current UI change

Use Human Interface Guidelines (HIG) for user-facing behavior and accessibility; use Apple
API documentation for ownership, availability and lifecycle. Neither prescribes project SDK API
names, a mandatory `private extension`, or a blanket ban on `static` or initializer logic.
Those choices come from this kit's preferences and the project's verified SDK integration.

Read the topics touched by the change, not all platform documentation. Check the project's
minimum OS and resolved SDK version before proposing an API. Cite a relevant official page
when an unusual decision, exception, platform limitation or design conflict needs support.
If the source cannot be retrieved, report the uncertainty rather than claiming verification.

| Topic | Apply and verify | Official source |
|---|---|---|
| Custom actions | A distinguishable press state, reachable activation and an adequate hit region; for iOS custom actions use 44×44 pt as the normal HIG touch-target baseline, without inflating the visible glyph or overlapping neighbors | [HIG Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons) |
| Accessibility | Dynamic Type, meaningful VoiceOver roles/labels/values and reading order; essential state conveyed by more than color; contrast in light/dark and Increase Contrast | [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) |
| Color and motion | Semantic tokens with appearance/contrast variants; preserve the state change while respecting Reduce Motion | [HIG Color](https://developer.apple.com/design/human-interface-guidelines/color), [HIG Motion](https://developer.apple.com/design/human-interface-guidelines/motion) |
| SwiftUI model ownership | Follow the project's supported observation model; an owned reference must have a stable lifecycle, and view reconstruction must not silently recreate it or change its initialization assumptions | [Managing model data](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app), [StateObject](https://developer.apple.com/documentation/swiftui/stateobject) |
| View-associated async work | Verify cancellation/lifetime and changing request inputs; view-bound task APIs do not by themselves protect all service requests from stale results | [View.task(id:priority:_:)](https://developer.apple.com/documentation/swiftui/view/task(id:priority:_:)) |

When forwarding SwiftUI environment values into a separate host, check which keys the
target SDK lets the caller set. For a read-only system value, verify that the host
inherits the expected value or pass the input directly to the view that needs it.

Treat existing project architecture and UI SDK as implementation mechanisms for these user
outcomes. If a supplied design removes accessible activation, hides essential state or clips
large text, state the conflict and make the smallest accessible adaptation within the task;
ask only when there is a material unresolved design/product choice. Do not silently redesign.

For changed controls/layout, perform applicable simulator/device or Accessibility Inspector
checks, including large text, VoiceOver activation, contrast, Reduce Motion and reachable
actions. Report runtime checks as `run / not run because ...`; code review or a screenshot
does not establish screen-reader behavior. Cover the changed flow rather than demanding a
full-app audit on every task.

Language details for same-file private helpers and valid initialization:
[Swift Access Control](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/accesscontrol/),
[Swift Declarations](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/declarations/),
[Swift Initialization](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/initialization/).
