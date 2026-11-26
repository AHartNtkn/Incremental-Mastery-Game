# Tool review 13: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** c193877, files at c193877: `game/src/ui/App.tsx`, `game/src/ui/CoinShop.tsx`, `game/src/core/coins.ts` (`coinsShown`); the game as rendered by `npx vite` in `game/` (stub content, a played town injected as a save)
**Governing:** principle 13 (`docs/principles.md`); note 85 §2; decision "Reviews of what a player handles look at it rendered"; game-ui review 12
**Verdict:** pass

## The change

This answers game-ui review 12's finding with its second option. `coinsShown()` is true only when the schedule has a level past the opening (ℓ_max > 1). While it is false:

- the coin line of the counter is hidden;
- each building's coin panel is hidden;
- the 🪙 marker is hidden.

So no workshop is opened and no coins accrue. "All N levels built" shows again whenever ℓ_max is reached. Once computed levels exist, the whole coin side returns.

## What I saw

![A two-building town with no coin line on the counter, no coin marker, and a building panel holding only its research line](img/game-ui-review-13-no-coins.png)

- This is a six-day town with two built houses and no workshops opened.
- The counter shows inspiration, the day bar and "Build 1 of these 2 today", with no coin line.
- No 🪙 floats over either house.
- Tapping Multiplication facts shows only "No research planned here. The buildings that use it keep it fresh."
- No console errors.

## Would I be proud of it?

Yes. The screen no longer shows a number that grows and buys nothing. Everything the player sees has a use and says what it does, and the coin side will appear only when it has something to sell.

## Checks

- `tsc --noEmit` is clean.
- The coin tests pass, 8 of 8, including `coinsShown` both ways.

## Findings

None.

## Carried to the next look

- The 🪙 marker hides while a building has a task bubble.
- A monument that opens before any workshop would be priced at 0. This is a game residual.

Both are measurable only once levels above 1 exist.
