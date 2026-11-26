# Tool review 7: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 2116670d, files at cc09ec9b: `game/constants.inputs.json`, `game/src/core/constants.generated.ts`
**Verdict:** pass

This is a pure rename of the provisional input COINS to TIMBER_RATE_SCALE. The value is still 10, it is still README choice 2 ("the 10 is display scale"), and it stays on the PROVISIONAL list. The generated file was rewritten by the stage: the ledger is current, and `verify.py` reports 0 errors. No `COINS` identifier remains in game/. The new name follows decision 2026-11-26 "The learning currency is timber; the second currency is coins", which frees "coins" for note 76's side currency (it also closes game-ui review 7 F2's constant). `tsc --noEmit` is clean, and 35 of 35 tests pass.
