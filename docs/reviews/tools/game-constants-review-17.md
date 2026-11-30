# Tool review 17: game-constants (pipeline.json)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 7abd74ab: `game/pipeline.json`
**Governing:** decision 2026-11-30 "The game's path stages declare their tools' whole import closure"
**Verdict:** pass

The file changes in two places:
- reference-path's inputs (reference-path review 6);
- the new decision is added to coin-schedule's `governs`.

coin-schedule's inputs and command are unchanged. `stage_inputs.test.ts` checks that its declared inputs cover
`coin_schedule.ts`'s import closure, and the test passes.
