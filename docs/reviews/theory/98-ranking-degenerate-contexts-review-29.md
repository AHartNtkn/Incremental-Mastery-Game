# Theory review 29 of note 98: ranking evidence where every in-range response is correct (round 16, reviewer V)

**Verdict: fail (W1, minor).** The argument and the rule of §5 follow
from their inputs, and the cited texts say what the note says they say.
One sentence is wrong. §4 says options 2, 3 and 4 coincide "on grade 4's
record" partly because `cnt.choose` and `fac.pick_side` are "refused" and
"not ranked at all". The record the note itself cites ranks both types,
and §1 and §7 say the refusal is not yet written. The conclusion still
holds, but by §1's two-branch argument, not by the reason §4 gives.

- **Reviewer:** thread "Review note 98 round 16 (reviewer V)", one of the
  two independent readers of round 16 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note 96,
  note 92 C2)"). The procedure followed is that decision, with decision
  2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)", note
  97's GG (two generalist readers), and decision 2026-11-26 "Review
  findings are measured defects, and behaviour-preserving changes need no
  review round" (W1: a finding is a defect shown on the stored work).
- **Not read:** reviews 9 to 28 of note 98, and the other reader's review
  of this round. I saw only commit subjects in `git log`, including
  review 28's subject line.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `6e1f1c0d`, in full.
- **Declared question:** do the note's claims follow from its inputs, and
  does the text it cites (notably notes 78, 91, 69, 80 and 99) give the
  rule it proposes?

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notes 78, 91, 69, 80, 99) give the rule it proposes?

## Verdict

Not accepted (W1). Everything else checked holds.

## Method

- **Cited texts.** I read the following at `6e1f1c0d`:
  - note 78 §6 item 2, §7.1, §7.2 and proposed rules 4 and 5;
  - note 91 §2 and §5 rules 1 to 5;
  - note 69 §§4–5;
  - note 80 Rule 6;
  - note 15 §7.18 rule 11, with its amendments (i) to (vi).
- **Decisions.** I read decision 2026-11-30 "Grade 4's record refuses a
  type with no feasible template and its families, and selects over the
  rest".
- **Grade 4's record.** I read `translation.json` at `53b6114d` (the
  record §1 cites) and at `6e1f1c0d`: `candidates.types`, `results` and
  `conventions.laws`. I also read `certificates/*.json` `results` for the
  four types in §1's table.
- **Grade 4's code.** I read `tools/record.py` at `6e1f1c0d` (the
  `_route_bound` block, lines 419–425, and the refusal block, lines
  529–631). I read `tools/catalog.py` `OtherRectangle.solve` and
  `solve_all`, `tools/teacher.py` `choose_checked`, and its callers in
  `catalog.py`.
- **Pipeline state.** `pipeline.py status grade4` at `6e1f1c0d` shows
  certify, rank and record stale.

## Checked (holds)

- **§3's quotation of note 78 §7.2.** It is verbatim and complete. The
  phrase "no guesser who knows the question would pick" is note 78 §6
  item 2's.
- **§1's table.** It agrees with the certificates and the record.
  - `fac.pick_side`: R_T = {2, 3, 4} (`other_rectangle.json`), so one
    correct value gives 1 − 1/3. Its check accepts 2 to 9, so rule 8's e
    is 1 − 8/10⁷ ≈ 0.999999. The board is ineligible on the record.
  - Card types: R_T = {1..9} and {0..8}. The number field ranks 1 − 1/9
    = 0.888888, and card-drop ranks 0 with 0.5 declared.
  - `cnt.choose`: the record shows e 0.0 with 0.999956 declared.
- **Eleven types with |R_T| = 1.** There are eleven in `results` at
  `53b6114d` and at `6e1f1c0d`.
- **The routes §1 cites.** `OtherRectangle.solve_all` takes one side,
  `dk = (big or valid)[0]`. Every `fac.pick_side` in `solve` is followed
  by `test.divides` or `divide` on K. `choose_checked` always runs
  `compare(n)`. Its callers' comparisons (`frac.cmp_like`, `compare_big`)
  and `dec.write` read n, and `cnt.decide_keep` reads the comparisons.
- **§2's laws.** They match `conventions.laws`. `number-field` and
  `number-board` bind `ports` from `any` carrier. `card-drop` and
  `tile-to-cell` bind `one`.
- **§2's freeness condition.** Note 91 §2 and §5 rule 4 say a commit with
  a second legal binding is required. The note's "free … only when"
  states a necessary condition. Note 91's route-continuation clause is
  not restated, and that does not make the statement false.
- **The range condition gives e_h = 0.** If T meets the condition at h,
  every act in W_h is accepted, so e_h = 0. Case (b), a board whose legal
  responses all lie in R_T, is 0 under both laws and is refused by rule 8.
- **§3's three links and option 4.** (ii) and (iii) need every selectable
  template's least ranking e to be 0. This holds because rule 11 takes
  the minimum over types. Option 4's (a) and (b) together are the
  conjunction of the three links, so the rule of §5 is derived from §7.2's
  argument. The note says plainly that this extension is its own step,
  not note 78's text.
- **§5's parenthesis.** Note 80 Rule 6 is the infeasibility that note 15
  §7.18 rule 11 labels amendment (iv), and it compares ranking e.
- **§6.** Card-drop is the only drag of each card type. Drag count comes
  before e in rule 11 ("Then, in order: …"), and the e criterion is
  fourth after feasibility. Neither (a) nor (b) of §5 holds for the card
  types.

## Findings on the question

**W1. §4 rests the coincidence of options 2, 3 and 4 on a refusal the
cited record does not contain.**

- **What §4 says:** "On grade 4's record options 2, 3 and 4 coincide,
  switching nothing: … the only ranked types with a template at 0 are the
  card types, … and `cnt.choose` and `fac.pick_side`, refused, are not
  ranked at all."
- **The record §1 names** ("Grade 4's record at 53b6114d") ranks both
  types at 0, with no refusal.
  - `cnt.choose` has one candidate, `number-field`, with `e` 0.0 and
    `e_declared` 0.999956. It has no `ineligible`.
  - `fac.pick_side`'s `number-field` has `e` 0.0 and `e_declared`
    0.999999. Its board is ineligible.
  - `translation.json` at `6e1f1c0d` is the same, with no `refused`
    block.
  - §1's own table says "0 on the record" for both types.
- **The note contradicts itself.** §1 says the refusal "is not yet
  written". §7 says the record "will refuse … (not yet on main)". The
  refusal exists only in `tools/record.py` (`_route_bound`, commit
  `2927084`, an ancestor of `6e1f1c0d`), and the record stage is stale.
- **On the record as stored, option 3 does switch.** Every selectable
  template of each type ranks 0: `cnt.choose`'s only template is the
  field, and `fac.pick_side`'s board is ineligible. So option 3 ("a type
  at which every selectable template's least ranking e is 0, however each
  zero arises") would switch both fields, and options 2 and 4 would not.
  The sentence is false of the record it names.
- **The conclusion still holds, by the note's own §1.** Read by the
  item's verdict, as §1 says "decides", each type has one of two
  outcomes:
  - one value is correct at each context, so the field's ranking e is
    above 0 (1 − 1/3 for `fac.pick_side`) and option 3 has nothing to
    switch; or
  - the type is an obstruction that `record.py` on main refuses.

  §2's last paragraph already reasons this way, "once 'accepted' is the
  item's verdict".
- **Fix:** rest the clause on §1's two branches, or say that the stored
  record (`53b6114d`, stale) ranks both types at 0 and that `record.py`
  at `2927084` refuses them when the stage reruns. Do not state the
  refusal as a fact of "grade 4's record".
- **Severity:** minor. No rule, option or evaluation changes, but the
  sentence is a claim that does not follow from the input it cites.

## Handed on

None.
