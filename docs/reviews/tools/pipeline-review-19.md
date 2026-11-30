# Tool review 19: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** c6b3b6e3, answering review 18: `procedure/pipeline.py` (`run`, `input_stats`), `procedure/tests/test_pipeline.py`, note 93 R1 and §3
**Governing:** note 93 §4 R1, R2 and §3; decision 2026-11-30 "Long stages keep finished units and do not lock the tree (note 93)"; review 18 F1; note 87 R1
**Verdict:** fail

## The change

- `run` records each input's (mtime_ns, size, inode) at the start.
- At the end of a completed run, an input whose hash or stat differs:
  - is reported stale;
  - has its ledger hash stored as `changed-during-run:<sha>`;
  - voids the run's digest.
- A later run whose start digest is void gets a fresh digest, made from the time and the process id.

`pytest procedure/tests`: 176 passed. The completed-run case of review 18 is fixed: an input changed and put back during a run that finishes is now reported stale.

## F1. A run that is cut off after an input changed and was put back still leaves its unit kept as current (review 18 F1, not fixed)

Review 18 F1 named this case: "If the run is cut off and the input is restored, the resume keeps that unit as current". The new detection runs only at the end of a run that finished. When a command exits non-zero or the container stops, `run` exits before the detection. So:

- no stat comparison happens;
- nothing is voided;
- the ledger is left unchanged.

The next run starts with the same hashes, gets the same digest, and keeps every unit stamped in the window.

**Measured on the toy fixture with `resume.py`:**

- A unit-by-unit tool writes three units, each recording the value it read from `src.txt` (3).
- While computing unit 1, the input is set to 9, read, and put back to 3.
- The run is cut off at unit 2 (exit 9; "the ledger is unchanged").
- The rerun computes only unit 2 and reports "recorded 3 outputs", with no stale line.
- The units hold ['3', '9', '3'] while `src.txt` holds 3.
- `verify.py` reports nothing about the stage, so it shows the stage as current.

This is the case R2 exists for. Note 93 is about stages that are cut off (§2.2: two cut-offs in a row), so this is the ordinary path. The new text of note 93 §3 says such a run "is stale … and its digest is recorded as void". That holds only for a run that reaches its end.

## F2. After a void, a stage that is cut off can never resume (R2)

A void start digest is replaced by `sha256(digest:now:pid)`, which differs on every run. Every run with the same inputs therefore gets a new digest, and `resume.done` is false for every unit.

**Measured:**

- One completed run with a change put back, which voids the digest.
- Then two runs cut off at unit 2.
- Units 0 and 1 are recomputed by each run: the log reads 0,1,2 three times.

This is a reachable state: one edit put back during any run of the stage. From then on, the stage behaves as it did before R2 (S0) until an input's content changes. For grade 4 `certify` (about 2.5 hours against a 2-hour job limit, note 93 §3), that means it can never finish. Note 93 §3's time argument assumes kept units survive cut-offs.

## To pass

Both findings have one cause: the detection lives at the end of the run, while units are stamped throughout it. One way to fix both:

**For F1:**

- `run` passes the start stats to the commands, for example as a file named in the environment.
- `resume.write_json` stamps a unit only if every input's stat still equals its start stat. Otherwise it writes the unit unstamped, or marks the digest void on disk, so the change is caught at the unit even if the run never ends.

**For F2:**

- Make the replacement digest deterministic: for example, the start digest hashed with the number of times it has been voided.
- Runs cut off after a void then share one digest and keep their units.

**Tests:**

- a cut-off run with a change put back, then a resume, which recomputes the unit that read the changed file;
- two cut-off runs after a void, where the second keeps the first one's units.
