# Theory review 2 of note 98: ranking where every in-range response is correct (round 1, second reader)

**Reviewer:** "Review note 98 ranking rule (reviewer B)", one of the two
independent readers of this round (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I read no other
review of note 98 before recording this one. It is numbered 2 so that it
does not take the first reader's number.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md) at `e423a318`, against
[note 78](../../theory/78-gesture-time-in-template-selection-resolution.md) §§6–7 and rules 4–5,
[note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md), `procedure/construct.py` (the joint selection),
`content/grade4/procedure/tools/translate.py`, `productions.py`, and the
record `translation.json` (at `e423a318` and at `effa5120`, which leaves
the four rows below unchanged).
**Declared question:** do the note's measurement, its reading of note 78
§7.2, and its evaluation of the options support the amended rule 4 and
the claim that the derivation decides (A4)?
**Verdict:** fail, two findings (K1, K2).

## Findings

**K1. For `cnt.choose` the zero is the item's, not the convention's; the
e_declared the note relies on is a truncated count.** §2 says "Rule 8's
declared law at the same contexts is positive (the e_declared values
above), so the zero is the ranking convention's", and §4 option 2 that
"e* > 0 again". Both read e_declared off the record without recomputing it.

- `cnt.choose`'s check is `_int(r) and r >= 1` (`productions.py`); it
  ignores the inputs. The number field's declared language is the whole
  numbers of at most 7 digits (note 78's opening measurement; `field_m`, `DIGITS = 7`), so
  under rule 8's law 9,999,999 of 10⁷ responses are accepted at every
  context: e_declared = 10⁻⁷, which `floor6` records as 0, and the
  candidate is infeasible by rule 8.
- The record's 0.999956 comes from `translate.py` lines 309–313: for a
  check type the accepted count is taken over `range(BOARD)` (the
  435-cell board, 434 accepted) and then reused as the field's numerator,
  1 − 434/10⁷. I reproduced both counts (434 on the board range;
  9,999,999 on the field's language).
- `fac.pick_side` is computed the same way but its accepted set {2, …, 9}
  lies inside the board's range, so its 0.999999 is right.

So `cnt.choose` is not an instance of the note's question: no template on
its menu gives it rule 8 evidence, and once the tool counts over the
field's language the type has no feasible candidate and the joint
selection returns none, whatever rule 4 says. The note needs to take
`cnt.choose` out of §1's measured set (or treat it as its own question:
a step any whole number ≥ 1 answers), and restate §4's "e* > 0 again" for
the types that remain. The tool defect belongs to the grade 4 thread
(grade4-tools); it is not the note's to fix, but the note may not stand
on its output.

**K2. The type-level reading of §7.2 is not among the options, and it
separates from option 2 on grade 4.** §3 argues that §7.2's reason holds
per context and that the text "was written at the type level because
|R_T| = 1 was the case in view". §7.2's stated consequence is itself a
type-level condition: "every template's ranking e would be 0". Read that
way, the exception extends to a type at which every template's least
ranking e is 0, and uses rule 8's law for the whole type. That reading is
not listed in §4, and it gives a different outcome:

- For `card.largest_left` and `card.smallest_left` the number field's
  ranking e is 0.888888; only the card-drop is 0. The type-level reading
  leaves card-drop at 0, and since rule 11 ranks drag count first and
  `construct.py` takes e* within the preferred mode, e* stays 0 for the
  build. Option 2 lifts the card-drop to 0.5 and e* with it.
- Option 2 also mixes two laws inside one template's minimum (rule 4's
  at some contexts, rule 8's padded law at others), which §7.2 never
  does for a type. The note does not say why a minimum over mixed laws
  ranks templates the way rule 11 intends, given that note 78 §6 item 2
  introduced rule 4 because the declared law rewards padding.

Since the two readings of the text decide differently, "Option 2 is the
one the text gives" and the A4 claim do not yet follow. The note should
add the type-level option and separate it from option 2 by derivation,
or, if the text does not separate them, say so and treat it under
CLAUDE.md rule 2 (research or an ask) rather than as settled.

## Holds

- §1's other figures: 190 types; the four types' preferred-mode e of 0
  and their e_declared values as recorded; e* = min over types of the
  best e within the preferred mode is what `construct.py` computes.
- §2's mechanism for the card-drop ({0, 5} with R_T = {1, …, 9}) and the
  number field (`rank = 1 − max accepted / |R_T|`) is the code's.
- §3 quotes note 78 §7.2 accurately.
- §4's distinction from note 91 is right: these commits are not free,
  because some legal response is rejected.
- Options 3 and 4 are correctly set aside for the reasons given.
