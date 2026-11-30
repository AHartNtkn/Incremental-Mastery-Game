# Theory review 13 of note 103: why a theory note takes so many review rounds (round 7, reader A)

**Verdict: pass. No findings.** Round 7 answers review 12 (L1 and the
citation handed on) and review 11's labels. Each change says what the
findings asked for, and nothing else in the note changed since round 6.

- **Reviewer:** thread "Review note 103 round 1 (reviewer A)", one of the
  two independent readers of round 7 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean", decision 2026-11-26 "Review findings are measured defects"
  (workflow-correction.md W1) and decision 2026-11-26 "A review answers
  its declared question".
- **Read:** reviews 11 (reader B, round 6) and 12 (mine, round 6), as the
  brief asks.
- **Not read:** the other reader's round 7 review. It was not on main when
  I checked just before pushing.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `df41196b`. Its changes since round 6 (`3bbe7053`) are `eef317bb`
  (review 11's labels) and `df41196b` (review 12). Note 92's row C10 and
  the theory index row are at the same commit.
- **Method:** I read the diff `4505075e..df41196b` of `docs/theory/` in
  full, and §3's M15 paragraph and §5 whole at `df41196b`.

## Question

Do the note's claims follow from measurement M13 and the I3 model? That
covers the branching account against notes 98 and 101's review histories,
the model table, and whether option A1 is at least as good as A0 on I1.

## Verdict

Accepted: no finding on the question.

## Checked (holds)

- **Review 12 L1.** M15 now says that after a side-only round, which has
  no defect commit, an unlocated finding is left out of the decision
  count. That leaves the side commits' count as it was, so it cannot
  raise s. "Never adopts A1 on an unlocated finding" now holds for every
  round. The bound with each unlocated finding counted against the side
  commit is still reported beside it.
- **Review 12's citation.** M15 now says that m13.py groups and writes its
  counts only by round, though origin() keeps the adding commit. That
  matches `m13.py` line 160 and its output.
- **Review 11's labels.**
  - The index row reads "round 7 in review", and note 92's C10 row reads
    "round 7 of its review in progress".
  - §5's sentence about note 100 is back in the bullet on the two-kind
    rates, where "them" is those rates.
- **The status line** lists reviews 1 to 12, with reviews 10 and 11 as
  passes.
- **Nothing else changed.** §§1 to 4, the tables, M14, R1 to R3 and
  `n103-two-kind.py` are as I checked them in reviews 10 and 12.

## Findings on the question

None.

## Handed on

None.
