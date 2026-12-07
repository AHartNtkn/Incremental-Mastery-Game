# Euclid Book I

Subject content: the project lead is the learner for this subject and does not read
this folder (decision 2026-11-25).

Book I is built by procedure P (note 15 §7.3, §7.16), stage by stage, by the
commands declared in `procedure/pipeline.json`. Run
`python3 procedure/pipeline.py status euclid-book1` from the repository root
to list the stages; git log says what ran last.

- `DOMAIN.md`: the domain D as the skill side reads it: the sample's file, the trace test, the readings, families and bounds. Its sources, search and screen are the sample stage's, in `procedure/domain/README.md`.
- `procedure/domain/`: the chosen inputs (sources, items, families).
- `procedure/productions.py`: the productions, the box and the readings.
- `procedure/tools/solve.py`: the trace stage, which writes `procedure/bank/`.
- `procedure/tools/purposes.py`: what each choice of where to apply a step is for (note 147 §4), run by the trace stage.
- `procedure/tools/anchors.py`: the split and anchor stage.
- `dag.json`, `skills.json`: the skill graph and the skill definitions the problem side reads (the dag stage).
- `interfaces.md`: notes on the workspace and gestures, for the Book I kit.
- `LOG.md`: the judgment calls of the current build.
