# Tool review 12: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 118cd647 (inputs only; merged with 0233dae), files at HEAD: `game/constants.inputs.json`, `game/src/core/constants.generated.ts`
**Governing:** decision "Coin levels per building, priced on the reference path, and puzzle bonuses summed" as amended (δ₊ struck, note 88 §2 item 4); decision "The game stamps practice on the memory model's day lattice"; CLAUDE.md rule 12; note 87 R2 (a rerun that changes a value is reviewed)
**Verdict:** pass

## The change

This is an inputs-only rerun, but it removes a value, so by note 87 R2 it is reviewed.

- **COIN_GATE_LEAD_DAYS (δ₊) is removed.** The amended decision strikes "δ₊ = 7 days" as having no source, and note 88 §2 item 4 lists it as an open target. No file in `game/src` or `game/tools` reads it any more.
- **COIN_RETURN_DAYS = 1 is re-sourced** to the day-lattice decision. Its `why` says the game plans and stamps practice on whole days, so one day is the shortest return that changes anything. That matches the amended decision's "δ₋ = 1 day (derived from the day lattice …)".

## Checks

- `pipeline.py status game`: ✓ constants and ✓ literals.
- `tsc --noEmit` is clean.
- `vitest run`: 53 of 53 pass.

## Findings

None.
