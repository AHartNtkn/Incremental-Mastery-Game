# Theory review 9 of note 112: sources on undo and the practice item's encoding (round 5, reader A)

- **Reviewer:** thread "Review notes 110 r14 and 112 r4 (reviewer A)", reader A of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 9: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 10). I did not look for it before recording
  this.
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `3f473af7`: the
  round 5 defect commit `9fc2a035` (note 103 R2 method (a), after round 4's (b)) and the citation
  commit `3f473af7` (review 7 E2, its own commit under note 103 R3), confirmed with `git log`; and its
  index row.
- **Checked against:**
  - reviews [7](112-undo-encoding-sources-review-7.md) (mine) and
    [8](112-undo-encoding-sources-review-8.md), read in full (table at the end);
  - note 110 at `3f473af7` (4d, 4e item 2 as amended in round 15) and my review 29 of it; note 75 §2;
    note 103 R2, R3; note 105 R2.
- **Method.** Reading and one run, recorded with this review:
  `interfaces/node_modules/.bin/tsx docs/reviews/theory/112-undo-encoding-sources-review-9-check.ts`
  (writes nothing). §5 now says the lesson switch holds "on the same 12 items" as the test leg. The
  check computes both sets on the 179 compiled items, the switch set by review 2's test and the test-leg
  set by note 110 4d's (a wrong commit, its undo and the shortest method within the budget). Output:
  12 and 12, **12 in both**. The claim holds.

## Question

Does round 5 resolve reviews 7 and 8?

## Verdict

**Pass.** No finding.

- **Review 7 E1:** §5 gives b its two terms, the test leg and the lesson switch. It states why the
  switch is a delay and not a gain term (no family has every item among the 12, 0 of 137), the
  condition that rests on (a retaken lesson can draw another item of the family), that no adopted text
  yet says how a retake draws, and what follows if it repeated the item (U3's regret would be one
  node). The conclusion, the status line, the index row and "What would change it" carry the condition.
- **Review 8 E1:** the status line and index row state the range's condition ("a per-state range that
  keeps a law where the permission lowers encoding"), as §5 and "What would change it" do.
- **Review 7 E2:** the CogSci row now says the year is not given in the record read, and gives the
  record's eScholarship number, in a commit of its own. That states the gap rather than filling it,
  which is what the finding allowed ("or mark it unknown").
- **Agreement with note 110:** 4e item 2 now states the same condition and the same two terms of b,
  with the same retake condition.

## Earlier rounds' findings

| Finding | Status at `3f473af7` |
|---|---|
| Review 7 E1 (the lesson switch as a term of b) | Resolved. |
| Review 7 E2 (the CogSci row's year) | Resolved: marked as not given, in `3f473af7`. |
| Review 8 E1 (status line and index row drop §5's condition) | Resolved. |

## Live instances

None.
