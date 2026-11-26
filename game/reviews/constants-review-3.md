# Game constants review 3

Reviewed: game stages constants, at 898de731 (898de731). Governing: CLAUDE.md rule 12; decision '2026-11-26. Game constants: the coin economy's stopgaps and its two R2/R4 derivations'; decision 'Coin prices scale with bought production, and puzzles pay on a bounded log gap scale'; note 82 R1, R2, R4; game/README.md choice 14.

## Question

Is every value in game/src/core/constants.generated.ts what its kind requires: 'a value the procedure determines is computed by the one function that implements its rule' (CLAUDE.md rule 12) and matches its note, a sourced value is the one its source fixes, and a provisional value is a stopgap named by its game/README.md choice?

## Verdict

Accepted.

The values reviewed in constants review 2 are unchanged. The twelve new coin values follow.

- **Provisional, and named by choice 14's "Stopgaps".** β = 1/2, k = 2, θ = 9/10 and b_c/b_G = 1/10 are note 82's worked example. r = 2, COIN_GOAL_HOURS = 2, COIN_BASE_PRODUCTION = 240 a day, COIN_FLOURISH_LEVELS = 5, COIN_THRESHOLD_FIRST = 1 and q = 2 are chosen there. All ten are on the PROVISIONAL list.
- **COIN_GOAL_BASE is derived** by `coin_goal_base`. It is note 82 R4 with choice 14's income model: one opened building at Î = 240 earns Î·ln(1 + S0) a day at full memory (m = log(1 + S)·min(1, R/0.9) with S = S0 and R ≥ 0.9), and the cheapest rung b_G·Î^β costs h hours of that. So b_G = (h/24)·Î^(1−β)·ln(1 + S0) = (2/24)·√240·ln(4.7145) = 2.001871331879141, which my own recomputation matches. S0 is read from W, not typed.
- **COIN_INVEST_BASE** = (1/10)·b_G = 0.20018713318791412, which matches.
- **R1 and R2 are admitted.** 0 ≤ 1/2 < 1. k^(1−β) = √2 = 1.414 > 1/θ = 1.111. b_c/b_G = 0.1 ≤ θ − k^(β−1) = 0.9 − 2^(−1/2) = 0.19289, which is note 82's 0.193.
- **Both derived values are provisional by propagation,** and they say so.

## Findings on the question

## Handed on
