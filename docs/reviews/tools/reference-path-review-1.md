# Tool review 1: reference-path

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** e87f0600, files at e87f0600: `game/tools/reference_path.ts`, `game/tools/reference_path.test.ts`
**Governing:** note 90 (Rule R); note 88 §§4, 4a; note 85 "The reference player"; note 11 §1.1; CLAUDE.md rules 12–13; docs/workflow-correction.md W8
**Verdict:** fail

## The change

`reference_path.ts` plays the member of note 90 §§1–2 from every start residue modulo Q:
- a daily return;
- every task passed;
- `planDay` at `assumedBudget` and `daySeed`;
- `applyDay`.

It then takes the pointwise minimum of m̄ and L at each return and writes a `ReferencePath`. It refuses:
- a day with a lesson open whose plan does not hold exactly one lesson;
- a DAG with puzzles or monuments;
- starts that finish on different returns.

## Checks run

- `npx tsx tools/reference_path.ts content/stub-dag.json` finishes in 1.3 s:
  - Q = 100, the seed period, with no rotation period;
  - budget 15 on every day;
  - regime "hold" throughout;
  - two lesson orders, 50 starts each;
  - 8 returns, with L from 0 to 19.841.
- `npx vitest run tools/reference_path.test.ts` passes 6 of 6. Running the tool twice gives the same output.
- Every rule is the game's own function (`normalize`, `Model`, `planDay`, `applyDay`, `assumedBudget`, `daySeed`, `collectKnowledge`, `startKnowledge`, `amplifierDays`). No number is typed.
- Knowledge collection matches `game.ts` `practise`/`coinPractice`:
  - the same units counted (the lesson's own unit skipped, last practised by the day);
  - the same stamp t + 1.

## Trying to break it

The tool implements note 90 as written. It plays the planner's model, which has no inspiration, so it never sees the price of a lesson.

I played the game's own loop on the same course:
- `game.ts`, every task passed;
- a return every 24 hours;
- all ripe inspiration harvested;
- the planner's planned lesson each day.

That member is held on day 1, with store 174 ✨ against a price of 231 ✨, at every start hour I tried (0, 6, 12, 18). It takes 8 returns for 7 lessons.

The tool's path takes 7, and its L is above that member's at returns 2, 3, 6 and 7 (0.985, 0.985, 12.431 and 19.841, against 0, 0, 6.778 and 15.462). The full table is in the theory review.

## Findings

1. **The path is not at or below the fastest member the game allows, and the tool does not notice** (note 90 Rule R's purpose; note 85 "at or below every real one"). Measured as above.
   - The fix follows whatever note 90's author decides, theory review 1 F1. Either the member plays the game's loop with its lesson price, or the note shows the price cannot bind.
   - Until then, the tool's one-lesson-a-day refusal checks the planner's plan, not what the member can afford, so it cannot catch this.

## Notes, not defects

- The stage waits on game-constants declaring it in `game/pipeline.json`, as the request says.
- `seedPeriod` checks the period over a finite window. daySeed's closed form, `floor(1000t) mod 100000`, has period 100 on whole days, so this is safe.

The theory review is `docs/reviews/theory/90-reference-path-member-review-1.md`.
