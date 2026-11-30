# Theory review 30 of note 98: ranking where every in-range response is correct (round 16, reviewer U)

**Verdict: fail (W1, W2; both minor).** The argument and the rule of §5
follow from note 78 §7.2 and rule 4, note 69 §4, note 91 §2 and note 80
rule 6 as cited, and every grade 4 value I recomputed matches the note.
Two claims about grade 4 do not follow from what the note itself says
its inputs are. §4 gives "refused" as the reason two types are not
ranked, on a record that ranks them and that §1 says has not been
written. §6 names the wrong stage as the place the rule is applied.
Neither changes the rule or its conclusion on grade 4.

- **Reviewer:** thread "Review note 98 round 16 (reviewer U)". I am one of
  the two independent readers of round 16 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note 96,
  note 92 C2)"). The procedure I followed is that decision, with decision
  2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)" and
  note 97's GG (a generalist checks everything).
- **Not read:** reviews 9 to 28 of note 98, and the other reader's review
  of this round. I saw the subject lines of reviews 21 to 28 in
  `git log` when I looked for the review format. Those lines also show
  inside the note's status line. I did not open the files. I read
  reviews 5 and 8 only to check a count and the format.
  The other reader pushed while I pushed this review, so this one is
  review 30, not 29. I saw only that review's commit subject, after this
  review was written and committed. The subject names the same §4 point
  as W1 below. I have not opened the file, and I changed nothing here
  except the number and this paragraph.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `6e1f1c0d`, in full.
- **Declared question:** do the note's claims follow from its inputs, and
  does the text it cites (notably notes 78, 91, 69, 80 and 99) give the
  rule it proposes?
- **Method:**
  - I read note 78 §§5–7 (rules 4 and 5, §6 item 2, §7.1, §7.2), note 69
    §§4–5, note 91 §§2 and 5, note 80's rule 6, note 15 §7.18 rule 11 with
    its amendments (i) to (vi), and note 99's status and sections.
  - I read decisions 2026-11-30 "Grade 4 ranks drag templates whose
    responses leave R_T in a rank stage after certify" and "Grade 4's
    record refuses a type with no feasible template and its families, and
    selects over the rest".
  - I read grade 4's `pipeline.json`, `translation.json` (at `53b6114d`,
    `07e35cc1` and `6e1f1c0d`), `tools/translate.py` (`_accepted`),
    `tools/record.py` (`_route_bound` and its use), `tools/teacher.py`
    (`choose_checked`) and `tools/catalog.py` (`OtherRectangle.solve`,
    `solve_all`).

## Checked (holds)

- **§1's table.** At `53b6114d`, the card types show card-drop at e 0
  (declared 0.5) and number-field at 0.888888. `fac.pick_side` shows the
  board ineligible and the field at 0 (declared 0.999999).
  `cnt.choose` shows only a field, at 0 (declared 0.999956). The
  recomputed values hold:
  - `fac.pick_side`: the check takes 2 to 9, so 1 − 8/10⁷.
  - `cnt.choose`: the check takes every whole number ≥ 1, so 10⁻⁷.
- **The table is complete.** These four are the only types at
  `53b6114d` with a ranking e of 0 on a template not marked ineligible.
  So every type at which a template could meet the range condition is
  among them. The item's verdict accepts a subset of what the check
  accepts, so it can only remove a zero. A zero with bindings counted is
  also a zero on the trace binding alone. Together these give §2's
  closing claim: on grade 4's record, no type with |R_T| ≥ 2 has a
  template meeting the range condition.
- **The R_T values the note uses.**
  - `card.largest_left` has R_T = {1, …, 9}, so the field's 1 − 1/9
    holds.
  - `fac.pick_side` has R_T = {2, 3, 4}, so §1's 1 − 1/3 holds.
  - Eleven types have |R_T| = 1, as §1 says.
- **The routes §1 cites.**
  - `OtherRectangle.solve_all` takes `dk = (big or valid)[0]`.
  - In `OtherRectangle.solve`, every `fac.pick_side` is followed by
    `test.divides` or `divide`, both of which read K.
  - `choose_checked` always runs `compare(n)`, and `cnt.decide_keep`
    reads the comparisons.
- **Pick laws (§2).** `conventions.laws` gives `binds: "ports"` for
  number-field and number-board, and `"one"` for card-drop and
  tile-to-cell.
- **Quotations.**
  - §3 quotes note 78 §7.2's exception paragraph word for word.
  - "no guesser who knows the question would pick" is note 78 §6
    item 2.
  - Note 80's rule 6 is the drag-against-drag dominance, and it compares
    ranking e. It is §7.18 rule 11's amendment (iv).
- **Free and required commits (§2).** Note 91 rule 4 makes a commit with
  more than one legal binding required. §2's "only when" names
  conditions that are necessary, and note 91 §2's "the route goes on"
  is a further one. Leaving that one out does not make the sentence
  false.
- **The rule against its derivation.** §3 splits §7.2 into three links.
  Its (i) is per template and context, its (ii) and (iii) per type.
  §5's (a) and (b) match those links, and the switch is per template, so
  §5 is option 4 as §4 states it.
  - A template of §2's case (b) is rule 8 infeasible either way, so it
    never decides (b).
  - A template whose every commit is free has no required commit. Its
    least e is null (decision 2026-11-30 "Evidence is taken over required
    commits"), so it is not at 0 and it breaks (b), as §3's
    board-beside-a-field example needs.
- **§6's tie.** Under the response-only count, rule 11 ranks drag count
  before e, and card-drop is the card types' only drag and is rule 8
  feasible (0.5). So every build that criterion 3 keeps has card-drop,
  and e* = 0. The number field's 0.888888 makes (b) fail for the card
  types under either count.

## Findings

**W1. §4 says `cnt.choose` and `fac.pick_side` are "refused" and "not
ranked at all" on grade 4's record. The record the note measures ranks
both, and §1 and §7 say the refusal is not yet written.** (minor)

- §4 ends: "on grade 4's record options 2, 3 and 4 coincide … and
  `cnt.choose` and `fac.pick_side`, refused, are not ranked at all".
- §1 defines the record as `translation.json` at `53b6114d`. There both
  types have a selectable number field at ranking e 0, and no other
  selectable template.
- `translation.json` is unchanged at `6e1f1c0d`, and it has no `refused`
  entry. §1 says so itself ("That record is not yet written … at
  07e35cc1"), and §7 says "not yet on main".
- On that record, option 3 (every selectable template's least ranking e
  is 0) does switch both types. So the stated reason does not give
  §4's "coincide".
- The conclusion still holds, but from §1's argument, not from the
  record.
  - By the item's verdict, either the field ranks above 0 (for
    `fac.pick_side`, 1 − 1/3), so (b) fails under option 3 too;
  - or item and production disagree, and `record.py`'s `_route_bound`
    (on main, decision "Grade 4's record refuses a type with no feasible
    template …") makes every template ineligible. Then no template is
    left to switch.
- §4 should give both branches, or say that the refusal is the record
  tool's and that the stored record predates it. §1's "Which of the two
  holds is the grade 4 thread's to measure" also reads as still open,
  although that decision has already taken the obstruction branch for
  both types.

**W2. §6 names the wrong stage as the place where the ranking e is
computed and the rule is applied.** (minor)

- §6 says: "The ranking e is computed by the subject's rank stage
  (grade 4: `content/grade4/procedure/tools/translate.py` and
  `tools/rank.py`)."
- In grade 4's `pipeline.json`, `translate.py` is the **types** stage,
  and the rank stage runs only `rank.py`.
- By decision "Grade 4 ranks drag templates whose responses leave R_T
  …", `rank.py` computes the least only for families whose responses
  leave R_T.
- The e that `construct.py` reads is written by the **record** stage
  (`tools/record.py`). That stage takes the rank stage's least, the
  certificates' least elsewhere, and the `_route_bound` ineligibility.
- §5's (b) needs every selectable template's least e for the type, and
  (a) needs the item's verdict. Both exist only in `record.py`, so that
  is where the rule is applied.
- The sentence should name the record stage (`tools/record.py`), with
  the rank stage as one of its inputs.

## Notes (not findings on the declared question)

- **N1. The status line.** It lists no round 13 (commit `07e35cc1` is
  headed "round 13"). It also still says "this revision answers them" of
  round 12's reviews, which is three revisions back. This is
  bookkeeping, outside the declared question.
- **N2. The order of §5 and rule 6.** §5 reads (b) with eligibility
  under rule 4's law, before any switch. It does not say whether rule 11's
  own rule 6 check, in the selection that follows the switch, reads the
  switched e. No instance exists on grade 4, since nothing switches
  (§4), so this is not a measured defect. A sentence would settle it if
  the rule is ever applied.
