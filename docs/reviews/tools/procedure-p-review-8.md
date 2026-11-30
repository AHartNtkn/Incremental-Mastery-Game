# Tool review 8: procedure-p

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 938bbc64 and a1ca735a, answering review 7; the tool's files are unchanged since 9f020914
**Governing:** decision 2026-11-29 "A declared range is integers unless marked real; real ranges are certified by half-open cells"; docs/workflow-correction.md W9, W10
**Verdict:** pass

## Review 7 F1 (W10): fixed

The book1-tools entry in `procedure/owners.json` now carries the migration that is owed:

- what is owed: 199 ranges in 34 families, all drawn as reals and none marked;
- what that does now: 28 families are refused and 6 are read as integers;
- the order of work: every range is marked real before the translate record certifies any family;
- the governing decision.

The entry's builder is the thread that writes `domain/families.json`. The builder reports that this thread was told.

The net change to owners.json, from my review commit 47e2ae67 to a1ca735a, is that one note line. The reformatting in 938bbc64 was reverted, and the file is valid JSON.

W10 allows "what is not migrated yet is listed with its owner", and this listing meets that.

## Review 7 F2 (W9): addressed

The workflow-changes row now names who catches each case:

- **The stored Book I ranges:** the owners.json listing, plus the grading's count of unmarked ranges.
- **New declarations:** no one. The row records this plainly as a residual, which is what W9 asks.

## The construction

- `construct.py`, `check.py` and both test files are byte-identical to 9f020914 (no diff to HEAD).
- Review 7's measurements of the construction therefore still hold: the cells, `upper_open`, the least corners, the refusals and the check reproduction.
- `verify.py`: 0 errors.
