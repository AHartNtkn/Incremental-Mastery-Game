# 124. Coin prices that depend on what the player has bought

**Status:** ask (Claude, 2026-12-01). It is self-contained, so everything
the question needs is stated below. Governs: design Part D item 3, coin
prices in what has been bought.

## 1. The coin economy

A learning game has a town with one **building** per learned topic, about
300 in the first course. A building **opens**, free, when its topic's
first lesson is passed. Buildings open over the whole course: from day 0
to the course's end t_c, about 170 days for a player who passes every
task.

**Coins** are a second currency and accrue continuously in real time.

- **Levels.** Building i has a level ℓ_i ∈ {1, …, ℓ_max}, with ℓ_max = 12.
  It opens at level 1, and the player buys levels 2 … ℓ_max with coins, one
  at a time, in any order across buildings.
- **Production.** Building i produces x_i = u · k^(ℓ_i − 1) · m_i(t):
  - u is the base rate;
  - k > 1 is the level factor (about 1.009 in the first course);
  - m_i(t) ∈ (0, 1] is a memory amplifier set by how well the player keeps
    up that topic's reviews. Coins cannot buy it.
- **Puzzles.** There are a few puzzles. Puzzle p's best score gives a bonus
  B_p ∈ [0, B̄_p]. Town income is

      Y(t) = F(t) · Σ_i x_i,  F = 1 + Σ_p B_p.

- **Gates.** A knowledge index K(t) grows only through learning and never
  falls. Level ℓ can be bought only once K(t) ≥ τ(ℓ).
- **Returns.** Players return every δ days, from δ₋ = 1 to δ₊ = 7. Coins
  accrue between returns, and purchases happen at returns.

**The reference player.** This is one fully specified deterministic
player:
- it passes every task;
- it studies a fixed daily budget and returns daily;
- it holds every puzzle at its best score;
- it buys every level that is open and affordable at each return, cheapest
  first.

Its income Y_ref(t), its opening times and the time t_ℓ at which it buys
its first level ℓ are all known numbers, computed from the course.

**Today's price rule ("Rule S").** Level ℓ costs p(ℓ) = δ₋ · Y_ref(t_ℓ),
one day of the reference's income when it reaches ℓ. The price is the same
on every building and does not depend on what this player has bought.
The gate is τ(ℓ) = K_ref(t_ℓ − δ₊).

## 2. The rules any coin price must meet

These are the designer's own, quoted:

- **(a) Completion.** Everything is bought at about the time the content
  is over, and "you generally cannot purchase everything before them, not
  without waiting an exceptionally long period of time".
- **(b) Leave one out.** "If you have a really good score on all but one
  of the puzzles, you should not be able to afford everything in a
  reasonable amount of time, even if you have everything else unlocked."
  "Reasonable" is δ₊ = 7 days.
- **(c) Balance.** In the limit, with everything bought and every puzzle
  at its best, levels and puzzles are of equal importance:
  k^(ℓ_max − 1) = F_max.
- **(O1) No artificial waiting.** At every return, some open coin item is
  affordable.
- **(P) Prices in what has been bought.** "Make each subsequent upgrade
  exponentially more expensive based on what's already purchased ... this
  can also influence upgrades for other parts of town ... a uniform cost
  multiplier for subsequent upgrades based on what's already been
  purchased."
- **(Q) Upgraded buildings pay more, new ones less.** "When I buy a new
  building, I should be able to immediately buy several of its upgrades ...
  upgrade penalties apply more to buildings that are already upgraded ...
  outpaced somewhat by ... an implicit discount ... for new buildings."
- **(D) Learning never makes coins dearer.** No lesson, review or opening
  may raise any coin price.

Under Rule S, (a)–(c) and O1 hold for the reference player and for every
player at least as rich as it at each point of the course. Rule S meets
(Q) through its per-level prices, and meets (D). It does not meet (P).

## 3. What is already known about one candidate

The candidate is p_i(ℓ) = b(ℓ) · (I/J)^β, with:
- I = I₀ + Σ_i u(k^(ℓ_i − 1) − 1), the production bought with coins
  (openings excluded);
- J a normalising denominator taken from the reference;
- 0 ≤ β < 1.

1. **What I does.** Openings and memory never move I, so (D) holds and an
   opening always shortens waits.
2. **The investment threshold.** An upgrade raises I by d and income by
   m_j·d. It shortens the wait for a fixed target, from a zero balance, iff

       β < log(1 + m_j·d/Y) / log(1 + d/I).

   This is not every β < 1. For example, with ten level-1 buildings,
   u = I₀ = 1, k = 2 and m = 1, the threshold is about 0.1375.
3. **Matching the reference needs a denominator per transaction.** One
   denominator per level cannot reproduce Rule S on the reference for
   β > 0. The reference buys the same level many times, at different I.
   Matching needs J to be the reference's I at its corresponding
   transaction.
4. **Level prices can fall.** p(ℓ + 1)/p(ℓ) = (b_{ℓ+1}/b_ℓ)(J_ℓ/J_{ℓ+1})^β
   can be below 1.
5. **No β covers every player.** Two players can need disjoint ranges of
   β, so no greatest set of covered players need exist.
6. **The tail.** From a common state, Rule S can replay any positive-β
   completion trace whose targets all have I/J ≥ 1, at no greater price.

## 4. My own derivation, as far as it goes

- **Index transactions, not levels.** Let U be the number of levels this
  player has bought town-wide, and price its (U + 1)-th purchase by the
  reference's income at the reference's (U + 1)-th purchase:

      p(U + 1) = δ₋ · Y_ref(t^ref_{U+1}).

  This is the per-transaction denominator that item 3 requires. On the
  reference it equals Rule S's price at every purchase. It is exponential
  in what has been bought (P), because Y_ref grows by about k with each
  level bought. It ignores which building is upgraded, so it does not by
  itself give (Q).
- **Adding (Q).** Multiply by c(ℓ_i) / c̄, where c is increasing in the
  target building's level and c̄ is the reference's c at the same
  transaction. On the reference, c / c̄ = 1, so (a)–(c) are kept there.
- **What I cannot decide.** Whether there is a c, and any form, that keeps
  (a)–(c) and O1 for players other than the reference. Item 5 says no
  exponent covers everyone, so the question needs a measure of loss and a
  class of players.

## 5. The question

**Class of players.** Every player who passes every task, with:
- daily study of 15 minutes or more;
- returns δ apart, 1 ≤ δ ≤ 7 days;
- puzzle bonuses B_p ∈ [0, B̄_p];
- any purchase policy.

**Loss of a player under a price rule.** Two numbers:
- (L1) the longest run of consecutive returns at which no open coin item
  is affordable (O1 asks for 0);
- (L2) the days after t_c until everything is bought (rule (a) asks this
  to be short).

**Questions.**
1. Among price rules meeting (P), (Q) and (D), whose prices are functions
   of this player's own purchase history and the reference's known
   trajectory, find the rule that minimises the worst L1 and L2 over the
   class, subject to (a)–(c) holding exactly on the reference. If
   L1 = 0 cannot hold for the whole class, give the least worst-case L1
   and L2, and a rule attaining them.
2. Is §4's transaction-indexed rule, with some c, such a rule? If so, give
   c. If not, give the obstruction.
3. Compared with Rule S, for which players in the class does the answer
   to question 1 shorten L2, and for which does it lengthen it?

**What each answer changes.**
- **A rule from question 1.** Coin prices in the game switch to it, and
  the reference-computed numbers stay as they are.
- **§4's rule with a given c.** The game prices by transaction count with
  that c.
- **An obstruction to meeting (P) and (Q) with (a)–(c).** That is a
  conflict between the designer's rules, and it goes back to him with this
  result.
