# Tool review 11: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** ff5e8120, files at ff5e8120: `game/src/ui/CoinShop.tsx`, `game/src/ui/App.tsx`, `game/src/ui/Town.tsx`, `game/src/style.css`; the game as rendered by `npx vite` in `game/` (stub content, a played town injected as a save)
**Governing:** note 82 §5a; note 76 §4 item 9; principle 13 (`docs/principles.md`); decision "Reviews of what a player handles look at it rendered"; CLAUDE.md rule 12
**Verdict:** fail

## The change

The counter gets a coin line: coins held, income an hour, 📚 knowledge, and the workshop button. A building's panel shows:

- its production;
- what its next research adds;
- its opening button;
- its next flourish.

Bought flourishes are drawn beside the house.

## What I saw

![Two houses with tulips and a tree beside them; the counter offers the workshop level with the wait for the tree flourish before and after](img/game-ui-review-11-town.png)

- There are two built houses. One has a tulip on its left and a tree on its right (two flourishes). The other has one tulip.
- The flourishes are small and sit naturally on the ground ellipse.
- The counter reads "32 🪙 · +157 🪙 an hour · 📚 4". Below that is "🏭 Workshops ×2 (level 4) · 9 🪙" with "🌳 54:59 → 43:04", the wait for the tree before and after buying.
- In the building's panel, the unaffordable flourish reads "🪨 A stone path · 351 🪙 · in 2:02:01".
- In the locked state (game review 15's image), the workshop reads "🔒 2 more 📚".
- No console errors.

## Would I be proud of it?

Yes. The coin line is compact, the flourishes make the town look cared for, and the investment's before → after wait does what note 82 §5a asks without clutter. The findings below are small, but they are real.

## Findings

1. **A value the procedure determines is typed by hand (rule 12).**
   - `CoinShop.tsx:33` labels the workshop "Workshops ×2", and `App.tsx:147` shows "🏭 ×2". The 2 is COIN_LADDER_FACTOR, a generated constant.
   - If the stopgap changes at the playtest (note 82 §4), the button lies.
   - Import the constant. The literals gate covers only `src/core`, so nothing catches this.
2. **The lock does not say which learning reopens it (note 82 §5a, last sentence; principle 13).**
   - "🔒 2 more 📚" says how much, but not what learning earns 📚.
   - The only explanation is the counter's hover title ("what lessons and research add up to"), which a touch player never sees.
   - §5a: "A ceiling says which learning reopens what." One short visible phrase naming lessons and research would meet it.
3. **Note (not a defect).** The before → after wait has no word tying the 🌳 to "wait for". The icon carries it once the player has seen the tree, so I leave this to the playtest.
