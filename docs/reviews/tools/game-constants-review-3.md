# Tool review 3: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** a19aa093 (decision "Game constants: note 49 Q1 prefix-continuation bounds read from the certificate transcript"), which made review 2's pass stale
**Verdict:** pass

## What I checked

- **The values are the certificate's upper ends.** `verify_prefix_table` in `docs/theory/certificates/49-course-bounds.py` asserts each bound and then prints its interval's `.hi`, its outward-rounded upper end. `prefix_bounds` parses exactly that line, and refuses if the line is missing or appears twice, or if any value is not positive.
- **They agree with note 49.** The printed bounds sit under the note's stated game-curve bounds: capped-frame cost under 0.000066836, V(1/20) under 9.775, V(S0) under 1.763, W(1/20)/1.05 under 4360. Using the tighter certified `.hi` values is sound, because each one is itself a proven upper bound.
- **Rounding is in the safe direction.** `ts_upper` writes the smallest double at or above each certified decimal, so no generated upper bound falls below the certified one. PREFIX_STABILITY_FLOOR is sourced as 1/20 from note 49 ("stability at least 1/20"). It is written as 0.05, a double just above 1/20, which makes the floor test slightly stricter, which is also the safe direction.
- **A hand edit is refused.** In a scratch export I lowered the transcript's capped-frame cost and ran the stage. `pipeline.py run game constants` refused and wrote nothing ("research/49-course-bounds is hand-edited"), and `verify.py` reported the error.
- **Tests and records.** 21 of 21 constants tests pass. `verify.py` reports 0 errors, and both game stages are current. The kernel files carry a decision with a Licenses line.

## Not covered here

Whether the planner applies these bounds the way note 49 states belongs to the game tool's next review, once the regime-H leaf rule that reads them lands. The decision says so too.
