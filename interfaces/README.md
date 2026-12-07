# Teaching interfaces

## Philosophy: interfaces

> **Locked.** Approved by the project lead on 2026-12-03; the library paragraphs on 2026-12-06; plain wording on 2026-12-07. It changes only when the project lead approves the specific change. Propose edits; never make them.

**The interfaces.** Every skill has an interface built from a shared library of drag components. Every drag is one step, so the interface records, for every attempt, which steps were taken, which went wrong and how long each took. No interface ever performs a step that is a skill, so every step a learner must master is one the learner performs. That recording is what lets blame and credit go to the right step without a separate analysis of each attempt.

- *Problems are hands-on tasks, not answers.* There's no text box. A problem is a small playground: any valid route counts, a wrong move costs only time, undo is free, and the stored solution is a guide, never the only accepted route.

**No textbook questions.** We don't make textbook-style questions at all: no prompt with a blank to fill, no answer to type or pick from a list. Every problem is something the player builds or carries out with the pieces on the screen, and the end state they reach is their answer. Multiple choice is one thing this rules out, not the only one. A problem may offer pieces it doesn't need, as long as the set stays reasonable.

**One kit for everything.** The interfaces are one library of reusable declarative-dragging components, and every lesson, practice problem, test, worked example and puzzle is put together from it. Nothing gets an interface of its own outside the library. A component looks and behaves the same everywhere it appears, so what a player learns about it in one skill carries over to every other.

**A skill's component goes wherever the skill goes.** Each skill has its component in the library, and what that component is follows from the skill's own definition. When one skill's work calls another, the called skill's component sits inside the calling skill's interface, and the player does that step with it there just as in its own lessons. One framework makes components fit inside each other, so a new skill's interface is assembled from components that already exist instead of being designed anew each time. A skill's problems don't all have to use the same interface. They generally use the skill's component, but how they use it can vary.

**Components work on any values.** A component carries out its skill on whatever values the problem and the player give it, judged by the skill's own rule, never by a stored solution. That is what lets one component pose fresh problems, accept every valid route, and sit inside another skill or a puzzle.

**The library is kept apart from the skill graph.** Each skill in the graph points to its component in the library. A subject isn't finished until every one of its skills has its component in the library.

**Hands, not reading.** Every step is a move on the screen, and the state of the pieces shows what happened. Text explains only what the pieces can't.

**The example uses the same tools.** The worked example is shown in the same interface as the problems: the player walks the solution with their own hands instead of watching it. During practice, a button reopens the worked example. During scored problems, there is no such button.

The engine, subject kits and skill modules described in
[`docs/brainstorm/08-building-teaching-interfaces.md`](../docs/brainstorm/08-building-teaching-interfaces.md).

| Path | What it holds |
|---|---|
| `src/engine/` | Subject-free: the skill-module contract, sessions (moves never depend on the mode), the guide, route enumeration, the gates, and `compile.ts`, which compiles an item from a bank problem's stored traces, the translation record and a template kit ([note 56](../docs/theory/56-correct-by-construction.md) §4) |
| `src/euclid/` | Book I kit and skill modules. **Subject content**: the learner does not read it (decision 2026-11-25) |
| `scripts/compile_items.ts` | The `interfaces` stage: compiles every bank problem of a subject into `src/<subject>/items.json` and `index.ts` (ITEMS, CATALOG), or refuses and writes nothing |
| `scripts/run_gates.ts` | The `gates` stage: gate P (`procedure/check.py`), G1–G5, G8–G14 and G16 on every compiled item, against the subject's `procedure/translation.json`; writes the subject's `procedure/gates/report.md` and `routes.json` ([`docs/tools/item-compiler-and-gates.md`](../docs/tools/item-compiler-and-gates.md)) |

```
npm install
npm test             # unit tests, including tests that each gate catches a planted violation
npm run gates -- <subject>   # the gates stage on a subject's compiled items (pipeline.py runs it); exit 1 if any fails
npm run dev          # a viewer of compiled items (src/<subject>/index.ts), to check the interfaces stage by eye
```

**Items are compiled, not hand-written** (decision 2026-11-26, note 56).
A new subject's items come from `compileItem(problem, translation, kit,
opts)`: the subject writes only its template kit (the responses each
published template can produce at a step, and the rendering). For a
compiled item G1, G3, G4, G8 and G10–G13 hold by construction, so the gates
are reproductions and a failure means an item was not compiled or was
edited afterwards. The Book I modules in `src/euclid/` predate this and stay
gated until compiled (calls and suppositions are not compiled yet, note 56
§5).

