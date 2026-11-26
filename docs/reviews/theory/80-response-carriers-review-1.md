# Theory review: note 80, one tray or a board per type (review 1), with note 79's FF1–FF3

**Verdict: note 79's FF1 to FF3 are resolved. Note 80 fails, on two
findings and two corrections.**

- The 0–9 ground for the tray holds, and it removes the typed zero.
- The board-pick route does fail under the resolution of problem 38 §3
  item 2, as the note says.
- `pv.digit_up` gives 10, so it cannot take a 0–9 tray, and the
  remaining tie is `pv.ones` and `pv.tens` only (GG1).
- That tie can very likely be priced from sources the repo already
  uses. §3 dismissed the durations route on the 0–19 tray, a premise
  this revision removed (GG2).

Reviewer: the thread that wrote note 79's reviews 1 to 10, not note 80
(CLAUDE.md rule 3, workflow-correction.md W8). Reviewed at `e158972`
([note 80](../../theory/80-response-carriers-per-item-resolution.md),
[note 79](../../theory/79-column-digits-and-slips-resolution.md) §6).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- Note 80 §§1–4 and note 79 §6 against note 15 §7.18 rules 6, 7(b) and
  (d), and 11 with note 78's amendments (i)–(iii); the resolution of
  problem 38 §3 (its concrete decision procedure and item 2, read at
  the source); theory 69 §4 item 1 (offers from every legal binding);
  `content/grade4/TRANSLATE.md` §1 (chart-field "one digit per place";
  the blind law over the template's responses); note 78 rule 5 and §7
  (board detents are R_T, because cells outside it only add locate
  time); `productions.py` (`pv.digit_up`: `run` v + 1 on a digit).
- By script on the bank: the sampled R_T of the six chart digit types;
  the `sub_multi` traces, including 83,600 − 8,650.

## Note 79, review 10's findings

| Finding | Status | Where |
|---|---|---|
| FF1 the zero types' outcome | Resolved | Note 79 §6 states it (a number-field in all 12 families, 177 commits) and hands the case to note 80 §1 |
| FF2 open the widget question | Resolved | Note 80 opened at the next number, with routes and inputs |
| FF3 canvas fit | Resolved as a requirement | Note 80 §1: the record reports fit per family and build, and a build that does not fit is dropped before any tie |

## Note 80

### The 0–9 ground (§3)

It holds. TRANSLATE.md §1 declares the chart-field "one digit per
place", and a field's response set is its declared language, not R_T.
A tray that writes into the same answer and carry cells is the cell's
keypad, so its tiles are that language. The reason doesn't depend on
the result. Ranking e is unchanged (note 78 rule 4 counts only R_T),
and feasibility under the declared law is 1 − 1/10. With it, the zero
types are feasible in every family, rule 11's drag count selects the
tray for them, and no 0 is typed. The one gap is a correction (GG4).

### The board-pick route (§2)

The failure is right. Item 2 asks, "on each legal binding", that the
correct acts implement exactly the registered production, and that
wrong acts set the product they express. A drop on another type's
board is a wrong act of that kind, like a tile in the wrong cell. Under
theory 69 §4 both builds pose the choice of step type: by the cell on
the tray, and by the board with boards. So rule 7 prices neither
choice. The measurement that supports §2 understates the case (GG3),
but that does not change the result.

### Findings

**GG1 (`pv.digit_up` gives 10). Must fix.** `pv.digit_up` is v + 1 on
a digit, so on 9 it gives 10. The bank has it: `estimate_total`, "one
more in the hundreds: 9 becomes 10" (sampled R_T {5, 7, 9, 10}). 10 is
not in a 0–9 tray, so at that occurrence no tile is the correct
product. Rule 7(b) fails there, and rule 7(d) makes the tray infeasible
for the type in every family. Like `pv.add_ten`, it keeps its board.
The tie §3 leaves is `pv.ones` and `pv.tens` only. Separately, a 10 in
a one-digit answer cell is a layout question for note 79's counts: the
cell has to hold it, or the carry has to be a step. Pass it to note 79
or the trace review.

**GG2 (the tie can likely be priced from the durations box). Must
fix.** §3 dismisses locate time because "on the tray, the player
searches |tray| tiles". Review 10 made that argument against a 0–19
tray. With the tray now 0–9, and already on the screen in every family
that holds a zero type, compare `pv.ones` gesture by gesture:

- tray: point at a tile, drag it to the answer cell;
- board: point at the column's sum, drag it to the `pv.ones` board.

Both are one pick and one drop, so P, B and M are shared and cancel, as
in note 78 rule 2. What is left is the locate term. On the tray it is
one tile among 0–9, at the place-value positions of note 79 §2.1. On
the board it is the same detents at the same positions, plus finding
the `pv.ones` board among the k ≥ 2 boards on the screen. Under any
serial search model with a positive per-item slope, the board inspects
at least one more item. The note's own sources give the slope: Wolfe's
20–30 ms per item at the low end, Hornof & Kieras's 100 ms. So the tray
is strictly faster for every operator vector of the box, at equal e and
an equal drag count. For `pv.tens` (sampled R_T {1, 2}; up to 1–9 in Θ)
the board has fewer detents than the tray, so the margin depends on
counting at least one inspected item per extra board.

Two things are needed, and neither needs a new source:

1. **A rule.** Note 78 rule 2 makes a drag infeasible when entry
   dominates it in time. The same argument, with shared operators
   cancelled and dominance over the whole box, applies between two
   drags of equal e and equal count. Extending it is a rule change, and
   note 80 should argue it.
2. **A declared search model for k boards.** At least one inspected item
   per board beyond the first, stated as a bound, as note 78 §4 did for
   row starts.

CLAUDE.md says to settle from existing results before seeking a source
or an ask. Work this route first, and keep "a source on the number of
response carriers" as the fallback.

### Corrections

**GG3 (§2's measurement).** "Everywhere else the pick determines the
production" counts the trace's own steps. Theory 69 §4 item 1 offers
every legal binding. A pick of two digits is a legal binding of the
`add.fact`, `sub.fact` and `mul.fact` boards alike, wherever their port
sorts match. So the board choice exists far more often than the 53
`pv.ones`/`pv.tens` commits. The route still fails for the reason §2
gives, so this changes the count, not the result.

**GG4 (the tray and note 78 rule 5).** Note 78 rule 5 draws only R_T on
a board, because cells outside it add locate time. A 0–9 tray in
`mul_1digit` shows ten tiles for one value, 0. State why a tray is not a
board: it is a cell's response language, shared by every type that
writes into the cell, like a field's keys. That is the ground §3 gives,
but the note should say it in contrast with rule 5, so the two
declarations do not read as conflicting.

## Common-sense look

**`sub_multi`, 83,600 − 8,650.** The typed zero is gone: the ones digit
0 (`pv.all_zero`) is a tile from the tray. But the screen now holds four
digit widgets:

- the 0–9 tray, used once;
- the `sub.fact` board (0–9);
- the `sub.lend` board (0–8);
- the `pv.add_ten` board (10–19).

The five answer digits come from three gestures: one tile, three
`sub.fact` board drops and one bring-down. A careful designer would show
one digit pad here, not three that show the same digits. Rule 7(d) keeps
`sub.fact` off the tray, because it has rack occurrences in other
families. So this is the widget question in its plainest form, and it
fails the look. Note 80 should take it as its second case beside the
typed zero.

**47 + 38.** `add_multi` holds no zero type, so the tie-break gives
`pv.ones` and `pv.tens` boards. To "write the 5, carry the 1", the
child drags 15 onto a `pv.ones` board, then drags 15 again onto a
`pv.tens` board. By hand they write two digits in two places. The tray
build, one tile into each cell, is what a teacher would draw. Under
GG2's comparison it would also win on time. Shippable only once GG2
settles in the tray's favour.

## What a passing version needs

Drop `pv.digit_up` from the tie and pass its 10 to note 79 (GG1). Work
the drag-against-drag dominance with a declared k-board search bound
before seeking a source (GG2). Fix §2's count (GG3). Contrast the tray
with note 78 rule 5 (GG4). Record the `sub_multi` case.
