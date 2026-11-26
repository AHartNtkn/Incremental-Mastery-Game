# Tool review 16: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 12b886c1, files at 12b886c1: `game/src/core/coin-schedule.ts`, `coin-schedule.test.ts`, `coins.ts`, `coins.test.ts`, `game.ts` (`buyCoins`), README choice 14; the game as rendered by `npx vite` in `game/` (stub content, a played town injected as a save)
**Governing:** note 85 §2 (Rules S, M, Property I), note 88 Rule B′; decisions "Coin levels per building, priced on the reference path, and puzzle bonuses summed" and "Game constants: no toy stand-ins for note 85's computed coin values"; decision "Reviews of what a player handles look at it rendered"; CLAUDE.md rule 12; note 87 R1
**Verdict:** pass

## The change

Every coin number is now one function per rule, taking its inputs as data from `ContentPackage.coins`:

- `referenceRun` (Rules S and M);
- `ruleS`;
- `ruleBPrime` (note 88).

`coins.ts` reads the levels from the schedule that `coinSchedule` returns. With no reference path, k or monument sizes, which is the present state, the schedule is Rule S's level 1 alone, priced 0 and gated 0, with the missing inputs listed. No coin value is typed anywhere.

This answers game review 15's findings 1 and 2. Every level is now both a flourish and an investment (note 85 Prop. 6), and openings are free and no longer additive purchases at a price.

## Checked against note 85 and note 88

- **Rule S.** p(ℓ) = δ₋·Y_ref at the moment the frontier is first bought: the income before the purchase, at the return where the reference first buys a level ℓ. τ(ℓ) is L at the last return no later than t_ℓ − δ₊, or 0 before δ₊. ℓ_max is the frontier at the path's last return. The header states this reading, and it matches the definitions of t_ℓ and the frontier in note 85 §2.
- **Rule M.** A monument's price is D_j·Y_ref at the return where it opens. While a monument is open and unbought, the reference saves, buying only what costs nothing. A monument still unbought at t_c is refused. This matches "saves its income for each open monument, in the order they open, until it is bought, and buys levels otherwise".
- **Rule B′.** The least fixed point is reached by iterating from 0, with c(t) = (k − 1)·s_max(t), and refused when c(t)·(P(t) − 1) ≥ 1. The share s_max is over base weights k^(ℓ−1), as note 85 Prop. 4's share of base production. Termination: the iterates are nondecreasing and bounded, so in floating point they stop changing.
- **coins.ts.** Production u·k^(ℓ−1)·m, the knowledge integral and the purchase rules are unchanged from review 15, where they passed. A price depends only on the level.
- **Tests.** `tsc --noEmit` is clean, and `vitest run` passes 53 of 53. The oracles are closed forms on a one-building path, plus B′'s inequalities and their tightness.

## What I saw

![A two-building town after six days: both workshops open, 3,942 coins, and the building panel shows only its production](img/game-review-16-opened.png)

- The town was injected after six simulated days, with both workshops open.
- The counter reads "3,942 🪙 · +39 🪙 an hour · 📚 2".
- Each built house carries the 🏭 workshop flourish.
- Tapping Multiplication facts shows "🏭 +24 🪙 an hour, next research adds +4 🪙" and nothing to buy, because level 1 is the only level the schedule can give without its inputs.
- No console errors.

## Would I be proud of it?

Yes, of the core. Every coin number is now a computation that refuses when its inputs are missing, instead of a typed guess. That is what the decision asks for. What the screen does with coins that nothing can spend is a question for game-ui (game-ui review 12).

## Findings

None.

## Residual (note 87 R1)

A monument whose units are learned before any workshop opens would be priced D_j·0 = 0. No reference path exists to produce such a state. In ordinary content, monuments open long after the first opening, so this is a residual line, not a finding.
