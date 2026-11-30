# Theory review 4 of note 94: §1 "M7's result"

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 94 §1 at 5834eea5; `n94-c9.py`, `m7.py`, `m7-match.csv`
**Declared question:** do the claims follow from their inputs? Do the runs reproduce, and is the corner chosen the most favourable to F3?
**Verdict:** fail

## What reproduces

`m7.py` at 5834eea5 prints the M7 table as quoted:

- d_f: theory 10/40, [0.127, 0.412]; content 6/56, [0.040, 0.219];
- the t_d/t_r medians and IQRs;
- λ_d: 0.32 to 0.39 for theory, 0.33 for content.

The four runs of `n94-c9.py` reproduce at d = 0.9 with N = 40000:

| Run | F3 time (t_r) | F3 accepted defects |
|---|---|---|
| theory point | 19.80 | 0.177 |
| theory corner | 15.69 | 0.137 |
| content point | 20.15 | 0.206 |
| content corner | 18.14 | 0.184 |

F0 takes 14.57 t_r and accepts 0.191.

Within (d_f, t_d, λ_d), the corner chosen is the most favourable to F3: highest d_f, lowest t_d, lowest λ_d.

## H1. The verdict "F0 stands everywhere in the measured box" does not follow at the detection M7 itself measures, or on I1

**The runs leave out detection.** The note's own M7 paragraph concludes that full reviews "miss more than the d ≈ 0.9 of note 92 §4.2 suggests". Note 92 §4.2 is then rechecked at d = 0.5 and 0.7. But C9's comparison is run only at d = 0.9. The full review's detection d is an input of both F0 and F3, and the measured box now includes lower d. Lower d is the direction that favours F3, because its diff checks catch fix-made defects that the full rounds miss.

**The decision rule is not I1.** The application adopts F3 only if it is at least as good on time and on accepted defects. I1 is the rate of correct artefacts accepted per unit of time, including production time t_p. Where F3 takes longer but accepts fewer defects, only I1 can rank the two.

**Measured with `n94-c9.py`'s model.** I added a count of artefacts accepted with no defect (N = 30000). The rate shown is P(correct)/(t_p + time):

| d | E[D₀] | t_p | F0 | F3, theory corner | F3, theory point |
|---|---|---|---|---|---|
| 0.9 | 5 | 10 | 0.0335 | 0.0340 | 0.0281 |
| 0.9 | 5 | 30 | 0.0185 | 0.0191 | 0.0168 |
| 0.5 | 5 | 3 | 0.0132 | **0.0163** | 0.0103 |
| 0.5 | 5 | 30 | 0.0048 | **0.0065** | 0.0045 |
| 0.5 | 9 (= 4.5/d) | 10 | 0.0068 | **0.0092** | 0.0059 |

**What the numbers show.**

- At d = 0.9 the corner and F0 are within noise.
- At d = 0.5, F3 at the theory corner beats F0 on I1 by 25 to 35%, whichever E[D₀] is used. It accepts a correct artefact 29% of the time against 20 to 21% for F0, for about 2.2 to 2.5 t_r more time.
- At the theory point estimate, F0 wins at every d tested.

**What follows for the content class.** The content corner gives P(correct) ≈ F0's or slightly below it at every d. In the earlier run, at d = 0.5 it accepts 1.541 defects against F0's 1.526. So F0 standing for content holds.

**Consequence.** For theory, C9 is not separated across the measured box once d is part of it. The point estimate favours F0, but the d_f interval's upper part together with the lower d that M7 points to favours F3.

**To pass, either:**

- run the comparison on I1 across the measured box including d (from 0.5 to 0.9 at least), and route the theory class as not separated if it straddles; or
- measure d (for example by capture–recapture on M7's 24 matched and 24 unmatched defects, which suggests about 0.5) and decide at that value.

Also replace the dominance rule with I1's rate, which is the stated objective.

## Not findings

- The 24 never-found defects are listed with their basis: 7 measured and 17 argued. Two are still present at HEAD.
- For the content class, F0 standing is supported at every d tested.
