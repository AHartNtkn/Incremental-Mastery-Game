# Teaching interfaces

## Interfaces

**The interfaces.** Every skill has an interface built from a shared library of drag components. Every drag is one step, so the interface records, for every attempt, which steps were taken and how long each took, without judging any step right or wrong. No interface ever performs a step that is a skill, so every step a learner must master is one the learner performs. That recording is what lets blame and credit for time go to the right skill without a separate analysis of each attempt.

- *Problems are hands-on tasks, not answers.* There's no text box. A problem is a small playground: any valid route counts, a wrong move costs only time, undo is free, and the stored solution is a guide, never the only accepted route.

**No textbook questions.** We don't make textbook-style questions: no wordy prompt with a blank to fill, no answer to type, no picking from a list of canned answers, and no dragging tiles as a lazy stand-in for typing an answer into a blank. Every problem is something the player builds or works out with physical-feeling manipulations on screen, often with several linked views of the same object that can be manipulated independently, and the end state they reach is their answer. That does not rule out tiles when tiles are genuinely the best manipulative, nor does it rule out problems whose final state falls into a finite set (such as reducing an expression to true or false, or choosing which tool to apply). A problem may offer pieces it doesn't need, as long as the set stays reasonable.

**Aim high.** An interface should be something a player would enjoy handling even if nothing were being tested. The best design makes the skill's idea the thing the hands do: the move that does the skill is the satisfying move, and a right or wrong result shows itself in how the pieces sit and behave, with nothing judging it. Pieces that are the objects themselves, changed directly, such as a heap re-formed, a shape stretched or an amount poured, are preferred over symbols moved between boxes. A standard classroom manipulative drawn on screen, or answers dragged into a tray, is where design starts, not where it ends. Linked views, motion and unexpected mechanics are welcome wherever they make the idea clearer, and never where they only make it busier.

**When a rule seems to stand in the way.** A maker whose best design seems to break a rule first checks whether it really does, by what the rule protects rather than only by its letter. If it really does, the maker builds the best design that keeps the rule, and reports the design it gave up, the rule that stopped it, and what that rule would have to say to allow it. A safer design is never chosen silently, because those reports are how the rules get better.

**Decoration.** A component can be decorated or stylized for a problem, for example drawn as eggs to count or as a fence along a field, as long as it still acts the same and is recognizable as the same component. Interpreting sentences is never the skill being tested, since that would test English comprehension, not the subject.

**Spare and abstract.** A problem uses only the words that are needed, and it stays fully understandable with all its decoration removed. Decoration never carries anything the player needs. This isn't required for mastery learning; it's an aesthetic principle the game holds to.

**One shared library.** The interfaces are one library of reusable declarative-dragging components, and every lesson, practice problem, test, worked example and puzzle is put together from it. Nothing gets an interface of its own outside the library. A component may be styled differently from problem to problem, but it always acts the same and is always recognizable as the same component, so what a player learns about it in one skill carries over to every other.

**Components are building blocks, not problems.** Each skill is represented in the library by the component or components that hold its pieces and manipulations, following from the skill's own definition. A component is never a ready-made problem and has no goal or answer of its own; it is a reusable piece of machinery that composes with other components under one shared framework. Wherever a problem or puzzle involves a skill, that skill's component is brought in and acts the same as in its own lessons, combined with whatever other components the problem needs (such as equation workspaces, arithmetic tools, or other skills' components) plus the problem's starting state and final check. A skill's problems don't all have to use the same interface: they generally include the skill's component, but how they compose and use it can vary.

**Components work on any values.** A component applies its rules to whatever values the problem and the player give it, and only the final submission is judged against what the problem asks for, never against a stored solution. That is what lets one component be composed into fresh problems, accept every valid route, and work alongside other skills or in a puzzle.

**The library is kept apart from the skill graph.** Each skill in the graph points to its component in the library. A subject isn't finished until every one of its skills has its component in the library.

**Hands, not reading.** Every step is a move on the screen, and the state of the pieces shows what happened. Text explains only what the pieces can't.

**The example uses the same tools.** The worked example is shown in the same interface as the problems: the player walks the solution with their own hands instead of watching it. During practice, a button reopens the worked example. During scored problems, there is no such button.

**After a failed problem.** When the player gets a problem wrong, they walk through the intended solution with their own hands, the same way they walk the worked example. Each step appears as soon as they finish the one before, with no waiting. The walkthrough spells out only the steps the problem is about. Steps that use skills the player already has are left for them to do without instructions.
