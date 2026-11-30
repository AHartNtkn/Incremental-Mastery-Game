# Theory review 5 of note 98: ranking where every in-range response is correct (round 3, first reader)

**Reviewer:** "Review note 98 ranking rule (reviewer A)", one of the two
independent readers of round 3 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I have not read
review 4. I know of its L1 and L2 only from the note's own text and
commit message. I have read no round 3 review.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `bf91164d`, the changes since `ac38222a` (§4 options 2 and 2′, the
closing paragraph of §4, §5, the status line). The checks are against
note 78 §7.2 and rule 4, and grade 4's record (`translation.json`,
`certificates/*.json` `check_inputs`, `productions.py`).
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites give the rule it proposes?
**Verdict:** fail (M1 only, a one-line fix; the derivation holds).

## Checked and holding

- **One degenerate context suffices (§4 option 2, §5).** Rule 4's ranking
  e is a least over required contexts. At a context where every value of
  R_T is accepted, every template's e_h is 0, so every template's least
  is 0, which is §7.2's stated consequence. §7.2's reason ("knowing the
  range is knowing the answer") holds at that context. §7.2 applies the
  declared law to the whole type, so §5's "at every context" follows
  §7.2's form.
- **2 against 2′.** The line drawn is whether §7.2's reason holds at some
  context. That is a criterion the text gives, and it keeps F1's verdict
  on card-drop. Under 2 a partly degenerate type has its other contexts
  ranked by the declared law. That type is §7.2's own case: its reason
  holds somewhere, and §7.2 sets one law per type. No grade 4 type is
  partly degenerate (below), so nothing measured turns on it.
- **"On grade 4, 2 and 2′ coincide."** Recomputed on the record:
  - Only three check types have recorded inputs: `rel.arrays`,
    `cnt.choose` and `fac.pick_side`.
    - `rel.arrays`: no context accepts all 49 values of R_T (0 of 49).
    - `cnt.choose`: all 4,855 contexts do.
    - `fac.pick_side`: all 17 contexts do.
  - A non-check type accepts one value per context, so it qualifies
    only with |R_T| = 1. Those are 11 types, `ang.full_turn` to
    `sub.self`, already under rule 8's law.
  - Under 2′, the types whose every eligible template has e = 0 are
    exactly `cnt.choose` and `fac.pick_side`.
  - So 2 and 2′ pick out the same types, as the note says.
- **§3 and §6** are unchanged and still agree with §5. `fac.pick_side`'s
  contexts all qualify, and e* stays 0 on the card types.

## Findings

**M1. The status line names the wrong round.** It reads "proposed rule,
round 2 of its theory review" and then says round 2 failed and "this
revision answers them". The revision under review is round 3 (commit
`bf91164d`, "Note 98 round 3"). Change "round 2" to "round 3".
