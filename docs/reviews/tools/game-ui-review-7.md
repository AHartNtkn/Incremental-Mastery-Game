# Tool review 7: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** a26d69e8 (merged in 06fcf45), files at 25da5fa2: `game/src/ui/App.tsx`, `Card.tsx`, `Town.tsx`, `clock.ts`, `game/src/style.css`
**Governing:** decision 2026-11-26 "The learning currency is timber; the second currency is coins"; principles.md §13 (only essential text: the player can always predict what happens next)
**Verdict:** fail

## What holds

- **Every visible mention of the learning currency is renamed.** No `◆`, "coin", "harvest" or "granary" is left in any player-facing string under `game/src/ui`. The flash, bubbles, purse, rate line, yard label and wait texts all use 🪵 / 🌲, woodland and the timber yard.
- **No mechanic change.** The renames are `Reward.coins` → `timber`, `harvestForecast` → `woodlandForecast`, the granary → yard props and classes, and the bubble kind. The rate line moved from `Math.max(1, Math.round(perHour))` to `timber(Math.max(1, perHour))`, which rounds to the same integer for every perHour ≥ 0.
- **Tests and types.** `tsc --noEmit` is clean, and 35 of 35 tests pass.
- **The two icons stay predictive.** 🌲 is what a task plants and 🪵 is what you spend. The rate line "🌲 +N 🪵 an hour" links the two, and the meter and yard countdowns say when growth stops.

## Findings

**F1 (fail). The "can't afford" text now predicts the wrong amount.** In `App.tsx`'s plot note, when `untilRipe` is infinite the text says `It needs ${timber(price − store − ripe)} more than the woodland will grow.` The woodland will still grow `woodlandForecast(...).end − store − ripe`, so the true shortfall is `price − forecast.end`. Under the old wording ("more than the harvest holds") the number was at least literally true of what was held. The new wording claims a quantity about future growth, and the number doesn't match it. Example: store 0, ripe 0, one planting of 50 left, price 100, cap 1000. The game shows "needs 100 🪵 more than the woodland will grow", but the woodland will grow 50, so 50 more is needed. The player cannot predict what further study is required, which breaks principle 13. The fix is in the builder's hands: either show `price − forecast.end` (capped growth included), or word the sentence to match the number shown.

**F2 (nit, not game-ui's files).** Internal names still say coins for the learning currency: `COINS` in `constants.generated.ts` (game-constants), and the comments at `core/economy.ts` lines 2, 57 and 60 ("harvest", "Coins ripening per day"). They are not player-facing, and the decision reads older text as timber. But now that coins names the second currency, the next builder of note 76 will meet a `COINS` that means timber. Renaming them when coins are built would avoid that.
