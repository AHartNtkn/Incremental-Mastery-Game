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

### What governs the work

| Path | What it holds |
| --- | --- |
| [`CLAUDE.md`](CLAUDE.md) | The binding rules, the task-to-governing-documents map, the order of work, and the current status. |
| [`docs/decisions.md`](docs/decisions.md) | Everything agreed, with dates and reasons. Struck text is superseded. |
| [`docs/theory/`](docs/theory/) | Research notes. [`README.md`](docs/theory/README.md) indexes every note with its status and what it governs. Note 15 §7 is the rulebook for building skill DAGs. |
| [`procedure/`](procedure/) | Procedure P made binding: the artefacts every subject must store, the constructions, the check every DAG build and the interface gates run first, and the write path of [note 66](docs/theory/66-tools-as-the-only-write-path-resolution.md) (`pipeline.py status` shows where a subject stands). |
| [`docs/audit-research-vs-workflow.md`](docs/audit-research-vs-workflow.md) | Which research results are enforced by gates, code, procedure or decisions, and which are not yet. |
| [`docs/workflow-correction.md`](docs/workflow-correction.md) | How to change the workflow itself (principles W1–W11 and the procedure); tool ownership in `procedure/owners.json`. |
| [`docs/audit-workflow-tools.md`](docs/audit-workflow-tools.md) | Which artefacts a tool is the only write path for, who writes each now, and the proposed tool for each gap (assigned in `procedure/owners.json`). |
| [`docs/research-asks.md`](docs/research-asks.md) | How a research ask (an open problem for the researchers) is constructed, step by step, and what each step guarantees. |
| [`docs/principles.md`](docs/principles.md) | Anthony's founding motivations and design principles. |
| [`docs/vision/`](docs/vision/) | Anthony's own words on the game and on gameplay, verbatim, and the writing-style references for player-facing text. |

### What is built

| Path | What it holds |
| --- | --- |
| [`content/grade4/`](content/grade4/) | The 4th-grade restart: the domain plan (`DOMAIN.md`). The bank will use the [task construction from note 38](docs/theory/38-hands-on-task-resolution.md). |
| [`content/euclid-book1/`](content/euclid-book1/) | Book I DAG work, **blocked**: not produced by procedure P; must be rebuilt under note 15 §7.16. Subject content: Anthony does not read it. |
| [`interfaces/`](interfaces/) | The teaching-interface engine, subject kits, skill modules and the gate suite (gates P, G1–G10). |
| [`game/`](game/) | The playable dev prototype: town, harvest economy, day planner, lessons and reviews on the interfaces engine. Runs a built-in stub until a DAG produced by P exists. |
| [`sim/`](sim/) | Simulators behind the scheduler and economy notes, with raw results. |
| [`prototypes/dragging/`](prototypes/dragging/) | Five early drag-based skill-test sketches for brainstorm 06. Not the real interfaces. |

### Exploration and records (not binding)

| Path | What it holds |
| --- | --- |
| [`docs/brainstorm/`](docs/brainstorm/) | Open-ended design rounds 01–09. Nothing here is decided unless `decisions.md` or note 15 adopts it. Brainstorm 08 (§§2–5) is used as procedure for interfaces, as amended by its banner and note 15 §7.16. |
| [`docs/reviews/`](docs/reviews/) | Independent reviews (the Book I review is beside its content). |
| [`docs/prototype-blockers.md`](docs/prototype-blockers.md) | Historical: the decisions that blocked the first prototype. Decisions and the task construction in note 38 settle the blockers. |
| [`docs/mastery-model.md`](docs/mastery-model.md) | Round-1 summary of the inner loop's data concepts. Its Math Academy rules are superseded. |
| [`docs/mastery-engine-sourcing.md`](docs/mastery-engine-sourcing.md) | Historical: what Math Academy publishes about its engine. |

## Status

The scheduler and the economy's core rules are settled and built in
`game/`. Skill content is being rebuilt under procedure P: the 4th-grade
DAG was deleted on 2026-11-25 and restarts from its domain sample; Book I
is blocked until rebuilt. The [theory index](docs/theory/README.md) links the
resolutions on hands-on tasks, learned-unit value, pass rules, the base and
standard durations (notes 38 and 41–44).
