# Tool review 16: game-constants (pipeline.json, monuments)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 67edc3e8: `game/pipeline.json` (the only file of this tool that changed)
**Governing:** decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned"
**Verdict:** pass

`game/pipeline.json` changes only the reference-path stage:
- the new decision is added to its `governs`;
- its inputs add `content/*/town.json` and `/interfaces/src/*/index.ts`;
- `src/content/schema.ts` widens to `src/content/*.ts` without the tests.

The constants and coin-schedule stages are unchanged. With three probe monuments, coin-schedule read their
opens from the path and refused the one the reference would buy after completion (reference-path review 5).
