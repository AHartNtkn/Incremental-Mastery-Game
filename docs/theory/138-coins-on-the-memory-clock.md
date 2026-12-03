# 138. Coin prices on the memory clock: completion and leave-one-out for every player, with no reference

**Status:** research (Claude, 2026-12-03). Settles: the gates (Rule G), the total price, and the leave-one-out wall for players who return daily, at any course length. Leaves open one precise question, asked self-contained as [ask 126](126-coin-prices-from-the-course-ask.md): players who return less often than about every two days. Governs: coin gates, the total coin price, F_max and k, and the coin bound on the puzzle count (design Part D item 3; Q-SESSIONLEN, Q-REWARDS, Q-COINPRICE, Q-PUZZLESET). Numbers: [`138-coins-on-the-memory-clock.py`](138-coins-on-the-memory-clock.py), from the course and the memory model alone, with no player simulated.

**The question.** Anthony's coin rules ([`coins-in-anthonys-words.md`](../vision/coins-in-anthonys-words.md), "What his words settle" items 5, 7, 11 to 15) ask for prices in what has been bought, and two walls. Everything is bought about when the content ends, and not before. A player with every puzzle but one, or every skill but one, cannot buy everything without an unreasonable wait, such as a month (12-03 01:59). How long a player plays each day must not matter, and there is no reference player. This note finds the design those rules leave, computes its walls for every player it can, and finds the one class of players it fails.

## 1. Prices in what has been bought fix the total

The j-th purchase costs a function of the course, the item and the purchases before it (rule II.19's θ·g^U·b_ℓ is one such function). Every player who buys everything buys the same items: every level of every building, and every monument. So the total C lies between the least and the greatest total over purchase orders, both numbers of the course alone. For the walls, only C matters; the shape of the prices (θ, g, b_ℓ) matters only mid-course (§6).

A total that is the same for everyone meets "everything about when the content ends" only if every player's earnings at its own end are about the same. So the design is the choice of gates and income that makes this so.

## 2. Rule G: levels open on the skill's own memory

The content ends when every skill is mastered, every unit at S_max (design Part R, "Skill prices"). So the top level of each building opens at S_max of its own skill. The first j₀ = 3 levels open with the lesson, so a new building's first few upgrades can be bought at once (Anthony 11-26 22:20). The other levels open at stabilities spaced evenly in log S from S₀ = 3.7145 days to S_max = 3650 days.

What this buys:
- **Not before.** No player buys everything before its last skill is mastered, whatever its coins. This holds for every pace and every price rule.
- **Skill leave-one-out.** A player missing one skill's mastery cannot buy that building's top level at all.
- **Pace.** Income runs on the memory clock (the amplifier ln(1 + S)·min(1, R/0.9), note 76), and a skill takes the same memory-model time to reach S_max whenever its lesson was taken. So how many lessons a player takes a day changes only when the buildings start, not how they grow.

## 3. Earnings at the end, for every course length

The memory model: recall R = (S/(S + c·a))^½ with c = 19/81, and a passed review at recall R sets S to min(3650, S·(1 + e^1.6474·6·S^−0.1367·(e^(1.0461(1−R)) − 1))). A player who returns every day and reviews each skill at the first return after it falls due climbs the stability ladder 3.7, 15, 53, 159, 432, 1080, 2508 and 3650 days, reaching the top gate 4252 days after the lesson. A building's production at age a, levels bought as they open, is u·k^(ℓ(a)−1)·m(a), with k¹¹ = F_max (balance, rule (c)).

Let E(T) be what N buildings have earned, every puzzle at its best, at the moment the last one reaches its top gate, for lessons spread over a course of T days. Let D be the course's total earnings counted in days of its final income. Then E(T)/E(T₋) − 1 ≈ T/(2D), because the early buildings spend on average T/2 extra days at full income:

| Returns | F_max | top gate | D | T = 14 | 60 | 170 | 365 | 730 days |
|---|---|---|---|---|---|---|---|---|
| daily | 1.5 | 4252 d | 3556 d | 0.17% | 0.82% | 2.37% | 5.12% | 10.27% |
| daily | 2 | 4252 d | 3417 d | 0.18% | 0.85% | 2.47% | 5.33% | 10.69% |

**The total.** C is what the poorest player with every puzzle earns by its own top gate, plus 7 days of its final income. The poorest player takes every lesson at the start and returns every day. So every player with every puzzle can buy everything within 7 days of its last mastery.

## 4. The leave-one-out wall, measured from each player's own end

A player missing puzzle p has income (1 − δ_p) times the full player's, with δ_p = B̄_p/F_max = (F_max − 1)/(P·F_max) when the P bonuses are equal. It reaches C W days after its own top gate, where W ≈ δ_p·D − T/2. The computed W for daily returns (negative W means it buys everything the moment its top gate opens):

| F_max | P | T = 2 | 60 | 170 | 365 | 730 days |
|---|---|---|---|---|---|---|
| 2 | 8 | 235 d | 206 d | 151 d | 53 d | −131 d |
| 2 | 30 | 65 d | 36 d | −19 d | −119 d | −307 d |
| 1000 | 8 | 235 d | 206 d | 151 d | 53 d | −136 d |
| 1000 | 30 | 62 d | 33 d | −23 d | −132 d | −342 d |

W shrinks as T grows: a player who stops learning for a long time before its last lesson does meet the wall by waiting. Anthony said that is the wall working (12-03 01:59). A player whose course is long only because it studies little each day is not waiting (CLAUDE.md ruling 13). For such a player the wall holds while T ≤ 2(δ_p·D − 30 days), with his month as the wall.

**F_max hardly moves the wall.** δ_p·D ≈ D·(1 − 1/F_max)/P, and D falls as F_max rises (3417 days at F_max = 2, 1594 at 1000). So W ≈ 1700/P − T/2 days across F_max ≥ 2, and less below 2 (F_max = 1.1 gives a wall of 19 days at P = 7). F_max stays a knob, but the walls do not decide it.

**The coin bound on the puzzle count.** With a month's wall, a course of T days allows P ≤ 1700/(30 + T/2) puzzles: about 55 at T = 2 days, 15 at T = 170 days, 8 at T = 365 days.

## 5. Where the design fails: returns less often than every two days

A player who returns every δ days climbs a different ladder, because it reviews late. Its top gate comes later: 4320 days after the lesson at δ = 2, 5163 at δ = 3, 4432 at δ = 4, 4940 at δ = 5, 5610 at δ = 6 and 6076 at δ = 7. The cause is the ladder's last step. Reviewing late raises every stability more per review, so the last interval before S_max is longer (3508 days at δ = 7 against 2508 daily). Time to any stability varies by about 1.5 times across δ ≤ 7. Its buildings earn the whole while, so at its own end the weekly returner has about 1.47 to 1.49 times C, whatever F_max is (computed for F_max from 2 to 10⁶). A player who returns weekly with one puzzle missing has more than C when its top gate opens. W for it is −1549 days at F_max = 2, P = 8.

Two kinds of fix, neither settled here:
- **Income that tracks the memory clock rather than elapsed time**, so earnings to a stability do not depend on when the reviews happened. Paying per review would, but coins are not paid for reviews (11-26 19:46, 19:47), and they grow steadily in real time (11-26 19:26, 19:45).
- **Gates that make the weekly ladder no longer than the daily one**, which would change what the top gate certifies.

Additive puzzle bonuses cap δ_p below 1/P. So the spread across δ ≤ 7 must stay below about 1/P minus the wall, or the leave-one-out wall fails for some player who returns at least every 7 days, which Anthony said the game must serve (11-27 00:12). Whether some real-time income rule and some gates on the player's own state achieve that is a well-defined problem. It is [ask 126](126-coin-prices-from-the-course-ask.md).

## 5b. Where the long end comes from

Rule G puts the end at S_max, 4252 days after the last lesson. That is ours. Anthony's words say the content ends when the player "finishes mastering all of the skills and has decent scores on all of the problems" (11-26 22:20), and "it's over" (11-27 00:20). In his other uses, "mastered" means passed: a skill is buyable once its prerequisites are mastered (11-23 20:48, design A4), and the game opens it when their lessons pass. The S_max reading came from our own reading of "assuming everything is mastered" (12-02 00:56) in the skill-price design.

**If the end is the last lesson, his rules cannot all hold.** A player whose course takes T days ends at T, and coins accrue in real time, so its earnings by its end grow with T. Take one player finishing in T₁ and another in T₂ > T₁, and every building's production at least the base rate of a fresh skill (u·ln(1 + S₀)). By its end, the second player has earned at least (T₂ − T₁)·u·ln(1 + S₀) per building more than the first had at its own end, and income only rises as levels are bought. Prices in what has been bought fix one total C for both (§1). Completion for the first needs C ≤ E(T₁) + 7·Y(T₁). Leave-one-out for the second needs (1 − δ_p)·E(T₂) < C, with δ_p < 1/P. Both together need E(T₂)/E(T₁ + 7) < 1/(1 − δ_p), about 1 + 1/P. On grade 4, at base production alone, a player whose lessons take 170 days has earned about 14 times by its end what one whose lessons take a week has a week after its end, so both rules cannot hold across daily playtimes (CLAUDE.md ruling 13). Gates do not help: they delay purchases, not earnings, and once the slow player's last gate opens it holds far more than C.

**What any design meeting the walls needs.** The time from the last lesson to the last gate, M, must make the course length a small part of everyone's earnings: by §4, W ≈ δ_p·D − T/2, with D growing with M. So some tail after the last lesson is forced by the walls and ruling 13 together. S_max is one choice of its length, ours, and §6 shows it is too long for the mid-course rules. How long the tail is, and so what "finishes mastering" means for coins, is what his words leave open.

## 6. How the total splits across purchases, and why it is still open

Walls (a) and (b) depend only on the total C (§1), so the split of C across purchases is free as far as they go. The other rules constrain it: prices exponential in what has been bought (11-26 22:07), new buildings' first upgrades cheap (22:20), always an incentive to build up (21:42), and something affordable within a return (O1). Rule G makes this hard.

**The gates open at only a few moments.** A skill's stability changes only at reviews, so a building's levels open at its review days. For a player who returns daily, that is day 0 (levels 1 to 3), then day 4 (level 4), 20 (5 and 6), 73 (7), 232 (8 and 9), 664 (10), 1744 (11) and 4252 (12) after the lesson. One building earns, with every level bought as it opens and every puzzle at its best (F_max = 2), 56,166 base coins by its top gate. Between gates it earns 0, 9, 56, 291, 1,180, 4,344, 13,304 and 36,867. So:
- **Two thirds of everything a building earns comes in the last 2,508 days**, after its level 11 opens, when it has nothing left to buy until level 12 at mastery.
- **Any split that lets every level be bought soon after it opens** (O1) puts about 66% of C on the 273 top levels. Each one then costs about 2,250 days of its own building's final income. For about 7 years before its top gate, a player who keeps up has nothing to buy but monuments, and "always an incentive to build up" fails.
- **A split that spreads purchases evenly** cannot fit either. J = 11·N = 3,003 upgrades share a total of D = 3,417 days of final income, so even equal prices cost 1.14 days of final income each. And most levels open in the first 664 days, when income is a small fraction of its final rate.

So the clash is between mastery at S_max (11.6 years after a lesson on the memory model, which is when Rule G puts the end) and the mid-course rules, not between those rules and the walls. Ask 126 question 2 states it.

## 7. What stays open

1. **Returns every δ ≥ 3 days** (§5): ask 126 question 1.
2. **The split** (§6): ask 126 question 2, now with the gate structure above.
3. **Monument prices** (one a session if wanted, more than a level; 11-27 01:09) on this clock: ask 126 question 2.
4. **F_max**, between the "best upgrade" floor (11-26 22:10) and no upper bound from the walls (§4).

Until ask 126 is answered, the game's coin numbers stay computed on the reference player (design Part B), as docs/questions.md records. Its gates, total and walls are not put into the game alone: without a split there are no prices to put there, and any split chosen now would be a guess.
