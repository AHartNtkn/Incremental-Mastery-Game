# Theory review 25 of note 98: ranking evidence where every in-range response is correct (round 14, reviewer R)

**Verdict: pass.** Every claim I checked follows from its inputs, and
the cited texts (notes 78, 91, 69, 99, note 15 §7.18 rule 11, the record
decision) say what the note says they say. §5's rule is the note's own
step, derived from note 78 §7.2's three links, and the note says so
(§3). One wording point (N1) is recorded below. It changes no claim's
truth on any reading the note supports and no conclusion, so it is not a
defect and does not fail the round.

- **Reviewer:** thread "Review note 98 round 14 (reviewer R)", one of
  the two independent readers of this round (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean" (the whole artefact is re-read), and note 97's GG (two
  generalists, each checking everything).
- **Not read:** reviews 9 to 24 of note 98 and the other reader's review
  of this round. I saw only commit subjects in `git log` (including
  review 24's subject line) and the note's own diff from `07e35cc` to
  `427d728c`, which I read to see what the revision changed.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `427d728c`, in full.
- **Declared question:** do the note's claims follow from its inputs,
  and does the text it cites (notably notes 78, 91, 69, 99) give the rule
  it proposes?

## Method

- Read note 78 §§5–8 (rules 1–5, §6 item 2, §7.1, §7.2, §7.3), note 91
  in full, note 69 §§3–6, note 99 in full, and note 15 §7.18 rule 11 with
  its note 78 amendment, all at `427d728c`.
- Checked the quotation in §3 against note 78 §7.2 word for word: it is
  the whole paragraph, including its last sentence.
- Recomputed §1's table from grade 4's record at `53b6114d`
  (`candidates.types`, `results`, `conventions.laws`):
  - `card.largest_left`: R_T = {1..9}; card-drop e 0, declared 0.5;
    number-field 0.888888 = 1 − 1/9. `card.smallest_left`: R_T = {0..8},
    same values.
  - `fac.pick_side`: R_T = {2, 3, 4}; number-field e 0, declared
    0.999999 (= 1 − 8/10⁷ floored); the board is ineligible ("e = 0
    under rule 8's declared law").
  - `cnt.choose`: number-field e 0, declared 0.999956.
  - Laws: number-field and number-board `binds: ports`, card-drop and
    tile-to-cell `binds: one`, as §2 says.
- Checked that the table is complete: over every type in the record,
  the eligible templates with ranking e ≤ 0 are exactly these four
  types'. No type has every template ineligible. So, with §1's bound
  (the item's verdict accepts a subset of what the check accepts, so a
  template meeting the range condition at h shows e 0 at h on the
  check-based record), no other type with |R_T| ≥ 2 can have a template
  meeting the range condition. That carries §2's last sentence, §4's
  "options 2, 3 and 4 coincide" and §6's "changes nothing".
- Checked the code §1 cites at `427d728c`: `tools/translate.py`
  `_accepted` counts the values a check type's check takes;
  `catalog.py` `OtherRectangle.solve_all` has
  `dk = (big or valid)[0] if valid else None`; `tools/teacher.py`
  `choose_checked` keeps one `inside` number, `compare(n)` writes the
  comparisons (`frac.cmp_like` in the fraction families) and
  `cnt.decide_keep` reads `rels`, not n; `dec.write` reads n.
- Checked the record decision (decisions.md, 2026-11-30 "Grade 4's
  record refuses a type with no feasible template and its families, and
  selects over the rest") against §1's report of it, and that
  `translation.json` at `07e35cc1` (and at `427d728c`) has no `refused`
  entry.
- Followed the logic of §§2–5:
  - e_h = 0 exactly when every act of W_h is accepted, given rule 8's
    able law (note 78 §6 item 3) and note 69 §4 rule 4's counting of
    bindings.
  - The range condition (one definition, on the item over T's legal
    bindings) implies T's e_h = 0; card-drop's zero is not one, as §2
    says, on any reading of its pick law, since the item accepts one
    value there.
  - Freeness per commit over Θ with one binding matches note 91 §2 and
    its rules 4 and 5; case (b)'s refusal under rule 8 holds where the
    commit is required, as the bullet's first clause says.
  - §3's mapping of §7.2's links to conditions (a) and (b) and §4's
    evaluation are consistent with §5's text, and options 2 and 3 each
    switch a template where one link fails.
  - Rule 11's fourth criterion and its order (drag count before e) are as
    §6 and §7 state.
- Checked what is handed on: note 99's §4 step 1 has grade 4's rank
  stage count bindings for every type, which covers the card types'
  count that §6 now leaves to it; note 99 §3 records the three bank
  contexts. §6 and §7 make the e* = 0 pin conditional on the
  response-only record and claim nothing about the count with bindings.

## Notes (not defects)

- **N1 (wording, §4 last paragraph).** "None with |R_T| ≥ 2 has every
  selectable template at 0 once `cnt.choose` and `fac.pick_side` are
  read by the item's verdict." In the branch §1 reports as measured and
  the record decision implements, both types have no selectable template
  (rule 7(d)), so "every selectable template at 0" holds there only
  vacuously, and only if read without existential import. Either way
  the conclusion stands: condition (a) fails for both, and a type with
  no feasible template is refused and never ranked, so options 2, 3 and
  4 coincide. If the author wants the sentence exact on both branches,
  "none … has a selectable template set all at 0" or a clause naming
  the refused branch would do; nothing rests on it.
