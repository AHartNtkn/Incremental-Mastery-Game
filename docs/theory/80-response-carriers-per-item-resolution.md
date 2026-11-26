# 80. How many response carriers an item shows: one tray or a board per type

**Status:** research (Claude, 2026-11-26); in progress, revised after [review 1](../reviews/theory/80-response-carriers-review-1.md) (GG1–GG4). Governs: the choice between tile-to-cell and type-sized boards for chart digit types (note 15 §7.18 rules 6, 7, 10, 11; note 79 §2.1). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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

**The declared search bound.** As in note 78 §4, take serial,
self-terminating search with a positive per-item slope s, shared by the
player (Wolfe 1998: 20 to 30 ms; Hornof & Kieras 1997: about 100 ms).
Finding one of n items inspects (n + 1)/2 on average. Let:

- k be the response carriers on the screen in the board build;
- n_t be the types the tray serves in the family, so the tray build has
  k − n_t + 1 carriers;
- r = |R_T| be the type's detents on its board, against 10 tiles.

Then the board build's expected locate time minus the tray build's is

  (s/2)·[(k + 1) − (k − n_t + 2) + (r + 1) − 11] = (s/2)·(n_t + r − 11).

So the board is slower, for every s > 0, exactly when **n_t + r > 11**.

**What it gives.**

- `pv.ones` (r = 10) needs n_t ≥ 2: the tray must serve another type in
  the family as well, a zero type or `pv.tens`. Rule 6, like rule 2,
  needs this at every commit of every instance. Under rule 7(d) that
  means in every family that holds `pv.ones`. `pv.ones` and `pv.tens`
  occur together on the same column sum (§2), so wherever `pv.ones`
  carries, `pv.tens` is a tray type too, and n_t ≥ 2. The exception is
  the written anchor `step:pv.ones`, whose one-column chart has no
  `pv.tens`. There n_t = 1 and the two builds tie. So rule 6 gives the
  tray to `pv.ones` everywhere except its anchor, and rule 7(d) needs
  one template for both. **Not settled**, unless the anchor's chart
  holds the carry cell too. It does if it is "that trace's chart cut to
  the step's column" (note 79 §2.1) and that cut keeps the carry row.
  This is to check.
- `pv.tens` (sampled r = 4, and certify decides) needs n_t ≥ 8. No
  family comes near that. **Rule 6 does not decide it.** It keeps the
  board by the tie-break.

So the box prices the tie only in part. Counting the tray as one carrier
among the others removes most of the board's apparent extra search.
Review 1's "at least one more item" holds only when the tray's other
types are not counted. The common-sense gap ("write the 5, carry the
1" as two drags of 15 onto two boards) is about one carrier for one act,
writing a digit. Serial search does not price that.

### 3.2 The second failing case: `sub_multi` (review 1)

83,600 − 8,650 shows four digit carriers: the 0–9 tray (used once, for
`pv.all_zero`), and the boards of `sub.fact` (0–9), `sub.lend` (0–8)
and `pv.add_ten` (10–19). Its five answer digits come from three
gestures: a tile, three `sub.fact` board drops, and one bring-down.

The sources do not allow one gesture here. `sub.fact` has rack
occurrences in other families. At a rack place the tray cannot decode,
since the place is unlabelled (note 79 §2.1). Rule 7(d) gives one
template per type, and the resolution of problem 38 forbids switching
it by family. So `sub.fact` keeps its board in every family. One
gesture per answer digit is reachable only where every type that writes
an answer digit in the family is tray-feasible everywhere.

The two ways out are both outside this note's reach:

- give the rack occurrences of such types a public place, a layout
  change for those families;
- or relax rule 7(d), which is a change to the resolution of problem 38
  itself.

### 3.3 What remains

- **`pv.tens`, and the general case**, need a criterion that counts
  carriers per act, which serial search does not supply. The fallback is
  a source on the number of response carriers for children. If none is
  found, it becomes a research ask by `procedure/ask.py`. Its pending
  decision is tray against board for `pv.ones` and `pv.tens`, and its
  status quo is the tie-break.
- **The anchor check** for `pv.ones` (above).

## 4. Status

In progress. Proposed rule 6 (drag against drag) is derived from note
78 rule 2. It gives the tray to `pv.ones` if its anchor's chart keeps
the carry cell, and does not decide `pv.tens`. The tray takes a chart
cell's language 0–9, which removes the typed 0. `pv.add_ten` and
`pv.digit_up` keep their boards. `sub_multi` cannot reach one gesture
under rule 7(d), and the note says why.
