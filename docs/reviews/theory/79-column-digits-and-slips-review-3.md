# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 3)

**Verdict: fail, one must-fix finding.** X1 to X3 are answered. The
slip analysis is now correct, and its conclusion holds: no sourced slip
rate changes the selection.

But "slot-fill with an R_T tray" is not the declared `slot-fill`. It is
a new template with a new carrier, and the note has not yet shown that
it passes rule 7. The common-sense look shows why that matters: a
column-addition screen would carry up to seven number trays with
overlapping values (Y1). Reviewer: the thread that wrote reviews 1 and
2, not note 79's author (CLAUDE.md rule 3, workflow-correction.md W8).
Reviewed at `da84d0f`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§2 and 5 against note 15 §7.18 rules 6, 7(a)–(d), 8, 10 and 11, and
  against the decision of 2026-11-26 that adopts theory 69 §4. Under
  that decision, offers come from the display: every legal binding of
  visible carriers to a step type's ports, with every response of its
  template.
- The declared instrument in `translation.json`:
  - `slot-fill` is "pick: one visible value; drops: the slot the step
    fills";
  - the carriers are number-card, digit-cell, fraction-card,
    decimal-card, word-card, phrase-card, figure, option-chip,
    board-detent, row-gap and answer-slot. No tray or tile is among
    them.
- On the bank: how many of the ten digit types occur in each trace that
  uses `pv.compose`.
- The slip figures against Inkpen, Booth & Klawe (TR-96-20), read in
  full for review 2.

## Review 2's findings

| Finding | Status |
|---|---|
| X1 the 15% | Resolved. §5 says what the paper counts. It uses the drag drop errors (4.25 and 3.73 per child, about 6.6% and 5.8% on the stated unit assumption) |
| X2 bound at 44 px and per-template mapping | Resolved, with one correction (Y2). The bound states both premises, and the physical-size premise is listed as open. The mapping by template is right: board misses map to drop errors; one-cell slot-fill slips come from mis-picks |
| X3 `add.fact` and rule 7(d) | Resolved in principle. One template covers all ten types in every occurrence: the cell where a place is computed, a rack place otherwise. The one-tile trays of the constant types correctly fall to the field |

## Common-sense look: 47 + 38, column by column

Under the note's rule, the ones column goes like this:
1. drag 15 from `add.fact`'s tray (2 to 19) to a rack place;
2. drag 5 from `pv.ones`' tray (0 to 9) to the ones cell;
3. drag 1 from `pv.tens`' tray (its carries, 1 and 2) above the tens
   column.

The tens column's sum 8 is below 10, so the child drags 8 from
`add.fact`'s tray straight into the tens cell.

Each move on its own is what a designer would build. The screen as a
whole is not:
- every digit type in the item brings its own tray;
- on the bank, 65 of the 133 traces that use `pv.compose` have three
  to seven distinct digit types, so three to seven trays;
- the trays' values overlap: 5 is on the `add.fact`, `pv.ones` and
  `sub.fact` trays.

A designer would show one digit tray, plus the carry. Several
near-identical trays would confuse a child, and choosing a tray would
itself become a choice the traces do not contain.

## Findings

**Y1 (the tray template is new, and rule 7 is not yet shown for it).
Must fix.**

- **It is a new template.** The declared `slot-fill` picks "one visible
  value", a value already on the canvas (a product to copy). A tray of
  R_T tiles is a new carrier and a new template. Rule 6 requires both
  to be declared before candidates are compared. Declare them, with
  pick, drops, snap and effects, rather than presenting them as the
  existing `slot-fill`.
- **Rule 7(a) and (b) must be shown.** The picked and dropped carriers
  must decode to the step's input occurrences, and the table of
  alternatives must implement exactly the registered production.
  - In the tray template the pick is the *response*, not the inputs.
    The step's inputs can only be decoded from the destination cell.
  - That works where the cell's place fixes the inputs, as for
    `add.fact` at a column, whose inputs are that column's digits.
  - It is not shown for `pv.ones` and `pv.tens`, whose input is a sum
    sitting in a rack place. It is not shown for any occurrence dropped
    into a rack place either.
- **The several-tray screen must be settled.** Under theory 69 §4, offers
  are every binding of visible carriers. With one tray per type, a drop
  of "5" into the ones cell is an offer of several productions. Either
  show that the decoding still names one step and that the choice of
  tray poses no unrecorded decision, or give one shared tray.
- **A shared tray changes the evidence.** A shared tray is a different
  template from per-type R_T trays (0 to 19 for every type in the item).
  Its ranking e then follows from note 78 rule 4 on that tray. Compute
  it, or derive why per-type trays are needed.

**Y2 (the pick-up figure at 44 px). Correction.** §5 maps one-cell
slot-fill slips to Inkpen's pickup errors, "about 14 to 17% per trial".
Those figures pool both source sizes, 32 and 64 px.
- The same two premises bound the rate at 44 px by at most twice the
  pooled rate: about 34% for girls.
- That is still below 1/2, so the conclusion holds. State the bound,
  since it is the number the reported e would use.
- Hourcade et al. (2004) studied preschool children and adults. It
  supports only the qualitative premise that errors fall as targets
  grow. Say so.

## What a passing version needs

- Declare the tray carrier and template.
- Show rule 7(a)–(b) for every occurrence kind, or derive one shared
  digit tray and its evidence (Y1).
- State the pick-up bound at 44 px (Y2).

The rest of §§2 to 6 can then be adopted.
