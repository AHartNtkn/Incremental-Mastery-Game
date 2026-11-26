# Tool review 15: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** d8a1ec59, files at d8a1ec59: `procedure/pipeline.py` (`run`), `procedure/tests/test_pipeline.py`
**Governing:** decision 2026-11-26 "A refused stage run lists stray changes and never undoes them" (striking item 2 of "Tool reviews 1 answered"); "A preview lists changes to the real tree and never undoes them"; CLAUDE.md rules 13–14; docs/workflow-correction.md (W8, W9)
**Verdict:** pass

## The change

This change takes up the note in review 14.

- When a stage run changes files the stage does not own, `run` now refuses, lists those files and touches nothing. It used to call `restore`, which checked out clean tracked files and deleted new untracked ones.
- `restore` is removed. A grep finds no remaining caller.
- The message names both causes: a tool writing outside its outputs, or an edit someone made meanwhile.
- The ledger is not written.
- The superseded text is struck, with a pointer to the new decision.

## Checked

- `test_a_write_outside_the_pipeline_folder_is_refused_and_listed`:
  - the stray paths are named;
  - the edited tracked file and the new untracked file are both left in place;
  - no ledger is written.
- The in-folder stray case keeps its edit as well.
- `test_pipeline.py`: 24 of 24 pass.
- Stage outputs already written when the run is refused were never undone, before or after this change. The unchanged ledger leaves the stage not current, so `status` still shows it needs a run. That behaviour is unchanged.

## Findings

None.
