# 79. Where a column digit is committed, and what a mis-drop costs

**Status:** research (Claude, 2026-11-26); in progress. Governs: the template and layout for a step whose product the written method writes at a place (note 15 §7.18 rules 8, 10, 11); the slip term s of drag against entry. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only. Opened from note 78 §8
(review 5 U6) so that the two questions note 78 cannot settle have an
owner and are worked now.

**The questions.**

- **Q1 (fit to the written form).** A column method writes each digit of
  its answer at a place: the ones digit of a column sum under that
  column, a carry above the next one. Grade 4 commits those digits on a
  number board placed apart from the numbers, and the answer is then
  read off. Should the commit instead be made **at the place**?
- **Q2 (slips).** Rule 8's able law has s = 0, so a mis-drop costs
  nothing in the selection. What is s for a drag and for a typed digit,
  for 9- to 10-year-olds, and does it change drag against entry?

## 1. Measured on main, 2026-11-26

All by script on `content/grade4/procedure/` (bank traces,
`translation.json`):

- **The traces already place the digits.** `pv.split` writes each number
  "in the place-value chart, one digit per place" (result: the digits by
  place), and `pv.compose` reads the answer "off the chart". In between,
  the step reasons say where each product goes ("keep the 0 in the
  tens", "the 1 ten of 10 goes to the hundreds").
- **The place is computable from the stored inputs**, without reading
  the reasons. Follow a step's inputs back to `pv.split` components
  (`step:sX#k` is place k). A step whose inputs all come from one place
  has that place, and `pv.tens` (the carry) has the place one up. On
  the bank this gives a place to 53 of 54 `pv.ones`, 53 of 53 `pv.tens`,
  42 of 43 `pv.bring_down`, 58 of 63 `sub.lend` and 62 of 62
  `pv.add_ten` steps.
- **Which products are written digits is computable too.** The inputs of
  `pv.compose` are the digits read off the chart. On the bank they come
  from ten number-board types (`add.fact` 101 times, `pv.zero_out` 97,
  `pv.all_zero` 64, `div.qdigit` 61, `sub.fact` 60, `pv.ones` 53,
  `pv.bring_down` 39, `sub.self` 14, `pv.digit_up` 13, `pv.tens` 1) and
  `copy` (88, slot-fill). So 503 commits on the bank's traces put an
  answer digit on a board, not at its place.
- **The layout has no places.** All 108 families take the neutral rack
  (TRANSLATE.md §5): givens as cards in public order and "an empty,
  unlabelled place for each product". The chart the traces write into
  is not on the screen, except as the `pv.split` chart-field.

So the common-sense failure of note 78 §6 item 4 has a precise source.
The traces carry a place for every column digit, and both the layout
(rule 10) and the template (rule 11) ignore it.

## 2. What the texts fix

- **Rule 10** (note 15 §7.18): reserve empty places for products, and
  "carry the same object forward". Here the object the trace carries
  forward is the chart that `pv.split` wrote, and `pv.compose` reads it.
- **Decision 2026-11-24, interfaces never perform a step.** Where a
  digit's place is part of what the step does ("keep the 0 in the
  tens"), an interface that takes the value on a board and puts it in
  its column itself performs that part.
- **Rule 8**: entry is faithful when the assessed act is producing the
  written string. Grade 4 applies that to written forms only
  (TRANSLATE.md §2: numeral, chart, expanded form, …), and treats a
  column digit as a bare whole number.
- **`slot-fill`** (TRANSLATE.md §1) already exists: pick one value
  shown, drop it on the slot the step fills.

## 3. Working: a candidate rule for Q1

From §2, where a product has a computed place on a chart the trace
carries forward, the reserved place of rule 10 is that cell of the
chart. The commit is then made there, by one of:

- (a) **a drag into the place**: pick a value from a tray of the type's
  result set R_T (note 78 §7), drop it on the cell. That is `slot-fill`
  with the type-sized tray, one drag, ranking e = 1 − 1/|R_T|, the same
  as note 78's board;
- (b) **a field at the place**: one digit typed in the cell, as the
  chart-field does for `pv.split`.

Rule 11 ranks drags first, so (a) would be selected wherever it is
feasible. For a carry, the cell is the one above the next column. A
column sum such as 15 is not a digit of the chart. It is committed on
note 78's type-sized board, and its digits go to their places by
`pv.ones` and `pv.tens` as the trace already says.

What is not yet settled, and is the next work in this note:

1. **The layout change.** This is a "chart" layout for families whose
   traces `pv.split` and `pv.compose`, beside the rack. It needs rule
   10's tests (every filled place holds a given, nothing labelled that
   the player must infer) checked against a chart whose place labels are
   public. Whether place labels are givens or literal readers is the
   open point.
2. **Whether the place is part of the step.** If `pv.ones`' place is
   fixed by its inputs, then putting the digit there is a consequence,
   not a choice. Under rule 7(c) an interface that places it then shows
   nothing that the player did not commit. If it is part of the step
   (a learner can put the digit in the wrong column), the place must be
   a destination the player chooses. That decides whether the tray drop
   offers one cell or every cell of the row.
3. **The construction.** The place computation in §1 is a function on
   stored traces, so it belongs in `construct` (note 56). Which tool
   computes it and records it on the translation record is for the
   grade 4 thread (grade4-tools) and procedure-p, once 1 and 2 are
   settled here.

## 4. Working: Q2, slips

Slips matter for drag against entry, not for one board against another
(every board keeps 44 px cells, note 78 §8). There are two sources on
children's drag errors:

- Inkpen (2001), "Drag-and-drop versus point-and-click mouse interaction
  styles for children", *ACM Transactions on Computer-Human
  Interaction* 8(1): a comparison of the two styles with school-age
  children.
- Donker & Reitsma (2007), "Drag-and-drop errors in young children's use
  of the mouse", *Interacting with Computers* 19(2).

This note takes no number, and no direction, from either until they
are read. Their ages, devices, target sizes and error definitions must be
read off the papers before any value enters the durations box or s. That
reading is the next step. If they do not give a rate for 44 px targets
at ages 9 to 10, the residual is written as a research ask by
`procedure/ask.py` (docs/research-asks.md).

## 5. Status

In progress. §1 is measured. §3 gives a candidate rule and its two open
points, and §4 names the sources to read. Note 78 §8 points here.
