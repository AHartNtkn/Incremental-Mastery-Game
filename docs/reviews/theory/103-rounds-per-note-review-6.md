# Theory review 6 of note 103: why a theory note takes so many rounds (round 3, reader B)

**Verdict: fail (D1; D2 and D3 minor).** Round 3 answers reviews 3 and 4:
- it runs §2 and §3 at §1's rates;
- it adds the later cost of an accepted defect (c), and the cut c* where
  A0 starts to beat A1;
- it labels note 98's one-class rates a bound;
- it resizes M14.

Every number in the new table reproduces. But the decision for A1 rests on
the point estimate of four rates that come from 26 rounds. Their sampling
interval holds rates at which A0 wins within M3's range of c, and at the
low end of one rate A0 wins even with c at zero.

- **Reviewer:** thread "Review note 103 round 1 (reviewer B)", one of the
  two independent readers of round 3 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)" and decision
  2026-11-26 "Review findings are measured defects" (W1).
- **Read:** reviews 3 (mine) and 4 (reader A, round 2), as the brief asks.
- **Not read:** review 5, the other reader's round 3 review, and the
  round 4 revision (`02ff2f3d`). Both landed while my check ran. I have
  seen only their commit subjects, after D1 to D3 below were found and
  computed. I took number 6 and renamed my check script, whose first name
  collided with review 5's.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `f16c11b6`, with `92-measurements/n103-two-kind.py` at that commit,
  `m13-computed.csv`, note 92 §§2.1, 2.2 and 4.2 (I1, theory t_r, M3),
  `m1.py`'s M3 output, and research-asks.md A3 and A4.
- **Declared question:** do the note's claims follow from measurement M13
  and the I3 model?
- **Method:**
  - I read the round 3 diff against round 2 (`67a86571`) in full.
  - I reran `n103-two-kind.py`.
  - I wrote
    [`103-rounds-per-note-review-6-check.py`](103-rounds-per-note-review-6-check.py)
    (run from the repo root). It does three things:
    1. bootstraps the 26 answered rounds of notes 98 and 101 under review
       2's least-squares split;
    2. checks whether the one-class rates lie inside the resulting
       interval;
    3. reruns c* with one rate at its interval's low end.

## Checked (holds)

- **Reviews 3 and 4 are answered.**
  - C1 / G2: §2 and §3 now run at §1's rates. The one-class rates are
    labelled as such.
  - G1: I1 now carries the later cost c of an accepted defect, as note
    92 §2.1 defines it, through c*.
  - G3: "more than one" is now "about one".
  - C2: M14's size now uses about 1 defect fix a round.
- **The table reproduces.** `n103-two-kind.py` prints every row: rounds,
  P correct, I1 at c = 0, and c*. For example, 112.5 / 105.6 / 85.6 for
  notes 98+101 at D₀ 4, and 0.5 for the bound at D₀ 4, t_p 30. c* is
  algebraically right: A0 wins when c(P₀ − P₁) > P₁(t_p + T₀) − P₀(t_p + T₁).
- **c's range.** M3's theory defects were redone in 0.1 to 0.7 h (88 AE1,
  AE2, AG2 and H1, and 82's item 1). Note 92 §2.2 gives 1 to 7 minutes a
  round. So 1 to 42 t_r is right, taking a review round as t_r.
- **The point fit.** On the 26 answered rounds the fit gives (0.78, 0.64,
  0.03, 0.16), as §1 states.

## Findings on the question

**D1. A1 is separated only at the point estimate of §1's rates, and their
sampling interval reaches rates where A0 wins (§3, "At §1's measured rates
c* is 86 to 474 t_r … A1 is decided by the derivation"; §5).**
- *How the rates were measured.* (a, b, c, e) for notes 98 and 101 are a
  least-squares fit over 26 rounds, and c and e rest mostly on mixed
  rounds. Resampling those rounds (check, part 1; 4,000 resamples) gives
  these 5–95% intervals:

  | Rate | 5–95% interval |
  |---|---|
  | a | 0.45 to 1.00 |
  | b | 0.26 to 1.00 |
  | c (side fix → defect) | 0 to 0.27 |
  | e | 0 to 0.51 |
- *The bound is inside that interval.* Note 98's one-class rates (0.875,
  1.0, 0, 0.5) lie inside it for a, c and e. b = 1.0 sits at its edge: it
  is the 95.1st percentile, inside the 2.5–97.5% interval (check, part 2).
  So "the bound is not a measured rate … it overstates each of §1's rates"
  does not put it outside the operating point. It is a rate the
  measurement allows. At it, §3's own table gives c* of 0.5 to 38 t_r,
  which is inside M3's 1 to 42.
- *One rate alone flips it.* The decision is most sensitive to c, the
  chance that fixing a side item makes a defect. A1's only correctness
  gain comes from setting c to zero, while its loss of re-reads does not
  depend on c. Keep §1's other rates and put c at its interval's low end,
  0. That is note 98's 0 of 8 in its side-only rounds. Then c* is 19.5,
  12.5 and −7.5 t_r at t_p 3, 10 and 30, at D₀ 2, N₀ 1 (check, part 3).
  So A0 has the higher I1 at t_p 30 even with no later cost, and at
  t_p 3 and 10 for c in M3's range.
- *What the project's own precedent does.* The A4 derivations it adopted
  test separation across a measured rate's interval, not at its point.
  - Decision 2026-11-30 "Recurring defect kinds stay with review" builds
    a construction only when it pays "at both ends of the rate's 95%
    interval", and not when the reverse holds at both ends.
  - Note 96 compares the reviewer counts "at every point of" the interval
    of d.

  §3 treats the point estimate as the operating point and puts the
  interval's far end into a reopening clause (§5).
- *What that leaves.* Over the measured interval, A1 against A0 is not
  separated. Under A4 that is the third exit: go on to A5, with c as the
  unknown and its cut derived from c*, or take the A6 no-decision row.
  It is not the second exit. §5's plan to re-evaluate once M14's rounds
  arrive is the right measurement, but it does not separate the options
  now.

**D2 (minor). At the bound, A0 can win at every t_p, not only at t_p 30
(§3 "A0 would win at t_p 30"; §5 "It would not at the one-class bound for
t_p 30").**
- The bound's c* values are:
  - 20.5 to 30.6 t_r at t_p 10;
  - 27.5 to 37.6 t_r at t_p 3.
- All of these are inside M3's 1 to 42 t_r. So at those rates A0 wins at
  every t_p once c is above them.

**D3 (minor).**
- §2 says "Note 98's one-class-round rates (7 of 8, which overstate every
  §1 rate)". Their c is 0, which is below §1's 0.03 to 0.05.
- §2's "about one new finding (0.95 pooled, 1.4 on notes 98 and 101)":
  1.4 is not about one.
- §3's "a few weeks of reviews at the current rate" has no source. Notes
  98 and 101 ran their 19 and 13 rounds in about 1.5 hours and 47 minutes
  (first to last review commit). By R1 it is trimmed, or
  sourced.

## Handed on

None.
