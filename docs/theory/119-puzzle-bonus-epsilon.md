# 119. The ε of a puzzle's bonus

**Status:** research (Claude, 2026-12-01); open, an ask for the outside
researchers. The stated constraints do not fix ε (§3); the ask is §4.
Governs: ε of note 85 §1's B_p(g); `game/src/core/puzzles.ts`
`puzzleBonus`; `interfaces/src/engine/puzzle.ts` `epsilon`. Until it is
answered ε stays a chosen input of each puzzle (design.md Part B, gaps).
Promoted from the research candidates file (removed 2026-12-07; see git history) §15.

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
- **A8 (b), leave one out** (note 88 §4): a player with "a really good
  score on all but one of the puzzles" cannot buy everything within
  h = δ₊ = 7 days. Note 88 sets the budget B̄_p with every other puzzle at
  the curated best, so the rule is proved for that player only.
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

**The overshoot breaks (b) for a player who beats the curation.** With
the other puzzles above their curated best, the leave-one-out player's
income factor is 1 + ρ·Σ_{q≠p} B̄_q instead of 1 + Σ_{q≠p} B̄_q. At note
85's budget (F_max ≈ 3.3, Σ B̄ ≈ 2.3) and ε = g_best = 0.1 (ρ = 1.41),
note 88's first-order wait w_p falls to about 3.3/(1 + 1.41·2.3) ≈ 0.78
of its value, about 5.5 days against the 7 the rule asks. Note 88 says
the true wait is longer than w_p, so (b) may still hold, but nothing
proves it.

**A rule that removes the conflict, and what it costs.** Setting the
budget of (b) with every other puzzle at its ideal-point pay ρ·B̄_q makes
(b) hold for every player, at any ε > 0. Then the least budget (Prop. 1)
wants ε as large as possible (ε = g_best), and R3 wants ε as small as
possible. With ε at the gap's resolution (the smallest gap difference a
solution can show, which is what grade 4's placeholders use: one move
over the best), R3 holds on every step a solution can take to within the
table's error, and the budget is finite and computable.

## 3. Why the constraints do not decide it

Every constraint in §1 is met by every ε in (0, g_best] except R3 and
Prop. 1, which pull in opposite directions, and (b), which ties ε to the
budget once overshoot is counted. No statement of the project lead's weighs a
closer R3 against a smaller budget, and Part B rules out choosing the
weight ("constants are derived, never judged", 12-01 20:54). So ε is a
research question (CLAUDE.md rule 2), not a value to type.

## 4. The ask (procedure only, rule 9)

Given a puzzle's metrics (each with worst and ideal values and its
resolution, the least nonzero change a solution can make), its curated
best g_best, and note 88 §4's rules (a)–(c) with Prop. 1's least-budget
preference:

1. Is there an ε, as a function of the metrics' resolution and g_best,
   that is optimal for R3 ("each halving of the gap pays the same") on
   every gap a solution can reach, while (b) holds for every player,
   including one who beats the curated best on all other puzzles?
2. If (b) must hold for that player, is the correct budget note 88's with
   the other puzzles at their ideal-point pay (§2), and is the least
   budget then reached at a determined ε, or is the trade-off between R3
   and the budget a genuine Pareto front with no single answer?
3. If R3 is better stated on the lattice of attainable gaps than on [0, 1]
   (halvings that a solution can actually make), what bonus function
   meets it exactly there, bounded at the ideal point?

**What each answer changes.** An ε rule (1) removes `epsilon` from the
puzzle's chosen inputs: `interfaces/src/engine/puzzle.ts` computes it
from the metrics and `curated`. A yes to (2) changes note 88 §4's budget
calculation (`game/tools/coin_schedule.ts`) to count the overshoot,
raising F_max and k. A lattice form (3) replaces B_p's formula in
`game/src/core/puzzles.ts` and note 85 §1. A Pareto front with no single
point means the bonus needs one more stated rule, which would then be put
to the project lead as a rule, never as a number.

**Known.** Notes 76 (Prop. 8, hypervolume), 82 (R3), 85 (§1), 88 (§4,
"the pay beyond the curated best … stays a bounded reward outside the
balance").
