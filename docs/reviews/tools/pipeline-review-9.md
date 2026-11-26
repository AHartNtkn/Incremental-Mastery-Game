# Tool review 9: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 4ee17d6d, files at dbec839a: `procedure/pipeline.py` (`review_form_errors`), `procedure/tests/test_pipeline.py`
**Governing:** decision 2026-11-26 "Handed-on findings are items naming their stage (pipeline review 8)"; pipeline review 8
**Verdict:** pass

- **F1 is fixed.** Every unindented, non-blank line under `## Handed on` must now be an item naming a stage, so prose there is refused (probe A).
- **F2 is fixed.** Indented lines are taken as continuations or sub-bullets, so a nested detail bullet is accepted (probe B).
- **The residual is now stated.** The decision now says that findings in other `##` sections are neither counted nor handed on. Leaving that residual rather than refusing unknown sections is reasoned, because review files carry sections such as "What was checked".
- **F4 is answered.** The builder had told all three builders at 01ccc007, and game has since declared its question.
- **Tests and verify.** `test_pipeline.py` passes 21 of 21, and verify reports 0 errors.

Remaining nits, none of which makes a recorded verdict wrong:

- **(a)** An indented paragraph directly under the heading, with no item above it, is skipped as a "continuation" and so escapes the check. Probe: four-space prose as the only content.
- **(b)** "None." or an HTML comment as an explicit empty marker is refused. An empty section is accepted, so the reviewer just leaves it blank. `review-form` could say so.
