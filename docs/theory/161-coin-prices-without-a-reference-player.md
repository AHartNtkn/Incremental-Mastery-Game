# 161. Coin prices without a reference player

**Status:** open (Claude, 2026-12-07; rewritten 2026-12-08). Coin income is real-time production from buildings
(§2) scaled by the learning pace n/d (§5); targets are about the expected player (§3); puzzle bonuses follow from the wall with no fixed cap on their
number (§6). Open: the price ladder (§7). Governs:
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

**The end window d_0.** The last puzzle's s_P = ω_P/(d_0 + ω_P), d_0 the share of income between its decent
score and the end of buying. What fixes it:
- "Everything pays, and it all lands together": the full player finishes buying "at about the time" it has
  mastered every skill and has decent scores on every puzzle; the project lead's words behind it put the end
  "exactly at the point that you're finished with all of the content" and ask that the player not have "a bunch
  of busy work to do when the game is essentially over" (11-26 22:20). So d_0 is the least the game allows.
- d_0 = 0 is not allowed: the last puzzle would then pay nothing before buying ends, a player leaving it out
  would buy everything just as soon, and "How big puzzle bonuses are" fails for it.
- Coins accrue in real time and are spent when the player returns. The least window in which the last puzzle's
  bonus can be earned and spent is therefore one return, and the typical player returns once a day (A4 "Who
  prices are set for": it "collects once a day"; note 148 §5: a session is one return).

So **d_0 is one day of the typical player's income at the end of buying**: the full player buys its last items
on the return after its last puzzle reaches a decent score. In shares of the course, d_0 = m/M_course for a
player studying m minutes a day, and

  s_P = (1 + w_t)·M_P / (m + (1 + w_t)·M_P),

the last puzzle's own days to a decent score, (1 + w_t)·M_P/m, set against one day. Unlike the other terms it
depends on m: a player who studies less a day takes more days over the same puzzle and so needs a larger last
bonus. A4 serves typical players from 15 minutes a day, so the bound is applied at m = 15. For a last puzzle of
M_P = 30 minutes and w_t = 0.1 that is s_P = 0.69; the other puzzles share what is left of 1.

**w_t.** "Clearly longer" is longer by the Weber fraction of duration judgement. Measured fractions for intervals
from 0.1 to 3 seconds are 0.05 to 0.12, mean about 0.1 (Haigh, Apthorp & Bizo, "The Role of Weber's Law in Human
Time Perception"), and the fraction rises for longer intervals (Woodrow 1930, Grondin 2010, as reviewed there).
No fraction is measured for waits of days. Why it applies: the player compares two durations, a wait and the
time solving would take, and a wait longer by less than 0.1 is not "clearly longer" for anyone, since 0.1 is
the finest such comparison measured. So w_t ≥ 0.1. Judgement of waits of days is likely coarser, which would
make w_t larger and raise every s_p; until a fraction for such waits is found, 0.1 is used and that gap stands.

## 7. Prices: open

**Income in lesson time.** With φ = n/d the typical player's coins between its n-th and (n+1)-th lesson are its
coins a day, φ·c·F·Σ_i A_i·m_i, times its days per lesson, which on average is d/n. So in expectation a lesson
interval brings c·F·Σ_{i≤n} A_i·m̄_i(n), m̄_i the expected amplifier of skill i at that point: the same at every
pace up to how m̄ depends on pace (§5: within 1.5% from 15 to 60 minutes a day). Nothing is paid at a lesson; the
lesson count is only the clock on which the typical player's expected coins are the same at every pace. Prices
can therefore be calculated in lesson time, for the expected player, with no pace as an input.

**What the prices must do**, for that player:
- **Lands together** ("Everything pays, and it all lands together"; §6): the last purchase falls one day of
  income after the last puzzle's decent score, so everything costs, in total, what the full player has earned
  by then.
- **Spending keeps pace with income** (11-26 21:42, "always some incentive to build up"; 11-27 00:20, "you
  generally cannot purchase everything before"): the typical player buys something on most returns, and its
  wallet stays small against what it spends.
- **New buildings start cheap** (11-26 22:20): when a building is built, several of its first upgrades are
  affordable at once, the price penalty falling more on buildings already upgraded.
- **Learning bounds the upgrades** (11-26 19:00, "Two currencies"): gates on skills learned stop every
  building's ladder short of its top until enough is learned.
- **Monuments** (A9; 11-27 01:09; note 148 §5): each costs more than any upgrade open when it opens and no more
  than about one day of income then; the last is bought shortly after mastery, with roughly even waits.
- **Growth stays sane** for courses of thousands of buildings (12-02 00:49): g is fixed by how much income grows
  over the course, spread over every purchase, so g → 1 as the course grows.
- **Weights**: Π_ℓ k_ℓ = F_max (A8), F_max and β_p from §6.

Ask 165's answer solved this problem on income paid per lesson with exact rules at every step; its form, a
uniform g, an irregular ladder b(ℓ), early gates and monuments priced by the wallet plus one interval's income
at opening, is the one these conditions take for the expected player, and its method is the starting point. Its
numbers are not used: they assumed five puzzles and the noticeability F_max that §6 replaces. Of ask 126 only
the counter of every purchase (now in A8) carries over.

What remains is to calculate g, b(ℓ), the gates, k_ℓ and the monument prices from the course and its puzzles on
this model. Grade 4 has no playable puzzles yet, so nothing is calculated for it.
