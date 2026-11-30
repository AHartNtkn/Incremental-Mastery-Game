# Theory review 11 of note 103: why a theory note takes so many rounds (round 6, reader B)

**Verdict: pass. No findings on the question.** Round 6 answers my review 9
(K1):
- m13.py is to be extended to group children by the commit that added
  their text, labelled side or defect, before M15's first count;
- a finding with no locating quote is counted against the round's defect
  commit for the decision, and the side-commit count is reported beside
  it.

It also records review 10's two residuals. Nothing else in the note
changed.

- **Reviewer:** thread "Review note 103 round 1 (reviewer B)", one of the
  two independent readers of round 6 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)", decision
  2026-11-26 "Review findings are measured defects" (W1), and decision
  2026-11-26 "A review answers its declared question" (off-question items
  are handed on).
- **Read:** reviews 9 (mine, round 5) and 10 (reader A, round 5), as the
  brief asks.
- **Not read:** the other reader's round 6 review. It was not on main when
  I took this number.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `3bbe7053`. The diff against round 5 (`85fd5593`) covers
  `f98db97a` and `3bbe7053`. I also read the theory index row and note 92's
  row C10 at that commit.
- **Declared question:** do the note's claims follow from measurement M13
  and the I3 model?
- **Method:** I read the diff in full and checked each changed sentence
  against `m13.py`'s `origin()`, `m13-findings.csv`, reviews 9 and 10,
  and §3. I reran `n103-two-kind.py`'s `run()` at s = 0.035 in the
  pooled (4, 1) cell, the cell closest to the cut. It gives c* = 53.0 t_r
  at t_p 30, which matches review 10 and is above M3's 42.

## Checked (holds)

- **K1 is answered.**
  - The note now says `origin()` returns only the round, and that m13.py
    is extended to group by adding commit before M15's first count. That
    is what the script needs. The change is to a measurement script under
    `docs/theory/92-measurements/`, not a kernel file.
  - "20 of M13's 118 were attributed by hand, at round level" matches the
    `origin_hand` rows of `m13-findings.csv`.
- **The rule for unlocated findings.** Counting them against the defect
  commit can only lower s. A1's row needs s's lower bound above 0.035, so
  an unlocated finding can never be what adopts A1. A0 stands by A6 in
  the meantime, so nothing is decided on an unlocated finding in either
  direction. Reporting the bound with them counted against the side
  commit shows how much they matter.
- **The residuals (review 10).**
  - A defect fix put in the side commit carries 0.53 to 0.78 defect
    children per fix, against s of about 0.03. So misclassing pushes s
    up, toward reopening A1, as stated. The reopening is a re-evaluation,
    not an adoption.
  - "About one side item per answered round" matches 34 side or citation
    items fixed over the series' 29 answered rounds (review 10). So 600
    side fixes is several hundred rounds.
- **Everything else** is unchanged since round 5, which I checked in
  review 9 apart from K1.

## Findings on the question

None.

## Handed on

- **Note 103's labels (not on the question).**
  - The theory index row still reads "Research (round 5 in review)", and
    note 92's row C10 still says "round 5 of its review in progress".
    Round 6 is the one in review, or both rows become "passed" once this
    round is clean.
  - §5's last bullet ends with "Note 100 (two rounds, then parked) is too
    short to inform them". That sentence belonged to the two-kind-rates
    bullet, so "them" now points at nothing.
  - Each is corrected in place.
