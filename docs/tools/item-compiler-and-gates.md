# The item compiler and gates stages (T1, T2)

2026-11-26. Builder: the thread "Build the item compiler and gates
stages" (`procedure/owners.json`, tools `item-compiler` and `gates`).
Written by the procedure of
[`workflow-correction.md`](../workflow-correction.md); each section is one
of its steps. Governing: note 56 §§4–6, note 66 §6 item 1, note 15 §7.16
rules 4–6 and 8–11, §7.18 rules 7–14, brainstorm 08 §§2–5 as amended,
[`audit-workflow-tools.md`](../audit-workflow-tools.md) T1 and T2.

## 1. Defect (W1)

Measured at `8057d66` on grade 4's stored bank (262 problems) and stored
`translation.json`, by calling `compileItem` on every problem with a kit
that offers the step's result and one wrong response, then the route
search (20,000 states) and G10:

| Measure | Before | After the fixes of §5 |
|---|---|---|
| Problems that compile | 241 | 253 |
| Refused: step type missing from the record | 9 | 9 (record stage not yet rerun on the extended bank; grade 4 thread) |
| Refused: `after` names a step not in the trace | 12 | 0 (grade 4 fixed `split_anchor.py`, `7dffec7`) |
| Route search throws "a success has more unconsumed commits than goalLeaves" | 13 | 0 |
| Exhausted route sets | 218 | 247 |
| Exhausted items that pass G10 | 19 | 247 |

Causes found, each at the step that let it through (W5):

1. **G10 could not see a decision posed as a commit.** `conformance.ts`
   matched trace decisions only to menu events (Book I's model). The
   compiler poses each decision as a commit, as §7.16 rule 4 requires, so
   every item with a decision failed.
2. **`after` was reported as consumption.** The compiler put the decision
   a step follows into the step's `deps` (what the commit consumes). G10
   compares `deps` with the step's inputs, and the route search counts
   unconsumed commits from them, so both disagreed with the trace.
3. **Results were compared in two encodings.** Commits reported the JSON of
   a value (`"\"0.13\""`), G10 the string (`0.13`); lists as `1,2` against
   `[1,2]`.
4. **A component input (`step:s2#0`) was a dependency on a step named
   `s2#0`**, which does not exist.
5. **A step repeated in one method** (the same split of the same number,
   twice) got one id and so one commit, though the trace has two steps.
6. **A route that realizes two methods counted for one only**: G10 marked
   the first matching trace and reported the other as unposed.

And, for the stage itself (W3): no command wrote a subject's items, the
gate runner `scripts/gates.ts` reads only Book I's legacy modules and
`registry.json`, and neither pipeline declares a gates stage.

What the gates cannot yet decide for compiled items (they fail honestly,
measured on the same run, see the stage report):

- **G16 and G4's copy test need instances other than the bank problem.**
  A compiled item poses one stored problem. Every seed is that problem,
  so a copied worked example passes the scored item (G4), and no other
  parameter can be replayed (G16). Instances need their own stored,
  step-checked traces, which only the subject's trace builder can write.
  Since 2026-12-01 the compiler poses each item on the family's stored
  instances (the subject's instances stage; decision "Compiled items are
  posed on their family's stored instances"): `Item.at(seed)`,
  `atTheta(θ)` and `answersOf(seed)`, each instance compiled at the stage.
- **G14 on fields.** A field's language (10^7 strings) cannot be listed
  as offers. Fixed in §5 by a declared language size.
- **The play tree for the guess rate** grows as 435^k. Fixed in §5 by
  counting equal subtrees once (exact, not a cutoff).
- **G2 failed on every compiled item** (review 1 F1). Fixed in §9 by the
  decision "G2 looks for the session mode, not the gesture".

## 9. Review 1 and what changed

[Review 1](../reviews/tools/item-compiler-and-gates-review-1.md) failed
both tools. Under the decision "Compiled items lay out their givens on the
family's carriers and run on one catalog":

- F1, G12: givens, and each component of a given a step reads, sit on the
  published carrier the kit assigns under the family's `layout_id`; results
  on the carrier the kit assigns their commit template. The compiler
  refuses a missing `layout_id` or an unpublished carrier. The kit now
  declares `givenCarrier` and `productCarrier` beside `responses`.
  Measured with a stand-in kit on grade 4's first 60 problems: 24 of 24
  exhausted items pass G12 (0 before).
- F2: `index.ts` exports `CATALOG` (all items, `mergeCatalogs`), and the
  gates stage runs on it, so the gates certify the catalog the game runs.
- Review 2, finding 1: G10 and G12 matched a commit to a trace step by
  rule, result and consumption only. Under the decision "G10 matches a
  commit to a trace step only if it acts on that step's givens", the route
  search records each commit's givens and the matcher requires them.
  Measured with a stand-in kit on the whole bank: 247 of 247 exhausted items
  pass G10 and G12.
- Review 2, finding 2: 89 of 262 grade 4 problems refuse because 80
  families (mostly extend.py's `step:*` families) have no `layout_id` in
  the translation record. The refusal is right (§7.18 rule 10), and it
  blocks grade 4's whole interfaces stage until the translate stages
  record a layout for every family (grade 4 thread).
- F4, offers: a move names its step by an opaque key, so no offer carries
  the result (decision "A compiled move names its step by an opaque key").
  F4, direction text: fixed (decision 2026-11-30 "A worked step's direction names the move, from
  the template's law"). The direction is the move to make, "move this over here" (decision
  2026-11-24 "Every problem carries an annotated solution"): what the record's law for the step's
  template picks (the step's inputs as their carriers show them, or a tile or card), where it drops
  (an option chip's word, a value on the number board, a chart cell, an empty place), and for a field
  the entry typed, written back through the field's declared parse. Words are the kit's face where
  the subject gives one. No internal id reaches it (chart.test.ts).
- F1, G2 (narrowed again after review 3): G2's source test removes only
  the gesture's whole forms (`mode: tr.types[rule].mode`, or a drag/entry
  literal) and fails on any other `mode:` key, every other `mode`, `Mode`,
  `Session` or quoted mode name. gates.test.ts plants each leak, including
  review 3's destructured and computed `mode:` keys. Measured: 40 of 40
  grade 4 items pass G2 on the merged catalog.
- F3: settled in [theory 69](../theory/69-compiled-offers-and-wrong-acts-resolution.md).
  Offers must come from the display: every legal binding, with every
  response. The verdict alone uses the traces, and a wrong act sets the
  product it expresses. The compiler follows it once three inputs exist:
  port sorts per production, a production evaluator, and the pick and drop
  laws as data (§5). Until then report.md states that G10, G12 and G14 ran
  on the trace-restricted move space.
  *Built 2026-12-01 after review 4 (decision "Compiled items take an act on
  every legal binding (note 69 §4)"): see §4 "Acts on every legal
  binding". Rule 5 (the search over the offered space) stays open.*
- F5 (not yet run through the pipeline) is still open.

## 2. Governing text

- Note 56 §4: items are compiled from the traces, the record and a kit;
  §6: a refusal is fixed in the inputs.
- Note 66 §6 item 1 and §3: the stage is the only write path for
  `interfaces/src/<subject>/`.
- §7.16 rules 4, 5, 10, 11: every trace step is one commit, a decision
  included; conformance is a gate; one trace per admitted method.
- §7.18 rules 8, 9, 11: m, a and e at every commit; the guess rate over
  the whole capped play tree.
- §7.14 and note 56 §5 item 4: gates are chosen by the DAG stage, so an
  item is keyed by its bank problem, not by a node.

## 3. Owner

`owners.json`: `item-compiler` and `gates`, builder this thread (commit
`8057d66`). Reviewer: to be assigned by the coordinator (W8).

## 4. Mechanism (W2, W6, W9)

**Guides.** `pipeline.py status <subject>` shows the `interfaces` and
`gates` stages with their commands; the stage refuses with the next input
to fix (the record, the kit, a trace).

**Blocks.**

- `interfaces/scripts/compile_items.ts <subject>` (stage `interfaces`)
  compiles every bank problem with `compileItem` and writes
  `interfaces/src/<subject>/items.json` and `index.ts`. It refuses and
  writes nothing if any problem does not compile. The items in the game
  are made by `compileItem` at load from `items.json`; none is written by
  hand, and the guard refuses an edit of either output.
- `interfaces/scripts/run_gates.ts <subject>` (stage `gates`, after
  `interfaces`) runs P, G1–G5, G8–G14 and G16 on every compiled item and
  writes `procedure/gates/report.md` and `routes.json`. The dag stage reads
  `routes.json`: only items whose route search is exhausted and passes G10
  are marked certified.

**Acts on every legal binding (theory/69 §4, built 2026-12-01).**

- A template whose pick binds `ports` takes an act (step type, binding,
  response) on every legal group of visible carriers: an ordered group
  under the subject's published reading where the record's law says
  `pick.order: "ordered"` (grade 4's (H): `tools/translate.py` PORTS_LAW,
  `tools/bindings.py` LAWS). A ports law that states no order is refused
  at compile, never read as a set, so the compiler and the renderer read
  each law one way (tool review 5, I5-1). The
  legality and the counts are `src/engine/bindings.ts`, which writes
  again `construct.fits`' grammar and `bindings.py`'s readings;
  `scripts/check_bindings.ts` reproduces `bindings.count` and
  `bindings.decodes` on every stored context, and run_gates reports it as
  gate B (grade 4: 5,329 contexts and 15,152 groups agree).
- The verdict uses the traces (rule 2). A wrong act kept in a test sets
  its product, carrier `wrong:<k>`, in the chart cell of a step on the
  same binding, else on its type's product carrier (rule 3). A lesson
  refuses it and counts it at the site its type and binding name.
- `counts`: m is the legal groups times the responses, a the accepted
  (binding, response) pairs (rule 4). Under a free reading (no cap,
  repeats everywhere) the groups on any display are counted exactly by
  `countFree`: the words of carriers the signatures' automaton accepts,
  by subset construction over classes of carriers that fit the same
  ports, so a group with two parses counts once and the cost does not
  grow with the number of groups. Under a reading with caps they are
  counted by sort (`countOrdered`, grade 4's (H)) where each carrier is in
  one sort; a display with a carrier in two sorts under such a reading is
  refused at compile, never enumerated or bounded. A repeating `*` run is
  no longer than the reading's reach both where the groups are counted
  and where an act is accepted (`legalOrdered` takes the display), so the
  session accepts exactly the groups it counts (tool review 7).
  `refused_in_lesson`'s sites are the same exact counts. A count, an m
  or a site total past the largest double is refused at compile, checked
  on the full display, which bounds every state's (tool review 8). Gate B reproduces
  either form: a subject's `bindings.annotate` gives a context's sorts as
  counts by sort or as each carrier's sorts, and `bindings.count` takes
  the same form. Where the subject's `bindings.decodes` takes `display=`
  (a list-form subject), gate B passes it, so the reach is reproduced
  too.
- A component input `…#k` is read as `procedure/check.py` reads it
  (`componentOf`): an element of a list, or a fact of a construction's
  result (an object carrying `facts`); never a character of a number or
  a string.
- After a wrong commit in a test, an act off a step's own binding is
  graded by the subject's bounds table (`bounds.json`); outside its bounds
  it is unscored, and where the table does not tabulate it (a typed input,
  a field type) it is unscored and logged `ungraded`.
- `compile_items.ts` writes each item's ports, the sorts of every value it
  can show, the reading and the bounds table into `items.json`, and
  `refused_in_lesson` counts every legal group as a site. It refuses a
  trace step whose own inputs are not a legal group (§7.18 rule 7(a)), a
  ports type without ports, sorts or reading (note 69 §5), and an item
  whose step types share a field template without the kit's words for
  each.
- The renderer commits the act of the target's step type on the picked
  group. A field shared by two or more ports types of an item is drawn
  once per type, captioned, so the act names its type (§7.18 rule 7(a)).
- Not done: the route search, G10, G12 and G14's guess rate walk the
  listed acts only (each enabled step's binding with its listed
  responses); report.md says so (research candidate 12). A typed wrong
  value the compiler was not given a sort for is bound at no port. Where
  a wrong binding is tried is research candidate 13; until it is settled,
  `refused_in_lesson` (about 7.7e15 on a grade 4 item) is not a bound a
  durations stage may read (tool review 5).

**Inputs that stay chosen.** The kit (`interfaces/src/kits/<subject>/`) is
the subject's code: each published template's language at a step, and
its rendering (resolution of problem 38 §3). The prompt is the family's
declared `requested` result, verbatim (§7.18 rules 1, 10).

**Residual (W9), and who catches it.**

- Whether a kit's language is the published template's is judgment for
  the translation review; G14 catches a kit that gives a smaller e than
  the record claims, not one that gives a larger one. Note 56 §5 item 5
  (one definition shared with the translate tool) is the subject
  thread's to build into its kit.
- The prompt's wording (the family's `requested` names givens by their
  parameter letters) is player-facing text: judgment for the translation
  review against the writing-style references.
- A step whose production accepts several results (a check, not a run)
  is posed with only the trace's result accepted: another right value
  would be a route no trace matches (§7.16 rule 11). Whether such steps
  need a trace per accepted value is the subject's.
- Graph gates (G6, G7, G15) read the DAG and run after the dag stage; they
  are not part of this stage. Until that stage exists they run nowhere.
- Book I: calls and suppositions are not compiled yet (note 56 §5 item 7),
  Book I has no translation stage, and its legacy runner
  (`scripts/gates.ts`, `npm run gates`) stays until the Book I thread
  retires the legacy build (audit S6).
- The session enforces the move cap on kept commits at submit; in a lesson
  or guided walk the third refusal at one commit site ends the item
  (theory/68 §5, decision "A lesson item allows three tries at each commit
  site"), published in `items.json`'s `cap` as `refused_per_site` and
  `refused_in_lesson` = 2s + 1, s every step a drop target names and every
  legal group of a ports type on the item's largest display.

## 5. Build and wire

Engine changes (kernel, blessed with the decision "Items are compiled per
bank problem; G10 matches decisions posed as commits"):

- `compile.ts`: items keyed by problem id, node and claim optional; `after`
  kept apart from consumption; repeated steps get their own commit;
  results reported as the trace stores them; a kit may return a
  `Language` with a declared size; each commit declares its counts and the
  weight of its offers; the item declares a state key; the catalog has a
  state audit (G3); roles come from the productions.
- `conformance.ts`: a decision matches a commit or a menu event; component
  inputs consume their step; a route marks every trace it realizes.
- `presentation.ts`: G14 uses a commit's declared counts; the guess rate
  counts weighted offers and equal subtrees once, exactly (BigInt).
- `types.ts`: `MoveSpec.counts`, `MoveSpec.weight`, `Item.stateKey`.

## 6. Migrate (W10)

- Grade 4: the stages are declared in its `pipeline.json` (with the grade 4
  thread's agreement). They run once `record` and `check-translate` are
  current and the grade 4 thread has written its kit.
- Book I: declared when its translate stage exists (audit S3); compile of
  calls and suppositions is this thread's next construction.
- The DAG and durations thread reads `items.json` and `routes.json`
  (shapes agreed with it).

## 7. Review

By the reviewer `owners.json` names, from a clean export.

## 8. Grade later

A row in [`reviews/workflow-changes.md`](../reviews/workflow-changes.md)
once both subjects' items have gone through the stages.

## Items posed together (G14, 2026-12-01)

An item whose guess rate (the product of a/m along its script) is over
MAX_GUESS is posed as n of its family's problems side by side, n the
fewest with g^n ≤ MAX_GUESS (`together` in `engine/compile.ts`, chosen in
`scripts/compile_items.ts`). The members are the family's distinct problems, the bank problem first;
where there are fewer than n (a decision whose whole input is a sign or a
flag) they repeat in turn, since each is still a response a guess must get
right, as in a row of drills. A family with one distinct problem is not
grouped. A chart family is grouped only where its chart places none of the
members' steps (an anchor's one step), since a chart lays out one problem.
Each member keeps its own steps and traces, renamed with a `~k` suffix.

The renderer draws a template only where one of the item's moves can use
it along the worked solution: the one catalog holds every item's base
steps, and drawing the rest put a keyboard on items that type nothing.
