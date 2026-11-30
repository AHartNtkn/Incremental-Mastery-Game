# Theory review 15 of note 101: chart cells across an instance's methods (round 9, reader B)

**Verdict: fail (CC1; CC2 is minor).** Round 9 answers what review 13
found. It withdraws the appeal to note 35 and grants that `_code` does
not separate C″ from O2′. It then turns to research-asks.md A1 and A6:
the status quo runs where the comparison is not determined. That is the
right governing text for an undecided dimension. But the note applies it
as "today's per-trace assignment keeps running, because O2′ would change
the cells of items that build today". In 7 of the 11 families where O2′
and C″ differ, Rule K changes the keys, so those items' cells change
either way. Where the status quo cannot run (the refused problems), the
note picks "the fewest indexes" with no text that prefers fewer cells
once cells are unpriced. So the choice of C″ over O2′ is still not
derived where it matters.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", one of the
  two independent readers of round 9 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", and note 97's GG.
- **Read:** reviews 1 to 13. I read reviews 11 and 12 (reader A, rounds
  7 and 8) now.
- **Not read:** the other reader's round 9 review. None was on main
  when I wrote this review. Reader A's landed as review 14 (`5f633ad`)
  just before I pushed. My commit `2b84921` overwrote that file by
  mistake. `review-14.md` is restored to reader A's text, and this
  review is review 15. I saw only reader A's commit subject, after this
  review was written, and have not opened the file.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `bc550c49`. `measure.py` is unchanged.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule?
- **Method:**
  - I read the round 9 diff against round 8 in full.
  - I read research-asks.md A1 and A6 as the note quotes them.
  - I read `procedure/construct.py` `_code` and `joint_best`.
  - From `measure.py`'s output and review 10's check I took two lists:
    the families where O2′ and C″ give different cells (the 13 problems'
    families), and the families Rule K moves to instance keys.

## Checked (holds)

- **The tie on cells.** Under the adopted model, O2′ and C″ have the same
  commits and responses. `_code` holds modes, templates and layout ids,
  so it gives both the same code. Round 8's note 35 argument is
  withdrawn.
- **Where O1 builds, its per-trace assignment is a least colouring.** One
  trace's products in a (column, row) form a clique, so the least count
  is at least the per-trace maximum. O1 uses exactly that many indexes,
  so where it is valid it is least. Rule C″'s new clause, "the per-trace
  assignment … is taken when it is one of them", is well defined.
- **Rule K and `mul_then_add`.**
  - The 7 families take instance keys on copies per play.
  - `mul_then_add`'s keyings differ only by the method followed. A method
    mix is player behaviour, which no research ask may supply (CLAUDE.md
    rule 9). So trace keys stand.
- **The banner on note 78 §2's L** is listed in §5.

## Findings

**CC1. The status-quo argument for C″ over O2′ does not hold where they
differ. In 7 of the 11 families where they give different cells, Rule K
changes the keys and rows, so the per-trace cells that "run now" do not
keep running. And where O1 cannot build, choosing "the fewest indexes"
has no governing text once cells are unpriced.**

- §7: "O1 runs now. Wherever its per-trace assignment is a valid least
  colouring … the assignment keeps running. Only where O1 cannot build …
  does Rule C″'s least colouring decide. O2′ would change the cells of
  items that build today without anything learned that favours it. So it
  does not run."
- **Where O2′ and C″ differ.** They differ only in instances whose cells
  are shared by distinct commits. On the bank these are §1's 13
  problems, in 11 families:
  - `closest_left`, `equiv_test`, `estimate_total`, `angle_missing`,
    `larger_perimeter`, `sum_times`, `rect_perimeter_units`;
  - `area_perimeter`, `mul_then_add`, `round_test`, `whole_times_test`.
- **Rule K moves the first seven to instance keys.** In those families,
  keys, rows and counts change for every item, building ones included.
  §5 says the instance-keyed families "change rows and counts". So the
  cells that "run now" in those families do not keep running under
  either option. "O2′ would change the cells of items that build today"
  is true of C″ there as well.
  - Under instance keys, the per-trace rank in the new rows is a new
    assignment. It is not "the option that runs now" (A1).
  - The status quo, read as the items' current displays, decides only in
    the other four families: `area_perimeter`, `mul_then_add`,
    `round_test` and `whole_times_test`.
- **A reading that might hold, but that the note does not state.** A1's
  status quo could be read at the level of the rule, not the display:
  the rule now running is "each product's rank in its (column, row)
  within its trace", whatever the keys are. Under that reading, keeping
  that rule where it is valid is the status quo, in any keying. If that
  is the intended reading, the note has to say so and drop the
  display-based reason. It must also show that the per-trace rule is
  valid under instance keys in the 7 families. Under new rows, a shared
  commit can get two cells or conflicting commits can share one, as
  under O1 in the four refused problems.
- **Where the status quo cannot run, "fewest" is not given.**
  - In the four refused problems, and in any (column, row) where the
    per-trace rule is invalid, the note takes "the fewest indexes" and
    then the lexicographic least.
  - Under the adopted model cells are unpriced, and the note says
    nothing prefers fewer of them. "If a source ever prices the number of
    cells … this dimension is reopened."
  - O2′ also builds these problems, and neither option is the status
    quo there. A6 maps "not determined" to the status quo, and here the
    status quo refuses. So what picks the least colouring over O2′ is not
    stated.
  - On the bank this matters most in `closest_left`. Both of its problems
    are refused today, so no item of that family builds under the status
    quo. O2′ and C″ give 11 against 6 working cells in a column there
    (NYSTP-2026-19).
- **A link the note could use.** Cell counts are per family, as maxima
  over Θ. So a refused instance's assignment sets the display of every
  item in its family. Where a family has items that build today and keep
  their keys, the fewest indexes keep those items' counts, and O2′ would
  raise them. That is a status-quo argument through the family count. But
  on the bank, every family with a refused problem (`closest_left`,
  `equiv_test`, `estimate_total`) moves to instance keys. So the link
  does not reach them unless the rule-level reading above is adopted.
- **For a pass:**
  - State the reading of A1's status quo that is used (display or rule)
    and apply it consistently with Rule K. If it is the rule, show that
    the per-trace rule is valid in the 7 instance-keyed families, or say
    where it is not.
  - Give the governing reason for taking the fewest indexes where the
    status quo cannot run, or say that O2′ and C″ are both undominated
    there and record what picks one.

**CC2 (minor). Two sentences still state what round 9 changed.**

- §7, "What runs": "O2′ ties with C″ and **loses rule 11's tie-break**."
  The paragraph above it now says the tie-break "does not separate them".
- §5: "the **4** instance-keyed families change rows and counts". Rule K
  now gives instance keys in 7.
- **For a pass:** correct both. CLAUDE.md: "Never leave two live
  versions."
