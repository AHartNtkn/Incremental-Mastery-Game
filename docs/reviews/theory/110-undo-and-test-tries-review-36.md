# Theory review 36 of note 110: bounding every act at a commit site, undo and the test's cap (round 18, reader B)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer B)", reader B of round 18 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 36: reader A of a round takes the odd
  number and reader B the even one.
- **Not read:** reader A's review of this round (review 35). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `830426e4` (round 18,
  the latest commit touching the note, confirmed with `git log`) and its index row. The commit changes
  only the status line's round number, the round 17 entry and a new round 18 entry, and the index row's
  round number (`git show 830426e4`).
- **Checked against:** reviews [33](110-undo-and-test-tries-review-33.md) (reader A, round 17, E1) and
  [34](110-undo-and-test-tries-review-34.md) (reader B, mine, pass), read in full; note 103 R2 and R3;
  the round entries of rounds 13 to 17.

## Question

Does round 18 resolve review 33 E1, and does its record of the methods match the round history?

## Verdict

**Pass.** No finding.

- **Review 33 E1 is resolved.** The round 17 entry now says it "used method (a) out of turn: round 16
  was (a), so R2 called for (b)", that its findings were editorial and patched, and that M14 does not
  count it as an alternating round. The entries agree: rounds 13 to 16 are (b), (a), (b), (a), and
  round 17's own entry says (a).
- **Round 18's own method is stated correctly.** Its one change is that record, a side item with no
  defect fix (note 103 R3), so R2, which governs "defect fixes", does not set a method for it, and the
  entry names (b) for the next round that fixes a defect.
- **A correction to my review 34.** It passed round 17 without checking the method against R2.
  Review 33 E1 was right, and round 18 answers it.

## Earlier rounds' findings

| Finding | Status at `830426e4` |
|---|---|
| Review 33 E1 (round 17's method out of turn) | Resolved. |
| Review 34 | Pass; nothing to resolve. Missed review 33 E1, corrected above. |

## Live instances

None.
