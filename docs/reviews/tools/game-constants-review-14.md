# Tool review 14: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** the stages added in a04f8946 (reference-path) and 9ab4b53a (coin-schedule), files as of main after 65b1919: `game/pipeline.json`, `game/tools/coin_schedule.ts`; for context `game/src/content/stub.ts`, `game/src/ui/App.tsx` (65b1919, the game builder's switch to the stage's output)
**Governing:** decisions 2026-11-29 "The game pipeline declares the reference path (note 90)" and "The game pipeline computes the coin schedule at build time (notes 85, 88)"; note 90 Rule R; note 88 §4; CLAUDE.md rules 12–13; game review 19 F2
**Verdict:** pass

## The change

- **Stage `reference-path`.** It runs the reference-path tool on `content/stub-dag.json` and records its stdout as `content/stub-reference.json`.
- **Stage `coin-schedule`.** It runs `tools/coin_schedule.ts`, which calls `coinSchedule` with:
  - the reference stage's `path`;
  - ℓ_max = the length of the DAG file's `flourishes`.

  It records the result as `src/content/coin-schedule.generated.json`.
- **The game reads it.** The stub now imports that file as `ContentPackage.schedule`. App falls back to `coinSchedule({})` (the openings, naming what is missing) when a package has none.

## Are the inputs complete?

Every input of the computation makes the output stale. I checked by reading each import of the code the stages run:
- `coin_schedule.ts` imports `coin-schedule.ts`, which imports `constants.generated.ts` (δ₋, δ₊, u). Both are under the `src/core/*.ts` input.
- The reference tool imports `planner`, `course-schedule`, `game`, `coins` and through them `memory`, `economy`, `value`, `prefix`, `relative-value`, `hold-certificate`, `review` and `constants.generated`. All are in `src/core/`. It also imports `src/content/schema.ts`, which is listed.
- The only imports outside the declared inputs are `import type` lines in `blame.ts`, `lesson.ts` and `schema.ts`, pointing at `interfaces/src/engine`. TypeScript erases them, so they cannot change an output.
- The coin-schedule stage lists `content/stub-reference.json` and `content/stub-dag.json`, which carries the flourishes. A new reference path, or a change in the line of levels, therefore makes it stale.
- The provisional inputs note 90 §2 names (`standardDayMin`, `PLANNER_HORIZON_DAYS`, `PLANNER_ROLLOUTS`) all live in `src/core`. The reference-path decision states this.

## Does the runner type any value of its own?

No.
- Its only inputs are the two files.
- ℓ_max is `dag.flourishes?.length`. With no flourishes, `coinSchedule` names the missing level count instead of guessing one.
- Everything else comes from `coinSchedule`.

## Do the decisions license what changed?

Yes.
- Each 2026-11-29 entry names `game/pipeline.json` on its **Licenses:** line. Each says what the stage runs, what it writes and why: rules 12–13 and review 19's measured minutes at load.
- `owners.json` lists `tools/coin_schedule.ts` and stage `game/coin-schedule` under game-constants. It leaves the reference tool with its own builder.

## Checks run

- `pipeline.py status game`: constants, reference-path, coin-schedule and literals are all current.
- Rerunning both commands by hand gives byte-identical `stub-reference.json` and `coin-schedule.generated.json`.
- `verify.py`: 0 errors. The 13 warnings are missing reviews elsewhere.
- The stub's schedule:
  - 12 levels;
  - k = 1 and F = 1, with the note "the course has no puzzles";
  - d = 1/7 day.

## Findings

None.

## Notes, not defects

- **Game review 19 F2 is resolved by this stage.** Nothing computes the schedule at load any more. The build-time cost on courses with puzzles, measured at 548 s on a 30-day course, remains a performance question for the calculation's builder. It no longer blocks the game.
- **With the stub's schedule live, players will see levels that add nothing.** The stub has no puzzles, so k = 1 and every level after the opening adds +0 🪙 an hour. The calculation reports this and the rules require it. It is worth knowing before anyone plays the stub.
