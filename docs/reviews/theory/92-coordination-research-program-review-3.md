# Theory review 3 of note 92: §4.2 "Robustness to lower detection"

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 92 §4.2 at 5834eea5; `docs/theory/92-measurements/c1-kcap.py`
**Declared question:** do the claims follow from their inputs? Does c1-kcap.py reproduce §4.2? Do 24 never-found defects in 40 windows support "d ≈ 0.9 overstates detection"?
**Verdict:** pass

## The script reproduces

- `c1-kcap.py` with no argument reproduces §4.2's original table.
- `c1-kcap.py --d 0.5 0.7` prints the d = 0.5 rates as quoted: K = ∞ gives 0.0130, 0.0090 and 0.0048, and the best cap (K = 6) gives at most 0.0090, 0.0056 and 0.0027.
- K = ∞ is best in every row at d = 0.5 and d = 0.7.

## The inference about detection is supported

**The defects were present when a review read the text.** The 24 never-found defects were present at their window's end, which is the text the next full review read on the same declared question, and no review on the record ever reported them.

**The record's estimate cannot count them.** The record's d ≈ 0.9 is the share of eventually found defects that were found in round 1, so a defect no review finds is outside it by construction. That is the bias the section names.

**A second estimate agrees.** In the same windows, the blind check found 24 defects the record also found and 24 it never found. Read as capture–recapture, that puts the reviews' detection near 0.5. The range 0.5 to 0.7 is therefore the right one to test.

7 of the 24 are measured and 17 argued (`m7-match.csv`), so the 0.5 is an estimate, not a measurement.

## A note on the recheck, not a finding

The recheck lowers d but keeps μ₀ = 4.5/0.9 = 5. The input that was measured is d·E[D₀] ≈ 4.5 (round-1 findings), so at d = 0.5 the consistent E[D₀] is 9.

I reran with μ₀ = 4.5/d. K = ∞ is still best in every row:

| d | K = ∞ (t_p = 3, 10, 30) | Best cap |
|---|---|---|
| 0.5 | 0.0090, 0.0068, 0.0040 | ≤ 0.0031 |
| 0.7 | 0.0259, 0.0189, 0.0107 | ≤ 0.0166 |

So C1's verdict is robust either way. Stating μ₀ = 4.5/d would make the recheck consistent with its own input.

## Bearing on note 94

The same lower d changes note 94 §1's C9 comparison; see note 94 review 4.
