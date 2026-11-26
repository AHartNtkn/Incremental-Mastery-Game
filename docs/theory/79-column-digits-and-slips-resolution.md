# 79. Where a column digit is committed, and what a mis-drop costs

**Status:** research (Claude, 2026-11-26); revised after [review 1](../reviews/theory/79-column-digits-and-slips-review-1.md) (W1–W5) and [review 2](../reviews/theory/79-column-digits-and-slips-review-2.md) (X1–X3) and [review 3](../reviews/theory/79-column-digits-and-slips-review-3.md) (Y1–Y2). The results in §§2–5 await re-review. Governs: the template and layout for a step whose product the written method writes at a place (note 15 §7.18 rules 8, 10, 11); the slip term s of drag against entry. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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

## 2. Result: the digit is committed at its place (rule 10; review 1 W1)

Rule 10 (note 15 §7.18) requires the initial layout to reserve empty
places for products, to "carry the same object forward", and to keep
given relations "where a method uses them". In these families the method
writes each number into a chart (`pv.split`), puts digits at places, and
reads the answer "off the chart" (`pv.compose`). The chart's places are
therefore a relation the method uses, and the chart is the object it
carries forward. A neutral rack with "an empty, unlabelled place for
each product" drops both.

So, for a step whose product has a computed place (§1), the reserved
place of that product is that cell of the chart, and the product ends
up there. This is **required by rule 10**, not a candidate. Rule 10
fixes where the product goes. The gesture that commits it is rule 11's
choice among feasible templates, below.

**Finding against grade 4.** Its selected layout, the neutral rack for
all 108 families (TRANSLATE.md §5), fails rule 10 for every family whose
traces use `pv.split` and `pv.compose`. This is a finding for the grade
4 translation review and for grade4-tools, which builds the layout
candidates. A chart layout has to be added to the menu for those
families.

**The chart's cells.** Each product with a computed place gets one cell
in its column. A product that `pv.compose` reads goes in the answer row.
Any other product goes in a row above, stacked in trace order when one
column holds more than one, for example a sum and then the sum with its
carry. The rows are part of the declared chart, and stacked cells open
in trace order. So which product a cell holds is fixed by the family's
structure and is public. The player never infers it.

### 2.1 A new carrier and template: the digit tray (review 3 Y1)

`slot-fill`, as declared, picks "one value shown", a value already on
the canvas. A tray of value tiles is a new carrier, so rule 6 requires it
to be declared before candidates are compared:

- **Carrier: tray tile.** A tile showing one whole number. An item has
  **one tray**. Its tiles are the union of R_T (note 78 §7.1) over the
  types in the family that take this template. The tiles are laid out at
  note 78 rule 5's place-value positions. The tray is fixed per family,
  never chosen per instance.
- **Template: tile-to-cell.** Pick one tile and drop it on an empty chart
  cell, with snap at release. The effect is that the cell holds the
  tile's value. The tile stays in the tray, so a value can be used again.

**Rule 7(a)–(b).** The destination cell is the reserved place of exactly
one product occurrence, so it names the step and its inputs. The tile is
the response. Two drops with the same (cell, tile) decode to the same
step and response, which is 7(a). At a cell, the alternatives are the
tray's tiles. The correct one is the production's `run` on that
occurrence's inputs, and a wrong tile sets the wrong product it shows,
which is 7(b). With one tray there is no choice of tray, so the screen
poses no decision the trace lacks.

This covers `pv.ones` and `pv.tens`, whose input is a sum in the column
above. The 5 of 15 goes to the answer cell and the 1 to the next
column's carry cell. The cell, not the pick, tells the two steps apart.
A pick-decoded template cannot do that: dropping the 15 on "1" decodes
to `pv.ones` and `pv.tens` alike when the sum is 11.

**Where tile-to-cell is not feasible.** The template decodes only from a
public cell. A rack place is unlabelled (rule 10 forbids labelling a role
the player must infer), so it cannot name its product, and tile-to-cell
is infeasible at any rack occurrence. Under rule 7(d), a type takes it
only if **every** occurrence of the type has a chart cell. Measured on
the bank by the §1 computation:

| Type | Occurrences with a chart cell | Template |
|---|---|---|
| `pv.tens` | 53 of 53 | tile-to-cell |
| `pv.zero_out` | 97 of 97 | tile-to-cell |
| `pv.all_zero` | 80 of 80 | tile-to-cell |
| `pv.add_ten` | 62 of 62 | tile-to-cell |
| `pv.digit_up` | 14 of 14 | tile-to-cell |
| `pv.ones` | 53 of 54. The other is its written anchor `step:pv.ones` | tile-to-cell, if the anchor takes a one-column chart (below) |
| `pv.bring_down` | 42 of 43. One long-division occurrence takes inputs from two numbers | open until the long-division layout gives that product a cell |
| `add.fact`, `sub.fact`, `div.qdigit`, `sub.self`, `sub.lend` | have rack occurrences (`add.fact` 112, `sub.fact` 80, `div.qdigit` 83, `sub.self` 53, `sub.lend` 5) | note 78's type-sized board, every occurrence |

A written anchor `step:<production>` isolates one step of a chart trace,
so its layout is that trace's chart cut to the step's column. That gives
`pv.ones`' anchor a cell.

**The board types still put their product in its cell.** For `add.fact`
in a column, the player drags the column's two digits onto the sum on
`add.fact`'s board. The sum then appears in its cell, the answer cell
when it is below 10 (101 commits on the bank) and the working cell
otherwise. This is the board's effect, not a step. §4 shows the place is
a consequence of the step, so placing the product performs nothing the
player must commit. The pick decodes `add.fact` uniquely, since no other
production in these families takes two column digits.

**Evidence of the shared tray.** Under note 78 rule 4, the ranking
blind law is uniform over the template's responses in the type's R_T.
Tray tiles outside R_T are not functional foils, so a type's ranking e
on the shared tray is 1 − 1/|R_T|, the same as on a tray of its own.
Feasibility under rule 8's declared law is uniform over all the tray's
tiles: 1 − 1/10 = 0.9 on a 0–9 tray (addition families) and 1 − 1/20 =
0.95 on a 0–19 tray (subtraction families, where `pv.add_ten` gives 10
to 19). The one-result types `pv.all_zero` and `pv.zero_out` are ranked
under the declared law (note 78 rule 4), and on the shared tray they are
feasible, unlike a one-detent board.

**The common-sense look, 47 + 38.** The screen holds the chart, one
digit tray 0–9 and `add.fact`'s board 2–19. In the ones column the child
drags 7 and 8 onto 15, and 15 appears above the column. They drag 5 from
the tray to the ones answer cell and 1 to the tens carry cell. In the
tens column, 4 and 3 onto 7, then 7 and the carried 1 onto 8, and 8
appears in the tens answer cell. That makes two objects, not one per
type. The board stays only because `add.fact` has rack occurrences. If
the trace review finds that 15 is not a written product (§4), `add.fact`
leaves the column and the screen keeps one tray.

## 3. Result: the place labels are part of a declared template (W2)

The chart-field that `pv.split` already uses shows a chart with labelled
places. Its place structure is part of a declared field template (rule
6; rule 7(c): every shown thing has a declared origin), not a given and
not a reader. The place labels carry no value that any step computes, so
they are not readers in note 43 Q1's sense. Rule 10's test ("nothing
labelled that the player must infer") is not in play, because the player
does not infer a digit's place (§4). The chart layout of §2 uses the same
declared chart.

## 4. Result: the place is a consequence of the step (W3)

§7.16 makes the trace decide what the interface poses, and §7.15 item 6
says "choosing where to apply an operation is a separate step". The
traces have no placement step, and §1 shows the place is a function of
the step's inputs. So the place follows from the step, and the drop
target is the one computed cell.

If a careful teacher holds that placing the digit is work a learner can
get wrong (misaligned columns are a known error), the remedy is a
trace-review finding that adds a placement step to the traces. The cell
then becomes the player's choice under the same rules. That decision
belongs to the trace review, not to the interface or to this note.

**Whether 15 is written at all (W5).** By hand, a child writes 5 and
carries 1 without writing 15 anywhere. The trace commits 15 because
`add.fact` is a step, and every step is committed (§7.17 item 4).
Whether `add.fact`'s result is a written or a mental product in a column
method is a question for the grade 4 trace review. §2 fixes the template
`add.fact` takes in either case. The trace review decides only whether a
commit of 15 stays on the trace.

## 5. Slips: what they can change, per template (W4; review 2 X1, X2)

Rule 11 ranks "most types assigned a drag" before evidence. So a slip
rate s can change the choice between drag and entry only by making a
drag infeasible under rule 8, which needs e ≤ 0, that is s ≥ 1 − g.
Every tray and board here has g at most 1/2 (two values), so s would have
to reach 1/2.

**What the source measures.** Inkpen, Booth & Klawe (UBC TR-96-20; the
study reported in Inkpen 2001, *ACM TOCHI* 8(1)) tested 68 children aged
9 to 13 on source and target boxes of 32 or 64 px. It counts two kinds of
error, and **neither is a wrong response committed**:

- a **pickup error** misses the source, and the child tries again;
- a **drop error** misses the target into empty space, and the trial
  continues until a drop succeeds.

The paper's overall "approximately 15% of the trials" lumps both kinds
and both styles, so it is not a slip rate. For drag, the drop errors
average 4.25 per child for girls and 3.73 for boys. Over 64 trials per
style, which the paper implies but does not state as the unit, that is
about 6.6% and 5.8% of trials.

**A bound at 44 px.** It follows from two premises:

1. Errors do not rise as the target grows. Hourcade, Bederson, Druin &
   Guimbretière (2004), "Differences in pointing task performance
   between preschool children and adults using mice", *ACM TOCHI*
   11(4), studied preschool children and adults, so it supports this
   qualitative premise only, not any rate for ages 9 to 10.
2. The two target sizes had equal trials, as the design gives.

Then the rate at 32 px is at most twice the pooled rate. So the drag
drop-error rate at any size at least as large as 32 px is at most about
13% (twice 6.6%, girls). This holds only if 44 CSS px is physically at
least as large as Inkpen's 32 px. Neither source gives the physical
size, so **that premise is open**.

**Which error is s depends on the template.**

- **Number board** (note 78): a missed drop lands on a neighbouring
  detent and commits a wrong number. Drop errors map to s, so s is at
  most about 13% under the bound.
- **Tile-to-cell** (§2.1): a missed drop lands on nothing and is
  retried, so s from drops is about 0. The slip that commits a wrong
  value is a mis-pick of a neighbouring tile, which is Inkpen's pickup
  error. Pooled over both sizes it is about 14 to 17% per trial, on the
  same unit assumption. By the same two premises, the rate at 44 px is at
  most twice the pooled rate, **about 34%** (girls). That is the figure
  a reported e would use. It holds unless the template lets the player
  see the picked tile and put it back before dropping. TRANSLATE.md §1
  should declare which, and if it allows put-back, s from picks is about
  0 as well.
- **Field**: s is the typing-slip rate, which this source does not
  measure.

Each of these, 34% included, is below 1/2. So **under the current rules no sourced
slip rate changes which template is selected.** s changes only the e
reported for each commit and the time cost of retries in the durations
box. Donker & Reitsma (2007, *Interacting with Computers* 19(2)) studied
Kindergarten 2 and Grade 1 children, so their figures do not fit.

Whether rule 11 *should* weigh slips, putting drag first even where it
errs more, is a question about rule 11's order. Note 78 §6 item 3 names
it, and nothing here changes it.

## 6. What stays open

- **The physical-size premise of §5's bound** (is 44 CSS px on the
  game's displays at least Inkpen's 32 px?). This premise is needed only
  for the reported e and the retry time. If no source settles it, it
  becomes a research ask built by `procedure/ask.py`.
- **Whether tile-to-cell lets the player put a picked tile back** before
  dropping. TRANSLATE.md §1 declares it, and it decides which s applies
  (§5).
- **`pv.bring_down` in long division.** One bank occurrence takes its
  inputs from two numbers, so §1 gives it no single place. Its template
  waits on the long-division layout giving that product a cell.
- **Time before practice**, which KLM does not model and rule 11 does not
  price.

Passed to others: the rack's rule-10 failure (grade 4 translation review,
grade4-tools); whether `add.fact` is a written product in column methods,
and whether placing a digit is a step (grade 4 trace review).
