# 155. Par from a solution trace, and one Easy multiple for every problem

**Status:** applied (Claude, 2026-12-08). §2 settles which procedure computes par; §3 derives the Easy multiple r ≈ 1.50 (and the Good multiple ≈ 2.20 by the same method from the 1-in-100 Hard rule) from the KLM's published variability, under `docs/design.md` "How speed is rated" and "Where Good ends". Built: `procedure/durations.py` `item_par` computes par from one standard time per feature, which a subject's `procedure/durations.json` supplies as a `klm` table (minutes); `game/tools/constants.py` derives PACE_EASY and PACE_GOOD; `game/src/core/pace.ts` grades against them. Governs: par, the pace bands, constraints L1.

**The question.** Constraint L1, with the project lead's reading of 12-07 03:00: an item is rated Easy when its time t ≤ r·par, Medium when t ≤ r²·par, and Hard past that, with **one multiple r for every problem**, and par computed from the item's solution trace by **one standard procedure** ("2. B, though there should be a standard procedure for calculating par from a specified solution trace so this is meaningful"). Which procedure, and what is r?

## 1. What the code does now

`procedure/durations.py` prices every item at two runs of its stored intended solution, using operator costs from the Keystroke-Level Model (KLM; Card, Moran and Newell 1980; Kieras 1993). Each operator gets the low and the high end of its published range, and reading is priced at a 90th- and a 10th-percentile reading rate. The **fast** run uses every low end, and the **careful** run every high end. Par is the fast run, and the Easy multiple is each item's own careful/fast ratio. In grade 4's box that ratio is about 1.9 for a plain drag and up to about 29 for a field built from many tiles. Reading alone spans a factor of about 86, from a one-word line at 184 words a minute to the longest line at 60.

So two things fail L1 as read on 12-07:

- **r differs by item**, as he ruled out.
- **Par is not one procedure's prediction.** The fast run sums every operator's best case, which no single run attains. A fixed r against it would rate any item with reading in it Hard for nearly everyone: a line read at an ordinary rate is several times its fast-end time.

## 2. Par: the KLM prediction of the intended solution

The standard procedure for predicting how long a skilled user takes to carry out a given method without error is the KLM. Its inputs are:

- the operator sequence (keystrokes K, pointing P, button presses B, homing H, mental preparation M);
- the placement rules for M;
- one published time per operator: K by typing skill, P 1.1 s, B 0.1 s, H 0.4 s, M 1.35 s.

A stored worked solution is exactly such a method: every step is a commit, and every commit is a fixed operator sequence (`commit:drag` = M P B P B). So **par is the KLM's own prediction for the stored intended solution: one time per operator, not a range, summed along the trace.** That is the one standard procedure he asked for, and it means the same thing for every problem. Reading is not a KLM operator. It is priced at one standard rate for the subject's players, a median from the same reading norms the box already cites (Hasbrouck and Tindal 2017 for grade 4).

Building it changes only `durations.py`: the box gives one value per feature instead of a range, and `item_par` writes one number per commit.

## 3. r: worked out from the KLM's own data, given one goal

L1 reads "within a small multiple of that, or better, it's considered easy" as t ≤ r·par. With par the KLM prediction, the reading that follows from his words is: **Easy is a time consistent with skilled, error-free execution of the intended method.** "Consistent" needs a rate: how often a skilled, error-free run may still be rated below Easy. The number the game already uses for how often it may be wrong about the player is 1 − 0.9, FSRS's desired retention, which he chose for the guess bound (L9, 12-07 02:49). The goal proposed here: **a skilled, error-free run is rated Easy with probability 0.9.**

**The data.** The KLM's validation study (Card, Moran and Newell 1980, *Communications of the ACM* 23(7)), run with skilled users of text editors and graphics systems:

- the prediction's root-mean-square error is 21% of the predicted time for a single task;
- errors are roughly proportional to duration and evenly spread, with no systematic sign;
- the coefficient of variation of individual observations of one task is 0.31, "the normal variability for behavior of this duration".

**The derivation.** Model a skilled, error-free single run's time t on an item with KLM prediction par as lognormal. Two independent sources of spread, both proportional to duration:

- the item's true mean differs from par by the model's error, σ_m = 0.21 on the log scale;
- one run differs from the item's mean by trial-to-trial variation, σ_t = √ln(1 + 0.31²) = 0.303.

So ln t ~ N(ln par − σ²/2, σ²) with σ = √(σ_m² + σ_t²) = 0.369, taking par as the mean, which is what the KLM predicts. P(t ≤ r·par) = 0.9 then gives

  ln r = z₀.₉·σ − σ²/2 = 1.2816 × 0.369 − 0.068 = 0.405, so **r ≈ 1.50**, and Medium's edge is r² ≈ 2.25.

| Rate a skilled run is rated Easy | r | Medium up to (r²) |
|---|---|---|
| 0.80 | 1.28 | 1.65 |
| **0.90 (chosen 12-07 03:07)** | **1.50** | **2.25** |
| 0.95 | 1.71 | 2.94 |

**What it rests on.** The lognormal shape, which the study's proportional errors support. The 0.31 is from adult skilled users of 1980 systems on keyboard-and-mouse tasks, and is applied here to dragging. The grade 4 box is already flagged for the same reason: no source shows that 9- and 10-year-olds fall inside adult KLM ranges (`durations.json`, "speed"). A child or drag-specific coefficient of variation replaces 0.31 when one is sourced. r moves as e^(1.28σ): a CV of 0.4 gives r ≈ 1.64.

**What changes in play.** A smaller r rates more correct runs Hard, which makes FSRS-6 grow their stability more slowly, so reviews come sooner. A larger r rates slow correct runs Easy, which spaces reviews out faster.

## 4. What the build changes

- `durations.json` (each subject): beside the box's ranges, one KLM standard time per feature. Drag commit M P B P B = 3.75 s; Done M P BB = 2.65 s; extra options 0, since the KLM has no operator for them; reading by words at the subject's median rate rather than by lines, because a line has no standard reading time. This needs the item record to count words.
- `durations.py` `item_par`: one number per unit's commit, plus the prompt's reading, from those times.
- `game`: `Par` becomes one number, and `gradeOf` rates Easy at t ≤ r·par and Medium at t ≤ r²·par. r is computed in `game/tools/constants.py` from the KLM's sourced CV, the model error and the chosen rate (`statistics.NormalDist`), never typed.
- Grade 4 has no compiled items while its bag is rebuilt, and Book I's are in flux. The build is checked on the first compiled items, by rating a recorded run against the new par.
