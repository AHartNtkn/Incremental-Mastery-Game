# Theory review 4 of note 98: ranking where every in-range response is correct (round 2, second reader)

**Reviewer:** "Review note 98 ranking rule (reviewer B)", one of the two
independent readers of round 2. I read no review of note 98 numbered 3
or later before recording this one. It is numbered 4 so that it does not
take the first reader's number.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md) at `ac38222a`, against
note 78 §§6–7 and rule 4, note 91, `procedure/construct.py`, grade 4's
`productions.py`, `tools/translate.py` and `translation.json` at `ac38222a`.
**Declared question:** do the revised measurement, the reading of note 78
§7.2, and the option evaluation support the amended rule 4 and the A4
claim, and are round 1's K1 and K2 answered?
**Verdict:** fail, one finding (L1), one nit (L2).

## Round 1

- **K1, answered.** `cnt.choose` is out of the note's question, with its
  rule 8 value recomputed (10⁻⁷, floored to 0) and the tool defect named.
- **K2, answered in substance.** The type-level reading is now option 2
  and is the one adopted; the per-context reading is set aside for the
  reasons the note gives (it counts the foil rule 4 discounts, and mixes
  laws). But the type-level condition the rule states is not the one §7.2
  states (L1).

## Findings

**L1. The rule's condition is narrower than §7.2's, while §4 says it is
§7.2's condition "read as stated … with nothing added".** §3 quotes §7.2's
condition as "every template's ranking e would be 0". Under rule 4 a
template's ranking e is its least over contexts, so that condition holds
as soon as **one** context accepts every value of R_T: at that context
W_h ⊆ R_T is all accepted for every template. §5's rule instead requires
every value of R_T to be accepted at **every** required context. A type
with one or more such contexts but not all of them meets §7.2's stated
condition, every template ranks 0, e* is 0 for the whole build (the
outcome §7.2 rejects), and the amended rule does not cover it.

On grade 4 the two coincide: the only types whose every eligible
template has ranking e 0 are `cnt.choose` and `fac.pick_side`
(recomputed on `translation.json` at `ac38222a`), and `fac.pick_side`'s
check accepts {2, …, 9} at every input. So nothing on grade 4 changes,
but the rule is stated for every subject. The note should either state
the rule with §7.2's condition (some context at which every value of R_T
is accepted, so that every template ranks 0), or derive why the narrower
"every context" follows from §7.2's reason (knowing R_T is knowing an
accepted answer), and then drop "read as stated" and "nothing added". If
the text does not separate the two, that is not an A4 exit.

**L2 (nit).** §4 option 3 says "Both readers showed §7.2 does not give
it (F1, K2)". K2 showed that the type-level reading separates from the
per-context one on grade 4 and asked that they be separated; it did not
show that §7.2 excludes the per-context reading. The note's own reasons
for setting option 3 aside stand without the attribution.

## Holds

- §1's table: card-drop 0 and number-field 0.888888 for both card types
  (1 − 1/9 at a context with cards {0, 5}); `fac.pick_side` R_T = {2, 3, 4},
  check 2 ≤ r ≤ 9 whatever the input, field 1 − 8/10⁷ = 0.999999;
  `cnt.choose` 9,999,999 of 10⁷ accepted. The record's values are
  unchanged at `ac38222a` from `53b6114d`.
- §2's two kinds of zero, and that card-drop's zero is rule 4's intended
  verdict (its only foil lies outside R_T, note 78 §6 item 2).
- §4's note 91 distinction for `fac.pick_side` (0, 1 and values above 9
  are rejected, so its commits are required).
- §6: the rule lifts `fac.pick_side` to 0.999999 and leaves e* at 0
  through card-drop, since `construct.py` takes e* within the preferred
  (drag) mode.
- §7 correctly leaves the remaining vacuity of rule 11's fourth criterion
  as a question about rule 11's order, not this note's.
