# Theory review 2 of note 101: chart cells across an instance's methods (round 1, reader B)

**Verdict: fail (V1, V2, V3).** The note is right that a commit two
methods share needs one cell, and that O1 leaves 4 problems unbuilt. But
the derivation does not separate O2 from a narrower option. §3's premise
is that two distinct commits sharing a cell break rule 7(a). That holds
only when both can be offered at the same state. On the bank, no such
pair in the 9 problems that compile today can be offered at a common
state. So "no option meeting 7(a) draws fewer cells" is not shown, and
A4's second exit is not reached as written. Two of §1's numbers do not
reproduce. §3's cost is measured under the record's current rows, not
under the rows Rule C itself produces, and those rows differ.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", one of the
  two independent readers of round 1 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", and note 97's GG (two generalist readers).
- **Not read:** the other reader's review of this round. None was on
  `origin/main` (`95f4176`) when I wrote this review. When I pushed,
  reader A's review had landed as review 1 (`327d2c0`), so this one is
  review 2. I saw only that commit's subject line, after this review was
  written and committed, and have not opened its files.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `e659a52d`. It is unchanged at `95f4176`. `content/grade4` and
  `interfaces/src` are unchanged between the note's `a394db06` and
  `e659a52d`.
- **Declared question:** (1) does §3's derivation separate the options,
  so that a note rather than a research ask is the right form
  (research-asks.md A4)? (2) Does §1's measurement reproduce on grade 4?
- **Method:**
  - I read note 101 in full, note 79 §§2, 2.1 and 2.2, note 15 §7.18
    rules 7 and 10 (with note 79's banner on rule 10), and research-asks.md
    A4.
  - I read `content/grade4/procedure/tools/chart.py`, the chart branch of
    `interfaces/src/engine/compile.ts` (lines 254–292), `compileMethod`'s
    signature (lines 104–145), and the chart-cell drop in
    `interfaces/src/render/ItemView.tsx` (lines 171–185).
  - I placed every trace's products with `chart.place_of` and the record's
    `families.<f>.rows`, gave each the rank in its column and row within
    its trace, and identified each step by its signature as
    `compileMethod` builds it. I checked my signatures against compiled
    output: they are equal on all 24 compiled items of the 9 families
    below.
  - I ran `interfaces/scripts/compile_items.ts grade4 --family <f> --out
    <scratch>` on the 11 families of §1's 13 problems, in a worktree at
    `e659a52d`.
  - For "can both be offered at one state", two commits X and Y can be
    offered together iff some methods M_X ∋ X and M_Y ∋ Y have the
    dependency closures of X and Y (inputs and `after`) inside M_X ∩ M_Y.
    Every committed step must lie in each alive method, and an offered
    step's dependencies must be committed. compile.ts's extra `after` on
    answer cells can only remove offers, so this over-counts co-offers.

## Checked (holds)

- **114 cells holding two or more distinct commits, in 13 problems.**
  Reproduced, with the same 13 problems.
- **0 shared commits whose traces give them different rows.** Reproduced.
- **4 problems refused, 9 of the 13 built.** Reproduced by running the
  compiler. `closest_left` (both problems), `estimate_total` (MCAS-2024-40)
  and `equiv_test` (MCAS-2025-38) refuse with "is one commit, but its
  traces put it in …". `area_perimeter`, `angle_missing`, `mul_then_add`,
  `rect_perimeter_units`, `round_test`, `whole_times_test`, `sum_times`
  and `larger_perimeter` compile.
- **The 41 multi-method problems.** Reproduced.
- **The largest growth, 5 to 22 working cells.** Reproduced:
  MCAS-2024-40, column 2.
- **O3 is unavailable.** A shared commit is one product, and while both
  methods are alive there is one display.
- **A shared commit needs one cell, and O1 refuses it.** This is right.
  O1 fails for the 4 refused problems.
- **The leak argument carries over** to any option whose counts are
  maxima over Θ, since every cell is drawn from the start.
- **Order within a (column, row) under O2.** I found no text in note 15
  §7.18 or note 79 that ranks one order over another.

## Findings

**V1. §3 does not show that O1's shared cells break rule 7(a), or that
any option meeting 7(a) needs a cell per distinct commit. An option with
fewer cells meets 7(a) and is not evaluated, so A4's second exit is not
reached.**

- §3 says: "A cell holding two distinct commits that can both be offered
  names two steps." Then: "Any option that meets 7(a) has at least one
  cell per distinct commit … since two distinct commits that share a cell
  break it." The second sentence drops the first one's condition, "that
  can both be offered". §1 says the condition "was not measured" and calls
  the shared cell "a defect either way".
- Rule 7(a) asks that the carriers "decode to the step's input
  occurrences" and that free readers be sound "on all legal
  configurations". A drop is decoded at a state. The renderer decodes a
  chart-cell drop among the moves offered now (`ItemView.tsx:182`, `os.find`
  over the current offers). A cell that two commits share, but that only
  one of them can take at any state, decodes to one step at every state.
- **Measured, the 9 problems that compile today:** 55 pairs of distinct
  commits share a cell, and none can be offered at a common state. In
  every pair the two commits depend on steps of different methods, so
  committing either one's prerequisites kills the other's method. A
  method's own products always get distinct cells, so no play ever
  commits both.
- **Most of those pairs are not decoded by the cell at all.** 50 of the
  55 are `number-board`, `number-field` or `slot-fill` commits. For a
  board, note 79 §2.1 says the cell is "the board's effect, not a step".
  The decoding is by the board the digits are dropped on. Only 5 pairs are
  `tile-to-cell`, whose cell decodes (MCAS-2025-4: 3, MCAS-2026-32: 1,
  NYSTP-2026-44: 1), and none of the 5 is co-offered.
- **Co-offered pairs exist only in the 4 problems compile.ts already
  refuses.** Under per-trace numbering there, 53 pairs are co-offered,
  34 of them involving `tile-to-cell`: `closest_left` 10 and 4,
  `estimate_total` 38, `equiv_test` 1. So the defect §1 calls "the
  defect the refusals point at" is not shown in any problem that builds
  today. 114 counts cells, not 7(a) failures.
- **The unevaluated option (call it O4).** Number per instance, as Rule C
  does, so that a shared commit has one cell. But let distinct commits
  share a cell when no reachable state offers both, for example by
  numbering per trace with shared commits pinned to their first cell.
  O4 meets 7(a) on every co-offered pair above. Its counts are maxima
  over Θ, so the leak argument holds as it does for O2. It draws no more
  cells than O2, and on the bank fewer: in the 9 compiling problems it
  keeps today's counts.
- **What would separate O2 from O4.**
  - §3's cost argument cuts toward O4. The note sets it aside as "gate
    G11's to report, not a reason to share cells". Against O4 it is a
    reason, unless some rule ranks the two.
  - §6's legibility concern cuts the same way. "A player of method B sees
    working cells that only method A fills" is larger under O2.
  - Against both stands note 79 §2's "Each cell is bound to one
    production on the column's inputs, so which product it holds is
    public". §2.1's premise for tile-to-cell is also relevant: "the
    destination cell is the reserved place of exactly one product
    occurrence". Under O4 a shared cell is the reserved place of products
    of different methods, possibly of different productions. If these
    sentences are a requirement rather than a description of the
    one-trace case, they decide for O2 without 7(a). The note neither
    quotes nor reads them.
- **For a pass:**
  - Correct §3's claim that O1 fails 7(a): it fails only where two
    commits sharing a cell can be offered at one state. Measure that,
    and state the result as above.
  - Evaluate O4 against O2. Either derive the separation from a
    governing text, quoting it (note 79 §§2, 2.1, or rule 10's reserved
    places), or name the remaining unknown and go on to A5.
  - Until then, the note's claim that "the derivation in §3 separates
    the options" (A4, second exit) is not shown.

**V2. Two of §1's numbers do not reproduce, and one row's population is
off by a problem.**

- **"Shared commits whose traces give them different cells: 51, in 4
  problems."** The 4 problems reproduce. The count does not under any
  unit I tried:
  - 25 distinct commits: `closest_left` (GEN) 10, MCAS-2024-40 10,
    MCAS-2025-38 1, NYSTP-2026-19 4;
  - 86 occurrences of those commits;
  - 61 occurrences beyond the first cell of each;
  - 50 occurrences whose cell differs from the commit's first
    occurrence;
  - 114 pairs of traces that disagree.

  The note does not say what it counts. "Shared commits" reads as
  distinct commits, which gives 25.
- **"Chart problems: 108."** 108 bank problems are in families whose
  `layout_id` is `chart`. One of them is in `square_side`, which has no
  `chart` or `rows` in the record. compile.ts refuses it ("is laid out on
  a chart, but the record has no chart and rows for it"), and §1's script
  cannot place its products. 107 are measured. The script's description,
  "a chart family the record does not refuse", does not exclude it,
  since `square_side` is not in `refused`.
- **"The 13 problems' affected (column, row)s grow from 150 to 289
  cells."** I take a (column, row) as affected when one of its cells
  holds two or more distinct commits. Under O1 its count is the most
  products one trace puts there. Under O2 its count is the distinct
  products there. That gives **163 to 303**. The largest case, 5 to 22,
  reproduces. The record's family counts for the same (column, row)s
  total 232. The note does not define "affected" or the O1 count.
- **For a pass:** state each count's unit and population, and correct
  51, 108, and 150 to 289, or give the script so the numbers can be
  reproduced.

**V3. Rule C renumbers ordinals, so it changes keys and rows. §3's cost
and its "Rows stay a function of the key" are evaluated under the old
rows, and Rule C creates an occurrence that needs a `copy` its trace
lacks.**

- Under Rule C, a product's ordinal counts the distinct products of its
  production in its column across all of the instance's methods. Method
  B's products move to higher ordinals, for example `closest_left`'s
  `sub.fact` in column 1 moves from ordinal 0 to 6. Rows are computed
  per key over Θ (note 79 §2.2: answer row "if `pv.compose` reads it at
  every parameter of Θ where it occurs"). So a new key set gives new rows.
- §1 and §3 place products by "the record's `rows`", which certify.py
  made under per-trace keys. The 150 to 289 figure is O2's numbering
  under O1's rows, not Rule C's outcome.
- **Measured like for like on the bank.** I computed both rows from bank
  traces by the Tally rule: O1 with `chart.place_of` keys, Rule C with
  instance keys. 36 occurrences in 10 problems, across 8 families, change
  row:
  - 35 go from working to answer, in `angle_missing`, `closest_left`,
    `equiv_test`, `estimate_total`, `larger_perimeter`, `mul_then_add`,
    `rect_perimeter_units` and `sum_times`. All are read by `pv.compose`.
    These no longer need the `copy` that note 79 §2.2 asks for in the
    working row.
  - 1 goes from answer to working: MCAS-2025-29a, trace 0, key
    (1, `add.fact`, 3). `pv.compose` reads that step directly, and the
    trace has no `copy` from it. Under note 79 §2.2, an occurrence that
    `pv.compose` reads "under a key it reads only sometimes" waits in the
    working cell, and its `copy` is a trace change for the grade 4 trace
    review.
- Over all 107 measured problems, per-instance cell totals go from 549
  (O1, per-trace maxima, O1 rows) to 691 (Rule C's distinct products,
  Rule C rows).
- §3's "a key that two methods read differently falls to the working row
  with its `copy`, which §2.2 already provides" covers a shared commit.
  §1 measures 0 of those. It does not cover the renumbering, which is
  where the row changes come from.
- **For a pass:**
  - Measure Rule C's cost under Rule C's keys and rows.
  - State that the rule changes rows, in both directions.
  - Report the MCAS-2025-29a occurrence, or whatever certify.py's rows
    over Θ give, as a missing `copy` for the grade 4 trace review.
  - Say in §5 that certify.py's rows, not only its counts, change when
    `place_of` changes.
