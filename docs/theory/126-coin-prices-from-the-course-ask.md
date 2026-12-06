# 126. A real-time coin income that gives every player the same earnings by the end of its lessons

**Status:** ask (Claude, 2026-12-02; rewritten 2026-12-03, and 2026-12-07 for the content ending at the last lesson). It is self-contained, so everything the question needs is stated below. On hold: question 1 assumed income falling once the lessons end, which the project lead ruled out (reviews are to raise a building's rate permanently, 12-06 23:57). The ask is rewritten once he chooses between few puzzles and buying that runs on past the last lesson. Governs: design Part D item 3: coin income, gates and prices without a reference player.

## 1. The game, as far as this question needs it

**Skills and memory.** A course has N skills (N = 273 in the first course). A player learns each skill once, by a lesson, at a time of its choosing. Its lessons take T days in all, T between T_fast and T_slow; it ends at its last lesson (day T). After the lesson, the skill has a stability S = S₀ = 3.7145 days. Its recall a days after its last review is R = (S/(S + c·a))^½ with c = 19/81, so R = 0.9 exactly at a = S (the skill is then "due"). A review at recall R replaces S by

  S′ = min(3650, S·(1 + e^1.6474 · 6 · S^(−0.1367) · (e^(1.0461·(1 − R)) − 1))).

Every review is passed.

**Returns.** The player returns every δ days, δ a whole number from 1 to 7, the same all course. At each return it reviews every skill that has fallen due since its last review. So a skill reviewed at time t with stability S is next reviewed at the first return at or after t + S. For δ = 1 the reviews of a skill learned at day 0 fall on days 4, 20, 73, 232, 664, 1744 and 4252.

**Coins.** Coins accrue continuously in real time and are spent at returns.
- **Buildings.** Each skill has a building, which opens free with the skill's lesson. It has levels 1 to 12. The player buys levels 2 to 12 with coins, one at a time, in any order across buildings, each once its gate is open.
- **Production.** Building i at level ℓ produces u·k^(ℓ−1)·m_i(t) coins a day, u > 0 and k > 1 constants, m_i(t) a function of skill i's state (question 1).
- **Puzzles.** There are P puzzles. Each has a bonus B_p from 0 to B̄_p, set by the player's best score on it. Town income is Y(t) = F·Σ_i x_i(t), where F = 1 + Σ_p B_p and x_i is building i's production. Balance: k^11 = F_max, where F_max = 1 + Σ_p B̄_p. Every B̄_p is equal, so missing one puzzle multiplies income by 1 − δ_p, with δ_p = (F_max − 1)/(P·F_max) < 1/P.
- **Prices.** The j-th purchase costs a function of the course, the item and the purchases before it. Every player who buys everything buys the same items, so the total price C of everything is one number for every player.

## 2. The rules

- **(a) Completion.** Every player with every puzzle at its best can buy everything within 7 days of its last lesson.
- **(b) Leave one out.** A player with every puzzle at its best but one, where that one has B_p = 0, cannot buy everything until at least 30 days after its last lesson, and can by waiting long enough.
- **(R) Real time.** Coins accrue continuously at a rate that depends only on the player's current state: each building's level, the stability and time since last review of its skill, and the bonuses. Coins are not paid per lesson or per review.
- **(G) Gates** may depend on the player's own state: each skill's stability and review history, and its levels.

Rules (a) and (b) must hold for every player in the class: any lesson times within T ∈ [T_fast, T_slow] and any δ from 1 to 7. Take T_fast = 16 days and T_slow = 190 days.

## 3. What is already derived

Let E(t) be a player's earnings by day t, every puzzle at its best.
- (a) and (b) applied to one player give E(T + 30)/E(T + 7) < 1/(1 − δ_p): the town earns, from a week to a month after its last lesson, less than about 1/(P − 1) of everything it earned before. If its income in those 23 days is at least its average before, P < (T + 30)/23, which is 1 at T = 16 days. Otherwise income must fall after the last lesson, below its earlier average, by a factor above 23·(1 − δ_p)/(δ_p·(T + 7)).
- Production u·k^(ℓ−1)·g(S)·min(1, R/0.9) with g(S) = ln(1 + S), 1, S^(−½) or S^(−1) allows at most 1, 1, 1 and 2 puzzles over that class (δ = 1).
- With g = 1 while S = S₀ and g = ε after the first review, and 1/ε = (30 + T_slow/2)·P/S₀, the walls hold for δ = 1 at every T in the class, for P = 10, 25 and 40 (walls 50 to 150 days, levels not counted). For δ = 7 this rule pays each skill for 7 days instead of 4, so a weekly returner's buildings earn about 1.6 to 1.75 times as much and (b) fails for it.

## 4. The questions

1. **Least fall.** For each P, find production and gate rules meeting (R) and (G) under which (a) and (b) hold for every player in the class, every δ ∈ [1, 7] and every T ∈ [T_fast, T_slow], with levels bought as the price rule of question 2 allows, that maximize ρ: the least, over players in the class, of a building's production 30 days after its skill's last review once the skill has had at least two reviews, divided by its production in the first S₀ days after its lesson, at the same level. Give ρ*(P), the rule achieving it, and the rule as a function of the memory model's constants, N and the level count. If no rule reaches ρ > 0 for some P, prove so and give the largest such P.
2. **The split of the total across purchases.** Under the rule of question 1, give prices for the j-th purchase, as functions of the course and the purchases before it, such that, for every player in the class:
   - at every return, some open item is affordable now or will be at the next return;
   - each purchase costs at least as much as the one before it, by one town-wide factor per purchase (the designer: "make each subsequent upgrade exponentially more expensive based on what's already purchased ... a uniform cost multiplier");
   - a new building's first few levels are affordable at once;
   - the total is C;
   - at every return before the last lesson, some coin item is open and affordable now or at the next return (the designer: "there's always some incentive to build them up").

   Also give a monument price: one item per puzzle, opening with a fixed set of skills, costing more than any level, and affordable within one return of its opening for every player in the class.
3. **Name the free parameters** the answers leave (for example F_max, u, P). For each, give what it controls in play, its admissible values under §2, and what moving it trades off.

**What each answer changes.**
- ρ*(P) from question 1 is the trade-off between the number of puzzles and how much a kept skill's building earns; the designer fixes a point on it by a goal, and the rule replaces the game's production and gates.
- Prices from question 2 replace every coin number now computed on a simulated player.
- Each free parameter from question 3 is fixed by a further rule stated as a goal.
