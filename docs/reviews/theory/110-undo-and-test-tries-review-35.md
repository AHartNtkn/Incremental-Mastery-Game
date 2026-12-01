# Theory review 35 of note 110: bounding every act at a commit site, undo and the test's cap (round 18, reader A)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer A)", reader A of round 18 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 35: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round (review 36). I did not look for it before recording
  this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `830426e4`, the
  round 18 commit, and its index row. Confirmed with `git log` and `git diff 037f4f49 830426e4`: the
  note changes only in the status line's round number and the round entries (round 17's
  out-of-turn record and the round 18 entry); the index row only in its round number. Nothing in the
  code, the decisions or `durations.py` changed in between.
- **Checked against:** review [33](110-undo-and-test-tries-review-33.md) (mine) and
  [34](110-undo-and-test-tries-review-34.md) (round 17, reader B, pass), read in full; note 103 R2
  and R3.
- **Method.** Reading. `python3 procedure/verify.py`: 0 errors.

## Question

Does round 18 resolve review 33 E1, and does it change anything else?

## Verdict

**Pass.** No finding.

- **Review 33 E1 is resolved.** Round 17's entry records that it used method (a) out of turn, that
  round 16 was (a) so R2 called for (b), and that M14 does not count round 17 as alternating. The
  next round that fixes a defect takes (b).
- **Round 18 itself** is one commit holding a side item (note 103 R3) and no defect fix, and it says
  so; with no defect fixed, R2's alternation has nothing to apply to, which the entry states.
- **Nothing else changed** since round 17, which reviews 33 and 34 found without finding on the
  text.

## Earlier rounds' findings

| Finding | Status at `830426e4` |
|---|---|
| Review 33 E1 (round 17's method out of turn) | Resolved. |

## Live instances

None.
