# Tool review 14: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 8d17f697, files at 8d17f697: `procedure/pipeline.py` (`preview`), `procedure/tests/test_pipeline.py`
**Governing:** decisions 2026-11-26 "A family's items can be previewed without a pipeline run" and "A preview lists changes to the real tree and never undoes them" (which supersedes "A preview's writes outside its copy are refused and undone", bannered); CLAUDE.md rules 13–14; docs/workflow-correction.md (W8, W9)
**Verdict:** pass

## The change

Review 13 found that the undo destroyed work it could not attribute. This change answers it.

- **No more undo.** `preview` now refuses and lists every path of the real tree that changed while a command ran, and leaves them untouched. The message says to fix the command if it wrote them, or to rerun when the tree is quiet if they are your own edits.
- **The decision.** It states that a preview does not run alongside edits to the same tree, and banners the undo entry.
- **The test.** It checks that the escaped write is reported and left in place.

`test_pipeline.py` passes 24 of 24.

## Checked

- **Review 12's property.** A write that escapes the copy, through the linked `node_modules` or an absolute path, is caught for every path git sees. The comparison runs before the return-code check, so a command that writes and then fails is still caught.
- **Review 13's hazard.** A concurrent edit now causes a refusal, never a loss. The message names both possible causes, so it does not blame the command for someone else's edit.
- **Stated residuals.** Writes inside git-ignored paths are not seen. A preview is not the build.

## Findings

None.

## Note, not a finding of this change

`run`'s own stray-write handling still calls `restore`, which existed before `preview`. If something else edits a file under the stage's base while a long stage runs, that edit would be reverted or deleted, which is review 13's hazard in a narrower scope. This is outside this change, so it does not affect this verdict. I mention it for the builder to weigh with the same "list, never undo" rule.
