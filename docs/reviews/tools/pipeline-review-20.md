# Tool review 20: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** ef536875, answering review 19: `procedure/pipeline.py` (`run`), `procedure/resume.py` (`stat`, `inputs_unchanged`, `write_json`), `procedure/tests/test_pipeline.py`, note 93 R1, R2 and §3
**Governing:** note 93 §4 R1, R2, §3 and §6; decision 2026-11-30 "Long stages keep finished units and do not lock the tree (note 93)"; reviews 18 and 19; note 87 R1
**Verdict:** fail

## What is fixed

**Review 19 F1** (a cut-off run kept a unit computed from a changed and restored input).

- `run` writes each input's start stat to a file named by `PIPELINE_INPUTS_STATS`, taking the stats before the hashes. The stat is [mtime_ns, ctime_ns, size, inode].
- `resume.write_json` stamps a unit only while every input still has its start stat.
- Any write moves mtime and ctime, and ctime cannot be set back by the writer.
- Every unit written after a change therefore stays unstamped, whether the run finishes or not.
- I reran my review 19 scenario and the builder's test covers it: the rerun recomputes units 1 and 2.

**Review 19 F2** (a void digest stopped all resuming). The void digest is gone, so repeated cut-off runs keep their progress. The builder's test shows the log 0,1,2 / 1,2 / 2.

**Checks.**

- `pytest procedure/tests`: 178 passed.
- `stat` has one implementation, `resume.stat`, which `run` imports.
- The stats file lives outside the repository and is removed in a `finally`.

## F1. A file added under a declared pattern and removed again during the run is still missed

The stats file maps only the inputs that existed at the start. A file that a declared glob matches can be added during the run, read by a unit, and removed before the run ends or before the rerun. Its addition and removal leave no trace in any recorded stat, so:

- the unit that read it is stamped with the start digest;
- the next run has the same digest and keeps that unit.

The same holds for a finished run. `moved` compares the sets of inputs at the start and the end, and the sets are equal again by then.

This is review 18 F1 again, for an added file instead of an edited one. It is the same kind of ordinary git use: a pull that adds a file, followed by its revert, or a thread adding a bank or proof file and then withdrawing it. Grade 4 `certify` declares patterns of exactly this kind: `bank/*.json`, `tools/*.py` and `/content/grade4/proofs/*.md`.

**Measured on the toy fixture with `resume.py`:**

- The stage's inputs are `in/*.txt` (holding a.txt) and the tool.
- While computing unit 1, `in/b.txt` is created, the files are counted (2), and b.txt is removed.
- The run is cut off at unit 2.
- The rerun computes only unit 2, records the stage, and prints no stale line.
- The units hold `files_seen` [1, 2, 1] while the inputs are only a.txt.
- `verify.py` says nothing about the stage.

**To pass:**

- Add to the start stats the stat of every directory that a declared pattern scans. A directory's mtime and ctime change when an entry is added, removed or renamed in it.
- For a recursive pattern (`**`), include every directory under its root.
- `inputs_unchanged` then compares those stats too, and so does the end-of-run check in `run`.
- Add a test for the add-and-remove case.

## Residual (accepted as stated)

The builder states one residual. A filesystem whose timestamps are coarser than a change and its restore could miss the change. ctime and inode narrow the window, and nothing can close it fully. This meets W9.
