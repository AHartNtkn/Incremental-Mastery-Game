# Tool review 9: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** fa7bb885 (merged in c74165f), files at 4899230d: `game/src/ui/App.tsx`, `Card.tsx`, `Town.tsx`, `clock.ts`, `game/src/style.css`
**Governing:** decision 2026-11-26 "The learning currency is inspiration, not timber"; principles.md §13
**Verdict:** fail

## What holds

- **No physical framing is left on screen.** There is no timber, woodland, yard, granary, 🪵, 🌲 or ◆. Every amount reads "N ✨".
- **The timber yard is gone,** as the decision requires (no dedicated producing building). Collecting is a "Collect +N ✨" button beside the purse, shown only when something has come in.
- **No mechanic change.** `collect`, `ripen`, the cap and `inflowForecast` (renamed) are unchanged. The can't-afford shortfall is still `price − forecast.end` (game-ui review 8).
- **The meter and rate line still predict.** "+N ✨ an hour, full in …" or "stops at N ✨ in …", "Full. Building makes room." and "Nothing coming in…".
- **Tests and types.** `tsc --noEmit` is clean, and 35 of 35 tests pass.

## Findings

**F1 (fail). The task bubbles no longer predict when their reward arrives.** The build bubble reads "🔨 120 ✨ → +217 ✨" and the research bubble "🔬 +40 ✨". Both use the same mark as the spendable purse, with nothing to say the reward comes in over the day. A player who builds expects the purse to rise by 217. It doesn't. The flash "+217 ✨ over the day" explains only after the action, and the meter only once the player connects it to the bubble. Before this commit, 🌲 (and earlier 🌾) marked the reward as something that grows, distinct from the spendable 🪵. Principle 13 is "if the player can't predict what will happen, an indicator is missing", and here the indicator was removed. The builder flagged this case themselves. Any one mark on the reward side would close it: "+217 ✨ over the day", a "⏳"/"↗" prefix, or a distinct style for incoming amounts.

**F2 (nit).** `--harvest` is still defined in style.css (lines 5, 14, 22) and is now unused.
