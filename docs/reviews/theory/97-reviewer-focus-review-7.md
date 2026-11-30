# Theory review 7 of note 97: reviewer focus (round 2, first reviewer)

**Reviewer:** Review the pipeline and records tools (independent; recorded without reading review 6 or any later 97 review)
**Reviewed:** note 97 at 4a476395, the changes since 428d2c6e
**Declared question:** do its claims follow from the inputs?
**Verdict:** pass

## What I checked

- **Power 0.80 needs about 2,340 defects.** With b = 0.169 and c = 0.137,
  the discordant rate is 0.306 and p = b/(b + c) = 0.552. The discordant
  count needed is (1.96 + 0.842)² / (2p − 1)² ≈ 717, and
  717 / 0.306 ≈ 2,343.
- **The natural load is about 2.5.** K ≈ 196 known defects over 79 rounds
  is 2.48. That gives 2,340 / 2.5 ≈ 936 notes and about 2,810 reads with
  three readers.
- **The pilot's ρ band.** I simulated the ANOVA estimator on 20 notes of
  6 binary outcomes at p = 0.35 and true ρ = 0, 20,000 times. The 90% band
  is [−0.089, 0.106]. That matches the note's −0.09 to 0.10. Even 60
  clusters of 6 give [−0.053, 0.058], still wide across the range where
  power falls from 0.77 to 0.36.
- **The break-even.** At d 0.375, r = 2 holds E[D₀] = 12.86, and a theory
  note costs 60.2 t_r of review. With the +18% in I1, the same correct
  work costs 1/1.18 of the time:
  - at t_p = 3, that saves (3 + 60.2)(1 − 40.0/47.0) ≈ 9.4 t_r per note,
    so about 1,170 reads break even after about 124 notes;
  - at t_p = 30, the saving is 13.4 t_r per note and break-even is after
    about 87 notes.

  The note's "about 130" is the t_p = 3 case. At 2,810 reads it is about
  300 notes, 2.4 times as many.
- **The conclusion.** No source gives a horizon of future theory notes,
  and the effect itself is unmeasured. So "not commissioned" follows by
  A6's reasoning. The reopening conditions are consistent with §3: shared
  generalist misses are where focus gains most.
- **No live text is left.** The status line, §1's "Lands in", the M10″
  paragraph and §5 no longer describe a pilot or M10″ as planned.

## Notes (not counted)

- "At 2,800 reads it needs several times more": the multiple is about
  2.4, from about 124 notes to about 300.
- The break-even varies with t_p, from about 87 notes at t_p = 30 to
  about 124 at t_p = 3. The note gives only the larger figure. Neither
  changes the conclusion.
