# Theory review 1 of note 97: reviewer focus

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 97 at c88af54c; `m5.py` rerun at c88af54c
**Declared question:** do its claims follow from the inputs? The five parts asked: (1) the cuts; (2) the grouping; (3) the literature; (4) the A2 exit; (5) whether M10 can decide it
**Verdict:** fail on (5)

## (1) The cuts are right under the independence model

- **GG.** 1 − (1 − 0.35)² = 0.5775.
- **FF on a group.** It beats GG exactly when (1 − d_f)(1 − d_o) < 0.4225.
  - With d_o = 0 that needs d_f > 0.5775.
  - With d_o = 0.2 it needs 1 − d_f < 0.528, so d_f > 0.472.
  - The note's 0.58 and 0.47 are right.
- **GF.** Its miss probability is (1 − d)[s(1 − d_f) + (1 − s)(1 − d_o)], so
  it beats GG exactly when s·d_f + (1 − s)·d_o > d. Because the focus
  alternates, s is the focused group's share in that round: 0.63 for A,
  0.37 for B. The note could say so.

## (2) The grouping reproduces

`m5.py` at c88af54c gives these theory counts:
- group A: derivation 86, count 11, unconstructed 4, which is 101;
- group B: unsourced 21, misread-rule 15, false-text 12, two-versions 8,
  and step-not-taken, player-facing and unreproducible 1 each, which is 59;
- 160 in all.

One wording slip, not counted: 101 against 59 is 63% against 37%, not "about
equal weight".

## (3) The literature: sound

Perspective-based and checklist-based reading results do vary across the
original studies and their replications. They were measured on human
inspectors of software documents, so they could not supply d_f or d_o for
this project's reviewers in any case. Saying that the literature fixes no
parameter is fair.

## (4) The A2 exit: sound

The unknowns, d_f, d_o and the dependence between reviewers, are
properties of how this project's reviewers read. That is the same kind of
A2 exit as C9 and C3 (note 94), and an ask may not take up an experiment.

## F1. M10 as designed cannot decide the comparison

### (a) The pair's own capture–recapture is biased differently in each arm, against focus

Each arm's union detection is estimated from its own two reviewers, with
m9's method. That method assumes the two captures are independent. §3
says GG's two generalists plausibly miss the same defects, while a
focused reader misses different ones. Under exactly that dependence,
Lincoln–Petersen overstates GG's union and estimates GF's correctly. I
simulated 2,000,000 defects (`m10dep.py`):
- **GG.** Half the defects are easy (detection 0.5) and half are hard (0.2),
  and both generalists share that catchability. Each still detects 0.35
  on average. The true union is 0.555. LP estimates 0.657.
- **A generalist with a reader whose detection, 0.42, is unrelated to the
  generalist's.** The true union is 0.623. LP estimates 0.623.

So a GF arm that is truly better (0.623 against 0.555) measures below GG
(0.623 against 0.657), and the application rule keeps GG. The design
cannot measure the dependence that §3 names as a reason for focus, and
that dependence biases the result against focus. An external capture
common to every arm would fix this: a blind check of a sample of rounds,
as in M7. Each arm's union detection would then be m/|C| against that
check, as M9 does.

### (b) The design has no sample size and may never separate

§4 applies a result "when the union detection's intervals separate", with
no number of rounds and no stopping point. I simulated the design as §4
states it, with Chapman's estimate per arm, pooled over rounds
(`m10power.py`):
- about 2 defects found per reviewer per round, from M1's 160 theory
  defects over 79 rounds, so about 5.7 present at d = 0.35;
- 63% of defects in group A;
- a GF arm with a large focus effect: d_f 0.55 on A and d_o 0.25 off it,
  giving a true union of 0.636 against GG's 0.578.

| rounds per arm | GG estimate [95%] | GF estimate [95%] |
|---|---|---|
| 50 | 0.585 [0.470, 0.685] | 0.640 [0.540, 0.731] |
| 100 | 0.580 [0.500, 0.656] | 0.638 [0.567, 0.704] |
| 200 | 0.579 [0.520, 0.632] | 0.637 [0.585, 0.683] |

Even this effect does not separate at 200 rounds per arm. The half-widths
shrink as 1/√K, so separation needs about 600 rounds per arm, or about
1,800 theory rounds over the three arms. The record holds 79 theory
rounds over five days. With no stopping point, M10 can run indefinitely
with GG in force. Repeated looks at "whether the intervals separate" also
inflate the chance of a false adoption.

### (c) FF's off-focus capture can vanish

LP per group, as §4 asks, does handle captures with different detection
(model M_t). But in FF a group's second capture is the off-focus reader,
whose detection d_o may be near 0. That is the myopic case. Then m is
near 0, and the group's estimate has no upper bound exactly where FF's
risk lies. An external capture fixes this too.

Pooling across groups would be wrong in GF and FF, because each reader's
detection differs by group. §4 says to estimate per group, which is
right. It should also say how the per-group estimates combine, weighted
by group share.

**To pass:**
- measure each arm against a capture independent of both reviewers;
- derive the number of rounds per arm from the cuts and the variance
  above, with a fixed end point that maps to A6's no-decision row;
- or narrow the design to fewer arms. For example, GF against GG, if FF
  is set aside on the myopia argument.
