# Tool review 13: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 77438ff7, files at 77438ff7: `game/constants.inputs.json`, `game/src/core/constants.generated.ts`, `game/ledger.json`
**Governing:** decision 2026-11-26 "Coin levels per building, priced on the reference path, and puzzle bonuses summed" (as amended 2026-11-27); note 88 §2 item 4; `docs/vision/anthony-in-his-own-words.md` §6; CLAUDE.md rules 12–13; note 87 R2
**Verdict:** pass

## The change

An inputs-only rerun of the constants stage. It adds COIN_GATE_LEAD_DAYS = 7 as a sourced input (δ₊ of note 85 Rule S). Because it changes an output value, note 87 R2 asks for this review.

## Trying to break it

- **Is the source real, and does it fix 7?** Yes. The amended decision says δ₊ = 7 days and cites §6 of the vision document. §6 holds Anthony's statement of 2026-11-27 that a guarantee of at least 7 days is more than he would ask for.
- **Is the value typed anywhere else?** No. `coin-schedule.ts` imports the generated constant; a grep of `game/src` finds no other use.
- **Does the tool still regenerate the file from its inputs?** Yes. `pipeline.py status game` shows `constants` and `literals` current.
- **Checks:** `tsc --noEmit` clean; `vitest` 53 of 53 pass.

## Findings

None. The stage review is `game/reviews/constants-review-6.md` (Accepted).
