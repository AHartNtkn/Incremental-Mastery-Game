# Theory review 7 of note 98: ranking where every in-range response is correct (round 4, first reader)

**Reviewer:** "Review note 98 ranking rule (reviewer A)", one of the two
independent readers of round 4 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I have not read
reviews 4 or 6. I know their findings only from the note's own text and
its commit messages. I have read no round 4 review.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `fa49bfed`, the changes since `bf91164d`. The checks are against note
91 §2, note 78 §7.2 and rule 4, and grade 4's `tools/catalog.py`,
`tools/teacher.py` and `productions.py`.
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites give the rule it proposes?
**Verdict:** fail (N1).

## Checked and holding

- **M1 (the status line).** It now names round 4.
- **fac.pick_side under the item's verdict.**
  - `OtherRectangle.solve_all` stores the dividing route for one side
    only: `dk = (big or valid)[0]` (catalog.py line 1977).
  - `fac.pick_side`'s result is read by the next steps (`test.divides`
    or `divide`).
  - So by note 91 §2 (and its trace restriction, as in note 91's own
    point example) the correct response at a context is that one side.
    The other outcome is an item–production disagreement, which is an
    obstruction.
  - Either way no context accepts all of R_T = {2, 3, 4}. With one
    correct side, the field's ranking e is 1 − 1/3.
- **§2, §3, §4 and §5.** They are restated without `fac.pick_side`. They
  stay consistent with the reasoning that reviews 3 and 5 checked. §5's
  "accepted by the item's verdict" is note 91 §2's adopted definition.
- **§6.** On the record only the |R_T| = 1 types qualify, so nothing else
  changes. e* stays 0 on card-drop.

## Findings

**N1. §1 and §7 still settle `cnt.choose` by its check, against the note's
own adopted reading.** §1 now states that "accepted" is the item's
verdict, not the check's (note 91 §2), and applies that to
`fac.pick_side`. But the paragraph above it, the table row and §7 still
rest on `cnt.choose`'s check (`r >= 1`):

- "e_declared is 10⁻⁷ and the type is infeasible under rule 8";
- "its zero is the item's under every law";
- "it belongs to rule 8 (an obstruction, or note 91 …)";
- §7: "rule 8 or note 91, once grade 4's translate stage counts …";
- §1's opening line: values "recomputed from the type's check".

`cnt.choose` is in `fac.pick_side`'s position exactly:

- `teacher.py` `choose_checked` (line 1005) stores one chosen number,
  `inside`, and `cnt.decide_keep` reads it. Its docstring says "a first
  try outside the range is not a route".
- So by the item's verdict one number is correct per context. Rule 8's
  declared e is then about 1 − 10⁻⁷, so the type is feasible, and its
  ranking e is 1 − 1/|R_T| > 0.
- Or item and production disagree, which is an obstruction under note
  69 §5, as §1 says for `fac.pick_side`.
- Note 91 cannot apply either way. A free commit needs every legal
  response correct by the item's verdict, and the field's 0 is never
  correct.

The note's conclusion, that `cnt.choose` is not an instance, still holds.
But its stated reason and its routing (rule 8 infeasibility, note 91) do
not. Read §1's way, they would send a type the item grades to the wrong
rule. Fix: give `cnt.choose` the same treatment as `fac.pick_side`. Also
correct the table row, the opening line's "recomputed from the type's
check", and §7.

My review 1 F2 read `cnt.choose` by its check too. The recount it handed
on, over the field's whole language, still stands as a tool fix. But
under note 91 §2 the count that governs is the item's verdict, not the
check's.
