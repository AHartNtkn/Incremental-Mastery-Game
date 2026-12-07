# 155. Par from a solution trace, and one Easy multiple for every problem

**Status:** research (Claude, 2026-12-07), in progress. §2 settles which procedure computes par; §3 states what fixes r and is open. Until both are built, `game/src/core/pace.ts` keeps the per-item spread (§1), which constraint L1 no longer allows. Governs: par (`procedure/durations.py` `item_par`), the pace bands (`game/src/core/pace.ts`), constraints L1.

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

## 3. r: open

L1 reads "within a small multiple of that, or better, it's considered easy" as t ≤ r·par. With par the KLM prediction, the reading that follows from his words is: **Easy is a time consistent with skilled, error-free execution of the intended method.** r is then the ratio below which a skilled performer's time falls with the probability the game already uses for "the game may be wrong about the player" (0.9, constraints K3 and L9). That needs the distribution of a skilled performer's single-trial time divided by its KLM prediction. The KLM's published accuracy, about 21% root-mean-square error on task means (Card, Moran and Newell 1980), bounds only the mean. If single trials were lognormal with that spread, r would be e^(1.28 × 0.21) ≈ 1.31. That is an illustration, not a result, because trial-to-trial spread is larger than the error on means.

**What settles it.** A published distribution of skilled users' single-trial execution times relative to their KLM predictions, for pointing-and-dragging tasks. If the literature has none, the number is free, and it goes to him as a goal with its trade-off:

- a smaller r rates more correct runs Hard, which makes FSRS-6 grow their stability more slowly, so reviews come sooner;
- a larger r rates slow correct runs Easy, which spaces reviews out faster.

This is the next work in this note.
