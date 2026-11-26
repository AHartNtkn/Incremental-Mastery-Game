# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 4)

**Verdict: fail, one must-fix finding.** Y1 and Y2 are answered:
- the tray tile and the tile-to-cell template are declared;
- cell decoding meets rule 7(a)–(b);
- the 7(d) table is consistent with the bank;
- the shared tray's evidence is computed correctly.

But the chart's cells are not fixed by the family. Whether a column has a
working cell, and whether its answer cell takes a tile or a board's
product, depends on whether that column carries in this instance. So
the layout shows the carry before the player decides it (Z1). The same
cause makes the 47 + 38 screen something I would not ship (Z2).
Reviewer: the thread that wrote reviews 1 to 3, not note 79's author
(CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at `59b9eb9`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §2 and §2.1 against note 15 §7.18 rules 6, 7(a)–(d), 8 and 10, and
  against the decision adopting theory 69 §4 (offers come from the
  display). Rule 10 includes: "check every reachable display … including
  how the generator chooses layout … (a layout chosen by the hidden
  answer leaks it)".
- The 7(d) table's occurrence totals, against a count of each type
  inside and outside traces that use `pv.split` and `pv.compose`. They
  match: `pv.tens` 53, `pv.zero_out` 97, `pv.all_zero` 80, `pv.digit_up`
  14, `pv.ones` 54, `pv.bring_down` 43.
- On the bank:
  - which chart traces contain both `add.fact` and `sub.fact`;
  - whether a chart family's bank traces differ in their number of
    `pv.ones` steps.
- The shared-tray evidence, against note 78 rule 4 as adopted.

## Review 3's findings

| Finding | Status |
|---|---|
| Y1 new template, rule 7(a)–(b), several trays, shared-tray evidence | Answered: one declared tray per family, decoding by the cell, a 7(d) table by measurement, ranking e = 1 − 1/\|R_T\| and feasibility e of 0.9 or 0.95 |
| Y2 the pick-up figure at 44 px | Resolved: at most about 34%, stated as the figure a reported e would use; Hourcade et al. limited to the qualitative premise |

## Common-sense look: 47 + 38 again

The screen is the chart, a 0–9 tray and `add.fact`'s 2–19 board.

- **Ones column.** The child drags 7 and 8 onto 15 on the board; 15
  appears in a working cell above the column. Then 5 goes from the tray
  into the ones answer cell, and 1 into the tens carry cell.
- **Tens column.** 4 and 3 go onto 7 on the board, then 7 and the carried
  1 onto 8. The 8 appears in the tens answer cell by itself.

Would I be proud of it? No:
- **Two answer cells that look alike are filled two ways.** The ones
  digit is dragged in from the tray. The tens digit appears from the
  board. A child who drags an 8 tile to the tens answer cell is refused,
  because that cell belongs to `add.fact`, whose template is the board.
  By hand, both are just writing a digit.
- **The number widgets overlap.** The board and the tray both show 2 to
  9.

The board alone is defensible: it is the gesture for "work out the sum"
in all of these items. What fails is that the gesture for "write the
answer digit" depends on the instance. Z1 is the formal version of the
same problem.

## Findings

**Z1 (the chart's cells depend on the instance, and they show the
carry). Must fix.**

§2 says: "which product a cell holds is fixed by the family's structure
and is public." It is not.
- **The cells depend on the carry.** A column that carries has a
  working cell (the sum), an answer cell filled by `pv.ones` from the
  tray, and a carry cell in the next column. A column that does not
  carry has no working cell, and its answer cell is filled by
  `add.fact`'s board. Whether a column carries varies with the
  parameters inside one family (8 of the 43 chart families already
  differ in their number of `pv.ones` steps on the bank's few items
  each).
- **So the layout depends on the hidden answer.** Before the player
  computes the column sum, they can see:
  - whether a working cell exists;
  - whether a carry cell sits over the next column;
  - whether the answer cell takes tiles.

  Each of these shows the outcome of `add.decide_carry` (and
  `sub.decide_regroup`, `div.decide_*` in their families) before it is
  committed. That breaks rule 10's leak test. It also undoes note 77's
  separation: a learner can read the carry off the layout, so the anchor
  no longer tells the two kinds of learner apart.
- **"Stacked cells open in trace order" adds to the leak.** The number of
  cells per column tells the player how many steps remain.

The construction needs a cell structure fixed per family, the same at
every parameter. For example:
- every column has a working cell and the next column a carry cell,
  which may stay empty;
- every answer cell is filled by one gesture, whichever step produces
  it.

The second condition is the hard part. Under rule 7(d), `add.fact` keeps
its board because of its rack occurrences. So it fills some answer cells
by board effect and `pv.ones` fills others by tile. Options for the note
to derive among, not for this review to choose:
- (a) The trace review finds that a column sum below 10 is still a sum
  written in the working cell, and is then written as the answer digit.
  `pv.ones` already exists for a digit "brought down" from a sum.
  Every answer digit would then come from a tile-to-cell type.
- (b) Every cell accepts both gestures. A wrong-gesture act is then an
  offer that decodes to a wrong product, as theory 69 §4 requires,
  rather than being refused.
- (c) Show that the leak is harmless because each decision is committed
  before its cells are drawn. If cells appear only as their step comes
  due, the reveal comes after the decision. That needs the display
  timing of G13 checked for each decision.

Whichever is chosen, the reachable displays at every parameter must pass
rule 10's leak test, and the note must say how.

**Z2 (decoding the board pick). Correction.** §2.1 says "no other
production in these families takes two column digits". In 8 chart
families on the bank, one trace contains both `add.fact` and `sub.fact`:
- `sum_times`;
- `mixed_sub`;
- `closest_left`;
- `mixed_missing`;
- `mul_then_div`;
- `mixed_add_sub`;
- `angle_missing`;
- `mul_then_group`.

Each type has its own board, so the decoding is by which board the
digits are dropped on, not by the pick. In those families the choice of
board is a choice of operation, which must be a step on the trace (a
`rel.*` recognition, or a method decision) or a cue the layout must not
give. Say which.

## What a passing version needs

- Fix the cell structure per family.
- Settle how every answer cell is filled under one gesture, or show the
  leak is harmless by display timing.
- Check the reachable displays against rule 10's leak test (Z1).
- Correct the decoding claim (Z2).

§5 (slips) and the 7(d) table can be adopted as written.
