# 79. Where a column digit is committed, and what a mis-drop costs

**Status:** withdrawn (2026-12-08). Its rules prescribe how numbers are presented (boards, chart cells, digit trays), and no rule may prescribe how any subject matter is presented (the project lead, 2026-12-08); a component is designed by its maker and judged by the general tests of note 163. The grade 4 code built from it (`content/grade4/procedure/tools/translate.py`) stands until each component is remade. Its earlier status: adopted rule (decision 2026-11-26 "Column digits are committed at their chart cell; acts after a wrong commit are graded on their actual inputs"), after review 1 (W1–W5) and review 2 (X1–X3) and review 3 (Y1–Y2) and review 4 (Z1–Z2) and review 5 (AA1–AA2) and review 6 (BB1–BB2) and review 7 (CC1–CC2) and review 8 (DD1) and review 9 (pass; EE1 applied). §6 stays open. Governs: the template and layout for a step whose product the written method writes at a place (note 15 §7.18 rules 8, 10, 11); the slip term s of drag against entry.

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

**The chart's cells** are fixed per family and drawn in full from the
start (§2.2). Each cell is bound to one production on the column's
inputs, so which product it holds is public.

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

| Type | Occurrences with a chart cell | tile-to-cell |
|---|---|---|
| `pv.tens` | 53 of 53 | feasible |
| `pv.zero_out` | 97 of 97 | feasible |
| `pv.all_zero` | 80 of 80 | feasible |
| `pv.add_ten` | 62 of 62 | feasible |
| `pv.digit_up` | 14 of 14 | feasible |
| `pv.ones` | 53 of 54. The other is its written anchor `step:pv.ones` | feasible, if the anchor takes a one-column chart (below) |
| `pv.bring_down` | 42 of 43. One long-division occurrence takes inputs from two numbers | open until the long-division layout gives that product a cell |
| `add.fact`, `sub.fact`, `div.qdigit`, `sub.self`, `sub.lend` | have rack occurrences (`add.fact` 112, `sub.fact` 80, `div.qdigit` 83, `sub.self` 53, `sub.lend` 5) | infeasible; note 78's type-sized board, every occurrence |

A written anchor `step:<production>` is its step posed alone, so its
layout is a one-column chart of the step's own inputs, never the chart of
the sampled trace it was cut from (note 147 C5; the project lead's ruling
of 12-03 that a skill's own definition determines its problems' form).
That gives `pv.ones`' anchor a cell.

**The board types put their product in a working cell.** For `add.fact`
in a column, the player drags the column's two digits onto the sum on
`add.fact`'s board, and the sum appears in the column's working cell.
That is the board's effect, not a step: §4 shows the place is a
consequence of the step.

**Decoding the board (review 4 Z2).** In 8 chart families one trace
holds both `add.fact` and `sub.fact` (`sum_times`, `mixed_sub`,
`closest_left`, `mixed_missing`, `mul_then_div`, `mixed_add_sub`,
`angle_missing`, `mul_then_group`). Each type has its own board, so the
decoding is by which board the digits are dropped on, not by the pick,
and choosing the board is choosing the operation. On the bank, every one
of the 73 `add.fact` and `sub.fact` occurrences in those families comes
after a committed relation or method step (`rel.join`,
`rel.take_away`, `mix.meth_wholes`, `meth.sum_first`, …). That step is
where the operation is chosen, so the board repeats a committed choice
and poses no new one. The measurement shows order, not dependence.
Where the trace review finds a fact whose operation no committed step
fixes, the operation is a missing step on the trace (§7.15 item 6). It
is not a cue the layout may give.

**Evidence of the shared tray.** Under note 78 rule 4, the ranking
blind law is uniform over the template's responses in the type's R_T.
Tray tiles outside R_T are not functional foils, so a type's ranking e
on the shared tray is 1 − 1/|R_T|, the same as on a tray of its own.
Feasibility under rule 8's declared law is uniform over all the tray's
tiles: 1 − 1/10 = 0.9 on a 0–9 tray (addition families) and 1 − 1/20 =
0.95 on a 0–19 tray (subtraction families, where `pv.add_ten` gives 10
to 19). The one-result types `pv.all_zero` and `pv.zero_out` are ranked
under the declared law (note 78 rule 4). They are feasible on the shared
tray only where the family's tray holds more than one value. Where they
are the family's only tray type, the tray is {0} and rule 8 gives e = 0.

**What rule 11 selects (correction, 2026-11-26).** The table above is
feasibility, not rule 11's outcome. A dry run of the record by the grade
4 thread showed the result. Where both are feasible, tile-to-cell and
the type-sized board are both one drag and both rank e = 1 − 1/|R_T|, so
they tie on every rule 11 criterion. The canonical tie-break then picks
the board, and no type takes tile-to-cell. What favours the tray is the
number of response widgets on the screen: one shared tray against a
board per type, three to seven of them in half the chart traces (review
3). No rule 11 criterion prices that. Until one does, rule 11 as it
stands decides, and the chart layout and gesture rules of §2.2 hold with
the board as the gesture. This is open in §6.

### 2.2 Cells fixed per family, and the answer digit's gesture (reviews 4 Z1, 5 AA1–AA2)

**The leak.** If a column's cells depend on whether it carries (a
working cell and a carry cell only where it does), the layout shows the
outcome of `add.decide_carry`, and of `sub.decide_regroup` and the
division decisions in their families, before the player commits it.
That breaks rule 10's leak test and undoes note 77's separation. So the
cell structure must be a function of the public givens alone. The
construction:

- **Rows computed over Θ (review 6 BB2).** The row of a product is a
  construction, like the counts below. Key each product by (family,
  column, production, its ordinal among that production's products in
  the column, so a column sum and the sum with its carry are told
  apart). Its row is:
  - the **answer row** if `pv.compose` reads it at every parameter of
    Θ where it occurs. Its place is then fixed when it is computed, and
    rule 10 reserves that place, so the board's effect puts it in the
    answer cell. No working cell and no `copy` is needed;
  - the carry row for `pv.tens`, and the regroup row for `pv.add_ten`
    and `sub.lend`;
  - otherwise the **working row**. That includes keys `pv.compose`
    never reads, such as `round_cards`' `sub.fact` (0 of 10 read on the
    bank) and the remainders in the division families. Those are not
    answer digits and need no `copy`. **The missing `copy` belongs only
    to an occurrence that `pv.compose` reads, under a key it reads only
    sometimes.** Such an occurrence waits in the working cell for a
    later decision, a carry, to settle where its value goes (below).

  Who records the rows: the same tools as the counts (next item). For an
  enumerated certificate, certify.py records each key's row from the
  instances it solves. For a proof certificate, the proof's cells state
  each key's row, and a replay refuses an instance whose product lands
  in a row the cells did not state.

  Measured on the bank, as a proxy for Θ: of the 442 chart board commits
  that `pv.compose` reads, 374 are under keys it reads at every
  occurrence and go straight to the answer row. 68 are under keys it
  reads only sometimes, such as `add.fact` in `other_rectangle` and
  `estimate_total`, or `sub.fact` in `closest_left`, and they need the
  working cell and a `copy`. Every `sub.fact` in `sub_multi`,
  `add_missing`, `angle_equation_solve`, `dec_closest` and `dec_plot`
  goes to the answer row. The bank has few problems per family, so Θ
  will move more keys to "sometimes" (`add_multi`'s column sums, for
  one). The certify record decides.
- *(For an instance with more than one worked solution, keys, cells and counts are by [note 101](101-chart-cells-across-methods.md) Rules K and C″, decision 2026-11-30.)*
- **Counts computed over Θ (review 5 AA1).** For each family, the number
  of columns, and for each column and row the number of cells, is the
  **maximum over the family's certified Θ** of the products that land
  there under the rows above. Columns include the place of a final carry: 57 + 68 = 125 needs
  a hundreds column that neither given has, so any family where some
  parameter makes the answer one place longer draws that column at every
  parameter. A zero column inside a borrow chain is regrouped and then
  lends (`pv.add_ten` gives 10, then `sub.lend` takes it to 9; 9 times
  on the bank), so its column gets two regroup cells wherever some
  parameter makes it one. These counts are a construction (note 56). For
  an enumerated certificate, certify.py records them from the instances
  it already solves. For a proof certificate, the proof's cells state
  them and the replays refuse an instance that exceeds them. They are
  never listed by hand. This is a grade4-tools change, next to note 78's
  `results`.
- **Drawn from the start.** All cells are drawn at every parameter.

**How the reachable displays pass rule 10's leak test.** The initial
display depends only on the family and the givens' digit counts, since
the cell counts are maxima over Θ. Each later display differs from it
only by products the player has committed, and by which gesture a cell
takes once the decision before it is committed (below). So no reachable
display shows an uncommitted product or decision outcome. The earlier
"stacked cells open in trace order" is withdrawn, because it showed how
many steps remain.

**The answer digit of a column that does not carry (review 5 AA2).** It
has to be committed, wherever the column's result is in the working row
(above). Rule 8 and the decision of 2026-11-24 require it, and today's
traces commit no step for it: `pv.compose` reads `add.fact`'s product
directly. The sources settle which step is missing.
Note 43 and §7.15 item 6 declare as base exactly the operations a
gesture performs, and grade 4's base has `copy`, "moving a value,
unchanged, to another place on the display", by dragging the value to
the place. Writing 3 under a column whose sum is 3 is that move. The
trace's own reason, "it stays in the ones", names it. So the missing
step is `copy`, from the working cell to the answer cell. Adding it is a
trace change for the grade 4 trace review.

**Two gestures, (i) or (ii).**

- **(i) One gesture, by typing "the ones digit of a one-digit number"
  as `pv.ones`.** This fails. Note 43's base rule matches each
  production to its gesture's effect, and `pv.ones` on a number below 10
  has exactly `copy`'s effect: the same value, moved to another place.
  §7.9 rule 3 types steps by their key, and two productions for one act
  would split one step type. So widening `pv.ones` to 0–99, as the
  previous revision proposed, is withdrawn.
- **(ii) Two gestures, leak-free.** In a column that carries, the answer
  digit is `pv.ones`, a tile dropped from the tray. In a column that
  does not, it is `copy`, the visible sum dragged down. Spoken aloud,
  the method says the same: "bring the 3 down" against "write the 5,
  carry the 1".

**(ii)'s leak test.** Before the column's carry decision is committed,
the answer cell must not show which gesture it takes. So an answer cell
whose column's result is in the working row **takes no gesture until
that decision is committed**. It then takes the gesture of the
**committed** outcome (review 6 BB1): tiles after "carry", a dragged
value after "no carry". The gesture follows from what is already on the
display, so it shows nothing new. It is not a guard that leaves only the
correct target (rule 7(c)). After "carry", every tile can be dropped.
After "no carry", any visible value can be dragged in, not only the sum.

**When the committed outcome is wrong (review 7 CC1).** In a lesson,
the wrong pick is shown and refused (theory 69 §4), the player commits
the right one, and the cell follows it. In a test, the wrong pick is
kept, and the cell still follows the player's state, never the trace's.
Following the trace would switch the gesture and tell the player
mid-test that the decision was wrong (rule 7(c): no display by
correctness).

The resolution of problem 38 §3 governs this case, and every case like
it. A context reached through **any** erroneous child return is either
graded, or an error state in which a move is "unavailable or unscored".
That covers a wrong decision outcome and a wrong executed product alike:
if `add.fact` gives 14 for 7 + 8, the child's 4 and 1 that follow are
right `pv.ones` and `pv.tens` on 14. Theory 69 §4 item 2 ("production-
correct but on no alive method is wrong") does not apply. It covers a
player who took an untraced route, and here the route died because of
an earlier wrong return. "Unavailable" would leak, because a refusal
shows the earlier commit was wrong. So the moves stay available.

**The rule (review 8 DD1), for every context after a wrong commit in a
test:**

- Every act is logged and counts toward the item.
- An act whose inputs are **outside its production's bounds** is
  **unscored** for its unit. No response is right there, so the act
  carries no evidence (the converse of TRANSLATE.md §3).
- An act **within bounds** is **graded on its actual inputs**: right by
  its production's `run` is a success of its unit, wrong is a failure.
  Grading both ways keeps the record unbiased. Unscoring only the right
  answers would make every unit observed after an error fail whenever it
  is observed.
- The earlier wrong commit's unit carries its own failure, and that
  failure decides the item.

Applied:

- **Wrong "carry" on a sum of 7.** A tile in the answer cell is
  `pv.ones` on 7, out of bounds, so it is unscored, and so is `pv.tens`
  in the carry cell. A child who writes 7 and carries 0 is recorded as
  failing only the carry decision.
- **Wrong "no carry" on 15.** Dragging 15 down is a right `copy` on its
  actual input, so it is a success of `copy`. Dragging some other
  visible value down is a wrong `copy`, a failure. The trace's `pv.ones`
  step there is never committed, and the blame rule treats it as
  unobserved.
- **Wrong `add.fact`, 14 for 7 + 8.** The 4 and the carried 1 are right
  `pv.ones` and `pv.tens` on 14, so both are successes. `add.fact` fails.
- **Later columns.** In 47 + 38 after a wrong ones column, the tens
  column's `add.fact` and decision commits are graded on their actual
  inputs as usual.
- **The verdict.** An item succeeds when the checker accepts the final
  answer and every step of one stored method is committed (the family's
  `success` in `translation.json`). The earlier wrong commit is not that
  method's step, so its failure already decides the item.

**What this needs in the tools.** `game/src/core/blame.ts` reads each
log entry's right or wrong mark. It records success for units that were
right throughout a failed gate, and failure on each unit that committed
a wrong move. So the grading belongs in the session log
(`interfaces/src/engine/session.ts`), which runs the productions. After
a wrong commit in a test, the session:

- marks each act right or wrong by its production's `run` on the act's
  actual inputs, not against the dead method;
- sets a boolean `unscored` on the entry when those inputs are outside
  the production's bounds.

`blame.ts` then only skips entries marked `unscored`. The session needs each production's bounds and `run` as data. A
production's `in_bounds` is a predicate in `productions.py`, but on an
item the inputs an act can take are finite: given values, and the values
of the item's trays and boards, which are R_T sets. So the subject's
record stage evaluates `in_bounds` and `run` over those values and writes
the table into the translation record, for the compiler to pass on
(grade4-tools, item-compiler). **The table covers drag-carried inputs
only (review 9 EE1).** A field accepts anything its language expresses,
so once offers come from every legal binding, a wrong typed product can
be the input of a later act. On the bank, products of entry-mode types
are inputs of later steps 1,939 times in 79 families. For an act that
can bind a typed product, the session needs `in_bounds` and `run` as
code, for example generated from `productions.py` for the item compiler.
The alternative is a declared bound on each field's language (rule 6)
that makes the table finite. An input missing from the table is never
defaulted either way: an in-bounds wrong value would be wrongly
unscored, and an out-of-bounds one wrongly graded. Until one of these exists, and until the
compiler makes offers from every legal binding (theory 69 §4), the
actual inputs equal the trace's and `unscored` is always false. These are changes
for their owners, the session tool and the game tool, and this note does
not make them.

The other way, letting every answer cell accept both gestures from the
start as offers, would score a child who drops the right digit 3 as a
tile as wrong, since `pv.ones` is not defined below 10. A careful
teacher would not mark that wrong. So the cell waits for the decision.

**The common-sense look, 47 + 38, under (ii).** The screen has the chart,
including a hundreds column in case of a final carry, one digit tray
0–9, and `add.fact`'s board 2–19.

- **Ones column.** The child drags 7 and 8 onto 15 on the board, and 15
  appears in the working cell. They commit "carry". The ones answer cell
  now takes tiles: they drag 5 there, and 1 to the tens carry cell.
- **Tens column.** They drag 4 and 3 onto 7, then 7 and the carried 1
  onto 8. They commit "no carry". The tens answer cell now takes a
  dragged value, and they bring the 8 down.
- **Hundreds column.** It stays empty.

The board means "work out the column". The tray means "write a digit of
a carried sum", and the drag down means "bring it down". Whether
`add.fact`'s sum needs writing at all stays with the trace review (§4).
So does whether `pv.compose`'s final typing of the whole numeral
repeats the answer row.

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

- **Response widgets per item.** Worked in [note 80](80-response-carriers-per-item.md)
  (review 10 FF2). Until it settles, rule 11 as it stands gives the
  board build, and the zero types (`pv.zero_out`, `pv.all_zero`, R_T =
  {0}) take a number-field in all 12 families that hold them, 177 bank
  commits, because their tray is {0} in `dec_plot`, `mul_1digit` and
  `round`, and rule 7(d) gives one template across families (review 10
  FF1). That typed 0 in an otherwise dragged chart is the failing case
  note 80 starts from.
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
