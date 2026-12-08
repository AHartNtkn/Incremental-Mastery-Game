# 84. Coin investments under the knowledge ceiling: what property I can hold

**Now:** Superseded by note 161 (2026-12-08 index correction): its design is gone, and its property I was required in every reachable state, a framing note 166 withdraws. The status below is the note's history.

**Status:** research (Claude, 2026-11-26). Prop. 1 stands and is used by note 85; I′, R5 and R6 are superseded by note 85 (decision 2026-11-26 "Coin levels per building, priced on the reference path, and puzzle bonuses summed"), which replaces the town-wide design they refine. Governs: Gating of coin investments against goals, opening prices and the goal ladder ratio (refines note 82). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Tool review 15 of the game (`docs/reviews/tools/game-review-15.md`, finding 1) found that game/README.md choice 14's thresholds let a reachable state below the ceiling have an open goal and no open investment at M ≈ 0, so none of note 82's cases (a), (b), (c) of property I(θ, η) holds. It asked for a gating rule under which I holds whenever an open goal is unbought, or a note settling the conflict with note 76's D3 if no gating can. Finding 2 found that openings (the one additive coin purchase) can lengthen the wait. This note shows that the conflict is real (§1), states the strongest property that can hold in its place (§2), derives the two rules that give it (§3), and states what it cannot enforce (§4).

**Inputs.** Note 76 (D3: every side line reaches its ceiling with finitely much side currency, every level gated by L; §4 item 7). Note 82 (§1 property I(θ, η); R1 prices b · Î^β; R2 the ladder condition b_c/b_G ≤ θ − k^(β−1) and Prop. 2's W'/W formulas; R4 the h-hour rung; Prop. 4 scale-freedom; §6). game/README.md choice 14 (a town-wide workshop ladder with factor k; per-building openings; flourish levels ℓ = 1..F on every built building with bases b_G · r^(ℓ−1); step thresholds Λ · q^(j−1), workshop level ℓ at step ℓ − 1, flourish level ℓ at step ℓ).

## 1. The conflict

**Proposition 1 (no finite investment supply gives I everywhere below the ceiling).** Under D3, at any knowledge L only finitely many investment levels are open. Let a player buy every open investment before any goal (each is affordable eventually, since income is positive once a workshop is open). In the state just after the last purchase, M = 0, an open goal is unbought, and no investment is open: (a) fails since G > 0, (b) fails for want of an investment, and (c) fails since (G − M)/G = 1 > η. This state is reached by every gating rule that satisfies D3. ∎

It is not an edge case. By note 82 Prop. 2, at M̃ = 0 an open investment shortens the wait (W'/W ≈ k^(β−1) < 1), so a player who minimises the wait to the cheapest goal buys every open investment first and arrives in exactly this state. Tying the supply of investment levels to the number of goals (one level per goal unlocked) moves the state but cannot remove it, and it makes income grow as k to the number of goals, n · F, which drives every wait toward note 82 Prop. 1's one-tap collapse. So I(θ, η) as stated is not attainable under D3. Note 82 §1 named the ceiling where every open goal is bought; there is a second one.

## 2. The property that can hold

Call a state below the goal ceiling an **investment ceiling** when every open multiplicative (workshop) level is bought, whether or not openings remain: an opening's factor f = (n + 1)/n can lie below the one R2 needs, so it cannot carry case (b) (with 6 buildings open, f = 7/6 gives W'/W = 0.948 > θ under R6), and R5's bound below holds with any buildings left unopened. There, as at the goal ceiling, a learning action is what reopens the side (only L opens the next investment level, D3). What a design can still control is how long the player waits there for the cheapest open goal. Note 82 R4 already sets the scale of a wait worth having: h hours of income at the start of the game with full memory.

**Property I′(θ, η, h).** In every reachable state:

1. below the goal ceiling and not at an investment ceiling: note 82's (a), (b) or (c);
2. at an investment ceiling: the cheapest open goal costs at most h hours of the current income when every opened building's amplifier is at least its value at the start (m ≥ log(1 + S0), full memory), and a learning action opens the next investment;
3. at the goal ceiling: note 82 part 2.

Part 2 replaces the unattainable case of I by the one bound R4 already gives at the start of the game. Note 82's (c) let the player wait out at most a fraction η of a goal; part 2 lets them wait out a whole goal, but never more than h hours of full-memory income, at any depth.

## 3. Rules

**R5 (the goal ladder is no steeper than the investment ladder).** With choice 14's steps, at step s (Λ q^(s−1) ≤ L < Λ q^s) the workshop can reach level s + 1 and flourishes level s. At an investment ceiling the workshop is at level s + 1, so with n ≥ 1 opened buildings Î = n · u0 · k^s and the income is Y = Î · m̄ with m̄ the mean amplifier. The dearest open flourish costs b_G r^(s−1) Î^β, so the cheapest open goal waits at most

  W ≤ b_G r^(s−1) Î^(β−1) / m̄ = [b_G u0^(β−1) / m0] · (r k^(β−1))^(s−1) · k^(β−1) · n^(β−1) · (m0 / m̄),

with m0 = log(1 + S0). The bracket is R4's start wait, h hours (one opened building, Î = u0, level-1 flourish). The last two factors are at most 1 for n ≥ 1 and m̄ ≥ m0. So part 2 of I′ holds at every step s exactly when

  r ≤ k^(1 − β),

and then W ≤ h · k^(β−1) at every investment ceiling. A steeper ladder (r > k^(1−β)) makes the wait at the investment ceiling grow geometrically with the step, which is the dead stretch review 15 saw. The flourish ladder's ratio is therefore not a free stopgap: it is bounded by k^(1−β). Within the bound the steepest choice, r = k^(1−β), is taken: it keeps the wait at every investment ceiling level with the first (each step's dearer goal is matched by the step's workshop level), and any smaller r only makes later flourishes cheaper relative to income, toward note 82 Prop. 1's collapse. At note 82's example (β = 1/2, k = 2), r = √2.

Part 1 of I′ is note 82's own analysis: away from an investment ceiling the workshop's next level is open, and R2 gives (b) from M̃ = 0 to M̃* and (c) beyond. Part 3 is D3.

**R6 (an investment costs in proportion to the logarithm of what it multiplies).** An opening adds one building's base production U to Î, a factor f = (n + 1)/n on Î with n buildings open. Choice 14 priced it like a workshop level (factor k), so for large n it cost the same and bought almost nothing, and W'/W at M̃ = 0 rose above 1 (review 15 finding 2). Price every investment that multiplies Î by f at

  b(f) = b_c · ln f / ln k  (times Î^β, R1),

so a workshop level (f = k) costs b_c as before. At M̃ = 0, with the new building's amplifier equal to the mean, note 82 Prop. 2 gives W'/W = g(x) = (b_c/b_G) · x / ln k + e^((β−1) x) with x = ln f. g is convex, g(0) = 1, and g(ln k) = b_c/b_G + k^(β−1) ≤ θ < 1 by R2. So g(x) < 1 for every 0 < x ≤ ln k: an opening never lengthens the wait from a fresh purchase while f ≤ k, which holds for every paid opening when k ≥ 2 (the first paid opening has f = 2; the first opening of all is free, Î = 0). Every investment then buys the same shortening per doubling of production, whatever its size. R6 amends note 82 R1, where b is an item's authored base: an opening's base now depends on the state through f. The first opening's price is 0 by R1 (Î = 0) and needs no factor.

## 4. What this cannot enforce

- **Uneven memory.** R6 assumes the opened building's amplifier m_j equals the town mean. A newly built building starts at log(1 + S0), below a mature town's mean, so its opening adds less income than R6 assumes and can lengthen the wait. The buy button shows W → W′ at the current income (note 82 §5a), so the player sees it. Workshop levels are exact (note 82 Prop. 4).
- **Lapses.** Part 2's bound needs m̄ ≥ log(1 + S0). Lapses can lower a unit's stability below S0, and an overdue review sags m; both lengthen every wait by m0/m̄, as note 82 R4 already says of neglect, and a passed review restores it.
- **Unopened buildings.** The bound uses n ≥ 1 opened buildings; a player who leaves buildings unopened forgoes the factor n^(β−1) but is never above the bound.
- **How long investment ceilings last.** That depends on how fast L crosses the next step, the threshold spacing q that note 82 §4 leaves to playtest.
