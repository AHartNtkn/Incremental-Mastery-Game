# Where the scheduler theory stands (after 02–08)

Summary written 2026-11-24 for whoever picks this up next. Read 01 for the
formulation; this note says what the three research rounds settled.

## Settled

| Question | Answer | Where |
|---|---|---|
| Whittle index + greedy covering is optimal or near-optimal | **No.** Fails even for exponential forgetting; greedy-by-density can do arbitrarily badly | 03 |
| Any efficient constant-factor scheduler for memory laws satisfying M | **No** (not even N^(−1+ε)); 1/N is trivial. Exact planning is PSPACE-complete | 05 |
| Same for lessons | **No**, not even inverse-polynomial | 05 |
| Fixed stability, equal task costs | **1 − 1/e is achievable and sharp** (LP + pipage rounding) | 05 §4 |
| Realistic laws, reviews only, finite stability grid, average reward | A (1 − ε)/2-of-optimal policy **exists**, but with unbounded warm-up time; impractical. Approximating the optimal *value* is NP-hard. The stationary per-component LP has unbounded gap | 08 |
| Stability confined to a factor-K band | **Practical policy:** LP over task rates + randomized daily rounding gets (1 − 1/e)/(2⌈K⌉) of optimal (coarse LP: /(8⌈K⌉)), with polynomial preprocessing | 08 |
| Lessons with monotone, Lipschitz prerequisite gates | **Dichotomy:** if the gate can be zero while all prerequisites have positive recall (thresholds), inapproximable. If it is **strictly positive** whenever all prerequisites have positive recall (e.g. noisy-AND ρ∏R), tractable, with the same warm-up caveat | 08 |
| FSRS: per-skill review threshold / Whittle index above a few days | Holds for β ≤ ½ above 1 day (05). **Fails** under average reward at very high prices even at 25,000 days, with a strict price reversal around 115,000–162,000 days (08). Both rely on FSRS letting stability grow without bound (training to millions of days), which is an extrapolation artifact of the fitted formula, not observed memory | 05 §6, 08 |

## What this means for the engine

1. **There is no efficient scheduler with a meaningful worst-case
   guarantee on realistic memory laws.** The only practical guaranteed
   algorithm is the band-limited LP rounding, and FSRS stabilities span days
   to years (K in the hundreds or more), so its constant is too small to
   matter. The theory has mapped the boundary; it hasn't produced the
   engine.
2. **Design constraints the theory does give us:**
   - Prerequisite gates in the lesson model must be **strictly positive**
     (noisy-AND or logistic, never a hard recall threshold). Hard thresholds
     put us on the inapproximable side.
   - Schedulers must track **joint** prerequisite state, not per-topic
     marginals (05 §5, 08).
   - Don't rank tasks by value per minute alone; a cheap task can starve a
     valuable one (03 §5).
   - Cap stability (or the stability growth) in the memory model. FSRS's
     unbounded growth is what breaks index structure, and a cap is also
     what makes the K-band guarantee apply.
3. **Remaining choice is empirical.** The candidates are (a) the 08 LP-rate
   rounding policy, (b) a receding-horizon planner over the model, (c) Math
   Academy-style rules (07 covers the learned-model side). Compare them in
   simulation on component-FSRS with a cap, over a toy 4th-grade graph.

## Not verified by us

08 is long (1,000+ lines) with Julia certificates. We read the summary, the
lesson Set Cover gadget, the band-limited LP policy and the FSRS 25,000-day
argument. We did not check the certificates or every constant.
