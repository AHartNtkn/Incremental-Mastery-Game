# Theory review 14 of note 101: chart cells across an instance's methods (round 9, reader A)

**Verdict: fail (N1; N2 is minor).** Round 9 resolves review 12's M1, M2
and M3. It records the cell dimension as tied under the adopted model,
reads A1 and A6 per item so that today's assignment keeps running wherever
it is valid, states that `mul_then_add`'s method mix is not a pending
decision, and lists the banner on note 78 §2. One gap remains. Where O1 is
not valid (the four refused problems, and wherever else over Θ), every
valid option ties under the adopted model, and no status quo item exists.
The only reason the note gives for the least colouring over O2′ or
first-fit is the destination-term argument of §3, which the adopted model
does not price. A ground in the note's own A1 and A6 reading is available,
but the note does not state it. Two sentences also still say C″ wins rule
11's tie-break.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 9 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Read:** reviews 1 to 13. Review 13 is reader B's review of round 8,
  a past round.
- **Not read:** the other reader's review of round 9. There was none on
  main when I pulled to take a number.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `bc550c49`. `measure.py` is unchanged since round 6.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule? That is, the cells tied under the
  adopted model, today's assignment running where valid (A1, A6), Rule
  C″'s least colouring elsewhere, Rule K, and the banners.
- **Method:**
  - I read the round 8 to round 9 diff, and §§3, 4, 5 and 7 in full.
  - I read research-asks.md A1, A4 and A6.
  - I searched the note for the withdrawn tie-break claim.

## Checked (holds)

- **The cell tie.** `construct._code` holds no cells, and note 35's order
  is withdrawn. Under the adopted model O2′ and C″ draw the same responses
  and commits. So the objective ties on cells, which is A4's first exit
  for that dimension.
- **Today's assignment runs where it is valid.**
  - A1 defines the status quo as "the option that runs now and keeps
    running if nothing is learned". A6 maps "not determined" to it.
  - Wherever O1's per-trace assignment is valid, it uses as many indexes
    as one trace's commits in the (column, row). That is the trace
    clique's size, a lower bound, so it is a least colouring.
  - So Rule C″'s new clause ("the per-trace assignment … is taken when it
    is one of them") keeps every problem that builds today unchanged. On
    the bank that is 103 problems (`measure.py`: 0 changed).
- **`mul_then_add`.** The method mix is player behaviour (rule 9), so no
  source the project may use ranks the two keyings. Trace keys standing
  there, not waiting, follows.
- **Rule K, and the locate term.** Unchanged from round 8, and checked in
  review 12.
- **The banner.** §5 lists one on note 78 §2's L, pointing to §7.

## Findings on the question

**N1. Where O1 is not valid, the note gives no ground under the adopted
model for the least colouring over O2′ or first-fit.**

- Rule C″: "The fewest indexes are used. … Otherwise the lexicographically
  least one is taken". §7: "Only where O1 cannot build … does Rule C″'s
  least colouring decide."
- §3, "What is left free", gives the reason for the fewest indexes:
  "First-fit can use more colours, which cost minutes under the argument
  above, where L prices cells". §7 now settles that L does not price
  cells. So under the adopted model that reason gives nothing, and
  first-fit, the least colouring and O2′ tie at these instances.
- The A1 and A6 reading does not reach these instances directly. O1 runs
  nothing there, so no item there has a status quo to keep.
- **A ground the note's reading does give.** A (column, row)'s count is
  the maximum over the family's Θ, and every instance draws all of its
  cells from the start (note 79 §2.2). So the assignment chosen at a
  refused instance sets the cells drawn on every item of the family,
  including the items that build today. Then:
  - O2′ at `MCAS-2024-40` would raise `estimate_total`'s column 2 working
    row from 5 cells to 22, and change the display of every
    `estimate_total` item O1 builds.
  - The least colouring never needs more indexes than any valid
    assignment, so it changes those displays least. On the bank it
    changes them not at all: 163 cells against 163 in the shared (column,
    row)s, the same per-instance counts as O1.
  - So keeping the status quo of the family's building items, the note's
    own per-item reading of A1 and A6, selects the fewest indexes.
  - Which of several least colourings is taken is then free, and the
    canonical choice the note states covers it.
- The note does not make this argument. §3 still rests the count on the
  conditional term.
- **For a pass:** state the ground for the fewest indexes under the
  adopted model (the one above, or another sourced one). Say that §3's
  minutes argument applies only if L comes to price cells.

**N2 (minor). Two sentences still say C″ wins rule 11's tie-break, which
§7 withdraws.**

- §3: "Under the adopted model they tie, and §7 applies rule 11's
  tie-break."
- §7, "What runs": "O2′ ties with C″ and loses rule 11's tie-break."
- §7's cell paragraph says: "Rule 11's tie-break does not separate them …
  Round 8's appeal to note 35's order is withdrawn". Two live statements
  disagree (CLAUDE.md: "Never leave two live versions").
- **For a pass:** replace both with what §7's cell paragraph says (tied,
  and today's assignment runs where valid).
