# Tool review 7: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** the one change to the game tool's files since review 6: `game/src/core/constants.generated.ts` at 5da96017, written by the game-constants stage
**Verdict:** pass

The change adds three exported constants and a longer `PROVISIONAL` list: ROTATE_STABILITY_FLOOR, LEAF_GRID_PER_DOUBLING and LEAF_CYCLES (game-constants review 5). No file under game/src reads them yet, so the game's behaviour is what review 6 passed.

When note 75's leaf value (`relative-value.ts`) lands, the next review checks it against note 75 §§5–6. It will also check that README choice 5 describes the grid and the truncation (game-constants review 5, F2).
