# Theory notes: index

This folder organises the mathematics the project needs: models,
definitions, theorems and derivations, plus the asks sent to the outside
researchers and their answers. It is not a rulebook (decision 2026-11-30 "Theory holds mathematics; workflow rules live in docs/workflow.md"). A rule
that uses a result lives where it is enforced: game and pipeline rules in
code and data with tests that point back here, and workflow rules in
[`../workflow.md`](../workflow.md). Some older notes still state rules
inline. Those rules are moving out (the "Carried into" column says where
each one lives now), and the notes in the last section are historical
process notes. Keep this index current: a new note gets a row in the
commit that adds it, and a row's status changes in the commit that
changes it.

**Status**

- **Open:** a question with no answer yet. Do not settle it by invention
  (see [`CLAUDE.md`](../../CLAUDE.md), "How to settle an open question").
- **Answered:** a resolution exists. Rules taken from it are binding only
  where they were carried into note 15 §7, `procedure/` or
  [`decisions.md`](../decisions.md); the "Carried into" column says where.
- **Applied:** answered and built into the code or the checks.
- **Reference:** a formulation, summary or record. Read it for context.
- **Superseded:** kept for the record; follow the pointer.

The rulebook for building skill DAGs, once note 15 §7, is now
[**procedure P**](../../procedure/P.md) (same numbering, §7.1 to §7.18;
decision 2026-11-30 "Note 15 §7 moves to procedure/P.md"). §7.17 there
resolves conflicts between its earlier and later sections. What the research established but
the workflow does not yet enforce is in
[`../audit-research-vs-workflow.md`](../audit-research-vs-workflow.md).

Next free number: **114**.

## Skill structure and the DAG (governs content builds)

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [15](15-skill-structure-formulation.md) | Formulation and procedure | **Binding (§7)** | What the skills are and how to find them. §7.3 procedure P; §7.16 order of work and worked-solution rules; §7.17 conflict resolutions. §§0–6 and 8 are background; §9 is a to-do list partly struck. |
| [16](16-open-problem-skill-structure.md) | Question | Answered by 17, 18 | — |
| [17](17-skill-structure-resolution.md) | Answer | Answered; mostly unused | Data identification (§7.5), which under the fixed-DAG decision can only evaluate after release. Note 42 derives lesson and review rules from Q3 (optimal tests and banks). |
| [18](18-skill-atoms-and-granularity.md) | Answer | Answered | §7.6, §7.8. Q7(d) is the proof that named concepts cannot recover atoms (behind rule 4 of `CLAUDE.md`). |
| [19](19-open-problem-construction-ambiguity.md) | Question | Answered by 20 | — |
| [20](20-construction-ambiguity-resolution.md) | Answer | Answered; R5–R6 not applied | §7.8. R4 (base by expected cost) is superseded by 43. |
| [21](21-trial-run-euclid-book-one.md) | Trial run as a question | Answered by 22 | — |
| [22](22-euclid-book-one-resolution.md) | Answer | Answered | §7.9. Its in-game experiments have no plan. |
| [24](24-open-problem-procedure-inputs.md) | Question | Answered by 26 | — |
| [26](26-procedure-inputs-resolution.md) | Answer | Partly applied | §7.10. Item 3 (keys) applied; items 2 (width cap) and 4 (tool unlock) never set. |
| [27](27-open-problem-gates-generators-ties.md) | Question | Answered by 28 | — |
| [28](28-gates-generators-ties-resolution.md) | Answer | Partly applied | §7.11. G6–G7 (derived grammar) applied for Book I. |
| [29](29-open-problem-scale-delays-decisions.md) | Question | Answered by 31 | — |
| [30](30-open-problem-rigid-realization.md) | Question | Answered by 32 | — |
| [31](31-scale-delays-decisions-resolution.md) | Answer | Answered | §7.12 (pricing, decisions). |
| [32](32-rigid-realization-resolution.md) | Answer | Answered | §7.12 (forcing with coupled givens, free readings). |
| [33](33-open-problem-content-blind-pricing.md) | Question | Answered by 34, 35 | — |
| [34](34-content-blind-pricing-resolution.md) | Answer | Applied (K1) | §7.14. K1 lesson availability is a gate; K2–K3 review pricing not recorded by any build. |
| [35](35-containment-gate-resolution.md) | Answer | Applied | §7.14 (gates from the registry). |
| [36](36-open-problem-certifying-route-sets.md) | Question | Answered by 37 | — |
| [37](37-certifying-route-sets-resolution.md) | Answer | Applied | §7.15 item 12; gate G7 and brainstorm 08 §4.1. |
| [38](38-open-problem-hands-on-tasks.md) | Question | Answered by 38 resolution | — |
| [38 resolution](38-hands-on-task-resolution.md) | Answer | Applied | Note 15 §7.18 (P's *Translate* step; §7.16 rule 4 and order of work point to it); `procedure/` step 5 (`translation.json`, `check.py --stage translate`); gates G11–G16. What code cannot check is in the audit. |
| [39](39-sampling-the-domain-resolution.md) | Claude's research | Applied | Sampling the domain (S1–S5); `procedure/` step 1 artefacts; `content/grade4/DOMAIN.md`. |
| [50](50-sampling-from-historical-papers-resolution.md) | Claude's research | Applied | Sampling when the instruments are historical papers (H1–H4, H4 amended after domain review 3: a closed set of editions, every reproducing part matched in each); `content/euclid-book1/DOMAIN.md`, `content/euclid-book1/procedure/domain/search/editions.py`. |
| [51](51-indirect-proofs-in-traces-resolution.md) | Claude's research | Applied | How a worked solution that argues by contradiction is stored and checked: `kind: "suppose"` scopes in `procedure/check.py` and `procedure/README.md`. |
| [52](52-supposing-a-position-resolution.md) | Claude's research | Applied | An indirect proof that supposes a position the figure cannot show: the supposition alone stands for the figure (`POSITIONAL_FACTS`, `procedure/check.py`). |
| [53](53-search-cost-of-long-items-resolution.md) | Claude's research | Answered | Search cost of long items, from note 37: with moves that read only their inputs, admitted routes use only relevant moves, forcing is a closure test, and the price grows with construction moves, not inferences. Applies at the Interfaces step. The build limit and note 37 Q3 costs are still unowned; the ask waits until an item's price exceeds a limit. |
| [54](54-choices-at-inference-sites-resolution.md) | Claude's research | Applied | How a trace records a pick at an inference site (`pick: {goal, menu}`, step type `pick:<goal>:<rule>`) and a choice of method (a plan decision); `procedure/check.py`, `procedure/README.md`. |
| [55](55-granted-results-and-obligations-resolution.md) | Claude's research | Applied | A result an item grants by name ("having proved", "assuming") is a premise of its statement, not a §7.12 item 4 obligation; a grant covers only what it names; `families.json` (`granted`, palette masks). |
| [56](56-correct-by-construction-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | Every check of the workflow, and the construction that replaces it: `procedure/construct.py` (B, split, anchors, selection, supports), `interfaces/src/engine/compile.ts` (items compiled from traces). Which checks stay (reproduction, oracle, judgment) and why; editing a check or constructor is a decision. Rule 12 of `CLAUDE.md`. |
| [66](66-tools-as-the-only-write-path-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | Tools as the only write path: audit of rule 12; precedents that guide and block at once; `procedure/pipeline.py` (stages, ledger), `verify.py` (small checker), `kernel.json` (blessing), `hooks/protect.py` (edit guard), `ask.py` (research asks). Rule 13 of `CLAUDE.md`; decision 2026-11-26 "Tools are the only write path". |
| [67](67-dag-and-durations-stages-resolution.md) | Claude's research | Being applied | The DAG and standard-duration stages: measured defects; C1–C11 (least realization per family, a single-step gate per atom, calls matched by contract, union-over-items edges, one-new-unit and availability as reproductions, provisional marks); durations features per commit mode, per-item table, lesson and review composition. `procedure/dag.py`, `procedure/durations.py`. |
| [57](57-rivals-at-inference-sites-resolution.md) | Claude's research | Applied | Rivals at an inference site: any non-base palette card with a binding whose result contains a statement of the goal's kind, whatever its role; every card searched or the menu is incomplete; ports and conclusion kinds are the production's declarations. |
| [58](58-goal-of-the-last-step-resolution.md) | Claude's research | Applied | The goal of a step is the kinds its readers read; the last step's reader is the family's check, so its goal is the kinds of the facts the check reads (clarifies note 54 C1). |
| [59](59-degenerate-figures-resolution.md) | Claude's research | Applied | A box may leave out only configurations where the item's own figure collapses, stopping short by the domain's margins; a method meets its own coincidences and never cuts the box. |
| [60](60-degenerate-figures-names-resolution.md) | Claude's research | Applied | A configuration is degenerate only where the item's statement no longer describes a figure; letters falling together are a case of the item, given one name and met by each method; the margin follows the collapse, not the parameter. |
| [61](61-reading-and-proving-coincidences-resolution.md) | Claude's research | Applied | A step reads only co-exact features off a figure; exact relations among the givens are data the family states; a method's free choices avoid coincidences; a figure snaps to an exact relation it fails by less than the angle margin. |
| [62](62-which-relations-snap-resolution.md) | Claude's research | Applied | A family declares exactly the exact relations some reading depends on, found by a reading check run on every trace; a relation is measured on every point that shows it; two relations snap together only where their joint relation is within the margin, else the configuration is left out. |
| [63](63-measuring-three-points-on-a-line-resolution.md) | Claude's research | Superseded in part | Three points on one line are measured as a point off a line the figure draws (no undrawn chord); a gap subtends asin(gap / scale); the scale is a length the box bounds; a method's free extents keep its readings out of the margin. H1, H2 and H5 are replaced by note 64. |
| [64](64-one-measure-for-every-reading-resolution.md) | Claude's research | Applied | Each exact relation has one measure fixed by its form (a point at a point or on a line by its gap; an angle collapse by the bend read on the shorter arm), and each reading by the form of what it reads, with nothing drawn counted; a narrow reading is charged only to relations it bounds that are themselves within the margin; a snap moves in the figure and never more than the margin; the scale is the shortest given length, never under a fifth of the longest; a method's reading never cuts the box; a sweep is a test at a stated risk. |
| [65](65-the-items-readings-and-the-snaps-move-resolution.md) | Claude's research | Applied | The box's readings are a construction over the item's figure (the given points and lines, and the construction the statement fixes), fixed before any trace, so no method's choice gates a snap or cuts the box; every snap's move is measured on the points after the best similarity, whatever the relation, and must be within the margin; a point is named on a line where the item's figure puts it there, and a bend beside an arm within the margin is charged to that pair; the ratio rule binds the sides of the figure the item names, and J5's floor rests on the canvas fitting the whole figure. |
| [40](40-worked-solution-rules-review.md) | Claude's review | Applied | §7.16 rules 8–13; `procedure/check.py`, gate G10. |
| [43](43-open-problem-declaring-the-base.md) | Question | Answered | Common base and placement without learner data. |
| [43 resolution](43-declaring-the-base-resolution.md) | Answer | Applied | Note 15 §7.15 item 6 and §7.8 item 4; `procedure/check.py` (B = direct gesture primitives). Placement (Q3) not built. |
| [70](70-items-figure-closed-snaps-and-stop-grids-resolution.md) | Claude's research | Applied | The item's figure is note 59 D1's (the givens, what the hypothesis draws, the points the conclusion names, and a unique answer), built from each family's construction; a snap is closed (every declared relation is measured again after it, and snaps jointly or is left out); a snap's move is measured on the figure the reader is shown; a relation is snapped by the measure of the form its statement gives it, with the readings it bounds charged to it; edge grids cover every stated bound of the box, 500 draws within three margins of each. |
| [72](72-stated-method-gates-resolution.md) | Claude's research | Rule (decision 2026-11-26, "Stated-method realizations for families no whole-outcome realization can ship") | the gate realization of a family whose every whole-outcome realization fails §7.15 item 1 (note 15 §7.14 item 4; note 35 L1-L2) |
| [71](71-a-figures-inside-resolution.md) | Claude's research | Superseded by [73](73-readings-through-known-lines-resolution.md) | A figure the statement speaks of by its area (compared, or divided by a line) is read by its depth, the largest distance an inside point can keep from every side; where that is within the margin no point can be read inside it, and the box leaves the configuration out. |
| [73](73-readings-through-known-lines-resolution.md) | Claude's research | Applied | The box is cut only by J2's readings over the item's figure (note 71's depth reading is withdrawn); a reading of three points on one line, two of them on a line the trace holds, is the reading of the third on that line, measured by the bend over that line's farthest named points; a meeting point's order is not measured twice. |
| [74](74-one-relation-one-reading-resolution.md) | Claude's research | Applied | A reading whose boundary is a declared relation of the same points takes that relation's measure (J4 governs the rest); a reading through a line the trace holds is the third point's gap, the line's two points read apart; a stop grid counts only kept draws and reports short strips. |
| [77](77-two-way-decisions-are-one-unit-resolution.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-6): a computed decision is keyed by goal, feature and option set; anchor_order takes a sampled anchor only if its restricted certified support shows every outcome, else writes step:<production> over the bank's inputs plus the production's declared input domain (refused if in_bounds or run fails on it); with no declared domain and one outcome on the bank, the decision is committed but is not a unit; item 13's option key stays for inference picks and method choices | the unit of a decision step whose options are the outcomes of one test (note 15 §7.15 item 13, §7.9 rule 3) |
| [83](83-declared-relations-and-one-angle-stop-resolution.md) | Claude's research | Applied | Every declared relation, snapped incidences included, is read once by its own measure, also through points the statement constructs on its lines and through what the trace holds; a named figure's angle stop is its collapse, by the bend; no reading between figures the statement does not relate; a held line fixes a line only through two points apart; grids cover snapped relations and give short strips' reasons from their counts. Input to the translate stage's certification of the parameter ranges. |
| [89](89-dag-from-a-specified-theory-resolution.md) | Claude's research | Answered from existing results; no new rule; no research ask (A1 exit) | what a fully specified theory supplies to procedure P and to judging a DAG; why no research ask is sent (research-asks.md A1) |

## Interfaces

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [23](23-open-problem-interface-composition.md) | Question | Answered by 25 | — |
| [25](25-interface-composition-resolution.md) | Answer | Adopted, mostly not built | Decision 2026-11-24 "Rules for composed skill tests". C1 logging partly enforced (G9); C2–C7 not built (audit gap 7). |
| [68](68-lesson-refusal-bound-resolution.md) | Claude's research | Resolution: three tries per commit site | interfaces/src/engine/session.ts; items.json cap.refused_in_lesson; procedure/durations.py |
| [69](69-compiled-offers-and-wrong-acts-resolution.md) | Claude's research | Resolution: offers from the display, wrong acts set their product (compiler pending inputs) | interfaces/src/engine/compile.ts (what a compiled item offers and what a wrong act does) |
| [78](78-gesture-time-in-template-selection-resolution.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-6; applying rule 5 waits on certify recording results): a drag is infeasible where the field has at least its e and is faster for every shared operator vector (removes no grade 4 drag); the certificates record each type's result set R_T; ranking e counts only responses in R_T (a declared convention; rule 8's law where R_T has one value); a number board's detents are R_T at hundred-chart positions (layout selected by rule 11 except the last tie), values 0-199, so 36 grade 4 boards shrink and 11 move to their next template (provisional until R_T is recorded); slips and written-form fit are worked in note 79 | which step types may take a drag template (note 15 §7.18 rules 6, 9, 11); the instrument's commit-time model |
| [79](79-column-digits-and-slips-resolution.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-9): rule 10 puts each column product in a chart cell; columns and cells per row are the maximum over the family's certified Θ (final-carry column, two regroup cells for zero columns), recorded by the certify tools and drawn from the start; one shared tray, tile-to-cell decoded by the cell, for types whose every occurrence has a cell; a product pv.compose reads at every parameter goes straight to its answer cell; otherwise it waits in a working cell and the no-carry answer digit is a missing copy step (note 43's base), the carry one pv.ones; such an answer cell takes the gesture of the committed carry outcome, and in a test, acts after any wrong commit stay available: out of bounds they are unscored, in bounds they are graded on their actual inputs both ways (session.ts unscored mark and blame.ts grading for their owners); slips per template never reach 1/2; open: physical size, put-back, long-division bring-down | the template and layout for a step whose product the written method writes at a place (note 15 §7.18 rules 8, 10, 11); the slip term s of drag against entry |
| [80](80-response-carriers-per-item-resolution.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-3): a chart cell's tray offers its declared language 0-9 (a cell's language, unlike a type-sized board), so the zero types take it and no 0 is typed; pv.add_ten and pv.digit_up keep boards; rule 6: a drag with equal drag count and ranking e no worse but a higher worst-case inspected-item bound at every commit is infeasible (board minus tray = n_t + r - 11), which gives boards for pv.ones and pv.tens; sub_multi accepted under rule 7(d); the carry case goes to note 81 | the choice between tile-to-cell and type-sized boards for chart digit types (note 15 §7.18 rules 6, 7, 10, 11; note 79 §2.1) |
| [81](81-learning-cost-in-template-selection-resolution.md) | Claude's research | Adopted rule (decision 2026-11-26, after reviews 1-2): rule 7, the last rule 11 criterion before the canonical tie-break, is the smallest number of distinct response carriers in the whole build (rules learned once; cognitive complexity theory gives the direction); it puts pv.ones on the tray, pv.tens stays on its board by rule 6; an optional ask for a per-rule learning time (to override rule 6 for pv.tens) exits at A2 until the course plan counts carrying columns | whether and where note 15 §7.18 rule 11 counts the interface rules a player must learn (notes 78 §6, 79 §6, 80 §3.3) |
| [86](86-menu-exclusions-judged-rendered-resolution.md) | Claude's research | **Adopted 2026-11-26** (passed review 4): a look that finds a template wrong prompts a reading of the family's checked method for the step's assessed act (rule 1); a stated act, kept as a sourced input, is applied by a test of its form (rule 8: language-complete templates pass, result-narrowed menus fail) and relation (rule 10), a relation missing from the signature goes to the trace stage (rule 2), an unstated act changes nothing; reruns and screen changes attach before and after previews | whether a subject may declare which templates a step type may take (CLAUDE.md rule 5, note 15 §7.18 rules 6, 8, 11), and how a selection rule that changes what a player sees is judged |
| [91](91-free-commits-carry-no-evidence-resolution.md) | Claude's research | Rule (decision 2026-11-30, "Note 91 adopted"; review 3 passed) | note 15 §7.18 rules 8-9 ("required commit context"); note 72 §5 second open item; the translate stage's selection over e |
| [98](98-ranking-degenerate-contexts-resolution.md) | Claude's research | Adopted rule (decision 2026-11-30, after reviews 1–36; passed round 19): for |R_T| ≥ 2 a template ranks under rule 8's law only where the range condition holds at a required context and every selectable template is at 0 (§7.2's reason and consequence together); changes nothing on grade 4 | note 78 rule 4; note 15 §7.18 rule 11 (largest least e) |
| [99](99-ranking-one-result-many-bindings-resolution.md) | Claude's research | In progress | note 78 §7.2 at contexts with more than one legal binding; grade 4's rank stage and record |
| [100](100-binding-counts-grade4-resolution.md) | Claude's research | Parked on note 104 after round 9 (reviews 15, 16): a binding is a port function up to the declared port symmetries; set against ordered measured (the set pick refuses 119 families); the ordered reading is what note 104 proposes | note 69 §4 rule 4 at grade 4's translate, certify, rank and record stages; grade 4's `ports` pick law (§7.18 rule 6); note 99 §4 step 1 |
| [101](101-chart-cells-across-methods-resolution.md) | Claude's research | Rule (decision 2026-11-30, "Chart products across methods"; round 13 passed): cells by Rule C″ (the per-trace rank where valid, else the least colouring of the conflict graph), keys by Rule K (instance keys where they need no more copy commits at every play) | note 79 §2.2's cell counts and keys, and a product's cell, when one commit occurs in several worked solutions; note 78 §2's L; interfaces/src/engine/compile.ts chart placement; grade 4 procedure/tools/chart.py |
| [102](102-open-problem-pick-law-objective.md) | Question | Answered | Not determined (the no-decision row: the renderer's set pick stays). Production equality does not decide step identity: under literal equality of port assignments a reordered pick is another input (U_bind = 0), under a declared symmetry quotient the same (U_bind = 1); the answer names the clause either reading needs. H needs no length limit at a variadic port (its lists are bounded by the display). Graded C, A4 amended. [Research note](102-pick-law-resolution.md) |
| [104](104-ordered-pick-objective-resolution.md) | Claude's research | Adopted rule (decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures (note 104)", after reviews 17-18): the pick ordered (fidelity) and every sort-respecting port function at single-input and bounded ports of an unmixed signature (no two ports of one sort of which one takes a list), no law stated on a mixed one (the adopted menus rule, priced by the durations box and note 80); `*` lists have a supremum no option attains, so their size bound is research and distinct lists run as an undecided interim | grade 4's `ports` pick law (§7.18 rule 6, note 69 §4 rule 1); parks note 100 §2 item 4 |
| [106](106-real-box-certificates-resolution.md) | Claude's research | Round 8, stopped at A2's exit (§10): two pending inputs (proof_reach; float_bound: library bounds and tests the margin does not reach) settled first, §10.3 the program index; status quo (supports outstanding) runs; for review | note 15 §7.18 rule 12 for families with real ranges; the resolution of problem 38 §6 cell format; a subject's certify stage |
| [110](110-undo-and-test-tries-resolution.md) | Claude's research | Round 12 in review: §3 derived (finite budget counting accepted commits, the submissions, a finished guide; under theory 69 §4's offers, F1 in every mode, F2 excluded by note 15 §7.9 item 4); 4a: the test's (form, undo) pairs reduce to undo (the sort channel, at most 31 items, recorded); §4: the guide takes U3 (ask.py draft undo-guide, separated); lessons and tests: U0 infinite, U1, U2, U8 fail the deadline, U3 and the accepted-cap options tie at the gain level of minimax regret; the regret at unequal gain has two readings (draft undo-lessons-tests, A2's exit); under the gain-level reading a sourced range on encoding and the kept record is missing (note 112); U3 runs meanwhile as an unsourced interim (decision 2026-11-30)  | interfaces/src/engine/session.ts (offers at a bound, undo, test commits, submissions); game/src/content/stub.ts and fallback.ts (rule 4); items.json cap.kept_at_commit, cap.done_after_act, cap.undo (guide 0)  |
| [112](112-undo-encoding-sources-resolution.md) | Claude's research | Round 2 in review: sources read (Corbett & Anderson 2001, Waalkens et al. 2013 bear; others in direction only or on 68 §5's quantity); a range must cover the kept record (completion, method, order; 167 of 179 items lose completion on any undo); declared range (iv): permission to withdraw kept commits does not raise encoding; under it U3 has zero regret in lessons and tests (separated) | note 110 4e (the declared range it needs) |

## Scheduler and memory (governs `game/src/core/`)

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [01](01-formulation.md) | Formulation | Reference | The model the scheduler is derived from. |
| [02](02-open-problem-index-coverage.md) | Question | Answered by 03 | — |
| [03](03-index-coverage-resolution.md) | Answer | Applied | Scheduler design constraints. |
| [04](04-open-problem-approximability.md) | Question | Answered by 05 | — |
| [05](05-approximability-resolution.md) | Answer | Applied | Scheduler design constraints. |
| [06](06-open-problem-realistic-laws.md) | Question | Answered by 08 | — |
| [07](07-learned-models.md) | Note | Reference | Learned memory models as a possible later layer; not adopted. |
| [08](08-realistic-laws-resolution.md) | Answer | Applied | Scheduler design constraints (summarized in 09). |
| [09](09-status-after-three-rounds.md) | Summary | Reference | What notes 02–08 settled. |
| [10](10-simulation-results.md) | Simulation | Applied | Decision "The scheduler is derived": rollout planner over capped component FSRS. Note 41 answers the terminal-value question. Real-learner validation remains open. |
| [41](41-open-problem-value-of-a-learned-unit.md) | Question | Answered | Long-run value of a learned unit and lesson choice. |
| [41 resolution](41-learned-unit-value-resolution.md) | Answer | Applied | `game/src/core/value.ts` (terminal value, lesson offers); decision of 2026-11-25 on notes 41–44. |
| [42](42-open-problem-pass-rules.md) | Question | Answered | Lesson pass rules and review stopping. |
| [42 resolution](42-pass-rules-resolution.md) | Answer | Applied | `game/src/core/lesson.ts` (lesson rule), `review.ts` (review sizing); decision of 2026-11-25 on notes 41–44. |
| [44](44-open-problem-standard-durations.md) | Question | Answered | Standard task durations. |
| [45](45-open-problem-discount-rate.md) | Question | Withdrawn | Superseded by 46 (objective: gain, then bias) and 48 Q1 (terminal value; δ₀). The game's δ = 1/180 remains provisional by the resolution of 48. |
| [46](46-the-learning-objective.md) | Claude's research | Decided | The scheduler's objective: gain first, then bias. δ is a computational device. Decision 2026-11-25. |
| [47](47-lesson-menu-size.md) | Claude's research | Applied | The lesson offer is min(ℓ + 1, frontier): `game/src/core/game.ts`; decision 2026-11-25. |
| [48](48-open-problem-bias-terminal-value.md) | Question | Answered | Bias terminal value, planner loss and quit regret. |
| [48 resolution](48-bias-terminal-value-resolution.md) | Answer | Applied | No all-state discount threshold. The planner uses the certified singleton continuation and logs its C1 bounds. The quit payoff diverges. |
| [49](49-open-problem-planner-certificates-and-quitting.md) | Question | Answered | In the game model all three high-budget deficit ratios are below ten and all three low-budget gain gaps are below one node. From empty, gain-optimal policies exist with finite bias and their bias supremum is finite, selecting O+. The class-wide worst relative quit loss is 100%. [Research note](49-planner-certificates-and-quitting-resolution.md) · [2026-11-26 addendum](49-open-problem-planner-certificates-and-quitting.md#addendum-2026-11-26-the-model-the-game-runs-and-which-part-of-q2b-still-decides-anything) |
| [44 resolution](44-standard-durations-resolution.md) | Answer | Applied | `procedure/durations.py` (τ = U, budget charge H); decision of 2026-11-25 on notes 41–44. |
| [75](75-planner-objective-below-hold-resolution.md) | Claude's research | Rule | Below the hold budget the planner scores rollouts undiscounted, as the average-reward improvement step on the basket rule, with the basket rule's relative value at the leaf; gain at least the basket rule's. `game/src/core/value.ts`, `planner.ts`; decision 2026-11-26. |

## Economy (governs `game/src/core/economy.ts`)

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [11](11-open-problem-economy-pacing.md) | Question | Answered by 12, 13 | — |
| [12](12-economy-pacing-resolution.md) | Answer | Applied | Decisions on income and completion. |
| [13](13-performance-currencies-harvest.md) | Answer | Applied | Study-funded capped harvest. |
| [14](14-economy-status.md) | Summary | Reference | What 11–13 settled. Its ungameable-pacing question stays unposed until a playtest shows the refund design does not feel right. |
| [76](76-side-currency-gated-by-learning-resolution.md) | Claude's research | Applied | Interactions besides learning: a second currency gated by collected node-days. Decision 2026-11-26. |
| [82](82-side-currency-incentives-resolution.md) | Claude's research | Applied in part (review 3 passed); R1, R2, R4 and the coin rate superseded by note 85 | Prices, returns and unlock cadence of the second currency (coins) |
| [84](84-coin-investment-ceiling-resolution.md) | Claude's research | Prop. 1 used by note 85; rest superseded by note 85 | Gating of coin investments against goals, opening prices and the goal ladder ratio (refines note 82) |
| [85](85-coin-parameters-from-the-balance-objective-resolution.md) | Claude's research | Applied (review 5 passed; decision 2026-11-26) | Puzzle bonus form; per-building coin price schedule, knowledge thresholds of coin items, session gaps |
| [88](88-puzzle-budget-and-monument-sizes-resolution.md) | Claude's research | Applied in part (reviews 4–5, 7, 8, 10 and 12 passed; §§4–4d adopted 2026-11-27) | Rule B's budget and split, the level factor k, monument sizes D_j (note 85) |
| [90](90-reference-path-member-resolution.md) | Claude's research | Rule (decision 2026-11-29, review 2 passed) | the reference path of note 88 §4 (ReferencePath in game/src/core/coin-schedule.ts): which planner run it is and how it is read |
| [95](95-puzzle-set-objective-resolution.md) | Claude's research | Decided 2026-11-30 (Anthony approved) | What ranks a course's puzzle count: at least one, opening early (P1); above that a maximal set feasible under rule (b), Rule M″, Prop. 8 and "fewer than skills", which maximal set being a chosen content input (P2); applied once a DAG produced by P exists (P3). No ask. |

## Workflow and coordination (historical)

Process notes, kept for the record. None of them is reviewed or extended, and none states a rule in force: workflow rules are in [`../workflow.md`](../workflow.md) and their measurements in [`../process-measurements/`](../process-measurements/) (decision 2026-11-30 "Theory holds mathematics; workflow rules live in docs/workflow.md").

The research program on how content work is coordinated across Claude threads (note 92) and the asks it sends.

| Note | Kind | Status | Governs / carried into |
|---|---|---|---|
| [87](87-workflow-overregulation-audit-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | the workflow's own rules: kernel scope, blessing licences, tool re-reviews, and what a review finding must show (docs/workflow-correction.md W1, W5, W7, W8; CLAUDE.md rules 12-14) |
| [92](92-coordination-research-program-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | the program of questions on coordinating content work across Claude threads: its decisions, their order, the inputs the asks cite (objective, measured record, model class), and each ask status |
| [93](93-long-stage-runs-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | note 92 C6: procedure/pipeline.py run (inputs recorded as read at the start; other files free to change) and every unit-by-unit stage tool (units kept with the stage input digest) |
| [94](94-fixes-and-construction-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | docs/workflow-correction.md W5, W6; review procedure |
| [96](96-review-detection-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | Note 92 C2 on M9: full review of every artefact stays; theory rounds read by two independent reviewers (one reviewer separated against; two vs three not separated); content not separated |
| [97](97-reviewer-focus-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | Whether paired theory reviewers get different focus: GG (status quo), GF (generalist + rotating focus, myopia-safe), FF; cuts derived; d_f, d_o and generalist dependence measured by M10′ |
| [103](103-rounds-per-note-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | Why theory notes take many rounds: defect fixes breed most later findings; side-claim handling not separated, status quo stands (M15 measures it); defect-fix method measured (M14) |
| [105](105-usable-answers-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | the research-ask construction (docs/research-asks.md A1, A2, A4's 2026-11-30 sentence and its evaluation of a family (R5 (b)), A5, A6's cells and its several-unknown sentence, A7, A8, A9), procedure/ask.py, procedure/check_ask.py, and CLAUDE.md's table "Find what governs your task" |
| [107](107-review-overhead-and-materiality-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | decision 2026-11-30 'Reviews run until clean'; the review procedure for theory notes |
| [108](108-cap-and-decisions-split-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | docs/workflow-correction.md W1; docs/decisions.md's layout; procedure/decide.py |
| [109](109-held-status-quo-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | what replaces a dominated or excluded status quo where note 111 stops at its case 6 with S out on traded-off candidates or an unbounded part, or a held row of its case 5 with S out there; the bound on a setting placed when another decision removes a held S |
| [111](111-a4-comparison-exits-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | the research-ask construction's A4 comparison and exits and A6's not-determined row (docs/research-asks.md A4's exits and A6's not-determined row), and procedure/ask.py's A4 parser; moved from note 105 R6 |
| [113](113-findings-with-no-live-instance-resolution.md) | Claude's research | **Historical (process)**: rules in force are in [`../workflow.md`](../workflow.md) | decision 2026-11-30 'Reviews run until clean'; the review procedure for theory notes; docs/workflow-correction.md W1's reachable-domain clause |

## Other files

- [`../research-asks.md`](../research-asks.md): how every new open
  problem is constructed (steps A1–A9), the note's sections, and what the
  construction guarantees.
- [`../reviews/research-question-quality.md`](../reviews/research-question-quality.md):
  how well-posed each open problem was (1–44, then 45, 48 and 49) and the
  failure patterns behind the standard.

- [`certificates/`](certificates/): computer-checked certificates cited by
  the scheduler and Book I notes.
- [`fsrs_average_diagnostic.py`](fsrs_average_diagnostic.py): a diagnostic
  script for the FSRS results.
