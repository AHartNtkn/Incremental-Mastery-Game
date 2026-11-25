# Mastery Town: the dev prototype

A browser prototype of the incremental mastery game: a town whose buildings
are the skill DAG's lessons, a harvest economy funded by study, research
bars as review timers, and the derived day planner deciding what is on offer.
It reads its content from a DAG file and item modules; nothing about the
subject is hard-coded.

```
npm install
npm run dev        # open the printed URL; add ?dev for developer tools
npm test           # core rules: memory model, harvest, planner, a month of simulated play
npm run typecheck
```

`?content=stub` runs the small built-in stub instead of the 4th-grade DAG.
The game is saved in the browser (per subject); developer tools can export
and import the save as a file, start a new town, and move the clock forward
by an hour, six hours, a day or a week.

## How it plays

The screen is the town and one counter (coins, the harvest meter, and how
fast it fills). There is no menu, panel or log. Anything to do shows as a
bubble over the town; tapping a bubble is the only way into a task. The
design is in [`docs/brainstorm/09-the-screen.md`](../docs/brainstorm/09-the-screen.md).

- **Bubbles.** Research over a built building (a review), build over a plot
  (a lesson, showing its price and what it pays), and harvest over the
  granary. Each shows what it pays before you start; one tap starts it.
- **Today.** At the first visit of each day the planner plans the day for
  the study time of your recent days (15 minutes at first): which buildings
  get research (reviews) and how many plots (lessons). One build bubble
  shows per lesson left, chosen by the planner.
- **Fast forward.** The ⏩ button in the corner moves the clock on a day.
  It is a prototype testing aid, not part of the game.
- **A task** opens in a card over the town straight from its bubble and
  closes when it is over. Building costs the day's posted price
  and is the lesson: a worked example you walk through with the guide (you
  make every move; the goal shows first and the direction after four
  seconds), one with hints, then one that counts, on fresh numbers. Three
  dots show where you are. A miss leaves the plot laid out; trying again is
  free. Research is one problem that counts; after a miss the guide can
  walk you through that same problem.
- **Harvest.** Passed lessons and all research fund the fields at their
  standard minutes × the town rate; the harvest ripens over a day and the
  granary bubble collects it. The granary holds just under two buildings'
  worth; while it is full, ripening waits (nothing is lost). Starting a
  construction frees a little of its price for the next one.
- **Tapping a building** says when its research is due, in plain words.
- **The wonder** appears once a few buildings stand and opens when every
  building stands. Its capstone is not built yet.

## Content contract

> The 4th-grade DAG and its interfaces were deleted on 2026-11-25 to be
> rebuilt from scratch under the project's procedure. Until a new
> `content/grade4/dag.json` exists, the game runs its built-in stub.

`content/grade4/dag.json` in schema `mastery-dag/1` (defined in
[`src/content/schema.ts`](src/content/schema.ts); the earlier
`content/grade4/README.md` that documented it was deleted with the old
DAG), and item modules
on the engine in `interfaces/src/grade4/index.ts`, exporting `CATALOG` and
`ITEMS` keyed by the DAG's item ids. Each module that lands replaces its
placeholder automatically. A DAG item with no module yet runs as a
placeholder: its worked example as one fixed typed-answer problem
(`src/content/fallback.ts`). Views for the real interfaces are in
`src/ui/widgets.tsx`: the 4th-grade slot kit gets a worksheet view (each slot in
layout order, opening once the slots it reads are filled); an item with no view yet runs in a generic view
(its text rendering plus the engine's offered moves as buttons).

| Path | What it holds |
|---|---|
| `src/core/memory.ts` | Per-unit capped FSRS, ported from `sim/mastery_sim.py` |
| `src/core/planner.ts` | The rollout day planner, ported from `sim/mastery_sim.py` |
| `src/core/economy.ts` | Rate, price, storehouse, ripening; the tuning numbers |
| `src/core/game.ts` | Game state and every rule that changes it (pure functions) |
| `src/core/blame.ts` | One attempt's log → per-unit outcomes |
| `src/content/` | The schema, the loader, placeholders, and the stub package |
| `src/ui/` | Town, the task card, item runner, widgets |

## Choices made here (simplest reversible option; each can be changed)

These fill gaps no decision covers yet. None is settled design.

1. **One building per DAG node**, on a fixed spiral around the town hall
   ordered by depth, so the layout is the same for every player. Only
   buildings and plots with work on them are drawn. Topics are colours, not
   districts, for now. Placeholder art.
2. **Rate** = 10 × (1 + Σ over learned units of log(1 + I)), I the unit's
   stability (its full interval at the 90% target, as prototype-blockers
   asks). The 1 is a town hall so a new town earns; the 10 is display scale.
3. **Price** = one mean standard lesson's minutes × the rate at day start,
   so one passed lesson funds about one building. The storehouse is 1.92
   prices and the freed share is 0.08 = 2 − 1.92, so a full storehouse plus
   the freed resources covers exactly a second building (theory/13). A new
   town starts with a full storehouse.
4. **A full storehouse pauses ripening** rather than discarding the harvest.
5. **The planner** is the simulator's rollout planner (H = 10 days, 8
   rollouts, the same candidate plans) **without the LP candidate**, which
   needs an LP solver in the browser. *Derived since 2026-11-25:* rollouts
   score discounted daily integrals and end with the terminal value
   V = (L + U) / 2 of theory/41 §3 (`src/core/value.ts`), and the lessons
   offered are the best lesson scores of theory/41 §5, one more than the lessons left (theory/47),
   replacing the readiness cutoff of 0.45 (which survives only inside the
   Math Academy-style continuation policy the rollouts follow). The
   discount δ = 1/180 per day is a declared convention: its mean horizon is
   the 180-day evaluation length of theory/10. **δ is provisional**: no
   result fixes it. Note 46 makes the objective gain, then bias, so δ is
   only a computational device. The two-root counterexample rules out a safe
   all-state threshold. On a single root with one unit the planner uses a
   gain-optimal continuation directly. The saved day event gives the model
   gain and bias guarantees at its budget. [Proofs](../docs/theory/48-bias-terminal-value-resolution.md).
   Whether δ can be removed is open problem 49 ([ask](../docs/theory/49-open-problem-planner-certificates-and-quitting.md)).
6. **The research bar** fills over the unit's interval (full at the 90%
   recall target) and shows full whenever the planner has scheduled that
   building's research, which can be earlier.
7. **Blame**: a passed scored problem is success on every unit of K(node);
   a failed one is failure on each unit with a wrong commit, success on
   units whose commits were all right, failure on the node's own unit if no
   unit took the blame, and no update for units with no commit. A commit's
   compact holes (a times-table fact inside a column digit) share its outcome. A stand-in
   for the joint per-unit update of theory/25 (an engine question).
8. **Composition nodes** (newUnit null) are tracked as their own memory
   unit under the node id.
9. **Lessons** use the node's lesson items, or its gate item when none are
   written (the gate's annotated script is the worked example). *Derived
   since 2026-11-25 (theory/42 Q2):* worked example, one practice item with
   feedback, then two scored items and a third only if they disagree; the
   majority of the new unit's votes decides (`src/core/lesson.ts`). One
   memory update per unit per lesson.
10. **Standard minutes**: a DAG built by procedure P supplies each node's
    lesson and review minutes as τ = U from `procedure/durations.py`
    (theory/44), which also equals the day-budget charge H under the
    theory/42 lesson profile. The simulator's 8 + 0.5|K| and 1.5 + 0.5|K|
    remain only as the stopgap when the DAG gives none (the stub).
12. **Review length** (theory/42 Q3, `src/core/review.ts`): each planned
    review gets the item tree with the largest value of information per
    minute. The scheduling decision it informs is the reviewed node's next
    maintenance policy among note 41's closed-form families (rest; one more
    review on day j; a review on day j then daily; j ≤ 14), priced at the
    minute price λ of note 41 eq. (6). Allowed trees: fixed length k, or
    stop at the first unsound unit with cap k, for k up to what the day's
    budget holds. Declared computational limits: first dates up to 14 days,
    at most 1,024 records per tree. A review's standard duration and budget
    charge are its cap × item minutes (theory/44), and reviews are kept in
    plan order while the day's longest executions fit the budget. The
    decision set and policy families are this implementation's choice
    within the resolution, not part of it. They are uses of the δ above,
    so they are provisional with it.
11. **Guide delay** 4 seconds; fast guides are logged by the engine but
    don't yet move the schedule (theory/23 C6 is open).
