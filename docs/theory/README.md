# Theory notes: index

Every note in this folder, what it governs, and where it stands. Keep this
current: a new note gets a row in the commit that adds it, and a row's
status changes in the commit that changes it.

**Status**

- **Open:** a question with no answer yet. Do not settle it by invention
  (see [`CLAUDE.md`](../../CLAUDE.md), "How to settle an open question").
- **Answered:** a resolution exists. Rules taken from it are binding only
  where they were carried into note 15 §7, `procedure/` or
  [`decisions.md`](../decisions.md); the "Carried into" column says where.
- **Applied:** answered and built into the code or the checks.
- **Reference:** a formulation or summary. Read it for context.

Every note here is kept current: a note found wrong is rewritten, and one
whose question is withdrawn is deleted (git keeps the history). The open
problems we sent to outside researchers and their responses are in
[`archive/`](archive/), indexed at the end: references the notes and
procedure cite, never documentation themselves. [`../design.md`](../design.md)
governs every note; where a note contradicts its Part A, the note is wrong.

The rulebook for building skill DAGs, once note 15 §7, is now
[**procedure P**](../../procedure/P.md) (same numbering, §7.1 to §7.18;
decision 2026-11-30 "Note 15 §7 moves to procedure/P.md"). §7.17 there
resolves conflicts between its earlier and later sections.

Next free number: **160**.

## Skill structure and the DAG (governs content builds)

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [15](15-skill-structure-formulation.md) | Formulation and procedure | **Binding (§7)** | What the skills are and how to find them. §7.3 procedure P; §7.16 order of work and worked-solution rules; §7.17 conflict resolutions. §§0–6 and 8 are background; §9 is a to-do list partly struck. |
| [39](39-sampling-the-domain.md) | Claude's research | Applied | Sampling the domain (S1–S6); `procedure/` step 1 artefacts; `content/grade4/procedure/domain/README.md`. |
| [50](50-sampling-from-historical-papers.md) | Claude's research | Applied | Sampling when the instruments are historical papers (H1–H4, H4 amended after domain review 3: a closed set of editions, every reproducing part matched in each); `content/euclid-book1/DOMAIN.md`, `content/euclid-book1/procedure/domain/search/editions.py`. |
| [51](51-indirect-proofs-in-traces.md) | Claude's research | Applied | How a worked solution that argues by contradiction is stored and checked: `kind: "suppose"` scopes in `procedure/check.py` and the procedure README (removed 2026-12-07; see git history). |
| [52](52-supposing-a-position.md) | Claude's research | Applied | An indirect proof that supposes a position the figure cannot show: the supposition alone stands for the figure (`POSITIONAL_FACTS`, `procedure/check.py`). |
| [53](53-search-cost-of-long-items.md) | Claude's research | Answered | Search cost of long items, from note 37: with moves that read only their inputs, admitted routes use only relevant moves, forcing is a closure test, and the price grows with construction moves, not inferences. Applies at the Interfaces step. The build limit and note 37 Q3 costs are still unowned; the ask waits until an item's price exceeds a limit. |
| [54](54-choices-at-inference-sites.md) | Claude's research | Applied | How a trace records a pick at an inference site (`pick: {goal, menu}`, step type `pick:<goal>:<rule>`) and a choice of method (a plan decision); `procedure/check.py`, the procedure README (removed 2026-12-07; see git history). |
| [55](55-granted-results-and-obligations.md) | Claude's research | Applied | A result an item grants by name ("having proved", "assuming") is a premise of its statement, not a §7.12 item 4 obligation; a grant covers only what it names; `families.json` (`granted`, palette masks). |
| [56](56-correct-by-construction.md) | Claude's research | Applied | Every check of the workflow, and the construction that replaces it: `procedure/construct.py` (B, split, anchors, selection, supports), `interfaces/src/engine/compile.ts` (items compiled from traces). Which checks stay (reproduction, oracle, judgment) and why; editing a check or constructor is a decision. Rule 12 of `CLAUDE.md`. |
| [66](66-tools-as-the-only-write-path.md) | Claude's research | Applied | Tools as the only write path: audit of rule 12; precedents that guide and block at once; `procedure/pipeline.py` (stages, ledger), `verify.py` (small checker), `kernel.json` (blessing), `hooks/protect.py` (edit guard), `ask.py` (research asks). Rule 13 of `CLAUDE.md`; decision 2026-11-26 "Tools are the only write path". |
| [67](67-dag-and-durations-stages.md) | Claude's research | Being applied | The DAG and standard-duration stages: measured defects; C1–C11 (least realization per family, a single-step gate per atom, calls matched by contract, union-over-items edges, one-new-unit and availability as reproductions, provisional marks); durations features per commit mode, per-item table, lesson and review composition. `procedure/dag.py`, `procedure/durations.py`. |
| [57](57-rivals-at-inference-sites.md) | Claude's research | Applied | Rivals at an inference site: any non-base palette card with a binding whose result contains a statement of the goal's kind, whatever its role; every card searched or the menu is incomplete; ports and conclusion kinds are the production's declarations. |
| [58](58-goal-of-the-last-step.md) | Claude's research | Applied | The goal of a step is the kinds its readers read; the last step's reader is the family's check, so its goal is the kinds of the facts the check reads (clarifies note 54 C1). |
| [59](59-degenerate-figures.md) | Claude's research | Applied | A box may leave out only configurations where the item's own figure collapses, stopping short by the domain's margins; a method meets its own coincidences and never cuts the box. |
| [60](60-degenerate-figures-names.md) | Claude's research | Applied | A configuration is degenerate only where the item's statement no longer describes a figure; letters falling together are a case of the item, given one name and met by each method; the margin follows the collapse, not the parameter. |
| [61](61-reading-and-proving-coincidences.md) | Claude's research | Applied | A step reads only co-exact features off a figure; exact relations among the givens are data the family states; a method's free choices avoid coincidences; a figure snaps to an exact relation it fails by less than the angle margin. |
| [62](62-which-relations-snap.md) | Claude's research | Applied | A family declares exactly the exact relations some reading depends on, found by a reading check run on every trace; a relation is measured on every point that shows it; two relations snap together only where their joint relation is within the margin, else the configuration is left out. |
| [63](63-measuring-three-points-on-a-line.md) | Claude's research | Superseded in part | Three points on one line are measured as a point off a line the figure draws (no undrawn chord); a gap subtends asin(gap / scale); the scale is a length the box bounds; a method's free extents keep its readings out of the margin. H1, H2 and H5 are replaced by note 64. |
| [64](64-one-measure-for-every-reading.md) | Claude's research | Applied | Each exact relation has one measure fixed by its form (a point at a point or on a line by its gap; an angle collapse by the bend read on the shorter arm), and each reading by the form of what it reads, with nothing drawn counted; a narrow reading is charged only to relations it bounds that are themselves within the margin; a snap moves in the figure and never more than the margin; the scale is the shortest given length, never under a fifth of the longest; a method's reading never cuts the box; a sweep is a test at a stated risk. |
| [65](65-the-items-readings-and-the-snaps-move.md) | Claude's research | Applied | The box's readings are a construction over the item's figure (the given points and lines, and the construction the statement fixes), fixed before any trace, so no method's choice gates a snap or cuts the box; every snap's move is measured on the points after the best similarity, whatever the relation, and must be within the margin; a point is named on a line where the item's figure puts it there, and a bend beside an arm within the margin is charged to that pair; the ratio rule binds the sides of the figure the item names, and J5's floor rests on the canvas fitting the whole figure. |
| [40](40-worked-solution-rules-review.md) | Claude's review | Applied | §7.16 rules 8–13; `procedure/check.py`, gate G10. |
| [70](70-items-figure-closed-snaps-and-stop-grids.md) | Claude's research | Applied | The item's figure is note 59 D1's (the givens, what the hypothesis draws, the points the conclusion names, and a unique answer), built from each family's construction; a snap is closed (every declared relation is measured again after it, and snaps jointly or is left out); a snap's move is measured on the figure the reader is shown; a relation is snapped by the measure of the form its statement gives it, with the readings it bounds charged to it; edge grids cover every stated bound of the box, 500 draws within three margins of each. |
| [72](72-stated-method-gates.md) | Claude's research | Superseded by note 144 (2026-12-06) | the gate realization of a family whose every whole-outcome realization fails §7.15 item 1 (note 15 §7.14 item 4; note 35 L1-L2) |
| [73](73-readings-through-known-lines.md) | Claude's research | Applied | The box is cut only by J2's readings over the item's figure (note 71's depth reading is withdrawn); a reading of three points on one line, two of them on a line the trace holds, is the reading of the third on that line, measured by the bend over that line's farthest named points; a meeting point's order is not measured twice. |
| [74](74-one-relation-one-reading.md) | Claude's research | Applied | A reading whose boundary is a declared relation of the same points takes that relation's measure (J4 governs the rest); a reading through a line the trace holds is the third point's gap, the line's two points read apart; a stop grid counts only kept draws and reports short strips. |
| [77](77-two-way-decisions-are-one-unit.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-6): a computed decision is keyed by goal, feature and option set; anchor_order takes a sampled anchor only if its restricted certified support shows every outcome, else writes step:<production> over the bank's inputs plus the production's declared input domain (refused if in_bounds or run fails on it); with no declared domain and one outcome on the bank, the decision is committed but is not a unit; item 13's option key stays for inference picks and method choices | the unit of a decision step whose options are the outcomes of one test (note 15 §7.15 item 13, §7.9 rule 3) |
| [83](83-declared-relations-and-one-angle-stop.md) | Claude's research | Applied | Every declared relation, snapped incidences included, is read once by its own measure, also through points the statement constructs on its lines and through what the trace holds; a named figure's angle stop is its collapse, by the bend; no reading between figures the statement does not relate; a held line fixes a line only through two points apart; grids cover snapped relations and give short strips' reasons from their counts. Input to the translate stage's certification of the parameter ranges. |
| [89](89-dag-from-a-specified-theory.md) | Claude's research | Answered from existing results; no new rule; no research ask (A1 exit) | what a fully specified theory supplies to procedure P and to judging a DAG; why no research ask is sent (research-asks.md A1) |
| [128](128-single-step-pools.md) | Claude's research | Rules built (§2, §4) | a written anchor's posed pool: content/grade4/procedure/tools/instances.py (harvest, authored), productions.py (declared domains) |
| [129](129-problems-a-skill-poses.md) | Claude's research | Rule built (§3, POOL_PROBLEMS = 16, rederived 2026-12-07 on FSRS-6 and "unlikely to remember its answer"); §3 built (each problem's own memory under the game's model; least-recalled posed; how a posing is grouped is note 136's; the plan prices the group) | the posed pool's size: POOL_PROBLEMS (game/tools/constants.py `posings_within_recall`) |
| [133](133-pool-covers-the-skill.md) | Claude's research | Resolved, built: a scored problem that skips a case observes nothing about it (note 42); blame credits only executed units and the node's own unit; pools need no case cover for the verdict | which problems a family's stored pool holds (content/grade4/procedure/tools/pool.py) |
| [134](134-when-the-sample-has-every-skill.md) | Claude's research | In progress | How much of an admitted domain must be traced before the skill set is complete: every admitted item, unless every key the productions can form is already covered; screening by proof sketch, full traces for witnesses; the S3 trace test reads existence of a target-only solution; where-to-apply keys by a bound and a sketch at the grain of its choices, pick keys by a bound on possible rivals and witnesses (§4) |
| [140](140-free-method-choice.md) | Claude's research | Resolution, built | the plan decision of a stored worked solution (note 54 C4; content/euclid-book1/procedure/tools/solve.py solver) |
| [141](141-book-one-solvability-by-models.md) | Claude's research | Resolution, applied | the C4 verdict of a screened part whose known solutions cite results outside the target (note 134; content/euclid-book1/procedure/domain/screen/) |
| [144](144-one-method-per-problem.md) | Claude's research | Replaced (2026-12-07) by P "Which skills are included" | which methods a skill bag teaches |
| [145](145-steps-no-posing-certifies.md) | Claude's research | Resolution, built (one problem asks every input several times; the 18 grade 4 steps meet the bound) | how a step whose whole domain is a few symbols is posed under MAX_GUESS (engine/skillfree.ts wholeRate, wholeRepeat) |
| [147](147-combination-skills.md) | Claude's research | Rule (the project lead 12-07 00:18; P §7.13 item 1, §7.15 item 1) | Which composite nodes a bag teaches; what a composite skill's definition is; P §7.3 steps 5-6, §7.13 item 1, §7.15 item 1 |
| [149](149-rival-rule-choice.md) | Claude's research | Resolution, built (P §7.15 item 13) | The problems a pick unit (P §7.15 item 13, note 54 C2) must contain; its handoff in skills.json |
| [151](151-binding-skills.md) | Claude's research | Settled; built for grade 4 | The where-steps (aux units) of a subject whose operations are not base: which step occurrences carry one and what its key is (note 147 §4 for grade 4) |
| [156](156-edges-from-uses.md) | Rule (Claude) | Settled for grade 4 by its domain screen (§4) | procedure/dag.py edges read off uses (C5); P §7.13 item 2 |
| [157](157-meetings-and-postulate-five.md) | Claude's research | In progress | rec.meets reads a meeting only on one of its two finite straight lines; a meeting beyond both is Postulate 5's (post.5), as in Euclid's I.44; Book I's Π holds Post. 5 and Def. I.23 |
| [158](158-route-search-over-the-step-library.md) | Claude's research | Rule (P §7.15 item 12) | procedure/routes.py; node status in procedure/dag.py (P §7.15 items 7, 10, 12; §7.16 rule 11) |
| [159](159-recall-of-a-solved-problem.md) | Claude's research | Open | POOL_PROBLEMS (note 129 §3) under A5's 1-in-10 bound |
| [160](160-daily-harvests-and-skill-prices.md) | Claude's research | Settled | `game/src/core/economy.ts`: each building's daily harvest, skill prices and the starting fund under design.md A3, A4 and the economy philosophy |

## Interfaces

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [68](68-lesson-refusal-bound.md) | Claude's research | Resolution: three tries per commit site; nothing to count since no move is refused (decision "Items are playgrounds"). The lesson's try count is now derived from Math Academy's window (decision 2026-12-01 "A lesson ends at its third wrong answer, from Math Academy's question window") | game/tools/constants.py `lesson_wrong_answers`; interfaces/src/engine/session.ts |
| [69](69-compiled-offers-and-wrong-acts.md) | Claude's research | Resolution: offers from the display, wrong acts set their product (compiler pending inputs) | interfaces/src/engine/compile.ts (what a compiled item offers and what a wrong act does) |
| [78](78-gesture-time-in-template-selection.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-6; applying rule 5 waits on certify recording results): a drag is infeasible where the field has at least its e and is faster for every shared operator vector (removes no grade 4 drag); the certificates record each type's result set R_T; ranking e counts only responses in R_T (a declared convention; rule 8's law where R_T has one value); a number board's detents are R_T at hundred-chart positions (layout selected by rule 11 except the last tie), values 0-199, so 36 grade 4 boards shrink and 11 move to their next template (provisional until R_T is recorded); slips and written-form fit are worked in note 79 | which step types may take a drag template (note 15 §7.18 rules 6, 9, 11); the instrument's commit-time model |
| [79](79-column-digits-and-slips.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-9): rule 10 puts each column product in a chart cell; columns and cells per row are the maximum over the family's certified Θ (final-carry column, two regroup cells for zero columns), recorded by the certify tools and drawn from the start; one shared tray, tile-to-cell decoded by the cell, for types whose every occurrence has a cell; a product pv.compose reads at every parameter goes straight to its answer cell; otherwise it waits in a working cell and the no-carry answer digit is a missing copy step (note 43's base), the carry one pv.ones; such an answer cell takes the gesture of the committed carry outcome, and in a test, acts after any wrong commit stay available: out of bounds they are unscored, in bounds they are graded on their actual inputs both ways (session.ts unscored mark and blame.ts grading for their owners); slips per template never reach 1/2; open: physical size, put-back, long-division bring-down | the template and layout for a step whose product the written method writes at a place (note 15 §7.18 rules 8, 10, 11); the slip term s of drag against entry |
| [80](80-response-carriers-per-item.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-3): a chart cell's tray offers its declared language 0-9 (a cell's language, unlike a type-sized board), so the zero types take it and no 0 is typed; pv.add_ten and pv.digit_up keep boards; rule 6: a drag with equal drag count and ranking e no worse but a higher worst-case inspected-item bound at every commit is infeasible (board minus tray = n_t + r - 11), which gives boards for pv.ones and pv.tens; sub_multi accepted under rule 7(d); the carry case goes to note 81 | the choice between tile-to-cell and type-sized boards for chart digit types (note 15 §7.18 rules 6, 7, 10, 11; note 79 §2.1) |
| [81](81-learning-cost-in-template-selection.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-2): rule 7, the last rule 11 criterion before the canonical tie-break, is the smallest number of distinct response carriers in the whole build (rules learned once; cognitive complexity theory gives the direction); it puts pv.ones on the tray, pv.tens stays on its board by rule 6; an optional ask for a per-rule learning time (to override rule 6 for pv.tens) exits at A2 until the course plan counts carrying columns | whether and where note 15 §7.18 rule 11 counts the interface rules a player must learn (notes 78 §6, 79 §6, 80 §3.3) |
| [86](86-menu-exclusions-judged-rendered.md) | Claude's research | **Adopted 2026-11-26** (passed review 4): a look that finds a template wrong prompts a reading of the family's checked method for the step's assessed act (rule 1); a stated act, kept as a sourced input, is applied by a test of its form (rule 8: language-complete templates pass, result-narrowed menus fail) and relation (rule 10), a relation missing from the signature goes to the trace stage (rule 2), an unstated act changes nothing; reruns and screen changes attach before and after previews | whether a subject may declare which templates a step type may take (CLAUDE.md rule 5, note 15 §7.18 rules 6, 8, 11), and how a selection rule that changes what a player sees is judged |
| [91](91-free-commits-carry-no-evidence.md) | Claude's research | Rule (decision 2026-11-30, "Note 91 adopted"; review 3 passed) | note 15 §7.18 rules 8-9 ("required commit context"); note 72 §5 second open item; the translate stage's selection over e |
| [98](98-ranking-degenerate-contexts.md) | Claude's research | Adopted rule (decision 2026-11-30, after reviews 1–36; passed round 19): for |R_T| ≥ 2 a template ranks under rule 8's law only where the range condition holds at a required context and every selectable template is at 0 (§7.2's reason and consequence together); changes nothing on grade 4 | note 78 rule 4; note 15 §7.18 rule 11 (largest least e) |
| [99](99-ranking-one-result-many-bindings.md) | Claude's research | In progress | note 78 §7.2 at contexts with more than one legal binding; grade 4's rank stage and record |
| [100](100-binding-counts-grade4.md) | Claude's research | Parked on note 104 after round 9 (reviews 15, 16): a binding is a port function up to the declared port symmetries; set against ordered measured (the set pick refuses 119 families); the ordered reading is what note 104 proposes | note 69 §4 rule 4 at grade 4's translate, certify, rank and record stages; grade 4's `ports` pick law (§7.18 rule 6); note 99 §4 step 1 |
| [101](101-chart-cells-across-methods.md) | Claude's research | Rule (decision 2026-11-30, "Chart products across methods"; round 13 passed): cells by Rule C″ (the per-trace rank where valid, else the least colouring of the conflict graph), keys by Rule K (instance keys where they need no more copy commits at every play) | note 79 §2.2's cell counts and keys, and a product's cell, when one commit occurs in several worked solutions; note 78 §2's L; interfaces/src/engine/compile.ts chart placement; grade 4 procedure/tools/chart.py |
| [104](104-ordered-pick-objective.md) | Claude's research | Adopted rule (decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures (note 104)", after reviews 17-18): the pick ordered (fidelity) and every sort-respecting port function at single-input and bounded ports of an unmixed signature (no two ports of one sort of which one takes a list), no law stated on a mixed one (the adopted menus rule, priced by the durations box and note 80); `*` lists have a supremum no option attains, so their size bound is research and distinct lists run as an undecided interim | grade 4's `ports` pick law (§7.18 rule 6, note 69 §4 rule 1); parks note 100 §2 item 4 |
| [110](110-undo-and-test-tries.md) | Claude's research | Rule (decision 2026-12-01 "Note 110 adopted: the guide is bounded at commit with no undo; lessons and tests keep the status quo until the undo draft lands"; round 18 passed, reviews 35 and 36): §3 derived (finite budget counting accepted commits, the submissions, a finished guide; under theory 69 §4's offers, F1 in every mode, F2 excluded by note 15 §7.9 item 4); 4a: the test's (form, undo) pairs reduce to undo (the sort channel, at most 31 items, recorded); §4: the guide takes U3 (ask.py draft undo-guide, separated); lessons and tests: U0 infinite, U1, U2, U8 fail the deadline, U3 and the accepted-cap options tie at the gain level of minimax regret; the regret at unequal gain has two readings (draft undo-lessons-tests, A2's exit); under the gain-level reading a sourced range on encoding and the kept record is missing (note 112); the count and F1 in lessons and tests land only with that draft, so the status quo (free undo, cap at submission) runs there, excluded, by note 105 R8 brief 5, after this note passes too, and durations refuses every item until it lands (decision 2026-12-01)  | interfaces/src/engine/session.ts (offers at a bound, undo, test commits, submissions); game/src/content/stub.ts and fallback.ts (rule 4); items.json cap.kept_at_commit (per mode, guide true), cap.done_after_act, cap.undo (guide 0)  |
| [112](112-undo-encoding-sources.md) | Claude's research | Adopted as a finding (decision 2026-12-01 "Note 112 adopted: no range on undo and encoding is sourced"; round 6 passed, reviews 11 and 12): no study varies the withdrawal of a right commit (Corbett & Anderson vary error correction, 68 §5's quantity; Waalkens et al. vary accepted strategies, which the options hold fixed); a range must cover the kept record (completion, method, order; 167 of 179 items lose completion on any undo); the sources support only a null average over learners who choose, which bounds no state of 110 4d, so no range is declared; a per-state range that keeps a law where the permission lowers encoding would separate the options, U3 ahead under either reading of the regret (as 110 4e item 2 says) | note 110 4e (the declared range it needs) |
| [127](127-practice-tries-are-fresh-problems.md) | Claude's research | Resolved, built | the lesson's practice tries: interfaces/src/engine/session.ts (one submission per lesson item), game/src/ui/Card.tsx, procedure/durations.py practice model; Q-TRIES |
| [131](131-copying-the-worked-example.md) | Claude's research | §1 built (copying is a skill-free strategy held to MAX_GUESS); §2's group size replaced by note 136's, which bounds copying mixed with the other skill-free strategies; constant steps settled by note 135; chart families that write given rows grouped, each member on its own chart | the size of a group posed together (interfaces/scripts/compile_items.ts), G4's copy test (interfaces/src/engine/gates.ts), distinct pool draws (content/grade4/procedure/tools/pool.py) |
| [135](135-constant-answer-steps.md) | Claude's research | Resolution, built (the project lead chose it 12-02 19:52) | G4's copy and recognition tests for steps whose answer never varies (interfaces/src/engine/gates.ts); the constant steps (interfaces/scripts/compile_items.ts) |
| [136](136-skill-free-pass-of-a-group.md) | Claude's research | Resolution, built; small answer classes open (§5) | the skill-free pass rate of a posing against a player who mixes recall, answer sheets and random play per member (engine/skillfree.ts; group size in compile_items.ts; G4; scoredSeeds and groupSize in game/src/core/problems.ts; Card.tsx records every member) |
| [137](137-finite-steps-are-not-units.md) | Claude's research | Resolution; §3 rule 2 stands, extended by note 145 §3; §2 superseded | whether a step with a declared finite input domain is a unit (procedure/construct.py finite_units, anchor_order 'local'); a whole posing's skill-free rate (engine/skillfree.ts wholeRate; scoredSeeds) |
| [139](139-copying-is-a-gesture.md) | Claude's research | Resolution, built | G4's copy replay (interfaces/src/engine/gates.ts); point lettering of stored problems (content/euclid-book1/procedure/tools/relabel.py, instances.py); a written anchor's other problems (instances.py anchor) |
| [155](155-par-and-the-easy-multiple.md) | Claude's research | Rule: par the KLM prediction, r ≈ 1.50 (his goal 12-07 03:07); build pending (§4) | par (procedure/durations.py item_par), the pace bands (game/src/core/pace.ts), constraints L1 |

## Scheduler and memory (governs `game/src/core/`)

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [01](01-formulation.md) | Formulation | Reference | The model the scheduler is derived from. |
| [07](07-learned-models.md) | Note | Reference | Learned memory models as a possible later layer; not adopted. |
| [09](09-status-after-three-rounds.md) | Summary | Reference | What notes 02–08 settled. |
| [10](10-simulation-results.md) | Simulation | Reference: research behind the removed rollout planner (note 153) | Decision "The scheduler is derived": rollout planner over capped component FSRS. Note 41 answers the terminal-value question. Real-learner validation remains open. |
| [46](46-the-learning-objective.md) | Claude's research | Withdrawn as the scheduler's goal 12-07: the schedule is FSRS-6's own (note 153) | The scheduler's objective: gain first, then bias. δ is a computational device. Decision 2026-11-25. |
| [75](75-planner-objective-below-hold.md) | Claude's research | Not in use since 12-07: no budget, no rollout scoring (note 153) | Below the hold budget the planner scores rollouts undiscounted, as the average-reward improvement step on the basket rule, with the basket rule's relative value at the leaf; gain at least the basket rule's. `game/src/core/value.ts`, `planner.ts`; decision 2026-11-26. |
| [120](120-planner-discount-horizon-rollouts.md) | Claude's research | Moot since 12-07: no discount, horizon or rollouts (note 153) | DELTA, PLANNER_HORIZON_DAYS, PLANNER_ROLLOUTS (game/constants.inputs.json); game/src/core/value.ts, planner.ts |
| [143](143-mastery-in-other-systems.md) | Reference | Survey done: no system ends a skill at a long memory horizon; our constraints favour mastered = lesson passed and kept (end-harvest state: every unit at S₀) | What "mastered" means for the end harvest (I9) and the stability cap's role (K5) |
| [146](146-first-review-after-a-lesson.md) | Claude's research | In progress | the memory a passed lesson leaves: FSRS first rating, same-day practice, first review |
| [150](150-planner-certificates-on-fsrs6-ask.md) | Answered 12-07 ([archive](archive/150-planner-certificates-on-fsrs6-revised-answer.md), verified) | The first statement was answered negatively ([archive](archive/150-planner-certificates-on-fsrs6-answer.md)) because our model lacked FSRS-6's stability floor and judged next-day practice at age 0; both fixed, and the ask restated. The restated answer: no finite deficit against the cap ceiling exists for any course (regime H, one skill); a rotation's gain loss is certified for every finite period, at most 1/1000 per unit a day for P ≤ 6 and 1/100 for P ≤ 43; the planner reports it | the certified bounds of the planner's high-budget, rotation and single-unit rules under FSRS-6 |
| [152](152-optimal-gain-and-bias-on-fsrs6-ask.md) | Withdrawn | Sent, then withdrawn 12-07: reviews are now due at 90% recall with no budget, so its optimality and rotation questions are moot | whether the planner's hold rule is gain- and bias-optimal, its bias loss against the best schedule, and the rotation certificate at long periods |
| [153](153-scheduling-is-fsrs6s-own.md) | Claude's research | Done: the removals are made; the pass tolerance and guess bound need a new basis (design Part D item 7) | every rule of ours that overrides or reinterprets FSRS-6's schedule at its default desired retention: removal list and items for the project lead |
| [154](154-pass-rule-and-guess-bound-under-fsrs.md) | Claude's research | Rule, applied (guess bound 1/10, the project lead's goal 12-07) | LESSON_AGREEING_SCORED's source; removes LESSON_COST_RATIO and P_STAR; MAX_GUESS |

## Economy (governs `game/src/core/economy.ts`)

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [14](14-economy-status.md) | Summary | Reference | What 11–13 settled. Its ungameable-pacing question stays unposed until a playtest shows the refund design does not feel right. |
| [76](76-side-currency-gated-by-learning.md) | Claude's research | Applied | Interactions besides learning: a second currency gated by collected node-days. Decision 2026-11-26. |
| [82](82-side-currency-incentives.md) | Claude's research | Applied in part (review 3 passed); R1, R2, R4 and the coin rate superseded by note 85 | Prices, returns and unlock cadence of the second currency (coins) |
| [84](84-coin-investment-ceiling.md) | Claude's research | Prop. 1 used by note 85; rest superseded by note 85 | Gating of coin investments against goals, opening prices and the goal ladder ratio (refines note 82) |
| [85](85-coin-parameters-from-the-balance-objective.md) | Claude's research | Applied (review 5 passed; decision 2026-11-26) | Puzzle bonus form; per-building coin price schedule, knowledge thresholds of coin items, session gaps |
| [88](88-puzzle-budget-and-monument-sizes.md) | Claude's research | Applied in part (reviews 4–5, 7, 8, 10 and 12 passed; §§4–4d adopted 2026-11-27) | Rule B's budget and split, the level factor k, monument sizes D_j (note 85) |
| [90](90-reference-path-member.md) | Claude's research | Rule (decision 2026-11-29, review 2 passed) | the reference path of note 88 §4 (ReferencePath in game/src/core/coin-schedule.ts): which planner run it is and how it is read |
| [95](95-puzzle-set-objective.md) | Claude's research | Decided 2026-11-30 (the project lead approved) | What ranks a course's puzzle count: at least one, opening early (P1); above that a maximal set feasible under rule (b), Rule M″, Prop. 8 and "fewer than skills", which maximal set being a chosen content input (P2); applied once a DAG produced by P exists (P3). No ask. |
| [116](116-puzzle-procedure-stress-test.md) | Claude's research | Procedure in use (grade 4 `puzzles` stage); the design space beyond whole-number operations, M3's threshold and the count's coin side open | how monument puzzles are generated, measured and chosen (note 76 §5, note 95) |
| [118](archive/118-exponential-prices-on-the-study-clock-ask.md) | Answered ask | Answered | design Part D item 2: applying note 12/13's P_n = kappa^(n-1) construction under the study-funded harvest |
| [119](119-puzzle-bonus-epsilon.md) | Claude's research | Open: ask for the outside researchers (R3 against the least budget; leave-one-out for a player who beats the curation) | ε of note 85 §1's B_p(g); game/src/core/puzzles.ts puzzleBonus; interfaces/src/engine/puzzle.ts epsilon |
| [118 answer](archive/118-exponential-prices-on-the-study-clock-answer.md) | Answer | Applied (decision 2026-12-02 "Skill prices grow by one multiplier, scaled from the first lesson to the end harvest") | design Part D item 2: topic prices P_i = P1 q^(i-1), the calibration and the planner's funding-epoch bound |
| [121](archive/121-ripening-and-exponential-prices-ask.md) | Answered ask | Answered, superseded by ask 123 | design Part D item 2 (a)-(b): the ripening window against note 118's answer, and its per-epoch credit cap |
| [122](archive/122-coin-prices-in-what-has-been-bought-ask.md) | Answered ask | Answered, superseded by ask 124 | design Part D item 3: coin prices as a function of upgrades bought |
| [121 answer](archive/121-ripening-and-exponential-prices-answer.md) | Answer | Applied (Theorem 1, eqs. 7–9: option B and the starting fund, same decision) | see the ask |
| [122 answer](archive/122-coin-prices-in-what-has-been-bought-answer.md) | Answer | Superseded by the 123–124 answer | see the ask |
| [123](archive/123-topic-price-multiplier-ask.md) | Answered ask | Answered | design Part D item 2: the topic price multiplier q |
| [124](archive/124-coin-prices-by-purchases-ask.md) | Answered ask | Answered | design Part D item 3: coin prices in what has been bought |
| [123–124 answer](archive/123-124-consolidated-answer.md) | Answer | Applied (coin rule II.19 in the game; q a liquidity-ratio measurement) | both asks; verifier [archive/123-124-verification.py](archive/123-124-verification.py) |
| [126](126-coin-prices-from-the-course-ask.md) | Open ask | On hold | design Part D item 3: a real-time coin income whose earnings by the last lesson do not depend on playtime or how often the player returns (the least fall of a kept skill's income, for each P); mid-course prices and monument prices (rewritten 12-07 from note 138) |
| [138](138-coins-on-the-memory-clock.md) | Claude's research | Partly settled | the total coin price; with the content ending at the last lesson, the bound P < (T + 30)/23 on puzzles unless income falls after the lessons (every coin rule); the current production allows 1; three ways out, each giving up one goal, the project lead's choice (§5) |
| [142](142-puzzle-count-from-the-walls.md) | Claude's research | Rule; count open | the number of puzzles a course has (Q-PUZZLESET): the most the leave-one-out wall allows; grade 4's count waits on the project lead's choice (note 138 §5); replaces note 95 P2 |
| [148](148-unreasonable-wait.md) | Claude's research | In progress | the leave-one-out wall's length, and through it the puzzle count (Q-PUZZLESET) and when coin buying ends |

## Coordinating the work

The research program on how content work is coordinated across Claude threads (note 92) and the asks it sends.

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [92](92-coordination-research-program.md) | Claude's research | Program index, open | the program of questions on coordinating content work across Claude threads: its decisions, their order, the inputs the asks cite (objective, measured record, model class), and each ask status |
| [94](94-fixes-and-construction.md) | Claude's research | C3 decided 2026-11-30: no new automated guard on the remaining work; C9: F0 stands (content separated; theory not separated, record exhausted) (no ask: the unknowns are this project's own process) | docs/workflow-correction.md W5, W6; review procedure |

## Numbers not in this folder

Every number below the next free one is either a note above, an ask or answer in
[`archive/`](archive/), or one of these, deleted when its question was
withdrawn or its content superseded (git keeps the text: `git show
<commit>^:<path>`). None holds an answer still in force.

| Numbers | What they were | Deleted in | Why |
|---|---|---|---|
| 23 (draft) | Procedure-inputs draft | dc4d9d55 | Renumbered as ask 24 |
| 45 | Discount-rate problem | 1603d2fb | Replaced by note 46 (objective without a discount); the discount left below B_lesson is ask 120 |
| 47 | Lesson menu size | 1603d2fb | Withdrawn: every ready lesson is offered (decision "No cap on the lessons a player takes") |
| 71 | A figure's inside (Book I) | 1603d2fb | Its depth reading withdrawn by note 73 |
| 87, 93, 96, 97, 103, 105–109, 111, 113–115 | Workflow and review-process research (note 92's programme) | 1603d2fb | Their questions were withdrawn by the project lead (questions.md "Questions withdrawn": Q-REVIEWROUNDS, Q-STALENESS, Q-LICENCE) or replaced by CLAUDE.md rule 11 (Q-ASKS) |
| 117 | Burst question under unlimited lessons (the store cap's replacement) | 1603d2fb | Settled by exponential skill prices (decision 2026-12-02) |
| 125 | Coin growth room | 60933421 | Rewritten as ask 126 |
| 130 | When a repeat is harmful (ask) | 6c745674 | Settled inside note 129 §3 |
| 132 | Family ranges | 6ef1ca03 | A pool is chosen, not drawn (no ranges to certify) |

## Other files

- [`certificates/`](certificates/): computer-checked certificates cited by
  the scheduler and Book I notes.
- [`fsrs_average_diagnostic.py`](fsrs_average_diagnostic.py): a diagnostic
  script for the FSRS results.

## Archive: asks sent to outside researchers, and their responses

References only. The rules taken from them live in procedure P, `docs/decisions.md`
and the notes above, which cite them; the status column says where.

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [16](archive/16-skill-structure-ask.md) | Question | Answered by 17, 18 | — |
| [17](archive/17-skill-structure-answer.md) | Answer | Answered; mostly unused | Data identification (§7.5), which under the fixed-DAG decision can only evaluate after release. Note 42 derives lesson and review rules from Q3 (optimal tests and banks). |
| [18](archive/18-skill-atoms-and-granularity-answer.md) | Answer | Answered | §7.6, §7.8. Q7(d) is the proof that named concepts cannot recover atoms (behind rule 4 of `CLAUDE.md`). |
| [19](archive/19-construction-ambiguity-ask.md) | Question | Answered by 20 | — |
| [20](archive/20-construction-ambiguity-answer.md) | Answer | Answered; R5–R6 not applied | §7.8. R4 (base by expected cost) is superseded by 43. |
| [21](archive/21-trial-run-euclid-book-one-ask.md) | Trial run as a question | Answered by 22 | — |
| [22](archive/22-euclid-book-one-answer.md) | Answer | Answered | §7.9. Its in-game experiments have no plan. |
| [24](archive/24-procedure-inputs-ask.md) | Question | Answered by 26 | — |
| [26](archive/26-procedure-inputs-answer.md) | Answer | Partly applied | §7.10. Item 3 (keys) applied; items 2 (width cap) and 4 (tool unlock) never set. |
| [27](archive/27-gates-generators-ties-ask.md) | Question | Answered by 28 | — |
| [28](archive/28-gates-generators-ties-answer.md) | Answer | Partly applied | §7.11. |
| [29](archive/29-scale-delays-decisions-ask.md) | Question | Answered by 31 | — |
| [30](archive/30-rigid-realization-ask.md) | Question | Answered by 32 | — |
| [31](archive/31-scale-delays-decisions-answer.md) | Answer | Answered | §7.12 (pricing, decisions). |
| [32](archive/32-rigid-realization-answer.md) | Answer | Answered | §7.12 (forcing with coupled givens, free readings). |
| [33](archive/33-content-blind-pricing-ask.md) | Question | Answered by 34, 35 | — |
| [34](archive/34-content-blind-pricing-answer.md) | Answer | Applied (K1) | §7.14. K1 lesson availability is a gate; K2–K3 review pricing not recorded by any build. |
| [35](archive/35-containment-gate-answer.md) | Answer | Applied | §7.14 (gates from the registry). |
| [36](archive/36-certifying-route-sets-ask.md) | Question | Answered by 37 | — |
| [37](archive/37-certifying-route-sets-answer.md) | Answer | Applied | §7.15 item 12. |
| [38](archive/38-hands-on-tasks-ask.md) | Question | Answered by 38 resolution | — |
| [38 resolution](archive/38-hands-on-task-answer.md) | Answer | Applied | Note 15 §7.18 (P's *Translate* step; §7.16 rule 4 and order of work point to it); `procedure/` step 5 (`translation.json`, `check.py --stage translate`); gates G11–G16. What code cannot check is in the audit. |
| [43](archive/43-declaring-the-base-ask.md) | Question | Answered | Common base and placement without learner data. |
| [43 resolution](archive/43-declaring-the-base-answer.md) | Answer | Applied | Note 15 §7.15 item 6 and §7.8 item 4; placement (Q3) not built. Its base rule (direct gesture primitives) was replaced on 12-03 by P "Where the graph starts". |
| [23](archive/23-interface-composition-ask.md) | Question | Answered by 25 | — |
| [25](archive/25-interface-composition-answer.md) | Answer | Adopted, mostly not built | Decision 2026-11-24 "Rules for composed skill tests". C1 logging partly enforced (G9); C2–C7 not built (audit gap 7). |
| [102](archive/102-pick-law-objective-ask.md) | Question | Answered | Not determined (the no-decision row: the renderer's set pick stays). Production equality does not decide step identity: under literal equality of port assignments a reordered pick is another input (U_bind = 0), under a declared symmetry quotient the same (U_bind = 1); the answer names the clause either reading needs. H needs no length limit at a variadic port (its lists are bounded by the display). Graded C, A4 amended. [Research note](102-pick-law.md) |
| [02](archive/02-index-coverage-ask.md) | Question | Answered by 03 | — |
| [03](archive/03-index-coverage-answer.md) | Answer | Applied | Scheduler design constraints. |
| [04](archive/04-approximability-ask.md) | Question | Answered by 05 | — |
| [05](archive/05-approximability-answer.md) | Answer | Applied | Scheduler design constraints. |
| [06](archive/06-realistic-laws-ask.md) | Question | Answered by 08 | — |
| [08](archive/08-realistic-laws-answer.md) | Answer | Applied | Scheduler design constraints (summarized in 09). |
| [41](archive/41-value-of-a-learned-unit-ask.md) | Question | Answered | Long-run value of a learned unit and lesson choice. |
| [41 resolution](archive/41-learned-unit-value-answer.md) | Answer | Applied | `game/src/core/value.ts` (terminal value, lesson offers); decision of 2026-11-25 on notes 41–44. |
| [42](archive/42-pass-rules-ask.md) | Question | Answered | Lesson pass rules and review stopping. |
| [42 resolution](archive/42-pass-rules-answer.md) | Answer | Applied | `game/src/core/lesson.ts` (lesson rule), `review.ts` (review sizing); decision of 2026-11-25 on notes 41–44. |
| [44](archive/44-standard-durations-ask.md) | Question | Answered | Standard task durations. |
| [48](archive/48-bias-terminal-value-ask.md) | Question | Answered | Bias terminal value, planner loss and quit regret. |
| [48 resolution](archive/48-bias-terminal-value-answer.md) | Answer | Applied | No all-state discount threshold. The planner uses the certified singleton continuation and logs its C1 bounds. The quit payoff diverges. |
| [49](archive/49-planner-certificates-and-quitting-ask.md) | Question | Answered | In the game model all three high-budget deficit ratios are below ten and all three low-budget gain gaps are below one node. From empty, gain-optimal policies exist with finite bias and their bias supremum is finite, selecting O+. The class-wide worst relative quit loss is 100%. [Research note](archive/49-planner-certificates-and-quitting-answer.md) · [2026-11-26 addendum](archive/49-planner-certificates-and-quitting-ask.md#addendum-2026-11-26-the-model-the-game-runs-and-which-part-of-q2b-still-decides-anything) |
| [44 resolution](archive/44-standard-durations-answer.md) | Answer | Applied | `procedure/durations.py` (τ = U, budget charge H); decision of 2026-11-25 on notes 41–44. |
| [11](archive/11-economy-pacing-ask.md) | Question | Answered by 12, 13; Q1's answer (the store cap) removed 2026-12-01, replaced by exponential skill prices (decision 2026-12-02 "Skill prices grow by one multiplier, scaled from the first lesson to the end harvest") | [`questions.md`](../questions.md) Q-PACING |
| [12](archive/12-economy-pacing-answer.md) | Answer | Applied | Decisions on income and completion. |
| [13](archive/13-performance-currencies-harvest-answer.md) | Answer | Applied | Study-funded capped harvest. |
| [49 resolution](archive/49-planner-certificates-and-quitting-answer.md) | Answer | Applied | High-budget planner continuation (`game/src/core/prefix.ts`), low-budget maintenance rule, quitting result; decision 2026-11-26 "Problem 49 answered". |
