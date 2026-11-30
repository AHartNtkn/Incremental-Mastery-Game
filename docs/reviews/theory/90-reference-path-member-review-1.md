# Theory review: note 90, the reference member of the planner's class run (review 1)

**Verdict: fail, on one measured defect.** The pace §1 derives is not reachable in the game the note describes. On the stub course, the game's own fastest member is held back a day by the inspiration price. Measured on that member, the envelope Rule R builds is not at or below it at four of its eight returns. §5 names this as a residual, and it binds on the first content run.

The three readings the author asked about hold.

- **Reviewer:** Review the pipeline and records tools, the reviewer of tool `reference-path` in `procedure/owners.json`. This thread did not write note 90 or the tool.
- **Reviewed:** [note 90](../../theory/90-reference-path-member-resolution.md) at `e87f0600`.
- **Checked against:**
  - note 88 §§4, 4a;
  - note 85 "The reference player";
  - note 11 §1.1;
  - note 49 and `course-schedule.ts`;
  - the game's own loop (`game/src/core/game.ts`).

## 1. The questions asked

**Is the envelope over start days the right way to combine equally fast members? Yes.**
- Note 85 defines the reference as the pointwise lower envelope over the class, a synthetic member "at or below every real one by construction". Note 88 §4 moved the reference to the fastest member, with puzzles at the curated best. It did not change how equally placed members combine.
- Every start builds its j-th building at return j, so the minimum at each return is taken over like for like.
- Taking m̄ and L as separate minima, possibly from different starts, is exactly note 85's synthetic member.
- Q = lcm(seed period, rotation periods) covers every calendar input the planner reads. I reproduced Q = 100 and the two lesson orders, 50 starts each.

**Is taking the budget from the game's own `assumedBudget` right? Yes, as a reading of "following the planner".**
- A member who follows the plan studies exactly the plan's minutes. Lesson minutes are credited from `n.lessonMin`, not measured. So `assumedBudget` is a function of the member's own record, and no member who follows the planner has another budget.
- The run measured a budget of 15 on every day of every start. That is `max(standardDayMin, mean lesson minutes)`, so on the stub the path depends on `standardDayMin` alone.
- §2 flags this provisional input, and the stage lists the generated constants as inputs, so a change of the stopgap makes the path stale. Nothing more is needed.

**§3's readings of m̄ and L: accepted.**
- **m̄.** It is taken over [j, j + 1) on the memory after the return's tasks, averaged over the n_j buildings built. That matches what the coin schedule's `mbar` stands for (`coin-schedule.ts` header).
- **L.** It is taken on arrival, before the return's tasks. That is the lower of the two values a member holds at that return, so it errs on the side the envelope needs.
- **Knowledge collection.** The tool collects knowledge the way the game does:
  - the same `practised` rule as `game.ts` `practise`, with the lesson's own unit skipped and units counted only if last practised by the day;
  - the same day stamp t + 1;
  - `startKnowledge` at the lesson's stamp.

## 2. Finding

**F1. The fastest member the game allows is not at λ₊ on the stub, so the envelope is not at or below it** (§1; §5's "inspiration prices could in principle hold back a lesson"; note 85's "at or below every real one").

I played the game's own loop (`game.ts`: `newGame`, `advance`, `finishLesson`, `finishReview`) on the stub course with:
- every task passed;
- a return every 24 hours;
- all ripe inspiration harvested at each return;
- each day the planner's own planned lesson (`day.lessons[0]`).

The script is `loop90.ts` in my scratch folder. The member is in note 11's class and follows the planner, so the note's argument makes it the fastest member.

| Return | Game's member | L on arrival, game | L on arrival, Rule R envelope |
|---|---|---|---|
| 0 | add | 0.000 | 0.000 |
| 1 | **held**: planned sub, store 174 ✨ < price 231 ✨ | 0.000 | 0.000 |
| 2 | multf | 0.000 | **0.985** |
| 3 | sub | 0.000 | **0.985** |
| 4 | divf | 2.870 | 1.969 |
| 5 | area | 4.811 | 3.924 |
| 6 | mult1 | 6.778 | **12.431** |
| 7 | area_perim | 15.462 | **19.841** |

- **The same at every start hour.** I ran the same loop at start hours 0, 6, 12 and 18. Each time the member is held on day 1 with 174 < 231.
- **What this does to the path.**
  - The game's fastest member takes 8 returns for 7 lessons, so t_c moves one return later than §1's t_c = (N − 1)·δ₋.
  - At returns 2, 3, 6 and 7, the envelope's L is above this member's.
  - Rule S gates level ℓ at L_ref(t_ℓ − δ₊). So this member, the fastest the game allows, meets gates set by a member who cannot exist.
  - Note 88 §4's guarantees go to "members at least as rich as the reference". In L, this member is not, at those returns.
- **The note's own argument.**
  - §1 derives the pace from the planner alone: "every candidate first day … is exactly one lesson". The planner's model has no inspiration.
  - §5 names the gap and leaves it unchecked.
  - On the first course the tool runs, the gap binds on day 1.
- **What to do** is the author's call, and it needs no new safeguard. One option is to define the member by the game's loop, which includes the price of a lesson, rather than by the planner's model. The note's own principle supports that: "the reference for the planner as it stands". Another is to keep the planner's model and show why the price cannot bind. The stub shows it can.

## 3. Not findings

- §5's other two residuals, faster members via "study more" and review item trees, are stated and do not change the path measured here.
- The puzzles and monuments refusal is right while `mastery-dag/1` cannot say which units a puzzle uses. The latest-opening rule for an envelope of openings is stated for later.
