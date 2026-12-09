# 119. The ε of a puzzle's bonus

**Status:** research (Claude, 2026-12-01; restated 2026-12-08 under note 166). Open: only question 3 of
§4 remains. Leave-one-out is judged for the typical player, at the curated best, so the overshoot of a player
who beats the curation no longer enters the budget (§2) and questions 1 and 2 are withdrawn. The budget of
notes 85 and 88 that this note leaned on is itself superseded by note 161. Governs: ε of B_p(g);
`game/src/core/puzzles.ts` `puzzleBonus`; `interfaces/src/library/puzzle.ts` `epsilon`. Until it is
settled ε stays a chosen input of each puzzle.

**The question.** Each puzzle pays

  B_p(g) = B̄_p · log((1 + ε)/(g + ε)) / log((1 + ε)/(g_best + ε)),

with g ∈ [0, 1] the puzzle's hypervolume gap (g = 1 at the reference
point, g = 0 at the ideal point), g_best the gap of the curated best and
B̄_p its pay there (note 85 §1, note 88 §4). Only 0 < ε ≤ g_best is fixed.
Which ε do the design's constraints call for?

## 1. The constraints that bear on ε

From design.md Part A and the notes that derive the bonus from it:

- **A9, strict.** "the better the solution, the higher the rate of
  return": B_p strictly decreasing in g on [0, 1]. Any ε > 0 meets it.
- **A9 and note 76 Prop. 8, bounded.** The rate is bounded at the ideal
  point. Any ε > 0 meets it; ε = 0 does not.
- **Note 82 R3, "each halving of the gap pays the same"** (a premise
  declared there, from A8's "always some incentive to build them up",
  M10). Exact only at ε = 0.
- **A8 (b), leave one out**: a player with "a really good score on all but one of the puzzles" cannot buy
  everything without an unreasonable wait. It is a statement about the typical player (note 166 §1), so it
  is judged with every other puzzle at the curated best.
- **A8 (c), balance in the limit**, read at the curated best (note 88 §4):
  ε does not enter.
- **Note 85 Prop. 1** prefers the least budget F_max that meets (a)–(c).

## 2. What ε does, worked out

Two quantities move with ε, in opposite directions.

**The overshoot** ρ(ε) = B_p(0)/B̄_p = log((1 + ε)/ε) / log((1 + ε)/(g_best + ε)),
the most a player who beats the curation can earn from the puzzle,
relative to its budgeted pay. It falls as ε rises and is least at
ε = g_best.

**R3's error.** The pay for halving the gap from g to g/2, relative to
the exact log scale, is log((g + ε)/(g/2 + ε)) / log 2. It tends to 1 as
ε/g → 0.

| g_best | ε | ρ(ε) | halving pay at g = g_best | at g = 4·g_best |
|---|---|---|---|---|
| 0.1 | 0.1 | 1.41 | 0.42 | 0.74 |
| 0.1 | 0.01 | 2.08 | 0.87 | 0.97 |
| 0.1 | 0.001 | 3.01 | 0.99 | 1.00 |
| 0.02 | 0.02 | 1.21 | 0.42 | 0.74 |
| 0.02 | 0.002 | 1.63 | 0.87 | 0.97 |

**The overshoot is a reward, not a breach.** A player who beats the curated best on the other puzzles earns
up to ρ(ε) times their budgeted pay, and so finishes buying sooner even with one puzzle missing. That is the
player who "perform[s] extremely well" and ends ahead, which the project lead said is not a problem to prevent
(2026-12-08 15:57; note 166). So (b) is met at the curated best for every ε, and ε does not enter the budget.

## 3. What is left to decide

With (b) judged at the curated best, every constraint of §1 is met by every ε in (0, g_best] except R3, which
improves as ε falls, and boundedness, which needs ε > 0. On [0, 1] that has no least element: R3 alone pushes ε
toward 0 without reaching it. What settles it is how R3 is read on the gaps a solution can actually reach
(question 3), since those are finitely many and bounded away from 0 except at the ideal point.

## 4. The remaining question

Given a puzzle's metrics, each with worst and ideal values and its resolution (the least nonzero change a
solution can make), and its curated best g_best: if R3 ("each halving of the gap pays the same") is stated on
the lattice of gaps a solution can reach rather than on [0, 1], what bonus function meets it exactly there and
is bounded at the ideal point? An answer replaces B_p's formula in `game/src/core/puzzles.ts` and removes
`epsilon` from the puzzle's chosen inputs. Questions 1 and 2 of the earlier statement (an ε for which (b) holds
for a player who beats the curated best, and the budget that counts that overshoot) are withdrawn: note 166.

**Known.** Notes 76 (Prop. 8, hypervolume), 82 (R3), 85 (§1).
