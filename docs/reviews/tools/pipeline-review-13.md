# Tool review 13: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 202fdac6, files at 202fdac6: `procedure/pipeline.py` (`preview`, `restore`), `procedure/tests/test_pipeline.py`
**Governing:** decisions 2026-11-26 "A family's items can be previewed without a pipeline run" and "A preview's writes outside its copy are refused and undone"; CLAUDE.md rules 13–14; docs/workflow-correction.md (W8, W9)
**Verdict:** fail

## The change

This change answers review 12.

- **Comparing the real tree.** `preview` snapshots the real tree's changed and untracked files (`git status --porcelain -z -uall`, with a hash for each) before the commands, and again after each command.
- **Undoing stray writes.** If any path differs, `restore` undoes it and the preview is refused:
  - a tracked file that was clean before is checked out again;
  - an untracked file that did not exist before is deleted;
  - a file that was already dirty before is listed as not restored.
- **Image names.** Flattened image names now join with `__`, and a collision is refused.
- **The no-preview message** names the builder of the subject's interfaces stage.
- **The residual**, that writes inside git-ignored paths are not seen, is now stated.
- **Tests.** A new test writes into the real subject folder by absolute path. The run is refused and the file is restored. `test_pipeline.py` passes 24 of 24.

The comparison does make review 12's property hold, for every path git sees. Renames in the porcelain output parse harmlessly: the old path's entry hashes the same before and after.

## Trying to break it

- **A command fails after writing to the real tree.** The comparison runs before the return-code check, so the write is still caught.
- **A write to a file that was already dirty.** Refused, and reported as not restored. Correct, since git holds no earlier copy.
- **Something else changes the real tree while the commands run.** The undo destroys it. See finding 1.

## Findings

1. **The undo cannot tell a command's writes from anyone else's, and it destroys work done meanwhile.**
   - `real_tree()` sees every change in the working tree, whoever made it. `restore` then checks out every clean tracked file that changed, and deletes every untracked file that appeared.
   - A render takes about 20 minutes, by the first decision's own figure, so a preview is the kind of command run in the background while the session keeps working. That is the use the decision names: the look step attaches its images to a review.
   - A reviewer who starts the preview and writes `docs/reviews/tools/<review>.md` while it runs gets that new file deleted. A builder who edits a clean tracked file meanwhile gets the edit reverted. Either way the preview is refused, blaming the command.
   - Why I am sure: in `restore`, a path absent from `before` that is not tracked is `unlink`ed, and a tracked path absent from `before` is `git checkout`ed. Nothing ties either path to the command.
   - The refusal alone is safe. The automatic undo is not.
   - Fix, one of:
     - refuse and list the paths without touching them, and let the person or session decide;
     - or limit the undo to paths the copy also changed, a test that a concurrent edit does not pass;
     - and in either case state in the decision that a preview must not run alongside edits to the same tree.

## Notes, not defects

- The residual for git-ignored paths is stated. `interfaces/node_modules` is tracked, not ignored, so writes into it are seen and undone like any other tracked file. That is fine.
