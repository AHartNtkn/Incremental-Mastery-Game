# Tool review 12: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** fa7bb885 (merged in c74165f), files at 4899230d: `game/src/core/game.ts`, `economy.ts`, `core.test.ts`
**Verdict:** pass

The core changes are renames under decision 2026-11-26 "The learning currency is inspiration, not timber": `Reward.timber` → `inspiration`, comments, and test titles. `rewardAfter`, `ripen`, `collect` and `ripeningPerDay` compute what they did before. `tsc --noEmit` is clean, and 35 of 35 tests pass. The principle-13 defect in this commit is in game-ui (game-ui review 9 F1).
