# Theory review 11 of note 112: sources on undo and the practice item's encoding (round 6, reader A)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer A)", reader A of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 11: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 12). I did not look for it before recording
  this.
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `85c48768` (round
  6, note 103 R2 method (b), after round 5's (a); confirmed with `git log`), and its index row.
- **Checked against:**
  - reviews [9](112-undo-encoding-sources-review-9.md) (mine, pass) and
    [10](112-undo-encoding-sources-review-10.md), read in full;
  - note 42 Q2 steps 1 and 3 (`42-pass-rules-resolution.md` lines 57, 59) and the decision 2026-11-24
    adopting its pass rule; `game/src/ui/Card.tsx` line 87; note 110 at `85c48768` (4d, 4e item 2)
    and my review 31 of it; note 75 §2; note 103 R2.
- **Method.** Reading.

## Question

Does round 6 resolve review 10, and is §5, re-derived, right?

## Verdict

**Pass.** No finding.

- **Review 10 B1 is resolved.** §5's new paragraph *Where the practice record enters* states the pass
  rule from note 42 Q2 steps 1 and 3 (checked against the text: the verdict is the scored items'
  majority, "A fail stops the lesson and reschedules it", the practice record enters through encoding,
  "dependence on the first practice record"). The lesson switch and the forfeit are then time, terms
  of b, and the retake condition is gone from §5, its conclusion, "What would change it", the status
  line and the index row. Round 3's forfeit paragraph, which put the forfeit through the verdict, is
  withdrawn with it.
- **My review 7 E1 and my pass in review 9 rested on the same wrong premise** (that a failed practice
  item fails the lesson). Review 10 caught it; I checked note 42 step 3 and `Card.tsx` and agree.
- **§5 now derives:** under a per-state range of the stated form, U3's gain is at least each M's at
  every law (the switch and the forfeit reach gain only through encoding, which the range bounds), so
  U3's largest regret is at most (0, b); L− and Lc stay in the range, so each M's is (one node, ·);
  U3 separates under R1 and R2. b's parts (the test leg, the time of a switch) are named and cannot
  reach a node. This agrees with 110 4e item 2 as round 16 words it.

## Earlier rounds' findings

| Finding | Status at `85c48768` |
|---|---|
| Review 10 B1 (the switch and the forfeit put through the lesson's verdict) | Resolved. |
| Review 7 E1 (the lesson switch; mine) | Superseded: its premise was wrong (review 10); the switch is now a time term of b. |

## Live instances

None.
