# Theory review 1 of note 96: review detection (C2)

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 96 and `docs/theory/92-measurements/c2-parallel.py` at e43e9a41 (rerun at cabcb26d); `m9.py`; note 92 §4.2's C1 recheck
**Declared question:** (1) does `c2-parallel.py` implement r independent reviewers per round, and does its table reproduce; (2) does "sampling is separated against" follow; (3) does theory's separation toward r = 2 hold over M9's interval, including the tie at the bottom, and is the choice of that row justified; (4) is the dependence residual stated correctly
**Verdict:** fail

## What holds

- **(1) The model is implemented as described.** Each reviewer reports each
  present defect with d independently, so a round catches 1 − (1 − d)^r of
  them. It reports Poisson(λ·r) non-defects, costs r·t_r, and uses
  E[D₀] = 4.5/d. I reran `c2-parallel.py 0.15 0.2 0.26 0.48 0.52`. Every
  table row the note gives for d = 0.26, 0.48 and 0.52 reproduces exactly
  (for example 0.26, t_p = 3: 3, 15, 12, 6).
- **(2) Sampling is separated against.** An unreviewed artefact is correct
  with probability e^{−E[D₀]}, at most e^{−8} over theory's interval, and the
  reviewed P correct is above that at every point I ran. This follows.
- **The inputs reproduce.** `m9.py` at cabcb26d prints the note's rows:
  theory 0.261 [0.102, 0.484] and all findings 0.419 [0.245, 0.609].
- **(4) The residual's direction is right.** Heterogeneous catchability
  overstates d and makes a second reviewer add less than 1 − (1 − d)²
  suggests. Its size is not quantified, but R2's grading clause (rerun M9
  on two-reviewer rounds) is the right catcher. F1 below means that clause
  must also cover r = 3.

## F1. r = 3 beats r = 2 over the lower part of theory's interval

The note says "r = 3 and r = 4 are never best in this range" and concludes
that r = 2 is separated over [0.10, 0.48]. The table starts at d = 0.26, so
the lower half of the interval is not shown. I ran it. `c2-parallel.py`
prints 4 decimals, which rounds the low-d rates together, so I ran the same
`run()` with the same N = 40000 and printed the counts
(`c2fine.py`, a copy of `run()`). Rates ×10⁻⁴ per t_r:

| d | seed | r = 2 (t_p 3 / 10 / 30) | r = 3 (t_p 3 / 10 / 30) | correct passes r = 2 / r = 3 |
|---|---|---|---|---|
| 0.15 | 1 | 0.92 / 0.86 / 0.72 | 1.48 / 1.44 / 1.31 | 346 / 1240 |
| 0.20 | 1 | 4.64 / 4.27 / 3.48 | 5.05 / 4.87 / 4.43 | 1494 / 3898 |
| 0.20 | 2 | 4.48 / 4.12 / 3.35 | 4.91 / 4.74 / 4.30 | 1433 / 3771 |
| 0.24 | 1 | 10.78 / 9.84 / 7.89 | 9.32 / 8.97 / 8.12 | 3176 / 6840 |

The counts are in the thousands and the second seed agrees, so this is not
noise. r = 3 is best from the bottom of the interval up to about d = 0.22
at t_p = 3, and to above 0.24 at t_p = 30. `c2-parallel.py`'s own output at
d = 0.2, t_p = 30 already shows it (r = 2 0.0003, r = 3 0.0004).

So over theory's interval the ranking is r = 3 at the low end and r = 2 at
the high end. R2 (two reviewers) is not separated against r = 3. The
note's A4 conclusion for theory does not follow. Either the interval must
be narrowed below the r = 2 / r = 3 cut, or that comparison is an unknown
for an ask by research-asks.md A5.

## F2. The row that decides separation rests on an unstated choice

`m9.py` reports each result with other-window matches left out and counted.
The note uses the left-out row and does not mention the choice. Without the
prior-exposure findings, R1:

| other-window matches | theory d | upper end against the r = 1 / r = 2 cut |
|---|---|---|
| left out (the note's row) | 0.261 [0.102, 0.484] | below |
| counted in both | 0.320 [0.149, 0.535] | above at t_p = 3 |

The r = 1 / r = 2 cut is about 0.51 at t_p = 3 and about 0.557 at t_p = 10.
At d = 0.535 and t_p = 3 I get r = 1 115 against r = 2 104, so r = 1 wins
there. At t_p = 30, r = 2 still wins at 0.557. With matches counted, the
interval straddles the cut at t_p = 3 and the high end is not separated
either.

Leaving the matches out is not neutral. In `m9.py` the left-out mode drops
a check finding only when it matches a record row of another window. Such a
finding is by definition caught by both captures. Unmatched check findings
are never screened for which window made them. So the exclusion removes
only successes (here m 8 → 6, |C| 25 → 23), and it can only lower d.
The note must justify that choice, or use a row whose interval does not
depend on it.

## The tie at the bottom

At d = 0.10, E[D₀] = 45 and every option's I1 is near zero, so A4's first
exit applies there. But F1 shows the ranking just above it is r = 3 first,
so the tie does not carry r = 2 to the bottom of the interval.

## Note 92 §4.2: C1 recheck with E[D₀] = 4.5/d

I reran the K-cap recheck with μ₀ = 4.5/d (×10⁻⁴ per t_r):

| d | t_p | K = 1 | 2 | 3 | 4 | 6 | ∞ |
|---|---|---|---|---|---|---|---|
| 0.26 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |
| 0.26 | 30 | 0 | 0 | 0 | 0 | 0 | 2 |
| 0.42 | 3 | 0 | 1 | 2 | 3 | 9 | 44 |
| 0.42 | 30 | 0 | 0 | 0 | 1 | 3 | 21 |

K = ∞ is best at every point, and t_p = 10 agrees. C1's conclusion holds
with the corrected E[D₀].

## To pass

- **F1:** show the r = 2 / r = 3 comparison over the whole of theory's
  interval. Either narrow d until the comparison separates, or send that
  comparison as an ask. Correct the claim that r = 3 is never best.
- **F2:** state the other-window choice and why it is made, or carry the
  counted row as well, whose high end is not separated at t_p = 3.
