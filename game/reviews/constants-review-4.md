# Game constants review 4: coin values after the toy stand-ins are removed

Reviewed: game stages constants, at 12b886c1. Governing: docs/workflow-correction.md W8: recorded with `pipeline.py review game constants-review` by the game-constants reviewer named in procedure/owners.json, never its builder (the pipeline does not yet check who records it); checks each derivation against its note and each stopgap against its README choice.

## Question

Is every value in game/src/core/constants.generated.ts what its kind requires: 'a value the procedure determines is computed by the one function that implements its rule' (CLAUDE.md rule 12) and matches its note, a sourced value is the one its source fixes, and a provisional value is a stopgap named by its game/README.md choice?

## Verdict

Accepted.

## Findings on the question

- **COIN_RETURN_DAYS = 1 and COIN_GATE_LEAD_DAYS = 7:** sourced. They are δ₋ and δ₊ as the decision "Coin levels per building, priced on the reference path, and puzzle bonuses summed" fixes them.
- **COIN_BASE_PRODUCTION = 240:** provisional, named by README choice 14 as the display scale of the coin unit, and on the PROVISIONAL list.
- **Values Rule S, M or B′ determine:** none remain in this file. They are computed in `game/src/core/coin-schedule.ts` from the reference path, and no value is typed while that path is missing, as the decision "Game constants: no toy stand-ins for note 85's computed coin values" requires.
- Every other value is unchanged since constants-review 3, which accepted it.

## Handed on

- `constants`: none.
