# Audit: research results not yet built into the workflow

2026-11-25. Asked by Anthony: "what knowledge from past research do we have
that has not been properly incorporated into the workflow permanently?"
Read-only: nothing in the procedures or code was changed to write this.

## Status after the fixes (2026-11-25, later the same day)

Anthony approved fixing the gaps. Done on main:

- Gaps 1 and 2: `procedure/` (artefacts, `check.py`, `guard.py`, tests with
  planted violations); gate P and G10 in `interfaces/` (`conformance.ts`).
- Gap 3: the two rules are restored in `docs/decisions.md` (2026-11-25,
  "Skills come only from procedure P; problems are hands-on tasks").
- Gap 4: note 15 §7.17 settles the edge, merging and data conflicts from
  the research; the brainstorm 08 conflict is settled by §7.16 rule 13
  (note 40).
- Gap 5: Book I is marked in its README and LOG item 49; its DAG builders
  refuse to run and its gates fail until it passes the check.
- Gap 6: withdrawn (see below).
- The two reviews are in the repo (`docs/reviews/`, and the Book I review
  beside its content).

Answered and applied (2026-11-25): notes 41–44; see the decision "Lesson offers, pass rules, the base and standard durations follow notes 41–44". Remaining: placement (note 43 Q3, optional). Note 46 fixes the objective as gain, then bias. The multi-node discount stays provisional because no all-state threshold exists. [Resolution of 48](theory/48-bias-terminal-value-resolution.md)

Open problems written up for the researchers (2026-11-25): note 41 (long-run
value of a learned unit; which lessons to offer, replacing the 0.45 cutoff),
note 42 (lesson and review pass rules, applying note 17 Q3), note 43
(declaring the base without learner data, note 20 R4), note 44 (standard
durations from content). Note 38 now cites note 39 S5. Note 14's
ungameable-pacing question stays unposed: its own condition is that the
refund design proves not to feel right in play, and there has been no
playtest yet. Note 13's finding that no aligned income law exists under
log-growth is not reopened: the rate was then decided with that known.

Repo reorganized (2026-11-25, later): a root `CLAUDE.md` holds the
binding rules and maps each kind of task to its governing documents;
`docs/theory/README.md` indexes every note with its status and what it
governs. The "smaller" contradictions below are fixed (the "Prototype
scope" line is struck, `README.md` has one row for `decisions.md`,
`game/README.md` points at `schema.ts`). The project folder's stale
copies are marked as snapshots by `/mnt/project-files/README.md`; the
repo is canonical.

Problem 38 answered and applied (2026-11-25, later): its rules are note 15
§7.18 (P's *Translate* step). Enforced: `procedure/check.py --stage
translate` checks the build record `translation.json` (published
conventions, one mode and template per step type, positive evidence,
certified support per in-scope family, media that are not choices, tests
or inferences); gate G11 checks each move's mode and template against it
and the two-sentence prompt. Later the same day the rest became code with
planted-violation tests: joint selection (rule 11) and parameter
certificates (rule 12) in `check.py`; carrier binding (G12), display
timing (G13), per-commit and whole-item counts (G14), gate columns
against the record and the DAG (G15) and replay over the parameter
support (G16) in `interfaces/src/engine/presentation.ts`. **Still
procedure text only:** whether the declared media and conventions are
right (rules 2, 6), the content of a cell's proof file (rule 12: the check
requires one per cell and replays its representative), completeness of
the candidate menu (rule 11 checks optimality over what is recorded), the
layout cue check across generator choices (rule 10, beyond G13's leak
test), and rule 4's separation and anchor comparison when an existing
graph is translated. Gap 8 is closed.

Still open: gap 7 and the tables below, except where a row names
one of the changes above.

## How to read this

A result counts as **built in** only if future work is forced through it.
Each finding gives the strongest place the result is enforced, using these
levels (strongest first):

| Level | Meaning |
|---|---|
| **Gate** | A check in code that fails the build or the gate run (`interfaces/scripts/gates.ts`, `content/*/containment.py`, tests). |
| **Code** | Behaviour implemented in the engine or game, with no check that it stays that way. |
| **Procedure** | Written as a rule in note 15 §7 or brainstorm 08 §§2–5 (the build procedure documents). |
| **Decision** | An entry in `docs/decisions.md`. |
| **Instruction** | The project instructions (only the general "binding research" rule is there). |
| **None** | Only in a theory note, brainstorm, vision doc, build log, review file or commit message. |

Procedure and Decision are text: a run can skip them, as the 4th-grade
build did. Only Gate and Code are enforced by something other than the
builder's attention.

Sources read: every file in `docs/theory/`, `docs/brainstorm/`,
`docs/vision/`, `docs/decisions.md`, `docs/principles.md`,
`docs/mastery-model.md`, `docs/prototype-blockers.md`, the READMEs and
build logs under `content/`, `interfaces/` and `game/`, the deleted
`content/grade4/` (from git history), the gate and game code, and the
project folder (`theory/`, `brainstorm/`, `reviews/`, `vision/`). The long
proofs and certificates in notes 05, 08, 17, 18, 20 and 28 were read for
their results, not checked line by line. Open questions are reported as
open; none is settled here.

**Since 2026-11-26** ([note 56](theory/56-correct-by-construction-resolution.md),
decision "The workflow is correct by construction"): where this audit says
a rule is enforced by `check.py` or a gate, read note 56 §2 for whether it
is now a construction (the check only reproduces it), an oracle, or a
judgment that stays a review. Its §5 lists the constructions not built yet.

## The biggest gaps

1. **The skill-identification procedure is prose only, and every subject
   reimplements the back end.** Procedure P (note 15 §7.3: sample, trace,
   split, anchor, fill gaps, package) has no subject-independent code, no
   required artefacts and no check. Each subject writes its own
   `build.py`/`containment.py`, which start from a hand-written list of
   routes. Nothing asks where the units came from. So a build can enter at
   the containment step with units taken from topic names, and every check
   still passes. That is exactly what happened in grade 4 (deleted
   `content/grade4/LOG.md` items 15–16).

2. **The worked-solution rules of §7.16 have no code.** There is no stored
   trace format with each step's inputs, rule, result and reason; the only
   trace format in the repo (`content/euclid-book1/traces.py`) is the
   unit-id list §7.16 says is not a trace. Gate G10 (trace conformance) is
   in the brainstorm 08 table but not in `interfaces/src/engine/gates.ts`
   (G1–G9 only). The step check of §7.16 rule 2 and the reviewer question
   are not in any script or checklist.

3. **The specific rules Anthony approved today were removed from
   `decisions.md`.** The first version of the "binding" decision (commit
   ced61d9) said skills come only from procedure P and problems are
   hands-on tasks, not textbook exercises. It was replaced an hour later
   by the general rule (4b57f2e), and the specific lines were not kept
   anywhere else. "Problems are game tasks" now lives only in the vision
   doc, a "still open" line in the 2026-11-24 wonder entry, and open
   problem 38. "Skills only from P" lives only in note 15's own prose.

4. **The procedure text contradicts itself, so "follow it exactly" has no
   single meaning.** §7.3 was never rewritten as rules were added in
   §§7.9–7.16; later sections override earlier ones by reference. Four
   live conflicts are listed under [Contradictions](#contradictions-inside-the-governing-text).
   There is no consolidated, ordered version of the procedure.

5. **Book I is in the same state as the deleted grade 4 and is not marked
   so.** The 2026-11-25 decision says the Book I traces, interfaces and DAG
   are rebuilt under §7.16 before more content is built on them. Its traces
   are unit-id lists, its README and LOG say nothing about §7.16 or about
   procedure P, and no gate stops further work on it.

6. **~~Packaging into stages and topics was never done.~~ Withdrawn
   (2026-11-25, on Anthony's question).** Checked as a research question:
   the only reason note 15 gives for topics is §7.6 Prop. 8 point 5 ("a
   topic is reviewed as a unit"), imported from Math Academy via brainstorm
   04 §4. With one new unit per lesson and per-unit memory and review, it
   describes nothing the engine does; the research elsewhere treats fixed
   topics only as a cost (Theorem 6, note 20 R2). The width cap of §7.10
   item 2 answers a hypothetical in note 24 Q2 ("a game needs some unlock
   structure for reasons outside learning"), an assumption no decision or
   result supports. Neither is a workflow gap.

7. **The theory/25 scoring rules were adopted as build rules but not
   built.** Joint per-unit blame (C7), fast-guide evidence (C6), where a
   correction starts (C5) and form per item (C2) are in `decisions.md`
   2026-11-24. The game uses a stand-in blame rule, ignores fast guides,
   replays the whole guide after a miss, and expanded holes do not exist
   in the engine, so there is no form to choose.

8. **Problems to tasks is an open problem with nothing holding the line
   meanwhile.** Note 38 is open (correctly). But the brainstorm 04/05
   guidance on problem formats (no story paragraphs, avoid multiple choice,
   a widget's first use belongs in a lesson, keep lesson problems out of
   the review pool) was never decided, and nothing in the procedure
   forbids a sampled textbook statement plus an answer field. The
   coordinator's note calls this a decision of Anthony's; in the repo it is
   not one.

## Skill identification and grain (note 15 §§7.1–7.8; notes 16–20)

| Result | What it establishes | Enforced at | Gap |
|---|---|---|---|
| Named concepts are the wrong units (§7.1; note 18 Q7(d)) | A breakdown read off headings or names under-splits, the same way on every run. Note 18 Q7(d) proves a proposer that only answers naming queries cannot tell a block from its refinement (error at least 1/2). | Procedure (§7.1, §7.2 "headings and named concepts are never input") | Nothing records where a unit came from. Q7(d), the actual impossibility proof, is cited only in §8 (S7), not at the rule it justifies. |
| The domain is a problem distribution (§7.2) | Source material is used only to estimate D (exercises, worked examples, exam problems as samples). | Procedure | No build records D or the sample bank as an artefact. Book I declares D in one table row; grade 4 used topic names and standards instead. |
| Procedure P, steps 1–6 (§7.3) | The only route from problems to units: sample, trace, split by separating problems, anchor, fill gaps one atom at a time, package. | Procedure | No code, no artefact per step, no check. Builds can start at step 4 or later. |
| Theorems 1–6 and their hypotheses (§7.4) | Under (T), (Bs), (H), (A), (Acc) the units are unique, leaps are impossible, mastering every node means mastering D, and one-atom stages are within a bounded factor of optimal. | Partly Gate: the Book I build checks one new unit per node (the no-leap condition) and lesson availability | (A) needs a stopping certificate before concluding no separating problem exists; nothing asks for one. (Acc) is never tested; accessibility repair by Steiner tree (§7.8 item 5, note 20 R5) has no code. |
| Two grains (§7.6, Prop. 8, Theorem 6; note 18 Q7(c)) | State grain = atoms; lesson grain has an exact optimum as a shortest path over cut points. "When unsure, split" holds for stages, not topics. | Procedure | No build computes stages or topics (see gap 6). |
| Transfer tests of the hypotheses (§7.5, §7.8 items 1, 3, 7; notes 17, 18 Q9, 20 R1, R3, R7) | Whole-matrix cone test of (H); costs of certifying a unit, recovering a split, locating an error. | Procedure | Under the fixed-DAG decision these can only be evaluation after release. No evaluation plan or logging requirement exists for them. Note 15 §9 item 4 still says edges are hypotheses "so the data can later overturn" them (see contradictions). |
| Base chosen by expected cost (§7.8 item 4; note 20 R4) | Include a step in the common base exactly when omitting it for those who lack it costs less than teaching it to those who have it. | Procedure | Superseded by note 43: B is exactly the direct gesture primitives, enforced by `procedure/check.py` (2026-11-25). The Book I base predates this and is rebuilt with Book I. |
| Inseparability certificates for grammar-generated problems (§7.8 item 6; note 20 R6) | Linear-time certificate that two productions cannot be separated; sampling bound for a generator. | Procedure | Not used. §7.15 item 9 later stopped merging executions by co-occurrence, which removes most of the need, but choice and scope steps are still merged and get no certificate. |
| Measure the procedure's consistency (§5 extensional comparison; §9 item 2) | Run the breakdown several times on the same target and compare overlap matrices. A number for how inconsistent a procedure is, before any learner data. | None | Never done. This is the direct test of Anthony's original complaint (different breakdowns on different days). |
| Optimal tests and bank design (note 17 Q3) | Posterior recursion for sequential tests; one distinct witness per component to diagnose; one final-stage item can pass a chain. | None | Note 42 applies it: the lesson pass rule (`game/src/core/lesson.ts`) and review sizing by the value-of-information tree (`game/src/core/review.ts`) are built. |

## Trial-run, input and pricing rules (§§7.9–7.12; notes 21–22, 24/26, 27/28, 29–32)

These are carried into note 15 almost completely. The gaps are in
application.

| Result | Enforced at | Gap |
|---|---|---|
| Declare formats before computing (§7.9 item 1) | Procedure; restricted by §7.13 to whole problems for gates | Fine as text. §7.9 item 1's own body still says the requirement order is computed over all formats; only the appended paragraph restricts it. |
| Keys from a published signature (§7.9 item 3, §7.10 item 3) | Gate: Book I `build.py` asserts unique keys from the registry | Subject-specific script only. |
| Budgets force derived moves (§7.9 item 4); two-distance test (§7.12 item 6) | Gate: G7 computes d₊/d₋ | The interfaces review (P3) found caps set by no stated rule; the README rule "shortest route + slack" is not checked. |
| Coverage and evidence (§7.9 item 5) | Gate: one-new-unit and lesson availability in the Book I build | Subject-specific. |
| Long items have a pass ceiling (§7.9 item 8) | None | No build computes ∏ d_u^{n_u} against a pass target. |
| Replay on fresh instances (§7.9 item 9) | Gate: G4 replays on 90 fresh givens | — |
| Width cap and flat-first test (§7.10 item 2) | Procedure | Never declared for any build (Book I review P11, deferred). |
| Tool unlock at the best suffix; unlock dates chosen jointly with the DAG (§7.10 item 4, §7.11 item 4) | Procedure | Not applied: `traces.py` says "unlock rule … not yet set". |
| Generator derived from the registry (§7.10 item 5, §7.11 item 6) | Code (Book I `derived_grammar.py`) | Subject-specific. |
| Distraction level as a field on every practice and probe (§7.10 item 7) | Partly Code (bindings count in the log) | Not a declared field on items. |
| Choosing the DAG is NP-complete; exact blocks or certified search (§7.12 item 1) | Procedure | Applies now only to choices containment leaves open; no build reports a gap U − L. |
| Free readings declared and versioned (§7.12 item 8) | Procedure | No reading rule is versioned with a DAG. |
| Minimum in-game experiments (note 22) | None | Under the fixed-DAG decision these become post-release evaluation; no plan or logging spec. |

## Containment, gates, review rules and the worked solution (§§7.13–7.16; notes 33–37)

| Result | Enforced at | Gap |
|---|---|---|
| Edges are containment in execution; only containment edges (§7.13) | Gate: Book I `containment.py` intersects over routes and publishes the reduction | Subject-specific script. |
| Gate bank generated from the registry; validated calls; dedicated-gate test (§7.14 items 1–3; note 35) | Code in the Book I build | Subject-specific. |
| Lesson availability (§7.14 item 4; note 34 K1) | Gate (Book I G6b) | — |
| Price only open choices; embedded review credits (§7.14 item 5; note 34 K2–K3) | Procedure | No build records the non-dominated designs or the tie rule it applied. |
| One new unit per lesson (§7.15 item 1) | Gate (Book I build, G6b) | — |
| Generated gates provisional until realized (§7.15 item 7) | Gate (G6/G7 report) | — |
| Route-set certificates (§7.15 item 12; notes 36–37) | Gate: G7 publishes partial certificates (brainstorm 08 §4.1) | — |
| The trace is the stored worked solution (§7.16 rule 1) | Procedure | No trace format with inputs, rule, result and reason exists in code. |
| Step-by-step trace check; an answer-only step fails (§7.16 rule 2) | Procedure | No script. The reviewer question ("would a careful teacher accept this?") is not in brainstorm 08 §5's reviewer brief. |
| Base steps stay on the trace (§7.16 rule 3) | Procedure | Unchecked. |
| Interface derived from the trace (§7.16 rule 4) | Procedure | Brainstorm 08 §§0–1 still says the opposite (see contradictions). |
| Trace conformance gate G10 (§7.16 rule 5) | Procedure (brainstorm 08 §4 table) | Not implemented; `npm run gates` cannot fail on it. |
| Guide is the trace (§7.16 rule 6) | Procedure (brainstorm 08 §2) | Annotations are still written separately in the item modules. |
| Order of work: sample, trace, split, anchor, interfaces, gates, DAG (§7.16) | Procedure | Nothing records which steps a run completed. |

## Interfaces and composition (brainstorms 06–08; notes 23/25; interfaces review)

| Result | Enforced at | Gap |
|---|---|---|
| No interface performs a skill step (decision 2026-11-24) | Gate G3 | — |
| Modes never change moves (brainstorm 08 §0 item 3) | Gate G2 | Review P9: G2 checks argument count and runs no view. |
| Guide never plays; goal first, direction after a delay | Gate G5 | — |
| Every choice offers wrong options (brainstorm 07 §5) | Gate G8 | Review P2 asked for a "prompt-eliminable foil" check; commit 9fc55b1 added a conclusion-kind comparison. Whether that covers P2 fully was not verified here. |
| One submission per test (brainstorm 07 §5) | Code (`Session.submitted`) | Review P1 asked for a gate check that a test accepts one submit; none found. |
| Log ownership and fields (theory/25 C1a) | Gate G9, partly | Hover is not logged; `dragStart` is optional. Review P14. |
| Holes filled compact or expanded (decision 2026-11-24) | None | `openFrame`/`closeFrame` are never called (review P5; still true). The composition test of brainstorm 08 §6 cannot run. |
| Form chosen per item (C2), menus by information minus search price (C3), wrong values by forward recursion (C4), corrections from maximal compatible prefixes (C5), fast guides as evidence (C6), joint per-unit blame (C7) | Decision ("adopted as build rules") | Not built. The game's blame is a declared stand-in (`game/src/core/blame.ts`); fast guides are logged but unused; a miss replays the guide from the start. |
| Product law by the corner test (C1b) | Decision | No check that an item's pass table meets it. |
| Reviewer brief and rubric (brainstorm 08 §5) | Procedure | Reviews are run, but their reports live only in the project folder (`reviews/`), not in the repo, and the slice-1 review's dispositions are only in a commit message (7e06a63). |

## Problems and tasks (brainstorms 04–05; note 38; vision)

| Result | Enforced at | Gap |
|---|---|---|
| Problems, not topics, are the unit; K(q) from the generator (note 15 §9 item 1) | Procedure | — |
| A fixed bank of about 10 per skill is workable; keep lesson problems out of the review pool; avoid the most recent (brainstorm 04 §1, simulated) | None | Not decided, not in the content schema. |
| Templates with extra prerequisites enter a pool only once those are learned (brainstorm 04 §2) | None | — |
| Reviews of 3–5 problems combined by likelihood (brainstorm 04 §5) | None | The game poses one problem per review. Not decided either way. |
| Re-simulate the scheduler with whole-problem outcomes (brainstorm 04 §3: "the most important thing to re-simulate before the engine is built") | None | Never done; `sim/mastery_sim.py` still observes each component. Per-skill blame narrows the gap but the joint update (C7) is not built. |
| Regular problem formats: no story paragraphs, mix construct/reverse/audit/place, avoid multiple choice, a widget's first use in a lesson (brainstorm 05) | None | Its "For Anthony" questions were never answered or decided. |
| "Against textbook-style problems where they can be avoided" (Anthony, 2026-11-24) | Decision, only as context in the wonder entry | Removed from the 2026-11-25 binding decision (gap 3). |
| Sampled problem to hands-on task (note 38, resolved) | Gate: `check.py --stage translate` (record, joint selection, parameter certificates); G11–G16 (mode, carriers, display timing, counts, columns, support) | Declared media and conventions, cell proof contents, candidate-menu completeness, generator-level layout cues and rule 4's separation/anchor comparison stay procedure text. |
| Wonder capstone shape (brainstorm 05) | None | Still open in `decisions.md`. |

## Scheduler and memory (notes 01–10)

Mostly built in. The game ports the simulator's model and planner.

| Result | Enforced at | Gap |
|---|---|---|
| Rollout planner over capped component FSRS; no hard due-first rule (decision 2026-11-24) | Code (`game/src/core/planner.ts`, `memory.ts`) | The rollouts' base policy is the Math Academy rule ranked by coverage per minute, which note 09 says not to use alone; the rollout evaluation is what guards against it. |
| LP rounding stays in as a candidate plan (decision 2026-11-24) | None | Left out of the game (needs an LP solver; `game/README.md` choice 5). |
| Strictly positive prerequisite gates in the lesson model; cap stability (note 09) | Code (`readiness` = ρ∏R; `S_MAX` = 3650) | Offers now follow note 41 §5 (`game/src/core/value.ts`); 0.45 survives only inside the rollouts' Math Academy-style continuation policy. |
| Long-horizon value for a new topic (note 10) | None | Built: rollouts end with V = (L + U) / 2 of note 41 §3 (`game/src/core/value.ts`). `sim/mastery_sim.py` still has the passive tail. |
| Validation on real learners (note 10) | None | Open. |
| Learned models as a later layer (note 07) | None | Recommendation only. |
| "Every engine rule traces to a derivation" (principle 12) | None | `game/README.md` lists eleven "choices made here" that fill gaps no decision covers. They are labelled as stopgaps, but nothing tracks them to a derivation. |

## Economy (notes 11–14; brainstorm 03)

Built in. Every adopted rule is in `decisions.md` and in
`game/src/core/economy.ts` and `game.ts`: study-funded capped harvest,
rate 10 × (1 + Σ log(1 + I)), storehouse just under two prices with a
freed share of 0.08 on the attempt, no credit for failed lessons. The game
tests check the cap. Open and correctly left open: a version of the pacing
problem whose metrics cannot be gamed (note 14), and the alignment of
money with learning under the harvest (note 13 Q5(a) has no aligned g
under log-growth). One small deviation: the decision ties the rate to "the
time until its next review"; the game uses the full interval at the 90%
target, which can differ when the planner schedules a review early.

## Screen and player experience (vision; brainstorm 09; principles)

Anthony's answers of 2026-11-25 (bubbles over the town, problems in a
card, text at most two short sentences written for humans, rewards shown
before every task, no visible log, forgetting curves never framed as
such) are in `docs/vision/gameplay-in-anthonys-words.md` and brainstorm 09.
The game follows them (Code), but none is a decision, and brainstorm files
are "nothing here is decided". Nothing checks text length or that every
bubble shows its reward.

## Contradictions inside the governing text

Each of these lets two careful readers follow the procedure "exactly" and
do different things.

1. **How edges are chosen.** §7.3 step 4 says "the edges shipped are
   chosen by §7.9 item 2" (expected-cost pricing). §7.13 says nothing but
   containment adds an edge.
2. **Merging by co-occurrence.** §7.3 step 3 groups steps into atoms by
   co-occurrence. §7.15 item 9 says executions, inferences and
   recognitions are never merged by co-occurrence.
3. **Which way traces and interfaces depend.** Brainstorm 08 §0 item 1 and
   §1 say the interface is the source of the traces ("the trace is read
   off the interface, and the hand trace is a test"). §7.16 rule 4 says the
   interface is derived from the trace. Only §2's annotation row was
   updated.
4. **Whether data can change the DAG.** Note 15 §9 item 4 says to record
   each edge as a hypothesis "so the data can later overturn it", and §7.5
   and §7.8 are written as steps of building the graph. The 2026-11-25
   decision says learner data never change an edge. The scope paragraph at
   the top of §7 reconciles them, but §9 was not edited.

Smaller: `decisions.md` "Prototype scope" still says the DAG "is expected to
grow and change" (vision §13 lists the tension); `README.md` has two rows
for `decisions.md`, one saying it is empty; `game/README.md` points to
`content/grade4/README.md` for the DAG schema, which was deleted (the
schema survives in `game/src/content/schema.ts`).

## Researcher answers never applied

| Answer | What was not applied |
|---|---|
| Note 17 Q3 (tests and banks) | Applied through note 42: lesson rule and review sizing built. |
| Note 17 Q1, Q4–Q6; note 18 Q9; note 20 R1, R3, R7 | Data-driven identification and repair. Under the fixed-DAG decision they can only evaluate a released DAG; no evaluation step exists. |
| Note 18 Q7(d) | The proof that name-only proposers cannot recover atoms is not attached to the rule that relies on it. |
| Note 20 R2 | Shared one-atom stages with per-player topics was rejected for fixed topics (decided). The fixed-topic price it gives was never used to choose topics, because no topic grouping was ever made. |
| Note 20 R4, R5, R6 | R4 superseded by note 43 (base = direct gestures, enforced). R5, R6: no build uses them. |
| Note 22, minimum in-game experiments | No plan. |
| Note 25 C2–C7 | Adopted in `decisions.md`, not built (gap 7). |
| Note 26 items 2 and 4; note 28 G4 | Width cap and tool unlock dates never set. |
| Note 10, round 3 | Applied in the game (note 41 terminal value and offers). |
| Brainstorm 04 §3 (own analysis, not a researcher answer) | The re-simulation under whole-problem outcomes. |

Applied in full, for the record: notes 03, 05 and 08 (scheduler design
constraints), 12 and 13 (economy), 26 item 3 and 28 G6–G7 (keys and the
derived grammar, Book I), 34 K1 and 35 (gates and availability, Book I),
37 (route certificates, G7).

## Knowledge kept only outside the repo, or deleted

- **The two independent reviews** (`reviews/euclid-dag-independent-review.md`,
  `reviews/interfaces-slice-1-review.md`) exist only in the project folder.
  Their dispositions are in `content/euclid-book1/LOG.md` item 35 and in
  commit 7e06a63's message. Book I review P11 (width cap and topic
  grouping) is still deferred.
- **Grade 4 build log.** Deleting `content/grade4/` removed its judgment
  calls from the tree. Item 5 there raised a procedure question that was
  never posed: counting any commit of a unit as a call of that unit's node
  over-approximates edges, against §7.13 item 1's "only with a witness for
  the host's whole skill". Items 12–13 recorded what enumeration certifies
  and that a format grading only the final answer leaves the method
  unforced. They are recoverable from commit 9140f5e^.
- **Stale copies in the project folder.** `theory/02`, `04`, `06`, `15`
  and `21` there are older than the repo versions (the repo's `15` runs to
  §7.16; the folder's copy stops at §7.8). Anyone briefed from the
  folder gets the old procedure.

## What was not checked

The certificates and long proofs (notes 05, 08, 17, 18, 20, 28) were read
for their statements only. Whether G8's current check fully closes
interfaces review P2 was not tested. Book I subject content was not
examined beyond counts, per the 2026-11-25 decision on reports.
