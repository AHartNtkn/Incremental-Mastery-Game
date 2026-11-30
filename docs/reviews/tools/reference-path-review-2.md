# Tool review 2: reference-path

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 4f4b5d77, files at 4f4b5d77 (unchanged on main since): `game/tools/reference_path.ts`, `game/tools/reference_path.test.ts`; the stage output `game/content/stub-reference.json`
**Governing:** note 90 as amended (Rule R); theory review 2; review 1; CLAUDE.md rules 12–13
**Verdict:** fail

## The change

Each start now plays the game's loop: `newGame`, then at each return `advance` and `completeToday`, on a UTC clock with returns at the start of a lattice day. The tool refuses two things:
- a return that builds more than one lesson;
- a return with a lesson open where the planner plans none.

Building times are the latest over starts, and m̄ and L are the minimum over starts, read through the latest start's t_c + δ₋.

## Review 1's finding

**F1 is fixed.** The stored path's L is at or below the game's fastest member at every return. Its most common start series reproduces exactly the series my independent game-loop script measured in review 1. The detail is in theory review 2.

## Checks run

- `npx tsx tools/reference_path.ts content/stub-dag.json` takes 2.5 s, and its output is byte-identical to the stored `stub-reference.json`.
- `pipeline.py status game`: reference-path is current.
- `npx vitest run tools/reference_path.test.ts` passes 5 of 6. It **fails** "is the same on a second run" in 3 of 3 runs. See finding 1.

## Findings

1. **The tool's own test fails on main: "is the same on a second run" times out at vitest's 5,000 ms default.**
   - The test calls `referencePath(stub)` a second time. Since the member plays the game's loop, that call takes longer than five seconds here. The same timeout hit in 3 of 3 runs, at `reference_path.test.ts:27`.
   - The game's full suite includes `tools/`, so it is now red as well.
   - `verify.py` does not run vitest, which is why it shows 0 errors.
   - What to do is the builder's call. One option is to compare against the stored output, or against one recomputation shared by the tests. Another is to give this test the time the run needs.

## Notes, not defects

- The run's cost grows with starts × returns × the game's planner. 2.5 s on the stub is fine for a stage, but a real course will be longer. That matters only if it runs anywhere near the load path, and it does not: the coin-schedule stage reads its stored output.
