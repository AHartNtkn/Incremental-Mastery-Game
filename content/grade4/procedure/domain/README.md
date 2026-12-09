# Grade 4: sources and the collection

This folder is the collecting job's record (procedure/tasks.md, job 1; procedure/P.md step 1).

**Sources** (`sources.csv`): the Eureka Math grade 4 Teacher Edition, modules 1-7; Illustrative Mathematics grade 4, as far as its teacher pages show without signing in; and the released items of two state end-of-grade tests, MCAS grade 4 (2018, 2019, 2021-2026) and NYSTP grade 4 (2023-2026), with the sample student work and scoring materials the states publish.

**What is kept.** Every problem a source solves in full, with the source's solution written in our own words over the values (`collect/eureka4/`, `collect/im4.py`, `collect/tests.py`), and our own problems and worked solutions for parts the sources teach but solve no problem for (`collect/ours.py`). Problems the sources set without a full solution are kept too, as the record that answers job 3's yes/no questions (procedure/lookup.py); they reach no other job.

**Files.** `collect/collect.py` checks every place and writes `collect/problems.json` (every problem with every place it was found, solved or not), `collect/collected.json` (the problems with a solution and their solutions, with nothing that says where they came from; what jobs 2 and 3 read) and `collect/base.json`.
