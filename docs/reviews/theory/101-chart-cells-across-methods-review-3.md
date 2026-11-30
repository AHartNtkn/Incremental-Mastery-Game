# Theory review 3 of note 101: chart cells across an instance's methods (round 2, reader B)

**Verdict: fail (W1; W2 is minor).** Round 2 fixes everything round 1 of
this reader found:
- §1's numbers now reproduce, and `measure.py` reproduces them.
- The 7(a) bound is now per state.
- O4 is listed.
- O4 keeps keys and rows, so review 2's V3 no longer applies.

But §3 separates O2 from O4 by "note 79 §2.2's adopted count", and that
count is not in note 79 or in the decision that adopts it. Both texts say
"maxima over the certified Θ" of the products that land in a (column,
row). They do not say whether those products are a trace's or an
instance's, which is the question the note opened with. The reading §3
calls adopted is chart.py's docstring, written for one trace. Read per
parameter, the note's own text counts an instance's products, which is
O2's count. Rule C′ itself departs from the per-trace count over Θ (§5).
So the derivation does not yet reach A4's second exit.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", reading
  round 2 as one of its two independent readers (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", and note 97's GG.
- **Read:** round 1's reviews 1 (reader A) and 2 (mine), as the brief
  asks.
- **Not read:** the other reader's round 2 review. None was on main when
  I took this number.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  and [`101-measurements/measure.py`](../../theory/101-measurements/measure.py),
  both at `06534ba8`.
- **Declared question:** (1) does §3's separation of O2 from O4 by note
  79 §2.2's count hold? (2) Does `measure.py` reproduce §1 and §3?
- **Method:**
  - I read note 79 §§2, 2.1 and 2.2, note 15 §7.18 rules 7, 10 and 11, and
    research-asks.md A4.
  - I read decision 2026-11-26 "Column digits are committed at their
    chart cell; acts after a wrong commit are graded on their actual
    inputs" and chart.py's docstring.
  - I read compile.ts's offers (`enabled`, lines 311–346), to check the
    co-offer model against them.
  - I ran `measure.py` from the repository root at `06534ba8`. I compared
    its output with my own round 1 script, which is independent: its own
    signatures, closures and co-offer test.

## Checked (holds)

- **`measure.py` reproduces every number in §§1 and 3.**
  - 107 problems, 41 with more than one method.
  - 4 refused problems, the same four.
  - 114 shared cells in 13 problems, and 53 conflicting pairs, all in the
    4 refused problems.
  - Cell totals: O1 551, O2 691, C′ 551. In the shared (column, row)s:
    163, 303 and 163.
  - MCAS-2024-40's column 2 working row: O2 22, C′ 5.
  - 0 compiling problems whose cells C′ changes.

  My round 1 script gives the same 25, 114, 13, 163 and 303. It also
  finds 0 co-offered pairs in the 9 compiling problems. My earlier 549
  for O1 used bank-aggregated rows, and the note uses the record's rows,
  so that difference is not a discrepancy.
- **The co-offer model matches compile.ts.** compile.ts offers a step when
  it is not done, its `deps` and `after` are done, and it lies in an
  alive method (line 323). A commit removes from `alive` the methods that
  lack it (line 345). So two steps can be offered together exactly when
  their closures lie in the intersection of some two methods that hold
  them, which is §4's test.
- **The withdrawn claims are withdrawn.** These are 51, the 7(a) defect
  in the 9 compiling problems, and the lower bound of one cell per
  distinct commit.
- **O4 meets 7(a), the leak test and rule 10's reserved places, and so
  does O2.** I agree that these rules do not separate them.
- **Note 79 §§2 and 2.1's "one product" sentences do not select O2.**
  The first two points under that heading hold: no option binds a cell to
  one production across Θ, and each sentence states its purpose. I did
  not find a reachable state where O4 shows a gesture or product that
  the commits made so far do not determine.

## Findings

**W1. The "adopted count" that §3 separates by is chart.py's reading,
not note 79's text or its decision. The text, applied to an instance,
gives O2's count, and Rule C′ departs from the per-trace count anyway.
O2 and O4 are not separated.**

- §3 says the count is "the maximum over the family's certified Θ of the
  products that land there". It then says that `Tally` "reads this as 'the
  most products that land there in one worked solution over Θ' (its
  docstring). This is the adopted count." From that: "O4 keeps it. O2
  replaces it."
- **The governing texts do not say "in one worked solution".**
  - Note 79 §2.2: "the number of cells, is the **maximum over the
    family's certified Θ** of the products that land there under the rows
    above."
  - Decision 2026-11-26 "Column digits are committed at their chart
    cell": "the cell counts per column and row are maxima over the
    certified Θ". The decision text is the authority (CLAUDE.md, "The
    binding rules").
  - The maximum is taken over Θ, the parameters. At one parameter, an
    instance with several methods has, in a (column, row), all of its
    distinct products landing there. That is O2's count, not O4's.
  - The note's own question says "Every rule there is stated for one
    worked solution". A per-worked-solution reading is one way to extend
    the rule to several methods. It is not what the adopted text says.
- **A constructor's docstring cannot settle what its rule means.** Rule
  12 (note 56) makes `Tally` the function that implements note 79 §2.2's
  rule. When the rule is silent, the function's behaviour is not a
  source for the rule. That reverses the order the rule sets.
  - `Tally` was written and reviewed when the question of instances with
    several methods had not been raised.
  - The docstring's "in one worked solution" is the one-trace case of
    either reading.
  - "Reviewed with the record" shows the record was built by the
    function. It does not show that the function's multi-method behaviour
    was adopted.
- **Rule C′ does not keep the per-trace count either.**
  - §5: "Over Θ it can give more, wherever a shared commit forces a later
    index." So O4's count over Θ is C′'s own maximum index plus one, not
    "the most products … in one worked solution".
  - On the bank the two agree: 551 = 551. That is a measured fact about
    107 problems. It does not show that O4 keeps the count while O2
    replaces it.
  - Both options replace the one-trace count with a new rule for
    instances with several methods: O2 by distinct products, O4 by
    colouring conflicts. Neither is the adopted text.
- **What this leaves.**
  - O2 and O4 both meet every governing rule the note cites (7(a), rule
    10, the leak test).
  - They differ in cell count (O4 fewer: 163 against 303 in the shared
    (column, row)s) and in how a cell maps to products: one product per
    cell in an instance under O2, the method the player keeps under O4.
  - A count difference ranks them only under an objective that prices
    cells, such as fit on the canvas (G11) or §6's legibility. The note
    sources none. Round 1 set fit aside as "gate G11's to report".
  - A4's second exit needs the derivation to separate the options, and
    it does not yet.
- **For a pass:**
  - Drop "this is the adopted count", or source it from a governing
    text.
  - Separate O2 from O4 with a sourced objective that ranks cell count
    or legibility, and show it ranks them. Note 15 §7.18 rule 11's
    criteria, or G11's fit, if either prices cells.
  - Otherwise name the unknown and go on to A5.

**W2 (minor). The rule is greedy, but §3 frames the bound as the
chromatic number. Assignments are not all equal under the note's own
criterion, so "nothing ranks them" does not hold.**

- §3 says: "The least count that 7(a) allows is … the chromatic number of
  the conflict graph". "What O4 leaves free … Nothing ranks them, so the
  assignment is canonical: first occurrence, … the lowest free index."
- First-fit in a fixed order can use more colours than the chromatic
  number. Over Θ, a later instance's order of first occurrence could make
  C′'s index exceed both the least colouring and O1's per-trace count.
- §3's separation (W1) rests on keeping the count low. On that ground, a
  least colouring ranks above first-fit wherever they differ. Then the
  choice among assignments is not free, and the canonical order is not
  neutral.
- On the bank, first-fit attains the per-trace lower bound in every
  (column, row) (551 = 551), so nothing measured is affected.
- **For a pass:** either take the least count in the rule, or say that
  first-fit can exceed it and why that is accepted. Either way, state
  that whatever ranks the options also ranks the assignments.
