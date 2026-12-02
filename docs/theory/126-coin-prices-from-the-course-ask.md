# 126. Coin prices from the course alone, with guarantees for every player

**Status:** ask (Claude, 2026-12-02). It is self-contained, so everything
the question needs is stated below. Governs: design Part D item 3 and Part
C: coin prices, gates, the puzzle budget and the level factor, without a
reference player.

## 1. The game, as far as this question needs it

**The course.** A learner studies a fixed course of N topics, N = 283 in
the first course. The topics form a directed acyclic graph: a topic can be
learned once every topic it requires has been learned. In the first course
the longest chain of requirements has 3 topics. Each topic is learned by
one lesson of L_i standard minutes (3.3 to 103.4; the sum over the course
is about 2531 minutes, 42 hours). After it, the topic is reviewed on the
memory schedule below. There is no limit on lessons a day.

**Players.** The class this question is about is every player who:
- passes every lesson and every review;
- finishes the course (passes its last lesson) at any calendar time T
  after starting, from T₋ ≈ 2 days (every lesson back to back) with no
  upper bound; how it spreads its lessons over that time is free;
- returns every δ days, 1 ≤ δ ≤ 7, and does each review at the first
  return at or after the moment it falls due;
- learns the topics in any order the graph allows;
- buys coin items in any order.

A player who studies about 15 minutes a day finishes the course in about 170
days; one who studies 3 hours a day finishes in about 14.

**Memory.** Each topic has a stability S. Its recall a time a after its
last review is R = (S/(S + c·a))^½ with c = 19/81, so R falls to 0.9
exactly at a = S. A lesson sets S = S₀ = 3.7145 days. A passed review at
recall R replaces S by
min(3650, S·(1 + e^1.6474 · 6 · S^(−0.1367) · (e^(1.0461·(1 − R)) − 1))).
For a topic reviewed exactly when due (R = 0.9) this gives the stabilities
3.7, 14.4, 48.7, 147.1, 402.6 at days 0, 3.7, 18.1, 66.8, 213.9 after its
lesson.

**Coins** are a second currency and accrue continuously in real time.

- **Buildings.** Each topic has a building, which opens, free, when the
  topic's lesson is passed.
- **Levels.** Building i has a level ℓ_i ∈ {1, …, ℓ_max}, ℓ_max = 12. It
  opens at level 1, and the player buys levels 2 … ℓ_max with coins, one at
  a time, in any order across buildings.
- **Production.** Building i produces x_i = u · k^(ℓ_i − 1) · m_i(t), where:
  - u > 0 is a base rate;
  - k > 1 is the level factor;
  - m_i(t) = ln(1 + S_i) · min(1, R_i(t)/0.9) is the memory amplifier of
    the topic's memory now. Coins cannot buy it.

  For a topic reviewed when due, m_i is ln(1 + S): 1.55, 2.73, 3.91 and 5.0
  over the first four intervals. A review up to 7 days late lowers it in
  between, to as little as about 0.86 of that at the first interval.
- **Puzzles and monuments.** There are P puzzles, a few per course. Puzzle
  p belongs to a monument. The monument opens when a fixed set of topics
  has been learned and is bought once for coins; buying it opens the
  puzzle. The puzzle's best score gives a bonus B_p ∈ [0, B̄_p]. Town income
  is

      Y(t) = F(t) · Σ_i x_i(t),  F = 1 + Σ_p B_p.

- **Returns.** Coins accrue between returns, and purchases happen at
  returns.

**What a price may depend on.** The course (the graph, the L_i, the memory
model, N, ℓ_max, P and each monument's set of topics) and this player's
own state: which topics it has learned and when, its levels, monuments and
puzzle scores, its coins, and the time since it started. It may not depend
on any simulated or assumed player's path. Gates (a level that can be
bought only once some condition on the player's learning holds) are
allowed on the same information.

## 2. The rules

The designer's own, quoted where they are his words:

- **(a) Completion.** "Everything is bought approximately by the time
  it's over", where "it" is the content, "and you generally cannot
  purchase everything before them, not without waiting an exceptionally
  long period of time."
- **(b) Leave one out.** "If you have a really good score on all but one
  of the puzzles, you should not be able to afford everything in a
  reasonable amount of time, even if you have everything else unlocked."
  And: "Completing every puzzle but one and mastering every skill but one
  shouldn't be sufficient for everything (without waiting an unreasonable
  amount of time)." A reasonable time is 7 days (the longest return).
- **(c) Balance.** In the limit, with everything bought and every puzzle
  at its best, levels and puzzles are of equal importance. Read as equal
  log shares of income: k^(ℓ_max − 1) = F_max, F_max = 1 + Σ_p B̄_p.
- **(O1) No artificial waiting.** At every return, some open coin item is
  affordable, or will be at the next return.
- **(P) Prices in what has been bought.** "Make each subsequent upgrade
  exponentially more expensive based on what's already purchased ... a
  uniform cost multiplier for subsequent upgrades based on what's already
  been purchased."
- **(Q) New buildings cheaper.** "When I buy a new building, I should be
  able to immediately buy several of its upgrades ... upgrade penalties
  apply more to buildings that are already upgraded ... outpaced somewhat
  by ... an implicit discount ... for new buildings."
- **(D) Learning never makes coins dearer.** No lesson, review or opening
  may raise any coin price.

The goals of the whole game add one more, written for the main currency
and applying to coins in spirit: how fast a player goes should not matter
much.

## 3. My own derivation, as far as it goes

1. **"Not before the content is over" is free.** The last topic learned
   opens its building at the course's end, so its levels cannot be bought
   before. This holds for every player and every price rule. With gates
   on the number of topics learned, any part of "not before" can be had
   the same way.

2. **Prices fixed by the course alone cannot meet (a) and (b) together
   for every pace.** Let every item's price be a function of the item and
   the course only. Call C the total price of everything.
   - **A fast player Φ.** Φ finishes at T_Φ. Every topic it has is younger than T_Φ + 7 days.
     So by T_Φ + 7 it has earned at most
     E_Φ = u · k^(ℓ_max − 1) · F_max · N · m₊ · (T_Φ + 7), with m₊ the
     amplifier at that age. For (a), Φ buys everything within 7 days of
     finishing, so C ≤ E_Φ.
   - **A slow player Σ.** Σ finishes at T_Σ ≈ 170 days, and has no puzzle at all. It buys every item as soon as it can
     afford it. Learning at an even rate, it earns at least
     E_Σ ≈ u · N · m₋ · T_Σ / 2 by T_Σ, with m₋ ≈ 1.33 the least
     amplifier.
   - **The clash.** At T_Σ, Σ's coins plus what it has spent equal E_Σ,
     and what it has spent plus what is left equal C. So if E_Σ ≥ C, Σ can
     buy everything left the moment it finishes, and (b) fails.

   (a) for Φ and (b) for Σ therefore need
   E_Σ < C ≤ E_Φ. That is impossible once
   m₋·T_Σ/2 ≥ k^(ℓ_max − 1)·F_max·m₊·(T_Φ + 7). Take F_max near 1.1, so
   k^(ℓ_max − 1)·F_max ≈ 1.21, and m₊ = 3.91 for ages up to 66.8 days. The
   condition is then T_Φ + 7 ≤ 24 days, which holds for every T_Φ below
   about 17 days. These bounds are rough: the slow player's
   amplifier is taken at its least. If prices
   may depend on the player's own purchases, as (P) asks, C depends on the
   order of purchase. The clash then shifts by at most the ratio between
   the dearest and cheapest orders.

3. **So some price must use the player's own state beyond the course.**
   Two candidates are already known, and neither is settled.
   - **A price in the player's bought production.** Let
     I = I₀ + Σ_i u·(k^(ℓ_i − 1) − 1). Openings and memory never move I,
     so (D) holds. An upgrade raises I by d and income by F·m_j·d. It
     shortens the wait for a fixed target, from a zero balance, iff
     β < log(1 + F·m_j·d/Y) / log(1 + d/I).
     The normaliser of I is open. It used to come from a simulated
     player; here it must come from the course.
   - **A price in the player's own clock**, such as a price proportional
     to the time since it started. Learning never moves it, so (D) holds,
     and it removes the pace advantage of item 2. Whether it can meet
     (b), (O1) and (Q) is not worked out.

   Prices with a common factor g^U after U purchases, times a base b_ℓ
   rising in ℓ, meet (P) and the level ordering of (Q). How large g may be
   is not fixed by (P): "exponentially" gives no rate.

## 4. The question

**Class of players.** As in §1: passes every task, any order the graph
allows, any purchase order, any finishing time T ≥ T₋, returns 1 ≤ δ ≤ 7
days.

**Questions.**
1. Is item 2's obstruction correct? If so, give it exactly, as the least
   least finishing time T₊ such that no rule fixed by the course meets
   (a) and (b) for every player with finishing times between T₊ and
   170 days.
2. Among price rules that may use only the information of §1 and that
   meet (P), (Q) and (D), find one that meets (a), (b), (c) and (O1) for
   every player in the class. Give its prices, any gates, k and F_max,
   and each B̄_p, as functions of the course's quantities. If none exists
   for every T ≥ T₋, give the least T₊ for which one does on T ≥ T₊, and
   the rule. If the rules conflict for every T₊ ≤ 170 days, say which ones, and give the
   least violation under these two measures:
   - the longest wait past the course's end to buy everything, for a
     player with every puzzle at its best;
   - the shortest time past the course's end in which a player missing
     one puzzle can buy everything.
3. Where the rules of §2 leave the answer to question 2 not unique, give
   its free parameters (knobs). For each: what it controls in play, its
   admissible range under §2, and what moving it trades off (for example,
   the size of g against how long a missing puzzle delays completion). A
   knob is any quantity a further rule could fix.
4. Under the rule of question 2, how much does the time to buy everything,
   measured from the course's end, differ between players finishing in
   170 days and in 14 days?
5. Does (P) with the rule of question 2 admit a rate g bounded below by a
   function of the course (say, prices doubling over the course), or must
   g → 1?

**What each answer changes.**
- **A rule from question 2.** The game's coin prices, gates, k, F_max and
  B̄_p become that rule's functions of the course. Every number computed
  from a simulated player is deleted.
- **A list of knobs.** Each knob goes to the designer with two or three
  candidate rules that would fix it, and the game uses the rule he picks.
- **A least T₊.** The game states that bound as the pace for which the
  coin rules are guaranteed: they hold for every player finishing in T₊
  or more.
- **A conflict between the rules.** It goes back to the designer as a
  choice between them, with the least violations of question 2.
