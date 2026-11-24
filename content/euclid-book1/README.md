# Euclid Book I skill DAG (in progress)

Built by Claude under note 15 §7.9. Not for the researchers: this folder is
subject content. Euclid's proposition order and citations are not used as
evidence for any edge.

## Declarations (each a design input; override any of them)

| Input | Declared value | Why |
|---|---|---|
| Target D | Using Book I's results and solving new riders. Euclid's own proofs are practice material, not memorization targets. | Anthony, 2026-11-24 |
| Formats admitted | Whole problems, partly worked problems (any instances supplied), single-decision probes | Partly worked problems are needed anyway to fill gaps (note 22, T1) |
| Reading supplied work | Its own small step type per supplied type, until measured | §7.9 item 1; the cautious choice |
| Base B | Operating the drag interface; reading marked equalities on a figure | Everything else, including "equal to the same are equal", is a candidate atom until placement data say otherwise |
| Typing key | Canonical template from the published registry in `traces.py` | §7.10 item 3 |
| Budgets | Move budget = shortest route + slack, set per item when items are written | §7.9 item 4 |
| DAG choice | Expected study minutes under a prior that Claude writes down explicitly | §7.9 item 2 |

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

Batch 1–2 (under §7.10): 19 problems, 40 step types, registry keys, candidate gates and frontier width (`report.md`); a rider grammar with 16 constructors and coverage sampling (`generator.py`, `generator_report.md`).
results, 3 riders), 16 routes, 27 step types, a production registry, and
candidate gates with frontier width. Next batches: angle-sum and parallel results,
inequalities, area results, and a rider generator (see LOG.md, item 5).
