# 101. Chart cells across an instance's methods

**Status:** research (Claude, item compiler thread, 2026-11-30); round 2, awaiting review. Round 1 (reviews 1 and 2) failed it: rule 7(a) is a per-state condition, so §3's lower bound did not follow, and an option with fewer cells was left out. Round 2 measures what 7(a) gives, adds that option (O4), and separates the options by note 79 §2.2's count. Governs: a product's cell in a chart family when an instance has more than one worked solution (note 79 §2.2); interfaces/src/engine/compile.ts chart placement; grade 4 procedure/tools/chart.py (`Tally`'s counts) and its callers in certify.py and prove.py. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 79 §2.2 keys each chart product by (column, production, its ordinal among
that production's products in the column), and gives each (column, row) "the maximum over the
family's certified Θ of the products that land there". Every rule there is stated for one worked
solution. An instance with several stored methods has one display, because the session keeps every
method alive until a commit leaves it. A commit that two methods share is one commit with one product
(compile.ts identifies a commit by its signature). Which cell does each product take, and how many
cells does a (column, row) get?

The grade 4 thread asked for this as a research ask. §3 separates the options, which is
research-asks.md A4's second exit ("decide, and record the derivation as Claude's research note").
The two round 1 reviews are the test of that claim.

## 1. What is measured

The script is [101-measurements/measure.py](101-measurements/measure.py), run from the repository
root at main 95f4176 or later. Its docstring states the population, the signature rule and the
co-offer test, which is the one review 2 states.

**Population.** 107 problems: the bank problems of the families whose record has the chart layout,
a chart and rows, and is not refused. `square_side` has the chart layout but no chart record, and
compile.ts refuses it for that reason. 41 of the 107 have more than one stored method.

**Today's placement (O1).** compile.ts gives each product the rank of its key's row within its own
trace, so the cell index is per trace.

| Quantity, under O1 | Value |
|---|---|
| problems where a shared commit gets two cells (compile.ts refuses) | 4: `closest_left` ×2, `estimate_total` (MCAS-2024-40), `equiv_test` (MCAS-2025-38) |
| distinct commits with two or more cells | 25 (review 2's count; round 1's "51" did not say its unit and is withdrawn) |
| shared commits whose traces give them different rows | 0 |
| cells holding two or more distinct commits | 114, in 13 problems |
| pairs in those cells that a trace holds together or one state offers together | 53, all in the 4 refused problems; 0 in the 9 problems compile.ts builds |

Round 1 called the 114 shared cells a defect of the 9 problems that build. That was wrong (reviews 1
F2 and 2 V1). Rule 7(a) asks that a drop decode "to the step's input occurrences" on all legal
configurations, and ItemView decodes a chart-cell drop among the moves offered now. In those 9
problems no state offers two commits that share a cell, so every drop decodes to one step. The only
defect O1 has is in the 4 problems it refuses.

## 2. The options

- **O1, status quo.** Number per trace. A commit with two cells refuses the problem.
- **O2 (round 1's Rule C).** Number per instance, one cell per distinct commit. Ordinals are also
  renumbered per instance, which changes keys and so rows (review 2 V3: 36 occurrences in 10 problems
  change row on the bank, one of them from answer to working with no `copy` in its trace).
- **O3.** One chart per method. Not available: a shared commit is one product in one cell, and while
  two methods are alive there is one display.
- **O4 (reviews 1 and 2).** Keep the keys and rows as they are. A shared commit takes one cell, and
  two distinct commits may share a cell only when they **do not conflict**. They conflict when one
  trace holds both, or when one reachable state offers both.

## 3. Derivation

**What 7(a) gives.** At each (column, row), two commits that conflict need different cells. Commits
of one trace conflict, because a play that follows the trace commits both and each needs its own
cell. Commits that can be offered together conflict, because a drop on a shared cell would decode to
two steps. Commits that do neither can share a cell: at every state at most one of them can take it,
so the drop decodes to that one. The least count that 7(a) allows is therefore the chromatic number
of the conflict graph on the (column, row)'s commits. It is at least the most products any one trace
puts there, which is O1's count.

**Both O2 and O4 meet 7(a), the leak test and rule 10's reserved places.**
- Both give a shared commit one cell, so both build the 4 refused problems.
- Both counts are maxima over Θ, so the display is drawn in full from the start. Note 79 §2.2's
  argument carries over: the initial display depends only on the family and the givens' digit
  counts, and each later display differs from it only by committed products and by gestures that
  follow committed decisions.
- In both, every product has an empty place reserved from the start.

So these rules do not separate them.

**The text that separates them is note 79 §2.2's count.** That count, carried into note 15 §7.18
rule 10 by note 79's adoption, is "the maximum over the family's certified Θ of the products that
land there". The construction that implements it, chart.py's `Tally`, reviewed with the record,
reads this as "the most products that land there in one worked solution over Θ" (its docstring).
This is the adopted count.
- **O4 keeps it.** On the bank, O4's construction (§4) gives exactly O1's counts: 551 cells over the
  107 problems, and 163 in the 13 problems' shared (column, row)s. It changes no cell of any problem
  compile.ts builds today.
- **O2 replaces it** with a count of distinct products per instance: 691 cells, and 303 in those
  (column, row)s (MCAS-2024-40's column 2 working row goes from 5 to 22). It also changes keys and
  rows (V3).

Round 1 gave 7(a) as the reason for that replacement, and 7(a) does not require it. No other text
does either, so the adopted count stands.

**Note 79 §§2 and 2.1's "one product" sentences do not select O2.** Note 79 §2 says "Each cell is
bound to one production on the column's inputs, so which product it holds is public". §2.1 says "the
destination cell is the reserved place of exactly one product occurrence, so it names the step".
Read for several methods, these could seem to ask for O2. Three facts say they describe one trace
and its purpose.
- **No option binds a cell to one production across Θ.** compile.ts's index ranks a (column, row)'s
  products across productions (`used` counts per (column, row), compile.ts chart branch). O2's index
  does the same. So which production a given cell holds varies over Θ under the status quo and under
  O2, as review 1 notes. The sentence cannot be a requirement that only O4 fails.
- **Each sentence states its purpose in its own clause.** "So it names the step" is 7(a)'s decoding,
  which O4 meets at every state (above). "So which product it holds is public" is met when the
  product a cell takes follows from the givens and the player's own commits. Under O4 it does: a
  cell shared by commits of two methods takes the product of whichever method the player's commits
  have kept alive, and no state offers both.
- **Note 79 already lets a cell's gesture follow the committed state.** An answer cell takes tiles
  after "carry" and a dragged value after "no carry" (§2.2 (ii)). A cell under O4 that one method
  fills by `slot-fill` and another by `tile-to-cell` (12 such pairs on the bank, review 1) takes its
  gesture the same way. At any state it takes the gesture of the one step it can take then, if
  there is one, and that step follows from the commits already made.

**What O4 leaves free** is which non-conflicting commits share a cell when more than one assignment
meets the count. Nothing ranks them, so the assignment is canonical: first occurrence, traces in
stored order, each commit taking the lowest free index. That is the order compile.ts already uses
for a shared commit's size (decision 2026-11-30 "A commit's size is held per occurrence").

## 4. Rule

**Rule C′ (chart cells across methods).** In a chart family, keys and rows are as note 79 §2.2 and
`place_of` give them, per trace. A product's cell index is assigned per instance, walking the stored
traces in order and each trace's steps in order. On its first occurrence, each distinct commit takes
the lowest index in its (column, row) that no commit it conflicts with already holds. A later
occurrence takes the same cell. Two commits **conflict** when one trace holds both, or when some
methods A ∋ X and B ∋ Y contain the dependency closures (inputs and `after`) of both X and Y in
A ∩ B and neither depends on the other. That is when one state can offer both. A state's done set
is a set of signatures, so a wrong response in a test does not change it. A (column, row)'s count is
the maximum over the family's Θ of the indexes Rule C′ uses there, plus one.

A shared commit whose traces give it different rows is still refused (0 on the bank).

## 5. Where it lands

- **`interfaces/src/engine/compile.ts`.** The cell index is computed by Rule C′ from the problem's
  methods, using the session's own dependency data (`deps`, `after`, the methods' commit sets), in
  place of the per-trace count. The refusal for one commit in two cells goes. A refusal for an index
  at or above the record's count stays.
- **grade 4 `tools/chart.py`.** `Tally.add` takes an instance's traces and counts by Rule C′, so the
  record's counts are Rule C′'s. `place_of`'s keys and the rows do not change. certify.py and
  prove.py call `Tally.add` once per instance. The record is rebuilt by the translate stage. On the
  bank this gives the same counts as now. Over Θ it can give more, wherever a shared commit forces a
  later index. The grade 4 thread makes this change.
- **note 79 §2.2.** A banner on "Counts computed over Θ" pointing here, for instances with more than
  one method.

## 6. What stays open

- **Which method a cell belongs to is not shown before the commits decide.** Under O4 a column's
  working cells serve whichever method the player follows. Whether that is legible is a question for
  G11 and the playtest. This note does not settle it.
- **The conflict relation follows the session's offers.** If note 69 §4's bindings let a state offer
  more acts, more pairs conflict and the counts grow. Rule C′ is computed from the same dependency
  data the session uses, so it follows such a change. It does not anticipate one.
