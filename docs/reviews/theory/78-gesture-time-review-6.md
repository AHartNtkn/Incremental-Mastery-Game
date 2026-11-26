# Theory review: note 78, the time a gesture takes, in choosing drag or entry (review 6)

**Verdict: pass, with one correction to the note (V1). One finding is
for the grade 4 owner, not the note (V2).** Review 5's U1 to U6 are
answered.

The new boards pass the common-sense look. Rule 5 cannot run until the
certify stage records each type's result set, which the note says.
Reviewer: the thread that wrote reviews 1 to 5, not note 78 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `028f9fa`
([note 78](../../theory/78-gesture-time-in-template-selection-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §7 against note 15 §7.18 rules 6 to 11 and the resolution of problem
  38 §5. That section says a build is chosen from "a declared menu of
  carrier, layout and interface templates", and calls its priorities
  "declared design conventions".
- The table's provenance (§7.1):
  - the certificates' `largest_result`;
  - the bank's results;
  - the commit dates of the certificates and the families.
- Whether each item labelled "declared" or "chosen" could have been
  derived (coordinator's request).

## Review 5's findings

| Finding | Status |
|---|---|
| U1 R_T not recorded | Answered. §7.1 names the tools that will record `results` (grade4-tools), and labels the table a lower bound from draws |
| U2 ranking e of 0 | Resolved. Types with one result keep rule 8's law for ranking |
| U3 N chosen | Resolved. The layout is labelled chosen, and the capacity 0 to 199 follows from it (but see V1) |
| U4 padding inside the span | Resolved. The detents are R_T itself, at place-value positions |
| U5 literature | Resolved. The R_T restriction is stated as a declared convention. The studies motivate it; they don't establish it |
| U6 open questions opened | Resolved. Note 79 holds them |

## Are the "declared" labels hiding derivable choices?

- **The ranking blind law (rule 4).** Rule 6 lists "the able and blind
  response laws" among the instrument's declarations, so declaring one
  is legitimate. No rule fixes which law to use, so there is nothing to
  derive it from. The label is right.
- **Sizing the board to R_T.** This is derived: by dominance, every
  extra detent adds locate time and no evidence. Right.
- **The layout.** It is labelled a chosen convention (rule 6), but most
  of the choice can be derived (V1).

## Common-sense look at the resulting boards

These are boards a designer could ship:

- `add.fact` shows 2 to 19 as two short rows.
- `scale.one_interval` shows its six values, like chips.
- `mul.fact` shows the 31 products where a hundred chart puts them. That
  resembles a times-table product chart.
- Single-value steps go to typing.

The board shows only a type's possible results, which is a fixed
property of the type, never of the instance, so it leaks nothing.

The column digits are the one place where any board still looks wrong.
That is note 79's question, and its review 1 finds that the sources
mostly settle it.

## Findings

**V1 (most of the layout choice can be derived). Correction.**
- The resolution of problem 38 §5 puts layouts in the declared menu
  that rule 11 selects from.
- Between rows of ten (0 to 149) and hundred charts side by side (0 to
  199), rule 11 itself picks the charts. Its "most types assigned a
  drag" criterion counts `ang.read` and `ang.count_degrees` (up to 180),
  which only the charts can hold. So that comparison is derived, not
  chosen. Say so.
- Against a 29-wide grid that draws only R_T, the charts tie on every
  rule 11 criterion for grade 4. The selection would then fall to its
  canonical-encoding tie-break.
- The note's reason for the charts (each digit names one coordinate) is
  a locate-time argument. Under §2 it would be a dominance, like the
  sizing in §7.3, if digit-reading were sourced as no slower than the
  row-start search of §4. It is not sourced.
- So keep "chosen" for that last step only, and state why it beats the
  tie-break.

**V2 (stale certificates). For the grade 4 owner (grade4-tools), not
the note.**
- **Two types exceed their certified maximum.** The bank's results go
  past every certificate's `largest_result` for two types:
  - `rel.arrays`: 60 on the bank against 50 certified;
  - `cnt.prev`: 10,499 on the bank against 9,949 certified.
- **The certificates are older than the families.** They were last
  committed at 19:21 on 2026-11-26. The families and catalog changed at
  20:20. `pipeline.py status grade4` shows `certify` not run.
- **What this breaks.** The certificates no longer certify the declared
  parameter set (§7.18 rule 12). Any R_T or board built from them is
  wrong until the certify stage is re-run through the pipeline.
- **What else waits on it.** Note 78's table, and note 77's step 1,
  which reads the certified support.

## What adoption needs

Rules 1 to 5 can be adopted, with V1's wording. Applying rule 5 waits
on two things: the certify stage recording `results` (§7.1), and V2's
re-run.
