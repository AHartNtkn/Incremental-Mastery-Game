# Tool review 4: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** the entry added to `game/literals.allow.json` in 8dec0ae: `src/core/prefix.ts` may contain the literal `2` three times
**Verdict:** pass

The file's code (comments excluded) holds exactly three 2s:
- **line 94:** `2 * RHO * c.lessonsPerDay`, the 2ρb in L* = max{L, G_min u(u+1)/(2ρb)}. It comes from the triangular number u(u+1)/2 in note 49's lower-bound proof.
- **line 96:** `(2 * u) / RHO + 1`, the A = 2u/ρ + 1 of note 49 "Acquisition". Review days alternate with lesson days, so each lesson attempt takes two days.
- **line 105:** `(b.lo + b.hi) / 2`, the midpoint that the decision "Problem 49 answered" scores leaves with.

Each one is a structural coefficient of a proved bound, or the definition of a midpoint. None is a measured or sourced parameter, so none belongs in constants.inputs.json. The entry's reason cites the right places, and its count matches the file. The literals stage is current.
