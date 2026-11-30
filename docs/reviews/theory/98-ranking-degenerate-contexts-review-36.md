# Theory review 36 of note 98: ranking evidence where every in-range response is correct (round 19, reviewer 2)

**Verdict: pass.** I found no defect on the declared question. Each claim
I checked follows from its inputs, and the cited texts give the rule
where the note says they do. Where the rule goes past note 78 §7.2, the
note says so itself. I record two notes, N1 and N2. Neither is a
finding, and neither counts toward the verdict.

- **Reviewer:** thread "Review note 98 round 19 (reviewer 2)", one of
  the two independent readers of round 19 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note
  96, note 92 C2)"). I followed that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)", note 97's GG
  (two generalist readers), decision 2026-11-26 "A review answers its
  declared question; other findings are handed on to their stage", and
  decision 2026-11-26 "Review findings are measured defects, and
  behaviour-preserving changes need no review round".
- **Not read:** reviews 9 to 34 of this note, and the other reader's
  review of this round. I saw only the subject lines of the last three
  commits in `git log` (7efd618f, 25bab648, 813e30cb), and the diff of
  the note between 7efd618f and 813e30cb.
  When I came to push, the other reader's review had just been pushed as
  review 35 (`aa7b5a24`), so this one is review 36. I saw only that
  commit's subject line, after this review was written and committed,
  and I have not opened the file.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `813e30cb`, read in full.
- **Declared question:** do the note's claims follow from its inputs,
  and does the text it cites (notes 78, 91, 69, 80, 99, rule 11) give
  the rule it proposes?

## Method

- **Cited texts.** I read these at `813e30cb`:
  - note 78 §5, §7.1, §7.2 and the proposed rules 4 and 5;
  - note 15 §7.18 rules 8, 9 and 11, with the amendments by notes 78,
    80, 81, 86 and 91;
  - note 91 in full;
  - note 69 §§4 and 5;
  - note 99 §§2 to 4;
  - note 96 and the decisions named above.
- **The construction.** I read `procedure/construct.py`: `joint_best`,
  `_score`, `_feasible` and `_least_carriers`.
- **Grade 4 data at `813e30cb`.** I read `productions.py` (the
  `cnt.choose` and `fac.pick_side` entries and their `PORTS`), and these
  tools:
  - `tools/teacher.py`, `choose_checked`;
  - `tools/catalog.py`, `OtherRectangle.solve` and `solve_all`;
  - `tools/translate.py`, `_accepted`;
  - `tools/record.py` at `2927084`, `_route_bound`.

  I also read `bank/anchor-cnt.choose.json`, the certificates' `results`,
  and `translation.json`.
- **Recomputed, not read off the note.**
  - R_T: `card.largest_left` {1..9}, `card.smallest_left` {0..8},
    `fac.pick_side` {2, 3, 4}, `cnt.choose` 138 values.
  - The four types' candidate rows. They are identical at `53b6114d` and
    `8da3344f`, and `effa5120` is the only commit between `53b6114d` and
    `813e30cb` that touches `translation.json`. This confirms §4's
    history sentence.
  - No `refused` key in `translation.json` at `8da3344f` or at
    `813e30cb`. This confirms §1.
  - Every candidate on the record with ranking e ≤ 0. Among types with
    |R_T| ≥ 2, the only eligible ones at 0 are the two card types'
    card-drop, `cnt.choose`'s field and `fac.pick_side`'s field. Every
    other e = 0 row is marked ineligible, with e as a placeholder. So
    §1's table covers every type that can bear on the rule.
  - Whether a later step reads each bank commit's product. `fac.pick_side`
    is read at 6 of 6 commits. `cnt.choose` is read at 3 of 4. The fourth
    is the written anchor, whose s1 nothing reads, as §1 says.
  - No layout on the record has a non-empty `requires`, and no record
    lists any `free_commits`.

## Findings on the question

None.

## Checked (holds)

- **§1, `fac.pick_side`.**
  - The check accepts 2 to 9 at every input (`productions.py`
    `accepted_runs [[2, 9]]`), so rule 8's declared e is 1 − 8/10⁷.
  - The stored divide route takes the single side
    `dk = (big or valid)[0]`, and every `pick_side` in `solve` is
    followed by `test.divides` or `divide` on K.
  - With R_T = {2, 3, 4}, the field ranks 1 − 1/3 under the item's
    verdict.
- **§1, the item's verdict and the check.** The item's verdict accepts a
  subset of what the check accepts, because stored steps are
  step-checked. So reading by the verdict can only remove zeros. The
  "bounds from above" sentence follows.
- **§1, the `cnt.choose` anchor (the text new in this round).**
  - The anchor's only step is s1 = 33, on `given:in0`, `given:in1` (17
    and 49).
  - The port is the variadic `number*`, and number-field's law binds
    ports (`conventions.laws`). So more than one binding is legal.
  - Under note 69 §4 rule 2, only the stored binding and 33 are correct.
  - So the anchor fails the range condition both on its value and on its
    bindings, and the note does not rest on the unwritten refusal.
- **§1, `record.py` at `2927084`.** `_route_bound` refuses a check type
  that accepts more than one value at a commit whose product a later
  step of the same worked solution reads. That is the rule the note
  quotes, and the bank count above shows that both types have such a
  commit.
- **§2, freeness.** Making freeness relative to a template, with one
  binding required, follows note 91 §2 ("the item as compiled") and its
  rules 4 and 5. Case (b), a board whose detents are R_T, is 0 under
  either law and refused by rule 8 unless it is free. This follows from
  note 78 rule 5 and §7.18 rule 8 as amended.
- **§3, the three links.** The links are read from note 78 §7.2's text,
  which the note quotes in full. Rule 11 ranks drag count before e
  (`_score`: `aux, −drags, fields, −min e, …`). In its independent
  branch, `joint_best` keeps a type's drag candidates when one is
  feasible, and takes e* as the least over types of the best e in the
  type's mode. So "(ii) and (iii) hold exactly when every selectable
  template has least ranking e 0" is what the code computes, where that
  branch applies (N1).
- **§4, the options.** Options 2 and 3 each switch where one link fails,
  and the note shows a case for each. Option 4 needs (a) and (b)
  together. I tried a case where (a) is met only by a template that is
  not selectable, while a selectable template is at 0 through its own
  foils. Option 4 then switches a template that no build can take, so
  the selection is unchanged. I tried a second case where an ineligible
  drag meets (a). Option 4 switches it, and the selection then reads the
  switched e (§5). This is §7.2's intended effect, since the type stops
  pinning the minimum.
- **§5, eligibility.** The note's eligibility is note 80 rule 6, amendment
  (iv) to §7.18 rule 11. Note 78's rule 4 counts responses in R_T, and
  the note reads it over acts (binding and response) by note 69 §4
  rule 4. That reading is stated, not silent.
- **§6.** The criterion is fourth in rule 11's order: aux, drags, fields,
  then e. The record stage (`record.py`) writes the e that `construct.py`
  reads, and note 99 §2 states that bindings are not yet counted.

## Notes (not findings)

- **N1. "Selectable" assumes rule 11's first criterion does not tie a
  type's template.** §3 and §5 define the selectable templates as "with
  a feasible drag template, its drag templates", and §3 cites
  `construct.joint_best` for it. That holds in `joint_best`'s
  independent branch (`construct.py:626`), which runs when no layout
  `requires` a template. Rule 11 ranks "fewest additional families for
  declared auxiliary obligations" before drag count. Where a layout with
  fewer auxiliary families requires a type's entry template,
  `brute_best` can take that entry template although a drag is
  feasible. Then (b), read on the drags alone, could hold while the
  selected build does not pin, which is a switch where link (iii) fails.

  No tool produces such a layout. Grade 4's `record.py` writes
  `"requires": {}` and `auxiliary_families: 0` on every layout, and
  Book I's `translate.py` passes one layout with neither. So under
  decision 2026-11-26 "Review findings are measured defects" this is a
  residual, not a finding. The author may want to scope the definition
  ("rule 11's criteria before e, which on every record today reduce to
  drags first") so that it cannot be misread when a subject first
  declares auxiliary obligations.
- **N2. The table's "board ineligible" for `fac.pick_side` is the
  check's verdict.** The board's detents are R_T = {2, 3, 4}. By the
  item's verdict only one detent is accepted, so the board's declared e
  would be about 2/3, and it would be a feasible drag ahead of the field.
  §1's branch names the field ("the field then ranks 1 − 1/3"). The
  conclusion does not change: no context accepts every value of R_T, so
  the type is not an instance of the exception under any of its
  templates, and the record refuses it.

## Handed on

None.
