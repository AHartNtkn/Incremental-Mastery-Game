# Theory review 9 of note 98: ranking where every in-range response is correct (round 5, first reader)

**Reviewer:** "Review note 98 ranking rule (reviewer A)", one of the two
independent readers of round 5 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I have not read
reviews 6 or 8. I know their findings only from the note's own text and
its commit messages. I have read no round 5 review.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `27a89b68`, the changes since `fa49bfed` (the status line, §1, §5,
§7).
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites give the rule it proposes?
**Verdict:** fail (P1).

## Review 7's N1

Answered. §1 now says the table shows the record's check-based values
and that the item's verdict decides. It reads `cnt.choose` as
`fac.pick_side` is read: one stored number (`teacher.py`
`choose_checked`), read by `cnt.decide_keep`, so either it has one
correct response or it is an obstruction. Note 91 is excluded. §7 is
rewritten to match.

## Checked and holding

- **"The item's verdict accepts a subset of what the check accepts …
  never create one."** e_h = 0 needs every response in W_h accepted.
  Shrinking the accepted set can only break that, and it can only shrink
  the contexts where all of R_T is accepted. A disagreement is an
  obstruction, not a zero. So the check-based record does bound the
  instances from above.
- **§5, "required under at least one of its templates".** Freeness
  (note 91 §2) depends on the template's legal responses. So naming
  some template under which the context is required is what makes the
  condition well defined. A template under which the context is free
  leaves it out of its own minimum (note 91 rule 1). Even so, the type
  qualifies by §7.2's reason, which is the ground option 2 rests on.
  No grade 4 type is in that position.
- **§2, §4, §6** are unchanged and consistent with §1. Beyond
  |R_T| = 1, no type qualifies, and e* stays 0 on card-drop.

## Findings

**P1. §1 and §7 cite a grade 4 record that is not on main.** §1 says the
grade 4 thread "has since measured both types … so both are recorded as
note 69 §5 obstructions and refused under rule 7(d)". §7 says they are
"refused by grade 4's record under rule 7(d)". At `27a89b68` neither is
so:

- `content/grade4/procedure/translation.json` (last written by
  `effa5120`) still lists `cnt.choose` and `fac.pick_side` with an
  eligible number-field. Their e_declared values are 0.999956 and
  0.999999, and neither row says "ineligible".
- No grade 4 tool (`tools/translate.py`, `tools/record.py`,
  `productions.py`) mentions an obstruction for either type.
- No decisions entry or commit since `fa49bfed` records the
  measurement.

The note's conclusion does not depend on the refusal. §1's own argument
already shows neither type is an instance, either way. But the note
states, as a recorded fact, something the repo does not hold, and gives
no source for the measurement. Fix one of two ways:

- cite the commit and file once the grade 4 thread lands the
  measurement and the refusal; or
- reword both places as the grade 4 thread's report, not yet in the
  record, with its source.
