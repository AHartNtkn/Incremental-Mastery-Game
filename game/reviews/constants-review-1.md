# Game constants review 1

Reviewed: game stages constants, at cf057432. Governing: docs/workflow-correction.md W8; CLAUDE.md rule 12; decision 'Research certificates and game constants are written by stages (T7, T8)'; game/README.md 'Choices made here'; notes 41, 42, 49, 75.

## Question

Is every value in game/src/core/constants.generated.ts what its kind requires: 'a value the procedure determines is computed by the one function that implements its rule' (CLAUDE.md rule 12) and matches its note, a sourced value is the one its source fixes, and a provisional value is a stopgap named by its game/README.md choice?

## Verdict

Not accepted.

Every sourced and derived value is right. Nine provisional values name a README choice whose text does not name them as a stopgap.

What holds:

- **Sourced.** W, FACT = 19/81, DECAY = −0.5, DIFF = 5, S_MAX = 3650 and RHO = 0.9 are the values at sim/mastery_sim.py lines 86–92. The cost ratio 9:1, the 2 agreeing items, the 0.001 floor and both 1/20 floors are as notes 42, 49 and 75 state. HOLD_GROWTH_LOWER and HOLD_CAP_POWER_LOWER hold: e^1.6474 = 5.193 > 5, and 3650^−0.1367 = 0.326 > 1/4.
- **Derived.** TARGET = (1 + 19/81)^−0.5 = 0.9 exactly. S0 = w[2]. P_STAR = 9/10. MAX_SCORED = 2·2 − 1. ROTATE_INCIDENCE_SCALE = 1/0.01. ROTATE_CERTIFIED_PERIOD, HOLD_BASE_*, PREFIX_* and freedShare/startBuildings are computed by game/tools/constants.py from the 49-course-bounds transcript and its inputs. The stage is current, and verify.py reports 0 errors. Its prefix constants reproduce note 49's table (checked in game-constants reviews 3–6).
- **Provisional, named by their choice.** DELTA, PLANNER_HORIZON_DAYS, PLANNER_ROLLOUTS, LEAF_GRID_PER_DOUBLING and LEAF_CYCLES are in choice 5. INSPIRATION_RATE_SCALE is in choice 2. priceLessons, storeBuildings, freedShare and startBuildings are in choice 3. STUB_* are in choice 10. FIRST_DATES and MAX_LEAVES are in choice 12.

## Findings on the question

- F1. CELLS (24) cites choice 5, which names no quadrature cell count. Its description also says "discounted integrals", but `rDayFlat` and relative-value.ts use it undiscounted in regimes H and L.
- F2. MA_TARGET (0.9), MA_TARGET_LOW (0.8), MA_TARGET_HIGH (0.95) and MA_MIN_READINESS (0.45) cite choice 5. Choice 5 mentions the "Math Academy-style continuation" but names none of these thresholds as stopgaps.
- F3. RECENT_DAYS (7) cites choice 5. The README says only "the study time of your recent days" ('How it plays'), with no count and not in choice 5.
- F4. TUNING.standardDayMin (15) cites choice 5. The 15 appears only in 'How it plays' ("15 minutes at first"), not in choice 5.
- F5. LAMBDA_BISECTIONS (30) cites choice 12. Choice 12 declares first dates up to 14 and 1,024 records as its computational limits, not the bisection count.
- F6. TUNING.ripenDays (1) cites choice 4. Choice 4 is now "A full town pauses what is coming in" and says nothing of a one-day window. The "about a day" is in prototype-blockers.md, and README line 55 says it comes in over a day, outside the choices.

Each fix is in the inputs: either the README choice names the value as a stopgap, or the input's `readme_choice` points to a choice that does. Then rerun the stage.

## Handed on
