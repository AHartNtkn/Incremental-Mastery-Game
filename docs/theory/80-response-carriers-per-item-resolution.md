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

**Checked against the source: this route fails.** The resolution of
problem 38 §3 item 2 defines the table per binding: "On each legal
binding the correct acts must implement exactly the registered
production …; wrong acts must set the product they express and receive
the registered error treatment." Read that way, the correct acts at a
binding are the drops on the step's own board, and each implements
exactly its production. A drop on another board is a wrong act that
expresses another production, which the text allows. A tile dropped in
the wrong cell is the same kind of act. So the board build passes rule
7(b), and choosing a board poses no decision the rule counts. The extra
choice is real, but rule 7 does not price it. Routes in §3 remain.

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
- **The tray's declaration (§1), worked.** Grade 4 already declares a
  chart cell's language: the chart-field holds "one digit per place"
  (TRANSLATE.md §1), so a cell accepts 0 to 9. A field's response set is
  its declared language, not R_T (TRANSLATE.md §1, the blind law). The
  tray places a value into the same cell, so by the same convention its
  tiles are the cell's language, 0 to 9. The union of R_T in note 79
  §2.1 had no rule-6 ground of its own. This is a reason that does not
  depend on the result, and rule 6 allows it.

  Consequences: the zero types become feasible on the tray in every
  family, and rule 11's "most target types assigned a drag" selects it
  for them, so no 0 is typed. `pv.add_ten` (10 to 19) does not fit a
  one-digit cell and keeps its board. For `pv.ones`, `pv.tens` and
  `pv.digit_up` the tie with the board remains, so the canonical
  tie-break still decides there. Ranking e on the 0–9 tray is unchanged
  (note 78 rule 4 counts only R_T). Feasibility under the declared law
  becomes 1 − 1/10 = 0.9.

## 4. Status

In progress. §1 is measured. §2's route fails under the resolution of
problem 38 §3. §3 gives the tray a declared 0–9 language, which settles
FF1's failing case. The tie for `pv.ones`, `pv.tens` and `pv.digit_up`
waits on a source that prices the number of response carriers.
