# Euclid Book I

Subject content: the project lead is the learner for this subject and does not read
this folder (decision 2026-11-25).

Book I is built by procedure P (note 15 §7.3, §7.16), stage by stage, by the
commands declared in `procedure/pipeline.json`. Run
`python3 procedure/pipeline.py status euclid-book1` from the repository root
to see each stage, whether it is current, and what runs next.

- `DOMAIN.md`: the domain D as the skill side reads it: the sample's file, the trace test, the readings, families and bounds. Its sources, search and screen are the sample stage's, in `procedure/domain/README.md`.
- `procedure/domain/`: the chosen inputs (sources, items, families).
- `procedure/productions.py`: the productions, the box and the readings.
- `procedure/tools/solve.py`: the trace stage, which writes `procedure/bank/`.
- `procedure/tools/anchors.py`: the split and anchor stage.
- `reviews/`: the independent domain and trace reviews, each with its
  Response.
- `interfaces.md`: notes on the workspace and gestures, for the Book I kit.
- `LOG.md`: judgment calls, kept as a record.

The build that came before procedure P (its traces, registry, containment
DAG and reports) was retired on 2026-11-26 (decision "Book I: the legacy
build is retired"). Its interface code in `interfaces/src/euclid/` is
frozen until the legacy gate runner is retired.
