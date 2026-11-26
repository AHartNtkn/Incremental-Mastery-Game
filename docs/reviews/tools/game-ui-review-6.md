# Tool review 6: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** `game/src/ui/App.tsx` at 47df8416 (change from 17dcfc05)
**Verdict:** pass

The one change removes the last `reviewTrees?.` (the nit from game-ui review 5). `DayPlan.reviewTrees` is required, so under rule 15 the optional chain was a fallback for an older save shape. `g.day?.` stays because no day may be planned yet. `tsc --noEmit` is clean and 34 of 34 tests pass.
