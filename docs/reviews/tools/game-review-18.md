# Tool review 18: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 93836d45, files at 93836d45: `game/src/core/coin-schedule.ts`, `game/src/core/coin-schedule.test.ts`, `game/src/core/coins.ts`, `game/README.md`
**Governing:** note 88 §4c (Prop. 5, Rule M′); decision 2026-11-26 "Coin levels per building…", Rule M as amended 2026-11-27; CLAUDE.md rules 12 and 15
**Verdict:** fail

## The change

- Monuments are free. Each one holds one puzzle, opens at the return its puzzle's units are learned, and opens the puzzle with it.
- D_j, the sizes input and the saving logic are gone, except under `monumentCheck`'s probe.
- `monumentCheck` prices each monument in two ways:
  - at one level's price due then (d·Y_ref);
  - at the reference's coins on hand then.

  It refuses if either gives a smaller budget than leaving the monument free.

## Checked against the governing text

- **Free opening.** The run buys the monument at its `opens` return, and its puzzle opens there.
  - The test shows the coins are identical to the same town without the monument.
  - A monument opening after t_c is still refused, as Rule M requires.
- **The probe prices.** They match §4c:
  - `d * income()` at the opening, before that return's purchases;
  - `coins` at that moment.
- **Checks:** `tsc --noEmit` is clean, and `vitest` passes 64 of 64.
- **The check's test is not independent.** It computes the same `levelFactor` calls the check makes and compares them, so it reproduces the check rather than testing it.

## What I saw

![A blank game screen: the whole page fails to render for a played town after a monument and its puzzle are added to the course](img/game-review-18-blank.png)

- **The setup.** I rendered the game with the stub content plus a coin input, through a scratch entry point outside the repo:
  - a 30-day reference path;
  - ℓ_max = 12;
  - one ordinary puzzle open from day 0, and one monument opening at day 20 with its puzzle.

  The injected save is a played town that had bought levels up to 7 under the same course without puzzles. That is the town a player keeps through content growth under rule 15.
- **What happened.** The schedule refuses on this course (the inner step's falling iterates, game review 17). So ℓ_max drops to 1 and `k` is undefined.
- The page is blank. The console shows one error, `Error: no level factor k`, thrown from `coins.ts` `base()` for each building above level 1.

## Would I be proud of it?

No. Adding a monument to a course can leave a player's town on a blank screen. Where the town does load, a schedule refusal raised only by the monument check's probe reads as if the course's own calculation had failed.

## Findings

1. **`monumentCheck` passes a probe's refusal on as the schedule's refusal, unlabelled, even when the free calculation succeeded.** (§4c refuses only "if either gives a smaller budget".)
   - Measured on the test suite's own `town` path, with a monument whose puzzle opens on days 3, 10, 20, 30 and 38.
   - With the monument opening at day 3:
     - the free calculation returns F = 1.528747;
     - both probes refuse inside `levelFactor` ("the budget iterates do not rise and settle…").
   - `coinSchedule` then refuses the whole schedule with that message. Nothing says it came from pricing the monument. Day 30 behaves the same way (free F = 2.419673).
   - A probe that cannot be computed is not a smaller budget. A probe with Σa_p ≥ 1 has no finite budget, so its budget is larger, not smaller.
   - Fix: catch the probe's refusal. Treat "no finite budget" as not smaller. Report any other probe refusal labelled as the monument check's, with the monument and the price.
2. **A town with levels above 1 crashes the game when the schedule refuses** (`coins.ts` `base()`, "no level factor k"; shown above).
   - The throw predates this change (743e0705). This change adds a new refusal path, `monumentCheck`, and makes the crash reachable through ordinary content growth: adding a monument and its puzzle keeps the town under rule 15, and can make the calculation refuse.
   - A refused schedule must leave a town with bought levels playable. How it does that is the builder's choice within note 85. One option is to keep the coin side hidden and count the levels as given.

## Handed on (not counted toward this verdict)

- **Note 88 Prop. 5 fails on the test suite's own monument path.**
  - The path: the `withMon` path in `coin-schedule.test.ts`, with the monument at day 20.
  - Free: F = 1.757469.
  - Priced at one level: 1.750178.
  - Priced at coins on hand: 1.751972.
  - Both priced budgets are smaller, so the check refuses and that course gets no schedule. The test passes because it takes its "smaller" branch.
  - The note says the finite comparison "is a check, not a proof". Here the check finds the proposition false on the first path it was run on. A diverted price lowers d and the budget with it.
  - Which price Prop. 1 then picks is the note's question, not the tool's.
- The inner step still refuses on falling iterates. Note 88 §4d answers that, and the code does not implement §4d yet. Most of the refusals above will change when it does.
