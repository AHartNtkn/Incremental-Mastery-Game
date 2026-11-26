# Tool review 10: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 02dc260c, files at 02dc260c: `game/src/ui/App.tsx`, `game/src/style.css`
**Governing:** principles.md §13; decision 2026-11-26 "The learning currency is inspiration, not timber"
**Verdict:** pass

- **F1 is fixed.** ⏳ now marks every amount that comes in over the day, before the action as well as after: the build bubble ("🔨 91 ✨ → ⏳ +217 ✨"), the research bubble, the reward flash ("⏳ +N ✨ over the day") and the rate line ("⏳ +N ✨ an hour…"). Amounts that arrive at once stay unmarked: the purse, the Collect button, the freed share ("+N ✨ now") and the collect flash. One mark means one thing, and a player can predict from the bubble that the purse won't jump.
- **F2 is fixed.** `--harvest` is removed from all three themes.
- **Tests and types.** `tsc --noEmit` is clean, and 35 of 35 tests pass.
