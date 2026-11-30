# Theory notes: mathematics, process, or game/pipeline rule

Classification of every file in `docs/theory/` at main `0b28d3fe` (2026-11-30), against the structure the organizer set:
theory holds mathematics (models, definitions, theorems, derivations, and the external asks and answers that feed them);
workflow and process rules go to one short `docs/workflow.md`, enforced by `procedure/` tools where possible;
game and pipeline rules go into code and data with tests, with a one-line pointer to the theory that justifies them.

## Counts

| Class | Meaning | Files |
|---|---|---|
| **M** | Mathematics, or an external ask/answer. Stays in theory as is. | 39 |
| **M+R** | Mathematics that also states game or pipeline rules. The math stays; the rules move to code/data (most are there already). | 41 |
| **R** | A game or pipeline rule (trace format, item conventions, a stage) with little or no mathematics. The rule moves to code/spec; the note becomes historical. | 26 |
| **P** | Process: how reviews, asks, tools and decisions run. Leaves theory review now; rules to `workflow.md`; note becomes historical. | 15 |

Who wrote them: 22 are asks to the outside researchers and about 22 are their answers (mostly notes 02 to 49). From note 39 (2026-11-25) on, almost every note is Claude's own, and that is where both R and P come from. The cause in the text is CLAUDE.md rule 2 and "How to settle an open question" step 3, which send *every* unsettled question, including process and design questions, to a new theory note that "gives a rule". That sentence is what turned the folder into a rulebook, and it changes with this migration.

Measured cost of that: since 2026-11-25, 770 of 1,152 non-merge commits touch `docs/theory`, `docs/reviews/theory` or `docs/ask-drafts`; theory reviews are 419 files (4.9 MB). Of 439 blocking theory-review findings on notes 85 to 111, 15% changed an act on stored work (note 113 M18). Grade 4's interfaces, gates, durations and dag stages have never run.

## P: process notes, operative rules extracted

"In force" means a `decisions.md` entry adopted it. "Enforced" says whether any code refuses a violation today.

| Note | Operative rule in force | Enforced? | Goes to |
|---|---|---|---|
| 56 | Values the procedure determines are computed by the one function that implements their rule, never typed. A check stays only as a reproduction, an independent oracle, or judgment. Changing a constructor/check needs a decision. (CLAUDE.md rule 12) | Yes: `kernel.json` + `pipeline.py bless` + `verify.py` | workflow.md, one rule |
| 66 | Derived artefacts are written only by `pipeline.py run`, which records provenance in the ledger; asks by `ask.py`, notes by `note.py`, decisions by `decide.py`; hooks and the edit guard refuse other writes. (CLAUDE.md rule 13) | Yes: `verify.py`, githooks, `guard.py` | workflow.md, one rule |
| 87 | R1 a review finding fails a review only if shown on stored work, work in flight, or an input ordinary use produces (W1). R2 a behaviour-preserving change needs no review round. R3 a blessing may cite the existing decision it implements. R4 a preview reports stray changes. R5 look image checks warn. R6 status block is generated. | R3, R4, R6 yes (`verify.py`, `pipeline.py`); R1, R2 judgment only | workflow.md (R1, R2); R3–R6 already in code |
| 92 | Program index. C1 reviews run until clean. C4 any thread may change a tool (tests, tell last builder, different thread reviews). C8 a question a well-defined question can settle goes to the researchers. | C4 partly (`owners.json`); C1, C8 prose only | workflow.md. C8 narrows: only *mathematical* questions go to researchers; process is the organizer's call |
| 93 | R1 `pipeline.py run` hashes declared inputs, passes the digest, reports input changes during a run as stale. R2 unit-by-unit tools resume via `resume.py`. | Yes: `pipeline.py`, `resume.py`, tests | Already in code; workflow.md needs nothing |
| 94 | C3: recurring defect kinds stay with review; no new automated guard on the remaining work. C9: fix method unchanged. | No (a status quo) | Drop; nothing to carry |
| 96 | R1 every reviewed artefact is reviewed in full, no sampling. R2 each round of a theory note is read by two independent readers and passes only if both report nothing. R3 measurement M10. | No (prose only) | workflow.md, scoped to mathematics notes. M10 dropped |
| 97 | The paired readers are both generalists. | No | workflow.md, half a line, or drop |
| 103 | R1 no change. R2 defect fixes alternate patch/rederive (measurement M14). R3 defect fixes and side fixes in separate commits. | No | Drop R2, R3 (measurement scaffolding for a loop that is ending) |
| 105 | R1–R5, R7, R8 for research asks (A1 names governing rows; rows quote sources; one unknown per ask; generated outcome cells; drafts saved at every exit; two readers before `ask.py send`). | Partly: `ask.py`, `check_ask.py` parse structure; quoting and reader passes are judgment | `research-asks.md` and `ask.py` already hold them; note becomes historical |
| 107 | None (status quo kept: a round passes only when both readers report nothing). | — | Nothing to carry |
| 108 | None (no cap on workflow notes; decisions.md stays one file). | — | Superseded by this migration |
| 109 | Not adopted. Proposed: while a dominated or infeasible status quo has no single sourced replacement, it keeps running; a decision that removes it places an undominated feasible option, stated as unsourced. | — | Drop. Under the new structure the organizer makes that call |
| 111 | Not adopted (in review, round 11). Subject: A4's option comparison and exits in the ask construction. | — | Stop. `research-asks.md` A4/A6 stay as written |
| 113 | R1 status quo kept. R2 (M19) each blocking theory finding states whether it has a live instance. | No | Stop the round. R2 could become one line of the math-review brief; organizer's call |

Process documents that are not notes and fold into `workflow.md`: CLAUDE.md's 15 binding rules (most become one-line pointers), `workflow-correction.md` W1–W11 and its 8 steps, `research-asks.md` (stays as the manual for `ask.py`, linked from workflow.md), `audit-research-vs-workflow.md` and `audit-workflow-tools.md` (open gaps: become a list in workflow.md or `status.md`). `docs/theory/92-measurements/` (41 scripts and data for M1–M19) is process measurement, not theory; it moves with the process notes.

## R: game and pipeline rules, and where each goes

| Notes | What they rule | Enforced today | Target home |
|---|---|---|---|
| 39, 40, 50 | How the domain is sampled (S1–S5, H1–H4); whether §7.16 applies as written | Partly (`DOMAIN.md` per subject, `editions.py`) | `procedure/README.md` (sample stage spec) + subject `DOMAIN.md` |
| 51, 52, 54, 55, 57, 58 | Trace format: indirect proofs, supposed positions, picks at inference sites, granted results, rivals, goal of the last step | Yes: `check.py`, `construct.py`, `families.json` | `procedure/README.md` step format; tests in `procedure/tests/test_check.py` cite the rule id |
| 59–65, 70, 71, 73, 74, 83 | Book I figure conventions: degenerate figures, snaps, readings, measures | Yes: Book I step builder and translate tools | Book I's `TRANSLATE.md` / tool docstrings, beside the content (rule 10: subject specifics live with the content) |
| 67 | DAG and durations as shared stages (C1–C12) | Partly: `dag.py`, `durations.py` (both tools last reviewed: fail) | `dag.py` / `durations.py` docstrings and `pipeline.json` |
| 69, 72, 86, 91 | Compiled items' offers and wrong acts; stated-method gates; menu exclusions; free commits carry no evidence | Mostly: `compile.ts`, gates, `productions.py` | §7.18 spec + `compile.ts` / gates tests |

## M+R: mathematics that also states rules

The math stays in theory. The rule lines (and their current homes) are:

| Notes | Rule they feed | Lives in (already) |
|---|---|---|
| 15 | §7 is procedure P, the content-build rulebook; §§0–6 and 8 are the formulation | §7 moves out to a procedure spec (`procedure/README.md` or `procedure/P.md`); §§0–6, 8 stay |
| 20, 25, 26, 28, 31, 32, 34, 35, 37, 38 | Rules carried into note 15 §7.8–§7.18 | §7 (moving), `check.py`, gates G6–G16 |
| 41–44, 46–49, 68, 75 | Scheduler value, pass rules, base, durations, objective, lesson menu, planner certificates, refusal bound | `game/src/core/` (`prefix.ts`, `relative-value.ts`), `durations.py` |
| 76, 82, 84, 85, 88, 90, 95 | Coin economy, reference path, puzzle sets, monuments | `game/` constants and pipeline stages (`game/pipeline.json`) |
| 77–81 | One-unit decisions, template selection by gesture/learning time, carriers, column digits | `construct.py`, grade 4's record tool |
| 89, 98–101, 104 | DAG from a specified theory; ranking and counting evidence; chart cells; ordered pick | grade 4 `bindings.py`, `compile.ts`, record/rank stages |
| 106, 110 | Real-box certificates; bounding acts at a commit site (in progress) | certify stage; `durations.py`, session |

For each M+R note the migration strips its "Rules"/"Governs" lines down to the results, and the code that implements the rule carries a one-line pointer to the result it uses.

## M: stays as is

Asks: 02, 04, 06, 11, 16, 19, 21, 23, 24, 27, 29, 30, 33, 36, 38, 41, 42, 43, 44, 45, 48, 49, 102.
Notes: 01, 03, 05, 07, 08, 09, 10, 12, 13, 14, 17, 18, 22, 53, 102, 112 (and the answers already listed under M+R keep their mathematics).

## In-flight notes

- 105, 107, 108, 109, 111, 113 (P): stop reviewing; historical.
- 106, 110, 112 (M / M+R): mathematics, stay in theory. Their review continues under whatever the math-review rule in `workflow.md` says; 110 also keeps feeding `durations.py` through the interim bounds decision.

## Full table

| Note | Title | Class | Index status | Index "governs / carried into" |
|---|---|---|---|---|
| 01 | Deriving the mastery scheduler: formulation and the theorems we need | **M** | Reference | The model the scheduler is derived from. |
| 02 ask | Optimal review scheduling when practice exercises overlapping skills | **M** | Answered by 03 | — |
| 03 | When a review index exists and what task overlap costs | **M** | Applied | Scheduler design constraints. |
| 04 ask | How well can an efficient scheduler do when practice overlaps? | **M** | Answered by 05 | — |
| 05 | Approximating the gain from review and lessons | **M** | Applied | Scheduler design constraints. |
| 06 ask | Open problem: where is the boundary between hard and tractable scheduling? | **M** | Answered by 08 | — |
| 07 | Learned memory models (RWKV and friends): where they fit | **M** | Reference | Learned memory models as a possible later layer; not adopted. |
| 08 | Average reward under monotone memory and lesson laws | **M** | Applied | Scheduler design constraints (summarized in 09). |
| 09 | Where the scheduler theory stands (after 02–08) | **M** | Reference | What notes 02–08 settled. |
| 10 | Simulation: comparing schedulers on capped component-FSRS | **M** | Applied | Decision "The scheduler is derived": rollout planner over capped component FSRS. Note 41 answers the terminal-value question. Real-learner validation remains open. |
| 11 ask | Open problem: pacing an incremental economy around a learning schedule it can't  | **M** | Answered by 12, 13 | — |
| 12 | What the economy-pacing metrics allow | **M** | Applied | Decisions on income and completion. |
| 13 | Skill income, multiple currencies and the study-funded harvest | **M** | Applied | Study-funded capped harvest. |
| 14 | Where the economy theory stands (after 11–13) | **M** | Reference | What 11–13 settled. Its ungameable-pacing question stays unposed until a playtest shows the refund design does not feel right. |
| 15 | What makes a skill breakdown or a test problem objectively good | **M+R** | Binding (§7) | What the skills are and how to find them. §7.3 procedure P; §7.16 order of work and worked-solution rules; §7.17 conflict resolutions. §§0–6 and 8 are background; §9 is a to-do list partly struck. |
| 16 ask | Open problem: an objective theory of skill breakdowns and test problems | **M** | Answered by 17, 18 | — |
| 17 | What learner data can identify about skills | **M** | Answered; mostly unused | Data identification (§7.5), which under the fixed-DAG decision can only evaluate after release. Note 42 derives lesson and review rules from Q3 (optimal tests and banks). |
| 18 | What transfer reveals about skill atoms and lesson size | **M** | Answered | §7.6, §7.8. Q7(d) is the proof that named concepts cannot recover atoms (behind rule 4 of `CLAUDE.md`). |
| 19 ask | Open problem: the choices left in building a skill graph | **M** | Answered by 20 | — |
| 20 | What the data determine when building a skill graph | **M+R** | Answered; R5–R6 not applied | §7.8. R4 (base by expected cost) is superseded by 43. |
| 21 | Trial run: the construction procedure on Euclid's *Elements*, Book I | **M** | Answered by 22 | — |
| 22 | What Book I can settle before playtesting | **M** | Answered | §7.9. Its in-game experiments have no plan. |
| 23 ask | Open problem: composing skill-test interfaces | **M** | Answered by 25 | — |
| 24 ask | Open questions: the inputs the construction procedure takes on trust | **M** | Answered by 26 | — |
| 25 | What a composed skill test measures | **M+R** | Adopted, mostly not built | Decision 2026-11-24 "Rules for composed skill tests". C1 logging partly enforced (G9); C2–C7 not built (audit gap 7). |
| 26 | Choosing the inputs to the skill-graph procedure | **M+R** | Partly applied | §7.10. Item 3 (keys) applied; items 2 (width cap) and 4 (tool unlock) never set. |
| 27 ask | Open problem: candidate gates, generators, and ties between routes | **M** | Answered by 28 | — |
| 28 | Choosing gates and tools, generating items, and certifying routes | **M+R** | Partly applied | §7.11. G6–G7 (derived grammar) applied for Book I. |
| 29 ask | Open problem: scale, delays, and where decisions come from | **M** | Answered by 31 | — |
| 30 ask | Open problem: realizing composites when givens are coupled, and readable facts | **M** | Answered by 32 | — |
| 31 | Pricing the common DAG and identifying the decisions a proof tests | **M+R** | Answered | §7.12 (pricing, decisions). |
| 32 | Forcing a composite in a rigid domain | **M+R** | Answered | §7.12 (forcing with coupled givens, free readings). |
| 33 ask | Open problem: what containment in execution leaves open | **M** | Answered by 34, 35 | — |
| 34 | Checking lesson availability and pricing review on the containment DAG | **M+R** | Applied (K1) | §7.14. K1 lesson availability is a gate; K2–K3 review pricing not recorded by any build. |
| 35 | Choosing whole gates from the registry | **M+R** | Applied | §7.14 (gates from the registry). |
| 36 ask | Open problem 36: certifying the route set of a long gate item | **M** | Answered by 37 | — |
| 37 | Certifying which routes a whole gate admits | **M+R** | Applied | §7.15 item 12; gate G7 and brainstorm 08 §4.1. |
| 38 | From a sampled statement to a hands-on task | **M+R** | Applied | Note 15 §7.18 (P's *Translate* step; §7.16 rule 4 and order of work point to it); `procedure/` step 5 (`translation.json`, `check.py --stage translate`); gates G11–G16. What code cannot check is in the audit. |
| 38 ask | Open problem 38: turning a sampled problem into a hands-on task | **M** | Answered by 38 resolution | — |
| 39 | Where the sample problems come from | **R** | Applied | Sampling the domain (S1–S5); `procedure/` step 1 artefacts; `content/grade4/DOMAIN.md`. |
| 40 | Does §7.16 apply as written? | **R** | Applied | §7.16 rules 8–13; `procedure/check.py`, gate G10. |
| 41 | What a learned unit is worth in tomorrow's schedule | **M+R** | Applied | `game/src/core/value.ts` (terminal value, lesson offers); decision of 2026-11-25 on notes 41–44. |
| 41 ask | Open problem 41: the long-run value of a learned unit, and which lessons to offe | **M** | Answered | Long-run value of a learned unit and lesson choice. |
| 42 ask | Open problem 42: when a lesson is passed and how many items a review needs | **M** | Answered | Lesson pass rules and review stopping. |
| 42 | Passing a lesson and sizing a review | **M+R** | Applied | `game/src/core/lesson.ts` (lesson rule), `review.ts` (review sizing); decision of 2026-11-25 on notes 41–44. |
| 43 | Declaring the base and placing a player on the fixed DAG | **M+R** | Applied | Note 15 §7.15 item 6 and §7.8 item 4; `procedure/check.py` (B = direct gesture primitives). Placement (Q3) not built. |
| 43 ask | Open problem 43: declaring the base without learner data | **M** | Answered | Common base and placement without learner data. |
| 44 ask | Open problem 44: standard task durations from content alone | **M** | Answered | Standard task durations. |
| 44 | Standard task durations from the worked solution | **M+R** | Applied | `procedure/durations.py` (τ = U, budget charge H); decision of 2026-11-25 on notes 41–44. |
| 45 ask | Open problem 45: the discount rate of the scheduler's objective | **M** | Withdrawn | Superseded by 46 (objective: gain, then bias) and 48 Q1 (terminal value; δ₀). The game's δ = 1/180 remains provisional by the resolution of 48. |
| 46 | 46. Which learning objective the scheduler serves | **M+R** | Decided | The scheduler's objective: gain first, then bias. δ is a computational device. Decision 2026-11-25. |
| 47 | 47. How many lessons to offer the player | **M+R** | Applied | The lesson offer is min(ℓ + 1, frontier): `game/src/core/game.ts`; decision 2026-11-25. |
| 48 | 48. What the planner can guarantee about gain and bias | **M+R** | Applied | No all-state discount threshold. The planner uses the certified singleton continuation and logs its C1 bounds. The quit payoff diverges. |
| 48 ask | Open problem 48: planning for the bias criterion, and whether quitting changes i | **M** | Answered | Bias terminal value, planner loss and quit regret. |
| 49 ask | Open problem 49: what the course planner can certify, and whether quitting matte | **M** | Answered | In the game model all three high-budget deficit ratios are below ten and all three low-budget gain gaps are below one node. From empty, gain-optimal policies exist with finite bias and their bias supremum is finite, selecting O+.  |
| 49 | 49. Course-planner certificates and the finite quitting comparison | **M+R** |  |  |
| 50 | Sampling a target whose instruments are historical papers | **R** | Applied | Sampling when the instruments are historical papers (H1–H4, H4 amended after domain review 3: a closed set of editions, every reproducing part matched in each); `content/euclid-book1/DOMAIN.md`, `content/euclid-book1/procedure/dom |
| 51 | Indirect proofs in stored traces | **R** | Applied | How a worked solution that argues by contradiction is stored and checked: `kind: "suppose"` scopes in `procedure/check.py` and `procedure/README.md`. |
| 52 | Supposing a position in an indirect proof | **R** | Applied | An indirect proof that supposes a position the figure cannot show: the supposition alone stands for the figure (`POSITIONAL_FACTS`, `procedure/check.py`). |
| 53 | The search cost of long items | **M** | Answered | Search cost of long items, from note 37: with moves that read only their inputs, admitted routes use only relevant moves, forcing is a closure test, and the price grows with construction moves, not inferences. Applies at the Inter |
| 54 | Recording a choice whose commit is the inference itself | **R** | Applied | How a trace records a pick at an inference site (`pick: {goal, menu}`, step type `pick:<goal>:<rule>`) and a choice of method (a plan decision); `procedure/check.py`, `procedure/README.md`. |
| 55 | A result the item grants by name is not an obligation | **R** | Applied | A result an item grants by name ("having proved", "assuming") is a premise of its statement, not a §7.12 item 4 obligation; a grant covers only what it names; `families.json` (`granted`, palette masks). |
| 56 | 56. Correct by construction: which checks become constructions | **P** | Applied | Every check of the workflow, and the construction that replaces it: `procedure/construct.py` (B, split, anchors, selection, supports), `interfaces/src/engine/compile.ts` (items compiled from traces). Which checks stay (reproductio |
| 57 | Which cards are rivals at an inference site | **R** | Applied | Rivals at an inference site: any non-base palette card with a binding whose result contains a statement of the goal's kind, whatever its role; every card searched or the menu is incomplete; ports and conclusion kinds are the produ |
| 58 | The goal of the last step at an inference site | **R** | Applied | The goal of a step is the kinds its readers read; the last step's reader is the family's check, so its goal is the kinds of the facts the check reads (clarifies note 54 C1). |
| 59 | Which configurations a family's box may leave out as degenerate | **R** | Applied | A box may leave out only configurations where the item's own figure collapses, stopping short by the domain's margins; a method meets its own coincidences and never cuts the box. |
| 60 | What a degenerate figure is when points fall together, and which margin applies | **R** | Applied | A configuration is degenerate only where the item's statement no longer describes a figure; letters falling together are a case of the item, given one name and met by each method; the margin follows the collapse, not the parameter |
| 61 | What a learner may read off a figure, and where a figure snaps | **R** | Applied | A step reads only co-exact features off a figure; exact relations among the givens are data the family states; a method's free choices avoid coincidences; a figure snaps to an exact relation it fails by less than the angle margin. |
| 62 | Which exact relations a family declares, and two relations at once | **R** | Applied | A family declares exactly the exact relations some reading depends on, found by a reading check run on every trace; a relation is measured on every point that shows it; two relations snap together only where their joint relation i |
| 63 | How three points on one line are measured, and the extents a method chooses | **R** | Superseded in part | Three points on one line are measured as a point off a line the figure draws (no undrawn chord); a gap subtends asin(gap / scale); the scale is a length the box bounds; a method's free extents keep its readings out of the margin.  |
| 64 | One measure for each kind of relation, the scale, and what a snap may move | **R** | Applied | Each exact relation has one measure fixed by its form (a point at a point or on a line by its gap; an angle collapse by the bend read on the shorter arm), and each reading by the form of what it reads, with nothing drawn counted;  |
| 65 | The item's readings, the measure of a snap's move, and short arms | **R** | Applied | The box's readings are a construction over the item's figure (the given points and lines, and the construction the statement fixes), fixed before any trace, so no method's choice gates a snap or cuts the box; every snap's move is  |
| 66 | 66. Tools as the only write path: making the right work easy and the wrong work  | **P** | Applied | Tools as the only write path: audit of rule 12; precedents that guide and block at once; `procedure/pipeline.py` (stages, ledger), `verify.py` (small checker), `kernel.json` (blessing), `hooks/protect.py` (edit guard), `ask.py` (r |
| 67 | 67. Building the skill graph and the standard durations as stages | **R** | Being applied | The DAG and standard-duration stages: measured defects; C1–C11 (least realization per family, a single-step gate per atom, calls matched by contract, union-over-items edges, one-new-unit and availability as reproductions, provisio |
| 68 | 68. A bound on refused commits in a lesson item | **M+R** | Resolution: three tries per commit site | interfaces/src/engine/session.ts; items.json cap.refused_in_lesson; procedure/durations.py |
| 69 | 69. Offers and wrong acts in compiled items | **R** | Resolution: offers from the display, wro | interfaces/src/engine/compile.ts (what a compiled item offers and what a wrong act does) |
| 70 | 70. The item's figure, closed snaps, the figure a move is measured on, and grids | **R** | Applied | The item's figure is note 59 D1's (the givens, what the hypothesis draws, the points the conclusion names, and a unique answer), built from each family's construction; a snap is closed (every declared relation is measured again af |
| 71 | 71. A figure's inside | **R** | Superseded by [73](73-readings-through-k | A figure the statement speaks of by its area (compared, or divided by a line) is read by its depth, the largest distance an inside point can keep from every side; where that is within the margin no point can be read inside it, and |
| 72 | 72. Families whose every route adds two or more units: stated-method realization | **R** | Rule (decision 2026-11-26, "Stated-metho | the gate realization of a family whose every whole-outcome realization fails §7.15 item 1 (note 15 §7.14 item 4; note 35 L1-L2) |
| 73 | 73. Readings through the lines a trace holds, and no reading of a figure's insid | **R** | Applied | The box is cut only by J2's readings over the item's figure (note 71's depth reading is withdrawn); a reading of three points on one line, two of them on a line the trace holds, is the reading of the third on that line, measured b |
| 74 | 74. One relation, one reading: second measures and readings through held lines | **R** | Applied | A reading whose boundary is a declared relation of the same points takes that relation's measure (J4 governs the rest); a reading through a line the trace holds is the third point's gap, the line's two points read apart; a stop gr |
| 75 | 75. What the course planner aims for below the hold budget | **M+R** | Rule | Below the hold budget the planner scores rollouts undiscounted, as the average-reward improvement step on the basket rule, with the basket rule's relative value at the leaf; gain at least the basket rule's. `game/src/core/value.ts |
| 76 | 76. Interactions besides learning, and a second currency that learning gates | **M+R** | Applied | Interactions besides learning: a second currency gated by collected node-days. Decision 2026-11-26. |
| 77 | 77. A two-way test on one feature is one unit | **M+R** | Adopted rule (decision 2026-11-26, after | the unit of a decision step whose options are the outcomes of one test (note 15 §7.15 item 13, §7.9 rule 3) |
| 78 | 78. The time a gesture takes, in choosing drag or entry | **M+R** | Adopted rule (decision 2026-11-26, after | which step types may take a drag template (note 15 §7.18 rules 6, 9, 11); the instrument's commit-time model |
| 79 | 79. Where a column digit is committed, and what a mis-drop costs | **M+R** | Adopted rule (decision 2026-11-26, after | the template and layout for a step whose product the written method writes at a place (note 15 §7.18 rules 8, 10, 11); the slip term s of drag against entry |
| 80 | 80. How many response carriers an item shows: one tray or a board per type | **M+R** | Adopted rule (decision 2026-11-26, after | the choice between tile-to-cell and type-sized boards for chart digit types (note 15 §7.18 rules 6, 7, 10, 11; note 79 §2.1) |
| 81 | 81. Learning cost in template selection: time before practice | **M+R** | Adopted rule (decision 2026-11-26, after | whether and where note 15 §7.18 rule 11 counts the interface rules a player must learn (notes 78 §6, 79 §6, 80 §3.3) |
| 82 | 82. Keeping coin investments worth making in every state | **M+R** | Applied in part (review 3 passed); R1, R | Prices, returns and unlock cadence of the second currency (coins) |
| 83 | 83. Every declared relation, read once: snapped incidences, constructed points a | **R** | Applied | Every declared relation, snapped incidences included, is read once by its own measure, also through points the statement constructs on its lines and through what the trace holds; a named figure's angle stop is its collapse, by the |
| 84 | 84. Coin investments under the knowledge ceiling: what property I can hold | **M+R** | Prop. 1 used by note 85; rest superseded | Gating of coin investments against goals, opening prices and the goal ladder ratio (refines note 82) |
| 85 | 85. Puzzle bonuses as one multiplier, and the coin numbers from the balance obje | **M+R** | Applied (review 5 passed; decision 2026- | Puzzle bonus form; per-building coin price schedule, knowledge thresholds of coin items, session gaps |
| 86 | 86. When a look finds a wrong template: the source's assessed act, judged on ren | **R** | Adopted 2026-11-26 (passed review 4): a  | whether a subject may declare which templates a step type may take (CLAUDE.md rule 5, note 15 §7.18 rules 6, 8, 11), and how a selection rule that changes what a player sees is judged |
| 87 | 87. Which workflow rules cost more than they protect | **P** | Applied in part, awaiting review 2: R1 a | the workflow's own rules: kernel scope, blessing licences, tool re-reviews, and what a review finding must show (docs/workflow-correction.md W1, W5, W7, W8; CLAUDE.md rules 12-14) |
| 88 | 88. The puzzle budget, the level factor and monument sizes, from the objectives | **M+R** | Applied in part (reviews 4–5, 7, 8, 10 a | Rule B's budget and split, the level factor k, monument sizes D_j (note 85) |
| 89 | 89. Building and judging a mastery DAG when the domain is a fully specified theo | **M+R** | Answered from existing results; no new r | what a fully specified theory supplies to procedure P and to judging a DAG; why no research ask is sent (research-asks.md A1) |
| 90 | 90. The reference member of the planner's class run | **M+R** | Rule (decision 2026-11-29, review 2 pass | the reference path of note 88 §4 (ReferencePath in game/src/core/coin-schedule.ts): which planner run it is and how it is read |
| 91 | 91. Commits where every response is right: route choices, not required contexts | **R** | Rule (decision 2026-11-30, "Note 91 adop | note 15 §7.18 rules 8-9 ("required commit context"); note 72 §5 second open item; the translate stage's selection over e |
| 92 | 92. Research program: how content work is coordinated | **P** | Program index, open | the program of questions on coordinating content work across Claude threads: its decisions, their order, the inputs the asks cite (objective, measured record, model class), and each ask status |
| 93 | 93. How a long stage runs: kept units and no tree lock | **P** | Rule, by derivation (no ask); implementa | note 92 C6: procedure/pipeline.py run (inputs recorded as read at the start; other files free to change) and every unit-by-unit stage tool (units kept with the stage input digest) |
| 94 | 94. How a fix is made and when to construct (note 92 C9, C3) | **P** | C3 decided 2026-11-30: no new automated  | docs/workflow-correction.md W5, W6; review procedure |
| 95 | 95. What ranks a course's number of puzzles | **M+R** | Decided 2026-11-30 (Anthony approved) | What ranks a course's puzzle count: at least one, opening early (P1); above that a maximal set feasible under rule (b), Rule M″, Prop. 8 and "fewer than skills", which maximal set being a chosen content input (P2); applied once a  |
| 96 | 96. What gets reviewed, and by how many reviewers (note 92 C2) | **P** | Decided 2026-11-30 (Anthony adopted R2) | Note 92 C2 on M9: full review of every artefact stays; theory rounds read by two independent reviewers (one reviewer separated against; two vs three not separated); content not separated |
| 97 | 97. Whether paired reviewers should have different focus (note 92 C2, Anthony's  | **P** | Passed (reviews 9, 10); GG stands (the r | Whether paired theory reviewers get different focus: GG (status quo), GF (generalist + rotating focus, myopia-safe), FF; cuts derived; d_f, d_o and generalist dependence measured by M10′ |
| 98 | 98. Ranking evidence where every in-range response is correct | **M+R** | Adopted rule (decision 2026-11-30, after | R_T| ≥ 2 a template ranks under rule 8's law only where the range condition holds at a required context and every selectable template is at 0 (§7.2's reason and consequence together); changes nothing on grade 4 | note 78 rule 4; n |
| 99 | 99. Ranking a one-result type where the operands can be bound more than one way | **M+R** | In progress | note 78 §7.2 at contexts with more than one legal binding; grade 4's rank stage and record |
| 100 | 100. Counting binding alternatives in grade 4's evidence | **M+R** | Parked on note 104 after round 9 (review | note 69 §4 rule 4 at grade 4's translate, certify, rank and record stages; grade 4's `ports` pick law (§7.18 rule 6); note 99 §4 step 1 |
| 101 | 101. Chart cells across an instance's methods | **M+R** | Rule (decision 2026-11-30, "Chart produc | note 79 §2.2's cell counts and keys, and a product's cell, when one commit occurs in several worked solutions; note 78 §2's L; interfaces/src/engine/compile.ts chart placement; grade 4 procedure/tools/chart.py |
| 102 ask | 102. Open problem: Whether a same-result reordering of a pick is the step's own  | **M** | Answered | Not determined (the no-decision row: the renderer's set pick stays). Production equality does not decide step identity: under literal equality of port assignments a reordered pick is another input (U_bind = 0), under a declared sy |
| 102 | 102. Resolution: production equality does not determine step identity | **M** |  |  |
| 103 | 103. Why a theory note takes so many review rounds (note 92 C10) | **P** | Research (passed reviews 13 and 14) | Why theory notes take many rounds: defect fixes breed most later findings; side-claim handling not separated, status quo stands (M15 measures it); defect-fix method measured (M14) |
| 104 | 104. What ranks the readings of an ordered pick | **M+R** | Adopted rule (decision 2026-11-30 "Grade | grade 4's `ports` pick law (§7.18 rule 6, note 69 §4 rule 1); parks note 100 §2 item 4 |
| 105 | 105. What makes every answer to a research ask usable | **P** | Adopted 2026-11-30 (R1–R5, R7, R8; R6 mo | the research-ask construction (docs/research-asks.md A1, A2, A4's 2026-11-30 sentence and its evaluation of a family (R5 (b)), A5, A6's cells and its several-unknown sentence, A7, A8, A9), procedure/ask.py, procedure/check_ask.py, |
| 106 | 106. Certifying real parameter boxes | **M+R** | Round 8, stopped at A2's exit (§10): two | note 15 §7.18 rule 12 for families with real ranges; the resolution of problem 38 §6 cell format; a subject's certify stage |
| 107 | 107. Review overhead: minor findings, and a tie on the stored work (note 92 C1,  | **P** | Passed (reviews 5, 6): letting minor-onl | decision 2026-11-30 'Reviews run until clean'; the review procedure for theory notes |
| 108 | 108. A cap on workflow notes, and splitting decisions.md (audit items) | **P** | Passed (reviews 3, 4): no cap on workflo | docs/workflow-correction.md W1; docs/decisions.md's layout; procedure/decide.py |
| 109 | 109. The act while a status quo that is dominated or fails a constraint has no s | **P** | Open, by the first exit's route | what replaces a dominated or excluded status quo where note 111 stops at its case 6 with S out on traded-off candidates or an unbounded part, or a held row of its case 5 with S out there; the bound on a setting placed when another |
| 110 | 110. Bounding every act at a commit site: undo and the test's cap | **M+R** | Round 12 in review: §3 derived (finite b | interfaces/src/engine/session.ts (offers at a bound, undo, test commits, submissions); game/src/content/stub.ts and fallback.ts (rule 4); items.json cap.kept_at_commit, cap.done_after_act, cap.undo (guide 0) |
| 111 | 111. A4's comparison of options and its exits | **P** | In progress | the research-ask construction's A4 comparison and exits and A6's not-determined row (docs/research-asks.md A4's exits and A6's not-determined row), and procedure/ask.py's A4 parser; moved from note 105 R6 |
| 112 | 112. Sources on undo and the practice item's encoding | **M** | In progress | note 110 4e (the declared range it needs) |
| 113 | 113. Review findings with no live instance (note 92 C1, C10) | **P** | In progress | decision 2026-11-30 'Reviews run until clean'; the review procedure for theory notes; docs/workflow-correction.md W1's reachable-domain clause |