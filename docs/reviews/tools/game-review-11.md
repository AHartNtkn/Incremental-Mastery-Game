# Tool review 11: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 2116670d and cc09ec9b, files at cc09ec9b: `game/src/core/economy.ts`, `core.test.ts`, `constants.generated.ts`
**Verdict:** pass

- **2116670d** renames the import and uses of COINS to TIMBER_RATE_SCALE in economy.ts and core.test.ts. Behaviour is unchanged: `rateOf` has the same formula with the same value.
- **cc09ec9b** makes the economy.ts comments say timber and woodland (game-ui review 7 F2).

One "harvest" is left in a comment at economy.ts line 11. It is not player-facing and costs nothing, so it is a nit only. `tsc --noEmit` is clean, 35 of 35 tests pass, and `verify.py` reports 0 errors.
