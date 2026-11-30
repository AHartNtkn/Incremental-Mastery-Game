# Theory review 13 of note 98: ranking where every in-range response is correct (round 7, reader E)

**Reviewer:** "Review note 98 round 7 (reviewer E)", one of the two
independent readers of this round (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note"). I read no review of
note 98 numbered 9 to 12, and not the other reader's review of this round,
before recording this one.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
at `0cda4b0b`, whole, with the changes since `5704c6cf` (commits `f5b47e4`,
`0cda4b0`), against note 78 (§6, §7.1, §7.2, rules 4 and 5), note 91 (§2,
§5), the resolution of problem 38 (contexts, evidence (a)), and grade 4's
record at `53b6114d` (`content/grade4/procedure/translation.json`).
**Declared question:** do the note's claims follow from its inputs, and
does the text it cites (notably note 78, note 91) give the rule it
proposes?
**Verdict:** fail, one finding (S1).

## Findings

**S1. §§2–4 make a context free by what one template offers at that
context; note 91 §2, which they cite, makes a commit free only over the
whole of Θ.** Note 91 §2: "A commit h is **free** when, at every θ in the
certified Θ: every legal response the step admits is a correct act by the
item's own verdict … and the route goes on from every such response." Its
h is a commit site, quantified over every instance; rule 5 there has the
record certify freeness "over Θ … not only at the bank's instance". Note
98's h is a single context: §2's own example is "cards {0, 5}", one
instance, and the rank stage computes W = V ∩ R_T "context by context"
over certify's support (decision 2026-11-30 "Grade 4 ranks drag templates
whose responses leave R_T in a rank stage after certify"). Note 98 then
says, at such an h:

- §2: "A template under which h is required (some legal response at h
  lies outside R_T, note 91 §2)" and "A template whose legal responses at
  h all lie in R_T … has h free: h is not in its least, and no zero
  arises from h for it (review 11, Q1)."
- §3: "under a template free there, the context is not ranked at all."
- §4 option 2: "A template free at that context keeps rule 4, since for
  it the context is not ranked and no zero arises from it"; and 2′'s
  case "has that context free under the board, whose least can stay
  positive".

By note 91 §2 these hold only when every θ of h's commit accepts every
value of R_T (and the route goes on from each). Where only some instances
do, the commit is required under the board, h is in the board's least,
and since every legal response at h is accepted, e_h = 0 under rule 4's
law and under rule 8's declared law alike (1 − a/m with a = m). Concretely:
take a type with |R_T| ≥ 2, a number board whose detents are R_T (fixed
per type, note 78 rule 5) and a number field, and one instance θ₀ of a
commit at which the item accepts every value of R_T while other instances
accept one. Then:

1. §2's claim fails: the board's commit is not free, θ₀ is a required
   context of the board, and a zero does arise from it.
2. §5 does not remove that zero. θ₀ is required under the board and
   accepts every value of R_T, so §5 switches the board to rule 8's law,
   where e at θ₀ is still 0. Option 1's complaint that "a template with a
   required context accepting all of R_T would rank 0, the case §7.2
   rejects" is then not answered by option 2 for that template. (That
   zero is a property of the board, which offers no foil at θ₀, rather
   than of the convention; the note does not say so, and claims instead
   that no zero arises.)
3. The 2 versus 2′ separation added for review 12 R1 does not hold on
   this case. The board's least is 0 under every law and the field's is 0
   under rule 4, so 2′ switches the type; 2 switches both templates
   because θ₀ is required under each. Both give the same e. The example
   separates 2 from 2′ only if every instance of that commit accepts all
   of R_T, so that note 91 makes the commit free under the board; the
   note does not state that condition.

What the note needs: either state the per-context notion it uses and
derive it (note 91 does not give it), or read "required" and "free" as
note 91 does, per commit over Θ, and restate §2's second bullet, §3's
sentence, option 2's "A template free at that context …" and 2′'s example
with the condition "every instance of the commit accepts every value of
R_T", saying what §5 gives for a template whose legal responses at a
required, all-accepting context lie in R_T. The §5 rule text itself reads
correctly under note 91's commit-level "required"; the defect is in the
claims around it. Nothing on grade 4's record is such a case (§1), so the
correction changes no number.

## Checked and holding

- **The table (§1).** At `53b6114d`: `card.largest_left` card-drop e 0,
  e_declared 0.5, number-field e 0.888888; `fac.pick_side` number-field e
  0.0, e_declared 0.999999, board ineligible on rule 8; `cnt.choose`
  number-field e 0.0, e_declared 0.999956. Matches the table. Recomputed
  from the check, `cnt.choose` accepts every whole number ≥ 1 of the 10⁷
  field responses, so 1 − (10⁷ − 1)/10⁷ = 10⁻⁷, as the cell says.
- **|R_T| = 1 count.** The record's `results` give exactly 11 types with
  one value (`ang.full_turn` … `sub.self`), as §1 cites.
- **"The item's verdict can remove a zero but never create one."** Under
  rule 4, e_h = 1 − a/|W_h|; the item accepts a subset of what the check
  accepts, so a can only fall and e_h only rise. Holds. `fac.pick_side`'s
  1 − 1/3 follows from R_T = {2, 3, 4} (record `results` [[2, 4]]).
- **§3 on note 78 §7.2.** The quoted text is §7.2's; its condition is
  |R_T| = 1, its reason "knowing the range is knowing the answer", and the
  note now says the extension past |R_T| = 1 is its own step. Accurate.
- **Option 2 on |R_T| = 1** reduces to §7.2 as written: a number board is
  infeasible there (note 78 rule 5), and the remaining templates have
  required contexts.
- **§6.** The card types' only drag is card-drop at 0 and drag is ranked
  before e, so e* stays 0 and rule 11's fourth criterion still ties; the
  rule changes no grade 4 value. Holds on the record.
- **The note 91 distinction (end of §4)** is stated per commit and
  correctly: a context with a legal response outside R_T is required.

## Handed on

None.
