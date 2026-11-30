# Theory review 31 of note 98: ranking evidence where every in-range response is correct (round 17, reviewer W)

**Verdict: pass.** I found no defect against the declared question. Each
factual claim I could measure matches the stored record and the code at
`8da3344f`, and each step of §§2–5 follows from note 78 §7.2's three links
as the note reads them, with notes 91, 69 and 80 cited for what they say.
Two notes (N1, N2) follow. Neither changes a claim or the rule.

- **Reviewer:** thread "Review note 98 round 17 (reviewer W)", one of the
  two independent readers of round 17 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note 96,
  note 92 C2)"). The procedure followed is that decision, decision
  2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)", and
  note 97's GG (two generalist readers, no assigned focus).
- **Not read:** reviews 9–30 of note 98 and the other reader's review of
  this round. I read review 2 of note 99 only for the layout of a theory
  review record.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `8da3344f`, in full.
- **Declared question:** do the note's claims follow from its inputs, and
  does the text it cites (notably notes 78, 91, 69, 80 and 99) give the
  rule it proposes?
- **Method:**
  - I read note 78 §§5–7 (rules 4 and 5, §7.1, §7.2 and §6 item 2), note 91
    §§1–5, note 69 §§4–5, note 80's rule 6 text (§3.1), note 99 §§1–5, and
    note 15 §7.18 rules 8, 9 and 11 with their amendments.
  - I read decisions 2026-11-30 "Grade 4's record refuses a type with no
    feasible template and its families, and selects over the rest",
    "Evidence is taken over required commits; free commits are listed
    beside it" and "Note 91 adopted".
  - I read grade 4's `translation.json` at `8da3344f`: `results`,
    `candidates.types`, `types` and `conventions.laws`.
  - I read the code the note cites: `tools/record.py` (`_rows`,
    `_route_bound`, the refusal block), `productions.py` (`cnt.choose`,
    `fac.pick_side`), `tools/teacher.py` `choose_checked`, `tools/catalog.py`
    `OtherRectangle.solve` and `solve_all`, and `procedure/construct.py`
    `_feasible`.
  - I ran `record._route_bound(record.contexts())` and, over every check
    type with whole-number results, the largest count of values the check
    accepts at a bank commit (`translate.accepted_in`).

## Checked (holds)

- **§1's table.** It agrees with `candidates.types`:
  - Both card types: card-drop has e 0 and e_declared 0.5, and the number
    field has 0.888888 = 1 − 1/9, with R_T = [1, 9] and [0, 8].
  - `fac.pick_side`: the number board is ineligible ("e = 0 under rule 8's
    declared law") and the field has e 0 and e_declared 0.999999. R_T is
    {2, 3, 4} and the check accepts 2 to 9, so 1 − 8/10⁷ floors to
    0.999999.
  - `cnt.choose`: the field is the only template, with e 0 and e_declared
    0.999956. The check accepts every whole number ≥ 1, so the value
    recomputed from the check is 10⁻⁷.
  - These are the only eligible templates at 0 in the whole record. R_T has
    one value for exactly eleven types, as §1 says.
- **§1's routes.**
  - `OtherRectangle.solve` follows every `fac.pick_side` with
    `test.divides` or `divide`, both on K, and `solve_all` takes
    `dk = (big or valid)[0]`, one side per instance.
  - `choose_checked` keeps `inside` and always runs `compare(n)`. Its
    callers write `frac.cmp_like` and then `dec.write` on n.
  - So by the item's verdict (note 69 §4 rule 2, note 91 §2) no context of
    either type accepts every value of R_T.
- **The record decision and `record.py`.**
  - The decision makes every template ineligible for both types, which is
    the obstruction branch.
  - `_route_bound` returns both types, each with one witness commit
    (`MCAS-2024-28b` s5 and `MCAS-2024-12c` s4).
  - A refused type is left out of `occ_sel` and so out of the joint
    selection ("not ranked").
  - `translation.json` at `8da3344f` still has no `refused` key, as §1 and
    §4 say.
- **That no |R_T| ≥ 2 type meets the range condition.**
  - Over the bank, the only check types with whole-number results whose
    check accepts more than one value at a commit are `cnt.choose`
    (9,999,999) and `fac.pick_side` (8); `rel.arrays` accepts 1.
  - The item accepts a subset of what the check accepts, so no other type
    can meet the condition.
  - That covers templates that are ineligible for other reasons too.
    Condition (a) ranges over all of a type's templates, and the record's
    zero scan alone would not show those.
- **§2.**
  - The pick laws read as the note says: number-field and number-board
    bind `ports`, while card-drop and tile-to-cell bind `one`.
  - Cases (a) and (b) follow from the definition of W_h.
  - The freeness statements are necessary conditions ("only when", "only
    if"), so leaving out note 91 §2's second bullet (the route goes on)
    does not misstate it.
  - Freeness per template has a source: note 91 rule 4 counts legal
    bindings, which are per template (note 69 §4 rule 1). Decision "Evidence
    is taken over required commits" also says "no required commit under
    its template".
- **§3.**
  - The quotation of note 78 §7.2 is complete and exact.
  - The three links and their reading per type follow §7.2's "So".
  - The card types fail (i) and (ii), as stated.
- **§4.**
  - Each option's evaluation is correct against the links.
  - The claim that options 2, 3 and 4 coincide on grade 4 holds by the
    checks above, including the reason given for each option.
  - The A4 exit (the derivation decides) applies.
- **§5's rule.**
  - It matches option 4.
  - Rule 8's feasibility is unchanged. `construct._feasible` reads
    `e_declared`, so a switched `e` cannot change feasibility.
  - Reading (b) before any switch is stated, and with it the rule is
    determinate. After the switch the selection, note 80 rule 6 included,
    reads the switched e.
  - Note 80 §3.1's rule 6 does compare "ranking e".
- **§6.**
  - Card-drop is the card types' only drag, so every build that survives
    criteria 1–3 has e* = 0 by card-drop.
  - `record.py` writes the `e` that `check.joint_best` passes to
    `construct._score`.

## Notes (not findings)

**N1. §6 says the record stage "is where conditions (a) and (b) of §5 are
evaluated".**

- `record.py` does not evaluate them yet.
- Condition (a) needs the item's verdict on every legal binding, and note
  99 §2 records that the record and rank stages count responses only.
- The text reads as saying where the rule belongs, and §6's conclusion
  for grade 4 rests on §1's argument, not on a run. A tense such as "is
  where … are to be evaluated, once it counts bindings (note 99)" would
  say so plainly.

**N2. §1 and §4 cite different commits for the same absence.**

- §1 cites `translation.json` at `07e35cc1` and §4 cites it at `6e1f1c0d`
  for the same fact: there is no `refused` entry.
- It still holds at the reviewed `8da3344f`. One commit, cited in both
  places, would do.
