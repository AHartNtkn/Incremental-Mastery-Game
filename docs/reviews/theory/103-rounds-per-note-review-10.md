# Theory review 10 of note 103: why a theory note takes so many review rounds (round 5, reader A)

**Verdict: pass. No findings on the question.** Round 5 answers reviews 7
(E1, E2) and 8 (J1 to J3):
- M15 no longer claims an outcome that decides A0;
- the bound's c* is stated for each t_p;
- M15 now has a way to attribute a defect to a side fix: side and
  citation fixes go in their own commit (R3);
- the labels are current.

Every number I checked reproduces, and the claims that changed follow
from M13 and the I3 model.

- **Reviewer:** thread "Review note 103 round 1 (reviewer A)", one of the
  two independent readers of round 5 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean", decision 2026-11-26 "Review findings are measured defects"
  (workflow-correction.md W1) and decision 2026-11-26 "A review answers
  its declared question".
- **Read:** reviews 7 (reader B, round 4) and 8 (mine, round 4), as the
  brief asks.
- **Not read:** review 9, the other reader's round 5 review. It was on main when
  I took this number, so I have seen only its file name.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `85fd5593`, with note 92's row C10 and the theory index row at that
  commit. `n103-two-kind.py` is unchanged since round 4. I also read
  `m13.py`'s `origin()`.
- **Method:**
  - I read the round 5 diff against `3202c8a8` in full.
  - I derived c* as a function of t_p from its closed form.
  - I reran `n103-two-kind.py`'s `run()` at s = 0.035 and 0.04, with §1's
    other rates held.
  - I checked each changed number against §3's tables and review 5's
    check, part 3.

## Question

Do the note's claims follow from measurement M13 and the I3 model? That
covers the branching account against notes 98 and 101's review histories,
the model table, and whether option A1 is at least as good as A0 on I1.

## Verdict

Accepted: no finding on the question.

## Checked (holds)

- **c* = K − t_p.** c* = (P₁(t_p + T₀) − P₀(t_p + T₁))/(P₀ − P₁)
  = (P₁T₀ − P₀T₁)/(P₀ − P₁) − t_p, and P and T do not depend on t_p. So
  c* falls as t_p rises, t_p 30 is the binding case for A1, and c* at
  t_p 3 is c* at t_p 30 plus 27.
- **"Even at s = 0, c* at t_p 3 is 10 to 28 t_r."** §3's s = 0 row at
  t_p 30 (−4, −3, 1 and −8, −17, −11), plus 27, gives 23, 24, 28 and 19,
  10, 16.
- **The A0 row is gone (review 7 E1, review 8 J1).** M15 now has one
  separating outcome (A1 evaluated again) and A6's no-decision otherwise.
  It says that s alone cannot decide A0, and that t_p (M2) and c (M3)
  also enter. That is what the closed form gives.
- **The A1 cut, 0.035.** At s = 0.035, `run()` gives c* at t_p 30 of 75,
  53 and 127 (pooled) and 163, 113 and 150 (98 and 101). Every cell is
  above M3's 42 t_r, so it holds at every t_p in range. At 0.03, one
  pooled cell was 36 (review 5's check), so 0.035 is the first tested
  value that clears every cell. 600 side fixes for the lower bound to
  pass 0.035 at s = 0.05 matches 0.05 − 1.645·√(0.05/n).
- **M15's attribution (review 8 J2).** `origin()` returns, with the
  round, the first commit whose text holds the finding's quote (`intro`).
  When side or citation fixes are their own commit (R3), that commit
  identifies a defect as made by a side fix. "The record has only 11
  items from side-only rounds" matches review 5's check, part 2.
- **The bound's c* by t_p (review 7 E2).** 0.5 to 11 at t_p 30, 21 to 31
  at t_p 10, and 28 to 38 at t_p 3. These match §3's first table.
- **Labels (review 7 E2, review 8 J3).**
  - The status line lists reviews 1 to 8.
  - §4 numbers R1 to R3, and §3's "(R3)" points at the new R3.
  - The index row says "round 5 in review", and note 92's C10 row says
    "round 5 of its review in progress".

## Findings on the question

None.

## Handed on

- **Residual (W9), not a finding.**
  - Under R3, the author decides at fix time which items go in the side
    commit. M13's classes were assigned after the fact by one judge (§5).
  - If an author puts a defect fix in the side commit, its defect
    children count toward s and push it up.
  - That error falls on the side of reopening A1, which a re-evaluation
    would examine, so it does not bias M15 toward a wrong decision.
- **Note, not a finding.** At about one side or citation item fixed per
  answered round (34 over the series' 29 answered rounds), 600 side fixes is
  of the order of several hundred review rounds. The note does not claim
  a duration, and A0 stands meanwhile.
