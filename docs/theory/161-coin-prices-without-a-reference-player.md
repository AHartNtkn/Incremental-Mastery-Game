# 161. Coin prices without a reference player

**Status:** open (Claude, 2026-12-07; rewritten 2026-12-08). Coin income is real-time production from buildings
(§2) scaled by the learning pace n/d (§5); targets are about the expected player (§3); puzzle bonuses follow from the wall with no fixed cap on their
number (§6). Open: the completion window (§6) and the price ladder (§7). Governs:
the coin schedule (`game/src/core/coin-schedule.ts`, `coins.ts`). Until it is settled no course has coin prices
and the game shows no coin side.

**Why it is open.** The coin numbers were once computed on a reference player, the fastest member of a class of
simulated players. Accepted text has no reference player, so that calculation was removed. This note states what
accepted text and the project lead's words give, and what they determine.

## 1. What accepted text fixes (design.md)

- **Income** ("Two currencies, two jobs"): coins are a steady real-time income; finishing a lesson or review
  never awards coins; how well the player remembers their skills multiplies what upgrades produce; the rate grows
  with how fast the player is learning, so a player at 15 minutes a day and one at several hours have about the
  same coins by mastery; some upgrades can't be bought until the player has learned or reviewed more.
- **Form of a price** (A8 "What coins buy"): price = g^J·b(ℓ), J every purchase so far, monuments included, ℓ the
  upgrades its building has; "Waiting is never the best strategy" makes g one factor for every purchase.
- **Count** (A8): twelve upgrades per building. **Weight** (A8): all upgrades together multiply income by
  F_max, the factor of all puzzles at their best; the last few of a building may add little.
- **Puzzles** (A9): F = 1 + Σ_p B_p multiplies income; B_p grows with the area a puzzle's solutions cover.
- **Monuments** (A9): cost more than ordinary upgrades; the last one bought shortly after mastering the final
  skill, with roughly even waits between monuments; open once every skill the puzzle uses is learned.
- **Timing** ("Everything pays, and it all lands together"): a player who does everything finishes buying at
  about the time it has mastered every skill and has decent scores on every puzzle; one who skips a skill or a
  puzzle can't buy everything without an unreasonable wait (note 148).

## 2. Income as built

Building i produces F·c·A_i·m_i(t) coins a day: c the coin unit, A_i = Π_{ℓ ≤ its upgrades} k_ℓ, and m_i(t) the
memory amplifier of note 76 Prop. 7, ln(1 + S)·min(1, R/0.9). Income runs whether or not the player plays and is
integrated exactly between events. With §5's pace φ it is F·φ·c·A_i·m_i(t). This is the project lead's coin model: real-time and steadily growing (11-26
19:26, 19:45), never paid for lessons or reviews and unlike the learning currency (11-26 19:46, 19:47; 12-01
20:24), with the review interval amplifying what upgrades produce (11-26 19:49).

## 3. Targets are about the expected player

The project lead, 2026-12-08: nothing in the economy has to hold exactly or for every player; the targets are
what the median player does, in expectation, and a player who plays very well and ends with many unspent coins is
no problem. So each timing target of §1 is a statement about the expected history of a player at a given daily
pace, and none is a guarantee over every history. (Ask 126's answer §7.4 had shown that guarantees on every
history are impossible once purchases are spread through learning.)

## 4. How far apart the paces are (grade 4, FSRS-6)

**Set-up.** The planner's own model (`planner.ts`: FSRS-6, frontier, sampled outcomes, practice at the end of
the day) on grade 4's 285 skills, with the standard minutes (`STUB_LESSON_MIN + STUB_MIN_PER_UNIT·units`,
`STUB_REVIEW_MIN + …`, since grade 4's DAG gives none). Each day the player does that day's due reviews in plan
order while its minutes last, then, only if every due review fitted, frontier lessons while they last. Mastery
day: every unit learned and mastered. Coin income per day is the amplifier sum X = Σ over learned skills of
ln(1 + S)·min(1, R/0.9) at the start of the day (one level everywhere, F = 1, so it is the income's shape
before any purchase). Five seeds per pace.

| minutes a day | mastery day | Σ X to mastery (coin-days) | X at mastery |
|---|---|---|---|
| 15 | 549 | 4.08·10⁵ | 1509 |
| 30 | 244 | 1.66·10⁵ | 1352 |
| 60 | 115 | 7.24·10⁴ | 1205 |
| 120 | 73 | 4.86·10⁴ | 1119 |
| 180 | 59 | 3.97·10⁴ | 1075 |

**Result.** Between 15 minutes and three hours the mastery day differs 9.3-fold and the coins earned by it
10.3-fold. Income tied to memory does not narrow the gap: it widens it slightly, since a slow player's skills
reach longer intervals while it waits for its next lesson, and the final rate X is about the same for every
pace (1075 to 1509). Levels bought earlier compound the slow player's lead further.

**Consequence.** Write (i) for "finishes buying about at mastery" and (ii) for leave-one-out. Let C_v be what
pace v earns by its mastery day under prices that depend only on (J, ℓ), and Π the sum of all prices.
- If Π ≈ C_fast, (i) holds for the fast player. A slow player missing one of P puzzles earns about
  (1 − 1/P)·C_slow ≈ 9·C_fast ≫ Π by its mastery, so (ii) fails for it.
- If Π ≈ C_slow, a fast player has a tenth of Π at its mastery and finishes hundreds of days after a 59-day
  course: (i) fails for it.
- Gates only delay purchases, never add coins, so they cannot repair (ii).

So (i) and (ii) cannot both hold, even in expectation, at paces ten times apart while income is a function of
calendar time and memory alone. Accepted text resolves it in "Two currencies, two jobs": the rate grows with how
fast the player is learning.

## 5. A rate that follows learning pace

Income becomes F·φ(t)·c·Σ_i A_i·m_i(t), φ a measure of how fast the player is learning. What φ has to do: make
the expected coins by mastery about the same at every pace, with income still a steady real-time rate and no
payment at a lesson.

**Measured candidates** (§4's set-up, coins by mastery at F = 1 and no purchases):
- φ = n/d, skills learned over the days since the town was founded: 2.32·10⁵, 2.29·10⁵, 2.32·10⁵, 2.88·10⁵ and
  3.15·10⁵ coin-days at 15, 30, 60, 120 and 180 minutes a day, a 1.4-fold spread in place of 10.3-fold, and
  within 1.5% from 15 to 60 minutes. The rest of the spread comes from fast players' early days, when n/d is
  high. After mastery φ = N/d falls slowly, so income stays positive.
- The planner's own forecast of the mastery day, re-run weekly at the minutes a day observed so far: a
  1.65-fold spread.
- Recall relative to 0.9 alone: a 2.4-fold spread.

**Choice: φ = n/d,** with d counting the current day. Its spread is the least of the three, and under §3 the
target is about the expected player at each pace: for the median player the total is the same within a few
percent, and a fast player ending with more coins than it needs is no problem. It is a rate, never a payment:
a lesson raises it by 1/d, and it falls slowly between lessons. Built in `coins.ts` (`pace`).

## 5a. Stopgap values this note settles

`COIN_BASE_PRODUCTION` = 240 (`game/constants.inputs.json`, provisional) is the coin unit c of §2: a building's
coins a day per unit of its memory amplifier, before upgrades and puzzles. Every price scales with it, so it sets
only the display scale; the schedule this note derives fixes it with the prices.

## 6. Puzzle bonuses from the wall, for any number of puzzles

**Set-up.** The expected player who does everything has income Y(t) = F(t)·Z(t), Z(t) the town's income before
puzzles, and finishes buying at T. Puzzle p reaches its decent score at o_p, raising F by β_p for good. A player
identical but for leaving p unsolved earns β_p·Z less a day from o_p on. Since it also buys later, and earlier
purchases compound, its true shortfall is larger, so what follows is sufficient.

**The wall.** At T it is short β_p·∫_{o_p}^T Z dt and earns (F_max − β_p)·Z_T a day after (Z_T at T; income after
T does not grow with new skills, so this does not understate the wait). Its extra wait is at least W_p, the
wall of note 148 §6, when

  β_p / (F_max − β_p) ≥ W_p / D_p,   D_p = (1/Z_T)·∫_{o_p}^T Z dt,

D_p the effective days of income left after the puzzle, counted at the final rate. The least bonus is

  **β_p = F_max · W_p / (D_p + W_p).**

**F_max.** Summing, F_max − 1 = Σ_p β_p = F_max·Σ_p s_p with s_p = W_p/(D_p + W_p), so

  **F_max = 1 / (1 − Σ_p s_p),**  which exists when Σ_p s_p < 1.

Taking each β_p at its least gives the least F_max, which serves "Everything pays" best: a new building adds
c·F·m against a town producing c·F·Σ A_i·m_i, and A8 ties Σ A_i's growth to F_max.

**Later puzzles pay more.** D_p shrinks as o_p nears T, so a puzzle whose skills come late gets a larger bonus.
Bonuses still add (A9): a bit of extra bonus is worth the same whichever puzzle it comes from.

**No fixed cap on the count.** By note 148 §6, W_p = (1 + w_t)·M_p/m for a player studying m minutes a day,
M_p the minutes to a decent score on p. D_p is a share of the player's course, whose length in days is
M_course/m. So s_p depends on ω_p = (1 + w_t)·M_p/M_course and on d_p = D_p·m/M_course, the share of the course's
income still to come, and m cancels (with §5's rate, Z over the course is about the same function of the share of
the course at every pace). Σ_p s_p < 1 is then a bound of the form

  Σ_p ω_p / (d_p + ω_p) < 1.

With equal ω and the d_p spread evenly from d_0 to d_0 + d̄ (d̄ the share of the course's income between the
first and the last puzzle), the sum grows with P like (ω·P/d̄)·ln(1 + d̄/(d_0 + ω)), plus at most the last
puzzle's term ω/(d_0 + ω). (For ω = 0.01, d_0 = 0.03, d̄ = 0.8 the exact sum is 0.34, 0.51, 0.87 and 1.63 at
P = 5, 10, 20 and 40.) So
the most puzzles a course can carry grows in proportion to M_course/M_p, its total study time over a puzzle's
solving time, up to a logarithm: a course with a hundred times the skills, and so about a hundred times the study
minutes, carries on the order of a hundred times the puzzles. This replaces the earlier cap of five, whose premise
(a boost is noticed only by watching income) does not hold where every reward is shown beforehand.

**What is still free: d_0.** The last puzzle's s_P = ω_P/(d_0 + ω_P), d_0 the share of income between its decent
score and the end of buying. d_0 = 0 makes the last puzzle impossible to leave out meaningfully; a larger d_0
leaves more of the bound for the other puzzles and lowers F_max, but stretches buying past the content's end,
against "lands together" and A9's last monument "shortly after mastering". The goal that settles d_0 is the
length of that end window ("it shouldn't take that long to finish buying", 11-26 22:20), which accepted text does
not yet fix.

## 7. Prices: open

On §5's income, with F_max and β_p from §6 and Π k_ℓ = F_max (A8), what remains is the ladder b(ℓ), g, the gates
and the monument prices, for the expected player at the median pace, with the last monument shortly after
mastery and the wall of §6 for every puzzle. Asks 126 and 165 were answered on income paid per lesson, which
accepted text rules out; of them only ask 126's counter (every purchase in J, now in A8) carries over.
