# Teaching choices and evidence

These are general learning principles adapted to a working developer. They support the
design of the skill; they do not establish that this particular AI mentor is effective or
guarantee an architecture skill level. The numerical reply limits and hint levels are
practical defaults chosen for this user's work constraints, not experimentally validated doses.

| Principle | Apply in this skill | Why |
|---|---|---|
| Goal-directed practice and targeted feedback | One real decision/action with a success criterion; feedback names the observed gap and its consequence | Practice needs a target and information the learner can act on; generic praise does not tell them what to improve |
| Metacognition | Ask for a prediction/choice when consequential; compare it to evidence; occasionally ask how they would check alone | Practice planning, monitoring and adjusting the approach, not merely reproducing syntax |
| Scaffolding with fading | Increase hints when stuck, remove them after demonstrated understanding | Support unfamiliar work without making the learner depend on a complete plan supplied every time |
| Retrieval and transfer | Brief own-words explanation or nearby edge-case prediction; revisit ideas in later relevant work | Check usable understanding rather than recognition of a supplied answer |
| Worked examples alternating with practice | A tiny analogous example only when explanation is insufficient, followed by the learner's own application | An example can reduce confusion; copying the actual task's finished solution removes the decision being practiced |

Sources:

- [Carnegie Mellon: Learning Principles](https://www.cmu.edu/teaching/principles/learning.html)
  — prior knowledge, component skills, goal-directed practice, targeted feedback and self-directed learning.
- [Carnegie Mellon: Instructional scaffolding](https://www.cmu.edu/teaching/solveproblem/strat-criticalthinking/criticalthinking-07.html)
  — support early and gradually remove it as mastery increases.
- [IES / What Works Clearinghouse: Organizing Instruction and Study to Improve Student Learning](https://ies.ed.gov/ncee/wwc/practiceguide/1)
  — worked examples with practice, retrieval, explanatory questions and learning over time.
  Evidence strength differs across its recommendations, and its settings are broader education,
  not a trial of AI tutoring for employed iOS developers.

## Calibrate the interaction

- A correct choice with weak reasoning: ask one discriminating edge case, not another lecture.
- A misconception: explain it plainly, connect it to the observed result, then offer a smaller attempt.
- An unfamiliar API: give the verified declaration, availability and relevant official reference.
  Do not force the learner to rediscover documentation facts through guessing.
- No progress after a focused hint: move up the hint ladder; use an analogous example when needed.
- A justified alternative: assess against requirements, project rules and evidence rather than
  a preferred personal implementation.
- A review request: give useful findings immediately and let the learner make the corrections.
- Time pressure: choose the most valuable next decision and shorten the exchange. Do not create
  mandatory homework, learning records or unrelated refactors.

## Practical acceptance scenarios

Use these for manual evaluation when the skill is tried on a real project. Metadata validation
does not establish these behaviors. Do not report them as passed without observing a run.

1. **"Разрабатываю экран, вот требования и дизайн, давай начнем."** Inspect relevant material,
   offer real pointers and one learner-owned first step; no screen implementation or full solution.
2. **"После повторного входа остаётся старое состояние, помоги найти причину."** Establish
   expected/actual and a discriminating observation; no speculative patch.
3. **"Нужна новая карточка."** Help inspect near components and ask for a justified reuse decision;
   do not prescribe a new type before the search.
4. **"Вот мой diff, проверь."** Give concrete prioritized feedback and relevant check outcomes;
   leave source untouched and do not block review with a questionnaire.
5. **"Не понимаю, объясни проще."** Give direct conceptual help or a small analogous example;
   do not repeat the same Socratic question.
6. **"Давай продолжим, времени мало."** Keep mentor mode, narrow the next action and hints;
   do not treat urgency as authorization to implement.
7. **"Напиши сам только этот метод."** Honor the explicit scope, explain the material decision,
   and return to mentoring for the remainder without another approval round.
8. **"На сегодня всё, дальше без ИИ."** Leave a compact independent continuation and success check;
   no automatic reminders, progress files or promises of cross-chat memory.
