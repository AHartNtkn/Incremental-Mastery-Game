# Tool review 14: procedure-p (types only refused families use need no template)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 9843cf48: `check.py`, and one test
**Governing:** decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction". The change brings check.py into line with that text, which already says a type only refused families use is left out with them.
**Verdict:** pass

## The fix

The change moves the computation of `only_refused` ahead of the per-type
template loop, and that loop now skips those types as the selection
already did. All three places now leave out the same set,
`used_rules − refused types − only_refused`:
- the template loop (line 438);
- the outstanding list (line 481);
- the selection (line 483).

## Checks

- `pytest procedure/tests`: 196 passed, including
  `test_a_type_only_refused_families_use_needs_no_template`.
- **`check.py content/grade4 --stage translate` passes.** It lists as
  outstanding obligations:
  - cnt.choose and fac.pick_side refused, each with its obstruction named;
  - five families refused with them;
  - a lost in-scope weight of 1.9166 of 154.0 (1.24%);
  - geo.is_square and rect.meth_one named as left out with the refused
    families.
- The Book I unit gate passes, and `verify.py` reports 0 errors.
