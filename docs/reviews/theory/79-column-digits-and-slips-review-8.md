# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 8)

**Verdict: fail, one finding.** CC2 is resolved. CC1's misattribution
is gone for the cases the note works through, and the reading of the
resolution of problem 38 §3 and theory 69 §4 item 2 is right. But the
scoring rule the note adopts drops right acts and keeps wrong ones, so
a unit observed only after an error is always observed as a failure
(DD1). That form was the one review 7 offered as an example, so the
defect is the reviewer's as much as the note's. The rule is also scoped
to a wrong decision outcome, though every wrong commit creates the same
context. Reviewer: the thread that wrote reviews 1 to 7, not note 79
(CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at `9e23a19`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §2.2, "When the committed outcome is wrong", against the resolution
  of problem 38 §3 (contexts reached with an erroneous child return;
  graded, or an error state where a move is "unavailable or unscored");
  `content/grade4/TRANSLATE.md` §3; theory 69 §4 items 2–3;
  `productions.py` (`pv.ones`, `pv.tens`: `in_bounds` 10 to 99).
- `game/src/core/blame.ts` (`outcomeOf`): a failed gate gives "failure
  on each unit that committed a wrong move, success on units whose
  commits were all right", and units with no commit are unobserved. Per
  unit, the outcome is the AND of its commits' verdicts.
- `interfaces/src/engine/session.ts` (each commit logged with unit and
  verdict) and `procedure/owners.json` (`session`, `game`), for the
  named tool changes.
- CC2's bank figures, against review 7's script (`round_cards`'
  `sub.fact` read 0 of 10; the division families' `sub.fact` keys read
  0 of 1 each).

## Review 7's findings

| Finding | Status | Where |
|---|---|---|
| CC1 later acts blamed on the wrong units | Resolved for the two worked cases. Wrong "carry" on 7: `pv.ones` and `pv.tens` are out of bounds and unscored, so only the decision fails. Wrong "no carry" on 15: the trace's `pv.ones` is uncommitted and so unobserved in `blame.ts`, which the note now says correctly. The general rule has its own defect (DD1) | §2.2, "When the committed outcome is wrong" |
| CC2 who records the rows; which working products need `copy` | Resolved | §2.2, "Rows computed over Θ": certify for enumerated certificates, the proof's cells and a refusing replay for proof certificates; `copy` only for occurrences `pv.compose` reads under keys it reads sometimes |

## Common-sense look

Unchanged from review 7: 47 + 38 and 503 − 278 are shippable. Picture
the test case DD1 is about. A child misjudges the ones carry of 47 + 38,
writes 5 with no carry, then works the tens correctly on what they wrote:
4 + 3 = 7, no carry, bring the 7 down. A teacher marks the carry wrong
and the tens right. Under the note's rule, `add.fact`'s tens commit is
unscored, so the record shows nothing about tens addition. If the child
had slipped on the tens instead, it would show a failure. A teacher
would not keep only the errors.

## Finding

**DD1 (the rule keeps wrong acts and drops right ones, and is scoped to
decisions only). Must fix.**

1. **Asymmetry.** In bounds, a production-correct act is "unscored", and
   a production-wrong act is "a failure of its unit". Both are graded
   against the same thing, the production's `run` on the act's actual
   inputs. Only the right answers are thrown away. `blame.ts` ANDs a
   unit's commits, so for a unit with an earlier scored commit this
   changes nothing. A unit whose only commits come after the error
   (later columns, the next decision, `copy`) is either unobserved or a
   failure, never a success. Conditional on being observed, it is always
   a failure. That biases the memory model downward for exactly the
   units a test exercises late. The resolution of problem 38 §3 offers
   two treatments, graded or unscored, and this is neither: it is graded
   for wrong answers only. TRANSLATE.md §3 supports unscoring where no
   response is right, out of bounds. It does not support unscoring a
   right response in bounds. Review 7's example form ("unscored … when
   it is production-correct on its actual inputs") has this defect; the
   note adopted it.

   The symmetric rule: after an erroneous child return, an act out of
   its production's bounds is unscored. An act in bounds is graded on
   its actual inputs, right as success of its unit and wrong as failure.
   Applied to the worked cases: dragging 15 down after a wrong "no
   carry" is a right `copy`, a success. The tens of 47 + 38 above
   are right `add.fact` and decision commits, successes. 7 and 0 after
   a wrong "carry" on 7 stay unscored. The item still fails on the
   decision. `blame.ts` already records success for all-right units in a
   failed gate, so the only new mark the log needs is "unscored", for
   out-of-bounds acts.

2. **Scope.** The rule starts "after a committed wrong outcome", inside
   the paragraph on a wrong carry decision. A wrong executed product
   makes the same context. If `add.fact` gives 14 for 7 + 8, the child's
   4 and 1 are right `pv.ones` and `pv.tens` on 14. Under theory 69 §4
   item 2 they are on no alive method, so they are wrong, and
   `blame.ts` books failures on both: CC1's misattribution again. The
   resolution of problem 38 §3 speaks of any erroneous child return.
   State the rule for every context after a wrong commit in a test, or
   say it is limited to decisions and record the general case as open,
   with an owner.

## The rule after the fix

With DD1 settled, §2.2 can be adopted, with the log mark named for the
`session` and `game` tools.
