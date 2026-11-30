# Theory review 1 of note 98: ranking where every in-range response is correct (round 1, first reader)

**Reviewer:** "Review note 98 ranking rule (reviewer A)", one of the two
independent readers of this round (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I read no other
review of note 98 before recording this one.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `e423a318`, against note 78 (§6, §7.2, rule 4), note 91, note 15 §7.18
rule 11 as `procedure/construct.py` computes it, and grade 4's record
(`content/grade4/procedure/translation.json`, `tools/translate.py`,
`productions.py`; unchanged on these four types at `b3f2ab77`).
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites give the rule it proposes?
**Verdict:** fail (F1, F2).

## Checked and holding

- **The vacuity.** `construct.py` takes e* as the least over types of the
  best e within the type's mode, then ties every candidate with e ≥ e*.
  The record has four types whose best e in their mode is 0, so e* = 0
  and the fourth criterion ties everything, as §1 says.
- **fac.pick_side.** Its check accepts every whole number 2 to 9 at every
  input (`productions.py`), and R_T = {2, 3, 4}. So every in-range
  response is correct at every context, for every template that ranks
  inside R_T. That is §7.2's case (knowing R_T is knowing an accepted
  answer, whatever the template) at every context of the type. Its
  declared e, 1 − 8/10⁷, is computed correctly.
- **The note 91 distinction (§4).** Correct: these commits have wrong
  legal responses, so they are not free and stay required.

## Findings

**F1. For the card types the zero is the template's, so §7.2's reason
does not carry to them (§2, §3, §4 option 2).** §7.2's exception rests on
two things together: a blind responder who knew R_T "would have the
skill", and so "every template's ranking e would be 0". For
`card.largest_left` and `card.smallest_left` the second is false on the
record. Their number-field has ranking e 0.888888 (1 − 1/9). Only
card-drop is at 0, because at a context like cards {0, 5} its one other
response, 0, is outside R_T = {1, …, 9}. That foil is exactly the kind
rule 4 was adopted to discount (note 78 §6 item 2: foils "no guesser who
knows the question would pick"). The blind responder there does not have
the skill of picking the larger card. It exploits a template whose only
foil is non-functional.

So §2's "the zero is the ranking convention's, not the item's" is false
for these two types: it is the card-drop item's, at h. And option 2 would
rank card-drop at those contexts by its declared 0.5, which counts the
non-functional foil 0. That is the reverse of what rule 4 computes,
applied exactly where rule 4 bites. §4's "Option 2 is the one the text
gives" therefore does not follow for these types. The vacuity for them
comes from rule 11 ranking drag count before e, with card-drop their only
drag, not from a zero that every template shares. §3's argument (the
reason is "a property of the guess, not of the count") would need to show
that template-dependent zeros are covered, and the text it quotes says
the opposite ("every template's").

What the note needs: either a derivation for template-dependent zeros
that does not lean on §7.2's reason, or an ask under research-asks.md if
no derivation decides. The A4 "derivation decides" exit is not available
while this case rests on F1's reading.

**F2. cnt.choose's declared e of 0.999956 is a tool defect, and its true
value is about 10⁻⁷ (§1, §2).** `productions.py` line 554 checks
`cnt.choose` as `_int(r) and r >= 1`, whatever the inputs. So the
number-field accepts every whole number from 1 to 9,999,999, and rejects
only 0, out of the 10⁷ responses of its language. Rule 8's declared e at
every context is 1 − 9,999,999/10⁷ = 10⁻⁷, which floors to 0, so the type
has no feasible candidate under rule 8.

The record shows 0.999956 because `tools/translate.py` (lines 310–313)
counts accepted values only on the 435 board cells (`range(BOARD)`, 434
accepted) and then carries that count into the field's 10⁷: 1 − 434/10⁷
= 0.9999566. The check accepts values far above 434, and the type's own
R_T reaches 8,950.

So for cnt.choose, §2's "Rule 8's declared law at the same contexts is
positive … so the zero is the ranking convention's, not the item's" is
false. The zero is the item's: it accepts almost every response it
admits. Option 2 would rank this commit near 1, which makes it the
best-evidenced commit of the build when it carries almost none. The type
belongs to rule 8 (an obstruction, or note 91 if the item's field turns
out to admit no rejected response), not to this note. §1's count of four
types becomes three, and option 2's claim that rule 8 "already
guarantees e_declared > 0" is true there only because the record's
e_declared is wrong. The tool defect belongs to the grade 4 translate
stage (handed on below). The note's error is building on the recorded
value without checking it against the check.

## Handed on

- To the grade 4 translate stage's builder: `translate.py` lines 310–313
  count a check type's accepted responses on the board's 435 cells and
  reuse the count for the number-field's 10⁷. For any check type that
  accepts values of 435 or more, the field's e_declared is overstated.
  cnt.choose is the one measured here.
