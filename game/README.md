# Mastery Town

The game: a browser app that plays any subject from that subject's data. The rules it follows are in [docs/design.md](../docs/design.md).

## Quick start

```
npm install
npm run dev         # open the printed address
npm test
npm run typecheck
```

## Choosing a subject

Add `?content=<subject>` to the address, for example `?content=grade4`. Without it, the game runs the first subject by name. Each subject's game is saved in the browser separately.

## Developer tools

Add `?dev` to the address. A "dev" button then opens a panel that can:

- move the clock forward by an hour, six hours, a day or a week
- export the saved game to a file, or import one
- erase the town and start a new one

## Adding a subject

The game names no subject, so adding these files adds one:

| Path | What it holds |
|---|---|
| `content/<subject>/dag.json` | the skill graph |
| `interfaces/src/library/<subject>/` | the components (listed in `interfaces/src/library/index.ts`) |
| `content/<subject>/problems/<skill id>.json` | a skill's worked example, easy, medium and hard problems (the format is in `interfaces/src/library/problems.ts`) |
| `interfaces/src/<subject>/puzzles.ts` | the puzzles (`interfaces/src/library/puzzle.ts`), once there are any |
| `game/content/<subject>/players.json` | how fast the subject's typical player reads, in words a minute, with its source |
| `game/content/<subject>/town/` | the town (see [TOWN.md](TOWN.md)) |

A skill can be played as soon as its problem file is there. Until then the game doesn't offer it. If a skill's problems need a skill that doesn't come before it in the graph, the game waits to offer it until that one is learned too. The browser's console says how many skills have problems, and names any that can never be offered because they wait for each other.

## Code layout

| Path | What it holds |
|---|---|
| `src/core/` | the rules: memory model, the day's reviews and lessons, inspiration, coins, puzzles, game state |
| `src/content/` | reading a subject's files |
| `src/ui/` | the screen |
| `tools/` | tools that write data: constants from accepted constraints, plot placement |
| `tools/art/` | what the town's art is drawn with, and its look ([LOOK.md](tools/art/LOOK.md)) |
