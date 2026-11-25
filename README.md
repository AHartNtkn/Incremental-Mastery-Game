# Incremental Mastery Game

An experiment in building an incremental (idle / "number goes up") game whose
production rate is driven by real mastery learning: learning new topics just
past the player's knowledge frontier, and doing spaced-repetition reviews.

The idea in one line: **the outer loop is a shallow, compulsive incremental
economy; the inner loop is mastery learning; and the inner loop is the main
thing that sets how fast the outer number grows.**

## Layout

| Path | What it holds |
| --- | --- |
| [`docs/principles.md`](docs/principles.md) | Anthony's founding motivations and design principles. The "why". |
| [`docs/brainstorm/04-problems-and-topics.md`](docs/brainstorm/04-problems-and-topics.md) | Round 5: where problems come from, problems with extra prerequisites, topic breakdown and testing. |
| [`docs/brainstorm/05-wonder-capstone-problems.md`](docs/brainstorm/05-wonder-capstone-problems.md) | Round 6: what the wonder's capstone problems look like (staged design brief, worked 4th-grade clock tower), and what that means for regular problems. |
| [`docs/brainstorm/06-declarative-dragging-for-skill-tests.md`](docs/brainstorm/06-declarative-dragging-for-skill-tests.md) | Round 7: declarative dragging (Dragology) as one way to build skill-test interfaces, in geometry and beyond. |
| [`docs/brainstorm/07-composing-skill-interfaces.md`](docs/brainstorm/07-composing-skill-interfaces.md) | Round 8: interfaces perform no skill steps; one interface per skill, sub-skills embedded as holes. [`theory/23`](docs/theory/23-open-problem-interface-composition.md) is the matching research ask. |
| [`docs/brainstorm/08-building-teaching-interfaces.md`](docs/brainstorm/08-building-teaching-interfaces.md) | Round 9: how the real teaching interfaces are organized (engine, domain kit, one module per skill), how routes and the DAG are derived from running them, and the quality gates. |
| [`prototypes/dragging/`](prototypes/dragging/) | Five working drag-based skill-test prototypes for brainstorm 06. |
| [`docs/decisions.md`](docs/decisions.md) | Everything agreed so far, with reasons. Start here for the current design. |
| [`docs/audit-research-vs-workflow.md`](docs/audit-research-vs-workflow.md) | Audit (2026-11-25): which research results are enforced by gates, code, procedure or decisions, and which are not. |
| [`docs/theory/`](docs/theory/) | Derivation of the mastery scheduler and the economy pacing (formal model, research rounds, simulation results). `09` and `14` are the status summaries. |
| [`docs/theory/15-skill-structure-formulation.md`](docs/theory/15-skill-structure-formulation.md) | What the skills are and at what grain, what makes a breakdown or a test problem objectively good; [`16`](docs/theory/16-open-problem-skill-structure.md) is the matching research ask, answered in [`17`](docs/theory/17-skill-structure-resolution.md) and [`18`](docs/theory/18-skill-atoms-and-granularity.md); [`19`](docs/theory/19-open-problem-construction-ambiguity.md) asks about choices in constructing the graph, answered in [`20`](docs/theory/20-construction-ambiguity-resolution.md); [`21`](docs/theory/21-trial-run-euclid-book-one.md) is a trial run of the procedure on a real subject, answered in [`22`](docs/theory/22-euclid-book-one-resolution.md); the general rules are in `15` §7.9; [`24`](docs/theory/24-open-problem-procedure-inputs.md) asks how to choose the inputs to those rules, answered in [`26`](docs/theory/26-procedure-inputs-resolution.md) (`15` §7.10); [`27`](docs/theory/27-open-problem-gates-generators-ties.md) asks about candidate gates, generators and ties between routes, answered in [`28`](docs/theory/28-gates-generators-ties-resolution.md) (`15` §7.11); [`29`](docs/theory/29-open-problem-scale-delays-decisions.md) asks about scale, delay pricing and where decisions come from; [`30`](docs/theory/30-open-problem-rigid-realization.md) asks how to realize composites when givens are coupled, and which displayed relations count as given; both answered in [`31`](docs/theory/31-scale-delays-decisions-resolution.md) and [`32`](docs/theory/32-rigid-realization-resolution.md) (`15` §7.12); [`33`](docs/theory/33-open-problem-content-blind-pricing.md) asks what containment in execution (`15` §7.13, the edge rule) still leaves open, answered in [`34`](docs/theory/34-content-blind-pricing-resolution.md) and [`35`](docs/theory/35-containment-gate-resolution.md) (`15` §7.14). [`34`](docs/theory/34-content-blind-pricing-resolution.md) checks lesson availability on the containment DAG and prices embedded review. [`35`](docs/theory/35-containment-gate-resolution.md) answers question 33 on canonical gates, alternative methods and shared steps. [`36`](docs/theory/36-open-problem-certifying-route-sets.md) asks how to certify the route set of a long gate item when exhaustive search is infeasible. The [resolution of problem 38](docs/theory/38-hands-on-task-resolution.md) gives the construction from sampled problems to hands-on tasks. The [resolution of problem 41](docs/theory/41-learned-unit-value-resolution.md) derives the maintained value, lesson menu and daily count. Related questions include [`42`](docs/theory/42-open-problem-pass-rules.md) (lesson and review pass rules) and [`43`](docs/theory/43-open-problem-declaring-the-base.md) (declaring the base without learner data). The [resolution of problem 44](docs/theory/44-standard-durations-resolution.md) derives standard durations from task traces and gives the daily budget guarantee. [`content/euclid-book1/`](content/euclid-book1/) is the Book I DAG in progress. |
| [`game/`](game/) | The playable dev prototype: town, harvest economy, day planner, lessons and reviews on the interfaces engine, reading a DAG from `content/grade4/dag.json` when one exists (the 4th-grade DAG was deleted on 2026-11-25 to be rebuilt from scratch; until then the game runs its built-in stub). |
| [`procedure/`](procedure/) | Procedure P made binding: the artefacts every subject must store (domain, worked solutions, split, anchors) and the check every DAG build and the interface gates run first. |
| [`interfaces/`](interfaces/) | The teaching-interface engine, subject kits, skill modules and the gate suite of brainstorm 08. |
| [`sim/`](sim/) | Simulators behind the theory notes, with raw results. |
| [`docs/mastery-model.md`](docs/mastery-model.md) | Round-1 summary of the inner loop's data concepts (graph, frontier, reviews). Its Math Academy rules are superseded. |
| [`docs/mastery-engine-sourcing.md`](docs/mastery-engine-sourcing.md) | Historical: what Math Academy publishes about its engine. |
| [`docs/brainstorm/`](docs/brainstorm/) | Open-ended design exploration, one file per round. Nothing in here is decided. |
| [`docs/brainstorm/01-what-the-player-sees.md`](docs/brainstorm/01-what-the-player-sees.md) | Round 1: six player-facing concepts and the questions they share. |
| [`docs/brainstorm/02-town-builder-and-research.md`](docs/brainstorm/02-town-builder-and-research.md) | Round 2: Anthony's town builder and research-bar ideas, with follow-up. |
| [`docs/prototype-blockers.md`](docs/prototype-blockers.md) | The decisions still blocking a playable prototype, with recommendations. |
| [`docs/decisions.md`](docs/decisions.md) | Things we have actually agreed on. Empty until we agree on something. |

## Status

Design and theory phase. The scheduler and the economy's core rules are
settled (see `docs/decisions.md`). A dev prototype runs in `game/` on the
4th-grade DAG, with placeholder problems until its interfaces land.
