# Tool review 8: pipeline

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 01ccc007, files at 9e70e825: `procedure/pipeline.py` (review, review-form, status), `procedure/tests/test_pipeline.py`, `procedure/kernel.json`
**Governing:** decision 2026-11-26 "A review answers its declared question; other findings are handed on to their stage"; docs/workflow-correction.md (W1, W2, W8–W10); note 15 §7.16 rule 2
**Verdict:** pass

## Against the decision

| Clause | Holds |
|---|---|
| A review entry declares `question`, and without one `review` refuses, saying what to add | yes (`review_form_errors`; test_review_without_a_question_is_refused) |
| The file states the question under `## Question` | yes (whitespace- and case-normalised substring) |
| `## Verdict` says Accepted or Not accepted and agrees with `--verdict` | yes |
| A fail needs at least one item under `## Findings on the question` | yes |
| Each `## Handed on` item names a stage of the same pipeline | yes, for list items (see F1) |
| `review-form` prints the form; `status` shows the question | yes |
| Kernel blessing under a decision that licenses `pipeline.py` and its test | yes; `verify.py` reports 0 errors |
| Graded later (W11) | yes, a row in docs/reviews/workflow-changes.md |

`test_pipeline.py` passes 21 of 21. The motivating measurement (W1) is stated with numbers, and the residual (W9) is stated: the tool cannot tell whether a finding on the question answers it.

## Trying to break it

I called `review_form_errors` directly on crafted files:

- **A.** A fail with one finding on the question, plus a `## Handed on` paragraph in prose that names no stage, is accepted.
- **B.** A handed-on item with an indented detail bullet (`  - detail: …`) is refused as "names no stage".
- **C.** A pass whose verdict reads "Accepted. Review 14 was not accepted for margins…" is refused as a verdict mismatch.
- **D.** A heading with trailing text (`## Findings on the question (F1)`) is not recognised, so a fail is refused.
- **E.** A finding in an extra section (`## Other`) is accepted and goes nowhere.

## Findings

**F1. A finding can skip the hand-off by being written as prose or in another section (A, E).** The decision says every other finding goes under `## Handed on` as `- `<stage>`: …`, "kept, with the stage that owns them". Only list items are checked, so a prose paragraph under `## Handed on`, or a finding in any other `##` section, is recorded with no owning stage. This doesn't let a non-question finding fail the review (the verdict still rests on `## Findings on the question`), so the decision's main aim holds. But the hand-off can be skipped silently, and that is not among the stated residuals. Suggested: refuse non-blank, non-item text under `## Handed on` and unknown `##` sections (a free `## Notes` could be allowed explicitly), or add this to the stated residual.

**F2. Nested detail bullets are refused (B).** `items()` treats any bullet indented up to 3 spaces as a finding. A two-space sub-bullet under a handed-on finding is the common Markdown form, and it is refused. This is a false refusal, not a bad record, and the reviewer can reword around it. Suggested: treat only column-0 bullets as findings.

**F3. Verdict detection is by substring (C, D).** "not accepted" anywhere in the first 400 characters of `## Verdict` reads as a fail, and section headings must match exactly. Both fail safe, by refusing with a clear message. A nit.

**F4. Work in flight is migrated only in general (W10).** At 01ccc007 no pipeline declared a question, so no stage review could be recorded. That includes Book I trace review 15, the case that motivated the change. The decision says "each pipeline's builder adds `question`", but W10 asks that what is not migrated be listed with its owner. Since then, game's constants-review has its question (4df03894). Still missing: euclid-book1 trace-review (book1-tools builder), and grade4 trace-review and translation-review (grade4-tools builder). Suggested: tell those builders, quoting the rule 2 question the decision already gives for trace reviews.

F1 and F4 are worth acting on, but neither makes a recorded verdict wrong, so the tool passes.
