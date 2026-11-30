# Theory review 4 of note 96

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 96 at 8a593de6
**Declared question:** is review 3's F1 resolved?
**Verdict:** pass

## Review 3 F1: resolved

At 44af5fd5 (the cited commit), §2's d row and "Which d" now quote the
rows exactly as `m9.py --sets m7,m7b` printed them in review 3:

| Row | Value |
|---|---|
| Matches left out (R1 and R*) | 0.321 [0.199, 0.463] |
| Matches counted, R1 | 0.345 [0.222, 0.486] |
| Matches counted, R* | 0.368 [0.244, 0.507] |
| All findings | 0.403 to 0.456, with intervals from 0.281 to 0.581 |
| Content | 0.40 [0.12, 0.74] (the pooled run prints the same as M7 alone) |

The source now cites 44af5fd5, and the 32/40-window split is gone. The
decision's interval [0.199, 0.507] is unchanged, and so is everything
reviews 1 to 3 checked:
- sampling is separated against;
- r = 1 is separated against, with a tie at 0.507 when t_p = 3;
- r = 2 against r = 3 is not determined, so A6 keeps r = 2;
- M10 reopens the decision.

Note 96 passes. Note 94 §1 passed in review 2 and is unchanged.
