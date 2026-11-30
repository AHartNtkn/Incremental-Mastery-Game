# Theory review 26 of note 98: ranking evidence where every in-range response is correct (round 14, reviewer Q)

**Verdict: fail (QQ1, minor).** The note's derivation holds on every
point I checked: the range condition is now defined once and used in
that one sense in §§2–5; §3 quotes note 78 §7.2 verbatim and states
plainly that extending the exception past |R_T| = 1 is the note's own
step; option 4 switches exactly where all three links of §7.2 hold; and
the claim that the rule reaches no grade 4 type follows from the record
and from the code it cites, independently of how bindings are counted.
One sentence fails the question: §1 attributes to the cited decision a
measurement the decision does not report.

- **Reviewer:** thread "Review note 98 round 14 (reviewer Q)", one of the
  two independent readers of round 14 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", note 97's GG (two generalist readers), and decision
  2026-11-26 "Review findings are measured defects" (a finding must be
  shown on the stored work; a failure reachable only outside ordinary use
  is a residual).
- **Not read:** the other reader's review of this round, and reviews 9 to
  24 of note 98. I read review 5 only for its count of |R_T| = 1 types,
  which §1 cites. I saw the commit subjects of reviews 23 and 24 and the
  word diff of 659c50b..427d728c (which shows the status line and the
  changed sentences), not the review files. The other reader's review
  was pushed as review 25 while I pushed this one, so this one is review
  26. I saw only its commit subject, after this review was written and
  committed, and have not opened the file.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `427d728c`.
- **Declared question:** do the note's claims follow from its inputs, and
  does the text it cites (notably notes 78, 91, 69, 99) give the rule it
  proposes?

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably notes 78, 91, 69, 99) give the rule it proposes?

## Verdict

Not accepted: QQ1. It is one sentence, it carries no step of the
argument (the note says so itself), and the fix is a change of wording
or of citation.

## Findings on the question

- **QQ1 (§1, the `cnt.choose` paragraph; minor).** The note says: "The
  grade 4 thread reports (decision 2026-11-30 "Grade 4's record refuses a
  type with no feasible template and its families, and selects over the
  rest", `tools/record.py`; review 24, O3) that it has measured both
  types: **at every sampled commit** a later step reads the product while
  the check accepts more than one value". The cited decision says no such
  thing. Its text: the record "makes every template of a check type with
  whole-number responses ineligible **where** its check accepts more than
  one value **at a commit** whose product a later step reads … On the
  current bank that is cnt.choose and fac.pick_side". The cited tool
  tests the existential: `tools/record.py` lines 100–101 (docstring "at
  **some** commit whose product a later step of the same worked solution
  reads") and line 120 records one witness commit per type. So the source
  supports "at some commit of each type", not "at every sampled commit",
  and it reports a rule the tool applies, not a measurement.

  The stronger statement is true, but from other inputs: every
  `cnt.choose` step is made by `choose_checked` (`tools/teacher.py`
  999–1008), which always writes `compare(n)` after it, and every
  `fac.pick_side` step (`tools/catalog.py`, `OtherRectangle.solve`, the
  `divide` route) is followed by `test.divides` or `divide`, both reading
  K. The fix is either to quote the decision's own words ("at a commit
  whose product a later step reads", for each type) or to keep "every"
  and cite those two functions for it. Nothing else in the note changes:
  as the note says, its argument does not rest on the grade 4 report.

## What I checked and found to hold

- **Note 78.** §3's quotation of §7.2 is verbatim, label included. Rule 4
  (responses in R_T, |R_T| ≥ 2) and its carriage into note 15 §7.18
  rule 11 as amendment (ii) are as §5 describes. "Rule 11's fourth
  criterion" (§6) is right: after feasibility the order is auxiliary
  families, drag count, fields, then the largest minimum of e.
- **Note 91.** §2's freeness (every legal act correct by the item's
  verdict at every θ, one legal binding) matches note 91 §2 and rule 4
  (more than one binding, a dead option, or a response no method goes on
  from makes a commit required). Reading "legal" per template follows
  from note 69 §4 rule 1, which note 91 lists among its inputs.
- **Note 69.** §4 rules 1, 2 and 4 are cited for what they say: bindings
  legal under the template's pick and drop law, the verdict as an enabled
  step of an alive method, and counts over bindings and responses.
  `conventions.laws` at 427d728c: number-field and number-board pick
  `binds: ports, state: any`; tile-to-cell and card-drop `binds: one`.
- **Note 99.** Its option 3 states note 98's §5 condition as written. It
  owns the |R_T| = 1 multi-binding question and, through its §4 step 1
  (the rank stage counts bindings for every type), the measurement §6
  hands to it.
- **The range condition** (O2's subject). Defined once in §2; §2's
  bullets, §3, §4's options 2 and 4, §4's last paragraph and §5 (a) all
  use it in that sense. It is strictly stronger than e_h = 0 under rule
  4, which is what separates card-drop's zero (W_h = {5} all accepted,
  but 1–4 and 6–9 not accepted on any binding) from the range's zero.
- **The record (53b6114d, and unchanged at 427d728c for these types).**
  R_T: `card.largest_left` 1–9, `card.smallest_left` 0–8,
  `fac.pick_side` 2–4, `cnt.choose` 138 values. Card-drop e 0, declared
  0.5; number-field 0.888888 = 1 − 1/9; `fac.pick_side` field 0,
  declared 0.999999 = 1 − 8/10⁷; `cnt.choose` 0, declared 0.999956;
  `translation.json` has no `refused` key at 07e35cc1 or at 427d728c.
- **"No type with |R_T| ≥ 2 has a template meeting the range
  condition"** (§§1, 2, 4). An execute type gives one result per binding,
  so with |R_T| ≥ 2 it cannot meet the condition; the only check types
  with |R_T| ≥ 2 in `productions.py` are `cnt.choose`, `fac.pick_side`
  and `rel.arrays` (board and field both 0.979591). The first two are
  settled by the item's verdict as §1 argues (`choose_checked` keeps one
  number; `OtherRectangle.solve_all` stores one dividing side,
  `dk = (big or valid)[0]`). This holds whatever the binding count, so
  §6's "It does not change e*" does not depend on note 99.
- **Option 4 against §7.2's three links.** Condition (b) is §7.2's link
  (iii) at the type: if every selectable template is at 0, every build
  containing the type has least 0. A switched template that is selectable
  has a legal act outside R_T (otherwise it is §2's case (b) and rule 8
  refuses it), so rule 8's law makes it positive and lifts the pin.

## Handed on

None.

## Residual (W9)

- §5 (b) counts "eligible" templates, and note 80 rule (iv)'s eligibility
  compares drags by ranking e, which §5 then changes for switched
  templates. The rule does not say whether eligibility is taken before or
  after the switch. It reaches no grade 4 type (§§1, 6), so no stored or
  in-flight work shows a difference; if a type ever meets (a) and (b)
  with two drags that rule (iv) compares, the order should be stated then.
