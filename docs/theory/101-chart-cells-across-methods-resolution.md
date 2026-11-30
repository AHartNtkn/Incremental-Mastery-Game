# 101. Chart cells across an instance's methods

**Status:** research (Claude, item compiler thread, 2026-11-30); round 4, awaiting review. Rounds 1–3 (reviews 1–6) failed it. Round 4 takes research-asks.md A4's **first** exit (§7): under the declared durations box every option that builds the four refused problems ties, so the objective does not rank this decision. §3's comparison stands only as a conditional result, for a box with a destination term. Governs: a product's cell in a chart family when an instance has more than one worked solution (note 79 §2.2); interfaces/src/engine/compile.ts chart placement; grade 4 procedure/tools/chart.py. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 79 §2.2 keys each chart product by (column, production, its ordinal among
that production's products in the column), and gives each (column, row) "the maximum over the
family's certified Θ of the products that land there". Every rule there is stated for one worked
solution. An instance with several stored methods has one display, because the session keeps every
method alive until a commit leaves it. A commit two methods share is one commit with one product
(compile.ts identifies a commit by its signature). Which cell does each product take, and how many
cells does a (column, row) get?

The grade 4 thread asked for this as a research ask. Rounds 1–3 claimed A4's second exit. Round 4
withdraws that claim (§7).

## 1. What is measured

The script is [101-measurements/measure.py](101-measurements/measure.py), run from the repository
root. Its docstring states the population, the signature rule and the co-offer test (review 2's).
It prints every number below.

**Population.** 107 problems: the bank problems of the families whose record has the chart layout,
a chart and rows, and no `refused`. `square_side` has the chart layout but no chart record, and
compile.ts refuses it for that. 41 of the 107 have more than one stored method. 43 families.

**Today's placement (O1).** compile.ts gives each product its rank in its key's row within its own
trace, so the cell index is per trace.

| Quantity, under O1 | Value |
|---|---|
| problems where a shared commit gets two cells (compile.ts refuses) | 4: `closest_left` ×2, `estimate_total` (MCAS-2024-40), `equiv_test` (MCAS-2025-38) |
| distinct commits with two or more cells | 25 |
| shared commits whose traces give them different rows | 0 |
| cells holding two or more distinct commits | 114, in 13 problems |
| pairs sharing a cell that one trace holds or one state offers | 53: 10, 38, 1 and 4 in the 4 refused problems; 0 in the 9 that build |

Rule 7(a) asks that a drop decode "to the step's input occurrences" on all legal configurations, and
ItemView decodes a chart-cell drop among the moves offered now. So a cell that two commits share
breaks 7(a) only when one state offers both, and O1's only defect is in the 4 problems it refuses
(reviews 1 F2, 2 V1).

## 2. The options

Keys and rows stay as `place_of` and the record give them in every option below. Renumbering
ordinals per instance (round 1's Rule C) changes rows. On the bank, 36 occurrences change row, one of
them from answer to working with no `copy` in its trace (review 2 V3). No rule asks for it, and it is
not needed for any option here.

- **O1, status quo.** Cell index per trace. A commit with two cells refuses the problem.
- **O2′.** One cell per distinct commit of the instance in each (column, row).
- **O3.** One chart per method. Not available: a shared commit is one product in one cell, and while
  two methods are alive there is one display.
- **O4.** A shared commit takes one cell. Two distinct commits share a cell only when they do not
  **conflict**. They conflict when one trace holds both, or when one reachable state offers both.

## 3. Derivation

**What 7(a) gives.** Commits of one trace need different cells, since a play of that trace commits
them all. Commits that one state can offer together need different cells, since a drop on a shared
cell would decode to two steps. Any other pair may share a cell: at every state at most one of them
can take it. So a (column, row) of an instance needs at least the chromatic number of its conflict
graph, and O4 at its least is exactly that. O2′ gives every vertex its own colour, so O4's count is at
most O2′'s at every (column, row) of every instance, and so at every family's maximum over Θ. That
holds by construction over Θ, not only on the bank.

**The cited rules tie.**
- Both build the 4 refused problems, and both meet 7(a) at every state.
- Both meet rule 10's leak test. Their counts are maxima over Θ, so the display is drawn in full from
  the start. Note 79 §2.2's argument carries over: each later display differs from the first only by
  committed products, and by gestures that follow committed decisions.
- Both reserve an empty place for every product (rule 10).
- Rule 11's criteria tie. The options change no template, so the drag count, ranking e, fields,
  medium commits and visible sentences are the same. Grade 4 declares no certification cost.
- Note 79 §§2 and 2.1 say "each cell is bound to one production" and "the reserved place of exactly
  one product occurrence". These do not separate them. No option binds a cell to one production
  across Θ: compile.ts's index already ranks a (column, row)'s products across productions (review 1).
  And each sentence states its own purpose: "so it names the step" is 7(a), and "so which product it
  holds is public" is met by O4. Under O4, the product a cell takes follows from the givens and the
  player's own commits.

Round 2's appeal to "the adopted count" is withdrawn (reviews 3 W1, 4 G1). That count is a one-trace
text in the same way as the sentences above. Nothing in note 79 or note 15 §7.18 prices the number
of cells.

**What the binding objective would give, with a destination term (conditional; §7).** The course is planned in study minutes (note 15 §7.6
Proposition 8; note 44, the durations stage). Note 81 §1 uses the same objective to price what rule
11 left unpriced. A commit whose gesture targets its cell has the player locate that cell among the
cells drawn. That gesture is a tile dropped on the cell (tile-to-cell), a value dragged into it
(slot-fill), or a cell typed into (an entry template). **The declared durations box has no term for
that search.** Its `extra_options` source says so ("it has no term for locating a destination that
grows with the number of destinations", note 78 review 2 M4). Note 78 §4 and note 80 §3.1 price
searching among responses, not destinations (review 5 H1). So under the box as declared, O2′ and O4
tie at every commit. The rest of this paragraph holds only for a box with a destination term that
does not decrease with the number of destinations. With today's keys and rows:

- At every such commit of every instance, the cells drawn in the commit's (column, row) under O4 are
  at most O2′'s, because O4's family counts are at most O2′'s in every (column, row). So O4's worst-case
  inspected count is never higher, and its locate time is never longer, for every operator vector of
  the box.
- On the bank it is strictly lower at 193 of the 388 such commit occurrences, and equal at the other
  195. O2′ draws 484 cells over the 43 families, against O4's 359. O4 draws fewer in 11 families and
  more in none.

Board commits put their product in the cell as an effect (note 79 §2.1). They search the board, not
the cells, so they do not change this comparison.

So, under such a term, O2′ never saves a minute against O4, and it costs minutes at some commits.
Renumbered keys with the least colouring (O5, review 5 H2) is mixed against C″ on one basis of rows:
C″ draws fewer cells at 28 targeted commits and more at 16. O5 also moves an answer-row occurrence to
the working row in MCAS-2025-29a with no `copy` in its trace, so it needs a trace change. Even with a
destination term, C″ against O5 is not determined without that term's form and a price for the
`copy` commits O5 adds.

This is weak dominance, not note 80's rule 6. Rule 6 makes a template infeasible only when it is
slower at every required commit, and it compares templates, not layouts. Here the objective ranks
two constructions of the same cells, which rule 11 never reaches, before the canonical tie-break. The
tie-break "orders encodings, not players" (note 78 §7). Note 81 placed its criterion at the same point
for the same reason.

**What is left free, and how it is fixed.**
- **The count.** It is the least colouring, not first-fit. First-fit can use more colours, which
  cost minutes under the conditional argument above (reviews 3 W2, 4 G2). On the bank, first-fit and the
  least colouring both give 551 cells, the same as O1.
- **Which least colouring.** Several may exist, and they cost the same under any destination term, so the choice is
  canonical: the lexicographically least assignment in first-occurrence order, traces in stored order.
  That is the order compile.ts already uses for a shared commit's size (decision 2026-11-30 "A
  commit's size is held per occurrence"). On the bank it changes no cell of any problem compile.ts
  builds today.

## 4. The candidate rule (not adopted; §7)

**Rule C″ (chart cells across methods).** In a chart family, keys and rows are as note 79 §2.2 and
`place_of` give them, per trace. In each (column, row) of an instance, the instance's distinct
products there take indexes as follows:
- **Conflicting commits take different indexes.** Two commits X and Y **conflict** when one trace
  holds both, or when some methods A ∋ X and B ∋ Y hold the dependency closures (inputs and `after`)
  of both X and Y in A ∩ B, and neither depends on the other. That is when one state can offer both.
  A state's done set is a set of signatures, so a wrong response in a test does not change it.
- **The fewest indexes are used**, and among assignments that use the fewest, the lexicographically
  least one is taken, with products ordered by first occurrence and traces in stored order.

A later occurrence of a commit takes its cell. A (column, row)'s count is the maximum over the
family's Θ of the indexes used there. A shared commit whose traces give it different rows is still
refused (0 on the bank).

## 5. Where it would land, if adopted

- **`interfaces/src/engine/compile.ts`.** The cell index is Rule C″'s, computed from the problem's
  methods with the session's own dependency data (inputs, `after`, each method's commits), in place of
  the per-trace count. The refusal for one commit in two cells goes. The refusal for an index at or
  above the record's count stays.
- **grade 4 `tools/chart.py`.** `Tally.add` takes an instance's traces and counts by Rule C″. certify.py
  and prove.py call it once per instance. `place_of`'s keys and the rows do not change. The record is
  rebuilt by the translate stage. On the bank the counts are unchanged. Over Θ they can be larger
  where conflicts force it. The grade 4 thread makes this change.
- **note 79 §2.2.** A banner on "Counts computed over Θ", pointing here for instances with more than
  one method.

## 6. What stays open

- **Which method a cell belongs to is not shown before the commits decide.** Under O4 a column's
  working cells serve whichever method the player follows. Whether that is legible is a question for
  G11 and the playtest. The box prices search, not confusion.
- **The conflict relation follows the session's offers.** If note 69 §4's bindings let a state offer
  more acts, more pairs conflict and the counts grow. Rule C″ is computed from the same data the
  session uses, so it follows such a change. It does not anticipate one.
- **The least colouring is exact search.** Its graphs on the bank are small (at most 22 commits in a
  (column, row)). The search is bounded below by one trace's commits there, which form a clique. A
  larger Θ could make it slow. That would be a finding for the tool, not a reason to change the rule.

## 7. A4's first exit, and what runs meanwhile

**The two readings of the box (reviews 5 H1, 6).** Note 78 §2 writes a drag's time as
M + P₁ + B + P₂ + B + L, "where L is the time to locate the destination", and note 80 §3.1 prices
locating by serial search with a positive slope. Read that way (review 6), the model does price the
cells a drop lands on, and §3's weak dominance of C″ over O2′ holds within shared keys.
`durations.json` has no numeric entry for it and says so (review 5). Under that reading O2′ and C″
tie. The decision below does not depend on which reading holds.

**Keys are an option dimension, and the objective prices them (review 6 X1).** A product that
`pv.compose` reads directly but that sits in the working row needs a `copy` commit (note 79 §2.2;
decision 2026-11-26 "Column digits are committed at their chart cell"). That is a whole drag, priced
by the box. On the bank, of 494 directly read occurrences, today's keys leave 53 in the working row
(rows recomputed from the bank; 121 under the record's rows), and per-instance keys leave 19. So O5
saves about 34 whole commits on the bank, while C″ saves locate time at some commits (§3). Neither
dominates. Their totals need each family's study frequency, which comes from the course plan, and
the course plan is not fixed. That input is open, which is research-asks.md A2's exit: no ask is
built on an open input.

**The exit.** Every option that builds the four refused problems (O2′, O4 as C″, O5) meets 7(a),
rule 10 and every rule 11 criterion other than time equally. On time they are not ranked: under the
box as recorded they tie, and under note 78's L, C″ beats O2′ but is incomparable with O5 until the
course plan's frequencies exist (above). The binding objective, study minutes under the declared
box, also ties them, because the box has no destination term. research-asks.md A4: "The objective
is infinite, or ties, for every option at the operating point. Then the objective does not rank this
decision where the game runs. The pending decision becomes the objective itself for that regime."
Two inputs are pending. One is each family's study frequency in the course plan. The other is the
term the box already records as missing: how the time to locate a drag
or entry destination grows with the number of destinations on the screen. It belongs to the
durations stage, not to this note. Once the box has a sourced term, this note is re-evaluated: §3
then decides C″ against O2′, and C″ against O5 needs the term's form and the course plan's
frequencies.

**What runs meanwhile.** Rule 11's canonical tie-break settles a tie between builds (review 6 X2).
It does not settle this one. The options are a partial order, not a tie: O5 and C″ are incomparable.
Note 37 Q3's answer for a partial order is to "report the undominated feasible choices", and grade 4's
translate stage encodes templates and layout ids, not cell assignments, so it has no encoding to
break this with. Placing a study-time criterion inside rule 11 would be an amendment of rule 11, like
(iv) and (vi) (review 6 X2), and this note does not make one. Nothing decides, so the status quo runs (research-asks.md A1: the status quo
is "the option that runs now and keeps running if nothing is learned"). That is O1. compile.ts keeps
refusing a commit whose traces give it two cells, and the four problems stay unbuilt. The compiler
refuses a whole run on any refused problem, so these problems would block the interfaces stage for
every other grade 4 family. The record's own means of leaving a family out is `families[f].refused`
(decision 2026-11-30 "The interfaces stage builds no family the record refuses, and the gate report
lists it"). Whether to use it for `closest_left`, `equiv_test` and `estimate_total` until the box is
settled is grade 4's call on its record.

**What is settled here, and holds under any destination term.**
- 7(a) is a per-state condition: two commits may share a cell exactly when they do not conflict (§3).
- O1's only defect is in the four refused problems. The 114 shared cells elsewhere decode to one step
  at every state (§1).
- Any option that builds the four problems has at least the least colouring's count in each (column,
  row), and C″ attains it.
