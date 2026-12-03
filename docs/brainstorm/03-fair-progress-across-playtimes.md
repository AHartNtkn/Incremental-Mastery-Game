# Brainstorm 03: fair progress for 15-minute and 1-hour players

Round four (2026-11-24). Prompted by the economy-pacing ask
([`theory/11`](../theory/archive/11-economy-pacing-ask.md)), which found
that income indexed by how well topics are known can even out differences in
*ability*, but can't tell apart players with different *daily time budgets*.
The project lead's view: this is a design problem for the outer loop, not something
the maths will resolve, and idle income while the game is closed isn't a
given (some incrementals, e.g. Berry, only pay while you play). Nothing here
is decided.

## The problem in one paragraph

Two players of equal ability, one playing 15 minutes a day and one an hour.
The hour player learns topics several times faster. If income accrues over
real time, both earn about the same per *day*, so the 15-minute player has
several times more money per *topic*. Prices that keep the hour player
unblocked leave the 15-minute player swimming in money; prices that make
money matter to the 15-minute player block the hour player. Theory/11 shows
that keeping both happy forces prices to grow steeply, which makes old topics
worthless as income.

## How big is the gap, and what shrinks it?

The gap is set by **which clock the economy runs on**. I ran the scheduler
simulator (`ma` policy, 200-topic synthetic graph, 6 learners) at 15, 30 and
60 minutes a day and measured, at the moment each player learned their n-th
topic, how much of each clock had passed. Code: `sim/budget_clock.py`,
output: `sim/results/budget_clock.txt`.

| Clock the economy runs on | 15-min ÷ 60-min player, per topic learned (n = 25 to 150) |
|---|---|
| Calendar days (idle income) | 5.9 to 7.3× |
| Calendar days × knowledge income rate | 6.3 to 8.0× |
| Number of tasks done | 2.0 to 2.2× |
| **Minutes of study done** (at standard task durations) | **1.2 to 1.5×** |
| Minutes of study × knowledge income rate | 1.4 to 1.6× |

Two things stand out.

1. **The real gap is bigger than the 4× budget ratio.** A lesson costs
   8+ minutes and reviews come first, so at 15 minutes a day there's room for
   about one lesson; at 60 there's room for many. Calendar-time income is off
   by about 7×, so κ is worse than theory/11 assumed.
2. **Counting study minutes almost removes it.** The leftover 1.2 to 1.5× is
   real extra work: the 15-minute player's topics are older in calendar
   terms, so they've done more reviews per topic. Paying them a bit more per
   topic for that is honest, not a leak. Counting tasks instead of minutes is
   worse because reviews are short and the slow player does more of them.

So the most promising family is the one the project lead pointed at: **earn only
through play**. The details below are about doing that without losing what
the idle framing gave us, and about absorbing the leftover 1.5×.

---

## Family A: change the clock (earn through play)

### A1. Wall-clock active income ("the town runs while the game is open")

The Berry model: production runs in real time, but only while the app is
open.

- **For:** simple, familiar, kills the budget gap on paper.
- **Against:** it pays for having the game open, not for studying. In our
  game the scheduler often has nothing to give (reviews wait a day or more),
  so a player can leave the tab open and earn. That brings the budget gap
  straight back, in its least dignified form, and rewards dawdling inside
  tasks. **Not recommended.**

### A2. The study clock ("the town runs on your study time")

Production happens only during tasks, and each task advances the town's
clock by its **standard duration** (what the task is budgeted to take, as in
the scheduler), not by how long the player actually took. Income rate is
still set by what you know:

```
money = Σ over tasks done  (standard minutes of the task) × r(knowledge)
```

- **For:** per-topic money is nearly independent of daily budget (1.2 to
  1.5× in the table, vs 7×). Prices can then be tuned to the decisions.md
  target ("can almost always afford one available topic, not necessarily
  all") for everyone at once, without steep growth. It also fixes
  **attendance**: a week away earns nothing extra, so there's no pile of
  money on return. Standard durations mean dawdling and rushing both earn
  nothing extra, and tasks are rationed by the scheduler, so there's nothing
  to farm.
- **It keeps the ghost structure:** what you know still sets the rate, and
  the research-bar boosts still raise it. Your actions set how long the
  town runs, not how much a single action pays.
- **Against:** it gives up "income while you're away" from brainstorm 01's
  core equation. Money is now closer to pay-per-action: an hour of study
  pays about the same whatever you studied, scaled by how much you know.
  That's the principle we'd be revising, and it's the project lead's call.
- **Details to settle:**
  - *Failed lessons.* Credit their time (it was real study, design.md's "Honest, never harsh"
    says failure isn't punished), maybe at a reduced rate so failing is
    never the better deal. Since retakes are free and passing is what
    unlocks the next building, there's no incentive to fail on purpose.
  - *Reviews vs lessons.* Paying reviews at their full minutes is what
    leaves the 1.5×. Paying reviews by how much stability they add
    (brainstorm 01, cross-cutting 1) would pay overdue reviews more and
    early ones less, and probably narrows it further. Untested.

### A3. Harvest: the study clock, delivered over time

A2 with an idle game's feel. The money a session's study earns isn't paid
on the spot; the town works it off over the following hours (say, spread
over a day), so production is visibly running while you're away. When you
come back, anything not yet delivered is paid at once, so nothing is lost by
returning early or late.

- **For:** totals are exactly A2's, so the fairness carries over, but the
  player still comes back to "look what happened while I was gone". It also
  echoes the research bar: today's study is tomorrow's output.
- **Against:** the delivery is cosmetic, and an attentive player may notice
  it never changes anything. A town that goes quiet after a day away is
  accurate but less lively than an endless idle trickle.
- **Framing ideas:** provisions or commissions your work sets up, which the
  workers then carry out; caravans dispatched by a session that arrive over
  the next day.

### A4. Charge, then run (a battery)

A variant of A3: study charges a store (provisions, commissions, a
"workforce" pool), and production draws it down over real time at a rate set
by knowledge. When the store is empty the town rests; it never decays.

- **For:** same totals as A2 if the store is drained fully; more legible as
  a resource ("you've set the town 6 hours of work").
- **Against:** if production *rate* depends on knowledge at drain time
  rather than at charge time, a review between sessions shifts value around;
  minor, but it means the store needs a clear rule. A visible "empty" state
  can read as a nag, which brushes against design.md's "Honest, never harsh". Prefer A3 unless
  the store itself is fun to manage.

### A5. A small capped offline trickle on top

Keep A2/A3 as the main income, and add a little idle income while away,
capped per day (and not banking beyond, say, one day).

- **For:** the number always moves a little, even for a player who's away.
- **Against:** it reintroduces the calendar-time gap, but bounded. If the
  trickle is X per day and a lesson earns A, a 1-lesson-a-day player gets
  A + X per topic and a 4-a-day player A + X/4; with X = A/4 that's about
  1.2× extra, on top of A2's 1.5×. Sized right it's a feel mechanic, not an
  economy.

### What doesn't help with budgets

- **Offline caps** ("idle income stops after 8 hours"): both daily players
  hit the cap, so both earn the same per day and the per-topic gap is
  untouched. Caps address attendance (a week away), not budgets, and they
  forfeit income, which theory/11 already found dominated.
- **Limiting lessons per day** so the hour player can't run ahead: it would
  shrink the gap, but it's artificial waiting and it overrides the
  scheduler (CLAUDE.md's "Calculate, don't guess and check"). Rejected.

---

## Family B: accept the gap, change what money does

These keep idle income and accept that slow players hold more money per
topic, then make sure that money still means something.

### B1. Two currencies by source

Topics are bought with a currency earned by study (A2 for that currency
only, e.g. "insight" or "commissions"); an idle currency ("gold") buys
everything that doesn't gate learning: town beautification, the wonder,
cosmetics, district projects.

- **For:** keeps visible idle income, and the gate is fair.
- **Against:** gold must never buy anything that raises insight, or the
  gap leaks back in. So gold is a cosmetic currency, and the 15-minute
  player will have heaps of it, which is the "money that doesn't matter"
  problem moved to gold. Also a second currency for the player to learn.

### B2. Sinks for the surplus

Tune prices for the fast player and give slower players somewhere
worthwhile to put the excess: the wonder, buildings' optional extras,
decorations, district festivals. These must not raise income (theory/11's
"neutral sinks").

- **For:** easy, very idle-game-like.
- **Against:** with calendar-time income the surplus is most of the slow
  player's money (about 6/7 of it), so their game becomes a decoration
  game. As a *companion* to A2, absorbing the leftover 1.5× (about a third
  of the slow player's money), it's a good fit.

### B3. Adapt income to pace ("momentum")

Theory/11 Q2: scale idle income by an estimate of the player's recent pace.
In effect this is the study clock seen through a lagging estimator: it pays
per unit of progress, but indirectly, with a lag at the start and after
every change of habit, and with odd incentives (a player who learns less
for a week sees income drop for a while after). A2 gets the same result
directly and transparently. **Not recommended over A2.**

### B4. Seasons cap the accumulation

Brainstorm 01's Concept F: the town's economy resets each season,
knowledge doesn't. Theory/11's Proposition 1 has the slow player's surplus
growing with everything ever spent; a reset stops it accumulating across
seasons. It doesn't change the per-topic gap within a season, so it's a
companion to other options, and a big structural decision in its own right.

### B5. Prices posted at the start of each session

Theory/11 notes that an hour player with two or more lessons in one session
gets blocked if each purchase raises the next price. Posting prices at
session start removes that. With A2 the cost (the slow player can always
afford one more at the same price) is small because nobody is far ahead.
Cheap to add.

---

## Family C: give long sessions something besides lessons

If the hour player's extra time went into things other than new topics,
budgets would matter less for pace. The honest version is the **wonder /
projects**: a capstone that applies many skills is real learning,
not massed practice, and it's a natural home for long sessions. But the
scheduler will still hand an hour player more lessons, and we shouldn't
stop it, so this changes how the hour feels, not the economy. More practice
on already-learned topics is out: it's massed practice, and the
schedule, not the player, decides when a review comes up (design.md).

---

## Leaning (adopted 2026-11-24 as a capped harvest; see decisions.md)

**A3 (harvest, on the study clock), with B2 sinks for the leftover and B5
session prices.** Optionally a small A5 trickle for feel.

- It closes most of the gap (7× to about 1.5×) using the clock alone, and
  what's left is real extra work.
- It fixes attendance as well, with no caps and nothing forfeited.
- It keeps knowledge as the rate and the research bar as the main lever.
- It keeps the "come back to see what happened" feel, since the town works
  off your study over the next day.

**The cost, and the decision for the project lead:** money stops accruing purely
with time. "Income comes from what you know, continuously, while you're
away" (brainstorm 01) becomes "income comes from what you know, while you
study, delivered over the next day". If that's acceptable, theory/11's Q1
largely dissolves (κ ≈ 1.5 instead of 3 to 7) and the remaining pacing
questions are about ability and bursts.

## Open questions

1. Is giving up pure idle income acceptable, given A3's delivery keeps the
   feel?
2. Should reviews earn by study minutes or by learning value (stability
   gained)? The latter fits "payoff equals learning value" better and may
   narrow the 1.5×; worth a simulation.
3. How do failed lessons pay: full minutes, reduced, or nothing?
4. Does the delivery window (A3) want to be a fixed day, or until the next
   research bar fills, tying the two timers together?
