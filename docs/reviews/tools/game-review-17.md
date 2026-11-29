# Tool review 17: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 0ea2b96e, files at 0ea2b96e: `game/src/core/coin-schedule.ts`, `game/src/core/coin-schedule.test.ts`, `game/src/core/coins.ts`, `game/src/core/coins.test.ts`, `game/README.md`
**Governing:** note 88 §§4, 4a, 4b; decision 2026-11-27 "Coin budget and level factor from the completion, leave-one-out and balance rules" (as amended); decision 2026-11-26 "Coin levels per building, priced on the reference path, and puzzle bonuses summed" (as amended); Anthony 2026-11-27 00:36 (vision §6); CLAUDE.md rules 12 and 15
**Verdict:** pass

## The change

- `coin-schedule.ts` now has one function per step of note 88 §§4a–4b:
  - `spacing` finds d by bisection in log d, to adjacent doubles;
  - `leaveOneOut` gives a_p = (δ₊ − δ₋)/(I_p + δ₊);
  - `innerBudget` runs Φ from F = 1 until it settles exactly;
  - `levelFactor` iterates k = F*^(1/(ℓ_max − 1)) from 1.
- ℓ_max is a content input.
- `coins.ts` lets the player pick each level's flourish (`looks` in the save). Price and production depend only on the count.

## Checked against the governing text

- **The formulas match the note.**
  - a_p is note 88 §4a's (h − δ₋)/(I_p + h), with h = δ₊.
  - I_p is ∫ X dt / X_c over [o_p, t_c), taken over base production, without F.
  - B̄_p = a_p·F_max and F_max = 1/(1 − Σa_p).
  - k = F_max^(1/11) at ℓ_max = 12 (§4b).
- **The refusals match the note.**
  - The finish must be ordered as d, checked over every pair evaluated.
  - The iterates must rise.
  - Σa_p ≥ 1 refuses, listing the puzzles latest first with each one's a_p.
  - Rule B′'s ceiling refuses, and Rule B′ is checked at the result.
  - d > δ₋ and k = 1 without puzzles are reported, not returned silently.
- **The builder's reading of the finish.** The builder reads "buys its last level at t_c + δ₋" as the largest d that finishes by then. I accept it. Finish times move in whole returns, so equality need not exist, and the largest d that finishes by then is the latest finish the tail allows. The test checks both sides: d finishes by t_c + δ₋, and the next double above it does not.
- **Nothing is typed.** The tests' K and LMAX are labelled test inputs.
- **Flourish picks.**
  - `buyItem` refuses a pick that is repeated, out of range, or given on the opening.
  - The test buys the picks in both orders and gets the same coins and the same production.
  - `looks` is a player choice that no content can derive, so it may sit in the save (rule 15). No migration was written for it.
- **Checks:** `tsc --noEmit` is clean, and `vitest` passes 62 of 62.

## Trying to break it

I ran `coinSchedule` on six reference paths of the shape note 88 quantifies over:

- daily returns over 30 to 120 days;
- a building every 1 to 3 days;
- m̄ rising from 0.6 to 1;
- 0 to 4 puzzles, opening early or near the end;
- ℓ_max = 12.

The probe is `probe88.ts`, with `trace88.ts`, in my scratch folder.

| Path | Result |
|---|---|
| No puzzles, 60 days | k = 1, d ≈ 0.40 days (below δ₋), twelve prices, gates from L. Reported as having no puzzles |
| Puzzles at days 10 and 55, or 58 and 59 | Refused: Σa_p ≥ 1, listed latest first, as §4a requires |
| Every path whose puzzles fit (days 10 and 30; 5; 10, 40 and 80) | **Refused: "the budget iterates do not rise and settle"** |

In the last row, the code is right to refuse. The note's monotonicity assumption fails on these paths. See Handed on.

## What I saw

![A played town with three built houses, each ringed by its workshop and the flourishes bought in the player's order, with a coin marker above each house whose next level is affordable](img/game-review-17-town.png)

- The town was rendered with the stub content plus a coin input: a 30-day reference path, no puzzles, ℓ_max = 12. A played save was injected, with flourishes bought in the order 3, 1, 7, 2, 5, 4.
- Three houses carry the 🏭 workshop and five or six flourishes each, in the order bought.
- A 🪙 marker sits above every house, because its next level (808 🪙) is affordable from the 1,576 🪙 held.
- The counter reads "1,576 🪙 · +59 🪙 an hour · 📚 8".
- No console errors.

The schedule behind this screen is the computed one: twelve levels, prices from d·Y_ref, and gates from L. With puzzles it would not render, for the reason under Handed on 1.

## Would I be proud of it?

Yes, of the code as an implementation of its note. Every step is one function with its refusal, and nothing is typed. I would not be proud of the calculation's current outcome, which refuses on every course with puzzles I tried. That is the note's step to fix, not this tool's, so it is handed on.

## Findings

None against the tool. It implements the note's steps and refusals as written, and every refusal I reached names its reason.

## Handed on (not counted toward this verdict)

1. **Note 88 Prop. 4's inner step: on every probe path whose puzzles fit, Φ falls in F, so the calculation refuses and no schedule with puzzles is produced.**
   - Trace at k = 1.0486, with puzzles at days 10 and 30 over 60 days:
     - F₀ = 1 gives a = (0.19588, 0.22758) and F₁ = 1.734511.
     - The run at F₁ gives a = (0.19511, 0.22658) and F₂ = 1.729180.
     - F₃ = F₂ exactly.
   - So the iteration settles in one step, but from above.
   - The cause: the puzzle bonus speeds the reference's purchases, so base production X climbs earlier. That raises I_p and lowers a_p. This is the opposite of the case the note assumed ("a larger F lowers every I_p").
   - The same happens at k = 1.02 (1.705817, then 1.704772), and on the 30-day and 120-day paths.
   - The code refuses as §4 tells it to. The fix belongs in the note, for example by allowing a fixed point approached from above, with whatever check makes it the least solution. The note's author should decide it. Until then, every course with puzzles shows no coin side.
2. **decisions.md, the 2026-11-27 entry's "The calculation" bullet** still describes the outer step by breakpoints of ℓ_max. Its own "Balance (c)" amendment and note 88 §4b replaced that with the fixed-ℓ_max iteration that the code implements. The bullet should be struck or pointed at §4b.
