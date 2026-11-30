# Tool review 21: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** b37f9786, answering review 20: `procedure/pipeline.py` (`run`, `scanned_dirs`), `procedure/resume.py`, `procedure/tests/test_pipeline.py`, note 93 §3
**Governing:** note 93 §4 R1, R2, §3 and §6; decision 2026-11-30 "Long stages keep finished units and do not lock the tree (note 93)"; reviews 18–20; docs/workflow-correction.md W9; note 87 R1
**Verdict:** pass

## Review 20 F1: fixed

**What changed.**

- `run` now also records the stat of every directory a declared glob input scans, including every subdirectory for `**`.
- `resume.inputs_unchanged` refuses the stamp once such a directory has moved.
- At the end of the run, a moved directory marks the inputs under it as `changed-during-run`.
- Commands run with `PYTHONDONTWRITEBYTECODE=1`, so a first import does not create `__pycache__` in a scanned `tools/` directory.

**I reran every probe from reviews 18 to 20 on the toy fixture:**

| Probe | Result |
|---|---|
| Review 18: a finished run whose input is changed and put back | reported stale; verify shows it stale |
| Review 19 F1: a cut-off run whose input is changed and put back | the rerun recomputes units 1 and 2; units hold [3, 3, 3] |
| Review 19 F2: cut-off runs after a change | progress is kept; the log reads 0,1,2 / 1,2 / 2 |
| Review 20: a file added and removed during a cut-off run | the rerun recomputes units 1 and 2; every unit sees 1 file |

`pytest procedure/tests`: 180 passed.

## Exception for directories that receive outputs (accepted residual)

A scanned directory that also receives the stage's own outputs is left out, because its own writes would move it on every run. In such a directory, only the set of matched inputs is compared, so a file added and removed there during the run is not seen.

I checked every stage declared on main:

- **Only Book I `split-anchor` is affected.** Its `bank/*.json` input scans `bank/`, where it writes `bank/anchor.*.json`.
  - That stage is not unit-by-unit and does not use `resume`.
  - So the exception only weakens the end-of-run report for that one short stage.
- **Grade 4 `certify` is not affected.** It is the stage note 93 is about. It writes `certificates/*.json`, and its scanned directories are `bank/`, `tools/` and `proofs/`, none of which receives its outputs. Its scanned directories are fully covered.

The residual is stated in `scanned_dirs` and in note 93 §3, which meets W9.

## Residuals carried

- **Coarse filesystem timestamps** (review 20): accepted.
- **The stage's commands are not part of the digest** (review 18, kernel-guarded): accepted.
