# Euclid Book I

Subject content: the project lead is the learner for this subject and does not read
this folder (decision 2026-11-25).

Book I is built by procedure P (`procedure/P.md`), stage by stage, by the
commands declared in `procedure/pipeline.json`. Run
`python3 procedure/pipeline.py status euclid-book1` from the repository root
to list the stages; git log says what ran last.

- `DOMAIN.md`: which problems belong to Book I: the target, the trace test and the readings.
- `procedure/domain/collect/`: the collect stage (P step 1, job 1): the sources, the transcripts of what each sets, each source's printed solutions (`solutions.json`), and `collected.json`, the problems some source solves in full with every solution, which is all job 2 reads.
- `procedure/divided/`, `procedure/labels.json`, `procedure/lookup/`: the divide, label and lookup stages (P steps 2 and 3, jobs 2 and 3; formats in `procedure/solutions.py` and `procedure/lookup.py`).
- `dag.json`, `skills.json`: the skill graph and the skill definitions the problem side reads (the dag stage).
- `interfaces.md`: notes on the workspace and gestures, for the Book I kit.
- `LOG.md`: the judgment calls of the current build.
