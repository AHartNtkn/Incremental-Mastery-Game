# Tool review 18: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 15a08fe0 and 028f6293: `procedure/pipeline.py` (`run`), `procedure/resume.py`, `procedure/tests/test_pipeline.py`, the owners.json entry
**Governing:** note 93 §4 R1, R2 and §6; decision 2026-11-30 "Long stages keep finished units and do not lock the tree (note 93)"; docs/workflow-correction.md; note 87 R1
**Verdict:** fail

## The change

**R1, in `run`:**

- The declared inputs are hashed before the commands run, and the ledger records those hashes.
- Their digest is passed to the commands as `PIPELINE_INPUTS_DIGEST`.
- Changes to files the stage does not own are listed, not refused.
- At the end of the run, inputs whose hash differs from the start are reported as "so it is stale".

**R2, in `procedure/resume.py`:**

- `done(path)` is true only when the output carries the current digest.
- `write_json` stamps the output and replaces the file atomically through `mkstemp` and `os.replace`.
- With no digest in the environment, nothing is skipped and nothing is stamped.

## What holds

- `pytest procedure/tests`: 175 passed.
- **The digest is stable across trees.** It is taken over repository-relative paths, so a clean export (`verify --full`) gets the same digest and the same stamped bytes.
- **The tool's own code is part of the digest.** The stage that note 93 targets is grade 4 `certify`, whose inputs include `tools/*.py`. A fix to the tool therefore changes the digest and recomputes every unit.
- **A crash mid-write cannot leave half a file.** `os.replace` means the stamped output is either the old file or the new one.
- **The test covers the resume rules.** It checks that a crash keeps the finished units, a resume computes only the missing unit, a changed input recomputes everything, and a run outside the pipeline skips nothing.
- **The resume behaviour matches R2's text exactly.**

## F1. An input that changes during the run and changes back is not reported, and the stage records as current (R1)

R1 requires that `run` "says when an input changed during the run, which leaves the stage stale". `run` compares only the input hashes at the start and at the end. An input that was edited during the run and restored before the run ended therefore has the same hash at both points. In that case:

- no message is printed;
- the ledger records the start hashes;
- `verify.py` shows the stage as current.

The outputs, however, were computed from the edited input.

This is a reachable state of ordinary use. R1 exists so that other threads can keep working in the tree while a stage of about 2.5 hours runs. Ordinary git use produces exactly this sequence: an edit followed by `git checkout`/`git stash`, or a pull followed by a revert.

**Measured on the test suite's own toy subject** (`PipelineTest` setUp, so the same fixture the change's tests use):

- The stage's input `src.txt` holds 3.
- During the run it is set to 5, the tool reads it, and it is restored to 3 before the run ends. Here the stage's tool itself makes the edit, to stand in for another thread.
- Result: the run prints only "recorded 5 outputs (5 changed)". `src.txt` holds 3 again, but there are 5 outputs, the ones computed from 5.
- `verify.py` reports 0 errors and does not say the stage is stale.

**The same window breaks R2.**

- A unit computed after the edit is stamped with the start digest.
- If the run is cut off and the input is restored, the resume keeps that unit as current.
- Note 93 §3 ("Correctness") argues that a kept unit "is the output the same tool computes from the same declared inputs". That argument holds only if the inputs do not change during the run.
- §6 names only undeclared reads as the residual. This case is a declared input, so it is not covered.

`verify.py --full` would catch the case, because a clean rebuild computes 3 outputs. Nothing on the ordinary path runs it.

**To pass:** R1 must see a change even when the file is restored. For example:

- record each input's `stat` (`st_mtime_ns`, `st_size`, `st_ino`) next to its hash at the start;
- report the stage stale if any of them differs at the end, so the edit and the restore each move `st_mtime_ns`;
- do not record such a run as current;
- add a test for the change-and-restore case.

Note 93 §3's correctness paragraph should then rest on that detection rather than on equal hashes. Note 93 belongs to its own owner; I am raising it here only so the rule and the tool agree.

## Not counted toward the verdict

- **The stage's commands are not in the digest.** Editing `run` in `pipeline.json` would keep the units stamped under the old command. `pipeline.json` is a kernel file, so the change needs a decision and a blessing, and the reviewer of that change would catch it. I record this as a residual, not a defect.
- **`mkstemp` creates files with mode 0600, and `os.replace` keeps that mode.** Git records only the executable bit, so nothing that is stored changes.
