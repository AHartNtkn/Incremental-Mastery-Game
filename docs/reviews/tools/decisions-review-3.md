# Tool review: `decisions` (review 3)

**Verdict: pass.** Reviewer: "Review the pipeline and records tools".
Reviewed at `d0b0716`. `decide.py` gained one change since
[review 2](decisions-review-2.md): `--licenses` refuses a pattern that does
not name files. Checked from the command line: `**`, `*` and `procedure`
are refused, while `procedure/*.py` and `procedure/check.py` are accepted.
Tests pass.
