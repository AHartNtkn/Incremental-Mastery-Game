# Theory review 5 of note 101: chart cells across an instance's methods (round 3, reader A)

**Verdict: fail (H1, H2).** Round 3's comparison of counts is right. Rule
C″'s count is at most O2′'s in every (column, row) of every instance, by
construction, and `measure.py` reproduces every number in §3. But the
strict half of the weak dominance rests on a search term the declared
durations box does not have. The box says in its own record that it has
no term for locating a destination, and so did note 78's review 2. Under
the box as declared, O2′ and O4 tie. Separately, the note's own script
shows that the renumbered-key option draws fewer cells than C″ at 5
commits. §2 drops that option without a reason the objective gives. So C″
is not shown to be weakly dominant over every option.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 3 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Not read:** the other reader's review of round 3. There was none on
  main when I pulled to take a number. I read reviews 1 to 4 as the brief
  asks: 1 and 4 are mine, and 2 and 3 are reader B's from earlier rounds.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `a612204a`, with
  [`101-measurements/measure.py`](../../theory/101-measurements/measure.py).
- **Declared question:** is §3's weak dominance under study minutes (O4,
  as Rule C″, against O2′) a valid separation, which A4's second exit
  needs? Does `measure.py` reproduce it?
- **Method:**
  - I read note 79 §§2–2.2, and note 15 §7.18 rules 7, 10 and 11 with
    their amendments.
  - I read note 78 §4 and §7, note 80 §3.1, note 81 §1, research-asks.md
    A4, and note 78's review 2, M4 and "What a passing version needs".
  - I read grade 4's `procedure/durations.json` (`box` and `sources`).
  - I ran `measure.py` at `a612204a` and read the code that the round 3
    diff adds to it.

## Checked (holds)

- **`measure.py` reproduces §1 and §3.**
  - 107 problems, 41 of them with more than one method. 4 refused.
  - 25 distinct commits with two or more cells, and 0 shared commits with
    different rows.
  - 53 conflicting pairs: 10, 38, 1 and 4 in the refused problems, and
    none elsewhere.
  - First-fit and the least colouring both give 551 cells, against 691
    under O2′. In the shared (column, row)s: 163 against 303.
  - Family cells over the 43 families: 484 under O2′ against 359 under C″.
    C″ draws fewer in 11 families and more in none. The script asserts
    that C″ is at most O2′ in every (column, row).
  - Commits whose gesture targets their cell: 193 fewer, 195 equal, 0
    more (388 in all).
  - 0 problems that build today change cells.
- **The inequality, over Θ.** In each (column, row) of an instance, the
  least colouring of the conflict graph uses at most as many colours as
  there are vertices. Both families' counts are maxima of these
  per-instance counts over Θ. So C″'s count is at most O2′'s for every
  Θ, not only for the bank.
- **The least colouring and its canonical choice.** `least` searches k
  upward from a trace clique's size, and assigns the first colour that
  fits, in first-occurrence order. That gives the lexicographically least
  assignment among those with the fewest colours, as Rule C″ states.
- **The cited rules tie, as §3 says.** Rule 11's criteria compare
  templates, the options change none, and 7(a), the leak test and rule 10
  hold for both.

## Findings on the question

**H1. The strict part of the dominance uses a destination-search term
that the declared durations box does not have. Under the box as declared,
O2′ and O4 tie.**

- §3 says: "The durations box prices locating as serial search with a
  positive per-item slope, shared by the player (note 78 §4; note 80
  §3.1 …)". It then counts "the cells drawn in the commit's (column,
  row)" as the items searched to locate the destination cell.
- Grade 4's box (`content/grade4/procedure/durations.json`) has these
  terms:
  - `commit:drag`: M + P + B + P + B, with "no distance term" (note 80
    §3.1);
  - the per-template `commit:entry` terms;
  - `extra_options`;
  - `sentences`.
- None of them grows with the number of destinations. The box's own
  source line says so: `extra_options` is "UNSOURCED as an upper bound:
  it has no term for locating a destination that grows with the number
  of destinations (note 78 review 2 M4)". Note 78's review 2 ("What a
  passing version needs") names "a sourced lower bound on locating a
  destination among m" as an input the box lacks.
- What the cited notes price is this:
  - Note 78 §4 bounds locating a value on a board.
  - Note 80 §3.1 splits the locate term into "finding the carrier among
    the item's response carriers, and finding the value on it".
  - Both are searches among responses. Neither counts the cells a drop
    can land on. In note 80's tray commit, the drop "on the cell" carries
    no search term.
  - So the slope is sourced (Wolfe 1998; Hornof & Kieras 1997), but its
    use for destination cells is the note's own extension, and the box
    has not declared it.
- Without the term, no box term depends on how many chart cells are drawn
  (the box declares P with no distance term). So every commit takes the
  same time under O2′ and O4, for every operator vector. The 193 strictly
  cheaper commits are not given by the declared model.
- Note 81 §1 is no help here. It prices interface rules a template
  demands, and it says knowledge "such as where a digit is written, is the
  skill itself and is not counted".
- What does hold is a weaker statement. Under every box that adds a
  destination term non-decreasing in the cells drawn, O4 is never slower.
  It is strictly faster where the term is strictly increasing and the
  counts differ. Under the declared box the two tie.
- Choosing by "never worse under any admissible extension of the model"
  is a decision rule. Neither the note nor the texts it cites state it. A4
  separates options on the objective as declared. A tie under the
  declared objective is A4's first exit or A5. Note 78 rule 2 and note 80
  rule 6 both quantify over the operator vectors of the declared box, not
  over boxes.
- **For a pass, either:**
  - add a sourced destination-locating term to the durations box through
    its stage (note 44; the gap note 78 review 2 M4 recorded), and then
    run the comparison under it; or
  - state and source the decision rule that selects by dominance over
    extensions of the box; or
  - take A4's first exit or A5.
- In every case, correct §3's statement that the box prices this search.

**H2. A renumbered-key option with the least colouring is neither
dominated by C″ nor dominates it, and §2 drops renumbering without a
reason from the objective. The script's renumbered comparison also mixes
two bases of rows.**

- §2 sets aside renumbering ordinals per instance (round 1's Rule C)
  because it changes rows: 36 occurrences, one of them from answer to
  working with no `copy` in its trace. It adds that "No rule asks for it,
  and it is not needed for any option here". Under round 3's objective,
  an option is set aside by its cost, not because no rule asks for it.
- **O5, not listed:** renumbered keys and their rows, with Rule C″'s least
  colouring. I measured it against C″ with my check script,
  [`5STEM-check.py`](101-chart-cells-across-methods-review-5-check.py). The script is `measure.py`
  with the checks appended, run from the repo root with `.`. Both options
  are measured on rows recomputed over the bank by `Tally`'s rule.
  - O5 draws 353 cells and C″ 348.
  - At commits whose gesture targets their cell, C″ draws fewer cells in
    the commit's row at 28 commits, the same at 344, and more at 16.
  - So under the note's own search term the two are unseparated. Neither
    weakly dominates the other.
  - Whether O5's row changes add `copy` commits is a further minute cost.
    It may decide the comparison, but the note does not price it.
- **The script's renumbered line mixes bases.** `measure.py` prints that
  C″ draws more cells than renumbered O2 at 5 commits and in 4 families.
  That compares C″ under the record's rows (over Θ) with O2 under rows
  recomputed over the bank. On one basis (both on bank rows), C″ is fewer
  at 203 commits, equal at 185 and more at 0. So that line is an artefact,
  and it is not evidence against C″. The note does not report the line.
- **For a pass:**
  - Evaluate the renumbered-key options (renumbered O2, and O5) under the
    same objective, with their rows and any `copy` commits they need, or
    give a sourced reason that excludes them.
  - Measure each comparison on one basis of rows.
