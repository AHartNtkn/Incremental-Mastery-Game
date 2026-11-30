# Theory review 8 of note 103: why a theory note takes so many review rounds (round 4, reader A)

**Verdict: fail (J1, J2; J3 is minor).** Round 4 withdraws A1's decision.
A0 stands by A6's no-decision row, and M15 is commissioned to measure s,
the rate at which a side or citation fix makes a defect. That answers
reviews 5 (H1) and 6 (D1). The new s table reproduces.

M15's outcome table has two problems:
- Its "A0 is decided" row does not follow from the model. Below s = 0.02,
  A1 still has the higher I1 at t_p 3 and 10 over most of M3's range of
  c, and at t_p 30 for part of it.
- `m13.py`'s origins, which M15 names as its instrument, attribute a
  finding to a round's fix commit, not to the item fixed. So they cannot
  count "the defects its next round finds in its text" for a side fix in
  a round that also fixed defects. That ambiguity is the one that left s
  unmeasured.

- **Reviewer:** thread "Review note 103 round 1 (reviewer A)", one of the
  two independent readers of round 4 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean", decision 2026-11-26 "Review findings are measured defects"
  (workflow-correction.md W1) and decision 2026-11-26 "A review answers
  its declared question".
- **Read:** reviews 5 (mine, round 3) and 6 (reader B, round 3), as the
  brief asks.
- **Not read:** review 7, the other reader's round 4 review. It reached
  main while I was recording this one, so I have seen only its file name
  and the start of its commit subject, and this review was written
  before it.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `6757ae5d`, with `92-measurements/n103-two-kind.py`, note 92's row
  C10 and the theory index row at that commit. Also `m13.py`'s
  `origin()`, and research-asks.md A2, A4 and A6.
- **Method:**
  - I read the round 4 diff against `a8872cbc` in full and reran
    `n103-two-kind.py`.
  - I took c* at t_p 3, 10 and 30 for s from 0 to 0.05 from
    [review 5's check](103-rounds-per-note-review-5-check.py), part 3. It
    runs the same `run()` with §1's other rates held, and its s = 0, 0.02,
    0.03 and 0.05 rows at t_p 30 are the note's table.
  - I checked M15's sample sizes against the Poisson bounds.
  - I read `m13.py`'s `origin()` for what it attributes a finding to.

## Question

Do the note's claims follow from measurement M13 and the I3 model? That
covers the branching account against notes 98 and 101's review histories,
the model table, and whether option A1 is at least as good as A0 on I1.

## Verdict

Not accepted: J1 and J2 are on the question.

## Checked (holds)

- **Reviews 5 and 6 are answered.**
  - H1 and D1: A1 is no longer decided. A0 stands as A6's no-decision
    row, and s is named as the unknown, with its cut.
  - D2: the bound is folded into the s = 0 case, and A0 is said to win
    at every t_p there for c in M3's range.
  - D3 and H2: "about one" and "a few weeks" are gone. The bound no
    longer "overstates every §1 rate". §2 says it has "a side fix making
    no defect".
- **The s table reproduces.** `n103-two-kind.py`'s last block prints the
  same cells as review 5's check at t_p 30.
- **Measured, not asked (A2).** s is a rate of this project's own
  process, as note 97 and note 94 treat theirs, so commissioning a
  measurement is the right exit.
- **M15's sample sizes.** With 0 defects in n side fixes, the one-sided
  95% upper bound is 3/n, so n = 150 gives 0.02. At s = 0.05, the normal
  lower bound 0.05 − 1.645·√(0.05/n) passes 0.035 at n ≈ 600.
- **M14 and R3** are unchanged from round 3.

## Findings on the question

**J1. M15's row "A0 is decided if the 95% upper bound on s falls below
0.02" does not follow. Below 0.02, I1 still turns on c and t_p (§3,
M15).**
- The cut 0.02 to 0.035 is where c* at t_p 30 crosses M3's top of 42 t_r.
  That marks where A1 wins for every c in M3's range. It does not mark
  where A0 wins for every c in M3's range. That needs c* below M3's
  bottom, about 1 t_r, at every t_p from 3 to 30.
- Review 5's check, part 3, with §1's other rates held, at D₀, N₀ =
  (2, 1), (4, 1) and (2, 3):
  - s = 0, t_p 3: c* is 23, 24 and 28 (pooled), and 19, 10 and 16 (98
    and 101). t_p 10: 16, 17, 21 and 12, 3, 9.
  - s = 0.01, t_p 3: 33, 22, 59 and 48, 27, 47. t_p 30: 6, −5, 32 and
    21, 0, 20.
- So at any s below 0.02, A1 has the higher I1 at t_p 3 and 10 whenever
  c is below 3 to 59 t_r. That covers most of M3's 1 to 42. At s = 0.01
  it holds at t_p 30 too, for c below up to 32.
- §3's sentence "There A0 wins at every t_p for c in M3's range" is true
  only for c above those c*, not for the whole range.
- With s below 0.02, the decision is still unseparated, now on c (I4)
  and t_p (M2). Both are open measurements in note 92's table. So M15's
  lower row is a no-decision row with A0 standing, not "A0 is decided".
  Only the upper row ("A1 is evaluated again" above 0.035) is a
  separating outcome, and even it holds a, b and e at their point values,
  which review 6's bootstrap shows are wide.
- Needed: either derive the lower row's cut where c* falls below M3's
  bottom at every t_p in range (if such an s exists), or label it a
  no-decision row that names c and t_p as the remaining unknowns.

**J2. `m13.py`'s origins cannot give M15's count in rounds that fixed
side items and defects together (§3, M15: "`m13.py`'s origins count each
side or citation fix and the defects its next round finds in its
text").**
- `origin()` finds the first commit whose text holds the finding's
  quote, and returns "fix:k" for the round whose fix commit added it. It
  identifies the commit, not which item's change in that commit wrote
  the text. A round's fixes land in one commit (or a few, named by
  review).
- So a defect found in text added by a round that fixed both a side item
  and a defect is not attributed to either. That is how s came out as
  0.03 ± 0.17: least squares over mixed rounds, with clean counts only
  from side-only rounds (11 items in the whole series, review 5's check
  part 2).
- At that yield, the 150 to 600 side fixes M15 needs would take many
  times the series' length, unless the count is taken per item.
- Needed: M15 states how a defect is attributed to the side fix whose
  text holds it. That could be diff hunks per fixed item, or one commit
  per item fixed. Then measuring it is a tool change to `m13.py` or the
  author's commit practice. Or M15 counts only side-only rounds and gives
  the time that takes.

## Handed on

- **J3 (minor, citation).**
  - The status line lists round 3's applied findings as "round 3 reader
    A's (review 5)", but §3 also applies review 6 (D1, D2).
  - §4 now has R1 and R3, with no R2. R2 (labels in place) was merged
    into R1's "not decided", but the numbering skips.
  - The index row says "round 3 in review", and note 92's row says
    "round 3 of its review in progress", but the note is in round 4.
