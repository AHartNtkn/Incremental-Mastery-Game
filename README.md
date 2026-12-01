# Incremental Mastery Game

An experiment in building an incremental (idle / "number goes up") game whose
production rate is driven by real mastery learning: learning new topics just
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
| [`UNDERSTANDING.md`](UNDERSTANDING.md) | Anthony's confirmed statement of what the project is and how to work on it. |
| [`docs/design.md`](docs/design.md) | **The game's one design**, from Anthony's own words: currencies, lessons, reviews, grading, town, coins, monuments and puzzles, screen. Anything that contradicts it is wrong. |
| [`docs/vision/`](docs/vision/) | Anthony's words verbatim. [`interfaces-in-anthonys-words.md`](docs/vision/interfaces-in-anthonys-words.md) is design.md's interfaces part. |
| [`docs/questions.md`](docs/questions.md) | Every governing question, its current answer (agreeing with design.md) and the code that implements it. An answer is replaced, never removed, while its question stands. |
| [`CLAUDE.md`](CLAUDE.md) | The binding working rules and which documents govern which task. |
| [`procedure/`](procedure/) | Procedure P (`P.md`): how a subject's skills, traces, items and DAG are built, with the tools that build them. |
| [`docs/decisions.md`](docs/decisions.md) | Decisions in force, with dates and reasons. |
| [`docs/theory/`](docs/theory/) | Research that supports the above; [`README.md`](docs/theory/README.md) indexes it. External researchers' responses are references in `docs/theory/archive/`. |

Nothing in the repo is kept as a historical record (Anthony, 2026-12-01): superseded text is deleted, and git holds the history.

### What is built

| Path | What it holds |
| --- | --- |
| [`content/grade4/`](content/grade4/) | The 4th-grade subject under procedure P: domain plan (`DOMAIN.md`), bank, traces and translation. Tasks follow the [task construction from note 38](docs/theory/38-hands-on-task-resolution.md). |
| [`content/euclid-book1/`](content/euclid-book1/) | Book I under procedure P (note 15 §7.16). Subject content: Anthony does not read it. |
| [`interfaces/`](interfaces/) | The teaching-interface engine, subject kits, item compiler and the gate suite (`npm run gates`). |
| [`game/`](game/) | The playable dev prototype: town, harvest economy, day planner, lessons and reviews on the interfaces engine. Runs a built-in stub until a DAG produced by P exists. |
| [`sim/`](sim/) | Simulators behind the scheduler and economy notes, with raw results. |
| [`prototypes/dragging/`](prototypes/dragging/) | Five early drag-based skill-test sketches for brainstorm 06. Not the real interfaces. |

### Exploration and records (not binding)

| Path | What it holds |
| --- | --- |
| [`docs/brainstorm/`](docs/brainstorm/) | Open-ended design rounds 01–09. Nothing here is decided unless `decisions.md` or note 15 adopts it. Brainstorm 08 (§§2–5) is used as procedure for interfaces, as amended by its banner and note 15 §7.16. |
| [`docs/prototype-blockers.md`](docs/prototype-blockers.md) | Historical: the decisions that blocked the first prototype. Decisions and the task construction in note 38 settle the blockers. |
| [`docs/mastery-model.md`](docs/mastery-model.md) | Round-1 summary of the inner loop's data concepts. Its Math Academy rules are superseded. |
| [`docs/mastery-engine-sourcing.md`](docs/mastery-engine-sourcing.md) | Historical: what Math Academy publishes about its engine. |

## Status

`python3 procedure/pipeline.py status` lists every pipeline's stages. The game runs
a built-in stub until a DAG produced by procedure P exists.

