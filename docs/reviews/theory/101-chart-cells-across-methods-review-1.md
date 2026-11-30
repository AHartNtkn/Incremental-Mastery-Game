# Theory review 1 of note 101: chart cells across an instance's methods (round 1, reader A)

**Verdict: fail (F1, F2; F3 is minor).** §1's main counts reproduce, and so
does the claim that four problems are refused. But the derivation does not
separate the options, so the A4 exit "decide, no ask" is not reached. The
note's lower bound ("no option meeting 7(a) draws fewer cells") rests on a
reading of rule 7(a) that the rule's own text does not give. On the bank, an
option the note does not list meets 7(a) as compile.ts decodes, builds all
four refused problems, and draws 163 cells where Rule C draws 303. Measured
on the same offers, the defect §1 attributes to the 9 compiling problems
never occurs in a reachable state.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 1 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Not read:** the other reader's review of this round. When I pulled to
  take a number, no review of note 101 was on main.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `e659a52d`. The grade 4 bank, `translation.json`, `tools/chart.py` and
  `interfaces/src/engine/compile.ts` are unchanged between `a394db06` (the
  note's measurement point) and `e659a52d`.
- **Declared question:** (1) does the derivation separate the options, so
  that a research note rather than a research ask is the right form
  (research-asks.md A4)? (2) Does §1's measurement reproduce on
  content/grade4?
- **Method:**
  - I read note 79 §§2, 2.1 and 2.2 in full, note 15 §7.18 rules 7 and 10
    (with note 79's application banner), and research-asks.md A4.
  - I read `compile.ts` `compileMethod` (signatures), the chart placement
    block and `enabled` (what is offered in a state), and grade 4's
    `tools/chart.py`.
  - I wrote
    [`101-chart-cells-across-methods-review-1-measure.py`](101-chart-cells-across-methods-review-1-measure.py)
    (run from the repo root with `.`). For each bank problem of a chart
    family that the record does not refuse, it places each trace's
    products by `chart.place_of` and the record's `rows`, numbers cells per
    trace as compile.ts does, and identifies steps by signature as
    `compileMethod` builds them. For each pair of distinct commits that
    share a cell, it tests whether some reachable state offers both. Under
    compile.ts `enabled`, that means some alive method holds each of them,
    their `inputs` and `after` closures are done, and every done commit
    lies in both methods.
  - I ran `npm run compile -- grade4 --family <f> --out <scratch>` for the
    11 families of the 13 problems.

## Checked (holds)

- **108 chart problems, 41 with more than one stored method.** Reproduced.
- **0 shared commits whose traces give them different rows.** Reproduced.
- **114 cells that hold two or more distinct commits, in 13 problems.**
  Reproduced, in the same 13 problems.
- **Which problems compile.** All 9 that the note names compile
  (`area_perimeter` 2 items, `angle_missing` 1, `mul_then_add` 4,
  `rect_perimeter_units` 1, `round_test` 6, `whole_times_test` 6,
  `sum_times` 2, `larger_perimeter` 2). The four others are refused with
  "is one commit, but its traces put it in … and …": both `closest_left`
  problems, `MCAS-2025-38` (`equiv_test`) and `MCAS-2024-40`
  (`estimate_total`).
- **The largest growth.** In `MCAS-2024-40`, column 2's working row goes
  from 5 cells to 22 under O2.
- **O2 meets 7(a) and the leak test.** Under O2 each distinct commit has
  its own cell, so a drop on a cell names one step in every state. The
  counts are maxima over Θ, so note 79 §2.2's leak argument carries over.
- **O3 is not available.** I agree, for the reason §2 gives.

## Findings on the question

**F1. The derivation does not separate the options. The lower bound in §3
is false on the bank, and an unlisted option meets 7(a) with fewer cells.**

- §3 says: "Any option that meets 7(a) has at least one cell per distinct
  commit in each (column, row), since two distinct commits that share a
  cell break it." From that it concludes that "no option meeting 7(a) draws
  fewer cells".
- Rule 7(a) asks that the carriers "decode to the step's input occurrences"
  and that every free reader be sound "on all legal configurations".
  Decoding happens in a state. Two commits that share a cell break 7(a)
  only if some legal configuration offers both. Commits that no reachable
  state offers together, and that no play commits together, can share a
  cell without breaking it.
- Measured with compile.ts's own `enabled`, 303 pairs of distinct commits
  share a cell across the 13 problems. Only 1 pair can be offered in the
  same state: `MCAS-2025-38`, column 1, working cell 2, two
  `pv.term_tens` commits on `number-field`. That problem is already refused.
- **O4, not listed:** a shared commit takes one cell, and two distinct
  commits share a cell only when no single trace holds both and no
  reachable state offers both. A greedy assignment in first-occurrence
  order (the script, section "d") gives every distinct commit a cell under
  this rule. It needs 163 cells in the 13 problems' affected (column,
  row)s, which is the per-trace lower bound O1 already draws. Rule C needs
  303. O4 builds all four refused problems. `MCAS-2024-40`'s column 2 keeps
  5 working cells, where Rule C needs 22. O4's counts are maxima over Θ, so
  the leak argument holds for it as it does for O2.
- So 7(a) and the leak test do not separate O2 from O4, and §3 cites no
  other text that does. A4's second exit needs the derivation to separate
  every option, so "decide, no ask" is not shown.
- Texts that might separate them, none of which the note argues:
  - Note 79 §2: "Each cell is bound to one production on the column's
    inputs, so which product it holds is public." Under O4 one cell can
    hold products of different productions, and different templates, in
    different methods of one instance. On the bank, 12 shared-cell pairs
    are `slot-fill` against `tile-to-cell`. Under O2, within one instance,
    each cell holds one product. But O2's index is a rank across
    productions within a (column, row), so across Θ it does not bind a cell
    to one production either. That has to be shown for whichever option
    this clause is used to select.
  - O4's conflict relation depends on what a state offers. Once note 69 §4
    offers acts from every legal binding, the relation could grow. O2 does
    not depend on it. That is an argument from robustness, and it needs a
    sourced objective before it can rank the options.
- **For a pass:** list O4 (and any other assignment that is sound per
  state) and evaluate it. Either derive the separation from a stated text,
  showing that O2 meets that text and O4 does not, or go on to A5 with
  the unseparated comparison. Correct §3's lower bound to what 7(a) gives.

**F2. The defect §1 reports for the 9 compiling problems does not occur in
any reachable state.**

- §1 says: "In the 9 problems that compile, the two commits belong to
  different methods, so while both methods are alive a drop on that cell
  can decode to either step." Its parenthesis adds: "(Whether both are
  offered in the same state was not measured; 7(a) asks that a cell decode
  to one step, so the shared cell is a defect either way.)" §3 counts the
  114 cells against O1.
- Measured: in those 9 problems, 55 pairs of distinct commits share a cell,
  and 0 of them can be offered in the same state: in every pair, one
  commit is offered only after some commit that the other's methods do not
  hold, or after the other itself.
- 7(a)'s soundness is "on all legal configurations", so a cell that decodes
  to one step in every reachable state meets it (F1). "A defect either
  way" is not a reading the rule gives. Decision 2026-11-26 "Review
  findings are measured defects" asks that a defect be shown on the stored
  work, and here the measurement shows none.
- What O1 does fail on the bank is the 4 refused problems. That alone does
  not single out O2 (F1).
- **For a pass:** report the offered-together count. Drop the 114 cells as
  a 7(a) defect of O1 in the compiling problems, or show a reachable state
  where a drop decodes to two steps.

**F3 (minor). Two of §1's numbers do not reproduce as worded, and the
measurement script is not stored.**

- "Shared commits whose traces give them different cells … 51". I find 25
  distinct commits in the same 4 problems. These have 86 occurrences, of
  which 50 are later occurrences placed in a cell other than the commit's
  first. Between them they need 30 extra cells. None of these counts is 51,
  and the closest, 50, counts occurrences, not commits.
- "The 13 problems' affected (column, row)s grow from 150 to 289 cells". I
  find 163 to 303. My definitions are: affected means a (column, row) that
  holds a cell with two distinct commits; before is the most products in
  that (column, row) in one trace; after is the instance's distinct
  products there. The increase is nearly the same (+140 against +139), and
  `MCAS-2024-40`'s 5 to 22 reproduces.
- The note names no script, so I cannot tell which definition differs.
- **For a pass:** state what "51" counts, and fix the noun or the number.
  State the definitions behind 150 and 289, or correct them, and store the
  script (or cite this one).

