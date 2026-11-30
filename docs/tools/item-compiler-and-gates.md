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
- In a lesson or guided walk the third refusal at one commit site ends the
  item (theory/68 §5, decision "A lesson item allows three tries at each
  commit site"), published in `items.json`'s `cap` as `refused_per_site`
  and `refused_in_lesson` = 2s + 1.

**Session rules** (decision 2026-11-30 "No undo in any mode; budget at
commit; Done after an act"). They are implemented in
`interfaces/src/engine/session.ts`, published in each item's `cap` by
`compile_items.ts`, and tested in `compile.test.ts` under their ids.

- **S1. No undo** in any mode: `UNDO_CAP` 0, `cap.undo` 0 per mode. `undo()`
  does nothing and logs nothing.
- **S2. The budget at commit.** `accepted` counts accepted commits (a
  lesson's refused commits are not counted). Once it reaches `budget`,
  `offers()` is empty, and a commit made there returns its reason with
  nothing logged (`cap.kept_at_commit`).
- **S3. Done after an act.** In a lesson, Done is offered again only after a
  kept commit since the last failed submission. In a guided walk, Done is
  offered once the walk is done. A test has one submission. A passing
  submission ends the item in every mode (`cap.done_after_act`).
- **S4. A finite budget.** The session refuses an item whose budget is not a
  whole number of at least 1.
- **S5. No act offered and then declined.** At a bound the session offers
  nothing and `closed` gives the reason.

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
