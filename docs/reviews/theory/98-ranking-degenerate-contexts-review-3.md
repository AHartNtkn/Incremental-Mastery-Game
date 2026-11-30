# Theory review 3 of note 98: ranking where every in-range response is correct (round 2, first reader)

**Reviewer:** "Review note 98 ranking rule (reviewer A)", one of the two
independent readers of round 2 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). Of round 1's other
review (review 2) I saw only its header, and I have read no round 2
review of note 98.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `ac38222a`, against note 78 (§6 item 2, §7.2, rule 4), note 91 (§1, §2,
rule 4), `procedure/construct.py`'s e* and grade 4's record
(`translation.json`, `ranks/round_cards.json`, `productions.py`,
`tools/translate.py`).
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites give the rule it proposes?
**Verdict:** pass.

## Round 1's findings

- **F1, answered.** §2 and §3 now separate the template's zero from the
  type's. The card types are left to rule 4, for the reason review 1
  gave (number-field 0.888888, card-drop's only other card outside R_T).
  The per-context option is set aside (§4 option 3).
- **F2, answered.** §1 recomputes `cnt.choose` from its check: 9,999,999
  of 10⁷ accepted, so e_declared is 10⁻⁷, floored to 0. It takes the type
  out of the question and hands it to rule 8 or note 91. The cited
  `translate.py` lines 309–313 are the check-type branch, at both
  53b6114d and HEAD.

## Checked

- **§1 table.** It matches `translation.json`: card-drop 0 with e_declared
  0.5, and number-field 0.888888 for both card types; fac.pick_side's
  board ineligible and its field at 0 and 0.999999. `ranks/round_cards.json`
  holds card-drop's 0.0 for both card types.
- **fac.pick_side's condition.** I ran its check: it accepts exactly 2 to 9
  at any input. R_T is {2, 3, 4} (`results` [[2, 4]]). So every value of
  R_T is accepted at every context, and every template's W_h is all
  accepted. Its declared e is 1 − 8/10⁷, floored to 0.999999.
- **The rule's condition contains |R_T| = 1.** With one result over Θ,
  that value is the result, and so accepted, at every context. §5 is
  therefore a superset of note 78 rule 4's |R_T| = 1 clause and agrees
  with it there. It also keeps one law per type, as §7.2 does.
- **Reading §7.2's condition as its stated reason.** §7.2 gives "knowing
  the range is knowing the answer … every template's ranking e would be
  0" as why the convention does not apply. §5's condition is exactly the
  type-level case where that holds. Rule 8's declared law for such a type
  counts out-of-range foils, but §7.2 accepts that for |R_T| = 1 ("rule
  8's declared law unchanged"), so nothing new is admitted.
- **Note 91 distinction.** fac.pick_side's field rejects 0, 1 and every
  value above 9. So its commits are not free (note 91 §2) and stay
  required, as §4 says.
- **§6, no change to e*.** `construct.py` takes e* = min over types of the
  best e within the mode. Drag is chosen first, and card-drop is the card
  types' only drag, so e* stays 0. The note says so and does not claim
  the vacuity is cured.
- **§7.** It records the remaining vacuity as rule 11's order, not this
  rule's, and routes it to measurement and then, if needed, an ask. That
  is consistent with CLAUDE.md rule 2. It is not a defect of this note's
  derivation.

## Findings

None.
