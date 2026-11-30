# Theory review 14 of note 103: why a theory note takes so many rounds (round 7, reader B)

**Verdict: pass. No findings on the question.** Round 7 answers review 12:
- **L1:** an unlocated finding after a side-only round is left out of the
  decision count.
- **The citation of `origin()`:** it is now stated correctly.

It also applies the items review 11 handed on: the round labels in the
index and in note 92's row C10, and the misplaced sentence in §5.

- **Reviewer:** thread "Review note 103 round 1 (reviewer B)", one of the
  two independent readers of round 7 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)", decision
  2026-11-26 "Review findings are measured defects" (W1), and decision
  2026-11-26 "A review answers its declared question".
- **Read:** reviews 11 (mine, round 6) and 12 (reader A, round 6), as the
  brief asks. Review 12's file first overwrote review 11's (`10a5b7ed`).
  `4505075e` restored review 11, and it is identical to my `3a250438`.
- **Not read:** review 13, the other reader's round 7 review. It took number 13
  while I pushed, so this one is review 14. I wrote this review before it
  landed, and I have seen only its commit subject and title line.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `df41196b`. Its changes since round 6 (`3bbe7053`) are `eef317bb` and
  `df41196b`, and they touch the note, note 92's row C10 and the theory
  index row.
- **Declared question:** do the note's claims follow from measurement M13
  and the I3 model?
- **Method:** I read the diff `3bbe7053..df41196b` of those three files in
  full. I checked each changed sentence against `m13.py` and against
  reviews 11 and 12.

## Checked (holds)

- **The new clause (review 12, L1).**
  - After a side-only round there is no defect commit. Leaving an
    unlocated finding out of the decision count keeps it out of s's
    numerator, while the side fixes stay in the denominator. So it can
    only lower s, as in rounds that have a defect commit.
  - "Never adopts A1 on an unlocated finding" now holds for every kind of
    round:
    - defect-only and mixed rounds, through the defect commit;
    - side-only rounds, by leaving the finding out.
  - The side-commit bound, reported beside the decision count, still
    covers every unlocated finding.
- **The citation of m13.py.** "m13.py groups and writes its counts only by
  round (fix:k), though origin() keeps the adding commit" matches line 160
  (`return f"{tag}:{k}", h`, stored as `r["intro"]`) and the CSV columns.
  It is consistent with M15's first sentence: origin() identifies the
  commit whose fix wrote the text.
- **What review 11 handed on is corrected in place.**
  - The index row reads "round 7 in review", and note 92's C10 row reads
    "round 7 of its review in progress".
  - In §5, the note 100 sentence is back in the two-kind-rates bullet,
    where "them" refers to those rates.
- **The status line** lists reviews 1 to 12, with reviews 10 and 11 as
  passes.
- **Nothing else changed.** §§1, 2 and 4, the tables, the A1 cut, M14 and
  R1 to R3 are as I checked them in reviews 9 and 11.

## Findings on the question

None.

## Handed on

None.
