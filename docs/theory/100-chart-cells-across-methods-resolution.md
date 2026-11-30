# 100. Chart cells across an instance's methods

**Status:** research (Claude, item compiler thread, 2026-11-30); round 1, awaiting review. Governs: note 79 §2.2's product keys, cell counts and a product's cell when an instance has more than one worked solution; interfaces/src/engine/compile.ts chart placement; grade 4 procedure/tools/chart.py (`place_of`, `Tally`) and its callers in certify.py and prove.py. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 79 §2.2 keys each chart product by (column, production, its ordinal among
that production's products in the column), gives each (column, row) as many cells as "the products
that land there" at the worst parameter of Θ, and binds each cell to one product. Every rule there
is stated for one worked solution. An instance with several stored methods has one display (the
session keeps every method alive until a commit leaves it), and a commit that two methods share is
one commit with one product (compile.ts identifies a commit by its signature). Which cell does each
product take when the instance has several methods, and how many cells does a (column, row) get?

The grade 4 thread asked for this as a research ask. It is not one: the derivation in §3 separates
the options, which is research-asks.md A4's second exit ("decide, and record the derivation as
Claude's research note").

## 1. What is measured (grade 4 bank, main at a394db06)

Script: per problem of a chart family the record does not refuse, each trace's products placed by
`chart.py place_of` and the record's `rows`, the cell index being the product's rank in its column
and row within its own trace (what compile.ts does today); each step identified by its signature as
compile.ts computes it.

| Quantity | Value |
|---|---|
| chart problems | 108 |
| with more than one stored method | 41 |
| shared commits whose traces give them different cells (compile.ts refuses) | 51, in 4 problems (`closest_left` ×2, `equiv_test`, `estimate_total`) |
| shared commits whose traces give them different rows | 0 |
| cells that hold two or more distinct commits | 114, in 13 problems |
| of those 13, problems compile.ts builds today | 9 (`area_perimeter`, `angle_missing`, `mul_then_add` ×2, `rect_perimeter_units`, `round_test`, `whole_times_test`, `sum_times`, `larger_perimeter`) |

The second-to-last row is the defect the refusals point at. Per-trace numbering gives method A's
first working product and method B's first working product the same cell. In the 9 problems that
compile, the two commits belong to different methods, so while both methods are alive a drop on that
cell can decode to either step. (Whether both are offered in the same state was not measured; 7(a)
asks that a cell decode to one step, so the shared cell is a defect either way.)

## 2. The options

- **O1, status quo.** Number per trace. A shared commit with two cells is refused; distinct commits
  of different methods may share a cell.
- **O2.** Number per instance. Walk the instance's traces in stored order. A product's ordinal is
  its rank among the instance's **distinct** products of that production in that column, and its
  cell index is its rank among the instance's distinct products in that column and row, both in
  order of first occurrence. A shared commit gets its cell once. A (column, row) gets the maximum
  over Θ of the instance's distinct products that land there.
- **O3.** One chart per method, each numbered as now. Not available: a shared commit is one product
  and sits in one cell, and while both methods are alive there is one display.

## 3. Derivation

**O1 fails rule 7(a)** (note 15 §7.18): "the picked and dropped carriers … decode to the step's input
occurrences". The tile-to-cell template decodes the step from the destination cell (note 79 §2.1:
"the destination cell is the reserved place of exactly one product occurrence, so it names the
step"), and the board templates name their product's cell. A cell holding two distinct commits that
can both be offered names two steps. §1 measures 114 such cells. O1 also leaves 4 sampled problems
unbuilt, which note 79's own construction does not intend: it already places a commit by a function
of the stored traces, and those traces are valid.

**Any option that meets 7(a) has at least one cell per distinct commit** in each (column, row), since
two distinct commits that share a cell break it and a shared commit needs only one. O2 has exactly
that many, so no option meeting 7(a) draws fewer cells. Its counts are maxima over Θ, so the initial
display is still a function of the family and the givens' digit counts, and note 79's leak argument
("each later display differs from it only by products the player has committed") carries over
unchanged. Rows stay a function of the key over Θ, as note 79 §2.2 constructs them. The key is now
the instance's, and a key that two methods read differently falls to the working row with its `copy`,
which §2.2 already provides.

**What O2 leaves free is the order of cells within a (column, row).** 7(a), rule 10 and the leak
test hold under any order fixed by the instance. Nothing in note 15 §7.18 or note 79 ranks one order
over another, so the order is a canonical choice: first occurrence, traces in stored order. This is
the same order compile.ts already uses for a shared commit's size (decision 2026-11-30 "A commit's
size is held per occurrence") and the order note 79 uses within one trace.

**What it costs.** Measured on the bank, the 13 problems' affected (column, row)s grow from 150 to
289 cells in total. The largest is one `estimate_total` problem, where one column's working row
goes from 5 to 22 cells. Whether such a chart fits the canvas is gate G11's to report, not a reason
to share cells. A family whose chart does not fit is a finding for that family's translation, as
note 79 §2.1 treats an infeasible template.

## 4. Rule

**Rule C (chart cells across methods).** In a chart family, products are placed per instance, not
per trace. Walk the instance's stored traces in order, and each trace's steps in order, and give each
distinct product (one commit, by signature) on its first occurrence:
1. its key (column, production, ordinal), where the ordinal is the number of distinct products of
   that production in that column met before it;
2. its row, from the key, as note 79 §2.2 computes rows over Θ;
3. its cell index, the number of distinct products in that column and row met before it.

A later occurrence of the same commit takes the same key and cell. The count of a (column, row) is
the maximum over the family's Θ of the distinct products that land there in one instance.

## 5. Where it lands

- **grade 4 `tools/chart.py`.** `place_of` takes an instance's traces and returns each trace's
  `{step id: key}` under Rule C; `Tally.add` takes an instance's traces and counts distinct products.
  `certify.py` and `prove.py` call it per instance. The record's `rows` and `cells` are rebuilt by
  the translate stage. This is grade 4's tool; any thread may change it, and its builder is told.
- **`interfaces/src/engine/compile.ts`.** The cell index is the product's rank among the instance's
  distinct products in its column and row, in first-occurrence order, rather than a per-trace count;
  the refusal for one commit in two cells stays, now as a reproduction of `place_of` (it can fire
  only if the subject's places disagree with Rule C).
- **note 79 §2.2.** A banner on "Key each product by …" and "Counts computed over Θ" pointing here.

## 6. What stays open

- **Which method a cell belongs to is not shown.** Under any order, a player of method B sees
  working cells that only method A fills. Note 79 makes a cell's product public by binding it to a
  production on the column's inputs; whether a player can tell which empty cell to drop on when
  several methods share a column is a legibility question for G11 and the playtest, not one this
  note settles.
- **Fit.** §3's cost is measured on the bank; certify.py's counts over Θ will be larger.
