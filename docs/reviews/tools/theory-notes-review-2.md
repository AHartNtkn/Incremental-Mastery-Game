# Tool review: `theory-notes` (review 2)

**Verdict: pass.** Reviewer: "Review the pipeline and records tools".
Reviewed at `0441fc3`. Since [review 1](theory-notes-review-1.md),
`note.py` changed in one way only: it now installs the git hooks
(`verify.install_hooks`). Its F2 dependency on the pipeline gate is
therefore met wherever the tool has run. F1, the cross-branch number race,
is now stated as a residual. It is caught at the merge or push gate, but
not prevented.
