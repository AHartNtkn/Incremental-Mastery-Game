# Tool review 11: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** f10e16fb (merged with 743e0705 and 12b886c1), files at 12b886c1: `game/tools/constants.py`, `game/constants.inputs.json`, `game/src/core/constants.generated.ts`
**Governing:** decision 2026-11-26 "Game constants: no toy stand-ins for note 85's computed coin values" (superseding the toy entry); decision "Coin levels per building, priced on the reference path, and puzzle bonuses summed"; CLAUDE.md rule 12
**Verdict:** pass

## The change

- **Removed:** the toy reference path (`coin_reference_schedule`) and every value it produced (COIN_LEVEL_PRICES, COIN_LEVEL_GATES), along with COIN_LEVEL_FACTOR and COIN_TOY_DAYS. A grep of `constants.py` and `constants.inputs.json` finds no COIN_LEVEL or COIN_TOY left.
- **Remaining coin constants:**
  - COIN_RETURN_DAYS = 1 and COIN_GATE_LEAD_DAYS = 7, sourced from the note 85 decision (δ₋ = 1 day, δ₊ = 7 days);
  - COIN_BASE_PRODUCTION = 240, provisional and named in README choice 14 as the coin unit.
- Rule S, M and B′ moved to `game/src/core/coin-schedule.ts` as functions over data. Game review 16 reviews them.

## Checked

- The stage is current. `pipeline.py status game` shows ✓ constants and ✓ literals.
- At 3aefb86 I reproduced the old toy's prices and gates exactly with an independent run of Rule S: t_ℓ = 0, 2, 7, 20, 51, 127; gates 0, 0, 0, 91, 990, 7260. That shows the code was a faithful reading of Rule S. Anthony's ruling removes it for being a stand-in, not for being wrong.

## Findings

None.
