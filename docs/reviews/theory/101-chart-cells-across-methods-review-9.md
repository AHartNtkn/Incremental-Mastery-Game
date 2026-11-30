# Theory review 9 of note 101: chart cells across an instance's methods (round 6, reader A)

**Verdict: fail (K1; K2 is minor).** Much of round 6 follows:
- C″ dominates O1.
- C″ is at least as good as O2′ under either reading of the box.
- `measure.py` reproduces the per-family table (12, 4, 3 and 1).
- Rule K's comparison compares like with like.

But the argument that settles which reading holds misstates note 80 §3.1.
Note 80's accounting counts the responses a player searches, carriers and
the values on them. It does not count a drop's destination cell, and the
cell is not "the same in both builds": the board build has no drop on a
cell at all. So the cited text does not give the destination reading. Three
of Rule K's verdicts turn on that reading: `closest_left`, `estimate_total`
and `rect_perimeter_units`. Instance keys dominate in all three on copies
alone, and are mixed only once cells are priced.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 6 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Not read:** the other reader's review of round 6. There was none on
  main when I pulled to take a number. I read reviews 1 to 8. Reviews 1,
  4, 5 and 8 are mine. For review 7, I read its findings' headings.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `40c0b9c1`, with
  [`101-measurements/measure.py`](../../theory/101-measurements/measure.py).
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule (Rule C″ with Rule K; the destination
  reading of the box)?
- **Method:**
  - I read note 80 §3.1 in full, note 78 §2 (L) and §4, note 79 §2.1 (the
    board's effect), note 37 Q3, research-asks.md A1, A2 and A4, and
    `durations.json`.
  - I ran `measure.py` at `40c0b9c1` and read round 6's additions
    (`keyed`, `family_eval`, `cmp`).

## Checked (holds)

- **The per-family table.** Of the 20 families with an instance of more
  than one method: 12 same, 4 where instance keys dominate (`angle_missing`,
  `equiv_test`, `larger_perimeter`, `sum_times`), 3 mixed with locate cells
  and dominated by instance keys on copies only, and 1 (`mul_then_add`)
  mixed on copies. Copies are 10 to 2, 19 to 4, 6 to 2 and 5 to 5. These
  agree with review 8's per-family counts.
- **The comparison is like with like.**
  - `family_eval` computes rows from the bank under each keying, gives
    both C″'s least colouring, and compares occurrence by occurrence over
    every problem of the family.
  - That includes single-method problems, whose rows can change with the
    family's keys.
  - So Rule K's "at every instance" is tested where it can be.
- **C″ against O1, and against O2′.** As §7 states. C″ changes no cell of
  a problem O1 builds. Its count is at most O2′'s in every (column, row).
- **The 4 dominated families, and `mul_then_add`.** Instance keys need
  fewer or equal copies at every occurrence, and no more cells at any
  targeted commit. That holds on either reading of the box, so those 4
  are decided whichever reading holds. `mul_then_add` is open on either
  reading.
- **What runs, outside K1.** It is chosen from the undominated set, as
  note 37 Q3 asks, and keeps trace keys where the options are
  incomparable. No family is refused.

## Findings on the question

**K1. Note 80 §3.1 does not count drop destinations, so §7's argument for
the destination reading fails. Three of Rule K's verdicts depend on it.**

- §7 says that note 80 §3.1 "counts a board commit's worst case as k + r
  items, where the r detents are where the dragged result is dropped. So
  the model it adopted prices the search for a drop destination … In its
  comparison a tray's destination cell was the same in both builds, so
  cells did not enter it."
- **What note 80 §3.1 counts.** "What remains is the locate term. It has
  two parts: finding the carrier among the item's response carriers, and
  finding the value on it." The worst cases are k + r for the board and
  (k − n_t + 1) + 10 for the tray. Each count is response carriers plus
  the values on one carrier.
  - The board's r detents are its responses. That the dragged result is
    dropped on one is how a board takes a response.
  - The tray's 10 tiles are its responses too, though a tile is picked,
    not dropped onto.
  - The tray commit's drop on the cell ("pick a tile and drop it on the
    cell") adds no item to the tray's count.
- **The cell is not "the same in both builds".** In the board build the
  product appears in the working cell as the board's effect (note 79
  §2.1: "That is the board's effect, not a step"). No drop lands on a
  cell. Only the tray build drops on one.
  - If note 80's accounting counted drop destinations, the tray's worst
    case would include the cells searched. It does not.
  - So the adopted accounting prices searching among responses, as review
    5 H1 read it. It is not evidence that L prices chart cells.
- **What would carry the reading.** Note 78 §2 does name L as "the time to
  locate the destination". `durations.json` and note 78 review 2 M4 say the
  box has no sourced term for that, and note 80's arithmetic omits it for
  the cell drop. These texts conflict.
  - CLAUDE.md's "How to settle an open question", step 2, asks that such a
    conflict be settled from the results and recorded where it lives.
  - If L is read to price chart cells, note 80 §3.1's tray count is missing
    a term and needs a banner. Adding it raises only the tray's count, so
    note 80's verdict, boards for `pv.tens` and `pv.ones`, would stand.
    Its arithmetic would not.
- **What turns on it.** `closest_left`, `estimate_total` and
  `rect_perimeter_units` are "mixed" only with locate cells. On copies
  alone, the declared box's priced term, instance keys dominate at every
  occurrence (measure.py: "copies only: O5 dominates"; copies 10 to 2, 19
  to 4, 6 to 2).
  - So under the reading the cited text supports, Rule K gives these three
    instance keys.
  - Under the reading §7 adopts, they keep trace keys as open.
  - Two of them hold refused problems (`closest_left` ×2, `estimate_total`).
  - O2′ against C″ does not turn on it (C″ is at least as good either way).
- **For a pass:** either settle the conflict between note 78 §2's L and
  note 80 §3.1's accounting (with `durations.json`) from a stated ground,
  record it on note 80 §3.1, and apply Rule K under the reading that
  results; or state Rule K's verdict for these three families under each
  reading and treat the reading as the open input. Drop "the same in both
  builds" and "note 80's own accounting counts destinations".

**K2 (minor). §3 still states what §7 now decides otherwise.**

- §3 says: "Even with a destination term, C″ against O5 is not determined
  without that term's form and a price for the `copy` commits O5 adds". It
  also gives the round 3 totals (C″ fewer at 28 commits, more at 16).
- §7 now decides keys per family using only the slope's sign and
  copies priced as drags. It finds 4 families decided and 4 mixed.
- §3 also still calls the cell argument "the conditional argument above".
- Two live statements disagree (CLAUDE.md: "Never leave two live
  versions"), as review 7 Y3 found for round 4.
- **For a pass:** bring §3's O5 paragraph and the "conditional" wording
  into line with §7, or point them to §7.
