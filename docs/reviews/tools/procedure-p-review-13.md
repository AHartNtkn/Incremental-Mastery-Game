# Tool review 13: procedure-p (rule 7(d) refusals, round 2)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 9f4d8a80, the answer to review 12
**Governing:** as review 12
**Verdict:** pass

## Review 12 F1: resolved

In the loop over refused types (`refusals`), a refused type with an empty
or absent candidate list now fails with "is refused but has no recorded
candidates". Review 12's plant is now the test
`test_a_refused_type_without_candidates_fails`. A "conventions give no
template" reason is deferred until a subject needs one. That is
acceptable, because until then such a type fails rather than passes.

## The suggestion: applied

Types left out because only refused families use them now print as
outstanding obligations, and
`test_types_left_with_refused_families_are_named` covers it. The
decision's body states both the non-empty candidate rule and the
delivered build as the reason for the exclusion.

## Checks

- `pytest procedure/tests`: 195 passed.
- The grade 4 and Book I unit check gates pass.
- `verify.py`: 0 errors.
