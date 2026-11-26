# Tool review 12: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 12b886c1, files at 12b886c1: `game/src/ui/CoinShop.tsx`, `game/src/ui/Town.tsx`, `game/src/ui/App.tsx`; the game as rendered by `npx vite` in `game/` (stub content, played towns injected as saves)
**Governing:** principle 13 (`docs/principles.md`); note 76 §4 item 9; note 85 §2; decision "Reviews of what a player handles look at it rendered"; CLAUDE.md rule 12
**Verdict:** fail

## The change

- A 🪙 now appears over a built building whose next level is open and affordable. This answers my note at 3aefb86 that nothing on the town showed a purchase was possible.
- Game-ui review 11's two findings stay fixed: no hand-typed factor, and the lock names research and lessons.
- With the toy constants gone, the only level is level 1 (open the workshop, free).

## What I saw

![A town where one workshop is open and the other building shows a gold coin marker over its roof, with 3,942 coins on the counter](img/game-ui-review-12-marker.png)

- **One workshop unopened.** Two built houses. The right one carries the 🏭 flourish. The left one has a 🪙 floating over its roof, since its free opening is buyable. The counter reads "3,942 🪙 · +24 🪙 an hour · 📚 2". The marker is clear and sits apart from the research bubble.
- **Both workshops open** (game review 16's image). The markers are gone, the counter reads "3,942 🪙 · +39 🪙 an hour", and the building panel shows production only.
- No console errors in either state.

## Would I be proud of it?

No. Once every workshop is open, which takes one tap per building, the player watches a coin total grow every hour with nothing on the screen saying what coins are for, or that anything will ever take them. That is ordinary play in every town today. It reads as a broken counter.

## Findings

1. **Coins accumulate with no indicator of what they will buy (principle 13: "if the player can't predict what will happen, an indicator is missing").**
   - Measured on ordinary use: a six-day town with both workshops open holds 3,942 🪙 and rising. The counter, the town and the building panel show no purchase and no reason.
   - The panel's "All N levels built" line is suppressed when ℓ_max = 1, so not even that appears.
   - The screen should say, in player terms, what coins are for and why nothing is for sale now. Alternatively, it should not show a growing currency that has no use yet. Either is the builder's choice.
   - The wording should not mention the simulator or missing inputs (vision documents; brainstorm 09).

## Notes, not findings

- The marker is suppressed while the building has a task bubble (`!p.bubble`), so a building with research due never shows that a level is affordable. I can't measure this without levels above 1, so it's for the next look.
