# 126. A real-time coin income whose total by mastery does not depend on how long a player studies each day

**Status:** ask (Claude, 2026-12-02; rewritten 2026-12-08 after the rule "Their rate grows with how fast the player is learning" was accepted, note 161 §4–§5). It is self-contained: everything the question needs is stated below. Governs: coin income, prices, gates and monument prices (`game/src/core/coins.ts`, `coin-schedule.ts`).

## 1. The game, as far as this question needs it

**Skills.** A course has N skills (N = 285 in the first course) in a prerequisite graph (longest chain: 9 skills). A skill's lesson is available once every skill below it is *mastered*: learned, and recalled correctly at a review on a later day than its lesson, and not failed since.

**Memory (FSRS-6).** Each learned skill has a stability S (days) and the time of its last practice. Its recall a days after that practice is R(S, a) = (1 + c·a/S)^d with d = −0.1542 and c = 0.9^{1/d} − 1 = 0.98035, so R = 0.9 at a = S. After the lesson S = S₀ = 0.2842. The skill is *due* once a ≥ I(S) = max(1, round(S)) whole days. A successful review at recall R sets

  S′ = S·(1 + e^{1.8722}·6·S^{−0.1666}·(e^{0.796·(1−R)} − 1)),

and a failed review lowers S (FSRS-6's lapse rule) and removes mastery. The probability of success is R at the moment of the review.

**Players.** A player studies B minutes a day, B anywhere from 15 to 180 and constant, and the game is not told B. Each day it first does that day's due reviews (2 minutes each) in a fixed order while its minutes last, and then, only if all of them fitted, available lessons (8.5 minutes each) while its minutes last. Practice is judged at the end of its day. Let T_B be the day every skill is mastered. On the first course (mean of five runs):

| B (minutes a day) | 15 | 30 | 60 | 120 | 180 |
|---|---|---|---|---|---|
| T_B (days) | 549 | 244 | 115 | 73 | 59 |
| day half the skills are learned | 239 | 97 | 39 | 17 | 10 |

So fast players learn most skills early and then wait on spacing; T_B is not proportional to 1/B.

**What the game observes.** Every lesson and review: its time, its minutes and its outcome, and so each skill's S and recall at any time. Nothing else about the player.

**Coins.**
- **Upgrades.** Each skill has a building. Each building has twelve upgrades, bought one at a time with coins in any order across buildings. Upgrade ℓ of a building (ℓ = 1..12) multiplies that building's production by k_ℓ ≥ 1, with Π_ℓ k_ℓ = F_max.
- **Puzzles.** There are P puzzles. Each has a bonus B_p from 0 to B̄_p, set by the player's best score on it. F = 1 + Σ_p B_p multiplies the town's income; F_max = 1 + Σ_p B̄_p. Each puzzle opens when its monument is bought; there is one monument per puzzle, opening once a fixed set of skills is learned.
- **Prices.** An upgrade's price is g^U·b(ℓ), where U is the number of upgrades bought town-wide and ℓ the number its own building already has. Monuments cost more than any upgrade open when they open.
- **Gates.** Some upgrades cannot be bought until the player has learned or reviewed more (a gate may depend on the player's observed history).

## 2. The rules

- **(R) Real time.** Coins accrue continuously in real time at a rate y(t) ≥ 0, a function of the player's observed history up to t. Finishing a lesson or review never adds coins at once. The rate grows with how fast the player is learning. It stays positive between study sessions and after mastery for a player who keeps up its reviews.
- **(M) Memory.** How well the player remembers its skills multiplies the rate: for a player whose reviews are never overdue the factor is the same at every B, and it falls when reviews are overdue.
- **(I) Pace.** E_B, the coins earned by day T_B by a player with every puzzle at its best that buys as soon as it can, is the same for every B in [15, 180] within a factor 1 + ε.
- **(a) Completion.** Such a player finishes buying everything within a short time of T_B.
- **(b) Leave one out.** A player like it, but with one puzzle at B_p = 0, finishes buying only after a wait of at least W past its T_B, and does finish by waiting. W is either a fixed number of days or a fixed fraction of T_B; give the answer for both.
- **(c) Monuments.** The monuments' openings and prices let the last one be bought shortly after T_B, with roughly equal waits between successive monuments.
- **(d) Waiting.** Each purchase multiplies every later price by the same factor g > 1.

## 3. What is already derived

- If y depends only on the current memory state (for example Σ_i ln(1 + S_i)·min(1, R_i/0.9) times the upgrades and F), E_15/E_180 ≈ 10.3: income tied to memory widens the gap, and (I) fails by an order of magnitude. Any fixed price list then breaks (a) for fast players or (b) for slow ones.
- With an oracle that knows T_B, y = K/T_B (times the factors) satisfies (I) exactly, and its income after T_B makes (b)'s wait proportional to T_B. The difficulty is estimating the player's pace from what has been observed so far.
- Causal estimators tried, each multiplying the memory-state rate above or replacing it, with ε measured between B = 15 and B = 180: the skills learned per day so far, n(t)/t, gives ε ≈ 0.36; the planner's own forecast of T_B, re-run weekly at the minutes a day observed so far, gives ε ≈ 0.65. Both are biased by fast players' early burst of lessons.
- (b) requires roughly ε < 1/P: a pace that earns 1 + ε times the price total by its T_B can leave out about ε·P puzzles at no cost.

## 4. The questions

1. **Income.** Find a rule for y(t), computable from the observed history, meeting (R) and (M) that makes ε as small as possible, as a function of the course (its graph and the memory model) and nothing about the player beyond its observed history. Give the least ε achievable, or a bound on it, and the rule achieving it. If a rule exists with ε → 0, give it.
2. **Prices.** Under that income, give k_ℓ, g, b(ℓ), the gates and the monument prices, as functions of the course, F_max and P, meeting (a)–(d) for every B in [15, 180].
3. **Free parameters.** Name the parameters the answers leave free (for example F_max, P, W). For each, give what it controls in play, its admissible values under §2, and what moving it trades off.

**What each answer changes.** The rule from question 1 replaces the game's coin production; the prices from question 2 replace every coin number, none of which exists now; each free parameter from question 3 is then settled by a goal.
