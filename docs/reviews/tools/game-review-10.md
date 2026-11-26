# Tool review 10: game

**Reviewed:** a26d69e8 (merged in 06fcf45), files at 25da5fa2: `game/src/core/game.ts`
**Reviewer:** Review the pipeline and records tools (W8)
**Verdict:** pass

The only core change renames `Reward.coins` to `Reward.timber` and its doc comment, under decision 2026-11-26 "The learning currency is timber; the second currency is coins". `rewardAfter` computes the same value. Every caller (App.tsx) was updated, `tsc --noEmit` is clean, and 35 of 35 tests pass. The player-facing defect found in this commit is in game-ui (game-ui review 7 F1).
