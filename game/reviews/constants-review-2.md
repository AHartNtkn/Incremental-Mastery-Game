# Game constants review 2

Reviewed: game stages constants, at 7537b09f. Governing: docs/workflow-correction.md W8; CLAUDE.md rule 12; decision 'Research certificates and game constants are written by stages (T7, T8)'; game/README.md 'Choices made here'; notes 41, 42, 49, 75.

## Question

Is every value in game/src/core/constants.generated.ts what its kind requires: 'a value the procedure determines is computed by the one function that implements its rule' (CLAUDE.md rule 12) and matches its note, a sourced value is the one its source fixes, and a provisional value is a stopgap named by its game/README.md choice?

## Verdict

Accepted.

Review 1's six findings are fixed in the inputs (b58f8d8b). The stage was rerun, and verify reports 0 errors.

- **F1 (CELLS).** Choice 5 now names CELLS = 24. Its description now says it is used of equal discount mass in the discounted integrals and of equal width in rDayFlat and relative-value. That matches `discInt` and `rDayFlat`.
- **F2.** Choice 5 names MA_TARGET 0.9, MA_TARGET_LOW 0.8, MA_TARGET_HIGH 0.95 and MA_MIN_READINESS 0.45 as the Math Academy-style continuation's stopgaps.
- **F3 and F4.** Choice 5 names RECENT_DAYS = 7 days with any study and TUNING.standardDayMin = 15 as the floor. This matches game.ts lines 105–107 (days with v > 0, the last RECENT_DAYS, at least standardDayMin).
- **F5.** Choice 12 names LAMBDA_BISECTIONS = 30.
- **F6.** Choice 4 names TUNING.ripenDays = 1.

The sourced and derived values are unchanged since review 1 and remain correct. INSPIRATION_RATE_SCALE (10) is named by choice 2 ("the 10 is display scale"). Every provisional constant in the file now has a choice whose text names it.

## Findings on the question

## Handed on
