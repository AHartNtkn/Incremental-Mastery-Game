# Euclid Book I skill DAG (in progress)

Built by Claude under note 15 §7.9. Not for the researchers: this folder is
subject content. Euclid's proposition order and citations are not used as
evidence for any edge.

## Declarations (each a design input; override any of them)

| Input | Declared value | Why |
|---|---|---|
| Target D | Using Book I's results and solving new riders. Euclid's own proofs are practice material, not memorization targets. | Anthony, 2026-11-24 |
| Formats admitted | Gates and targets: whole problems only. Lessons: also partly worked problems and single-step practice | Decision 2026-11-24 (supplied work only in lessons); corrected 2026-11-25, it was wrongly applied to gates |
| Reading supplied work | Its own small step type per supplied type (fixed; the DAG is never revised from data) | §7.9 item 1; the cautious choice |
| Base B | Operating the drag interface; reading marked equalities on a figure | Everything else, including "equal to the same are equal", is a candidate atom, decided by content analysis alone |
| Typing key | Canonical template from the published registry in `traces.py` | §7.10 item 3 |
| Budgets | Move budget = shortest route + slack, set per item when items are written | §7.9 item 4 |
| DAG choice | Edges by containment in execution (`containment.py`); pricing only for what containment leaves open | Note 15 §7.13 |

## Files

- `traces.py`: typed traces, one or more routes per problem.
- `build.py`: computes step types, atoms and requirement orders under three
  format families, and minimal introduction contexts. Run
  `python3 content/euclid-book1/build.py` from the repo root.
- `report.md`: the generated output.
- `generator.py`, `generator_report.md`: the rider grammar of §7.10 item 5 and its coverage check.
- `LOG.md`: judgment calls met while building, with the general procedure
  questions they raise.

## Status

Batches 1–3 (under §7.10–7.11): 24 problems, 51 step types, registry keys,
candidate gates and frontier width (`report.md`); a hand rider grammar with
coverage sampling (`generator.py`) and a registry-derived grammar with a
legality check (`derived_grammar.py`); construction programs replayed on
fresh givens (`constructions.py`); congruence riders realized as figures,
with route forcing and what each tied item certifies (`figures.py`); plans
registered as composites; a deduction engine on concrete figures that tests
composite riders for shortcuts (`figure_engine.py`). Each script writes a
`*_report.md`. Under §7.12 (notes 31–32): the two-distance forcing test
(`figure_engine.py`), plans keyed by expanded body, menu-read decisions
(`derived_grammar.py`) and the DAG choice under the reference play law
(`choose_dag.py`, now superseded for edges). The DAG's edges come from
containment in execution (`containment.py`, note 15 §7.13–7.14): 46 nodes
(24 authored problems and 28 dedicated gates generated from the registry,
recognition included), 63 covering edges, longest chain 4, width 34; every
lesson passes availability. Only containment edges exist (decision
2026-11-25).
