# 90. The reference member of the planner's class run

**Status:** research (Claude, 2026-11-29; thread "Build the
reference-path simulator run"); awaiting review. Implemented by
`game/tools/reference_path.ts` (tool `reference-path` in
`procedure/owners.json`). On the stub course: Q = 100 (daySeed's period,
no rotation period at the game's 15-minute budget), two lesson orders,
50 starts each. Governs: the reference
path of note 88 §4 (`ReferencePath` in `game/src/core/coin-schedule.ts`):
which planner run it is and how it is read. Update this line and the index row when
it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 88 §4 (decision 2026-11-27 "Coin budget and level
factor from the completion, leave-one-out and balance rules") makes Rule
S's reference "the fastest member following the planner with every open
puzzle at the curated best", taken "from the planner simulator". The
coin schedule reads it as data: one mean amplifier m̄ and one knowledge
level L per daily return from the first lesson to t_c + δ₋, each
building's return, and the openings of monuments and puzzles. No text
says which run of the planner that member is. Note 11 states the class
in lessons per day and days between sessions. The planner's inputs are a
study budget in minutes, a start day and the task outcomes. This note
derives the run from the sources, or says where they do not reach.

**Inputs.** Note 11 §1.1 (the class 𝓔(λ₋, λ₊, L̄, δ₋, δ₊) and its
calibration λ₊ = 1 lesson a day, δ₋ = 1 day, L̄ = 2); note 85 ("The
reference player": the member with the fewest coins, the pointwise lower
envelope, "Its L is the class minimum of L at each content state, which is
the fastest member's"); note 88 §4 (the fastest member, puzzles at the
curated best) and its table of who keeps the guarantees ("members at least
as rich as the reference"); the planner as the game runs it
(`game/src/core/planner.ts` planDay, `course-schedule.ts`, `game.ts`
startDay and assumedBudget); the coin rules that define m and L
(`game/src/core/coins.ts`, note 76 §3, Prop. 7).

## 1. The fastest pace is one lesson at every daily return

In note 11's class a member's readiness grows at λ(t) ≤ λ₊, and a session
offers ⌊z⌋ lessons. At δ₋ = 1 day and λ₊ = 1 a day the most a member can
take is one lesson at each daily return, and a member who does that at
every return while a lesson is open is the fastest. Its building times
are fixed: the j-th building at return j, so t_c = (N − 1)·δ₋ for N
lessons.

**What the planner does at that pace (read from the code).** When every
lesson and every review fits the day's budget and the course has the
shape the course rule needs (`courseSchedule` returns "hold" or
"rotate"), every candidate first day that planDay scores is exactly one
lesson while the frontier is not empty (`planDay`: "All offered
alternatives must fit", each candidate becomes one lesson), and the
rollouts continue with `courseActions`, which also gives one lesson a
day. So such a member takes one lesson every day and no review until
acquisition is complete. It is at λ₊. Measured on the stub course
(game/content/stub-dag.json): at budgets 10, 11, 12, 15, 20, 30 and 60
minutes the plan is one lesson a day for seven days. At 9 and 9.5 minutes
the regime is "outside" and the member takes four lessons in fourteen
days or fewer. At 8 minutes and below it takes none.

**Outcomes.** The fastest member passes every task on its first attempt.
A failed lesson leaves its plot laid out and costs at least one return,
so a member who fails one is slower. Passing is therefore part of being
fastest. It is the same all-pass path the game's research forecast uses
(`game.ts` completeToday, `planner.ts` nextReviewDays with rng = 0). The
run samples no outcome. The planner's own rollouts sample, with the seed
the game gives the day. That is the planner, not a choice of this run.

## 2. Its budget is the one the game gives it

A member's budget is not a free parameter of a member who follows the
planner. The game sets it: `assumedBudget` is the mean study time of the
last RECENT_DAYS days with any study, and at least TUNING.standardDayMin.
The fastest member studies exactly its plan, which is one lesson a day,
so its budget on day j is max(standardDayMin, the mean of its recent
lessons' minutes). The run computes it that way, with the game's
function, from the member's own study record.

This matters. On the stub course the lesson order differs between the
"rotate" regime (10 and 11 minutes) and the "hold" regime (12 minutes
and up), so a budget chosen by the run would choose the path.

**Where the sources stop (flagged, not filled).** TUNING.standardDayMin
= 15 is a provisional stopgap (game/README.md choice 5,
docs/prototype-blockers.md 3), and so are the planner's own
PLANNER_HORIZON_DAYS and PLANNER_ROLLOUTS. The path inherits them: it is
the reference for the planner as it stands. When any of them changes,
the stage that writes the path is stale and reruns (it lists
constants.generated.ts as an input). The run never picks a budget of its
own.

**When the game's budget is not enough for the pace.** If on some day
the game's budget is below a lesson or review cost, or the course does
not have the course rule's shape, the plan need not be one lesson. A
real player would then use "study more" (game.ts studyMore), which no
source yet models as part of the class. The run refuses and names the
day and the reason. That is the case to settle when real content
reaches it. On the stub course it does not arise (B_lesson = 10 < 15).

## 3. The start day: every start is equally fast, so the reference is their envelope

The planner's day depends on the calendar day t through the rollout seed
(`daySeed(t)` in game.ts) and, in the "rotate" regime, through the
basket phase t mod P (`phaseOf`). Measured on the stub course at 15
minutes: over start days 0, 1, 2, 3, 5, 8, 13, 20, 20785, 20786 and
21000, three starts take area before mult1 and eight take mult1 first.
So "the fastest member" is not one path. Every start day gives a member
at λ₊ with the same building times and a different order.

Note 85 settles how to take one reference from members that can each be
lowest somewhere: the pointwise lower envelope, "a synthetic member who is
at or below every real one by construction, so nothing is refused". Note
88 kept the reference fastest and moved its puzzles to the curated best.
It did not change how members at the same pace are combined. The table
in note 88 §4 gives the guarantees to members "at least as rich as the
reference". Within the fastest set, only the envelope is at or below
every member at every return. So:

**Rule R (the reference path).** Run the member of §§1–2 from each start
residue t₀ ∈ {0, …, Q − 1}, where Q is the period in t of everything the
planner's day reads from the calendar: the least common multiple of the
period of daySeed, computed from the function, and of every rotation
period P that occurs in those runs. Q is found by running the residues of
the seed period, then extending to the lcm if a rotation period occurs,
and repeating until Q stops growing. Then at each return j = 0, …, N:

- m̄_j = min over starts of the start's mean amplifier over [j, j + 1):
  (1/n_j)·Σ_i ∫_j^{j+1} m_i dt over the n_j = min(j + 1, N) buildings
  built by return j, with m_i = log(1 + S)·min(1, R/TARGET) of the
  building's unit (coins.ts amplifierDays). The memory is the memory after
  that return's tasks: the fastest member does its day's work at the
  return;
- L_j = min over starts of the town's knowledge L when the member arrives
  at return j, before that return's tasks, collected by coins.ts
  collectKnowledge and startKnowledge exactly as the game collects it;
- building j is built at return j.

Every return counts the same buildings at every start, so the minimum
is taken over like for like. The envelope's buildings carry their order
of building as ids, because which node is j-th differs between starts.
The coin schedule reads only their returns.

**Monuments and puzzles.** The content contract (`mastery-dag/1`,
game/src/content/schema.ts) declares no puzzles or monuments, and no
content declares them. The path therefore has none. A DAG that declares
them is refused until the contract says which units each puzzle uses.
The envelope would then also need a rule for opening returns: the latest
opening over starts is the one at or below every member's open days, as
above.

## 4. What the run computes and refuses

- It reads the DAG with the game's `normalize`, builds the planner
  `Model`, and plays each start's member: each day, `planDay` at the
  game's budget and seed, then `applyDay` on the all-pass path.
- It refuses if, on any day of any start, the frontier is not empty and
  the plan does not hold exactly one lesson (reviews beside it do not
  change the pace). It names the start, the day, the budget and the
  regime. That one test covers §2's cases: a budget below a cost, or a
  course without the course rule's shape, refuses only where it changes
  the pace.
- It refuses a DAG with puzzles or monuments (§3).
- It writes the path as JSON in the shape of `ReferencePath`, with its
  provenance (the DAG, the inputs, Q).

Nothing in it is a chosen number. The sources fix δ₋ = 1 and λ₊ = 1, and
the game fixes the budget, the seed and the memory model, some of them
provisional (§2). The envelope rule is note 85's.

## 5. Residual

- The class's pace is note 11's calibration. A member faster than one
  lesson a day, for example by "study more", is outside it.
- The run is the planner's model of the member, not the game's full
  loop. Inspiration prices (economy.ts) could in principle hold back a
  lesson the planner offers. Note 12's design aims to rule that out, and
  the run does not check it.
- Review items: in the game a review is a tree of items (game.ts
  sizeReviews). The planner model applies one practice per unit. On the
  path this touches only the tail return, since no review happens
  during acquisition.
- The envelope's ids are ordinals, so a later rule that ties a level or
  puzzle to a specific node needs the per-start paths, which the run
  keeps in its output.
