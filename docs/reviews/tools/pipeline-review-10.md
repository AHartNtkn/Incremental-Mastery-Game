# Tool review 10: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** bc4d3a96, files at f11401c5: `procedure/pipeline.py` (`look_errors`, review, review-tool, review-form), `procedure/owners.json`, `procedure/tests/test_pipeline.py`
**Governing:** decision 2026-11-26 "Reviews of what a player handles look at it rendered"; docs/workflow-correction.md (W1, W3, W9, W10)
**Verdict:** fail

## What holds

- **The flags.** `look` is set on item-compiler, gates, session, game-ui and game in owners.json, as the decision lists.
- **Both commands enforce the look.** `review` and `review-tool` call `look_errors` when the flag is set. They refuse an empty `## What I saw`, a missing file, a path already in HEAD, a description under 12 words, a pride answer that doesn't start with Yes or No or gives under 12 words, and No with a pass. The records keep each image's hash.
- **The form.** `review-form` prints both sections and how to render.
- **Tests and verify.** `test_pipeline.py` passes 23 of 23, and verify reports 0 errors. W1 is measured, W9 residuals are stated, and the change is graded in workflow-changes.md.

## Trying to break it

I called `look_errors` directly with a review file at `docs/reviews/tools/zzimg/r.md`:

| Probe | Result |
|---|---|
| A 0-byte file named `empty.png` next to the review | accepted |
| `../../../../game/zz_far.png`, an untracked file elsewhere in the repo | accepted |
| An absolute path outside the repo (`/tmp/.../out.png`) | uncaught `ValueError` traceback from `V.rel` |
| The pride section "Yes, no wait. No, the board is a mess…" with a pass | accepted |
| A byte-identical copy of a committed screenshot under a new name | accepted by the code: only the *path* is looked up in HEAD (no image is committed yet to run it on) |

## Findings

**F1 (fail). "Not an image file" is checked by extension only.** The decision refuses "an image path that is not an image file next to the review". An empty or arbitrary file ending in `.png` passes, so the look can be satisfied with no screenshot at all. That is the exact failure the decision measures in W1: 0 of the tool reviews contained a rendered screenshot. Suggested: check the file's signature (PNG `\x89PNG\r\n\x1a\n`, JPEG `\xff\xd8\xff`, WebP `RIFF....WEBP`) and non-zero width and height from the header.

**F2 (fail). "Next to the review" is not enforced.** The path is joined to the review's directory with no containment, so `../…` reaches any file in the repo. An absolute path replaces the base entirely, and outside the repo the tool crashes instead of refusing. Suggested: resolve the path and require it to sit under the review file's directory, refusing otherwise with a message.

**F3 (fail). "Already committed" compares paths, not content.** The decision's purpose is "so an old screenshot cannot be reused". A committed screenshot copied under a new name passes. Suggested: refuse when the image's hash equals any blob already in HEAD (`git rev-list --objects`, or a hash index of committed images), or record and compare against every earlier `looked` hash in the ledgers and tool-review records.

**F4 (W10). Subject reviews are not flagged.** The decision says each subject sets `look` on its review of interfaces or items, but no `pipeline.json` review has it. grade4's translation-review is a review of items. If it is meant to carry the look, the grade4-tools builder should be told, and that listed per W10.

**F5 (nit).** The pride answer is read from its first word only. "Yes, no wait. No…" passes as Yes. This is the judgment residual the decision states, and it is listed here only for the record.

F1 to F3 are clauses of the decision that the code does not implement, so the tool fails until they are fixed.
