# Theory review 10 of note 101: chart cells across an instance's methods (round 6, reader B)

**Verdict: fail (Z1; Z2 is minor).** Round 6 answers reviews 7 and 8:
- C″ dominates O1, and the note now runs it.
- Keys are an option dimension, decided per family where one keying
  dominates.
- No family is refused.
- `measure.py` reproduces every number.

But §7's argument that "note 80's own accounting counts destinations"
does not hold. Note 80 priced the board's detents because they are the
board's responses. It did not price the tray build's own drop
destination, the chart cell. Pricing that cell, as §7 now reads the model,
breaks note 80's pv.ones tie and so reverses the carry case that notes 80
and 81 adopted. Under the accounting those notes adopted, cells cost
nothing. Then O2′ and C″ tie, and Rule K's verdicts change in three
families. Separately, the open input for the mixed families is not only
the draw over Θ: in `mul_then_add` and `closest_left` the mixing is
between methods of one instance.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", one of the
  two independent readers of round 6 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", and note 97's GG.
- **Read:** reviews 1 to 8, as the brief asks. I read review 8 now for
  the first time.
- **Not read:** the other reader's round 6 review. A review 9 was on main
  when I took this number. I have not opened it, so this one is review 10.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  and [`measure.py`](../../theory/101-measurements/measure.py), both at
  `40c0b9c1`.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule?
- **Method:**
  - I read note 80 §3.1 and its rule 6 result for `pv.ones` and
    `pv.tens`, note 81 §§1, 3 and 4, note 78 §2, and note 37 Q3 as quoted.
  - I ran `measure.py`.
  - I wrote
    [`101-chart-cells-across-methods-review-10-check.py`](101-chart-cells-across-methods-review-10-check.py).
    It uses `measure.py`'s `family_eval` and `keyed`, and prints, for each
    family Rule K does not leave the same, each problem's copies under
    both keyings, which trace holds each copy that differs, and the
    targeted cells that differ.

## Checked (holds)

- **`measure.py` reproduces §§1, 3 and 7.**
  - Families with locate cells: 12 the same, 4 where instance keys
    dominate, and 4 mixed.
  - With copies only: instance keys dominate in 7 families, and
    `mul_then_add` is mixed.
  - Copies, today's keys against instance keys: `closest_left` 10 to 2,
    `estimate_total` 19 to 4, `rect_perimeter_units` 6 to 2,
    `mul_then_add` 5 and 5.
- **C″ dominates O1, with no open input**, and the note runs C″ (reviews
  7 Y1, Y2 and 8 I2 answered).
- **The 4 dominated families** (`angle_missing`, `equiv_test`,
  `larger_perimeter`, `sum_times`). In each problem, instance keys remove
  copies and change no targeted cell. So they dominate in every method of
  every problem, under either reading of the box.
- **The `refused` stopgap is gone**, and the 121 missing copies under the
  record's rows are handed to grade 4's trace review.

## Findings

**Z1. Note 80's accounting does not price the chart cell a drop lands
on. Reading it that way would reverse note 80's adopted `pv.ones` result.
Under the accounting adopted, O2′ and C″ tie, and Rule K gives instance
keys in 7 families, not 4.**

- §7: "Note 80 §3.1 counts a board commit's worst case as k + r items,
  where the r detents are where the dragged result is dropped. So the
  model it adopted prices the search for a drop destination … In its
  comparison a tray's destination cell was the same in both builds, so
  cells did not enter it."
- **The tray's destination cell was not the same in both builds.**
  - Note 80 §3.1: "The tray commit is to pick a tile and **drop it on the
    cell**. The board commit is to pick the column's result and **drop it
    on a detent of the type's board**."
  - In the board build, the product reaches the cell as the board's
    effect, with no drop on the cell (note 79 §2.1: "the sum appears in
    the column's working cell. That is the board's effect").
  - So only the tray build has a drop on a chart cell.
  - Note 80 counted the tray build as "(k − n_t + 1) + 10": carriers and
    tiles, the responses. It counted no cell. It named the locate term's
    two parts as "finding the carrier among the item's response carriers,
    and finding the value on it". The detents enter as the board's values
    (its responses), not as destinations.
- **If the model priced the cell, the adopted result reverses.**
  - For `pv.ones` in ten families, note 80 found "n_t + r = 11, a tie.
    Rule 6 needs a strict difference at every commit, so it does not
    fire". Note 81's rule 7 then put `pv.ones` on the tray, and rule 11
    amendments (iv) and (vi) record both.
  - Under §7's reading, the tray commit adds the cells it searches, at
    least the one answer cell in its (column, row) by §3's count. The
    board commit adds none. So the tray's worst case exceeds the board's
    at every `pv.ones` commit. Rule 6 would then make the tray infeasible
    for `pv.ones`, and the carry case notes 80 and 81 adopted would not
    stand.
  - So §7's reading is not the model note 80 adopted. It is a change to
    it, and it would amend an adopted result.
- **Under the adopted accounting** (cells unpriced, as
  `durations.json`'s missing entry and note 78 review 2 M4 also say):
  - O2′ and C″ tie on time. They have the same keys, so the same copies,
    and no term reads the cells. "O2′ is dominated by C″ under L" then
    has no L. What separates them, or which tie-break the note uses, has
    to be stated.
  - Rule K, with cells unpriced, is decided by copies alone. `measure.py`'s
    own copies-only verdict gives instance keys in 7 families:
    `closest_left`, `estimate_total` and `rect_perimeter_units` join the
    4. In every problem of those three, instance keys need no more copies
    (4 to 1, 6 to 1, 19 to 4, 6 to 2) and fewer somewhere. Only
    `mul_then_add` stays undecided.
  - So the reading decides both which cells run and the keys of three
    families. It is not a detail that "enters only through the sign of
    the slope".
- **For a pass, choose one:**
  - Keep the adopted accounting. State that the cells are not priced,
    redo Rule K and the O2′ against C″ comparison under it, and give what
    separates O2′ from C″, or the tie-break.
  - Or propose a destination term as a change to the durations model,
    with a source. Show what it does to note 80's `pv.ones` tie and note
    81's carry case, and route it to the owners those decisions name. It
    cannot be read into note 80's text as it stands.

**Z2 (minor). In two of the four mixed families, the mixing is between
methods of one instance, so the open input is not only "the family's
draw over Θ". Rule K, as worded, counts per instance, which does not
match what one play costs.**

- §7: "In the 4 mixed families, the total depends on how often each
  instance is drawn, which is the family's draw over Θ."
- **`mul_then_add`.** Its two copy differences are both in MCAS-2025-29a,
  one in each method. Trace 0 needs a copy under instance keys and not
  under trace keys, and trace 1 the reverse. The instance's total is 2
  under both, and no targeted cell differs.
  - Rule K's wording ("at every instance of Θ, instance keys need no
    more `copy` commits … and fewer at one of these somewhere") then
    gives a tie at this instance, so the family takes trace keys and is
    not open.
  - But a player plays one method, so the cost per play is mixed by the
    method followed. That is not a draw over Θ.
- **`closest_left`.** In each problem, targeted cells move both ways
  (for example 6 to 5 and 5 to 6 in one problem). So even at one instance
  the comparison depends on the method played, not only on which
  instance is drawn.
- **`estimate_total`** is mixed across instances. Its one-method problem
  draws 4 to 7 cells with no copy change, and MCAS-2024-40 saves 15
  copies. That is a draw over Θ, as the note says.
  `rect_perimeter_units` has one multi-method problem, with copies and
  cells in opposite directions.
- **For a pass:**
  - State Rule K per play: per instance and method, or per occurrence as
    `measure.py` compares.
  - Name the method mix as an input alongside the draw over Θ, for the
    families where it applies.
  - If Z1's accounting is adopted, only `mul_then_add` remains, and its
    input is the method mix alone.
