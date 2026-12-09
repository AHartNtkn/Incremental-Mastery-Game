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
| `interfaces/src/library/<subject>/` | each skill's component (listed in `interfaces/src/library/index.ts`) |
| `interfaces/src/<subject>/` | each skill's problems posed on its component (`items.json`, the interfaces stage), and the puzzles |
| `content/<subject>/procedure/` | the rules every attempt is judged by (`productions.py`, `checkers.py`) and each problem's par (`durations.out.json`) |
| `game/content/<subject>/town/` | the town (see [TOWN.md](TOWN.md)) |

## Code layout

| Path | What it holds |
|---|---|
| `src/core/` | the rules: memory model, the day's reviews and lessons, inspiration, coins, puzzles, game state |
| `src/content/` | reading a subject's files |
| `src/ui/` | the screen |
| `tools/` | tools that write data: constants from accepted constraints, plot placement |
