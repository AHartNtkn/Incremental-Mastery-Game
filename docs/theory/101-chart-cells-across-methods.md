# 101. Chart cells across an instance's methods

**Status:** rule (Claude, item compiler thread, 2026-11-30; decision 2026-11-30 "Chart products across methods: keys by Rule K, cells by Rule C″ (note 101)"). Round 13 passed both readers (reviews 21 and 22) after rounds 1–12 failed (reviews 1–20). Cells by Rule C″: the per-trace rule keeps running wherever it is valid, and the least colouring decides where it is not. Keys by Rule K, per play, on copy commits: instance keys in 7 grade 4 families on the bank. Open, with their inputs named: `mul_then_add`'s keys (only a method mix could rank them), and a destination term for the durations box (§6). Governs: a product's cell and key in a chart family when an instance has more than one worked solution (note 79 §2.2); note 78 §2's L; interfaces/src/engine/compile.ts chart placement; interfaces/scripts/compile_items.ts; grade 4 procedure/tools/chart.py (`place_of`, `Tally`) and its callers in certify.py and prove.py.

**The question.** Note 79 §2.2 keys each chart product by (column, production, its ordinal among
that production's products in the column), and gives each (column, row) "the maximum over the
family's certified Θ of the products that land there". Every rule there is stated for one worked
solution. An instance with several stored methods has one display, because the session keeps every
method alive until a commit leaves it. A commit two methods share is one commit with one product
(compile.ts identifies a commit by its signature). Which cell does each product take, and how many
cells does a (column, row) get?

The grade 4 thread asked for this as a research ask. With today's keys the options are separated
(§7), so that is decided here, and so are keys wherever one keying dominates. Where the keyings
are mixed, the comparison waits on an open input (the family's draw over Θ), which is
research-asks.md A2's exit, so no ask is built for it yet.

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
| problems where a shared commit gets two cells (compile.ts refuses) | 4: `closest_left` ×2, `estimate_total` (estimate_total.5e616103), `equiv_test` (equiv_test.f740124d) |
| distinct commits with two or more cells | 25 |
| shared commits whose traces give them different rows | 0 |
| cells holding two or more distinct commits | 114, in 13 problems |
| pairs sharing a cell that one trace holds or one state offers | 53: 10, 38, 1 and 4 in the 4 refused problems; 0 in the 9 that build |

Rule 7(a) asks that a drop decode "to the step's input occurrences" on all legal configurations, and
ItemView decodes a chart-cell drop among the moves offered now. So a cell that two commits share
breaks 7(a) only when one state offers both, and O1's only defect is in the 4 problems it refuses
(reviews 1 F2, 2 V1).

## 2. The options

The options vary on two dimensions: which cells products share, and the keys. O1 to O4 keep the keys
and rows as `place_of` and the record give them. O5 renumbers ordinals per instance, which changes
rows: on the bank 36 occurrences change row (review 2 V3). The key dimension is priced by `copy`
commits and is weighed in §7.

- **O1, status quo.** Cell index per trace. A commit with two cells refuses the problem.
- **O2′.** One cell per distinct commit of the instance in each (column, row).
- **O3.** One chart per method. Not available: a shared commit is one product in one cell, and while
  two methods are alive there is one display.
- **O5 (review 5 H2, review 6 X1).** Ordinals per instance (round 1's keys), with O4's least colouring.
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

**What the binding objective would give if L priced the cells (it does not, under the adopted model: §7).** The course is planned in study minutes (note 15 §7.6
Proposition 8; note 44, the durations stage). Note 81 §1 uses the same objective to price what rule
11 left unpriced. A commit whose gesture targets its cell has the player locate that cell among the
cells drawn. That gesture is a tile dropped on the cell (tile-to-cell), a value dragged into it
(slot-fill), or a cell typed into (an entry template). Note 78 §2 names this term, L, "the time to locate the destination". `durations.json` has no entry
for it (note 78 review 2 M4; review 5 H1), and note 80 §3.1 counts responses only. §7 settles that
under the adopted model the cells are not priced. What follows is what a destination term would
give, with today's keys and rows, kept for when one is sourced:

- At every such commit of every instance, the cells drawn in the commit's (column, row) under O4 are
  at most O2′'s, because O4's family counts are at most O2′'s in every (column, row). So O4's worst-case
  inspected count is never higher, and its locate time is never longer, for every operator vector of
  the box.
- On the bank it is strictly lower at 193 of the 388 such commit occurrences, and equal at the other
  195. O2′ draws 484 cells over the 43 families, against O4's 359. O4 draws fewer in 11 families and
  more in none.

Board commits put their product in the cell as an effect (note 79 §2.1). They search the board, not
the cells, so they do not change this comparison.

So, if L priced the cells, O2′ would never save a minute against O4 and would cost minutes at some
commits. This holds only if L priced the cells. Under the adopted model they tie, and §7 says what
runs.
Keys (O5 against C″) are compared per family in §7.

This is weak dominance, not note 80's rule 6. Rule 6 makes a template infeasible only when it is
slower at every required commit, and it compares templates, not layouts. Here the objective ranks
two constructions of the same cells, which the grade 4 selection does not encode, before the
canonical tie-break. The
tie-break "orders encodings, not players" (note 78 §7). Note 81 placed its criterion at the same point
for the same reason.

**What is left free, and how it is fixed.**
- **The count.** It is the least colouring, not first-fit. First-fit can use more colours, which
  cost minutes under the argument above, where L prices cells (reviews 3 W2, 4 G2). On the bank, first-fit and the
  least colouring both give 551 cells, the same as O1.
- **Which least colouring.** Several may exist, and they cost the same under any destination term, so the choice is
  canonical: the lexicographically least assignment in first-occurrence order, traces in stored order.
  That is the order compile.ts already uses for a shared commit's size (decision 2026-11-30 "A
  commit's size is held per occurrence"). On the bank it changes no cell of any problem compile.ts
  builds today.

## 4. Rule

**Rule K (keys).** A chart family's keys are of one of two kinds. **Trace keys** are `place_of`'s
today: the ordinal counts a production's products in a column within one trace. **Instance keys**
count the instance's distinct products of the production in the column, first occurrence, traces in
stored order. Rows are note 79 §2.2's, computed over Θ from the family's keys. A **play** is an
instance with one of its stored methods. A family takes instance keys when, at every play over Θ,
instance keys need no more `copy` commits, and somewhere fewer. A `copy` commit is needed for a
product the method's `pv.compose` reads directly when it sits in the working row. Otherwise the
family takes trace keys. A family whose instances all have one method has the same keys either way.

**Rule C″ (chart cells across methods).** In a chart family, with the family's keys and rows, in each (column, row) of an instance, the instance's distinct
products there take indexes as follows:
- **Conflicting commits take different indexes.** Two commits X and Y **conflict** when one trace
  holds both, or when some methods A ∋ X and B ∋ Y hold the dependency closures (inputs and `after`)
  of both X and Y in A ∩ B, and neither depends on the other. That is when one state can offer both.
  A state's done set is a set of signatures, so a wrong response in a test does not change it.
- **The fewest indexes are used.** Among assignments that use the fewest, the per-trace assignment
  (each product's rank in its (column, row) within its trace, today's) is taken when it is one of
  them, which is when it gives each shared commit one cell and conflicting commits different cells.
  Otherwise the lexicographically least one is taken, with products ordered by first occurrence and
  traces in stored order.

A later occurrence of a commit takes its cell. A (column, row)'s count is the maximum over the
family's stored problems of the indexes used there. A shared commit whose traces give it different
rows sits in the working row: a product is in the answer row only when `pv.compose` reads it at every
occurrence (note 79 §2.2), and one of its occurrences is not read. (This was a refusal while no
problem had such a commit; grade 4's chosen pools of 2026-12-02 have them, in `equiv_test`.)

## 5. Where it lands

- **The record.** Each chart family records its kind of keys, `keys: "trace" | "instance"`, written
  by certify.py from Rule K over the instances it solves (prove.py states it in a proof's cells).
- **`place_of` and `interfaces/scripts/compile_items.ts`.** `place_of` takes an instance's traces and
  the family's kind of keys. compile_items passes the record's kind.
- **`interfaces/src/engine/compile.ts`.** The cell index is Rule C″'s, computed from the problem's
  methods with the session's own dependency data (inputs, `after`, each method's commits), in place of
  the per-trace count. The refusal for one commit in two cells goes. The refusal for an index at or
  above the record's count stays.
- **grade 4 `tools/chart.py`.** `Tally.add` takes an instance's traces and counts by Rule C″, under
  both kinds of keys so that Rule K can be applied. certify.py and prove.py call it once per instance.
  The record is rebuilt by the translate stage. On the bank, trace-keyed families keep their counts;
  the 7 instance-keyed families change rows (2, 2, 2, 1, 8, 15 and 4 occurrences on the bank), and
  4 of them change counts (`angle_missing`, `closest_left`, `estimate_total`, `rect_perimeter_units`;
  review 18 Q1). The grade 4 thread makes this change.
- **note 78 §2.** A banner on L ("the time to locate the destination"), pointing to §7 here: under the
  adopted model of notes 80 and 81, L counts responses, not drop destinations (review 12 M3).
- **note 79 §2.2.** A banner on "Counts computed over Θ", pointing here for instances with more than
  one method.

## 6. What stays open

- **Which method a cell belongs to is not shown before the commits decide.** Under O4 a column's
  working cells serve whichever method the player follows. Whether that is legible is a question for
  G11 and the playtest. The box prices search, not confusion.
- **The conflict relation follows the session's offers.** If note 69 §4's bindings let a state offer
  more acts, more pairs conflict and the counts grow. Rule C″ is computed from the same data the
  session uses, so it follows such a change. It does not anticipate one.
- **A destination term.** If the durations box gains a sourced term for locating a drop destination
  (a change to the model of notes 78, 80 and 81, made through their owners), §3's conditional result
  applies to cells, and Rule K gains a cells clause. `closest_left`, `estimate_total` and
  `rect_perimeter_units` would then be mixed and need their plays' draw (measure.py's "with locate").
- **The least colouring is exact search.** Its graphs on the bank are small (at most 22 commits in a
  (column, row)). The search is bounded below by one trace's commits there, which form a clique. A
  larger Θ could make it slow. That would be a finding for the tool, not a reason to change the rule.

## 7. What is decided, and what stays open

**The locate term, settled by the adopted notes 80 and 81 (reviews 9 K1, 10 Z1).** Note 78 §2 writes
a drag's time with L, "the time to locate the destination". `durations.json` records no destination
term (note 78 review 2 M4). Note 80 §3.1, adopted, prices locating as finding the carrier among the
response carriers and finding the value on it: k + r items for the board, (k − n_t + 1) + 10 for the
tray. The tray's drop on its cell adds nothing to that count. If drop destinations were priced, the
tray build would gain at least one item at every `pv.ones` commit and the board build none, because a
board's product reaches its cell as an effect (note 79 §2.1). Note 80's n_t + r = 11 tie would then
break, its rule 6 would make the tray infeasible for `pv.ones`, and the carry case adopted by notes 80
and 81 would reverse. The texts conflict, so the conflict is settled from the adopted results (CLAUDE.md,
"How to settle an open question" step 2). Under the adopted model, L is the locate term as note 80
counts it, over responses, and a drop destination among chart cells is not priced. Round 6's reading
of note 80 is withdrawn, and so is round 7's "open". A sourced destination term would be a change to
the model, made through the owners of notes 80 and 81, and it would reopen this note (§6).

**Cells under the adopted model: tied, and what runs (review 12 M1).** O2′ and C″ draw the same
responses and the same commits, so they tie in study minutes. Rule 11's tie-break does not separate
them. Its canonical encoding (`construct.py` `_code`) holds each type's mode and template and each
family's layout id, and no cells, so both give the same code. Round 8's appeal to note 35's order is
withdrawn, since that order is for gate realizations. On cells, then, the objective ties: this is
research-asks.md A4's first exit for the cell dimension. What runs is fixed by the research procedure's own rule for an
undecided comparison. The status quo is "the option that runs now and keeps running if nothing is
learned" (research-asks.md A1), and an undetermined outcome maps to it (A6: "'Not determined' maps to
the status quo"). That is the governing text for "closest to the status quo" that review 13 BB1 asks
for. What runs now is a **rule**: each product takes its rank in its (column, row) within its own
trace. It is read at the level of that rule (review 15 CC1), because in the 7 families Rule K moves to
instance keys the rows change under either option, so no item's display is kept as it is in those.
- **Where the per-trace rule is valid**, it keeps running. Valid means it gives each shared commit one
  cell and conflicting commits different cells, and then it uses the fewest cells. On the bank it is
  valid at every problem that builds today, and also under instance keys in the 7 families, at every
  problem but the four (measure.py, round 11).
- **Where it is not valid**, the per-trace rule cannot run at that instance. But the family's counts
  are maxima over Θ, drawn on every item of the family from the start (note 79 §2.2). So the
  assignment chosen there sets the cells drawn by every item where the per-trace rule does run. Kept
  as close to what runs as any assignment allows, those items gain the fewest cells, and that is the
  least colouring. Over Θ it adds no more cells to any (column, row)'s count than any other valid
  assignment, since each instance's count is least. On the bank, under the family's Rule K keys, it
  adds 0 cells in `angle_missing`, `larger_perimeter`, `rect_perimeter_units` and `sum_times`, 10 in
  `equiv_test` and 18 in `estimate_total`, to what the valid problems draw. O2′ at estimate_total.5e616103 alone
  would take `estimate_total`'s column 2 working row from 5 cells to 22 under trace keys. In
  `closest_left` both bank problems are refused, so the bank has no running item there. Its Θ does
  (review 17 EE1). `closest_left` is certified by a proof, so its Θ is not enumerated. Of the
  proof's 402 replays, all with both methods, the per-trace rule is valid at 129 under either keying
  and invalid at 273 ([101-measurements/theta.py](101-measurements/theta.py), which solves the
  replays as prove.py does). So the family has items the per-trace rule runs on.
- **The condition.** The ground holds exactly where the family's Θ has an instance at which the
  per-trace rule is valid. In a family with none, nothing runs to be protected, so O2′ and the least
  colouring both build every instance and tie in minutes, so refusing is dominated there and does
  not run (reviews 7 Y2, 8 I2). The two are the family's tied undominated choices, and no text cited
  here picks between them, so such a family would be recorded as open with both named (review 20 R1). No grade 4 family is in that case: `equiv_test` and
  `estimate_total` have valid bank problems, and `closest_left` has valid replays.

So Rule C″ decides where the per-trace rule cannot, on the same A1 ground (reviews 14 N1, 15 CC1). If
a source ever prices the number of cells, through a destination term or otherwise, this dimension is
reopened (§6).

**Keys, per family (review 6 X1, review 8 I1).** A product that `pv.compose` reads directly but that
sits in the working row needs a `copy` commit (note 79 §2.2; decision 2026-11-26 "Column digits are
committed at their chart cell"). That is a whole drag, priced by the box at every operator vector.
Keys and rows are per family. The cost of a play depends on the method followed, so keys are compared
per family at every play (review 10 Z2). On the bank, with rows recomputed from the bank under each
keying and C″'s cells, measure.py compares occurrence by occurrence, which is finer than per play:

| Of the 20 chart families with an instance of more than one method | Families |
|---|---|
| keyings give the same copies and cells | 12 |
| instance keys need no more copies and draw no more cells at any targeted commit, fewer somewhere | 4: `angle_missing`, `equiv_test`, `larger_perimeter`, `sum_times` |
| mixed: instance keys save copies at some instance, cost cells at a targeted commit at some | 3: `closest_left` (copies 10 to 2), `estimate_total` (19 to 4), `rect_perimeter_units` (6 to 2) |
| mixed in copies themselves | 1: `mul_then_add` (5 and 5, one each way) |

Under the adopted model only copies are priced, so:
- **7 families take instance keys:** the 4 dominated ones above, and `closest_left` (copies 10 to 2),
  `estimate_total` (19 to 4) and `rect_perimeter_units` (6 to 2). In each of the 7, at every
  occurrence, instance keys need no more copies and somewhere fewer, so no play costs more.
- **`mul_then_add` stays on trace keys.** Its two differences are both in mul_then_add.bf37fd46, one in each
  method. A play of one method gains a copy and a play of the other loses one. Which is better depends
  on how often each method is played, which is player behaviour. CLAUDE.md rule 9 keeps learner data
  out of research asks, and no source the project uses fixes a method mix (review 12 M2). So nothing
  can rank the two keyings here. Trace keys, the status quo, stand. This is not a pending decision.
- **The 12:** nothing changes.

**What runs.** Cells by Rule C″ and keys by Rule K. O1 is infeasible for four problems and dominated
by C″. O2′ ties with C″ in minutes and does not run, by A1 read at the level of the per-trace rule (above). In 7 families trace keys are dominated. In
`mul_then_add` the two keyings are not comparable, and nothing can make them so, so trace keys stand
there (research-asks.md A1). No family is refused for any of this.

**What is settled here, and holds even if a destination term is later added.**
- 7(a) is a per-state condition: two commits may share a cell exactly when they do not conflict (§3).
- O1's only defect is in the four problems it refuses. The 114 shared cells elsewhere decode to one
  step at every state (§1).
- With fixed keys, any option that builds the four problems has at least the least colouring's count
  in each (column, row), and C″ attains it.
- 121 directly read products under the record's rows sit in a working row with no `copy` step. That
  is a finding for grade 4's trace review under note 79 §2.2, whichever option runs.
