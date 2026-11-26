# Tool review 5: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 5da96017, which adds three inputs and changes no tool code
**Verdict:** pass (F1 and F2 minor)

## Sourcing and labels

- **ROTATE_STABILITY_FLOOR = 1/20, sourced.** Correct. Note 75 §3 states that under the basket rule "its stability stays at or above the protected floor 1/20", citing note 49 Q2(a) "A common floor for maintenance" (note 49 line 119). §5 tabulates each unit's chain on [1/20, C].
  - It differs from PREFIX_STABILITY_FLOOR, which is the prefix continuation's hypothesis. The value is the same, but the theorem is different, so a separate name is right.
  - It is written as 0.05, a double above 1/20 by about 3e-18. As the low end of a table domain, that drops nothing reachable.
- **LEAF_GRID_PER_DOUBLING = 8 and LEAF_CYCLES = 32, provisional.** Correct. Note 75 §5 ("What is not yet certified") says the truncation and grid errors have no proved bound. So these are computational limits the research leaves open: provisional inputs, not derived ones. The generated file lists both in `PROVISIONAL`.

21 of 21 constants tests pass, and `verify.py` reports 0 errors.

## F1 (minor): the measured residuals have no record

The two provisional entries' reasons cite measurements: "Poisson residual at most 6e-4 on the stub", and a "one-day residual about 2e-2 … halving per doubling of T". Neither number appears in note 75, a decision, the README or any test or script in the repo, and `relative-value.ts` has not landed.

Either record how they were measured when the game builder lands the leaf value (a test or a script that reproduces them), or drop them from the reasons. As they stand, the generated comment carries an unsourced number.

## F2 (for the game review): README choice 5 must describe them

Both entries point at README choice 5. That choice does not yet mention note 75, its grid or its truncation; it still describes the discounted score below the hold budget. The game builder's change that uses these constants has to update choice 5 to match. I'll check that in the next game review.
