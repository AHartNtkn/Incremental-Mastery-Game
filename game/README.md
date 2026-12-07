# Mastery Town: the dev prototype

A browser prototype of the incremental mastery game: a town whose buildings
are the skill DAG's lessons, an inspiration economy funded by study, research
bars as review timers, and the derived day planner deciding what is on offer.
It reads its content from data: a subject's DAG file and item modules, its
town folder (`game/content/<subject>/town/`: layout, monuments, a folder per building with its upgrades and SVG art; [TOWN.md](TOWN.md)) and
the coin schedule the game pipeline builds for it
(`game/content/<subject>/coin-schedule.json`). Nothing about a subject is
hard-coded. The game runs only real subjects (grade 4 is the demo DAG); the hand-written stub course is a test fixture in `game/test-fixtures/stub/`.

```
npm install
npm run dev        # open the printed URL; add ?dev for developer tools
npm test           # core rules: memory model, inspiration, planner, a month of simulated play
npm run typecheck
```

`?content=<subject>` runs that subject's DAG and `?content=stub` the small built-in stub;
without it the game runs the only subject with a DAG (the first by name when there are several).
The game is saved in the browser (per subject); developer tools can export
and import the save as a file, start a new town, and move the clock forward
by an hour, six hours, a day or a week.

## How it plays

The screen is the town and one counter (inspiration and its collect button, the meter, how fast
it fills and when it fills or stops, when the next day starts, and how many
of the offered plots can be built today). There is no menu, panel or log.
Text is only what is essential, and the test is that the player can always
predict what happens next ([design.md](../docs/design.md), "Philosophy: the player's screen"): every bar
shows a ticking countdown and the icon of what comes when it fills. Anything to do shows as a
bubble over the town; tapping a bubble is the only way into a task. The
design is in [`docs/brainstorm/09-the-screen.md`](../docs/brainstorm/09-the-screen.md).

- **Bubbles.** Research over a built building (a review), build over a plot
  (a lesson, showing its price and what it pays). Each shows what it pays
  before you start; one tap starts it. Task rewards are inspiration (✨) marked ⏳
  that comes in over the day; the counter's button collects what has come
  in. A build bubble you can't pay for yet says, when tapped, when enough
  will have come in.
- **Today.** At the first visit of each day the game lists the research
  due today: every building whose skill FSRS-6 schedules for review (its
  interval at desired retention 0.9 has run out). Every available plot
  shows a build bubble at all times, with no order; take as many as you
  want and can pay for (decision 2026-12-01 "No cap on the lessons a player
  takes"). Nothing depends on how long you study (decision 2026-12-07).
- **Fast forward.** The ⏩ button in the corner moves the clock on a day.
  It is a prototype testing aid, not part of the game.
- **A task** opens in a card over the town straight from its bubble and
  closes when it is over. Building costs the day's posted price
  and is the lesson: a worked example you walk through with the guide (you
  make every move; each step shows its goal and direction together), one
  with hints, then the ones that count, on fresh numbers. Three dots and one
  short line show where you are and whether it counts. A miss leaves the
  plot laid out and says when trying again (free) comes. Research is one
  problem that counts. After a miss, "Show me how" picks up that same
  problem where it went wrong: your sound moves stay, and the guide directs
  the rest, explaining the steps of the skills you got wrong (note 25 C5,
  `interfaces/src/engine/correction.ts`). A failed lesson that blames an
  earlier skill is a failed retrieval of it: FSRS's lapse brings its research
  due, and on a later day it takes that skill's mastery away, which closes
  the lesson until research restores it.
- **Inspiration** (decision 2026-11-26 "The learning currency is
  inspiration, not timber"). Passed lessons and all research inspire the
  town at their standard minutes × the town rate; it comes in over a day
  and the counter's Collect button takes it. The town holds just under two
  buildings' worth; while it is full, nothing more comes in (nothing is
  lost). Finishing a construction inspires the next one with a little of
  its price, at once.
- **Coins** (🪙, choice 14) come in all the time from the buildings whose
  workshop you open, more from buildings whose research is up to date. A
  coin over a building means it has something to buy now. Each building's
  levels are flourishes that make it produce more, opened by knowledge.
  None of this is shown yet: until the level prices can be computed
  (choice 14) the only purchase would be the free opening, and coins would
  pile up with no use, so the game hides the coin side.
- **Tapping a building** gives its research countdown; tapping the town
  hall says when the next day starts and that it brings the day's plots and
  research.

## Content contract

> Until some subject's pipeline writes its `dag.json`, the game runs its
> built-in stub.

The game names no subject ([`src/content/load.ts`](src/content/load.ts)). A
subject is any `content/<subject>/dag.json` (the subject's dag stage) in schema `mastery-dag/1` (defined in
[`src/content/schema.ts`](src/content/schema.ts); the earlier
`content/grade4/README.md` that documented it was deleted with the old
DAG), and item modules
on the engine in `interfaces/src/<subject>/index.ts` (the interfaces stage), exporting `CATALOG` and
`ITEMS` keyed by the DAG's item ids. Each module that lands replaces its
placeholder automatically. A DAG item with no module yet runs as a
placeholder: its worked example as one fixed typed-answer problem
(`src/content/fallback.ts`). Views are chosen in
`src/ui/widgets.tsx`: a compiled item draws with the interfaces' own renderer
(`interfaces/src/render/ItemView.tsx`, drag and drop on its layout); a
placeholder gets an answer box; an item with no view yet runs in a generic
view (its text rendering plus the engine's offered moves as buttons).

| Path | What it holds |
|---|---|
| `src/core/memory.ts` | Per-unit FSRS-6 with its stability floor and interval rule |
| `src/core/planner.ts` | The day's plan: FSRS-6's due reviews and every available lesson |
| `src/core/economy.ts` | Rate, price, inspiration coming in; the tuning numbers |
| `src/core/game.ts` | Game state and every rule that changes it (pure functions) |
| `src/core/blame.ts` | One attempt's log → per-unit outcomes |
| `src/content/` | The schema, the loader, placeholders, and the stub package |
| `src/ui/` | Town, the task card, item runner, widgets |

## Choices made here (simplest reversible option; each can be changed)

These fill gaps no decision covers yet. None is settled design.

1. **One building per DAG node.** The town is data: each subject's folder
   `game/content/<subject>/town/`, laid out in [`TOWN.md`](TOWN.md)
   (decision 2026-12-01 "The town is a folder per subject, with a folder
   per building"): `layout.json` places the hall and every
   plot; `monuments.json` the
   monuments, each naming its one puzzle in the subject's
   `interfaces/src/<subject>/puzzles.ts` (each opens when the units its
   puzzle's moves use are learned, `src/content/monuments.ts`; the screen
   draws it once open, sells it for its Rule M″ price and then runs its
   puzzle, `src/ui/Monument.tsx`; grade 4's puzzles are written by its
   `puzzles` stage, `content/grade4/procedure/tools/puzzles.py`, note 116); and `buildings/<node>/` holds each building's
   own upgrades (`building.json`, the same number for every building), its
   SVG and one SVG per upgrade. It is the authored layout of decision
   2026-11-23; the stub's is seeded from the stopgap below, placeholder
   art. The stopgap, for whatever the folder leaves out: a fixed spiral
   around the town hall ordered by depth, outside every authored plot,
   and a placeholder house from `game/content/town-defaults/stopgap/`
   tinted by a hash of the skill id (`src/content/town.ts`); the game says
   how many buildings stand on it. Only buildings and plots with work on
   them are drawn.
2. **Rate** (no longer a choice: decision 2026-12-02 "Skill prices grow by
   one multiplier, scaled from the first lesson to the end harvest"): a
   credited minute earns s·q^n·h after n skills bought, h the mean over
   learned units of ln(1 + S). `src/core/economy.ts` `skillEconomy`
   computes s and q from the course when it loads.
3. **Price** (no longer a choice, same decision): the next skill costs
   P₁·q^n, live, so each purchase raises the next. The town starts with
   the fund that buys its first six skills back to back. No share is freed
   on a first attempt. The store has no capacity (decision 2026-12-01
   "The storehouse has no capacity").
4. **What is coming in** arrives over one town-wide window of about a day (TUNING.ripenDays = 1, the window the project lead accepted, design.md A3; no longer a choice), all of it: there is no full town to pause it.
5. **The day's plan** (`src/core/planner.ts`; decisions 2026-12-07 "The schedule does not plan around how long a player studies" and "Scheduling is FSRS-6's own, with nothing of ours over it"; theory note 153): a unit is due on the day its FSRS-6 interval since its last practice has run out (`nextInterval`: the age at which recall falls to the desired retention 0.9, rounded, 1 to 36,500 days). The day's reviews retrieve every due unit: skills whose units are all due go first, the most due units per minute first, and each due unit left is reviewed by its own skill. Every available lesson is offered, with no order. Nothing depends on the player's minutes.
6. **The research bar** fills from the unit's last practice to the day its
   FSRS-6 interval runs out (`researchForecast` in `src/core/game.ts`), and
   shows full on that day. Practice of a building that uses it resets it,
   and the bar is recomputed from the state. A building with no research of
   its own coming shows "🔬 –".
7. **Blame**: a passed scored problem is success on every unit of K(node);
   a failed one is failure on each unit with a wrong commit, success on
   units whose commits were all right, and no update for units with no
   commit. A failure with no wrong commit fails the units the attempt left
   undone: the steps open where it stopped and any wasted commit
   (`leftUndone` in `interfaces/src/engine/correction.ts`), and the node's
   own unit only if none can be named. With one owner per commit and no
   compact holes in any compiled item this is note 25 C7b's joint update
   (decision 2026-12-01 "Per-unit outcomes are note 25 C7b's update on items
   without compact holes"). A commit's compact holes would share its outcome,
   which C7b does not allow; no item has one. *Graded since
   2026-12-01* (decision "Lessons and reviews are graded by time against par",
   `src/core/pace.ts`): in a passed item each unit's success is FSRS Easy, Good or
   Hard by its own commits' time (each since the commit before it; undo takes none
   back): Easy within the durations box (up to its slow end), Good up to r² times its
   fast end (r the box's spread), Hard past that; a failed item's are Good.
8. **Composition nodes** (newUnit null) are tracked as their own memory
   unit under the node id.
9. **Lessons** use the node's lesson items, or its gate item when none are
   written (the gate's annotated script is the worked example). *Derived
   since 2026-11-25 (theory/42 Q2):* worked example, one practice item with
   feedback, then two scored items and a third only if they disagree; the
   majority of the new unit's votes decides (`src/core/lesson.ts`). One
   memory update per unit per lesson. During the worked example and the
   practice item the player can skip to the scored items (note 25 C6c's
   "advance the gate"; decision 2026-12-01 "A player who holds a skill
   skips to the items that count"): note 42's release certificate holds
   whatever the teaching was, so a skip changes only the time spent.
10. **Standard minutes**: a DAG built by procedure P supplies each node's
    lesson and review minutes as τ = U from `procedure/durations.py`
    (theory/44). The simulator's 8 + 0.5|K| and 1.5 + 0.5|K|
    remain only as the stopgap when the DAG gives none (the stub).
11. **Guide delay** 0: every direction shows at once, in walkthroughs and
    in "Show me how" (decision 2026-11-26, "The game's guide shows each
    direction at once", from note 25 C6b). Fast guides are logged by the
    engine but nothing reads them yet, so a hold would buy no information.
    A positive delay, once something reads guide timing, shows a countdown
    bar to the direction (`src/ui/ItemRunner.tsx`).
12. **Review length**: one scored item. A review is one FSRS rating
    (note 153); note 42 Q3's value-of-information trees priced the
    scheduling decision by our deleted objective and a daily budget.
13. **Days are planned as of their midnight**: `startDay` plans with the
    clock at the day's local midnight, not from the moment the player first
    opens the day, and practice follows
    the model's day lattice: it is placed at the day's end, judged by the
    recall at the next day start and stamped there, so practice on
    consecutive days is a day apart, and a unit already practised today
    is not updated again (planner.ts applyDay, sim/mastery_sim.py
    apply_day). The plan is then a function of the state and the day, and
    the memory does not depend on the hour the player works, which the
    research countdown replays (choice 6). Day numbers are whole: day d is
    the local calendar date's UTC midnight divided by a day (`latticeDay`),
    so a learned unit's age is a whole number of days, as note 49's prefix
    continuation requires (choice 5).
14. **Coins** (notes 76 and 85; decisions "A second currency for
    interactions besides learning, gated by knowledge held" and "Coin
    levels per building, priced on the reference path, and puzzle bonuses
    summed", as amended by note 88). Coins come in all the time, with no
    collection step.
    - *Levels.* Every built building has the same line of levels
      1..ℓ_max. Level 1 opens its workshop; each level is the building's
      next flourish and multiplies its production by k:
      u · k^(ℓ − 1) · m, with m = log(1 + S) · min(1, R/0.9) of the
      building's own unit (the unit its research bar follows) and u =
      COIN_BASE_PRODUCTION, a display scale. Level ℓ costs p(ℓ) and needs
      the town's knowledge L ≥ τ(ℓ), the same on every building, so no
      action of any kind changes a price.
    - *Knowledge.* L is note 76 §3's collected node-days: each built
      node's daily node recall, by the planner's own undiscounted daily
      integral (`nodeDayFlat` in `src/core/value.ts`), collected at the
      day stamp of a practice of any of its units.
    - *Computed, never typed* (the project lead, 2026-11-26 23:08; decisions
      2026-11-26 and 2026-11-27 on coins, note 88 §§4–4b). One function
      per step in `src/core/coin-schedule.ts` takes the reference path as
      data. `referenceRun` plays the reference town's purchases with every
      open puzzle at the curated best (Rules S and M, prices p(ℓ) =
      d·Y_ref(t_ℓ) including F_ref, up to ℓ_max). `spacing` finds d, the
      largest at which the reference has bought every level by t_c + δ₋,
      by bisection in log d to adjacent doubles, refusing if finish times
      are not ordered as d. `ruleS` gives the prices and the gates τ(ℓ) =
      L_ref(t_ℓ − δ₊). `leaveOneOut` gives a_p = (δ₊ − δ₋)/(I_p + δ₊).
      Monuments (note 88 §4c, Rule M″) hold one puzzle each and open at
      the first return after its units are learned, priced then at C_j,
      the reference's base production over the return after the opening;
      the reference saves for it and its puzzle opens when it is bought.
      `monumentRefusal` refuses, naming d, F_ref(o_j) and the monument,
      when the level due at the opening costs C_j or more, and refuses a
      monument bought later than one return after it opens. Both steps
      take the least sufficient value (§4d, `leastSufficient`): the least
      v ≥ 1 with v ≥ T(v), bracketed by iterating v ← T(v) from 1 until it
      meets the requirement and bisected in log v to adjacent doubles,
      refusing if the iterates neither meet it nor rise or the evaluations
      change sign more than once, and reporting a jump. `innerBudget`
      takes T(F) = max_p 1/(1 − a_p(F)/s_p) on F's own path, with the
      steps B̄_p = (F − 1)·s_p, refusing when some a_p reaches s_p or Σ a_p
      reaches 1 (listing the puzzles latest-opening first with their
      a_p). The shares start from the run with no bonus and are iterated
      to their fixed point s_p = a_p/Σ a on F*'s path, refusing on a
      cycle. `levelFactor` takes T(k) = F*(k)^(1/(ℓ_max − 1)), refusing at
      Rule B′'s ceiling, and reports k = 1 for a course without puzzles.
      `ruleBPrime` checks Rule B′'s floor at the result. d above
      δ₋ is reported (O1 then fails for the reference). The file's header
      states how it reads the path. The inputs arrive with the content
      package (`coins` in `ContentPackage`): the planner simulator's
      reference path through t_c + δ₋ and ℓ_max (authored with the
      flourishes, about a dozen); δ₋ and δ₊ are sourced constants. None exists yet. Until all do, or while the
      calculation refuses, `coinSchedule` offers level 1 alone, which Rule
      S prices without any input (due before any income, so p(1) = 0, and
      at t₁ = 0, before δ₊, so τ(1) = 0), and lists what is missing or why
      it refused. A town keeps its levels when content grows (rule 15);
      levels beyond the schedule in force produce at its top level, so a
      refused schedule never blanks the game (game review 18 F2). While
      ℓ_max = 1 the game shows no coin side
      (`coinsShown`): with every workshop open the total would grow with
      nothing to spend it on (game-ui review 12).
    - *Picking flourishes* (the project lead, 2026-11-27 00:36). A level is a count.
      Past the opening, each building offers every flourish of its set not
      yet bought, all at the next level's price; the player picks which,
      in any order (`looks` in the save holds the order for the town's
      look; price and production depend only on the count).
    - *What the player sees.* A coin over a building marks a next level
      that is open and affordable now (the player can always predict what happens next). A level's button shows its price, what it
      adds to production an hour, and when it can be bought: the wait for
      the coins at today's income, or the knowledge it still needs and
      that research and lessons add it. A building shows what its next
      research adds to its production.
    - *Monuments and puzzles.* A monument is bought once for its price
      from the schedule (note 88 §4c Rule M″) once open; buying it opens
      its puzzle, a drag workspace offering the puzzle's moves only, in
      the session's play mode (nothing graded, no memory, no inspiration:
      note 76 Prop. 8 condition 2). Each solution's scores join the
      player's non-dominated set; the puzzle's bonus is note 85's B_p(g)
      on the hypervolume gap of that set (note 76 Prop. 8, note 82 R3),
      and income is X·F with F = 1 + Σ B_p (`src/core/puzzles.ts`,
      `coins.ts`). The real puzzles wait for the skill graph.
15. **Tolerances no goal fixes yet** (design.md Part B, "Values that rest
    on a choice no goal makes"; Part D item 7). The lesson's cost ratio
    9 : 1 between a false pass and a false fail (`LESSON_COST_RATIO`,
    declared when note 42 was applied) and the guess bound `MAX_GUESS` =
    0.05 (P §7.18 rule 9, "provisionally"). Everything computed from them
    is marked provisional with them: p* = 0.9, the most scored items, the
    count of wrong answers before a lesson waits.
