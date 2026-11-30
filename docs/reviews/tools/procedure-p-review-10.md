# Tool review 10: procedure-p

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 885ab96e, answering review 9. The tool's files are unchanged since e012651d (`git diff e012651d 885ab96e` on construct.py, check.py and the tests is empty).
**Governing:** as review 9
**Verdict:** pass

## Review 9 F1 (W10): fixed

The book1-tools entry in `procedure/owners.json` now lists the change owed:

- `translate.py` takes e over the required commits, null when there are none;
- it writes `free_commits`, certified free over Θ by note 91 rule 5, in place of `zero_at`;
- until then, the 8 families of note 91 §3 stay refused.

The tool's builder is the thread that writes those types. The builder reports that this thread was told directly.

`workflow-changes.md` has a row with:

- the measure: Book I's types stage reruns with `free_commits`, and the 8 families pass check-translate on rule 8;
- its due point;
- the residual.

The residual is that `check.py` cannot tell whether a listed commit is truly free, so rule 5 puts that on the record stage. That meets W9 and W10.

The anchors.py key-order observation is listed on the same entry.

## Construction

Review 9's measurements stand, because the files are unchanged:

- 186 tests passed;
- both check gates passed;
- `verify.py` showed 0 errors.
