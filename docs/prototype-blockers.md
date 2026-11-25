# What still blocks a playable prototype

> **Historical (2026-11-25).** Every blocker below is settled in
> [`decisions.md`](decisions.md) except where problems come from, which is
> open problem [38](theory/38-open-problem-hands-on-tasks.md). Follow the
> decisions, not the recommendations here.

Written 2026-11-24, after reading everything in `docs/`. **Update:** 1, 2
and 5 are settled (decisions.md, "Prototype scope"): 4th-grade math first,
the player picks among ready topics, browser prototype. 3 and 4 are settled
too (no daily goal; the wonder is the end goal and pays nothing). Problem
sourcing was added as a question. The economy and the
scheduler are settled enough to build (see [`decisions.md`](decisions.md)).
What's missing is mostly *what the player actually does each day* and
*what they study*. Five decisions block building; everything else can be
tuned in the prototype.

## Blocking decisions

### 1. What subject the prototype teaches, and who plays it

Nothing is playable without a skill graph, encompassing weights, lesson
explanations and problems.

- **(a)** Elementary arithmetic (the simulator's 22-topic 4th-grade graph).
  Cheapest to write, but adult testers already know it.
- **(b)** A 20–30 topic slice the testers *haven't* learned, with
  computational, auto-graded problems.

**Recommend (b).** The things the prototype has to test (research-bar
intervals, failed lessons, harvest fairness under log(1 + I)) only happen
when the learning is real. On known material every lesson passes and every
interval grows at the maximum rate, so the playtest would measure nothing the
economy depends on. Either way, problems should come from **parameterized
generators** (fresh instances every review, exact answers), not fixed banks.
The subject depends on who the testers are; for math-comfortable adults,
something like counting/combinatorics or elementary number theory fits.

### 2. Who picks the next topic

The scheduler is a planner that decides the day's tasks, but buying topics
assumes the player chooses.

- **(a)** The planner assigns the topic; buying is a formality.
- **(b)** The planner decides how many lessons today and which frontier
  topics are ready; the player picks among those.
- **(c)** The player can start any frontier topic any time.

**Recommend (b).** (a) empties the purchase decision of the reason it exists
(affirming a topic's value by choosing it). (c) overrides the scheduler.
(b) costs no learning: in the simulator, replacing the scheduler's pick with
a random or even the *least*-ready ready topic gave the same or better scores
on every graph and learner tested (200 topics: 54.1 scheduler's pick, 60.7
random, 59.8 least-ready; slow learners 37.9 / 42.1 / 38.9; toy graph within
noise). See `sim/frontier_choice.py`. Tested with the MA-style lesson rule,
not inside the planner; the planner simply replans the next day around
whatever was picked.

### 3. How much daily study the planner plans for

The planner needs a daily time budget, and the game has none.

- **(a)** The player sets a daily goal (Math Academy does this with a daily
  XP goal); tasks keep coming after it's met, and the planner replans with
  the extra time.
- **(b)** Infer the budget from recent sessions.

**Recommend (a).** It has precedent, it's right from the first day, and an
inferred budget lags after every change of habit, the same flaw that ruled
out "momentum" income in brainstorm 03.

### 4. What the wonder is

It's committed for the first prototype but has no mechanics yet.

**Update 2026-11-24:** what the capstone problems look like is worked out in
[`brainstorm/05-wonder-capstone-problems.md`](brainstorm/05-wonder-capstone-problems.md).

**Recommend:** it unlocks when every building in the slice is built, its
capstone is a multi-part problem set drawing on many topics, finishing it ends
the prototype, and it **pays no income**. Anything it paid would need its own
fairness analysis; as a goal it needs none. Build it last.

### 5. Platform (a build decision)

**Recommend:** a browser app that runs the simulator's Python engine
in-browser (Pyodide), saving locally with an export file. One engine for
simulation and game means what we validated is what ships; the browser works
on phone and desktop with no install. This changes only if testers need
saves synced across devices, which needs a small server.

## Not blocking: tune in the prototype

- Prices: start with the next building costing a fixed multiple of one
  standard lesson-day's harvest at the current rate, posted at session start.
- The freed amount (5–10%), the storehouse size (just under two buildings),
  the ripening window (about a day), and the standard task durations.
- Art: placeholder buildings on the fixed layout; districts and visual
  variety come later.
- What money buys besides topics (extras, decorations): nothing in the first
  prototype.
- A developer fast-forward for the clock, off for testers.

## Not Anthony's call

- Engine details the prototype still needs (the lesson pass rule, how a
  review's answers map to the memory update) are filled by derivation or a
  validated component, per principle 12 as revised 2026-11-24.
- The two open scheduler items in decisions.md (a long-horizon value for a
  newly learned topic, validation on real learners) don't block: the rollout
  planner works as it stands, and the prototype is how real-learner data
  gets collected.
- One wording fix: decisions.md says g uses "the time until the topic's next
  review". The simulator used the **full interval assigned at the last
  review**, not the countdown. The prototype should do the same; a countdown
  would shrink income as each bar fills, which is the decay framing principle
  9 rules out.
