# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 5)

**Verdict: fail, two must-fix findings.** Fixing the cells per family and
drawing them all from the start is the right construction for rule 10's
leak test, and Z2 is answered. Two problems remain:
- **The cell structure is too small for the bank** (AA1). It has no
  column for a final carry, and only one regroup cell, where a zero
  column takes two products. The display therefore still varies with
  the instance.
- **Option (a) is not what the sources settle** (AA2). A sum below 10
  moved unchanged into its answer cell is the base `copy`, which grade 4
  already declares. Widening `pv.ones` to cover it puts a second
  production on that act.

Reviewer: the thread that wrote reviews 1 to 4, not note 79's author
(CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at `1b9a495`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §2.2 against note 15 §7.18 rules 7(b), 7(d) and 10, §7.15 item 6, §7.16,
  note 43 (declare exactly the direct operations as base) and the
  decision adopting theory 69 §4.
- `content/grade4/procedure/productions.py`:
  - the base docstring: "moving a value, unchanged, to another place
    on the display (`copy`)";
  - `copy` itself: `run = v[0]`, gesture "drag a value to a place";
  - the bounds of `pv.ones` and `pv.tens` (10 to 99), `pv.add_ten`
    (a digit) and `sub.lend` (1 to 10).
- On the bank: `sub.lend` steps that take 10 to 9 (a zero column that
  was regrouped and then lends).

## Review 4's findings

| Finding | Status |
|---|---|
| Z1 cells depend on the instance | The construction is right: cells are a function of the givens' digit counts, all drawn at the start, and an unused cell takes a wrong act. "Opening in trace order" is withdrawn. Its cell count is incomplete (AA1) |
| Z2 decoding the board | Resolved. The 73 facts in the 8 mixed families all follow a committed relation or method step. The note says this shows order, not dependence, and sends any fact without one to the trace review as a missing step |

## Does the fixed-cell display pass rule 10's leak test?

Yes, provided every cell any parameter can need is drawn at every
parameter. The argument in §2.2 is sound:
- the initial display is a function of public givens;
- every later display adds only committed products.

But the structure the note lists does not hold every product the bank
uses (AA1). Where a product has no cell, either the layout grows with the
instance, which is a leak, or the product has nowhere to go.

## Common-sense look

**47 + 38.** The screen is the chart with fixed cells, a 0–9 tray and
`add.fact`'s 2–19 board.
- Ones: 7 and 8 onto 15 on the board, then "carry", then 5 from the
  tray to the ones answer cell and 1 to the tens carry cell.
- Tens: 4 and 3 onto 7, 7 and 1 onto 8, then "no carry", then 8 into the
  answer cell.

With the cells fixed, this is a screen I could ship: chart, board for
"work it out", digits written in place, the carry visible above its
column. But only if the hundreds column is drawn too (AA1). Otherwise
57 + 68 has nowhere to put its 1.

**503 − 278 (regrouping across a zero).**
- The ones digit 3 is less than 8, so the child must regroup, and the
  tens digit is 0, so they look further.
- In the hundreds, 5 becomes 4.
- In the tens, 0 becomes 10, then lends and becomes 9.
- The ones become 13. Then 13 − 8 = 5, 9 − 7 = 2 and 4 − 2 = 2.

By hand, the child crosses out the 0, writes 10, crosses that out and
writes 9. That is two marks above the tens column. The note gives each
subtraction column one regroup cell. So the 10 and the 9 compete for one
cell: one overwrites the other, or a second cell appears only in this
instance (a leak). The 0–19 tray and the tile "13" above the ones are
fine; that is how the crossed-out 1 reads. With two regroup cells per
column, this is a faithful picture of the hand method, heavy but
recognisable.

## Findings

**AA1 (the fixed structure has too few cells). Must fix.**
- **The final carry needs its own column.** The answer can have one more
  digit than the widest given: 57 + 68 = 125, where the last `pv.tens`
  carry becomes the hundreds digit. Columns are "the places of the
  numbers `pv.split` writes", so that place is not drawn. Drawing it only
  when needed shows the final carry. Draw it in every family whose
  answer can be one place longer than its givens.
- **A zero column needs two regroup cells.** It is regrouped and then
  lends: `pv.add_ten` gives 10, then `sub.lend` takes 10 to 9. That
  happens 9 times on the bank. One regroup cell per column cannot hold
  both. Draw two in every column that a parameter can make a zero column
  inside a borrow chain.
- **Compute the counts, don't declare them.** In general, the number of
  cells of each kind per column must be the maximum over the family's
  certified Θ. That is a construction (note 56) on the enumerated
  certificate, or on a proof whose cells state it. Then the leak test
  holds by construction rather than by listing cell kinds by hand.

**AA2 (option (a) is not settled by the sources). Must fix.**
- **The sources point to `copy`, not `pv.ones`.** Note 43 and §7.15
  item 6 declare as base exactly the operations a gesture performs, and
  match each production to its gesture's effect. Grade 4's base already
  includes `copy`: "moving a value, unchanged, to another place on the
  display", gesture "drag a value to a place". In a column that does not
  carry, writing the answer digit is moving the column's sum, unchanged,
  from the working cell to the answer cell.
- **Widening `pv.ones` gives two productions for one act.** With bounds
  0 to 99, every instance below 10 is an identity, the same act as
  `copy`. The trace reason "it stays in the ones" names that move, which
  is a copy.
- **So the sources settle that a step is missing.** The answer digit of a
  no-carry column must be committed. Rule 8 and the decision of
  2026-11-24 require it. The sources settle that this step is `copy`.
  They do not settle that it is `pv.ones`.

That gives the two gestures (b) and (c) were meant to avoid:
- copy drags the visible sum down;
- `pv.ones` drops a tile.

Two ways forward, for the note to derive between:
- **(i) Show that "the ones digit of a one-digit number" is a distinct
  act from copying.** That is a §7.9 rule 3 typing argument, and note
  43's base rule would have to allow it.
- **(ii) Accept two gestures and show the display stays leak-free.**
  Before the carry decision is committed, the answer cell must not
  reveal which gesture it accepts. Either both gestures are offers
  (a tile at a copy cell decodes to a wrong product), or the cell takes
  no gesture until the decision before it is committed.

On the common-sense look, (ii) is not bad. "Bring the 3 down" against
"write the 5, carry the 1" is how the method is often said aloud.

## What a passing version needs

- Compute each column's cell counts over Θ, including the final-carry
  column and two regroup cells (AA1).
- Replace the claim that the sources settle (a) with the `copy` reading.
  Then derive between (i) and (ii), with the leak test for (ii) (AA2).
