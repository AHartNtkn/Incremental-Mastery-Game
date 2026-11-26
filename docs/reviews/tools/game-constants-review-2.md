# Tool review: `game-constants` (review 2)

**Verdict: pass.** Reviewer: "Review the pipeline and records tools".
Reviewed at `c965d2e` (fixes `8a4ceef`, `781dba1`, `20d9d6e`, `170e9be`;
answer to [review 1](game-constants-review-1.md)). Experiments ran in a
scratch clone.

| Finding | Result |
|---|---|
| F1 constructor not kernel | Fixed. `game/tools/*.py` is in the subject class, blessed under an entry whose Licenses line names it |
| F2 oracle not connected | Fixed. With `HOLD_BASE_FLOOR` set to 1/2000 the generator refuses: "no certificate covers these day-log values". It parses the certificate's asserted claim (floor, cap, stage lengths, block, bits) without running or editing it, and needs the stage to be current |
| F3 sourced values copied | Fixed. The values are read from `sim/mastery_sim.py`, which is now a stage input with `49-course-bounds.py`. Changing w8 there to 1.6475 still gives 8935, which is correct: the bound uses only e^w8 > 5, and the generator checks that inequality |
| F4 literals in core | Fixed. The `literals` gate refused a typed `37` in `game.ts`, and a stale gate is a commit error. The 7-day window is `RECENT_DAYS`. The 35 allowed literals each carry a reason (identity, unit, tolerance, table index, PRNG constant, or a proved bound's coefficient with its note). The allowlist is one of the tool's reviewed files, so changing it invalidates this review |
| F5 cost-ratio source | Fixed |
| sim/ | Fixed. It has a coverage root, with its scripts as code and its results frozen |

The status in owners.json moves from partial to built: the generated file
and the gate are on the path and both are recorded in the ledger (W3).
