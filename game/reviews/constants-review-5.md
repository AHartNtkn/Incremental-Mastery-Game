# Game constants review 5: δ₊ removed, δ₋ re-sourced

Reviewed: game stages constants, at 118cd647. Governing: docs/workflow-correction.md W8: recorded with `pipeline.py review game constants-review` by the game-constants reviewer named in procedure/owners.json, never its builder (the pipeline does not yet check who records it); checks each derivation against its note and each stopgap against its README choice.

## Question

Is every value in game/src/core/constants.generated.ts what its kind requires: 'a value the procedure determines is computed by the one function that implements its rule' (CLAUDE.md rule 12) and matches its note, a sourced value is the one its source fixes, and a provisional value is a stopgap named by its game/README.md choice?

## Verdict

Accepted.

## Findings on the question

- **COIN_RETURN_DAYS = 1:** sourced. It is the decision "The game stamps practice on the memory model's day lattice", and the amended note 85 decision says δ₋ is derived from it.
- **δ₊:** no longer a constant. The amended decision strikes its value as unsourced (note 88 §2 item 4), so no value of it is typed, as the decision requires.
- **COIN_BASE_PRODUCTION = 240:** unchanged, provisional under README choice 14.
- Every other value is unchanged since constants-review 4.

## Handed on

- `constants`: none.
