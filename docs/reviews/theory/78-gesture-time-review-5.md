# Theory review: note 78, the time a gesture takes, in choosing drag or entry (review 5)

**Verdict: fail.** The direction is right, and the boards it produces
are mostly ones a careful designer would ship: a 0–19 track for column
sums and a hundred chart for times facts, in place of a 435-cell wall.
But the rules as written do not produce the table the note reports, and
one of them switches off the criterion it amends:

- R_T, which both new rules read, is not recorded by any tool, and the
  note's table assumed it (U1);
- rule 4 gives every build a least ranking e of 0, because five grade 4
  types always give the same result (U2);
- N = 150 comes from a layout the note chose, not from the canvas, and
  another place-value layout gives 200 (U3);
- contiguity puts padding back wherever R_T has gaps (U4).

The literature is cited for more than it shows (U5). Slips and fit to
the written form can stay open, but only if they are opened now, not
named as "the next step" (U6). Reviewer: the thread that wrote reviews 1
to 4, not note 78 (CLAUDE.md rule 3, workflow-correction.md W8).
Reviewed at `606d440`
([note 78](../../theory/78-gesture-time-in-template-selection-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

U1 to U4 and U6 must be answered before adoption; U5 is a correction.

## What was checked against what

- §§6–8 against note 15 §7.18 rules 6, 7, 8, 9 and 11; the resolution of
  problem 38 §§3 and 5; `content/grade4/TRANSLATE.md` §§1 and 3 (canvas,
  44 px targets, one row reserved; "a commit where every possible
  response is right carries no evidence").
- The grade 4 effect, recomputed: for each of the 47 `number-board`
  types, `largest_result` over every certificate (the only result field
  the certificates store), the results on the bank's traces, and the
  production's `run` where it is constant (`productions.py`).
- Haladyna & Downing (1993) and Rodriguez (2005), against what the note
  draws from them.
- Anthony's common-sense instruction for interactable reviews.

## Review 4's finding

| Finding | Status |
|---|---|
| R1 report the unacceptable board and name the missing criteria | Answered in substance: §6 names four, §7 derives two, §8 leaves two open. Problems in the derivation follow |

## Common-sense look at the resulting boards

Most of the new boards are fine. `add.fact` on 0–19 in two rows of ten is
a number track. `mul.fact` on 0–89 is most of a hundred chart, a tool
fourth-graders know. The constant-result steps go to typing, which is
harmless. Two things still fail the look:

- **Padding within the span (U4).** `pv.unit_product` gives powers of
  ten up to 100. The contiguous board shows every number from its least
  to 100, about 91 to 100 cells for two or three possible answers. No
  designer would ship that; they would show the two or three values.
- **Column steps.** Whether a digit of column addition should be dropped
  into its column, as it is written by hand, rather than picked on any
  board, is still the largest open question for these items (U6). The
  new boards are acceptable while it is open, not instead of it.

## Findings

**U1 (R_T is not recorded, and the table assumed it). Must fix.** Rules
4 and 5 read R_T, "the union over every family certificate of the results
the type takes". The certificates store `largest_result`, a maximum,
not a result set, and the table says "all minima are 0". That is false:
`div.self` and `frac.as_whole` have `run = 1` for every input, so their
R_T is {1}, one detent, infeasible under rule 5, not a two-detent board.
Recomputed from the same maxima, the split is 26 types (not 29) with
maximum 2 to 19, and 12 (not 9) with maximum 22 to 100. The totals happen
to agree. The constant types are 5, not 3, and the boards that move are
9, not 7. So rule 5 can't run until the certify tool records each type's
result set (a grade4-tools change, which the note should name), and the
table must be recomputed from that set, minima included.

**U2 (rule 4 sets every build's least ranking e to 0). Must fix.**
Rule 4 computes ranking g uniform over the template's responses in R_T.
For a type with one result (`pv.all_zero`, `pv.zero_out`, `sub.self`,
`div.self`, `frac.as_whole`), the only response in R_T is the answer, so
g = 1 and ranking e = 0 under every template. Rule 11 ranks builds by
"largest least e over required contexts", so every grade 4 build has
least ranking e = 0, and the criterion no longer separates anything,
for these types or any others. Either exclude types with |R_T| = 1 from
the ranking minimum, or follow TRANSLATE.md §3's precedent (a commit
whose every functional response is right carries no evidence) and say
what happens to these five steps. The note sends them to note 77, but
note 77 governs decisions; these are executions and inferences.

**U3 (N = 150 is chosen, not derived). Must fix.** "N = 150 … derived
from the canvas and the layout" holds only for one block of rows of ten.
On the same canvas, two hundred charts side by side (20 columns × 10
rows, 880 px) hold 0–199 with a stronger place-value fit: the hundreds
digit names the chart, the tens the row and the ones the column. That
gives N = 200 and keeps three of the four angle types (`ang.read`,
`ang.count_degrees`, `ang.straight`, at most 180) on a board. Both are
reasonable layouts, and the choice changes which types move. Declare the
layout as a chosen instrument convention with its reason (rule 6), and
derive N from it, or derive which layout the place-value argument
selects. Don't call either one the canvas's.

**U4 (contiguity puts the padding back). Must fix.** §7 argues that
destinations outside the functional set only add locate time, then
requires the contiguous range min R_T … max R_T "so that its order stays
searchable". Where R_T has gaps, that keeps exactly the cells §7 argued
against (U4's `pv.unit_product` above; `scale.one_interval` and any
type whose results are multiples of something). R_T's own elements in
order are just as searchable. Make the board's detents the sorted R_T
(rows of ten where R_T is an interval), or justify each gap cell.

**U5 (the literature). Correction.** Haladyna & Downing (1993) and
Rodriguez (2005) define a non-functioning distractor empirically, as an
option few examinees choose, and find that items rarely have more than
two that function. They do not show that a value the step can never
produce is never chosen. An erring learner can reverse 15 into 51, which
is outside `add.fact`'s range. The restriction to R_T is a declared
convention: the blind responder knows the type's range. The studies
motivate it but do not establish it. Say so. (The type-sized board does
not leak the answer under rule 7(c) or rule 10: its range is fixed per
type, not chosen per instance.)

**U6 (open questions must be opened). Must fix.** §8 leaves slips and
fit to the written form open and calls a research note or ask "the next
step". Leaving them open is acceptable: slips don't change the
board-against-board comparison, since every board keeps 44 px cells, and
no repo source gives children's slip rates. Fit and time before practice
are priced by nothing in the rules. But CLAUDE.md rules 2 and 9 say an
unsettled question becomes research, written into `docs/theory/` at the
next number (`note.py new`, or an ask by `ask.py`), not parked. Open it
in the same revision, naming the column-digit case and the drag-against-
field slip comparison, and point §8 at it. Until it exists, the board's
common-sense failure for column steps has no owner.

## What a passing version needs

Record R_T, recompute the table from it (U1). Keep constant-result types
out of the ranking minimum, or settle them (U2). Declare the layout and
derive N from it (U3). Make the detents R_T itself (U4). Qualify the
citation (U5). Open the research note for slips and written-form fit
(U6). Rules 2 and 4–5 can then be adopted.
