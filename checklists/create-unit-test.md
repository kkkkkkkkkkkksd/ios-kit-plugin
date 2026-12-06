# Unit Test Checklist

Use with [testing-core.md](testing-core.md). A persistence/component integration test may
be appropriate; name its real boundary rather than claiming everything is isolated logic.

- [ ] The production subject is exercised through a supported entry; assertions cover
      returned value, observable state, meaningful errors or effects, not a rewritten subject (T1).
- [ ] Test names and setup show condition, action and expected outcome. Helpers hide
      repetition while keeping the decisive inputs visible (T2, T8).
- [ ] Expected outputs do not call the same mapper/parser/calculation as the subject.
      Errors check the intended contract; guards verify absence of prohibited effects (T2).
- [ ] Empty/invalid/boundary inputs and repeated actions are covered where they can change
      the result; independent variants share a table only when clear.
- [ ] Real inexpensive collaborators remain real when relevant. Stubs/fakes/spies replace
      uncontrolled boundaries using the existing construction mechanism (T3, T8).
- [ ] For delays/async/state: start/subscription is established, the event or clock is driven,
      and assertions run after defined completion. Relevant stale/cancelled/late results
      cannot overwrite newer intent; owner teardown leaves no active work (T5-T7).
- [ ] Files/storage fixtures use isolated locations and explicit initial state; roundtrip,
      corrupt input or write-failure semantics use real storage only when that is the contract (T4).
- [ ] The selected runner executed the new cases and affected existing tests; result/count
      and any missing regression or broader integration evidence are reported (T14, T16).
