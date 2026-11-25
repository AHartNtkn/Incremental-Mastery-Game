# Euclid Book I skill DAG (in progress)

> **Blocked: not produced by procedure P (2026-11-25).** The traces here are
> lists of unit ids, not stored worked solutions, and the units were never
> derived by procedure P (note 15 §7.3 and §7.16; decisions of 2026-11-25).
> The decision "the worked solution comes first" requires Book I's traces,
> interfaces and DAG to be rebuilt under §7.16 before more content is built
> on them. Until `content/euclid-book1/procedure/` passes
> `python3 procedure/check.py content/euclid-book1`, the DAG builders here
> (`build.py`, `containment.py`, `containment_hostmerge.py`, `choose_dag.py`)
> refuse to run, and `npm run gates` in `interfaces/` fails gate P and G10 on
> every item, so nothing counts as realized. Everything below describes the
> state before the block.

Built by Claude under note 15 §7.9. Not for the researchers: this folder is
subject content. Euclid's proposition order and citations are not used as
evidence for any edge.

## Declarations (each a design input; override any of them)

| Input | Declared value | Why |
|---|---|---|
| Target D | Using Book I's results and solving new riders. Euclid's own proofs are practice material, not memorization targets. | Anthony, 2026-11-24 |
| Formats admitted | Gates and targets: whole problems only. Lessons: also partly worked problems and single-step practice | Decision 2026-11-24 (supplied work only in lessons); corrected 2026-11-25, it was wrongly applied to gates |
| Reading supplied work | Its own small step type per supplied type (fixed; the DAG is never revised from data) | §7.9 item 1; the cautious choice |
| Base B | Operating the drag interface, including joining, drawing circles, extending and marking intersections (performed by the player, not taught); reading marked equalities on a figure | Everything else, including "equal to the same are equal", is a candidate atom, decided by content analysis alone |
| Typing key | Canonical template from the published registry in `traces.py` | §7.10 item 3 |
| Budgets | Move budget = shortest route + slack, set per item when items are written | §7.9 item 4 |
| DAG choice | Edges by containment in execution (`containment.py`, note 15 §7.13–7.15): 53 nodes
(30 authored problems and 23 generated single-step gates), 68 covering
edges, longest chain 6, width 30. Every node passes lesson availability and
the one-new-unit check. The generated gates and their 42 covering edges
are provisional until each has a realized item (review P7).
