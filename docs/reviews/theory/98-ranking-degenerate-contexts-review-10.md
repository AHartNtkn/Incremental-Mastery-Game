# Theory review 10 of note 98: ranking where every in-range response is correct (round 5, second reader)

**Reviewer:** "Review note 98 ranking rule (reviewer B)", one of the two
independent readers of round 5. I read no review of note 98 numbered 9
or later before recording this one. It is numbered 10 so that it does not
take the first reader's number.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md) at `27a89b68` (diff from
`fa49bfed`), against note 91 §2, grade 4's `tools/teacher.py`
(`choose_checked`), `tools/record.py`, `translation.json`, and
`docs/decisions.md` at `27a89b68`.
**Declared question:** are reviews 7 and 8's N1 answered, and are the new
factual claims supported?
**Verdict:** fail, one finding (P1).

## Round 4

- **Review 8 N1, answered.** §5 now reads "a context, required under at
  least one of its templates (note 91 §2)". The added sentence that the
  item's verdict accepts a subset of the check's, so the record bounds the
  instances from above, is right.
- **`cnt.choose` by the item's verdict.** `choose_checked` stores one
  chosen number per instance and `cnt.decide_keep` reads it, so the
  argument made for `fac.pick_side` carries over: one number accepted, or
  item and production disagree. Either way no context accepts all of R_T.

## Finding

**P1. The note states a record that is not on main.** §1: "The grade 4
thread has since measured both types: at every sampled commit a later
step reads the product while the check accepts more than one value, so
both are recorded as note 69 §5 obstructions and refused under rule
7(d)". §7 repeats it: "refused by grade 4's record under rule 7(d)".
At `27a89b68`:

- `content/grade4/procedure/translation.json` (last written at
  `effa5120`) refuses no family (`families[f].refused` is empty for all),
  and still lists `cnt.choose`'s number field and `fac.pick_side`'s
  number field as eligible, each with ranking e 0.
- No tool under `content/grade4/procedure/tools/` records an obstruction
  under note 69 §5 or rule 7(d) for either type.
- The only text is the decision "The interfaces stage builds no family the
  record refuses", which says the record "now refuses three families and
  an anchor on `cnt.choose`". It names neither `fac.pick_side` nor the
  measurement the note describes, and the stored record does not show it.

The note's conclusion does not need this sentence. Its "either way"
argument already shows that neither type is an instance. But a theory
note may not cite as done a measurement and a record that cannot be
found. Either point to the commit and file where the grade 4 thread
recorded it, or say that it is to be measured and recorded by the grade 4
thread (as round 4 did for `fac.pick_side`).

## Holds

- §§2–4, the separation of options 2, 2′, 3 and 4, and §5's rule as now
  worded.
- §6: on grade 4 the rule changes nothing beyond |R_T| = 1, and e* stays
  0 through card-drop.
