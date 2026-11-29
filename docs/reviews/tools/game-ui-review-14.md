# Tool review 14: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 0ea2b96e, files at 0ea2b96e: `game/src/ui/CoinShop.tsx`, `game/src/ui/App.tsx`, `game/src/style.css`. The game was rendered by `npx vite` with the stub content plus a coin input (a 30-day reference path, no puzzles, ℓ_max = 12), and a played town injected as a save with flourishes bought in a non-sequential order.
**Governing:** Anthony 2026-11-27 00:36 (the player picks the flourishes in any order; vision §6); note 88 §4b; note 82 §5a; principle 13; decision "Reviews of what a player handles look at it rendered"; CLAUDE.md rule 12
**Verdict:** pass

## The change

Past the opening, a building's panel offers every flourish not yet bought, all at the next level's price, under the line "Next upgrade, pick one". The town draws the workshop, then the picked flourishes in the order they were bought.

## What I saw

![A building panel offering five remaining flourishes at one price, beside two houses ringed by the flourishes bought in the player's order](img/game-ui-review-14-picks.png)

- Two built houses carry the 🏭 workshop and six flourishes each. They were bought in the order 3, 1, 7, 2, 5, 4, and drawn in that order around the ground ellipse. A third building carries five.
- The 🪙 marker sits above each house whose next level is affordable. The town holds 1,576 🪙 and the next level costs 808 🪙.
- The building's panel reads "Next upgrade, pick one: 808 🪙 · +0 🪙 an hour". Below it are five buttons for the unbought flourishes: Planters, A birdhouse, A footbridge, A tower, A rainbow arch.
- "+0 an hour" is right for this input. With no puzzles the calculation gives k = 1 and says so. With puzzles, k > 1 and the line shows a gain.
- No console errors.

The coin side can now be looked at only by giving the game coin inputs, which no content has yet. I supplied them through a scratch entry point outside the repo; the shipped game still shows no coin side.

## Would I be proud of it?

Yes. The choice reads at a glance: one price, one line, and the flourishes as buttons. The town shows what the player chose. Small blemish: on the left house, the research countdown label overlaps the 🌳 when many flourishes ring a building. It stays legible, so I leave it to the playtest.

## Findings

None.
