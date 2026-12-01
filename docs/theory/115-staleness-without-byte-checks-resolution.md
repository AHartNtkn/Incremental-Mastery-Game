# 115. Deciding staleness and reuse without byte-for-byte checks

**Status:** research (Claude, 2026-12-01); in progress. Governs: procedure/resume.py (unit reuse), procedure/pipeline.py and procedure/verify.py (stage staleness, ledger, review and tool-review bindings, kernel blessings, reproduction), procedure/ask.py (frozen asks), procedure/hooks/git_gate.py; replaces note 114's file hashes. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Decision 2026-12-01 "No byte-for-byte checks" (Anthony:
"You should never use byte-for-byte checks for anything in this repo. It's
completely inappropriate. That's security theater, and it's wasteful.")
removes every check whose verdict is that some bytes equal some stored
bytes or a stored digest of them. The pipeline uses such checks to decide
that a stage or a unit is stale, that a stored output is what its tool
made, that a review or a blessing still applies, and that an ask has not
changed since it was sent. For each of these, what decides the question
by what affects results, at a cost proportionate to it?

## 1. The checks (W1)

Work in progress: §1 lists every byte-for-byte check found, §2 the
derivation, §3 the rule for each.
