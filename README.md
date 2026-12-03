# Incremental Mastery Game

## Philosophy: what the project is

> **Locked.** Approved by the project lead on 2026-12-03. It changes only when the project lead approves the specific change. Propose edits; never make them.

**A game that grows when you learn.** This is an incremental game where the player builds up a town, and the thing that makes it grow fastest is real learning. That means mastering new skills and keeping the ones already learned.

**The learning is the point.** The game exists to make steady, real learning rewarding. It succeeds only if players actually master what it teaches. A game that feels good but leaves players not knowing the material has failed.

**The repository is a way of making it.** What's built here is a method for turning a subject into a game of this kind: finding its skills, writing its problems and building its lessons. The subjects made so far are there to test that method, so a fix belongs in the method, not just in one subject.

**Two subjects so far.** The first is fourth-grade math, and the demo uses that alone. The second is Book I of Euclid's Elements, which is for the full game and is finished only when every one of its skills is in.

An experiment in building an incremental (idle / "number goes up") game whose
production rate is driven by real mastery learning: learning new skills just
past the player's knowledge frontier, and doing spaced-repetition reviews.

The idea in one line: **the outer loop is a shallow, compulsive incremental
economy; the inner loop is mastery learning; and the inner loop is the main
thing that sets how fast the outer number grows.**

**Working in this repo?** Start with [`CLAUDE.md`](CLAUDE.md): the binding
rules, and which documents govern which task.

## Layout

### What governs the work, in order

| Path | What it holds |
| --- | --- |
| [`UNDERSTANDING.md`](UNDERSTANDING.md) | The project lead's confirmed statement of what the project is and how to work on it. |
| [`docs/design.md`](docs/design.md) | **The game's one design**: the project lead's goals (Part A), the resolved research that settles the design within them (Part R), and the design derived from both. Research is the bigger authority; nothing is guessed. Anything that contradicts it is fixed. |
| [`docs/vision/`](docs/vision/) | The project lead's words verbatim. [`interfaces-in-the-project-leads-words.md`](docs/vision/interfaces-in-the-project-leads-words.md) is design.md's interfaces part. |
| [`docs/questions.md`](docs/questions.md) | Every governing question, its current answer (agreeing with design.md) and the code that implements it. An answer is replaced, never removed, while its question stands. |
| [`CLAUDE.md`](CLAUDE.md) | The binding working rules and which documents govern which task. |
| [`procedure/`](procedure/) | Procedure P (`P.md`): how a subject's skills, traces, items and DAG are built, with the tools that build them. |
| [`docs/decisions.md`](docs/decisions.md) | Decisions in force, with dates and reasons. |
| [`docs/theory/`](docs/theory/) | The research the design rests on; [`README.md`](docs/theory/README.md) indexes it. External researchers' responses are references in `docs/theory/archive/`. |

Nothing in the repo is kept as a historical record (the project lead, 2026-12-01): superseded text is deleted, and git holds the history.

### What is built

| Path | What it holds |
| --- | --- |
| [`content/grade4/`](content/grade4/) | The 4th-grade subject under procedure P: domain plan (`DOMAIN.md`), bank, traces and translation. Tasks follow the [task construction from note 38](docs/theory/archive/38-hands-on-task-answer.md). |
| [`content/euclid-book1/`](content/euclid-book1/) | Book I under procedure P (note 15 §7.16). Subject content: the project lead does not read it. |
| [`interfaces/`](interfaces/) | The teaching-interface engine, subject kits, item compiler and the gate suite (`npm run gates`). |
| [`game/`](game/) | The playable dev prototype: town, harvest economy, day planner, lessons and reviews on the interfaces engine. Runs the grade 4 DAG, the demo DAG. |
| [`sim/`](sim/) | Simulators behind the scheduler and economy notes, with raw results. |
| [`prototypes/dragging/`](prototypes/dragging/) | Five early drag-based skill-test sketches for brainstorm 06. Not the real interfaces. |

### Exploration (not binding)

| Path | What it holds |
| --- | --- |
| [`docs/brainstorm/`](docs/brainstorm/) | Open-ended design rounds 01–09 (05, the wonder, deleted: monuments replaced it). Nothing here is decided unless `decisions.md` or note 15 adopts it. Brainstorm 08 (§§2–5) is used as procedure for interfaces, as amended by its banner and note 15 §7.16. |

## Status

`python3 procedure/pipeline.py status` lists every pipeline's stages. The game runs
on the grade 4 DAG, the demo DAG.

