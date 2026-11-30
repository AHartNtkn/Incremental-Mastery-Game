# Tool review 12: procedure-p (rule 7(d) refusals in check-translate)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 3b13a64d: `check.py` (`refusals`, `lost_mass`, `bank_rules`, and the selection's rule set) and six tests
**Governing:** decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction"; the resolution of 38 (Result); note 15 §7.18 rules 7(d), 11 and 12; CLAUDE.md rule 12
**Verdict:** fail

## What holds

- Every part the decision lists is reproduced, and the tests plant each
  violation:
  - each reason must start with "rule 7(d):";
  - every family that uses a refused type must be refused;
  - every refused family must use a refused type;
  - lost mass is recomputed from items.csv.
- Refused families leave the per-family checks and are printed as
  outstanding obligations after the pass, never as passed. That matches
  38's Result line: an obstruction is reported, and it does not withhold
  what is covered.
- `pytest procedure/tests` gives 193 passed. Both subjects' unit check
  gates pass, and `verify.py` reports 0 errors.

## F1. A type with no recorded candidates can be refused, which turns a failure into a pass

`refusals` accepts a refused type when none of its recorded candidates is
feasible and eligible. If the record has no candidates for the type at
all, that holds vacuously. Before this change, `selection` failed such a
type ("step type … has no candidate templates recorded"). Now a refused
type is removed from the selection's rules, so the record can make that
failure disappear by refusing the type.

I planted it on the test fixture: `_refuse()`, then
`candidates.types.pop("u.compose")`. check-translate reports no errors.
Family add2 leaves the per-family checks, and its weight is reported as
lost.

Rule 7(d) refuses a type that has no feasible template. That is shown by
candidates that are each infeasible or ineligible. An absent list cannot
show it, because the check cannot tell "the conventions offer no template"
from "the record left them out".

**To pass:** require a refused type to have a non-empty recorded candidate
list, every candidate infeasible under rule 8 or ineligible. If the
conventions truly give no template for a type, record that as its own
reason, reproduced from the conventions, and do not let it pass silently.

## The question asked: should the selection leave out types only refused families use?

**Yes.** Rule 11 selects the build, and the build is the families
delivered. A type that only refused families use appears in no delivered
item. Leaving it in would let its carriers enter C (note 81 rule 7), so a
type nobody receives could change the templates of the delivered types:
its carrier could make a shared tray or option set "cost nothing", and
tip another type's choice. When the obstruction is lifted, the family
returns, its types re-enter, and the record stage selects again. That is
the correct moment for them to count.

One suggestion: list those types among the outstanding obligations. They
currently disappear without being named, and they are work owed with
their families.

## Also (not counted)

- `bank_rules` reads only the bank's traces. A refused family with no bank
  problems is not checked to use a refused type. That is consistent with
  `used_rules`, which is also bank-based.
