# Theory review: note 88, the puzzle budget, the level factor and monument sizes (review 1)

**Verdict: fail, three findings.** §1 holds as mathematics. Rule B′'s
least fixed point, its existence condition and Prop. 1's monotonicity
all check out. But:

- **VV1. φ is not a Pareto move.** Prop. 3's claim that raising φ
  "raises no coordinate" fails. Raising φ removes levels, and the members
  Rule M is meant to help buy unit-gated monuments as soon as they open.
  So their everything-bought share rises. A toy that carries the note's
  own rules shows it rise from 39% to 58%.
- **VV2. k's formula and its horizon.** The formula 1 + max m̄/m_i holds
  memory fixed over a round of n days, which note 76's memory model does
  not allow. Its stopping requirement, repayment "within its round", is a
  picked horizon, and note 85 declined such a strengthening. So a value
  is still picked.
- **VV3. "Outsized" is dropped.** §1 cites only "best upgrades possible".
  The least budget brings back the defect review 2 of note 85 found
  (PP1): a late puzzle at the curated best is worth about one level on
  one building.

Reviewer: the thread that reviewed note 85 (CLAUDE.md rule 3,
workflow-correction.md W8), not note 88. Reviewed at `d325f3a`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.
Under note 87's rule, each finding shows a contradiction with a cited
text or a run of the note's own rules. No planted input is used.

## What was checked against what

- §§1–3 against note 85 (Prop. 3, Rules S, B, M, Prop. 7, §2 "what k
  is", and its quotation of Anthony at 22:10 and 22:20), note 82 (its
  quotation of Anthony at 21:42), note 76 (Prop. 7,
  m_i = log(1 + S_i)·min(1, R_i/0.9); §4 item 6, unit gates for
  monuments), note 11 §1.4, and the game's memory constants
  (`game/src/core/constants.generated.ts`: S0 = 3.7145, the FSRS W, DIFF,
  S_MAX).
- Rule B′, Props. 1–3 and the D_j split, by hand.
- A toy extending reviews 2 and 3 of note 85. The reference runs at
  λ = 1 over N = 200 buildings with k = 2 and F = 1. Ten monuments open
  by content, one every 20 buildings. The reference follows Rule M
  (saving for each open monument until it is bought, levels otherwise),
  with D_j = φ·(t_{j+1} − t_j) as §2 sets it. Prices are one day of the
  reference's income, gates are L_ref(t_ℓ − 7), and slower members buy
  the cheapest affordable item. It has no memory dynamics. It shows the
  direction of an effect, not its size.

## What holds

- **Rule B′.** B̄_p ≥ c(t)(1 + Σ_{q≠p} B̄_q) gives a monotone map, and the
  least fixed point is reached by iterating from 0. Take the binding time
  t_p for each p. Row p of the resulting linear system sums to
  c(t_p)(P(t_p) − 1), so c(P − 1) < 1 at every t is sufficient. The
  symmetric case at a violating t has no finite solution, so it is also
  necessary. The ceiling on k follows. Right.
- **Prop. 1.** A larger budget moves no price and opens no item. So for
  puzzlers it can only bring full ceilings earlier. The toy agrees: at
  λ = 0.3, F = 3.3 raises the everything-bought share from 39% to 46%.
  Taking the least budget that meets the stated aim is a Pareto move on
  note 11's vector. VV3 is about which aim.
- **The 22:20 reading.** "Several" read as "more than two" is the
  ordinary sense of the word, and a new building's catch-up (about
  p(ℓ)/(g − 1) in all, with g ≥ 2) is within a day of income. The
  reading holds. Prop. 3's use of it is VV1.
- **Monument puzzles from their purchase**, and **the refusal reporting
  the moments where k and Rule B′ conflict**, are consistent with note
  85.

## Findings

**VV1 (raising φ raises the everything-bought share). Must fix.** Prop. 3
argues that raising φ "turns some returns with everything bought … into
returns with a monument open and unaffordable", that "nothing else in
the vector rises", and that ℓ_max "falls about in proportion to 1 − φ".
The third clause defeats the first two.

Monuments open by units (note 76 §4 item 6, kept by note 85 Rule M). So
they open only when content arrives, and they are priced D_j days of the
reference's income. The members whose ceilings φ is meant to cover are
richer than the reference per lesson by about κ (note 85 Prop. 7). They
can afford a monument when it opens, so it covers few of their returns.
Meanwhile the levels that φ removes are L-gated, and those are what
those members buy ahead with. Fewer levels means they reach ℓ_max sooner.

The toy (k = 2, ten monuments):

| φ | ℓ_max | λ = 0.5: everything bought | λ = 0.3: everything bought | λ = 0.3: a purchase |
|---|---|---|---|---|
| 0 | 10 | 15% | 39% | 45% |
| 0.2 | 9 | 28% | 50% | 39% |
| 0.4 | 9 | 15% | 39% | 40% |
| 0.6 | 8 | 36% | 58% | 35% |

The monument-wait column (a monument open and unaffordable) is 0–1% for
every slower member at every φ. They buy each monument as it opens. So
raising φ raises α, the share with everything bought, for the slower
members, and lowers their purchase days. That is the direction Prop. 3
says cannot occur. The steps follow ℓ_max's integer drops. That is
expected, and it is why "about in proportion" cannot be argued away.
Prop. 3's rule, "the largest φ such that ℓ_max − 1 ≥ 3", therefore has
no basis in the vector. The vector, if anything, points to φ = 0.

To pass, φ needs a derivation that accounts for both effects: monuments
covering returns, and levels removed. Or the note should show that
under the class simulator the cover outweighs the loss. The toy says it
does not when monuments are unit-gated and priced on the reference.

**VV2 (k's formula, and its horizon is picked). Must fix.**

- *The formula holds memory fixed for a round, and memory moves.* Prop.
  2 equates (k − 1)·x_i·n·δ₋ with the price δ₋·Y, which treats x_i as
  constant over the round. But a round is n·δ₋ days: 200 days late in a
  200-building course. Under note 76 Prop. 7, m_i = log(1 + S_i) for a
  held unit, and S grows at each review. With the game's constants
  (S0 = 3.7145, DIFF = 5, reviews at R = 0.9), a new unit's S goes
  3.7 → 14.4 → 49 → 147 at about days 4, 18 and 67, so m_i goes
  1.55 → 2.73 → 3.91 → 5.0. Frontier buildings do not "differ only in
  memory" in a fixed way. The newest building, which reaches the
  frontier within days through the catch-up discount, has the least m_i
  and the fastest-growing one.

  Taken at the moment of purchase, as written, m̄/m_i late in the course
  is about 4.5/1.55 ≈ 2.9 (a uniform spread of unit ages over 200 days),
  so k ≈ 3.9, not 2. Taken over the round, which is what "returns its
  price before the next level falls due" means, the integral is far
  larger, and k comes out much lower. The note's "with equal memory that
  is k = 2" illustrates a case the memory model never produces. The
  formula must be the integral of x_i over the round, from the reference
  path's m_i(t). The constant-memory ratio is wrong either way.

- *The horizon is picked.* The stopping requirement is that a level
  "returns its price before the next level on its building falls due".
  Anthony's 21:42 words are "always some incentive to build them up …
  regardless of what state they might be in". Any k > 1 gives some
  incentive: a level always adds income. Note 85 §2 says so in terms: "I
  holds through O1, whatever k is". It also dropped note 82's θ as "a
  strengthening … no objective asked for". Payback within one round is
  the same kind of strengthening, with the horizon chosen. Others fit the
  words as well: payback within δ₊, within the course, or before the next
  monument. Prop. 2 shows the vector pushes k down. Without a sourced
  horizon the descent has no floor above 1, so the objectives do not fix
  k, which is the A4 "infinite or ties" exit. Source the horizon, or say
  that k is not determined and what input would determine it. Under
  Anthony's 23:08 rule, a horizon chosen for the computation is a
  picked value.

**VV3 ("outsized" is dropped from the puzzle budget). Must fix.** Note
85's question quotes Anthony at 22:10: puzzles should have "an outsized
effect … the best upgrades possible". Review 2 of note 85 (PP1) showed
that the least scale meeting "best" misses "outsized". There a late
puzzle at the curated best was worth about one level on one building,
about one day of coins. Note 85 then set κ for "outsized". Note 88 §1
cites only "best upgrades possible" and returns to the least budget, so
Rule B′ gives late puzzles B̄_p ≈ c(t) ≈ (k − 1)/n, the PP1 case. Either
show that "outsized" adds nothing to "best" and say what that means for
a late puzzle, or bound the budget below by it. If it is bounded below,
Prop. 1's Pareto descent stops there, not at Rule B′.

## Common-sense look

- **A puzzler.** Back to review 2's complaint. A record solution to a
  late puzzle is worth about one building's level, one day of coins. If
  k comes out near 4 (VV2), that is somewhat more, but the shape is the
  same: small and shrinking as the town grows.
- **A slow learner.** Monuments were meant to fill their quiet stretches.
  Under unit gates and reference pricing they buy each monument the day
  it opens, and the larger φ is, the sooner they run out of levels. The
  rule meant to help them makes their game quieter.
- **The fastest player.** Fine at any φ. It saves for each monument and
  buys a level a day otherwise.
- **The end.** Unchanged and fine. No tail, by note 85 Rule M.

## What a passing version needs

A φ rule that accounts for the levels it removes as well as the returns
monuments cover, or a measurement showing the net (VV1). k from the
integral of x_i over its horizon, and a sourced horizon or a stated "not
determined" (VV2). "Outsized" read and either shown redundant or used
as the budget's lower bound (VV3).
