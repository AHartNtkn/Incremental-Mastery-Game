# Brainstorm 03: fair progress for 15-minute and 1-hour players

2026-11-24. The measurement behind design.md A3's study-funded harvest
(registry questions Q-PLAYTIME, Q-LOOP and Q-RIPEN). The options compared
at the time, and the ones not taken, are in git history.

## The problem

Two players of equal ability, one playing 15 minutes a day and one an hour.
The hour player learns skills several times faster. If income accrues over
real time, both earn about the same per day, so the 15-minute player has
several times more money per skill. Prices that keep the hour player
unblocked leave the 15-minute player swimming in money; prices that make
money matter to the 15-minute player block the hour player.

## The measurement

The gap is set by which clock the economy runs on. The scheduler simulator
(`ma` policy, 200-skill synthetic graph, 6 learners) was run at 15, 30 and
60 minutes a day, measuring, at the moment each player learned their n-th
skill, how much of each clock had passed. Code: `sim/budget_clock.py`;
output: `sim/results/budget_clock.txt`.

| Clock the economy runs on | 15-min ÷ 60-min player, per skill learned (n = 25 to 150) |
|---|---|
| Calendar days (idle income) | 5.9 to 7.3× |
| Calendar days × knowledge income rate | 6.3 to 8.0× |
| Number of tasks done | 2.0 to 2.2× |
| **Minutes of study done** (at standard task durations) | **1.2 to 1.5×** |
| Minutes of study × knowledge income rate | 1.4 to 1.6× |

1. **The real gap is bigger than the 4× budget ratio.** A lesson costs
   8+ minutes and reviews come first, so at 15 minutes a day there's room
   for about one lesson; at 60 there's room for many.
2. **Counting study minutes almost removes it.** The leftover 1.2 to 1.5×
   is real extra work: the 15-minute player's skills are older in calendar
   terms, so they've done more reviews per skill. Counting tasks instead of
   minutes is worse because reviews are short and the slow player does more
   of them.

## What was adopted

Income runs on the study clock: each task advances the town by its
standard duration, not the time actually taken, at a rate set by what the
player knows. The money a session's study earns is delivered over about the
following day, so the town visibly produces while the player is away, and a
week away earns nothing extra. This is the harvest of design.md A3, which
the project lead accepted on 11-24.

## Still open

Paying reviews by the stability they add, instead of by their minutes,
would pay overdue reviews more and early ones less, and may narrow the
leftover 1.2 to 1.5×. Untested (design.md Part D item 1).
