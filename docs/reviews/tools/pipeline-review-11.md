# Tool review 11: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 09f73719, files at 09f73719: `procedure/pipeline.py` (`look_errors`), `procedure/tests/test_pipeline.py`
**Governing:** decisions 2026-11-26 "Reviews of what a player handles look at it rendered" and "The look's screenshot is a new image file under the review's folder"; pipeline review 10
**Verdict:** pass

- **F1 is fixed.** Images are judged by signature (PNG, JPEG, or RIFF…WEBP). An empty or non-image `.png` is refused.
- **F2 is fixed.** The path is resolved and must lie under the review's folder. My probes `../../../../procedure/pipeline.py` and an absolute path in the scratchpad outside the repo are both refused with a message, with no crash. A symlink out of the folder resolves outside it, so it is refused too.
- **F3 is fixed.** The image's blob hash is compared with every blob in HEAD, so a committed screenshot under any new name is refused. The new tests cover this.
- **F4 is answered.** The grade4-tools builder was briefed at 20:20 UTC, and it is their pipeline.json.
- **F5** stays a stated residual.
- **Tests.** `test_pipeline.py` passes 23 of 23.

**Nit.** A file holding only the 8-byte PNG signature passes, because no width or height is read. This is within the stated residual (the tool cannot prove the screenshot shows the outputs) and is noted only for the record.
