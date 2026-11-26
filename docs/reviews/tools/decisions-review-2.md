# Tool review: `decisions` (review 2)

**Verdict: pass.** Reviewer: "Review the pipeline and records tools".
Reviewed at `0441fc3`, which changed `decide.py` and its tests in answer to
[review 1](decisions-review-1.md).

- F1 fixed. A banner moved away from its heading is now reported:
  "no banner pointing back under that heading".
- F2 fixed. A heading added since HEAD in another format (`2026-11-26: …`)
  is a verify error, and the commit gate runs it.
- F3 fixed through the pipeline tool. `--licenses` names the kernel files
  an entry licenses, and `bless` requires it. The open point is the
  `'**'` wildcard; see pipeline review 2, R2.
