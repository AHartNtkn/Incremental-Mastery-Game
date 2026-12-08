# 80. How many response carriers an item shows: one tray or a board per type

**Status:** withdrawn (2026-12-08). Its rules prescribe how numbers are presented (boards, chart cells, digit trays), and no rule may prescribe how any subject matter is presented (the project lead, 2026-12-08); a component is designed by its maker and judged by the general tests of note 163. The grade 4 code built from it (`content/grade4/procedure/tools/translate.py`) stands until each component is remade. Its earlier status: adopted rule (decision 2026-11-26 "A chart cell's tray offers its digits, and a faster drag of equal evidence dominates"), after review 1 (GG1–GG4) and review 2 (HH1–HH4). Governs: the choice between tile-to-cell and type-sized boards for chart digit types (note 15 §7.18 rules 6, 7, 10, 11; note 79 §2.1) and review 3 (pass; II1–II2 applied). Adopted: the tray's 0–9 language (§3) and rule 6 (§3.1). The carry case is worked in note 81.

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

**Measured** (bank chart traces): among the trace's own steps, the only
board types that act on the same input carrier are `pv.ones` and
`pv.tens`, on the same column sum, 53 times in 15 families. That
undercounts the choice (review 1 GG3). Theory 69 §4 item 1 offers every
legal binding, and a pick of two digits binds the `add.fact`,
`sub.fact` and `mul.fact` boards alike wherever their port sorts match.
So the board choice arises at far more commits. The route still fails
for the reason below.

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
  one-digit cell and keeps its board. **`pv.digit_up` keeps its board
  too (review 1 GG1).** It is v + 1 on a digit, so on 9 it gives 10
  ("9 becomes 10", `estimate_total`; sampled R_T {5, 7, 9, 10}). At that
  occurrence no tile is the correct product, so rule 7(b) fails there,
  and rule 7(d) makes the tray infeasible for the type in every family.
  A 10 in a one-digit answer cell is itself a layout question. Either
  the cell holds it, or the carry is a step. That goes to note 79's cell
  counts and the grade 4 trace review. For `pv.ones` and `pv.tens` the
  tie with the board remains (§3.1).

  **Why a tray is not a board (review 1 GG4).** Note 78 rule 5 draws only
  R_T on a board, because cells outside R_T add locate time and no
  evidence. A board is one type's carrier and is sized to that type. A
  tray is a cell's response language, shared by every type that writes
  into the cell, like a field's keys, which are not trimmed per step. So
  a 0–9 tray in `mul_1digit`, where the only value written is 0, shows
  ten tiles for the same reason a number-field accepts every digit. The
  two declarations govern different carriers and do not conflict. Ranking e on the 0–9 tray is unchanged
  (note 78 rule 4 counts only R_T). Feasibility under the declared law
  becomes 1 − 1/10 = 0.9.

### 3.1 Drag against drag, priced by the durations box (review 1 GG2)

**The rule.** Note 78 rule 2 makes a drag infeasible where entry is
faster for every operator vector of the box, with the player's operators
shared and e no worse. The same argument applies between two drag
templates with equal drag count and ranking e no worse: the slower one
is dominated, and rule 11 should not reach a tie-break between them.
Proposed:

> **Rule 6.** A drag template A is infeasible at a step type when
> another drag template B, with the same number of drags per commit and
> ranking e at least A's, is faster at every required commit of every
> instance, for every operator vector of the durations box, with the
> player's operators shared.

**The comparison.** The tray commit is to pick a tile and drop it on the
cell. The board commit is to pick the column's result and drop it on a
detent of the type's board. Each is one pick and one drop, so M, B and
P cancel. The box declares P as one operator per pointing, with no
distance term, so the same player has the same P. With a Fitts term,
distances would enter and the comparison would be per layout. What
remains is the locate term. It has two parts: finding the carrier among
the item's response carriers, and finding the value on it.

**The declared search bound (review 2 HH1).** As in note 78 §4, take
serial search with a positive per-item slope s, shared by the player
(Wolfe 1998: 20 to 30 ms; Hornof & Kieras 1997: about 100 ms). The
comparison is on the **worst-case** number of items inspected. No law
over carrier or target positions is declared, so an expected count
would not be dominance. Let:

- k be the response carriers on the screen in the board build;
- n_t be the types the tray serves in the family, so the tray build has
  k − n_t + 1 carriers;
- r = |R_T| be the type's detents on its board, against 10 tiles.

The worst cases are k + r items for the board build and
(k − n_t + 1) + 10 for the tray build. The board's bound exceeds the
tray's by **n_t + r − 11**. That number is a bound argued from search
slopes measured on other displays, as in note 78 §4, not a measurement
of these screens. Rule 6 is stated on it:

> **Rule 6 (proposed).** A drag template A is infeasible at a step type
> when another drag template B, with the same number of drags per commit
> and ranking e at least A's, has the lower worst-case count of
> inspected items at every required commit of every instance. Under the
> durations box, with its shared operators and a positive slope, B is
> then faster for every operator vector.

**What it gives, jointly (review 2 HH2, HH3).** Rule 6 is symmetric: the
build with the lower bound wins, whichever it is.

- `pv.tens` has r = 2 on the bank (results {1, 2}). The earlier "4" was
  `largest_result` read as a count. So n_t + r ≤ 2 + 2 < 11 in every
  family, the **board** is faster, and rule 6 makes the tray infeasible
  for `pv.tens`.
- Then `pv.ones` is compared with `pv.tens` on its board. Ten bank
  families hold `pv.ones` and no zero type: `add_multi`, `angle_sum`,
  `convert_compound`, `larger_perimeter`, `mixed_add_sub`, `mixed_sub`,
  `mul_area_model`, `mul_test`, `rect_perimeter_units` and `sum_times`.
  There n_t = 1 and r = 10, so n_t + r = 11, a tie. Rule 6 needs a
  strict difference at every commit, so it does not fire, and rule 11's
  tie-break gives the board.
- **The joint fixed point is boards for both `pv.ones` and `pv.tens`.**
  The zero types take the tray (§3), and so does no other chart digit
  type.

So the box does not give the tray the win. "Write the 5, carry the 1" is
two drags of 15 onto two boards, and serial search does not price
having one carrier for one act. That question is §3.3's.

### 3.2 The second case: `sub_multi` (reviews 1 and 2)

83,600 − 8,650 shows four digit carriers: the 0–9 tray, used once for
`pv.all_zero`, and the boards of `sub.fact` (0–9), `sub.lend` (0–8) and
`pv.add_ten` (10–19). Its five answer digits come from a tile, three
`sub.fact` board drops, and one bring-down.

**One gesture per answer digit is not the target (HH4).** The leading 7
is a `copy`, dragged down, so no choice of templates gives this trace one
gesture. The right target is one carrier for the computed digits, with
`copy` as the bring-down.

**The sources do not allow that here.** `sub.fact` keeps its board in
every family, for two reasons (review 2's analysis):

- **Relaxing rule 7(d)** contradicts the resolution of problem 38 §3
  item 4 directly ("the same parametrized template and decoding contract
  for every occurrence of a type").
- **A public place for `sub.fact`'s rack occurrences** decodes only if
  the place names its inputs. On the bank, 45 of the 49 non-chart
  `sub.fact` steps bind their operands at the commit itself. A place
  labelled with the operands and the operation would do that binding,
  which theory 69 §3 makes a skill wherever more than one binding is
  legal. It would also pre-select the operation (the resolution of
  problem 38 §3 item 3) and label a role the player must infer (rule
  10). Only 4 of 49 take both operands from one committed step.

Rule 7(d) gives its own uniformity: each skill has one gesture
everywhere. `sub.fact` is "drag the two numbers onto the difference" in a
story problem and in a column alike, and in a story problem the board
choice carries a real decision, the operation. Four carriers in
`sub_multi` are the price of that, and the case is acceptable. The one
avoidable piece is the tray shown for a single `pv.all_zero` digit.

### 3.3 What remains: two boards to write 5 and carry 1

In a column that carries, the child drags 15 onto the `pv.ones` board
and again onto the `pv.tens` board. By hand they write two digits in two
places, which is what the tray build draws. Rule 6 ties `pv.ones` and
makes `pv.tens` a board.

**The ask construction stops.** I started the ask with `procedure/ask.py`
(A1: tray against board for `pv.ones` and `pv.tens`; status quo, boards).
A2 needs the binding objective, which for template selection is rule
11's order with proposed rule 6, under the durations box. A4 then
evaluates both options under it and finds a **tie**. That is the exit
"infinite_or_tie": no ask can separate options that the binding
objective ranks equal, so research is written instead. The tool's
trail is kept in `docs/ask-drafts/carrier-per-act.json` (review 3 II1).

**What would separate them is a criterion rule 11 does not have:
learning cost, or time before practice.** Notes 78 §6 item 4 and 79 §6
already list it as open. A source prices it. In cognitive complexity
theory, training time grows roughly linearly with the number of new
production rules the user must learn (Bovair, Kieras & Polson 1990, "The
acquisition and performance of text-editing skill: a cognitive
complexity analysis", *Human-Computer Interaction* 5(1)). Its subjects were
adults learning text editors. It is used here for a direction, fewer new
interface rules meaning less learning time, outside its population and
task, as note 78 §4 uses search slopes measured on other displays. It
is not a measured cost for these players (review 3 II2). Counted that
way:

- the board build adds an interface rule per board type, "the `pv.ones`
  result goes on this board, the carry on that one". That knowledge is
  in no trace;
- the tray build's cell choice (answer row against carry row) is the
  written method's own knowledge, which the trace's reasons name, plus
  one tray rule shared by every tray type.

So under that source the tray costs fewer new interface rules wherever
the family has two or more tray-feasible types, or `pv.ones` with
`pv.tens`. This is the right route. But it is a new criterion in rule
11 (where in the order, and how to count rules), not a reading of the
present rules. It belongs with "time before practice" as one research
question, worked in [note 81](81-learning-cost-in-template-selection.md).

**Until it settles,** the sourced rules give boards for `pv.ones` and
`pv.tens`, by rule 11's tie-break, and that is what grade 4 builds.

## 4. Status

In progress. The tray takes a chart cell's language 0–9, which removes
the typed 0. `pv.add_ten` and `pv.digit_up` keep their boards. Proposed
rule 6 (drag against drag, on a worst-case bound) gives boards for both
`pv.ones` and `pv.tens`. `sub_multi` is acceptable under rule 7(d). The
open case, "write the 5, carry the 1", reduces to a learning-cost
criterion for rule 11, which Bovair, Kieras & Polson (1990) can price
(§3.3). The ask construction stops at a tie.
