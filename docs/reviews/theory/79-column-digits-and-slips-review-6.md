# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 6)

**Verdict: fail, two must-fix findings, both narrow.**

AA1 and AA2 are answered:
- the cell counts are computed as maxima over the certified Θ, a
  construction that grade4-tools can implement next to note 78's
  `results`;
- the missing no-carry step is `copy`, with the right argument;
- the widened `pv.ones` is withdrawn.

Two problems remain:
- **The locked answer cell gives feedback in a test.** After a wrong
  committed decision, it switches to the gesture of the trace's correct
  step (BB1).
- **Rows assigned by production add a needless bring-down.** They put
  `sub.fact` in a working row, so every column of a plain subtraction
  gets a working cell and a `copy`, where the method writes the
  difference straight into the answer row (BB2).

Reviewer: the thread that wrote reviews 1 to 5, not note 79's author
(CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at `ef1276a`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §2.2 against note 15 §7.18 rules 7(b)–(c) and 10, §7.15 item 6, and
  note 43. Also the resolution of problem 38 §3, which defines contexts
  "including contexts reached with an erroneous child return", and the
  decision adopting theory 69 §4: "a wrong act sets the product it
  expresses: kept in a test, shown then refused in a lesson".
- On the bank, two counts:
  - whether each `pv.ones` in a chart trace has a decision within the
    three steps before it: 52 of 53 do, and the one that does not is
    an `estimate_total` rounding step;
  - for each `sub.fact` in a chart trace, whether `pv.compose` reads it.

## Review 5's findings

| Finding | Status |
|---|---|
| AA1 too few cells | Resolved. Columns, and cells per column and row, are maxima over Θ. The final-carry column and the two regroup cells are covered. certify.py records them from enumerated Θ; proofs state them, and their replays refuse an instance that exceeds them |
| AA2 (a) not settled | Resolved. The missing step is `copy`, by note 43's base rule. (i) is withdrawn on the same grounds; (ii) is adopted with a lock until the decision. The lock is sound in a lesson, but not in a test (BB1) |

## Common-sense look

**47 + 38.**
- **Ones column:** 7 and 8 onto 15 on the board, then "carry", then the
  5 tile into the answer cell and the 1 tile above the tens.
- **Tens column:** 4 and 3 onto 7, then 7 and 1 onto 8, then "no
  carry", then bring the 8 down.
- **Hundreds column:** drawn, and left empty.

I would ship this. Each gesture means one thing, and the always-present
empty hundreds column is the normal look of a squared worksheet.

**503 − 278.**
- **Regroup row:**
  - hundreds: 4;
  - tens: 10, then 9 (two regroup cells);
  - ones: 13.
- **Then:** 13 and 8 onto 5 on `sub.fact`'s board, and 5 appears in a
  *working* cell, and the child brings it down to the answer cell. The
  same happens for 9 − 7 and 4 − 2.

The regrouping is a faithful picture of crossing out by hand. The three
bring-downs are not: by hand the difference is written straight in the
answer row. A careful teacher would ask why every digit is written twice
(BB2).

## Findings

**BB1 (the locked cell gives feedback in a test). Must fix.**
- **What the note does.** "If the player commits the wrong outcome, the
  decision's failure is recorded …, and the cell then takes the gesture
  of the trace's correct step."
- **Lessons are fine.** In a lesson the wrong pick is shown and refused
  (theory 69 §4), the player commits the right one, and the cell follows
  it.
- **In a test the wrong pick is kept.** The state then holds "carry"
  where the sum was 7. A cell that switches to `copy` tells the player
  mid-test that the decision was wrong (rule 7(c): no display by
  correctness). It also puts the route back on the trace instead of on
  the player's own state.
- **The fix.** The cell takes the gesture of the **committed** outcome:
  tiles after "carry", a dragged value after "no carry". It must also
  define how acts decode in the erroneous context, as the resolution of
  problem 38 §3 requires. For example, a tile in the ones cell after a
  wrong "carry" on a sum of 7 is an act of `pv.ones` outside its bounds,
  so it is a wrong product, or a refusal that the test treats as the
  step failing. Say which, and check it against the test's verdict on
  the decision already recorded.

**BB2 (rows by production add needless bring-downs). Must fix.**
- **The note's rule.** It places "the column's computation (`add.fact`,
  `sub.fact`, `div.qdigit`, `sub.self`, …)" in the working row by
  production.
- **Where `copy` is really needed.** It was derived for one case: a sum
  committed *before* the carry decision that settles where it goes. That
  holds for `add.fact` in a carrying family.
- **Where it is not needed.** On the bank, `pv.compose` reads 60 of the
  111 chart `sub.fact` steps. In 5 families it reads every one of them:
  `sub_multi`, `add_missing`, `angle_equation_solve`, `dec_closest` and
  `dec_plot`. There the difference's place is the answer cell at every
  parameter (the regroup decision comes before it). Rule 10 reserves the
  product's own place, so the board's effect can put it there directly,
  with no working cell, no `copy` and no leak.
- **The fix.** Make the row a construction, like AA1's counts. For each
  (family, column, production), the row is the answer row if
  `pv.compose` reads the product at every parameter of Θ. It is the
  working row otherwise, and only then is a `copy` to the answer cell
  the missing step.

## What a passing version needs

- Gesture by the committed outcome, with erroneous-context decoding
  (BB1).
- Rows computed per family over Θ, so `copy` appears only where the
  product's place is not fixed when it is computed (BB2).

The rest of §2.2 can be adopted.
