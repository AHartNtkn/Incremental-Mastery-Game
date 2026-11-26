# Tool review 6: procedure-p

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 9524e5a6, files at bff6ea03: `procedure/construct.py` (`decision_units`), `procedure/tests/test_construct.py`
**Governing:** note 77 rules 3–4; decision 2026-11-26 "A declared decision domain must give two outcomes"; CLAUDE.md rules 12–14; docs/workflow-correction.md
**Verdict:** pass

## The change

This is the answer to review 5 F1.

- `decision_units` now refuses a computed decision whose declared domain, together with the bank's input tuples, gives fewer than two outcomes. Its error points at note 77 rules 3–4.
- A test covers the case: a domain [[13], [14]] whose run, with the bank [12], gives one outcome, refused with "one outcome only".
- Note 77 rule 3 carries the pointer.
- The decision entry licenses both files, and they are blessed in `procedure/kernel.json`.
- Review 5 F2 (the owner of the restricted-support record) is now in `procedure/owners.json` under grade4-tools.

## Trying to break it

- **A one-outcome domain with no bank tuples** (the decision is not seen on the bank). `outcomes` is empty, so the union is the domain's outcomes alone. One outcome is refused. Correct.
- **A bank outcome of A with a domain all B.** The union is {A, B}, so it is accepted. Θ holds bank tuples and domain tuples, so a written anchor over Θ shows both outcomes. That meets rule 4.
- **A three-option decision whose domain plus bank gives two outcomes.** Accepted. Rule 4 asks only that Θ not give one outcome. Step 1's "every option the unit's `run` returns on the bank" holds, because Θ contains every bank tuple.
- The error text says "declare a domain on which its run gives every option", which is stronger than the check. It is advice, not the rule, and no rule is misstated by it. This is not a defect.
- **No declared domain.** Step 3 is unchanged: constant, not a unit. The existing test still covers it.

## Checks run

- `pytest procedure/tests/test_construct.py`: 29 passed.
- `python3 procedure/check.py content/grade4`: passed.
- `python3 procedure/verify.py`: 0 errors, 15 warnings. Every warning is a missing review elsewhere.

## Findings

None.
