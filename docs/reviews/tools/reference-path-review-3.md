# Tool review 3: reference-path

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** f27f5a0, files at f27f5a0: `game/tools/reference_path.test.ts` (`game/tools/reference_path.ts` unchanged since review 2)
**Governing:** note 90 (adopted 2026-11-29); review 2; CLAUDE.md rule 12 (a check is kept as a reproduction of a construction)
**Verdict:** pass

## Review 2's finding

**F1 is fixed.** The determinism test no longer runs the tool a second time.
- It compares the suite's one shared run with the stored stage output, `content/stub-reference.json`. So it reproduces the stage, which is what rule 12 allows a check to be, and it still catches any sampling outside the planner's seeded rollouts.
- The JSON round trip compares the run in the form the stage stores it.

## Checks run

- `npx vitest run tools/reference_path.test.ts`: 6 of 6, in 3 of 3 runs.
- The tool's code is unchanged since review 2, where its output was byte-identical to the stored file.

## Findings

None.
