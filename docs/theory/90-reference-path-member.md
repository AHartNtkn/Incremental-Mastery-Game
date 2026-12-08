# 90. The reference member of the planner's class run

**Now:** Withdrawn (2026-12-08 index correction): the reference player is removed (note 161; the project lead 12-02 00:25). The status below is the note's history.

**Status:** rule (decision 2026-11-29 "The reference path is the envelope of the fastest member playing the game's loop (note 90)"; review 2 passed). Research by Claude, 2026-11-29, thread "Build the
reference-path simulator run"; review 1 failed (F1: the planner's model has no inspiration, and on the
stub the lesson's price holds the fastest member back on day 1;
`docs/reviews/theory/90-reference-path-member-review-1.md`); amended
2026-11-29: the member plays the game's own loop (§1 "Amended after
review 1", Rule R); review 2 passed (`docs/reviews/theory/90-reference-path-member-review-2.md`). Implemented by
`game/tools/reference_path.ts` (tool `reference-path` in
`procedure/owners.json`). On the stub course: Q = 100 (daySeed's period,
no rotation period at the game's 15-minute budget); every start is held
by the price at return 1 and builds at returns 0, 2, 3, …, 7; six lesson
orders. Governs: the reference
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
every return while a lesson is open is the fastest. ~~Its building times
are fixed: the j-th building at return j, so t_c = (N − 1)·δ₋ for N
lessons.~~ (Withdrawn after review 1: the lesson's price can hold a
return back, so the building times are the game's; see "Amended after
review 1" below.)

> **Amended 2026-12-01: no lesson cap.** λ₊ = 1 was note 11's
> calibration, measured when a lesson took about 8.5 minutes. Lessons are
> now planned at a careful correct run (grade 4's median is about 4
> minutes), the planner fits several into the game's budget, and the
> student may take as many lessons a day as they want (the project lead,
> 2026-12-01). No pace bounds the class from above, so there is no
> fastest member. The reference member is the one this note's Rule R
> already plays: it returns at every daily return, passes everything,
> and follows the game's plan at the budget the game gives it (§2),
> taking however many lessons that plan holds. When a lesson is open and
> the plan holds none, it takes the offer's first lesson (§2 as amended). Note
> 88's guarantee table already gives the guarantees to members "at least
> as rich as the reference". A member who studies beyond the plan learns
> faster, so it has fewer coins at each content state than the reference,
> and it can wait for a level or buy after completion. That limit on who
> the guarantees cover is the residual of §5. The paragraph above about
> one lesson at each return is superseded by this one.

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

**Amended after review 1: the game's loop, not the planner's model.**
The planner's model has no inspiration, but the game charges a lesson's
price in inspiration (`game.ts` buy, `canAfford`). Review 1 measured on
the stub that a member who returns daily, passes everything, harvests
every ripe field and takes the planner's lesson is held at return 1
(store 174 ✨ against a price of 231 ✨) and takes 8 returns for 7
lessons. That member follows the planner and is in note 11's class, and
the class model already allows it: a slot the player cannot afford is
blocked and the lesson is lost (note 11 §1.1, A0). So the fastest member
the game allows is the one that plays the game's loop: at each return
`advance` (which plans the day with planDay) and then `completeToday`,
the all-pass follower the research forecast uses (collect the ripe
inspiration, do the day's research, build the planned lessons the store
pays for). It takes at most λ₊·δ₋ = 1 lesson a return, and fewer where the
price holds it. The derivation above still gives the planner's side: at
the course rule's budgets the plan holds one lesson a day. The building
times are now the game's, not j·δ₋.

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
= 15 is a provisional stopgap (game/README.md choice 5), and so are the planner's own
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

> **Amended 2026-12-01: it arises, and the member takes the lesson.**
> On grade 4, 42 of the 270 lessons take longer than the 15-minute
> budget, and the first start reached a return with lessons open and
> none planned at return 66. The student may take as many lessons as
> they want (the project lead, 2026-12-01), and the game now offers every ready
> lesson at any time, ranked by the planner's offer first (`game.ts`
> lessonChoices, commit 2b86c3ec). On a return where a lesson is open and
> the plan holds none, the member does the day's plan and then takes the
> offer's first lesson. This is the least departure from the plan that
> still finishes the course: a member who never takes a lesson longer
> than the budget never finishes, so it cannot be the reference. Its
> study goes into its record, so the game's budget for it rises on later
> days, as it would for any player. The run refuses only a return where
> a node is unbuilt and the offer is empty.

## 3. The start day: every start is equally fast, so the reference is their envelope

> **Amended 2026-12-01: the planner reads the town's days.** The game
> now gives the planner its state in the town's own days: time counts
> from the day the town was founded and each unit's last practice is
> shifted with it (`game.ts` townState; decision 2026-12-01 "The
> planner's seed counts the town's days"). Memory depends only on
> t − last, so the state is the same; the two things that read the clock
> itself, the rollout seed (daySeed) and the rotation phase (phaseOf),
> now read the town's day. Two members with the same history get the
> same plan whatever day they started, so every start residue is the
> same member and Q = 1. The envelope rule below is unchanged; it is
> taken over one start because only one differs. On grade 4 one start
> takes about six minutes, so the 100 seed residues, and the rotation
> periods met late in the course, made the run take hours.

The planner's day depends on the calendar day t through the rollout seed
(`daySeed(t)` in game.ts) and, in the "rotate" regime, through the
basket phase t mod P (`phaseOf`). Measured on the stub course at 15
minutes: over start days 0, 1, 2, 3, 5, 8, 13, 20, 20785, 20786 and
21000, three starts take area before mult1 and eight take mult1 first.
So "the fastest member" is not one path. Every start day gives a member
at the fastest pace the game allows, possibly with a different order (and, where the price holds it, different building times).

Note 85 settles how to take one reference from members that can each be
lowest somewhere: the pointwise lower envelope, "a synthetic member who is
at or below every real one by construction, so nothing is refused". Note
88 kept the reference fastest and moved its puzzles to the curated best.
It did not change how members at the same pace are combined. The table
in note 88 §4 gives the guarantees to members "at least as rich as the
reference". Within the fastest set, only the envelope is at or below
every member at every return. So:

**Rule R (the reference path; amended after review 1).** Run the member of §§1–2, playing the game's loop, from each start
residue t₀ ∈ {0, …, Q − 1}, where Q is the period in t of everything the
planner's day reads from the calendar: the least common multiple of the
period of daySeed, computed from the function, and of every rotation
period P that occurs in those runs. Q is found by running the residues of
the seed period, then extending to the lcm if a rotation period occurs,
and repeating until Q stops growing. Every start is read through the
same returns, j = 0, …, R − 1, where R − 1 is the latest start's
t_c + δ₋ (a start that finishes earlier keeps playing the loop). Then:

- building j is built at the latest return at which any start builds
  its j-th building;

- m̄_j = min over starts of the start's mean amplifier over [j, j + 1):
  (1/n_j)·Σ_i ∫_j^{j+1} m_i dt over the n_j buildings that start has
  built by return j, with m_i = log(1 + S)·min(1, R/TARGET) of the
  building's unit (coins.ts amplifierDays). The memory is the memory after
  that return's tasks: the fastest member does its day's work at the
  return;
- L_j = min over starts of the town's knowledge L when the member arrives
  at return j, before that return's tasks, collected by coins.ts
  collectKnowledge and startKnowledge exactly as the game collects it.

The envelope's base production at each return, u·m̄_j times its building
count, is at or below every start's, since both factors are. (With
levels bought the weights k^(ℓ−1) enter, which the coin schedule's own
reading of m̄ approximates; that is coin-schedule.ts's reading, not this
note's.) The envelope's buildings carry their order
of building as ids, because which node is j-th differs between starts.
The coin schedule reads only their returns.

**Monuments and puzzles.** The content contract (`mastery-dag/1`,
game/src/content/schema.ts) declares no puzzles or monuments, and no
content declares them. The path therefore has none. A DAG that declares
them is refused until the contract says which units each puzzle uses.
The envelope would then also need a rule for opening returns: the latest
opening over starts is the one at or below every member's open days, as
above.

*2026-11-30:* the contract now says it (decision 2026-11-30 "A monument
opens when the units its puzzle's moves use are learned"). Monuments and
their puzzles are town content (`game/content/<subject>/town.json`); the
units a puzzle uses are the catalog owners of its moves (note 76 §4 item
5), and each monument opens on the envelope at the latest opening over
the starts, as this paragraph says. A DAG that declares them is still
refused: they belong to the town file.

## 4. What the run computes and refuses

- It reads the DAG with the game's `normalize`, builds the planner
  `Model`, and plays each start's member in the game's loop: `newGame`,
  then at each return `advance` and `completeToday`, on a clock it sets
  (UTC, each return at the start of a lattice day).
- ~~It refuses a return that builds more than one lesson (faster than
  λ₊·δ₋), and a return with a lesson open for which the planner plans
  none at the game's budget (§2's case: then only "study more" would
  move the member, which no source models).~~ (Amended 2026-12-01: the
  one-lesson refusal is gone (§1 as amended), and on a return with a
  lesson open and none planned the member takes the offer's first lesson
  (§2 as amended). The run refuses only a return where a node is unbuilt
  and the offer is empty.) It names the start, the
  return, the budget and the regime. A lesson held by its price is not
  refused: that is the member's pace.
- It refuses a DAG with puzzles or monuments (§3).
- It writes the path as JSON in the shape of `ReferencePath`, with its
  provenance (the DAG, the inputs, Q).

Nothing in it is a chosen number. The sources fix δ₋ = 1 (λ₊ = 1 is withdrawn, §1 as amended), and
the game fixes the budget, the seed and the memory model, some of them
provisional (§2). The envelope rule is note 85's.

## 5. Residual

- ~~The class's pace is note 11's calibration. A member faster than one
  lesson a day, for example by "study more", is outside it.~~
  (2026-12-01: no pace bounds the class. A member who studies beyond
  the plan is faster than the reference and has fewer coins at each
  content state, so note 88's guarantees do not cover it: it can wait
  for a level, and it can finish buying after completion. Whether the
  coin rules can cover every pace, for example by tying coin income to
  study rather than to days, is open and listed in
  the research candidates file (removed 2026-12-07; see git history).)
- The clock: each return is at the start of a lattice day, in UTC. A
  return 24 hours after the last harvests every field that came in since
  (fields ripen over TUNING.ripenDays), so the hour should not matter;
  review 1 measured the same hold at start hours 0, 6, 12 and 18. That is
  a measurement, not a proof, and the run does not vary the hour.
- The member harvests and builds at the return. A member who returns
  later in a day has more ripe inspiration, which can only help it.
- The envelope's ids are ordinals, so a later rule that ties a level or
  puzzle to a specific node needs the per-start paths, which the run
  keeps in its output.
