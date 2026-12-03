# 126. A real-time coin income whose total at mastery does not depend on how often the player returns

**Status:** ask (Claude, 2026-12-02; rewritten 2026-12-03 from note 138's derivation). It is self-contained, so everything the question needs is stated below. Governs: design Part D item 3: coin income, gates and prices without a reference player.

## 1. The game, as far as this question needs it

**Skills and memory.** A course has N skills (N = 273 in the first course). A player learns each skill once, by a lesson, at a time of its choosing; it may take every lesson on day 0 or spread them over any number of days. After the lesson, the skill has a stability S = S₀ = 3.7145 days. Its recall a days after its last review is R = (S/(S + c·a))^½ with c = 19/81, so R = 0.9 exactly at a = S (the skill is then "due"). A review at recall R replaces S by

  S′ = min(S_max, S·(1 + e^1.6474 · 6 · S^(−0.1367) · (e^(1.0461·(1 − R)) − 1))),  S_max = 3650 days.

Every review is passed. A skill is **mastered** when S = S_max.

**Returns.** The player returns every δ days, δ a whole number from 1 to 7, the same all course. At each return it reviews every skill that has fallen due since its last review. So a skill reviewed at time t with stability S is next reviewed at the first return at or after t + S.

The resulting ladders (review day, stability after it), for a skill learned at day 0:
- δ = 1: (4, 15), (20, 53), (73, 159), (232, 432), (664, 1080), (1744, 2508), (4252, 3650).
- δ = 3: (6, 20), (27, 68), (96, 201), (297, 535), (834, 1317), (2151, 3012), (5163, 3650).
- δ = 7: (7, 22), (35, 84), (119, 241), (364, 638), (1008, 1553), (2562, 3508), (6076, 3650).

Mastery comes 4252 days after the lesson at δ = 1, 4320 at δ = 2, 5163 at δ = 3, 4432 at δ = 4, 4940 at δ = 5, 5610 at δ = 6 and 6076 at δ = 7. Late reviews raise S more per review, so the last interval before S_max is longer.

**Coins.** Coins are a second currency. They accrue continuously in real time and are spent at returns.
- **Buildings.** Each skill has a building, which opens free with the skill's lesson. It has levels 1 to 12. It opens at level 1, and the player buys levels 2 to 12 with coins, one at a time, in any order across buildings. A level can be bought only once its **gate** is open. In the current design, levels 2 and 3 open with the lesson. Level 3 + i opens when the skill's S reaches S₀·(S_max/S₀)^(i/9), for i = 1 … 9, so level 12 opens at mastery. (The top threshold is S_max because it is the shortest on this ladder that keeps rule (b)'s wall above 7 days for P = 10 puzzles and a player whose lessons take 190 days; with one puzzle, S ≈ 1080 would do.)
- **Production.** Building i at level ℓ produces u·k^(ℓ−1)·m_i(t) coins a day, where u > 0 and k > 1 are constants. In the current design m_i(t) = ln(1 + S_i)·min(1, R_i(t)/0.9), where S_i is the stability after the last review and R_i(t) the recall now.
- **Puzzles.** There are P puzzles. Each has a bonus B_p from 0 to B̄_p, set by the player's best score on it. Town income is Y(t) = F·Σ_i x_i(t), where F = 1 + Σ_p B_p and x_i is building i's production. The bonuses add, and their sum multiplies income. Balance: k^11 = F_max, where F_max = 1 + Σ_p B̄_p. Take every B̄_p equal, so missing one puzzle multiplies income by 1 − δ_p, with δ_p = (F_max − 1)/(P·F_max) < 1/P.
- **Prices.** The j-th purchase costs a function of the course, the item and the purchases before it. Every player who buys everything buys the same items, so the total price C of everything is one number for every player.

## 2. The rules

- **(a) Completion.** Every player with every puzzle at its best can buy everything within 7 days of its own last mastery. No player can buy everything before its own last mastery; the gates on level 12 already ensure this.
- **(b) Leave one out.** A player with every puzzle at its best but one, where that one has B_p = 0, cannot buy everything until W days after its own last mastery. W ≥ 30 days.
- **(R) Real time.** Coins accrue continuously at a rate that depends only on the player's current state: each building's level, the stability and time since last review of its skill, and the bonuses. Coins are not paid per lesson or per review.
- **(G) Gates** may depend on the player's own state: each skill's stability and review history, and its levels. Level 12 of each building opens at the skill's mastery, or at a condition that implies it.

Rules (a) and (b) must hold for every player in the class: any lesson times within a course of T days, T from 2 to T_max, and any δ from 1 to 7.

## 3. What is already derived

Let E_δ(T) be a player's earnings at its last mastery, every puzzle at its best, returning every δ days, with lessons spread evenly over T days. Let D be E_1(2)/Y_end, the earnings in days of the final income. Under the current design (production and gates as in §1):

- **Daily returns work.** With C = E_1(2) + 7·Y_end, (a) holds for δ = 1 at every T. (b) holds with W ≈ δ_p·D − T/2, where D = 3417 days at F_max = 2 and D = 1594 days at F_max = 1000. This is because E_1(T)/E_1(2) − 1 ≈ T/(2D): the early buildings earn T/2 extra days at full income. For P = 8 the computed W is 235, 206, 151 and 53 days at T = 2, 60, 170 and 365.
- **Slower returns fail.** E_7(2)/E_1(2) ≈ 1.47 to 1.49 for every F_max from 2 to 10⁶. The weekly player's buildings earn through its longer ladder. A weekly player missing one puzzle has (1 − δ_p)·1.48·E_1(2) > C at its own last mastery, so (b) fails by over a thousand days. Since δ_p < 1/P, (b) across δ ∈ [1, 7] needs max_δ E_δ / min_δ E_δ < 1/(1 − δ_p), roughly 1 + 1/P. The current design gives 1.48.

## 4. The question

1. **Find production and gate rules** meeting (R) and (G) under which max over δ ∈ [1, 7] of E_δ(T) divided by min over δ of E_δ(T) is at most 1 + η, for an η you state, at every T ∈ [2, T_max]. Then (a) and (b) hold with W ≥ 30 days for every δ ≤ 7, for P as large as possible. Give the rules as functions of the memory model's constants, N and the level count. Give the largest P and the largest T_max they allow, or the trade-off curve between W, P and T_max. If no rule meeting (R) and (G) achieves it, prove so, and give the least spread η any such rule achieves, with the rule achieving it.
2. **The split of the total across purchases.** With the current gates, a building's levels open only at its review days. For δ = 1 these are day 0 (levels 2 and 3), then day 4 (level 4), 20 (levels 5 and 6), 73 (7), 232 (8 and 9), 664 (10), 1744 (11) and 4252 (12). One building, every level bought as it opens and F_max = 2, earns 0, 9, 56, 291, 1,180, 4,344, 13,304 and 36,867 base coins (u = 1) between consecutive gates. So about 66% of its earnings come after its last level but one opens, with nothing left to buy for 2,508 days. Any split under which every level is affordable soon after it opens puts about 66% of the total on the top levels, and the player has nothing to buy for years. Spreading purchases evenly fails too: 3,003 purchases share about 3,417 days of final income. Give a gate rule (G) and a split meeting everything below, or show none exists and which rule must give way, with the least violation of each.

   Under the rule of question 1, give prices for the j-th purchase, as functions of the course and the purchases before it, such that, for every player in the class:
   - at every return, some open item is affordable now or will be at the next return;
   - each purchase costs at least as much as the one before it, by one town-wide factor per purchase (the designer: "make each subsequent upgrade exponentially more expensive based on what's already purchased ... a uniform cost multiplier");
   - a new building's first few levels are affordable at once;
   - the total is C;
   - at every return while the course is not mastered, some coin item is open and affordable now or at the next return (the designer: "there's always some incentive to build them up").

   Also give a monument price: one item per puzzle, opening with a fixed set of skills, costing more than any level, and affordable within one return of its opening for every player in the class.
3. **Name the free parameters** the answers leave (for example F_max, u, the gate spacing). For each, give what it controls in play, its admissible values under §2, and what moving it trades off.

**What each answer changes.**
- A rule from question 1 replaces the game's production and gates. The coin bound on the number of puzzles becomes its largest P.
- An impossibility with a least η tells the designer which of (b), (R) and the 7-day return bound cannot all hold, and by how much.
- Prices from question 2 replace every coin number now computed on a simulated player.
- Each free parameter from question 3 is fixed by a further rule stated as a goal.
