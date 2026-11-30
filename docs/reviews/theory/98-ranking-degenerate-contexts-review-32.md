# Theory review 32 of note 98: ranking evidence where every in-range response is correct (round 17, reader X)

**Verdict: fail (P1; P2 is minor).** The note's measurements check out on
the stored record and code, and its grade 4 conclusions hold: on grade 4's
record the rule of §5 switches nothing. But the step that separates its
adopted option 4 from options 2 and 3 reads link (iii) of note 78 §7.2
without rule 11's order. §6 of the note itself says the card types pin
every grade 4 build's e* at 0 although their number field is positive,
because drag is ranked before e. §3 and condition (b) of §5 assume the
opposite. Separately, §1's "a later step reads the product at every
commit" is false at `cnt.choose`'s written anchor.

- **Reviewer:** thread "Review note 98 round 17 (reviewer X)", one of the
  two independent readers of round 17 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note 96,
  note 92 C2)"). The procedure followed is that decision, decision
  2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)",
  note 97's GG (two generalist readers), and decision 2026-11-26 "Review
  findings are measured defects, and behaviour-preserving changes need no
  review round" (a finding is a defect shown on stored work or on an input
  ordinary use reaches). The form is the one decision 2026-11-26 "A
  review answers its declared question; other findings are handed on to
  their stage" sets out.
- **Not read:** reviews 1 to 31 of note 98, including the other reader's
  review of this round. I saw only the commit subject lines of reviews 30
  and 31 in `git log`. Review 31's subject appeared when my push of this
  review, then numbered 31, was refused, after the findings below were
  written and committed. I renumbered this review to 32 and did not open
  that file.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `8da3344f`, in full.
- **Declared question:** do the note's claims follow from its inputs, and
  does the text it cites (notably notes 78, 91, 69, 80, 99) give the rule
  it proposes?
- **Method:**
  - I read note 78 in full (§§5–7, rules 4 and 5, §6 item 2, §7.2), note
    91 in full, note 69 §§4–5, note 80's rule 6 and its §7.18 amendment
    (iv), note 15 §7.18 rule 11 with its amendments, and note 99's
    question and options.
  - I read decisions 2026-11-30 "Grade 4's record is its own tool, writes
    rule 8's e as min_evidence…", "Grade 4's record refuses a type with no
    feasible template and its families, and selects over the rest" and "A
    family refused under rule 7(d) is a reported obstruction".
  - I read `content/grade4/procedure/translation.json` at `8da3344f`
    (`candidates.types`, `results`, `commits`, `conventions.laws`).
  - I read `productions.py` (`cnt.choose`, `fac.pick_side`),
    `tools/translate.py` `_accepted`, `tools/catalog.py`
    `OtherRectangle.solve` and `solve_all`, `tools/teacher.py`
    `choose_checked` and its four callers, `tools/record.py`
    `_route_bound` and its use, and `procedure/construct.py` `_feasible`,
    `joint_best` and `select`.
  - I ran `record._route_bound(record.contexts())` at `8da3344f`.
  - I read the bank file `anchor-cnt.choose.json`.

## Checked (holds)

- **§1's table.** It matches the stored candidates.
  - The card types: card-drop has e 0 and e_declared 0.5, and the number
    field has 0.888888.
  - `fac.pick_side`: the number board is ineligible ("e = 0 under rule
    8's declared law"), and the field has e 0 and e_declared 0.999999.
  - `cnt.choose`: one number field, with e 0 and e_declared 0.999956.
  - The recomputations are right: 1 − 8/10⁷ rounds to 0.999999, and
    1 − (10⁷ − 1)/10⁷ = 10⁻⁷ floors to 0.
- **The table is complete for selectable templates.** Among templates not
  marked ineligible, the only ones with ranking e 0 on the stored record
  are card-drop for the two card types and the number field for
  `cnt.choose` and `fac.pick_side`. Every other type with |R_T| ≥ 2 has
  an eligible template with positive ranking e (`ans.state`, `copy` and
  `pv.place_of` through a non-number template).
- **`fac.pick_side`.**
  - The check accepts 2 to 9 whatever the input.
  - `solve_all` stores one divide route per instance (`dk = (big or
    valid)[0]`).
  - Every `pick_side` in `solve` is followed by `test.divides` or `divide`
    on K.
  - R_T = {2, 3, 4}, so "1 − 1/3" is right on the response-only count.
- **`cnt.choose` inside worked routes.**
  - `choose_checked` is the only writer of the step.
  - It always runs `compare(n)`: `frac.cmp_like` in the decimal families
    and `compare_big` in the units family.
  - `cnt.decide_keep` reads the comparisons.
- **The record's refusal.** `_route_bound` at `8da3344f` returns a
  witness for both types:
  - `cnt.choose`: 9,999,999 values at MCAS-2024-28b s5;
  - `fac.pick_side`: 8 values at MCAS-2024-12c s4.

  The stored `translation.json` has no `refused` key, as §1 says. Commits
  `2927084`, `07e35cc1` and `6e1f1c0d` are ancestors of `8da3344f`.
- **The pick and drop laws (§2).** `conventions.laws` binds ports from any
  carrier for number-field and number-board, and one for tile-to-cell and
  card-drop.
- **The |R_T| = 1 count (§1).** Eleven types in `results` have one value.
- **"Reading by the item's verdict can remove a zero but never create
  one."** Under rule 4, e_h = 1 − |accepted ∩ W_h| / |W_h|. Narrowing
  "accepted" cannot lower it.
- **Note 91.** Note 98's freeness (§2: every legal act correct by the
  item's verdict, and one legal binding) agrees with note 91 §2 and its
  rules 4 and 5. Note 98 folds note 91's "the route goes on" into the
  item's verdict, as its §1 says.
- **§6.** `construct.select` writes `min_evidence` from the candidate's
  `e`, which `record.py` writes. `_feasible` reads `e_declared`. So the
  ranking e and the conditions of §5 belong to the record stage, as §6
  says.

## Findings on the question

- **P1. Link (iii) of note 78 §7.2 is read without rule 11's order, so
  condition (b) does not follow, and §3 contradicts §6.**
  - **What §3 and §5 say.**
    - §3: "If some selectable template stays positive … the type does not
      pin the builds, (iii) fails."
    - §3 again: the card types fail (ii) because "the number field
      separates".
    - §5 (b) then asks whether "every template the build could select
      for the type (eligible, and feasible under rule 8 …)" has least
      ranking e 0.
  - **What rule 11 does.** It is lexicographic. "Most distinct original
    target types assigned a drag" comes before "largest minimum of e_h"
    (§7.18 rule 11). Grade 4's selection implements this per type.
    `procedure/construct.py` `joint_best` keeps only the drag candidates
    of a type that has a feasible drag. It then takes e* as the least,
    over types, of the best e within that mode. An entry template's e is
    never compared when the type has a feasible drag.
  - **What §6 says.** The note's own §6 states the consequence for the
    card types: "the card types keep card-drop's 0 (drag is ranked before
    e and card-drop is their only drag), so rule 11's fourth criterion
    ties every grade 4 build". §7 says the same.
  - **The contradiction.** The card types have a positive selectable
    template (the field, 0.888888), and yet the fourth criterion stops
    separating every grade 4 build. That is exactly what §3 says cannot
    happen. "The number field separates" (§3) is false under rule 11 as
    written and as `joint_best` runs it.
  - **Why it matters for the rule.** Link (iii), "every build's least
    ranking e is 0, and the criterion stops separating", is a property of
    the builds the fourth criterion compares. Those are the builds already
    tied on the first three criteria. Condition (b), quantified over every
    eligible, rule-8-feasible template, is sufficient for (iii) but not
    necessary. So option 4 does not switch in a case where all three links
    hold. Grade 4's published laws are enough to build such a case:
    - Take a type with 2 ≤ |R_T| and R_T a proper subset of 0–9.
    - Its tray (tile-to-cell, a drag that binds one carrier) meets the
      range condition at a required context h. h is required because the
      tray has tiles outside R_T, so the tray is feasible under rule 8.
    - Its number board is infeasible for another reason.
    - Its number field, which binds ports from any carrier, has another
      legal binding at h on which not every value is accepted. So the
      field's least ranking e is positive once bindings are counted
      (note 69 §4 rule 4, which §2's terms adopt).

    Then:
    - (i) holds for the tray at h.
    - Every build the fourth criterion compares gives this type the tray,
      at 0, so (ii) holds for the templates those builds use, and (iii)
      holds too.
    - (b) fails, because the field is selectable and positive, so option
      4 leaves the tray at 0.

    Option 2 would switch the tray here. §4's claim that option 4 "follows
    all three links of §7.2 and switches nothing where one fails", and that
    options 2 and 3 are set aside because each "switch[es] where one link
    fails", therefore rests on reading (iii) without rule 11's order.
  - **The converse case.** §3's example for option 2's failure is "a
    board free at that commit … beside a number field". There the board is
    a drag. When it is feasible, the field's e is never compared by the
    fourth criterion, so switching the field does not change what that
    criterion reads. The note has to show how that override changes the
    selection before it can count against option 2.
  - **What this does not change.** No grade 4 type with |R_T| ≥ 2 has a
    template meeting the range condition today (checked above), so
    nothing measured on grade 4 changes. The defect is in the derivation
    that picks option 4 and in the text of (b).
  - **What a fix would need to do.** It would either state (b) over the
    templates the fourth criterion actually compares (after the first
    three criteria), or derive from note 78 and rule 11 why (b) should
    ignore that order. Either way, §3's "the number field separates" and
    "(iii) fails" sentences have to agree with §6.

- **P2 (minor). "A later step reads the product at every commit" is false
  at `cnt.choose`'s written anchor.**
  - **What §1 says.** "That a later step reads the product at every
    commit follows from the routes themselves: `choose_checked` always
    runs `compare(n)`", and "note 91 cannot apply, since a later step
    reads the result".
  - **What the bank shows.** The bank also stores `anchor-cnt.choose`
    (family `step:cnt.choose`, the written anchor, givens 17 and 49). Its
    one trace is the single step s1 `cnt.choose` → 33, and no step reads
    its product. The record lists this commit with 10⁷ responses
    (`translation.json` `commits["anchor-cnt.choose"]`). `_route_bound`
    does not flag it, because nothing reads s1.
  - **Why the conclusion still holds today.** The item's verdict (note 69
    §4 rule 2) accepts only the trace's 33 there, while the check accepts
    every whole number ≥ 1. Item and production still disagree, so the
    commit is still not an instance of §5. But the reason is the trace
    restriction of note 69 §5 alone, not a later step reading the product.
  - **What changes once the production evaluator exists.** The anchor's
    route ends at s1, so every value the check accepts completes a route.
    The check ignores its inputs, so on every legal binding of the field
    every value of R_T is accepted. That is §2's range condition at a
    required context (the field has responses outside R_T, such as 0).
    So once note 69 §5's obstruction is lifted, the anchor is an instance
    of condition (a) for `cnt.choose`. §1's "either outcome … leaves no
    context accepting every value of R_T" then holds only for the worked
    routes, not for the type.
  - **What a fix would need to do.** It would restrict the sentence to
    the commits of worked solutions and state the anchor's case: an
    obstruction today by the trace restriction, and an instance of (a)
    after the evaluator. The type stays unselectable under rule 8 either
    way (e_declared 10⁻⁷, floored to 0).

## Handed on

None. Both findings are on the note's text. P2's anchor is already
refused with its type by grade 4's record decision, so no stage owes a
change.
