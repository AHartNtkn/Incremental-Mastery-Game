# Theory review 4 of note 101: chart cells across an instance's methods (round 2, reader A)

**Verdict: fail (G1; G2 and G3 are minor).** Round 2 fixes what round 1
got wrong. It reads 7(a) per state, adds O4, and measures co-offers, and
its numbers reproduce. But the separation of O2 from O4 in §3 does not
hold. §3 says O4 "keeps" note 79 §2.2's adopted count and O2 "replaces"
it. By the note's own §5, Rule C′ also replaces that count over Θ. It
equals the count only on the bank. The count is also a one-trace text,
the same kind of text §3 sets aside when it is the "one product"
sentences. What is left is that O4 draws fewer cells, and the note
sources no objective that ranks fewer cells. So A4's second exit is still
not shown.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 2 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Not read:** the other reader's review of round 2 (review 3). It was
  pushed while I pushed this one, so this one is review 4. I saw only its
  commit subject in `git log`, after this review was written and
  committed, and I have not opened the file. I read round 1's reviews 1 (mine)
  and 2, as the brief asks.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `06534ba8`, with
  [`101-measurements/measure.py`](../../theory/101-measurements/measure.py).
- **Declared question:** (1) does §3's separation of O2 from O4 by note 79
  §2.2's adopted count hold, so that A4's second exit is reached? (2) Does
  `measure.py` reproduce §1 and §3?
- **Method:**
  - I read note 79 §§2–2.2, note 15 §7.18 rules 7, 10 and 11 (with their
    amendments), and research-asks.md A4.
  - I read grade 4's `tools/chart.py` (`Tally`), certify.py's solve
    (`solve_all`, so Θ instances carry every method), compile.ts's chart
    branch and `enabled`, and ItemView.tsx's chart-cell `drop`.
  - I ran `measure.py`. I also ran a copy of it that prints the conflicting
    pairs per problem.
  - Round 1's script,
    [`101-chart-cells-across-methods-review-1-measure.py`](101-chart-cells-across-methods-review-1-measure.py),
    gives the two §1 rows that `measure.py` does not print.

## Checked (holds)

- **§1's population.** 107 problems, 41 of them with more than one method.
  `square_side` has no chart record.
- **§1's table.**
  - 4 refused problems.
  - 25 distinct commits with two or more cells, and 0 with different
    rows. Round 1's script gives both. `measure.py` gives neither (G3).
  - 114 shared cells.
  - 53 conflicting pairs. By problem: `GEN-closest_left` 10,
    `MCAS-2024-40` 38, `MCAS-2025-38` 1, `NYSTP-2026-19` 4, and 0 in each
    of the 9 problems that build.
- **§3's numbers.**
  - 551 cells under O1, 691 under O2 and 551 under C′. In the shared
    (column, row)s: 163, 303 and 163.
  - `MCAS-2024-40` column 2: 5 cells against 22.
  - 0 problems that build today change cells under C′.
- **The reading of 7(a).** ItemView decodes a chart-cell drop among the
  moves offered now (`os.find` over `byTemplate`). So a cell that never
  has two of its commits offered at one state decodes to one step.
- **O2 and O4 both meet 7(a), the leak test and rule 10's reserved
  places, as §3 argues.**
- **Rule 11 does not rank them.** Its criteria and its amendments (notes
  78, 80, 81) select templates over joint tuples. None of them is a count
  of chart cells.

## Findings on the question

**G1. §3's separation by "the adopted count" does not hold. What is left is
that O4 draws fewer cells, and no sourced objective ranks that.**

- §3 says: "O4 keeps it" (note 79 §2.2's count, read as `Tally`'s "the
  most products that land there in one worked solution over Θ"), and "O2
  replaces it". This is the only step that separates the options. §3 says
  7(a), the leak test and rule 10 do not.
- **O4 does not keep that count over Θ, by the note's own §5.**
  - Rule C′'s count is "the maximum over the family's Θ of the indexes
    Rule C′ uses there, plus one".
  - §5 says that over Θ this "can give more, wherever a shared commit
    forces a later index".
  - So Rule C′ also replaces the per-worked-solution count. It changes
    `Tally.add` to take an instance and count by C′, and it drops
    compile.ts's refusal.
  - That C′ equals O1 on the bank (551 and 163) is a measured fact about
    the bank. It is not a property of the option. The note itself calls the
    bank a proxy for Θ (§6).
  - So "keeps against replaces" is not a difference in kind. Both options
    change the count, and they differ in how many cells they draw.
- **The text used is a one-trace text, and §3 treats such texts
  inconsistently.**
  - The question says that every rule of note 79 §2.2 "is stated for one
    worked solution".
  - §3 sets aside note 79 §2's "each cell is bound to one production" and
    §2.1's "exactly one product occurrence" on the ground that they
    "describe one trace".
  - It then uses §2.2's count, which is stated for one worked solution in
    the same way, to decide the case of several methods.
  - Its reading of the count comes from `Tally`'s docstring. That
    docstring describes the per-trace construction built before this case
    was raised. Under note 56 a construction implements its rule. Its
    comment cannot extend the rule to a case the rule does not state.
  - If one-trace texts do not reach the multi-method case, the count does
    not select O4. If they do, the one-product sentences have to be
    weighed too, and §3's argument that they do not select O2 then has to
    be made against the reading that the count gets.
- **What remains is fewer cells (163 against 303 on the bank).** research-asks.md
  A4's second exit needs the derivation to separate the options on the
  objective.
  - Neither note 15 §7.18 nor note 79 ranks chart layouts by cell count.
    Rule 11 ranks templates and does not price cells.
  - A ranking might come from a sourced cost. Two candidates are the
    inspected-items count of note 80 (iv), if it can be shown to apply to
    a drop's destination cells, and fit on the canvas (G11). The note cites
    neither and makes no argument from either.
  - Without one, O2 and O4 tie on every rule the note cites. That is A4's
    first exit (the objective does not rank the options here) or A5, not
    the second.
- **For a pass:** separate O2 from O4 on a sourced objective that ranks
  them on Θ, not on the bank alone. Show that it applies to chart cells.
  Or take A4's first exit or A5. Drop "keeps the adopted count" as the
  reason.

**G2 (minor). Rule C′ is a greedy assignment, and §3 states its minimum as
the chromatic number.**

- §3 says "the least count that 7(a) allows is … the chromatic number of
  the conflict graph". Rule C′ assigns indexes first-fit, in first
  occurrence order.
- First-fit can use more colours than the chromatic number. On the bank it
  uses none extra: C′'s 163 equals O1's per-trace count, which is a lower
  bound.
- Over Θ, the note gives no bound for the gap. So "O4" (the 7(a) minimum)
  and Rule C′ (what is built) can differ.
- **For a pass:** say that C′ is first-fit and is not claimed minimal, or
  bound its excess. This matters if G1 is answered by a cell-count
  objective.

**G3 (minor). `measure.py` does not print three of the values §1 states.**

- §1's table gives 25 distinct commits with two cells, 0 with different
  rows, and the split of the 53 pairs ("all in the 4 refused problems; 0
  in the 9"). `measure.py` prints none of these. It prints 53 only as a
  total.
- All three values hold (see Checked).
- §2 also says O2 renumbers keys and changes rows (review 2 V3). But O2's
  691 and 303 are counted under O1's keys and the record's rows
  (`o2n[cr]` with per-trace `cr`). Review 2's pass condition was to
  measure O2 "under Rule C's keys and rows". Neither count is.
- **For a pass:** have the script print the three values. Either measure
  O2 under its own keys and rows, or say that 691 and 303 are counted
  under O1's rows.
