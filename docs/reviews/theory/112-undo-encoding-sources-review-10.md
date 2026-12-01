# Theory review 10 of note 112: sources on undo and the practice item's encoding (round 5, reader B)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer B)", reader B of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 10: reader B of a round takes the
  second number of the pair.
- **Not read:** reader A's review of this round (review 9). I did not look for it before recording this.
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `3f473af7`: the
  round 5 defect commit `9fc2a035` (note 103 R2 method (a)) and the citation commit `3f473af7` (the
  CogSci row's year), confirmed with `git log` as the latest commits touching the note; and its index
  row.
- **Checked against:**
  - every finding of reviews [7](112-undo-encoding-sources-review-7.md) (reader A, round 4) and
    [8](112-undo-encoding-sources-review-8.md) (reader B, mine), read in full (table at the end);
  - note 42 Q2 steps 1 and 3, and the decision 2026-11-24 adopting its lesson pass rule ("one practice
    item with feedback, two scored whole items, a third only if they disagree, majority of the new
    unit's votes"); `game/src/ui/Card.tsx` (the practice stage);
  - note 110 at `fdc52dc0` (4d, 4e item 2) and my review 30 of it; note 75 §2; CLAUDE.md rules 1, 2.
- **Method.** Reading. No source re-fetched; round 5 adds none.

## Question

Does round 5 resolve reviews 7 and 8? Is the lesson switch term, and the retake condition it brings,
right?

## Verdict

**Fail.** One blocking finding (B1).

**What holds.**
- **Review 8 E1 is resolved:** the status line and the index row carry §5's condition, a per-state
  range that keeps a law where the permission lowers encoding.
- **Review 7 E2 is resolved** in `3f473af7`, a citation commit of its own: the CogSci row says the
  record review 4 read gives no year, with its article number.
- The rest of §5 (the criterion, U3's gain at least each M's in the range, L− and Lc kept, the R1 and
  R2 rankings) is as review 8 found it.

## Blocking finding

### B1. The lesson switch and the forfeit are put through the lesson's verdict, which the practice item does not set

**Where.** §5, the new second part of b: "a U3 player who neither finishes the first method nor
switches submits short, and the lesson fails. That failure is a delay, a term of b, and not a gain term,
only if a retaken lesson can draw another item of the family … No adopted text yet says how a retake
draws its item, so this is a condition of the result: if a retake repeated the item, the switch would
recur on every attempt and give U3 a regret of one node." "So, on that condition, U3's largest regret is
at most (0, b)", the bold conclusion ("on the retake condition above"), "What would change it"
("provided a retaken lesson can draw another item of the family"), the status line and the index row.
Also §5's forfeit paragraph, from round 3: "on the 167 items an undo under an accepted cap makes the
practice item fail, and note 42's pass rule reschedules the lesson. That enters through the lesson's
verdict, which is part of the gain comparison above".

**The defect.**
- **Note 42's pass rule reads the scored items only.** Q2 step 1 gives "one whole practice item with
  feedback"; step 3: "Score two whole items. If the two votes agree, stop with their verdict.
  Otherwise score a third and take the majority. … A fail stops the lesson and reschedules it." The
  adopting decision (2026-11-24): "majority of the new unit's votes" over "two scored whole items, a
  third only if they disagree". The practice record enters through encoding ("dependence on the first
  practice record") and the joint practice update, not the verdict. The game runs it this way: the
  practice stage reads "Your turn. Mistakes here don't count." and goes on to the scored items whatever
  its verdict (`Card.tsx`).
- **So neither a short practice submission under U3 nor a forfeited one under M fails the lesson.**
  The lesson's verdict follows from whether the unit encoded, and how a short or forfeited record bears
  on encoding is a law of the class (§3's Lc and Li), which the range already bounds. What remains of
  the switch and of the forfeit at equal gain is time, a term of b, with no condition on how a retake
  draws its item.
- **The condition is therefore unfounded, and it weakens the stated result.** §5 now separates the
  options only "on the retake condition", and says a repeated item "would give U3 a regret of one
  node". It would not: no verdict turns on the practice item. Stated as written, the condition would
  also fail where the game runs, since `Card.tsx` uses `node.lessonItems[0]` on every attempt, which
  the note does not say.
- The forfeit paragraph carries the same premise from round 3 (review 3 E2 asked for the forfeit to
  enter "through the lesson's verdict"; neither that review nor mine checked it against step 3). Round
  5 builds the new condition on it, so both go together.

**Live instance.** None in what runs. It changes what the note tells note 110 a source would land (U3
only under a retake rule no text sets), and 110 4e item 2 repeats it (review 30 of note 110, B1).

**For a pass.** Drop the retake condition from §5, its conclusion, "What would change it", the status
line and the index row. Say that the switch and the forfeit reach the lesson's verdict only through
encoding, which the range bounds (note 42 Q2 steps 1 and 3), and are otherwise time, terms of b. With
that, U3's largest regret is at most (0, b) under the range, without condition.

## Earlier rounds' findings

| Finding | Status at `3f473af7` |
|---|---|
| Review 8 E1 (status line and index row drop §5's condition) | Resolved. |
| Review 7 E1 (b names only the test leg; the lesson switch) | Answered with a second term of b on a retake condition. The premise that the switch fails the lesson does not hold (B1). |
| Review 7 E2 (the CogSci row's year) | Resolved: the record's lack of a year is stated (`3f473af7`). |

## Live instances

None in the game or a stored output. B1 changes the stated result and what 110 would wait on.
