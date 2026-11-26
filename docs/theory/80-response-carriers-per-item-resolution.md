# 80. How many response carriers an item shows: one tray or a board per type

**Status:** research (Claude, 2026-11-26); in progress. Governs: the choice between tile-to-cell and type-sized boards for chart digit types (note 15 §7.18 rules 6, 7, 10, 11; note 79 §2.1). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only. Opened from note 79 §6
(review 10 FF2).

**The question.** For the chart digit types (`pv.ones`, `pv.tens`,
`pv.add_ten`, `pv.digit_up`, `pv.zero_out`, `pv.all_zero`), two builds
are feasible: one shared tray with tile-to-cell, decoded by the cell
(note 79 §2.1), or a type-sized board per type, decoded by the pick and
the board (note 78 rule 5). Rule 11 ties them, and its canonical
tie-break picks the boards. Is there a rule, or a source, that separates
them?

## 1. Inputs

- **The failing case (review 10 FF1).** The zero types have R_T = {0}.
  Their board has one detent, which is infeasible (note 78 rule 5). Their
  tray is feasible only where the family's tray holds another value. In
  `dec_plot`, `mul_1digit` and `round` it does not, and rule 7(d) gives
  a type one template in all its families. So `pv.zero_out` and
  `pv.all_zero` take a number-field in all 12 families that hold them:
  177 commits on the bank (97 and 80). In `sub_multi`, `round_cards` and
  `mul_2by2` the child then drags every digit of the chart except a 0,
  which they type. No careful designer ships that.
- **A second open choice decides the same comparison.** Note 79 §2.1
  declares the tray's tiles as the union of R_T over its types. A tray
  declared as the digits 0–9, the language of a chart cell, would make
  the zero types feasible in every family. Rule 11's "most target types
  assigned a drag" would then pick the tray for them, and break the tie
  for the others. Rule 6 does not allow changing a convention to reach
  a result, so this choice needs a reason of its own (§3).
- **Canvas fit (review 10 FF3).** Rule 11's feasibility includes the
  layout within the declared canvas. Chart families hold up to 12 board
  types (`mixed_sub`). In five families the boards alone need 230 to 250
  of the canvas's 435 cells (`mul_then_group`, `equiv_numerator`,
  `mixed_sub`, `frac_compare_test`, `factors_story`), before the chart,
  givens and options. The record stage must report, per family and
  build, whether the layout fits. A build that does not fit is
  infeasible there before any tie arises. This is computed, not assumed.

## 2. Does choosing a board pose a decision the trace lacks?

This is the cheapest of the three routes review 10 names, because rule 7
already prices it.

**Measured** (bank chart traces): the only board types that act on the
same input carrier are `pv.ones` and `pv.tens`, on the same column sum,
53 times in 15 families. Everywhere else the pick (the input carriers)
already determines the production.

**The board build.** With a board per type, every commit is a pick and a
choice of board. Where the pick determines the production, a drop on
another type's board applies a production that the trace never applies
to these inputs. Rule 7(b) requires the table of the player's
alternatives to implement **exactly** the registered production at its
key, in both directions. At a board commit the alternatives span every
board on the screen, so the table implements several productions, and
the choice among them is a pick among rival productions (§7.15 item 13,
note 54). The grade 4 traces have no such pick: the method fixes the
production at each step. So the board build poses a k-way choice the
trace lacks, with k the number of boards on the screen.

**The tray build.** At a cell, the alternatives are the tray's tiles,
all values of the one production the cell is bound to. The cell is
chosen, but choosing a cell is choosing which step to commit next, and
the cell's place is the method's own object, named by the trace's
reasons ("keep the 0 in the tens", "goes to the hundreds"). So the table
at each cell implements exactly the cell's production.

**Where this stands.** If it holds, it makes the board build infeasible
under rule 7(b) for any family with more than one board type in its
chart, and the tray wins without a new criterion. Its weak point is
what counts as "the alternatives at a commit". Read per board, each
board's table is exact, and the board choice is only an act that
decodes to another production, like a tile dropped in the wrong cell. The
argument needs the resolution of problem 38's definition of the
alternative table at a context (§3 there) checked against both readings.
That is the next step here.

## 3. The other two routes, if §2 fails

- **Locate time under the durations box.** On the tray, the player
  searches |tray| tiles. With boards, they search k boards and then
  |R_T| detents. Neither dominates over every family, so note 78 rule 2
  gives nothing (review 10).
- **A source on the number of response carriers for children** (visual
  clutter, or choice among widgets). Mayer's coherence principle needs
  extraneous material, and every board here is functional, so it does
  not apply as stated. A source is to be found, or this becomes an ask
  by `procedure/ask.py`.
- **The tray's declaration (§1).** A reason to declare the tray as a
  chart cell's language, 0–9, rather than the union of R_T, would come
  from rule 6's own grounds: the instrument offers what the writing
  surface accepts. Whether that ground is sourced is open.

## 4. Status

In progress. §1 is measured, and §2's argument is stated with its weak
point.
