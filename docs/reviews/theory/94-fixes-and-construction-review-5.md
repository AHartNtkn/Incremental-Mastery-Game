# Theory review 5 of note 94: §1, C9 on I1 across d

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 94 §1 at 99429d57; `n94-c9.py --i1`
**Declared question:** do the claims follow from their inputs?
**Verdict:** fail (two small corrections)

## Review 4 H1: fixed in substance

C9 is now compared on I1 = P(correct)/(t_p + time), with E[D₀] = 4.5/d, across d.

**Content.** F0 stands at content's corner. This agrees with my runs in review 4.

**Theory.** Theory is not separated. The cut on d_f falls as d falls and as t_p grows. I spot-checked one cut with the stored script at d = 0.5, t_p = 10, at the theory corner (t_d/t_r = 0.09, λ_d = 0.32):

| | I1 | Wins |
|---|---|---|
| F0 | 0.0068 | — |
| F3, d_f = 0.24 | 0.0062 | F0 |
| F3, d_f = 0.28 | 0.0069 | F3 |
| F3, d_f = 0.32 | 0.0075 | F3 |

That puts the cut at about 0.28, as stated.

**The routing is sound.** d_f's interval (0.15 [0.06, 0.30], or 0.25 [0.13, 0.41]) straddles the cut where d is low. M7b and M9 are measurements of this project's reviews, so they are A2 exits, and F0 runs meanwhile.

## J1. Two live versions of C9's application

§1's old **Application** paragraph still stands below the new text. It says "F3 is adopted … if it is at least as good as F0 on both time and accepted defects". The new text applies C9 by I1: F3 is adopted if d_f's interval lies above the cut at d's interval.

The script keeps the old rule live as well. Its three-argument mode prints "F3 adopted" or "F0 stands" by the dominance test.

CLAUDE.md "never leave two live versions".

**To pass:**

- Strike or replace the old Application paragraph with a pointer to the new rule.
- Make the three-argument mode report I1, or remove it.

## J2. "P correct ≈ 0.19 under either option" holds only at the point estimate

At d = 0.5, E[D₀] = 9, P(correct) depends on the option:

| Option | P(correct) |
|---|---|
| F0 | 0.19 to 0.195 |
| F3 at d_f 0.24 to 0.25 | 0.21 |
| F3 at theory's corner with d_f = 0.41 | 0.29 (review 4) |

The sentence's conclusion, that detection may matter more than how fixes are made, does not depend on the figure.

**To pass:** say "F0 accepts a defective theory note about four times in five (P correct ≈ 0.19); F3 raises that to at most about 0.29 in the measured box".
