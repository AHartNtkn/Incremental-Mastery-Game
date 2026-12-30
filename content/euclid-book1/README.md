# Euclid Book I

Subject content: the project lead is the learner for this subject and does not read
this folder (decision 2026-11-25).

Book I is built by procedure P (`procedure/P.md`, since removed; its last version is in commit 94792ebc), stage by stage, by the
commands declared in `procedure/pipeline.json`. Run
`python3 procedure/pipeline.py status euclid-book1` from the repository root
to list the stages; git log says what ran last.

- `DOMAIN.md`: which problems belong to Book I: the target, the trace test and the readings.
- `procedure/domain/collect/`: the collect stage (P step 1, job 1): the sources, the transcripts of what each sets, each source's printed solutions (`solutions.json`), and `collected.json`, the problems some source solves in full with every solution, which is all job 2 reads.
- `procedure/divided/`: the divide stage (P step 2, job 2; format in `procedure/solutions.py`). `procedure/job2/`: job 2's brief, its tools (`find.py`, `sync.py`) and what it returns to job 1.
- No skill graph exists yet. Skills are now found by breaking methods apart (`procedure/decompose.py`), which needs this subject's own domain and methods. Until those are written, the two stages above are kept as they were.
- `interfaces.md`: notes on the workspace and gestures, for the Book I kit.
- `LOG.md`: the judgment calls of the current build.
