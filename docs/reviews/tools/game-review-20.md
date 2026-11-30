# Tool review 20: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 7693b2b9, files at 7693b2b9: `game/src/core/coin-schedule.ts`, `game/src/core/coin-schedule.test.ts`, `game/src/core/coins.ts`, `game/src/content/schema.ts`, `game/src/ui/App.tsx`, `game/src/ui/CoinShop.tsx`, `game/content/stub-dag.json`
**Governing:** note 88 §4c (Rule M″) and §4d as adopted (05c1706, bca7f02); decision 2026-11-26 "Coin levels per building…", Rule M as amended; note 88 §4b (ℓ_max is content); game review 19; CLAUDE.md rule 12
**Verdict:** pass

## Review 19's findings

- **F1 (struck Rule M′): fixed.**
  - Each monument's price C_j = X(o_j)·δ₋ is fixed when it opens.
  - The reference saves for it, buying only free levels meanwhile, and its puzzle opens when it is bought.
  - `monumentRefusal` refuses when d·Y_ref(o_j) ≥ C_j, naming the monument, d and F_ref(o_j). It also refuses a purchase later than o_j + δ₋.
  - Checked on the tests' `town` path with the monument at day 3 and at day 20. Both are refused by name: d = 1.280 and 1.316, F_ref = 1.262 and 1.315, level 403 against C = 249, and 1,699 against 981. That is note 88 §4c's predicted outcome for this town, d > δ₋.
- **F2 (minutes on the load path): open, not failed.**
  - At this commit no content package carries a reference path. `coinSchedule` gets the stub's flourishes and no path, so it returns the openings at once.
  - The calculation is moving to the game pipeline's coin-schedule stage (9ab4b53a), which game-constants builds. App switches to the stage's output when it lands.
  - No ordinary use reaches the slow path now (note 87 R1). I will check the switch when that stage is reviewed.

## Checked against the governing text

- **§4d's inner map is per puzzle:** T(F) = max_p 1/(1 − a_p(F)/s_p). It refuses when a_p reaches s_p.
- **The shares are iterated to their fixed point.** s⁰ comes from the no-bonus run, and s^{i+1} = a(F_i)/Σa. It stops when they are exactly unchanged and refuses on a cycle.
- **The published split is the settled one:** B̄_p = (F − 1)·s_p. This answers review 19's note about the split.
- **C_j.** The code takes X before the return's purchases. Purchases while saving are free, so X can only rise over the return and C_j is not above the coins the return earns. That errs on the side of the "one session" bound, and I accept it as the reading.
- **ℓ_max comes from the content.** It is the length of `DagFile.flourishes`, which the stub declares (12). The panel draws the same list. No count is typed in the code.
- **Checks:** `tsc --noEmit` is clean, and `vitest` passes 79 of 79.

## What I saw

![A building panel offering the five unbought flourishes from the content's list at one price, beside houses ringed by the flourishes bought](img/game-review-20-flourishes.png)

- **The setup.** The stub content, whose DAG file now carries the twelve flourishes, plus a 30-day no-puzzle reference path, through my scratch entry point. The played town is the one from the earlier reviews.
- **What renders.**
  - The panel reads "Next upgrade, pick one: 808 🪙 · +0 🪙 an hour", over the five unbought flourishes: Planters, A birdhouse, A footbridge, A tower, A rainbow arch.
  - The houses carry the workshop and the picked flourishes, now from the content's list.
- No console errors.

## Would I be proud of it?

Yes. The monument rule is the one in force, every refusal names its reason, and the line of levels comes from the content. The one open item, computing the schedule at build time, is under way in its own stage.

## Findings

None.
