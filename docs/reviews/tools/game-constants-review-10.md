# Tool review 10: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 898de731, files at 898de731: `game/tools/constants.py` (coin_ladder_admissible, coin_goal_base, the nearest-double writer), `game/tools/test_constants.py`, `game/constants.inputs.json`, `game/src/core/constants.generated.ts`
**Governing:** decision '2026-11-26. Game constants: the coin economy's stopgaps and its two R2/R4 derivations'; note 82 R1, R2, R4; CLAUDE.md rule 12
**Verdict:** pass

- **The refusals are R1 and R2 as written.** They refuse unless 0 ≤ β < 1, k^(1−β) > 1/θ, and b_c/b_G ≤ θ − k^(β−1), the last with equality allowed as in R2's "≤". They are computed in 50-digit Decimals from the exact fractions, so a boundary case is not decided by float rounding.
- **R4's base is computed** by `coin_goal_base`, which refuses h ≤ 0 or a base production ≤ 0. S0 comes from `fsrs_initial_stability(W)`. The income model (one opened building, Î·ln(1 + S0) a day) is the game builder's reading of note 76, stated as a residual in the decision and to be reviewed with coins.ts.
- **Irrational values are written as the nearest double** of a 50-digit Decimal, so the stored literal is the correctly rounded value of the rule.
- **The licence is in place.** constants.py is blessed under the decision, whose **Licenses:** line names `game/tools/*.py`.
- **Tests and verify.** `game/tools` passes 23 of 23, 37 of 37 game tests pass, and verify reports 0 errors.
- **Stage review.** game/reviews/constants-review-3.md is Accepted, and my recomputation of both derived values matches.

**Nit.** COIN_INVEST_BASE's "From …" list names COIN_PRICE_EXPONENT twice (`goal_uses + coin` both include it), as does its "derived from provisional …" line.
