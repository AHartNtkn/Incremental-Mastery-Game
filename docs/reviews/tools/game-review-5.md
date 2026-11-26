# Tool review 5: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 66f329f, the builder's answer to review 4's F1 and F2
**Verdict:** pass

## F1: leaves outside the prefix hypotheses use the general continuation (fixed)

`leafDeficit` now scores such a leaf at the midpoint of [L*, U_0], as note 49's "Else use the general finite continuation above" requires.

**The lower endpoint.** L* bounds the total deficit from below for every policy and player (its proof in #prefix-hold), so it serves both continuations.

**The upper endpoint.** U_0 = H(A + 1 + 2F/q^n) is bounded outward by `2^holdContinuationLossLog2`, which:
- charges N ≥ H node-days per day;
- bounds acquisition, the one synchronization day and the doubling-stage growth in dyadic bits from the current protected floor, so units below .001 and fractional ages are included;
- takes 4·max(acquisition, growth), which is at least acquisition + 1 + growth.

That is the outward evaluation the note's Computation paragraph allows. A full fresh cap still scores zero.

The discounted score remains only when that bound overflows a double. That is an arithmetic limit, not a modelling choice, and README choice 5 states it. The day log says which leaves were used.

## F2: saved towns are migrated (fixed)

`migrate()` runs on load and on import. I checked it under UTC, New York and Kolkata:
- a real-time stamp from the old convention (practice at 19:00) moves to the next lattice day start (+1);
- an old local-midnight stamp becomes that day's lattice number (+1 from the practice day);
- a whole-number stamp is left alone.

A second run changes nothing, so it is idempotent and keeping version 1 is safe.

## Records

- 30 of 30 tests pass under UTC, America/New_York, Asia/Kolkata and Pacific/Chatham (UTC+12:45).
- `tsc` is clean, and `verify.py` reports 0 errors.
