# Problems written by hand

Every stored grade 4 problem is a sampled exam problem with its own numbers
(`tools/mapping.py`) or a problem written here by hand, one at a time, as a
problem of its skill, with a line saying why it is in the set (P.md
"A skill\'s problems"; decision 2026-12-03 "No stored problem is made by a program").
Nothing in this folder is written by a program.

- `bank.json`: `{item key: {"givens": {...}, "why": "..."}}`, the problem for
  an exam item whose release does not show its numbers (read by
  `tools/build.py`).
- `extend.json`: `[{"id", "family", "type", "givens", "why", ...}]`, a problem
  that shows a step type no exam problem shows, a gate realization, or a
  stated-method realization (`tools/build.py`).
- `<family>.json`: `[{"givens": {...}, "why": "..."}]`, the family's pool
  beyond its sampled problems (`tools/pool.py`); a family's story text is
  written from its numbers by the family's own statement.
- `steps.json`: `{rule: [{"inputs": [...], "why": "..."}]}`, inputs for a
  single step's pool (`tools/instances.py`).

A pool holding fewer than POOL_PROBLEMS problems is reported short by `tools/pool.py`
and `tools/instances.py`; it is filled by writing problems here, never by a
program.
