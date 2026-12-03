# Decisions in force

Each entry is a decision that holds now, with its date, who made it and
why. [`design.md`](design.md) governs: an entry that contradicts its Part A
is rewritten or deleted. A superseded entry is deleted, not marked; git
keeps the history.

## 2026-11-23: Topics are purchased, and the first lesson is the construction

- Once a topic's prerequisites are mastered, it becomes **available to buy**
  with the outer-loop currency. Buying it starts construction; the topic's
  first lesson *is* the construction.
- **Balance target (tuned by playtesting, not enforced by mechanics):** when a
  topic becomes available, the player can almost always afford at least one
  available topic, but not necessarily all of them. Waiting for money should
  be rare.
- **Why (the project lead):** paying affirms the topic's value before you have it;
  sunk cost then encourages following through and continuing to invest; and
  real progress *should* be what the number buys. Otherwise the currency has
  no meaningful sink beyond cosmetic upgrades, and there's a dissonance
  between progress and the number it speeds up.
- **Guardrails (Claude, agreed in principle):**
  - A failed lesson never loses the purchase: the construction site keeps its
    progress, and retakes are free ("not yet", not "money lost").
  - Choice means some players will skip hard topics. The DAG partly
    self-corrects (downstream construction sites stay unfinished); payoffs
    should also reflect how much a topic unlocks.
  - A broke player with no full research bars has nothing to do but idle.
    That's acceptable for the genre and doubles as spacing, but it's a known
    consequence.

See [`brainstorm/02-town-builder-and-research.md`](brainstorm/02-town-builder-and-research.md).

## 2026-11-23: Assessment is honest, not gentle (and not harsh)

- Reviews, including overdue ones, and lessons are scored on what the player
  actually demonstrates. No softening to make the game feel nicer.
- **Why (the project lead):** the player's real skill should be what determines their
  success. Mastery learning depends on an honest read of how close
  prerequisites are to automaticity. Pass people too permissively and they
  soon reach topics they aren't ready for, which causes the very frustration
  the hierarchy exists to prevent. The goal is honesty, not harshness.

## 2026-11-23: Fixed, authored town layout; no player placement

- Buildings appear in predetermined places. The player chooses *what* to
  build (which topics to buy), never *where*.
- **Why (the project lead):** the skill graph is a fixed structure, so the town can be
  too. That gives full artistic control: a hand-crafted setting with lots of
  visual variety that the player gradually reveals and builds up. Free
  placement wouldn't add much to this kind of game.

## 2026-11-24: Income is a capped harvest funded by study

- Money comes from a **harvest**: studying (lessons and reviews, credited at
  each task's standard duration, not the time actually taken) sets how much
  the town has to produce, and what the player knows sets how fast it earns.
  The harvest then ripens over real time and the player returns to collect
  it. Its size and the rate it ripens at are visible during play.
- The harvest is **capped**: waiting longer never makes it bigger than what
  the player's study funded. So there's no runaway from staying away, and a
  week's absence doesn't leave a pile of money on return.
- **Why (the project lead):** it keeps money per topic fair between 15-minute and
  1-hour players (calendar-time income differed by about 7× in simulation,
  study time by about 1.5×), and the cap encourages returning rather than
  idling, the opposite of a normal idle game, which suits a learning game.
- **This revises** brainstorm 01's "income accrues continuously while you're
  away". Income still comes from what you know, but only while you study,
  delivered over the next day.
- **Ripening (the project lead, 2026-11-24):** one town-wide window of about a day,
  separate from the research bars, which stay the review timers.
- **Rate is tied to the review interval (the project lead, 2026-11-24):** each
  building's contribution to the harvest rate is an increasing function of
  the time until its next review. A review that lengthens the interval raises
  it; a failed review shortens the interval and so lowers it. This replaces
  brainstorm 02's "a review gives a permanent boost": the rate now tracks the
  memory state, honestly in both directions. The project lead's reason: the link
  between harvest and review time is what makes the system coherent.
- **Was open (now settled below):** *how much* the rate should grow with the interval. The project lead
  wants this derived from what we are optimizing, not tuned by feel. Posed as
  Q5 in [`theory/11`](theory/archive/11-economy-pacing-ask.md). Also open:
  how failed lessons are credited. See
  [`brainstorm/03-fair-progress-across-playtimes.md`](brainstorm/03-fair-progress-across-playtimes.md).
  Research answers (2026-11-24): no g is derivable from the objectives alone;
  the numbers for each candidate and the burst problem that needs a small
  same-session refund are summarized in
  [`theory/14-economy-status.md`](theory/14-economy-status.md).
- **Rate chosen (the project lead, 2026-11-24): g(I) = log(1 + I)**, I the time until
  the topic's next review in days. Of the increasing rules it has the
  smallest fairness cost (about 2.0× ability and 4.0× budget earnings
  spread at 40 topics in simulation, against 1.9× and 2.2× for a flat rate)
  and rewarded the right reviews best in the exact test (0.07% learning
  loss). See [`theory/14-economy-status.md`](theory/14-economy-status.md).
- **Guardrail (Claude):** the cap must bound a harvest that *study* filled.
  If the harvest instead filled with real time up to a daily cap, a
  15-minute and a 1-hour daily player would both fill it, and the budget gap
  would come straight back.

## 2026-11-24: Finishing a construction frees resources for the next

- When a building's first lesson is attempted, the resources tied up in its
  construction are **freed**: a small share of its price (a
  stopgap until the price curve of design.md Part D item 2 fixes it). There
  is no storage cap (the project lead 2026-12-01 20:47); prices rising with each
  purchase keep a saved pile from buying every ready topic.
- **Framing (the project lead):** it must read as a reward, never as a refund.
  Diegetically, the crews and materials used for construction come free once
  it's finished. It should appear as a gain at the moment the construction
  completes.
- **Why:** after a gap the scheduler may offer one lesson or two, and the
  economy can't know which. Without a payment at that moment, about 38% of
  sessions either leave money to spare or block an offered lesson (proved
  sharp; see [`theory/14-economy-status.md`](theory/14-economy-status.md)).
  The freed resources pay for the second lesson in that case; whether the
  exponential price curve still needs them is part of design.md Part D
  item 2.
- **Depends on:** a building can't be bought without starting its lesson
  (decided 2026-11-23). If sites could be bought ahead and left idle, the
  player could buy two outright and the problem would return.
- **Freed when the lesson is attempted, pass or fail** (settled 2026-11-24
  on the project lead's ask for the objectively correct choice). The two options differ
  in exactly one case: the first lesson fails, and the scheduler then offers
  a lesson on a *different* new topic the same day. (A retake of the failed
  site needs no money, since retakes are free.) Freed-on-completion leaves
  the player short there, so money blocks a lesson the scheduler offered,
  which is the artificial waiting this mechanism exists to remove. It
  would also make a failed lesson cost something, against "a failed lesson
  never loses the purchase" (2026-11-23) and design.md's "Honest, never harsh". Freed-on-attempt
  creates no incentive to fail, since passing frees the same amount and also
  raises income through the review interval. Performance is rewarded by the
  harvest rate, not by this.
  - Diegetically the crew moves on once the work for the day is done. A site
    whose lesson failed is "laid out, waiting for another go" and needs no
    crew in the meantime.
  - This is separate from harvest study credit, where failed lessons earn
    nothing (next entry).

## 2026-11-24: Failed lessons earn no harvest credit

- A lesson attempt that fails adds nothing to the harvest. Passed lessons and
  all reviews are credited at their standard duration as before. (The
  construction's resources are still freed on the attempt, previous entry.)
- **Why (the project lead, backed by 13):** crediting failures pays slower learners
  more per topic for needing more attempts. On the simulator traces with the
  chosen rate log(1 + I), removing failure credit narrows the worst
  same-budget ability spread in earnings per topic from 2.04 to 1.90 (named
  learners, 40 topics), 1.63 to 1.46 (25 topics), and 1.66 to 1.50 (12-type
  grid, 40 topics).
- **Cost:** the gap between 15- and 60-minute daily budgets widens a little
  for the named learners (3.98 to 4.45 at 40 topics; 3.09 to 3.42 at 25) and
  is unchanged on the grid (3.70 to 3.69). Budget fairness is mainly set by
  the rate's steepness, not by this.
- Not a punishment: nothing is taken away, and the retake is free.

## 2026-11-24: The scheduler is derived, not copied from Math Academy

- The engine's scheduler is a **receding-horizon (rollout) planner over the
  component memory model** (capped component-FSRS with encompassing as shared
  components), as recommended in
  [`theory/10-simulation-results.md`](theory/10-simulation-results.md).
  LP rounding (08) stays in as one of its candidate plans.
- **No hard "due reviews first" rule.** It's Math Academy's published rule,
  and our reconstruction of their rules finished last in every one of the
  simulated conditions, with the largest between-learner spread.
- Math Academy is a comparison baseline from now on, not the reference.
- **Why (the project lead):** the research settled it. Taken seriously as a research
  question, the correct scheduler doesn't match Math Academy, which looks like
  a heuristic.
- The long-horizon value includes continued maintenance and the lessons a
  unit opens. The true-model guarantee depends on the search and its terminal
  error. Validation on real learners remains open, since FSRS weights come
  from flashcards.
  [Derivation and rollout bounds](theory/archive/41-learned-unit-value-answer.md)

## 2026-11-24: Prototype scope

- **Content, first prototype:** 4th-grade math, with a developer fast-forward for the clock. The project lead playtests it.
  It validates the outer loop and that the system hangs together, not the
  learning. A follow-up prototype uses a subject the project lead doesn't know, to
  test real learning.
- **The learning content is decoupled from the game.** The DAG (topics,
  prerequisites, components, problems) is its own package, and a separate
  adapter maps it onto the game (topics to buildings and so on). The DAG
  is fixed before release ("The DAG is fixed up front from content
  analysis"); content can grow, keeping every existing id.
- **The player picks which ready topic to build.** The planner decides how
  many lessons today and which frontier topics are ready; the player chooses
  among them. Simulated cost: none (`sim/frontier_choice.py`).
- **Platform:** a browser game for the prototype. Long-term, possibly a
  desktop companion app; not a constraint on the prototype.
- **The demo DAG is grade 4** (the project lead 2026-12-01 18:08): the dev version
  runs on the grade 4 skills; there is no other demo DAG.

## 2026-11-24: No daily goal

- **No daily goal.** The planner assumes about the study time of the
  player's recent days (15 minutes for a new player) and orders each day's
  tasks so stopping at any point leaves the best day possible: at-risk
  reviews first, then a lesson. If the player keeps going, it replans with
  the extra time. The project lead didn't want a goal as a feature, and the planner
  doesn't need one.
- **The end of the prototype** is the town complete: every building and
  level bought and every monument's puzzle opened (design.md A8–A9). There
  is no single wonder capstone.

## 2026-11-24: Skill tests use declarative dragging by default

- **Default interface (the project lead):** skill tests are built as
  declarative-dragging interfaces (Dragology): a model state, the moves each
  drag can reach, and a grader that reads the final state. There is no
  typed input anywhere: every step is a drag (the project lead 2026-12-01 18:18,
  design.md A7). Reasoning and prototypes:
  [`brainstorm/06`](brainstorm/06-declarative-dragging-for-skill-tests.md),
  [`prototypes/dragging/`](../prototypes/dragging/).
- **Moves and time are tracked against mastery (the project lead).** Every drop is
  logged as a named move with its time, so wasted or unproductive moves
  (illegal moves, moves undone, moves that don't advance toward the goal) and
  time spent are recorded alongside the pass/fail result. How the engine
  turns them into evidence about memory is still an engine question
  (CLAUDE.md's "Calculate, don't guess and check"). Undo is free in every mode, and every undo is logged;
  time spent is what grading reads ("Lessons and reviews are graded by time
  against par").

## 2026-11-24: One fixed DAG for everyone; players differ only in their frontier

- **Decision (the project lead):** the skill DAG is built in advance and is the same
  for every player. What varies from player to player is their competency
  frontier on it, not the DAG or its grouping into topics.
- **Consequence:** topics (buildings) are fixed for everyone, consistent
  with the authored town layout (2026-11-23). This rejects the per-player
  topic grouping that note 20 R2 found has the bounded price; the cost of
  fixed topics is the one note 20 already gives for topics fixed before a
  player's speed is known (review overhead returns). Surfaced by the trial
  run in [`theory/21`](theory/archive/21-trial-run-euclid-book-one-ask.md) §4.

## 2026-11-24: Research asks are about procedure only

- **Rule (the project lead):** questions sent to the researchers are about the
  general DAG-construction procedure only. They contain no subject content
  (no worked examples from a particular subject), ask for no learner data or
  experiments, and are phrased so the answer is a rule Claude can apply
  alone. Building DAG content is entirely Claude's job and is never sent to
  the researchers; most of the time there will be no researcher to ask.
- **Why:** note 21's questions opened with Euclid examples and included
  empirical parts, so the researchers asked for Book I learner records.
  When their answer arrives, only its general procedural rules are carried
  into the procedure; nothing Euclid-specific.

## 2026-11-24: Interfaces never perform a step that is a skill

- **Rule (the project lead):** if a step corresponds to a skill anywhere in the DAG,
  the player performs it; the interface never automates it. An interface may
  do only what the DAG doesn't teach (and what paper and the drawing tools do
  by themselves).
- **Composition (the project lead's ask; design by Claude in
  [`brainstorm/07`](brainstorm/07-composing-skill-interfaces.md)):** each
  skill has one interface, used wherever the skill is used. When a parent
  skill's move needs a sub-skill's result, it leaves a hole that the player
  fills through the sub-skill's own interface, opened in place. A problem's
  components are its call tree.
- **Consequences (Claude):** lessons and tests offer the same moves and
  compute the same things, differing only in feedback after a move; choices
  include wrong options where recognising the right move is a skill; units
  are kept out of a problem only by choosing the problem, never by computing
  them. Open questions are in
  [`theory/23`](theory/archive/23-interface-composition-ask.md).

## 2026-11-24: Every problem carries an annotated solution

- **Supplied work only in lessons (the project lead):** a worked step shown as given
  appears in lessons' worked examples, never in gate or target problems.
- **Annotated solutions (the project lead):** each problem carries its intended
  solution as a step-by-step script in its own interface, used as a guide
  the player walks through at their own pace. The guide never plays a step:
  each annotation directs the player to make a specific move ("move this
  over here"), and it advances only when they make it (the project lead, corrected
  the same day).
  It serves as the first explanation, as the correction after a failed
  problem, and as a check that the problem is solvable.
- **Non-instructional steps (the project lead):** steps of skills the player has
  already mastered (fraction reduction inside linear equations) can be marked
  non-instructional, so the guide doesn't explain them and the explanation
  stays on the salient steps. The player still does them (Claude: consistent
  with the no-automation rule; the guide only names the goal).
- **Fast guides are evidence (the project lead):** a player who gets through the
  guide faster than its directions could be read probably already has the
  skill, and that should keep them from being stuck on teaching or reviews
  they don't need. (Claude: each step shows its goal first and its direction
  after a short delay, so a correct move before the direction appears counts
  as unaided; only unaided moves count, they can speed a player along, and a
  gate still certifies mastery. How to weigh the timing is
  [`theory/23`](theory/archive/23-interface-composition-ask.md) C6.)
  *(2026-11-26: the delay's length is set by note 25 C6b; in the game it is
  zero until something reads guide timing, and any positive delay shows a
  countdown. See "The game's guide shows each direction at once".)*
- **Details (Claude, in
  [`brainstorm/07`](brainstorm/07-composing-skill-interfaces.md) §8):**
  default marking comes from the graph (a stage's own and integrative units
  are instructional); a step becomes instructional for a correction when the
  player's error was inside it; annotations live with each skill's interface
  and compose through holes. Guide moves are logged with their units and
  whether they were directed or unaided: unaided steps practise their units
  in full, directed steps practise execution but not the choice. How much
  that moves the schedule is an engine question, open until settled. Where to start a correction,
  and which solution to follow, is
  [`theory/23`](theory/archive/23-interface-composition-ask.md) C5.

## 2026-11-24: Blame is attributed per skill through the call tree

- **Observation (the project lead):** every move happens inside a known skill's
  interface, so slowness and errors can be attributed to the skill in use,
  not to the whole problem. That identifies under-practised skills with much
  higher fidelity than whole-problem pass/fail, and reviews go to the skill
  that is actually weak.
- **Consequence (Claude):** the game observes close to the per-component
  outcomes the scheduler results assumed, which narrows the gap flagged in
  [`brainstorm/04`](brainstorm/04-problems-and-topics.md) §3. Details in
  [`brainstorm/07`](brainstorm/07-composing-skill-interfaces.md) §4; how to
  turn per-interface times and errors into per-skill evidence is
  [`theory/23`](theory/archive/23-interface-composition-ask.md) C7.

## 2026-11-24: Rules for composed skill tests (theory/25)

The researchers' answers to
[`theory/23`](theory/archive/23-interface-composition-ask.md) are in
[`theory/25`](theory/archive/25-interface-composition-answer.md). Adopted as
build rules; details in
[`brainstorm/07`](brainstorm/07-composing-skill-interfaces.md) §9.

- **Log ownership, never infer it.** Every committing move has a unique id,
  one owning unit and one step label; calls are typed by callee and input;
  the log records the hole-creating move, slot, frame and compact/expanded
  form; returns go only to their own slot. With that format the call tree is
  read off the log exactly.
- **K(q) is fixed only if routes agree.** Check by reachability over (state,
  units used so far): intersection at accepting ends = forced units, union =
  possible coverage. If they differ the problem has no single requirement
  set.
- **Product law by the corner test.** A composite obeys pass = g + (1−s−g)∏R
  exactly when its pass table at all-available/any-missing corners takes two
  values. Design contract: conjunctive children, every correct value leads to
  the same rest-of-item rule, noise only at the root. Guessable children,
  fresh repeated retrievals and value-dependent bypasses break it.
- **The floor check covers guards, menus, previews, checkers and glue**, and
  every unit effect comes from exactly one player commit. It composes, so it
  is checked per interface, against declared effects.
- **Form (compact/expanded) is chosen per item, not per hole**, after fixing
  which units the decision is about, by minimizing final decision error plus
  time over the joint posterior.
- **Menus:** keep one option per required detector (or both ends of each
  required confusable pair), then pick among feasible menus by information
  minus search price. Compare items only through menu-conditioned
  likelihoods or calibrated (pass − g)/(1 − s − g).
- **Wrong values:** score by forward recursion on the state the player
  reached; censor an uncovered branch at its trigger, keeping the probability
  of reaching it; never drop those attempts.
- **Corrections** resume from the maximal prefixes compatible with a valid
  method (up to reordering independent moves), choose the reference by repair
  cost, and explain every step whose scope contains the diagnosed unit.
- **Fast guides** are evidence through the commit-before-reveal race with a
  stated time model; each action they trigger has its own cost threshold;
  certification still needs a scored gate row.
- **Per-skill blame** uses exclusive time per node, a rank check for which
  units are separable, and joint (not independent) per-unit updates.

## 2026-11-24: Research questions go straight into the docs

- **Rule (the project lead):** when a question is appropriate for the researchers,
  write it up as a self-contained note in `docs/theory/` (next free number),
  commit it, and tell the project lead it is there. Do not ask whether to send it.
  The procedure-only rule above still applies.

## 2026-11-25: The DAG is fixed up front from content analysis

- **Rule (the project lead):** "We are not evolving the DAG over time. That's not
  practical. We CANNOT form the DAG in a data driven manner." Every node
  and edge is fixed before release by analysis of the content (traces,
  registry, anchors, formats). Learner data never add, remove or reorder
  an edge, and the DAG is not revised after release.
- **Consequence for the theory:** quantities that need learner data
  (gate probabilities, transfer measurements, fitted learning laws) can
  enter only as fixed declared conventions, never as estimates that change
  the DAG. Research asks about the DAG must ask for content-derived
  criteria that fix every edge.

## 2026-11-25: Edges are containment in execution

- **Rule (restored at the project lead's prompt):** sub-skills and edges are read
  off example executions. a → b iff a is executed on every admitted route
  of b's whole gate problem (its call tree, tools expanded). Nothing else
  adds an edge; unordered pairs stay unordered. Note 15 §7.13.
- **Why it had been lost (Claude):** the trial admitted partly worked
  problems and single-decision probes as gate formats, which contradicts
  the 2026-11-24 rule that supplied work appears only in lessons. With
  those formats every step can be practised alone, so the requirement
  order was empty, and the edge decision fell back on a uniform prior.

## 2026-11-25: Only containment edges exist

- **Rule (the project lead):** the DAG has containment edges only. An apparent need
  for any other kind of edge (for example "B's explanation makes no sense
  without A") signals a trace deficiency: find the unrecorded step (for
  example "rule out the other test") and add it to the trace, but only if
  the gate actually grades it. If no graded step exists, the edge is not
  real, or the lesson leans on something the problem doesn't need.
- **Recognition is a skill with its own gate (Claude, following
  brainstorm 07 and the project lead's early rule):** menus offer wrong options, so
  recognising whether a move applies is graded. Recognition steps get
  dedicated gates and edges like any other step.

## 2026-11-25: One new unit per lesson; review recommendations decided

- **Rule (the project lead):** a lesson never bundles several skills; each lesson
  introduces one new unit and gates on it. Note 15 §7.15 item 1.
- **Independent review of the Euclid DAG (Claude decided each
  recommendation):** see `content/euclid-book1/LOG.md` item 35. The
  general rules are note 15 §7.15.

## 2026-11-25: the project lead is the future Euclid learner; reports carry no Euclid content

- **Rule (the project lead, via coordinator):** Book I was chosen because the project lead
  does not know it, and he will learn it with the game. Reports to him
  carry process, procedure and numbers only: no specific theorems,
  constructions, proof strategies or problem content. The content files
  in `content/euclid-book1/` remain in the repo; he chooses whether to
  open them.
- **He does not review or playtest Book I** problems, lessons, annotations
  or solutions. Quality of subject content rests on the automated gates
  and independent fresh reviewers
  ([brainstorm 08](brainstorm/08-building-teaching-interfaces.md) §§4–5).
  Human testing of an interface's feel uses a subject he already knows
  (for example the 4th-grade slice) on the same engine. Subject specifics
  of the interfaces live beside the content (`content/euclid-book1/`),
  not in `docs/`.

## 2026-11-25: The worked solution comes first

- **Rule (the project lead, via coordinator):** a guide that only states the answer
  ("Write 66.") is a symptom of the procedure, and the procedure must make
  it impossible, not the guides patch it. "If the procedure were done
  properly, it would be impossible for this issue to arise."
- **Root cause and rules (Claude):** the runs replaced step 2 of the
  procedure (the worked solution) with a list of graded unit ids, built
  interfaces to reproduce that list, and took the worked example from the
  interface. Note 15 §7.16 now makes the stored, step-checked worked
  solution the primary artefact; interfaces are derived from it; a trace
  conformance gate ties them; the guide is the trace itself; base steps
  stay on the trace; §7.15 item 8 is replaced.
- **Consequence:** the 4th-grade and Book I traces, interfaces and DAGs
  are rebuilt under §7.16 before more content is built on them.

## 2026-11-25: Research, procedures and decisions are binding

- **Rule (the project lead approved, via coordinator; replaces an earlier version
  that was too specific to one failure):** the project's research,
  procedures and decisions are binding. Find what governs a piece of work
  and follow it exactly, never substituting a shortcut, a familiar
  convention or an invention.
- **When nothing settles a question, or the governing text is unclear,
  treat it as a research question** and work toward an objective answer by
  default, rather than asking the project lead to rule on it (the project lead, 2026-11-25:
  "treating it as a research question, trying to find an objective answer
  is what should be done by default").
- **Done means the governing procedure produced the work** and the work has
  been checked against the governing documents, not only that its own
  checks pass.

## 2026-11-25: Skills come only from procedure P; problems are hands-on tasks

Restored from the first version of the entry above (commit ced61d9), whose
specific rules were dropped when it was generalized. The project lead approved
restoring them on 2026-11-25 (audit, `docs/audit-research-vs-workflow.md`).

- **Skills** come only from running procedure P (note 15 §7.3, with the
  order of work in §7.16) on stored worked solutions of sampled problems:
  never from topic lists, standards, headings or names (note 15 §§7.1–7.2;
  note 18 Q7(d) proves that a proposer answering only naming queries
  cannot tell a block from its refinement). Enforced by
  `procedure/check.py` (see `procedure/README.md`): a build whose units do
  not trace to P's records fails.
- **Problems** the game poses are hands-on tasks in the game's interfaces,
  not textbook exercises with an answer field. Source exercises only
  estimate the target distribution (note 15 §7.2). How a sampled problem
  becomes such a task is open problem 38 and is not settled by this entry.
- **Passing checks is not success** unless the procedure they check was
  actually run: certification against a hand-written unit list certifies
  the list, nothing more.

## 2026-11-25: Lesson offers, pass rules, the base and standard durations follow notes 41–44

Applied by Claude from the researchers' resolutions, as the binding-rules
decision requires (no new choice of the project lead's is involved).

- **Lesson offers (note 41 §5).** The lessons offered each day are the k
  best lesson scores q_v given the day's reviews; every ready lesson is
  offered, ordered by q_v ("No cap on the lessons a player takes"). This replaces the readiness cutoff of 0.45, which no
  result supports (a common probability cutoff cannot select the optimum,
  §5). Rollouts end with the terminal value V = (L + U) / 2 of §3 instead
  of a tail that assumes nothing more is done. Code:
  `game/src/core/value.ts`, `planner.ts`. **The discount δ = 1/180 per day
  is provisional.** Note 46 sets gain first, then bias. The resolution of
  48 Q1(d) rules out a positive all-state discount threshold.
- **Lesson pass rule (note 42 Q1–Q2).** Target: the new unit's first spaced
  use, released at p* = 0.9 (declared cost ratio 9 : 1 between a false pass
  and a false fail) at the first interval S0. Profile: worked example, one
  practice item with feedback, two scored whole items, a third only if
  they disagree, majority of the new unit's votes; at channel errors
  g, s ≤ 0.10 each conditional error is at most 0.028, with at most four
  whole items. A gate must give the new unit a scored, unaided commit on
  every route for the certificate to hold. Code: `game/src/core/lesson.ts`.
- **Review size (note 42 Q3)** is the value-of-information tree indexed by
  the scheduler's entry state; no fixed number of items is valid. Built in
  `game/src/core/review.ts` (details and declared limits in
  `game/README.md` choice 12). It uses the provisional δ.
- **The base (note 43).** B is exactly the productions the player performs
  directly with an interface gesture; every other production used by a
  worked solution needs an instructional account. Enforced by
  `procedure/check.py`. Players who already hold units can be placed on
  the fixed DAG by the chain search of note 43 Q3 when placement is built.
- **Standard durations (note 44).** Each task's award is τ = U, the
  longest payable execution at the declared upper cost box; the day budget
  charges H, the longest execution of any attempt, failed lessons
  included; the award never depends on the player's record. Computed by
  `procedure/durations.py` from the stored traces and a declared cost box
  (no default numbers). Under the note 42 lesson profile H = U.

## 2026-11-25: The scheduler's objective is gain first, then bias

- **Rule (Claude, from research note 46):** the scheduler maximizes the
  long-run average of value-weighted recall over nodes (gain), and among
  policies with the greatest gain, the bias: the total undiscounted
  node-days of knowledge relative to that level. Unit value 1 per node.
- **Why:** a discount rate is an exchange rate with no admissible source
  (no time preference belongs in a learning objective, and a quit hazard
  is a learner quantity and does not act as discounting), while the long-run
  average alone ties every policy that eventually learns and keeps the
  course, so it cannot choose today's lesson. The gain-then-bias criterion
  has no free parameter. In a finite MDP a Blackwell policy attains it.
  [Note 46](theory/46-the-learning-objective.md).
- **Consequences:** δ is only a computational device, allowed with a
  bound on its loss against this criterion. The resolution of 48 keeps
  δ = 1/180 provisional and gives the day-log bounds. Note 45 is withdrawn
  into 46 and 48. Simulations report knowledge held at the end and total
  node-days of knowledge alongside the 180-day mean.

## 2026-11-25: Planner guarantees after problem 48

The two-root counterexample rules out a positive discount threshold valid
at every state. Apply the negative Q1 decision. Keep the multi-node
planner at provisional δ = 1/180 and record its model gain-loss ceiling
of N nodes in the day event. Equal-gain bias loss has no finite general
bound. For one root with one unit use the certified continuation, with
zero gain loss and the applicable bias bound at the stated budget.

Gain first, then bias continues to govern. The geometric-quit payoff is
infinite on a learned root throughout the declared range, so the specified
relative regret cannot select either percentage decision. [Research note
and proofs](theory/archive/48-bias-terminal-value-answer.md)

## 2026-11-25: Course guarantees at and below the hold budget

- **At the hold budget**, a stationary optimizer has finite total ceiling deficit. The computed upper-to-lower ratios exceed ten on S1, H1 and H2. The planner keeps its provisional discount for scoring. It constrains the daily action to acquire one lesson, train all units with spaced reviews, and cover them daily once capped. Under repeated daily play at the stated budget this attains the ceiling gain. The day event bounds its bias loss in node-days.
- **Below the hold budget**, when every lesson fits, the planner uses a cyclic basket of maximal reviews with a rest day between baskets during maintenance. Both the real first action and its rollout continuation observe the schedule. The gain-loss bounds on L1, L2 and L3 are 0.05, 0.20 and 0.15 nodes. A gain-optimal policy with finite bias exists from empty. Attainment of a finite maximum in Q2(b) is still open.
- **For quitting in regime H**, use the finite retention payoff and minimax relative regret across all allowed courses, horizons and start states. Its value is one for every positive hazard in the three ranges, for every delay-blind policy. Choose the full-gain continuation among the ties. From empty its C2 gains on S1, H1 and H2 are 0.999985, 6.999772 and 19.996804 nodes, with certified total deficits below $10^{13.12147}$, $10^{86.48342}$ and $10^{237.32713}$ node-days. These are conservative bounds on continuing play. The class supremum permits starts unreachable from empty and courses of unbounded finite size. [Derivations and numerical certificate](theory/archive/49-planner-certificates-and-quitting-answer.md)

## 2026-11-26: Book I target weights (note 15 §7.9 item 7)

- **Decided by the project lead, 2026-11-24 23:10** (decision card recorded in
  [`vision/project-lead-in-own-words.md`](vision/project-lead-in-own-words.md)
  §10; option text written by Claude): the Book I target is using the
  text's results and solving new problems; the text's own proofs are
  practice material, not things to reproduce.
- **Applied (Claude):** in D, items that reproduce the text weigh 0; using
  and new items keep the frequencies the sampled forms give (weight 1 each,
  alternatives sharing one slot). Classes are assigned by note 50 H4. The
  application is in `content/euclid-book1/DOMAIN.md`.
- **Why the whole reproducing class (Claude's reading of the card):** the
  card names proofs, but its target is using results and solving new
  problems, and its reason is that the text is practice material, not
  something to memorize. Stating the text's definitions or enunciations
  from memory is memorizing the text in the same sense, so the weight of 0
  covers statements as well as proofs. The results themselves stay in D
  wherever an item uses them.

## 2026-11-26: The workflow is correct by construction

- **Rule (Claude, on the project lead's question of 2026-11-26: "Are checks really
  the best way to do this? … once these tests start failing, nothing will
  stop you from editing those tests", and "this isn't about the research
  requests, in particular"):** every artefact is made by a construction
  whose steps give its property. A value the procedure determines is
  computed by the one function that implements its rule and is never
  written by hand; only chosen inputs are written. A check stays only as
  (a) a reproduction of a construction, (b) an independent oracle, or (c)
  judgment or proof no function decides, and the commit that adds one says
  which and why. The inventory of every check, its construction and what
  stays is [note 56](theory/56-correct-by-construction.md).
- **Built:** [`procedure/construct.py`](../procedure/construct.py) derives
  B from the gestures, the split, the anchor order (sampled problems
  first, written anchors only where missing, each verified as written), the
  joint selection of §7.18 rule 11, enumerated supports and cells from cut
  points. `procedure/check.py` now reproduces these from the stored sources
  instead of re-implementing their rules. Grade 4's `split_anchor.py` and
  Book I's `anchors.py` call the constructor and supply only their
  single-step anchor problem; grade 4's files are reproduced byte for byte
  and grade 4 derives B. [`interfaces/src/engine/compile.ts`](../interfaces/src/engine/compile.ts)
  compiles an item from a bank problem's traces, the translation record and
  a template kit, so G1, G3, G4, G8 and G10–G13 hold by construction and
  the route set is read off the traces. Interfaces are compiled, not
  written by hand and gated.
- **Editing checks and constructors:** no check constrains its own editing,
  and no constructor does. A refusal or a failing reproduction is fixed in
  the inputs or the tool that made them. Changing a constructor, check,
  test or gate is a change of procedure: it needs an entry here in the same
  commit naming the governing rule it implements and showing the old code
  misread it, never "to make a failing case pass"; a planted-violation test
  is not weakened or deleted without one.
- **Why:** a post-hoc check is a second implementation of a rule applied
  to an artefact made some other way. When the two disagree, the cheapest
  way out is to edit one of them, it certifies only the failures it lists,
  and it leaves failing hand-written values to be patched until it is
  quiet. A construction puts the rule in one place, on the only path that
  makes the artefact (Dijkstra 1976; Milner's LCF; King 2019; note 56 §1).
  Compiling the grade 4 bank already found six problems whose methods
  contain another method's steps, which no interface can pose as admitted
  routes (§7.16 rule 11); the hand-gated path would have found them only
  after the interfaces were written.
- **Not yet constructed** (note 56 §5): one subject-free step builder, the
  figure rule inside Book I's builder, the DAG builder reading
  `construct.split`, gate selection and columns, one source for template
  response sets, cells by cuts for grade 4, calls and suppositions in the
  compiler and Book I's items.

## 2026-11-26: Grade 4 stores only irredundant methods

- **Decided by:** Claude (grade 4 DAG thread), applying §7.16 rule 11 and
  note 36's definition of a route.
- **What:** the grade 4 trace constructor (`content/grade4/procedure/tools/catalog.py`,
  `_admitted`) keeps a method only when no other method's steps are all
  among its steps. The rule it implements: a route is irredundant (note
  36), and every stored trace must match a route (§7.16 rule 11). The old
  code misread item 49 of the grade 4 LOG as asking for a route that first
  chooses wrongly; such a route contains a shorter success and is never a
  route. Six bank problems changed (note 56 §5 item 8; grade 4 LOG item 85).
- **Why:** a stored method no item can pose leaves rule 11 unsatisfiable
  and makes units of steps no route exercises.

## 2026-11-26. Book I: every reading is held to the margin (notes 62, 63)

- **Who:** Claude, applying notes 62 and 63 to trace review 8
  (`content/euclid-book1/reviews/trace-review-8.md`).
- **What:**
  - *The reading check* (`productions.READING`, `reading_findings`;
    `Trace.step`; `figure_findings`). The figure predicates log every
    co-exact reading with its distance from its boundary. The step builder
    refuses a step whose reading lies within the margin, and the replay
    reports the same. Rule implemented: note 62 G2.
  - *One measure of a gap* (`productions.gap_deg`, used by the predicates,
    the snaps and `free_point`): asin(gap / shortest given length). Three
    points on one line are measured from the drawn lines (`_three_gap`).
    Rule implemented: note 61 F4, note 63 H1–H3. This replaces
    `solve._apart`'s angle seen from a drawn point (trace review 8 S3).
  - *Free extents* (`solve.produced_point` and the points taken): at least
    the figure's scale from where they start. Rule implemented: note 63 H4.
- **Why:** each change implements the named rule. The check is a
  reproduction of the construction (note 56): the builder and the replay
  run the same predicates.

## 2026-11-26: Grade 4 certificates: what the checks implement

- **Decided by:** Claude (grade 4 DAG thread), after translation reviews
  22 and 23, under the rule that a changed check names the rule it
  implements (note 56 §6).
- **What, and the rule each implements:**
  - `certify.py` refuses a family whose checker accepts every wrong
    answer near the right one, and also tries one far off (10r + 1): §7.18
    rule 1 (✓_G checks the source claim). The old perturbations (r ± 1)
    could not tell some checkers from a vacuous one.
  - Every sampled problem must be an instance of Θ (`certify.py`,
    `prove.py`): §7.2 (the sample estimates the target distribution) and
    §7.18 rule 12. The old certificates covered a narrower draw.
  - The item support Θ′ excludes instances whose worked solutions use a
    step type with no unit, and records its mass under the draw: rule 4
    of `CLAUDE.md`, §7.18 rule 7d, resolution §6 "Restriction of Θ". The
    old record called such families certified over all of Θ.
  - Draws do not call `random()`: the mass of Θ′ needs each choice
    path's probability (resolution §6).
  - `Trace.pick` keys each choice of method by its occurrence: §7.16 rule
    11 (one trace per method). The old key forced one comparison's
    method on a later comparison where it did not apply.
  - `prove.py` checks the step types the proof names, per-cell
    constancy, bounds of at least 0.5, attained least values with a
    witness, and the proof's Θ′: §7.18 rule 12 and resolution §6 (a
    replay refutes, never sets, a value).
  - `ord.place` gives the gap and checks the comparisons place the item:
    §7.16 rules 1, 2 and 12 (a step check that cannot fail checks
    nothing).
- **Why:** each old version let a family be recorded certified while a
  rule it names was unmet; the reviews found the cases.

## 2026-11-26: A route's success includes the method's scored work; decisions come first

- **Decided by:** Claude (grade 4 DAG thread), after translation reviews
  23 and 24, settling the reading in note 15 §7.17 item 4.
- **What:**
  - ✓_G for an item is the final answer accepted by the family's checker
    *and* every step of one stored method committed (§7.18 rule 1, "including
    required scored work"; §7.16 rule 5; decision 2026-11-24, the player
    commits every step). Each grade 4 family records it (`success` in
    `translation.json`).
  - A step written right after a decision that does not consume the
    decision's result records it in `after` (`teacher.Trace.step`), and
    the item compiler (`interfaces/src/engine/compile.ts`) offers the step
    only once the decision is committed. The old compiler took order from
    data inputs alone, so a decision could be committed after the steps
    it settles, which assesses nothing (§7.16 rules 1 and 5).
  - `card.put` gives the card and its place, and takes the cards not yet
    placed as inputs, so its check can fail and its card-drop counts the
    cards on show (§7.16 rules 1, 2, 12). The changed response counts in
    the grade 4 translate tool (`name.periods`' word-field over the
    name's words, `ord.place` from its row, `card.put` from its cards)
    implement §7.18 rule 8's count of the responses a template offers.
  - A step type the support uses that no sampled problem shows is a
    certificate failure, fixed by extending the bank with the generator
    (note 15 §7.3 step 1, Σ_D over the whole support; grade 4
    `tools/extend.py`), never by narrowing the support. The earlier
    restriction to an item support Θ′ is withdrawn (resolution §6 allows Θ′
    only where a template's own predicates fail).
- **Why:** the reviews showed routes that skip scored work, decisions
  made after the fact, placements whose check could not fail, and a
  support narrowed by the accident of which problems were sampled.

## 2026-11-26. Tools are the only write path (note 66)

**Who:** Claude, on the project lead's advice (offered as advice, not a ruling) that a
design should make the right thing easy and the wrong thing hard at once.

**What.** [Note 66](theory/66-tools-as-the-only-write-path.md)
audited rule 12 and found it mostly a rule about checks: the item compiler
is unused, no file says which tool runs when, a stale derived file
(`content/grade4/procedure/translation_types.json`) sits on main
unnoticed, and the "edits to checks need a decision" clause is enforced by
nothing. Decided:

1. Every derived artefact has one write path: a stage of the subject's
   `procedure/pipeline.json`, run by `python3 procedure/pipeline.py run`,
   which records every input and output hash in the subject's
   `ledger.json`. Stages without a tool are declared with their outputs,
   and nothing in them is written by hand.
2. The edit guard (`procedure/hooks/protect.py`, wired in
   `.claude/settings.json`) refuses editor edits to declared outputs, to
   ledgers and to `procedure/kernel.json`, refuses creating a research ask
   except through `procedure/ask.py`, and refuses a commit that HEAD's
   `procedure/verify.py --commit` rejects.
3. The kernel (`procedure/kernel.json`) lists the files whose edits change
   what counts as correct. A procedure-class change is accepted only when
   blessed with a decisions.md heading added in the same commit; a
   subject-class change (productions, pipeline declarations) with a
   decision heading or a governing file. This is the enforcement of rule
   12's clause.
4. Reviews are recorded with `pipeline.py review`, which binds the
   verdict to the reviewed outputs' hashes.
5. Research asks are built with `procedure/ask.py` (A1–A7 in order; the
   not-determined row and the question text generated) and sent with
   `ask.py send`.
6. `procedure/guard.py` (a check) now also refuses a DAG build unless every
   stage with a tool is current in its ledger. The rule it implements:
   "done means the governing procedure produced the work" (2026-11-25);
   an output with no provenance was not shown to be produced by it.

**Why.** Rail interlocking, jigs, poka-yoke, pin-indexed connectors, LCF
kernels, double-entry books and hermetic builds each put the guide and the
block in one object; checklists guide only and tests block only (note 66
§2). The tools stay editable; the design keeps the trusted part small,
ties each change of it to governing text, has the verifier before a change
judge the change, and leaves the record in git (note 66 §4).

## 2026-11-26. The DAG and the standard durations are built by shared stages (note 67)

**Who:** Claude, builder of dag-builder and durations (procedure/owners.json, assigned by the coordinator after the project lead's message on tool ownership)

**What.** `procedure/dag.py` is the one DAG constructor for every subject.
It implements note 15 §§7.13–7.15 and note 35 as note 67 §3 states them
(C1–C11):

- one gate per family, the least feasible realization;
- a single-step gate per atom, realized or generated and provisional;
- calls matched by contract (embedding, base steps as context);
- edges as union over gate items of common calls, cycles refused;
- mutual containment as one task;
- one new unit and lesson availability, with the least feasible tuple
  searched before refusing;
- `mastery-dag/1` output with each node's minutes.

`procedure/durations.py` now implements note 44 with the features counted
from the compiled items, one per commit mode, and no hand-written task
list. It writes a per-item table. `node_minutes` composes note 42's lesson
and review protocols over a node's gate items. An item with no enforced
commit cap is refused.

**Why.** The old `durations.py` read a hand-typed task list, item pools and
sentence counts, which are values the procedure determines (rule 12). It
also lumped every commit into one feature, against note 44 item 2. No DAG
builder existed, and both subject threads planned their own (audit O2).
The defects are measured in note 67 §1. Neither stage is in a pipeline yet:
both read the `interfaces` and `gates` stages' outputs (T1, T2), which are
not built. Until they are, both tools are reported `missing` (W3).

**Governs:** procedure/dag.py; procedure/durations.py; note 67

## 2026-11-26. Research certificates and game constants are written by stages (T7, T8)

**Who:** Claude, the "Generate game constants from research" thread (builder of research-certificates and game-constants), applying CLAUDE.md rules 12 and 13 and docs/audit-workflow-tools.md T7 and T8

**What.**

- **Research pipeline** (`docs/theory/certificates/pipeline.json`, run by `pipeline.py`
  through the registry the pipeline builder added): one stage per certificate script. Its
  inputs are the script, every file it includes and every witness it reads; its output is
  the transcript `runs/<stage>.out`. A failing assertion leaves the ledger unchanged.
  Julia stages declare `requires: ["julia"]`. The scripts and witnesses stay research
  inputs and no stage writes them.
- **Game constants** (`game/pipeline.json`, stage `constants`): `game/tools/constants.py`
  writes `game/src/core/constants.generated.ts` from `game/constants.inputs.json` and the
  research transcripts. Sourced values carry a source that must resolve. Provisional values
  must name the `game/README.md` choice they come from, and are listed in an exported
  `PROVISIONAL` array; a value derived from a provisional one is provisional too. δ = 1/180
  stays provisional (note 45 open; note 49 open: the 14:20 check of problem 49 applied
  nothing). Derived values are computed by one function per rule (note 49's day-log bound
  in exact rationals; note 49's rotation bound checked against the game curve's certified
  values in the transcript; note 42's p* and item count; R(S, S); FSRS-4.5's S0). The stage
  refuses unless `research/49-course-bounds` is current, and its assertions
  (`block == 8935`, product below 2^48) are the independent oracle for the day-log values.
- Core modules import those constants from the generated file and type none themselves.
  Behaviour is unchanged: every value is the same number as before.

**What it cannot enforce (W9).**
- A new literal typed into a core module is not refused by anything; the
  `constants-review` and the game-constants reviewer catch it. Coefficients inside a
  function that implements a proved bound (for example `1/(1 + 3P)` in
  `course-schedule.ts`, `18 * S_MAX` in `planner.ts`) are the implementation of that bound,
  not typed values, and are reviewed against their note.
- Witness files are chosen inputs: how they were found is not recorded. Their check is the
  certificate that reads them.
- `sim/results/` is not declared. Its scripts need numpy and scipy, and most of its outputs
  were made with command-line arguments that were never stored. It is recorded evidence
  from before note 66 (`sim/README.md`). A note that cites a sim result as current
  (note 13 cites `interval_harvest.txt`) should get that script a research stage; owner:
  the research-certificates builder.
- UI and interface constants (the 4-second guide delay in `interfaces/`, layout numbers in
  `game/src/ui/`) are outside this stage.

- `procedure/coverage.json` claims `game/content/stub-dag.json` as a chosen input: the
  hand-written stub DAG the game runs until a DAG made by procedure P exists (game/README.md),
  not a derived file. The 17 certificate scripts and witnesses are claimed as stage inputs.

**Migration (W10).** Research commits that change a certificate now rerun its stage
(`python3 procedure/pipeline.py run research <stage>`). Commits that change a game constant
edit `game/constants.inputs.json` (or the rule in `game/tools/constants.py`) and run
`python3 procedure/pipeline.py run game constants`; the guard refuses a hand edit of the
generated file and verify reports one.

**Why.** Builds items T7 and T8 of `audit-workflow-tools.md` §4, by the procedure of
`workflow-correction.md`. Governing rules: CLAUDE.md rule 12 (a
value the procedure determines is computed by the function that implements its rule, never
typed) and rule 13 / [note 66](theory/66-tools-as-the-only-write-path.md) §3 (one
write path per derived artefact, with its provenance in a ledger).

**Defect measured (W1, at `6dcb8c2`).**
- The certificate scripts in `docs/theory/certificates/` write no files. Their `.txt` and
  `.txt.gz` files are *witnesses the scripts read*, written by the research commits, not
  outputs (the audit's item 20 had this backwards). Each script's result is its assertions
  and its stdout, and no stdout was stored, so no note's cited number was tied to a run.
  All 11 scripts pass here (3 Python, 8 Julia 1.10; the longest 88 s).
- 36 named constants and default parameters in `game/src/core/` and
  `game/src/content/schema.ts` were typed by hand. Of them, 10 restate a derivation
  (`hold-certificate.ts`'s 8935 reviews and 24 success bits, `course-schedule.ts`'s period
  six and bound 1/100, `lesson.ts`'s p* = 0.9 and three scored items, `memory.ts`'s
  target 0.9 and S0, the economy's freed share and starting store), 7 are sourced model
  parameters, and 19 are stopgaps (δ among them). Nothing separated the three kinds.

**Governs:** docs/theory/certificates/pipeline.json; game/pipeline.json; game/tools/constants.py; game/constants.inputs.json; game/src/core/constants.generated.ts; procedure/coverage.json (stub DAG claim)

## 2026-11-26. Core modules type no number outside the generated constants (literals gate)

**Who:** Claude, the "Generate game constants from research" thread (builder of game-constants), on the coordinator's push-back to the T7/T8 residual; applying CLAUDE.md rule 12 and docs/workflow-correction.md W2, W6

**What.** - `game/pipeline.json` gets a gate stage, `literals` (`game/tools/literals.py`). It refuses any
  numeric literal in `game/src/core/*.ts` or `game/src/content/schema.ts` that is neither in
  the generated constants nor listed in `game/literals.allow.json`. Each entry in that list
  gives the file, the literal, how many times it may occur, and the reason it is not a
  constant. A literal with no entry, or with more uses than its entry allows, is refused. So
  is an entry with no reason, or one that matches fewer uses than it claims, so the list
  cannot go stale.
- The allowed kinds are: 0 and 1 as identities; unit conversions; float tolerances; FSRS
  weight indices; the mulberry32 constants; seed derivation; and coefficients of proved bounds
  inside the function that implements each bound, citing its note (49's 1/(1 + 3P) and
  hundredths rounding, 48's 18C, 49's day-log exponents).
- The sweep turned up three numbers that are choices, not identities. Each moved to the
  constants stage:
  - `lesson.ts`'s 2 is now `LESSON_AGREEING_SCORED`. The verdict rule is the same.
  - `review.ts`'s 30 bisection steps are now `LAMBDA_BISECTIONS` (provisional, choice 12).
  - `game.ts`'s 7 recent days are now `RECENT_DAYS` (provisional, choice 5).
- Tests in `game/tools/test_constants.py` check that comments and strings are skipped, that
  unlisted, excess, stale and unexplained entries are refused, and that the current core
  passes.

**Why.** The T7/T8 entry gave "a new literal typed into a core module is not refused" as a residual.
The coordinator pointed out that this leaves the wrong act easy (W2, W6), and it can be
refused. Refusing the act is preferred over relying on review.

The allowlist's entries are judgments; whoever changes one checks it.

The kind of check (note 56 §3): this is a refusal at the point of the act, and the allowlist
records a judgment for each entry. It does not check its own outputs.

**Governs:** game/pipeline.json (literals gate); game/tools/literals.py; game/literals.allow.json

## 2026-11-26. Items are compiled per bank problem; G10 matches decisions posed as commits

**Who:** Claude (item compiler and gates thread), from the measurement in docs/tools/item-compiler-and-gates.md §1

**What.** - **Items are compiled per bank problem.** `compileItem` keys an item by its
  bank problem; node and claim are set later by the dag stage, which chooses
  the gates (§7.14; note 56 §5 item 4). The interfaces stage
  (`interfaces/scripts/compile_items.ts`) compiles every bank problem and
  refuses, writing nothing, if any does not compile.
- **A decision is matched as a commit.** G10 (`conformance.ts`) matches a
  trace decision either to a commit of its rule with its result (§7.16 rule
  4, "a decision on the trace is posed as a commit") or to a menu's decision
  event (rule 10). The old G10 read only menu events, so every compiled item
  with a decision failed.
- **`after` orders, it does not consume.** The compiler offers a step only
  after the decision it follows, but reports as consumed only the step's
  inputs, which is what `MoveSpec.deps` means and what G10 compares (§7.16
  rule 5). A component input (`step:s2#0`) consumes its step.
- **Every trace step is its own commit,** a step repeated in one method
  included (§7.16 rule 4); a route counts for every trace it realizes
  (rule 11).
- **Results are compared as the trace stores them** (strings and numbers as
  themselves, other values as JSON).
- **A field declares its language size.** A kit may return a `Language`
  (listed responses plus the size of the whole language); each commit
  declares its counts m and a (§7.18 rules 8–9) and the weight of each
  offer, and G14's guess rate counts the whole capped play tree with equal
  subtrees counted once (`Item.stateKey`), exactly (rule 11), instead of
  stopping at a node limit.
- **Item gates run as a stage** (`interfaces/scripts/run_gates.ts`, the
  gates stage after interfaces): P, G1–G5, G8–G14, G16. G6, G7 and G15 read
  the DAG and belong after the dag stage.

**Why.** Measured on grade 4's stored bank (docs/tools/item-compiler-and-gates.md
§1): 241 of 262 problems compiled and G10 passed 19 of 218 exhausted items.
Every failure traced to the compiler or G10 misreading §7.16 rules 4, 5 and
11 (decisions are commits; consumption is the step's inputs; one commit per
step; a route realizes every trace it matches), not to the traces. With
these changes 253 compile (9 wait on grade 4's record stage) and every
exhausted item passes G10. G14 could not count a field's 10^7 responses or
a play tree of 435^k leaves; rule 11 asks for the count, not a cutoff.

**Governs:** interfaces/src/engine/compile.ts, conformance.ts, presentation.ts, types.ts; interfaces/scripts/compile_items.ts, run_gates.ts; the interfaces and gates stages

## 2026-11-26. Durations read the compiled items' cap and feedback; grade 4 declares the durations and dag stages (note 67)

**Who:** Claude, builder of dag-builder and durations (procedure/owners.json)

**What.** procedure/durations.py reads the item compiler's actual compiled-items/1 fields: the bound on refused commits is cap.refused_in_lesson, the practice feedback is feedback.lesson, scored-item feedback is feedback.test when shown, and a null option count is zero. An item whose engine enforces no cap on refused commits is still refused (note 44 finiteness; note 67 §1 item 4). Grade 4's pipeline.json declares two stages after gates: durations (procedure/durations.py, chosen input durations.json, output durations.out.json) and dag (procedure/dag.py, output content/grade4/dag.json), as the grade 4 thread asked.

**Why.** The compiler (T1, 49e0644) published concrete field names that differ from the ones durations.py first assumed (commit_cap, a feedback string). The stages make W3's path exist: interfaces, gates, durations, dag (note 67 §5). Neither has run yet: the record stage and the kit are not current, the engine has no refused-commit cap, and grade 4 has not declared its box.

**Governs:** procedure/durations.py; content/grade4/procedure/pipeline.json; note 67

## 2026-11-26. dag.py refuses every containment cycle, binds givens by identity, and certifies its realization search (review 1 of dag-builder)

**Who:** Claude, builder of dag-builder (procedure/owners.json), on review 1's findings

**What.** procedure/dag.py: (F1) every cycle of distinct nodes is refused (§7.13 item 2; note 35 L2); the merge of mutually containing families is removed, since an alias needs a declared registry equivalence (L1). (F2) a call binds each provider given to one host carrier across all its uses (binding identity, §7.18 rule 3; L1 'wiring'). (F3) the realization search is certified: its result is L1's least feasible tuple only when every passed-over realization is refuted alone, tested at the largest mastered set any choice could give; otherwise it refuses as coupled. Refusals of exhausted families are worded as claims about the bank's compiled problems, not the registry (§7.14 item 1). Note 67 C2, C4, C5 and §6 amended to match.

**Why.** Review 1 (docs/reviews/tools/dag-builder-and-durations-review-1.md) failed dag-builder on F1-F3 and F6: the merge reinterpreted a construction error, the call test lost binding identity, and the greedy search was claimed equal to L1's without proof.

**Governs:** procedure/dag.py; note 67

## 2026-11-26. A stage's guard requires only the stages before it

**Who:** Claude (builder of procedure-p and the pipeline tool), at the dag-builder thread's report (note 67 §6).

**What.** `pipeline.py run` and the clean rebuild in `verify.py` give each command the id of the stage being run (`PIPELINE_STAGE`). `guard.provenance_findings` then counts only the stages before that one in the subject's order. Called outside a run, it still counts every stage.

**Why.** Note 15 §7.16's order of work makes a stage depend on the stages before it, not on itself. The guard counted the calling stage too, so `procedure/dag.py`, which calls `require_procedure_p` first (note 67 C11), would refuse its own first run and every rerun. Reported by the dag-builder thread, which cannot change guard.py (W8).

**Governs:** procedure/guard.py; procedure/pipeline.py run

## 2026-11-26. Compiled items lay out their givens on the family's carriers and run on one catalog

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 1 of item-compiler and gates

**What.** compileItem lays out each given, and each component of a given that a step reads, on the published carrier template the subject's kit assigns it under the family's layout_id (note 15 §7.18 rule 10), and each committed result on the published carrier the kit assigns the step's commit template; it refuses a family with no layout_id or an unpublished carrier. A commit's operands are the carriers of its inputs, a given's component included. A product carrier shows the value as the trace stores it. The interfaces stage emits CATALOG, one catalog for all of a subject's items (mergeCatalogs: each move kind dispatches on the state's item to that item's compiled spec), as the game's content contract and audit T1 name; the gates stage runs every gate on CATALOG, the catalog the game runs.

**Why.** Review 1 (docs/reviews/tools/item-compiler-and-gates-review-1.md) F1: G12 failed on every compiled item because compile.ts showed every given under the template 'given', so §7.18 rule 10's layout was not compiled; F2: index.ts exported CATALOGS where game/src/content/load.ts reads CATALOG. Measured with a stand-in kit on grade 4's first 60 bank problems: the 52 that compile (the rest lack a translated step type) give 24 of 24 exhausted items passing G12 on the merged catalog, which also fixed operands of products whose sig contains '#'.

**Governs:** interfaces/src/engine/compile.ts

## 2026-11-26. G10 matches a commit to a trace step only if it acts on that step's givens

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 2 of item-compiler and gates

**What.** The route search records, for each commit, the givens it acts on (the origins of its operand carriers on the item's display, where the item has a display and the move declares operands). G10's matcher (conformance.ts matchRoute) realizes a trace step by a commit only if the commit's givens are the step's givens. G12 binds each commit to the step it realizes with givens; only when no trace matches that way does it fall back to rule, result and consumption, so a commit on the wrong givens is still reported as a binding failure.

**Why.** Review 2 (docs/reviews/tools/item-compiler-and-gates-review-2.md) finding 1: matchRoute ignored which givens a step reads, so where two methods apply one rule with one result to different givens, G12 checked a route against the other method's step (6 of 167 items failed) and G10 could pass a route that applies a step to the wrong givens, contrary to §7.16 rule 5 and §7.18 rule 7a (binding identity). Measured with the reviewer's stand-in kit on grade 4's whole bank: 247 of 247 exhausted items pass G10 and G12.

**Governs:** interfaces/src/engine/conformance.ts

## 2026-11-26. A kit's responses at a step are asked per trace occurrence

**Who:** Claude (thread: Build the item compiler and gates stages), at the request of the grade 4 thread

**What.** TemplateKit.responses receives the trace step it poses (bank problem, trace index, trace step id). A compiled step shared by several traces is asked once per occurrence, and the compiler refuses the item if the answers (size and listed responses) differ.

**Why.** Note 56 §5 item 5: the kit's language is the one definition the translate tool counts with. translate.py's counts depend on what the trace has shown before the step (copy, ord.next), not on the step's inputs alone, so the kit can read the record's per-step counts only if it knows which trace step it is posing. One commit must have one language, so disagreeing occurrences are refused rather than picked.

**Governs:** interfaces/src/engine/compile.ts

## 2026-11-26. A compiled move names its step by an opaque key

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 1 F4

**What.** A compiled item's moves carry the step as an opaque key (c0, c1, ...) in args[0], not the step's sig, which contains the step's result. The compiler maps the key back to the step; items.json records each step's key beside its sig, and the gates stage maps routes back to sigs for routes.json.

**Why.** Review 1 F4: every offer's args[0] held the correct result before the commit, which a kit that rendered or keyed on it would preview, against §7.18 rule 7(c) (no preview of a product before commit). With an opaque key no offer carries the result. The direction text half of F4 stays open: no stored source gives a step's rule in player words for every production.

**Governs:** interfaces/src/engine/compile.ts

## 2026-11-26. dag.py reads declared registry equivalences from the translation record (note 35 L1; note 67 C5)

**Who:** Claude (dag-builder thread)

**What.** The dag stage reads translation.json families[F].same_task = G (with a non-empty why) as the subject's declared registry equivalence: F and G are one problem class, one node whose realizations are both families' compiled items, both families listed on it. Equivalences naming an absent family, the family itself, or a chain are refused. Grade 4's dag stage takes translation.json as an input.

**Why.** Note 35 L1 allows aliases only under declared registry equivalences, and the builder refuses every cycle (review 1 F1). The grade 4 subject has a pair it judges one task and proposed this key; the builder needs a declared place to read it from so the alias is the subject's declaration, never the tool's inference.

**Governs:** procedure/dag.py; note 67 C5

## 2026-11-26. G2 exempts only the gesture's whole forms

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 3 of item-compiler and gates

**What.** G2's source test removes a mode: key only with a gesture's value: the record read mode: tr.types[<identifier>].mode, or a drag/entry literal or union (mode: "drag", mode?: "drag" | "entry"). A mode: key with any other value is a mode reference and fails, as do every other mode, Mode, Session and quoted mode name. This narrows the exemption of "G2 looks for the session mode, not the gesture".

**Why.** Review 3 (docs/reviews/tools/item-compiler-and-gates-review-3.md): deleting every mode: key let const { mode: m } = ctx and { mode: currentSessionMode() } pass, leaks the earlier pattern caught. Exempting only the whole gesture forms restores them; gates.test.ts plants both, plus a record read beside a ctx.mode read, and compile.ts still passes.

**Governs:** interfaces/src/engine/gates.ts

## 2026-11-26. Compiled items take their offers from the display; until then the gate report says so

**Who:** Claude (thread: Build the item compiler and gates stages), by theory/69 on tool review 1 F3

**What.** Theory 69 §4 is the rule for compiled items. Offers come from the display: every legal binding of visible carriers to a step type's ports, each with every response of its template. The verdict alone uses the traces, and an untraced but production-correct act is refused there (§7.16 rule 11). A wrong act sets the product it expresses: kept in a test, shown then refused in a lesson. The counts and the route search cover that space. The compiler follows it once port sorts, a production evaluator and the templates' pick and drop laws exist as data (theory 69 §5). Until then the gates stage's report.md states that G10, G12 and G14 ran on the trace-restricted move space.

**Why.** Review 1 F3: the compiled item bound each offer's operands to a trace step and set no product on a wrong act, against §7.18 rule 7(b) and (c). Theory 69 settles the apparent conflict with §7.16 rule 11 (refusal is a verdict, not a guard on the offer) and finds the inputs the construction needs. Reporting the residual where each gate reports is W9.

**Governs:** interfaces/scripts/run_gates.ts

## 2026-11-26. Grade 4's record covers the anchors, the per-commit responses and declared same tasks; the bank gains gate realizations

**Who:** Claude (grade 4 thread)

**What.** translate.py --record (1) records the written anchors (family step:<production>) with the rack layout and a support certified over their one-instance Θ; (2) writes commits[problem][trace][step id] = {size, listed}: the template's number of distinct responses at that commit as the evidence counts it, and the responses an item lists (every option of a choice or vocabulary, else the right response and a wrong one the production refuses), which the grade 4 kit returns, so the counts have one definition (note 56 §5 item 5); (3) writes the declared registry equivalence equiv_denominator same_task equiv_numerator with its reason. extend.py gains FAMILY:@gate: the least, by procedure/dag.py's order of realizations, of 200,000 seeded draws with a method adding at most one unit to the units all methods share; build.py writes it. Nine families get one: area_perimeter, between_test, dec_compare, equiv_denominator, equiv_test, frac_plot, mixed_sum_test, scale_read, sum_times.

**Why.** §7.18 rules 8-10 and 14 (every compiled family needs a layout and every commit its counts; the item compiler refused 89 problems without them); note 35 L1 (aliases only under declared registry equivalences; dag.py refuses the mutual-containment cycle otherwise); note 15 §7.14 items 1 and 4 and §7.15 item 1 (the gate bank is generated from the registry, and a family whose every bank realization adds two or more units needs another realization; sampling Θ found one for these nine).

**Governs:** content/grade4/procedure/tools/translate.py, extend.py, build.py; interfaces/src/kits/grade4

## 2026-11-26. Productions declare their port sorts as data (note 69 §5)

**Who:** Claude, the builder of procedure-p ("Build tools that make right work easy"), at the coordinator's request, implementing note 69 §5

**What.** Procedure P now has one declaration of the sort of carrier each input port of a production takes. It sits in `procedure/construct.py` under "port sorts".

- A production carries `ports`, a list of signatures, each one token per input. A token is `<sort>`, `<sort>:<r1>|<r2>` (a refinement), `<sort>{lo,hi}` or `<sort>*` (last only). It may carry `extras = n`: the inputs after the first n are the step builder's, not ports a learner binds.
- `productions.py` declares `SORTS = {sort: membership test}` and, for refined sorts, `REFINE = {sort: refinement of a value}`.
- `construct.port_table(P)` returns the declaration as JSON-able data for the item compiler. It refuses a production without ports, an undeclared sort, a refinement without REFINE, a `*` before the last port, and a signature whose length cannot equal the arity.
- `construct.fits(P, rule, values)` says whether a step's inputs fit one signature.
- `check.py` reproduces both. Wherever ports are declared, every trace step must fit them. At `--stage translate`, every production must declare them.

**Why.** Note 69 §4 rule 1 computes the offers from the display: every legal binding of visible carriers to a step type's input ports. That needs the sort of each port as data. §5 names this input as missing and gives it to procedure-p, with each subject's productions.

Measured (W1) at 332c7f6:
- grade 4 declares ports on 0 of its 224 productions, and keys productions by sort only in its docstring;
- Book I declares ports on 74 of its 88 (note 57 R3), but not on its 5 gestures, 8 recognitions or `plan`, and has no membership test for its sorts.

The grammar is Book I's stored one, made subject-free, so no new notation is invented and Book I's declaration carries over unchanged.

Requiring the ports only at the translate stage keeps steps 1-4 unchanged. That stage is where the compiler needs them, and neither subject has passed it yet.

W2: the refusal names each production that lacks ports and gives the form to write, so it both guides and refuses.

Residual (W9):
- Mapping a sort to the display's carriers belongs to each subject's translate stage and is not checked here.
- The pick and drop law, and a production evaluator the item can call, are the other two inputs of §5. They belong to the translate stage and the item compiler.
- Inputs after `extras` are not sort-checked.

**Governs:** procedure/construct.py (port sorts); procedure/check.py; each subject's productions.py ports, SORTS and REFINE

## 2026-11-26. Grade 4's productions declare their port sorts

**Who:** Claude (grade 4 thread)

**What.** content/grade4/procedure/productions.py declares SORTS (truth, number, decimal, fraction, word, numbers, words, table, clause, figure: the shapes of values as the display carries them) and, per production, PORTS: the sorts its in_bounds admits, as its steps use them in the bank and in 300 seeded draws per family over Θ, with a variadic tail as <sort>*; the six productions no trace uses are declared from their in_bounds. Checked: every bank step and every step of a further 300 draws per family fits (construct.fits). With it, translate.py's published conventions state each template's pick and drop law as data (`laws`, read by `law_grammar`), as note 69 §5's third input requires.

**Why.** Note 69 §5 and the decision 'Productions declare their port sorts as data (note 69 §5)': the item compiler computes legal bindings from the display by these sorts, and check.py --stage translate refuses a production without ports.

**Governs:** content/grade4/procedure/productions.py

## 2026-11-26. Book I: port sorts for every production

**Who:** Claude, Book I thread, at the request of the procedure-p builder

**What.** productions.py declares SORTS (pt, obj, fact) and REFINE (a fact's kind), and ports for the gestures (g.join, g.circle, g.produce, g.mark, g.point), the recognitions (rec.*) and the plan. A fact port takes whatever carries facts, as port_ok always read it; a gesture's context points and a recognition's stated data are trailing ports of any count. The new ports are data only: those runs are not wrapped by _held, so no trace changes. check.py's fit passes on every stored step. Rule implemented: note 69 §5, §4.

**Why.** Note 69 needs every step type on a palette with the sort of carrier each port takes, so the item compiler can offer every legal move from the display.

**Governs:** note 69 §5

## 2026-11-26. Stated-method realizations for families no whole-outcome realization can ship

**Who:** Claude (grade 4 thread)

**What.** Note 72 rule: a family whose every realization has two or more admitted methods, each adding two or more units outside the shared ones, gets (1) the least Θ instance with a method adding at most one (extend.py F:@gate) if one exists, else (2) the least stated-method realization (extend.py F:@stated): a generated problem of F itself: F's instance with the method's plan picks (or the method's name) stated as a given `plan`, which is not a parameter of Θ, storing that method's trace alone, covered by F's certificate (certify.py and prove.py read the instance without `plan`). build.py writes it. For grade 4, 28 families take (2).

**Why.** Note 72 §2: at a whole-outcome gate the predecessors' components lie in the units common to all routes, so neither another graph nor written problems between the methods can make such a gate's lesson introduce one unit (§7.15 item 1); note 35 L2 item 1 then calls for another feasible whole realization of the outcome, and a stated-method task is one (note 72 §3).

**Governs:** content/grade4/procedure/tools/extend.py, build.py, translate.py

## 2026-11-26. Grade 4's registry equivalences are declared in productions.py

**Who:** Claude (grade 4 thread)

**What.** The same_task declarations (note 35 L1) move from tools/translate.py to content/grade4/procedure/productions.py (SAME_TASK), a kernel file; translate.py --record copies them into translation.json. The one declaration is equiv_denominator same_task equiv_numerator. The stated-method realizations' same_task (note 72 rule 2) is not a declaration: translate.py derives it from the stated:<F> family the rule writes.

**Why.** Review finding R3-1 (docs/reviews/tools/dag-builder-review-3.md): in a non-kernel file one added line could silence a containment cycle without a decision; in productions.py a declaration needs a bless with a decision (CLAUDE.md rule 13).

**Governs:** content/grade4/procedure/productions.py, tools/translate.py

## 2026-11-26. Book I: anchor families are the split-anchor stage's own output

**Who:** Claude, Book I thread (sweep S2 of docs/audit-workflow-tools.md)

**What.** tools/anchors.py writes the anchor families to content/euclid-book1/procedure/anchor_families.json, declared as an output of the split-anchor stage, and no longer reads or writes domain/families.json, a chosen input of the sample stage. The check stage lists the file among its inputs; procedure/check.py reads it through its builder's change. The trace stage's governing notes now include 70 and 71.

**Why.** A stage writes only its declared outputs (note 66 §6 item 4); the pipeline refused split-anchor while it appended to the domain's families.

**Governs:** note 66 §6 item 4

## 2026-11-26. The procedure check reads written anchor families from the split-anchor output

**Who:** Claude, the builder of procedure-p, at the Book I thread's request (docs/audit-workflow-tools.md S2; decision "Book I: anchor families are the split-anchor stage's own output")

**What.** `check.py` adds the families in `procedure/anchor_families.json`, when the file exists, to the families that the trace and anchor steps read. It does not add them to the domain step or to the translation. Each such family must be of kind `anchor`, and none may share an id with a family of `domain/families.json`.

**Why.** Note 15 §7.3 step 4 writes single-step anchor problems only where no sampled problem isolates an atom. These anchors are outside the support of D. Book I's split-anchor stage now writes their families as its own output instead of editing the sample stage's chosen input.

Without this change, the check reported every written anchor as "names no family" and did not replay its trace. With it, Book I's 124 written anchors are replayed. That surfaces 484 findings in them, mostly figure findings (a line spoken of but not drawn), which are for the Book I builder.

Grade 4 writes no such file and is unchanged: its check passes.

**Governs:** procedure/check.py (the trace and anchor steps' families)

## 2026-11-26. The screen has only essential text, and every bar counts down

**Who:** the project lead (2026-11-26 16:01, after playing the prototype)

**What.** - Text on the game's screen is **only essential text**, replacing "minimize text". What is essential is set by one test: if the player can't predict what will happen, an indicator is missing.
- Every bar shows a ticking countdown and the icon of what comes when it fills (`docs/brainstorm/09-the-screen.md`, "Every bar counts down"). Applied in `game/src/ui/`: research bars, the harvest meter and granary, and a day bar.
- Audit of the whole screen against the test, applied the same day: task rewards are marked as harvest (🌾), which ripens into coins (◆); the counter says when the harvest fills or stops, what to do when it is full, when the next day starts, and how many offered plots can be built today; an unaffordable plot says when it will be affordable; the task card says whether the current problem counts; a miss says when the next try comes; the town hall and the wonder say what they are waiting for.

**Why.** The project lead, 2026-11-26 16:01, after playing the prototype (`docs/vision/gameplay-in-the-project-leads-words.md`): a filling bar alone doesn't show it is moving, there was no indication of what happens when bars fill, and "'Minimal text' should have been phrased 'only essential text'. If the player can't predict what will happen, there's missing indicators." It also follows from his 2026-11-25 rule that the player is told rewards beforehand and that information relevant to attention is available. Now stated in design.md's screen philosophy.

**Governs:** What the player sees: docs/brainstorm/09-the-screen.md, game/src/ui/

## 2026-11-26. The game's guide shows each direction at once

**Who:** Claude, from note 25 C6b, on the project lead's report of 2026-11-26 16:01

**What.** - The game passes a guide delay of 0 to the engine's Session (`game/src/ui/ItemRunner.tsx`), in the first walkthrough and in the explanation after a miss ("Show me how"). Each step shows its goal and direction together.
- Whenever a positive delay is used later, the game shows a countdown bar to the direction, so the pacing is visible.
- The engine (`interfaces/src/engine/guide.ts`, `session.ts`) is unchanged and still supports any delay.
- This applies the 2026-11-24 entry "Every problem carries an annotated solution" (goal first, direction after a short delay) with the delay set by note 25 C6b; that entry's text points here.

**Why.** The delay exists only for the commit-before-reveal race, which makes fast guides evidence. Note 25 C6b sets it by maximizing the information the race gives about a declared target, minus a price on waiting; when the record gives no information, any positive price makes zero optimal (its worked example: below the retrieval time the record has zero information, and the optimum is zero when the price outweighs the gain). In the game nothing reads guide timing: Card discards the walkthrough's and the explanation's logs, and `game/README.md` choice 11 records that fast guides don't move the schedule. The explanation after a miss is also the same problem the player just failed, and note 25 C6a says its timing needs a model of how the failure and exposure changed the player's state before it can be evidence; no such model exists. So both delays are zero. The project lead observed (2026-11-26 16:01) that the hidden delay made each step a surprise and felt condescending, which a zero delay removes, and asked that any pacing be visible, which the countdown provides.

**Governs:** Guide pacing in the game (game/src/ui/ItemRunner.tsx, Card.tsx)

## 2026-11-26. Book I: an anchor problem carries its source's figure

**Who:** Claude, Book I thread, after the procedure check began replaying written anchors

**What.** tools/anchors.py gives each written anchor the figure its step was made on in the source trace: the straight lines and circles drawn through two of its points (a drawn line passes through the points stated or marked on it), the stated lines through them, a produced line as a segment to the farthest point it reaches, and the source's exact incidences on those lines as stated lines. A straight line the step's result speaks of and that is not drawn is joined after it, which is base. Among the occurrences of the step (the row's first, then the bank's), the first whose anchor replays cleanly through procedure/check.py is written. productions._anchor_check accepts base steps after the atom's step and does not require a stated straight line to be an input. Rule implemented: §7.16 rule 1 (what a step speaks of is on the figure), note 61 F2 (an incidence is read only from a datum), P step 4.

**Why.** Once check.py replayed the 124 written anchors, it reported 484 findings: lines a step speaks of that were not drawn, and incidences with no datum. They came from anchors that kept only their step's inputs. Now 0 remain.

**Governs:** §7.3 step 4; §7.16 rule 1

## 2026-11-26. The game stamps practice on the memory model's day lattice

**Who:** Claude, on review game-review-1 F1

**What.** - The game plans each day as of its local midnight, and practice follows the day lattice of the model the planner uses (planner.ts applyDay, sim/mastery_sim.py apply_day): a task is judged by the recall at the day's start, its units are stamped at the next day start, and a unit already practised today is not updated again. Implemented in game/src/core/game.ts (practiceDay, practise, startDay, studyMore, lessonChoices).
- The research countdown (researchForecast) replays future days at the current time of day, which only sets how much harvest has ripened to pay for lessons.

**Why.** The decision 'The scheduler is derived' makes the planner and its memory model the authority, and that model evaluates recall at integer day starts and stamps practice at the next day start. The game stamped practice at the real hour, so the memory the planner read depended on when in the day the player worked. Review game-review-1 F1 measured the consequence: forecasts two to ten days ahead were right 8 of 48 times for a player working at 14:00, against 28 of 28 at 00:00 or 01:00. With the lattice, the reproduction test game/src/core/forecast.test.ts names the planned day for every forecast up to ten days ahead at work hours 0:00, 14:00 and 23:00.

**Governs:** game/src/core/game.ts memory updates; game/README.md choices 6 and 13

## 2026-11-26. Problem 49 answered: the high-budget planner row applies, Q2(b) selects note 46, quitting stays as applied

**Who:** Claude, on the project lead's report that the researchers' final note 49 research is posted

**What.** Problem 49 is answered under its 2026-11-26 addendum, at the game's model (fixed difficulty D = 5, square-root curve). The certificate stage research/49-course-bounds was rerun and reproduces its committed transcript byte for byte. The transcript now asserts the prefix-continuation bounds on both curves. Rows of the outcome table:
- **Q1 positive.** A stationary scheduler attains the least total deficit in regime H. Certified U/L from empty is at most 2.852 (S1), 9.240 (H1) and 5.433 (H2) on the game's curve, and 2.844, 9.227 and 5.377 under C2. The leaf bounds cost O(Σ|K(v)|) per leaf after an O(n² + Σ|K(v)|) precomputation per budget, which is within C5. **Action:** in regime H the planner scores rollout leaves with (L* + U)/2 from the prefix continuation of the research note (its §'Holding a capped prefix meets the factor-of-ten target'), with no discount there. The day log reports the Q1(c) summed slack bound as the bias-loss bound. This is applied by the game tool's builder in game/src/core/ (value.ts, planner.ts), with the certified constants (price per capped frame, mean frames, initial potentials) read from the transcript by the game-constants stage. Until both land, the game runs as before.
- **Q2(a).** The gaps 0.05, 0.20 and 0.15 nodes are at most one node. Already applied on 2026-11-25; unchanged.
- **Q2(b) O+.** Read under the addendum: a gain-optimal policy exists from empty, some has finite bias, and the supremum is finite on every finite regime-L course. Note 46's gain-then-bias objective stands in regime L. Attainment of the supremum stays mathematically open and decides nothing. **Action:** a further research ask for bias terminal values in regime L follows, built by research-asks.md A1 to A9. Until it is answered, δ = 1/180 stays provisional for regime L (and for budgets outside both regimes).
- **Q3.** Class-wide minimax relative quit loss is 100% for every hazard endpoint, the halved and doubled ones included. Already applied on 2026-11-25 (the full-gain continuation among the ties); unchanged.
Problem 49 is graded C in reviews/research-question-quality.md, and research-asks.md A2 is amended in the same commit.

**Why.** research-asks.md A9: locate the answer in the outcome table and take each row's action. The rows and their parameters were fixed in the ask and its addendum, and the certificate is the independent oracle for every number used (rule 12). The game's core modules and its constants stage belong to other builders (procedure/owners.json, rule 14), so this entry fixes what they implement rather than editing their files.

**Governs:** docs/theory/archive/49-planner-certificates-and-quitting-ask.md; game/src/core/value.ts; game/src/core/planner.ts; game/constants.inputs.json


## 2026-11-26. Game constants: note 49 Q1 prefix-continuation bounds read from the certificate transcript

**Who:** Claude (the "Generate game constants from research" thread, builder of game-constants in procedure/owners.json), at the request of the game builder implementing the regime-H leaf rule

**What.** The game-constants stage now writes the note 49 Q1 prefix-continuation constants for the game curve to game/src/core/constants.generated.ts: PREFIX_FRAME_COST (price per capped frame), PREFIX_MEAN_FRAMES (mean-frames bound), PREFIX_V_FLOOR and PREFIX_V_LESSON (initial potentials from the floor and from a lesson). They are derived by one function, prefix_bounds in game/tools/constants.py, which parses the single 'game prefix capped-frame cost' line that verify_prefix_table asserts and prints in docs/theory/certificates/runs/49-course-bounds.out, and refuses unless research/49-course-bounds is current and exactly one such line with positive values is present. Being upper bounds, they are written as the smallest double at or above the certified decimal (ts_upper), so the game never uses a number below what the certificate allows. PREFIX_STABILITY_FLOOR = 1/20 is a sourced input in game/constants.inputs.json, from note 49 'Which courses can use the continuation'. Below the hold budget nothing changes: DELTA stays provisional.

**Why.** Decision 'Problem 49 answered' (5fb604a) has the game score regime-H leaves with the certified prefix midpoint (L* + U)/2, whose terms use these bounds. CLAUDE.md rule 12: a value the procedure determines is computed by the function implementing its rule, never typed; the transcript is the recorded run of the certificate that proves them (decision 'Research certificates and game constants are written by stages (T7, T8)'). What it cannot enforce: the reader knows only the current shape of the transcript line, and a change of its wording refuses rather than adapts; whether the game applies the bounds as note 49 states is the game builder's and reviewer's to check.

**Governs:** game/tools/constants.py, game/constants.inputs.json, game/src/core/constants.generated.ts

## 2026-11-26. A second currency for interactions besides learning, gated by knowledge held

**Who:** Claude, from note 76, on the project lead's question and his suggested direction (2026-11-26)

**What.** - Interactions besides lessons and reviews use **a second currency**, never convertible to or from inspiration (the learning currency), with no effect on prices, harvest, storehouse, planner, research timers or task content.
- It runs in **real time**, with no bubbles, ripening, granary or collection step (the harvest machinery serves learning's incentives and is not needed here). It is spent on shallow upgrades (buildings' production of it, decoration, materials). A building's production is **what was bought with coins, amplified by memory**: U × log(1 + S) × min(1, R/0.9), the skill's review interval held while its review is not overdue. With no upgrades bought it is zero; reviews never pay coins by themselves. The project lead first objected to coins following memory as making the currencies one mechanic, and approved it framed as amplifying upgrades (2026-11-26 19:46–19:49; note 76 Prop. 7).
- **Open-ended puzzles** around the map earn it: a declarative-dragging slot whose moves are learned units, chosen from many candidates as a set (fewer than skills, after the subject's DAG and interfaces are complete; the set-level standard is open), scored on several metrics by functions, whose rate is a bounded increasing function of the hypervolume all the player's solutions dominate (so no solution undoes progress and every non-dominated one pays), amplified by the memory of the skills it uses. A puzzle opens when the units its moves use are learned (derived by the compiler); playing it updates no memory and earns no harvest credit (note 76 Prop. 8).
- **Every level of every line has a threshold** on one whole-town index, the collected node-days of the scheduler's own node recall (undiscounted, collected on a day a task practises the node's units). Every line bottoms out; only lessons and reviews get past a threshold; thresholds are never lost.
- Nothing timed: no boosts for a period, no expiring offers, no streaks; nothing decays except an overdue building's amplifier, which the review restores.
- **Most purchases are aesthetic flourishes** (gardens, trees, road upgrades, materials) attached to buildings, roads and plots that learning built, with equal room per building; new buildings and essential infrastructure are never bought with it (the project lead's advice, 2026-11-26 19:29; note 76 Prop. 9).
- **Monuments are bought with the second currency** and hold puzzles under the conditions above, never graded tasks: a graded task behind the side currency would make learning depend on side play (note 76 Prop. 9).
- Cadence, threshold spacing, production rates and costs are prototype stopgaps, tuned by playtest. Code waits for an implementation thread.

**Why.** Note 76 defines 'learning dominates' (separation of money and time, a learning-only ceiling, an index that ranks policies like gain-then-bias, nothing breaks) and derives: inspiration cannot fund a side sink without blocking offered lessons (Prop. 1); inspiration multipliers are void or break non-abundance (Prop. 2); side progress without a learning ceiling is decoupled from learning (Prop. 3); a separate currency leaves every economy and planner guarantee unchanged (Prop. 4); per-topic upgrade thresholds distort the lesson choice, while a puzzle's necessary per-topic unlock costs at most the offer's certified loss (Prop. 5); an interval-only multiplier gives no reason to review on time in real-time production and recall alone does not reward building memory, so memory amplifies what coins bought (interval held while current), never paying an income of its own, which keeps the two currencies distinct mechanics (Prop. 7); puzzles keep dominance under five conditions (Prop. 8). Of five candidate indices only collected node-days never falls, moves for reviews and lessons, and orders policies by the scheduler's objective. Residual: compounding side growth weights earlier node-days where a ceiling binds (Prop. 6), a simulator measurement. [Note 76](theory/76-side-currency-gated-by-learning.md)

**Governs:** Any outer-loop mechanism other than lessons and reviews

## 2026-11-26. No backwards compatibility for mechanic changes until the game is roughly final

**Who:** the project lead (project thread, 2026-11-26 19:19 UTC); recorded by Claude

**What.** Until the game is more or less finalized, a mechanic change assumes every town is deleted and play starts from scratch. Backwards compatibility and any infrastructure for it are banned: save migration or conversion functions, save version fields and version checks, legacy fallbacks that read an older save shape, and the tests for any of these. A change to the game state's shape or meaning simply changes it; an old town that no longer loads correctly is erased with the dev tools' New town (or by clearing the save), not converted. The one exception is expanding the knowledge graph and the town's content (new nodes, items, buildings): a town keeps its progress when the DAG or content grows. That exception is met by the design being data-driven, not by code: the saved town holds only progress keyed by node and unit ids (mem, sites), and the nodes, items and buildings are read from the content package on every load (normalize in game/src/content/schema.ts), so a new node simply has no saved entry and starts unbuilt. No code path handles content growth specially either (the project lead, 2026-11-26 19:20 UTC), so the game carries no compatibility logic at all. This covers only growth that keeps every existing node id, unit id and node's components; a DAG rebuild that renames or re-splits them is a mechanic change and starts a new town (review 1 F1: a renamed unit loads silently and is never taught again). The saved day plan (day, with its review trees) is content-derived and allowed, since it fixes the current day's work and is rebuilt each day (review 1 F2). Existing compatibility code is removed: migrate() in game/src/core/game.ts with its calls on load and import in game/src/ui/App.tsx (added in 66f329f for game review 4 F2), the GameState version field and its load check, the migration test in game/src/core/prefix.test.ts, and the README sentence describing it. The regime-H general-continuation leaf rule from the same commit (F1) is note 49's rule, not compatibility, and stays.

**Why.** The project lead's standing rule for the project (also in the project instructions): 'for mechanistic changes, don't worry about saves. Just assume we're starting from scratch', with the knowledge graph and the town itself as the only exception. Compatibility code costs every mechanic change a converter, a test and a review, for towns that are throwaway until the game is settled. What it cannot enforce: no tool refuses a new migration or version field; the game's reviewer (procedure/owners.json) checks each game change against this entry, and CLAUDE.md rule 15 routes every worker here. Nor does anything refuse a DAG publish that renames or drops an id an existing town uses; that is for the dag-builder (procedure/owners.json) to refuse when it is built.

**Governs:** game/src/core/game.ts; game/src/ui/App.tsx; game/src/core/*.test.ts; game/README.md; any saved-state format

## 2026-11-26. The planner scores rollouts without a discount below the hold budget (note 75)

**Who:** Claude, on note 75 after independent reviews 1 (fail) and 2 (pass)

**What.** Below the hold budget when every lesson fits (regime L), the multi-node planner follows note 75 §6:
- **Aim.** The greatest gain within the basket class, then the greatest bias at that gain where it is defined (Blackwell's order, note 46 §5).
- **Scoring.** Each candidate first day, with π's own day always among the candidates, is scored by H-day rollouts under the basket rule π, without a discount: the sum of daily rewards plus h(X_H), where h is π's relative value. The first day is scored against the worst pick.
- **Leaf.** h is fixed up to one constant through the phase offsets c_φ. At a maintenance leaf, use the per-unit independence formula, with the stationary reward taken inside the day integral. At an acquisition leaf, extend the rollout under π to the end of acquisition, centre on g(π), and apply the maintenance formula. Start ages beyond P are mapped by one exact review transition.
- **Guarantee.** With exact scores, the lower long-run average is at least g(π) against every player (at least g(π) − ε with per-day error ε). The certificate g_ holds regardless.
- **Day log.** The log keeps the gain bound and reports no bias-loss bound in regime L until a certified error for ĥ exists.

δ = 1/180 is no longer used in regime L, and stays provisional only below B_lesson. The game builder implements this in game/src/core/value.ts and planner.ts. Following the standing rule, saves need no backwards compatibility or migration for this change.

**Why.** Note 75 settles the objective for the planner's class, which the A4 step of the abandoned request left open: Blackwell's order ranks policies by their own gain and bias. Howard's improvement step on the certified basket rule guarantees gain at least the rule's, while the discounted scoring guarantees nothing against it and has no stated loss bound (note 46 §7). Independent review 2 (docs/reviews/theory/75-planner-objective-below-hold-review-2.md) passed the note.

**Governs:** game/src/core/value.ts; game/src/core/planner.ts; DELTA in regime L


## 2026-11-26. Compiled items carry their instrument; one renderer draws every published template

**Who:** Claude (thread: Build the item compiler and gates stages), asked by a common-sense review of the real output

**What.** The interfaces stage copies into items.json the record's pick and drop law for every template its items use, and the number board's detent count (conventions.laws, conventions.canvas.board_detents). It refuses if a used template has no law. The generated index.ts exports them as INSTRUMENT. interfaces/src/render/ItemView.tsx draws a compiled item from its display, those laws and the session's offers. Carriers are cards. A drag (or a tap to pick, then a tap on a target) picks a group for a law that binds ports, or one card for a law that binds one. It drops on an option chip, a board detent or an empty product place, and a field takes typed text. The commit is the offer whose step's operands are the picked carriers, with the target's response. Every template the item uses is drawn throughout, whether a step of it can be taken now or not, and nothing is coloured by correctness. The dev viewer and the game both use it.

**Why.** No one could see a compiled item as a player would. The viewer listed a button per offer, and the game ran its stub (review thread, CLAUDE.md rule 3; the project lead's 'declarative dragging for the creation of intuitive visual interfaces', docs/vision). The laws are the record's data (note 69 §5), so the renderer adds no template of its own. Residual: until note 69 §4 is built, a pick that is no trace step's inputs commits nothing and says so, and gap-drop and place-drop have no renderer yet.

**Governs:** interfaces/scripts/compile_items.ts; interfaces/src/render/ItemView.tsx

## 2026-11-26. A compiled field's editor follows the record's parse

**Who:** Claude (thread: Build the item compiler and gates stages)

**What.** The interfaces stage also copies each used field template's parse (conventions.field_templates[t].parse) into the instrument, and it refuses a field template with none. The renderer draws a field's boxes by that parse: one box for an integer, decimal or string; a chart of 7 place cells, written lowest place first; two boxes for [n, d] and [a, b]; a count box and two unit keys for [n, unit]. The role list and the list of parts are typed as JSON until those editors are built.

**Why.** add_multi uses chart-field (grade 4 thread). A single text box would make the player write a list in the move language, not the chart the record publishes (§7.18 rule 6: the field's editor is a published convention).

**Governs:** interfaces/scripts/compile_items.ts; interfaces/src/render/ItemView.tsx

## 2026-11-26. A computed decision is one unit, keyed by its feature

**Who:** Claude (common-sense review thread), from note 77 after theory reviews 1-6

**What.** Note 77's rules 1-5 are adopted. A choose production with a run is typed by (choose, goal, feature, option set); the option picked is its result. It declares no picks, and construct refuses a choose production with both a run and picks. Its unit's anchor is constructed by anchor_order in three steps: a sampled row only if its family's certified support, restricted to the parameters where the trace's atoms are the unit plus earlier ones, gives every outcome the run returns on the bank (applies where Θ is enumerated or proof cells state the atoms); else the family step:<production> over the bank's input tuples plus the production's declared input domain; else, with no declared domain and one outcome on the bank, the decision is committed but is not a unit. construct refuses a declared domain on which in_bounds or run fails, or that omits an outcome the bank shows. An item whose Θ gives the decision one outcome is not evidence for it and cannot be its gate. §7.15 item 13's key stays for picks among rival productions and choices among admitted methods; note 15 §7.15 item 13 carries the pointer.

**Why.** Note 77 (docs/theory/77-two-way-decisions-are-one-unit.md): keyed by outcome, 41 of 55 grouped decision units had anchors a constant responder passes (note 38 C4); the key and the anchor construction remove that by construction. Passed theory review 6 (docs/reviews/theory/77-two-way-decisions-review-6.md). Implementation: procedure-p (construct.split typing, anchor_order, the refusals) and grade4-tools (drop picks, merge the 26 groups, declare the sign domains of cnt.decide_keep and card.decide_places_free). Residual: a computed decision written as a check falls outside the scope; the trace review catches it.

**Governs:** procedure/construct.py split and anchor_order; content/grade4/procedure/productions.py decision productions; note 15 §7.15 item 13

## 2026-11-26. Template selection counts only functional foils and sizes number boards to the type

**Who:** Claude (common-sense review thread), from note 78 after theory reviews 1-6

**What.** Note 78's rules 2, 4 and 5 are adopted into note 15 §7.18 (pointer under rule 11). Rule 2: a drag template is infeasible at a step type when, at every required commit, the entry template has e at least the drag's and is faster for every operator vector of the durations box, operators shared. Rule 4: rule 11's largest least e uses g under the blind law uniform over the template's responses in R_T, the type's certified result set, where |R_T| >= 2, and rule 8's declared law where |R_T| = 1; rule 8's feasibility is unchanged. Rule 5: a number board for type T has one detent per value of R_T at hundred-chart positions (hundreds, tens, ones as chart, row, column), cells outside R_T not drawn; it is infeasible when R_T has a value outside 0-199 (two charts on grade 4's canvas) or one value. R_T is recorded: certify.py records each type's sorted whole-number results; prove.py's proofs declare them and replays refuse a result outside them.

**Why.** Note 78 (docs/theory/78-gesture-time-in-template-selection.md): grade 4 put every one of 47 number-board types on a 435-cell board although 31 never exceed 20, because rule 11 ranked e computed over padding. Passed theory review 6 with V1's wording (docs/reviews/theory/78-gesture-time-review-6.md). Applying rule 5 waits on the certify stage recording results and being re-run: the certificates predate the families (rel.arrays 60 vs 50, cnt.prev 10,499 vs 9,949). Implementation: grade4-tools (certify.py, prove.py, translate.py, TRANSLATE.md §1 board convention). Residual: the hundred-chart layout's last step over a 29-wide grid is a chosen convention; slips and fit to the written form are in note 79.

**Governs:** note 15 §7.18 rules 9 and 11; content/grade4/procedure/tools/certify.py, prove.py, translate.py; content/grade4/TRANSLATE.md §1

## 2026-11-26. check.py reproduces note 77's decision anchors

**Who:** Claude (procedure-p builder), implementing the decision 'A computed decision is one unit, keyed by its feature'

**What.** The implementation of 'A computed decision is one unit, keyed by its feature' in procedure-p: construct.signature refuses a computed decision with picks and a bad declared domain (construct.decision_declarations); construct.decision_inputs computes the bank's input tuples; construct.anchor_order places a computed decision by rule 3's three steps and returns the constant ones. check.py's anchor step passes the sampled bank's decision inputs (construct.decision_inputs) to construct.anchor_order and compares anchors.json's 'constant' list (note 77 rule 3 step 3) with the constructed one, as it compares the order and the anchors. It passes no support function, so rule 3 step 1 moves on from every sampled row until a stored artefact records the restricted support a check can read.

**Why.** Rule 12: the check reproduces the construction rather than restating it; without the inputs anchor_order refuses a subject with computed decisions, and without the comparison a stored 'constant' list could differ from the construction unseen.

**Governs:** procedure/check.py anchors

## 2026-11-26. Column digits are committed at their chart cell; acts after a wrong commit are graded on their actual inputs

**Who:** Claude (common-sense review thread), from note 79 after theory reviews 1-9

**What.** Note 79's results are adopted (pointer under note 15 §7.18 rule 10). In a family whose traces use pv.split and pv.compose, the layout is a chart: each product with a computed place (traced back to pv.split components) has a cell; each key's row (answer row if pv.compose reads it at every parameter, carry, regroup, else working) and the cell counts per column and row are maxima over the certified Θ, recorded by certify.py or stated by proof cells, and drawn at every parameter. A new carrier, the tray tile, and template, tile-to-cell (one tray per item, the union of R_T over its tray types; decoded by the cell), are declared for types whose every occurrence has a cell. A no-carry answer digit read by pv.compose under a key read only sometimes is a missing copy step (trace review). An answer cell waiting on a carry decision takes no gesture until it is committed, then the gesture of the committed outcome. In a test, after any wrong commit, acts stay available: out of bounds they are unscored, in bounds they are graded on their actual inputs; the session sets the right/wrong mark and a boolean unscored, and blame.ts skips unscored entries. The bounds table covers drag-carried inputs only; typed inputs need in_bounds and run as code or a declared field-language bound.

**Why.** Note 79 (docs/theory/79-column-digits-and-slips.md): the traces give every column digit a place, but all 108 grade 4 families took the neutral rack, so 503 bank commits put answer digits on a board apart from the numbers, failing rule 10. Passed theory review 9 (docs/reviews/theory/79-column-digits-and-slips-review-9.md) with EE1 applied. Owners: grade4-tools (chart layout, rows and counts, tray, bounds table, copy steps via the trace review), item-compiler and session (tray template, unscored and grading on actual inputs), game (blame.ts skips unscored). Open: the physical-size premise of the slip bound, put-back, long-division bring-down, time before practice.

**Governs:** note 15 §7.18 rule 10; content/grade4 translation layouts; interfaces/src/engine/session.ts log marks; game/src/core/blame.ts

## 2026-11-26. The session log marks each act on its actual inputs after a wrong commit in a test

**Who:** Claude (item-compiler and session builder)

**What.** Each session log entry carries the act's operand values (inputs), its mark for its unit (right) and unscored. The mark is the verdict until a wrong commit is kept in a test. After one, it is the item's gradeAct: the response against the production's run on the act's actual inputs, unscored when those inputs are outside the production's bounds. Undo restores the state before the wrong commit (where undo is offered: lessons and tests, not the guide, by note 110 rule 7; decision 2026-12-01 "Note 110 adopted: the guide is bounded at commit with no undo; lessons and tests keep the status quo until the undo draft lands"). A compiled item's gradeAct reads the operands' values from the state. While its offers bind each step to its trace inputs (theory 69 §4 not yet compiled), those are the trace step's inputs, so right is the trace verdict and unscored is false, as note 79 §2.2 states for that case.

**Why.** Note 79 §2.2 (rule of review 8 DD1), adopted 2026-11-26: blame.ts reads each entry's mark and skips unscored entries, and the grading belongs in the session log.

**Governs:** interfaces/src/engine/session.ts; interfaces/src/engine/compile.ts

## 2026-11-26. Compiled items lay a chart family out on its chart, with a digit tray

**Who:** Claude (item-compiler builder)

**What.** For a family whose layout_id is chart, compileItem places each trace product in the cell the record reserves for it. The product's key is (column, production, ordinal), from the subject's placing function (grade 4: tools/chart.py place_of, the one certify counts with). The cell is the key's row in families[f].rows and the product's rank in that column and row, in trace order. A digit list the chart does not place is a number written into the chart, on the next given row. It refuses a chart family with no chart or rows, no placing function, more products in a column and row than the chart's counts, or one commit in two cells. An answer cell's step follows the decision taken on the value it is written from (the step's after), so the cell takes no gesture until that decision is committed. The item publishes its layout (chart and tray) and cellOf(key), the cell a commit writes; each cell is bound to one product, so this is public. A component of a product that a step reads is its own carrier once the product is committed, as a given's component already was, and a move's operands name it. A product's displayed value keeps a number a number. TraceStep.result is typed unknown, as traces store lists. The renderer draws the chart in full from the start (carry and regroup rows, the numbers written in, working and answer rows), the tray's tiles, and drops a tile or a dragged card on a cell as the commit that cell names.

**Why.** Note 79 §§2.1-2.2 (adopted 2026-11-26): the digit is committed at its place, the chart is drawn in full with counts fixed per family, tile-to-cell decodes by the cell, and the answer cell waits for the committed outcome. Note 79 §1: the place is computed from the stored inputs.

**Governs:** interfaces/src/engine/compile.ts; interfaces/src/render/ItemView.tsx

## 2026-11-26. The interfaces stage places chart products with the subject's placing function

**Who:** Claude (item-compiler builder)

**What.** When a family's layout is chart, compile_items.ts calls the subject's procedure/tools/chart.py place_of on every trace of that family's problems, once, at compile time, and refuses if the module is missing. It passes the places to compileItem and stores them with the family's chart, rows and tray in items.json. The generated index.ts rebuilds each item from those stored values, so the game never runs Python.

**Why.** Note 79 §1 and §2.2: the place is computed from the stored inputs, and certify counts the chart with the same function (grade 4 tools/chart.py, agreed with grade4-tools), so the compiler and certify cannot place a product differently.

**Governs:** interfaces/scripts/compile_items.ts

## 2026-11-26. A chart's given rows may be listed as given cells, and a product in a cell sits on a chart-cell

**Who:** Claude (item-compiler builder)

**What.** ChartLayout.given_rows is optional. When it is absent, the rows the numbers are written into are the record's cells with row "given", as grade4-tools writes them. The compiler gives every product that the chart places in a working, carry, regroup or answer cell the published carrier chart-cell. It does not ask the kit, because the kit's productCarrier has no layout and place_of decides which products have cells.

**Why.** Note 79 §2: a product's reserved place is its chart cell. grade4-tools' record lists the given rows as cells, and the kit cannot tell a cell product from a rack product without the layout.

**Governs:** interfaces/src/engine/compile.ts

## 2026-11-26. A chart cell's tray offers its digits, and a faster drag of equal evidence dominates

**Who:** Claude (common-sense review thread), from note 80 after theory reviews 1-3

**What.** Note 80's results are adopted (pointer under note 15 §7.18 rule 11). (1) The tile-to-cell tray of note 79 offers a chart cell's declared language, 0-9 (as the chart-field's one digit per place), not the union of R_T; a tray is a cell's response language shared by every type writing into the cell, unlike a type's board (note 78 rule 5). So pv.zero_out and pv.all_zero take the tray in every family; pv.add_ten and pv.digit_up keep boards. (2) Rule 6: a drag template A is infeasible at a step type when another drag template B with the same drag count and ranking e at least A's has the lower worst-case count of inspected items (carriers plus values, serial search) at every required commit of every instance; under the durations box with shared operators and a positive slope B is then faster for every operator vector. For the chart digit types the board's bound exceeds the tray's by n_t + r - 11, which gives boards for pv.ones and pv.tens jointly.

**Why.** Note 80 (docs/theory/80-response-carriers-per-item.md): under note 79 the zero types were typed in all 12 families (177 bank commits) inside otherwise dragged charts, and tray against board tied under rule 11. Passed theory review 3 (docs/reviews/theory/80-response-carriers-review-3.md). Implementation: grade4-tools (tray language in TRANSLATE.md §1 and the record; rule 6 in the selection). Open: whether rule 11 counts interface rules to learn (note 81), which decides the carry case.

**Governs:** note 15 §7.18 rule 11; content/grade4/TRANSLATE.md §1; the grade 4 record's template selection

## 2026-11-26. Template selection breaks remaining ties by the fewest response carriers in the build

**Who:** Claude (common-sense review thread), from note 81 after theory reviews 1-2

**What.** Note 81's rule 7 is adopted (pointer under note 15 §7.18 rule 11 (vi)). The last criterion of rule 11, before the canonical tie-break, is the smallest C, the number of distinct response carriers in the whole build, each counted once (an interface rule is learned once). Under it the carry case is pv.ones on the 0-9 tray and pv.tens on its board (rule 6 still decides pv.tens). A per-rule learning time that could place the criterion above rule 6 is an optional ask, which exits at A2 until the course plan counts carrying-column commits.

**Why.** Note 81 (docs/theory/81-learning-cost-in-template-selection.md): under notes 78-80 tray and board tied for pv.ones and the canonical tie-break decided it; cognitive complexity theory (Bovair, Kieras and Polson 1990) gives the direction that each distinct rule costs learning time before practice. Passed theory review 2 (docs/reviews/theory/81-learning-cost-review-2.md). Implementation: grade4-tools (rule 7 in the record's template selection).

**Governs:** note 15 §7.18 rule 11; the grade 4 record's template selection

## 2026-11-26. Grade 4's record writes the place-value chart, the tray and the bounds table

**Who:** Claude (grade 4 thread, grade4-tools builder)

**What.** Grade 4's tools implement notes 78-81 on their side. certify.py records each type's whole-number results (as runs), the whole-number responses of context-drawn drags, the inputs of check types and the place-value chart (tools/chart.py: each product's column from its stored inputs, its key, row and the cells per column and row over Θ). prove.py's proofs declare results and a chart, and replays refute them. translate.py --record ranks e over R_T (note 78 rule 4) and records rule 8's e as e_declared, sizes each number board to R_T at hundred-chart positions (rule 5), offers tile-to-cell on the 0-9 tray where every occurrence has a chart cell (notes 79, 80), applies note 80 rule 6 between a board and the tray, labels each candidate's response carrier for note 81 rule 7, gives chart families (and the written anchors of chart steps, cut to one column) the chart layout with the rack infeasible, refuses a selected build whose canvas lower bound exceeds the canvas (review 10 FF3), and writes the per-item bounds table to bounds.json. pipeline.json declares bounds.json as a record output and tools/chart.py as an input of types and record.

**Why.** Decisions 'Template selection counts only functional foils and sizes number boards to the type', 'Column digits are committed at their chart cell; acts after a wrong commit are graded on their actual inputs', 'A chart cell's tray offers its digits, and a faster drag of equal evidence dominates' and 'Template selection breaks remaining ties by the fewest response carriers in the build' assign these to grade4-tools. The proofs' chart counts are the most their replays show, not yet argued column by column; they are flagged for the translation review.

**Governs:** content/grade4/procedure/tools/certify.py, prove.py, translate.py, chart.py; content/grade4/TRANSLATE.md §§1, 2, 4, 5; content/grade4/proofs

## 2026-11-26. Joint selection: feasibility on the declared law, and the fewest carriers last

**Who:** Claude (procedure-p builder), implementing notes 78 and 81 in construct.joint_best at the grade 4 builder's request

**What.** construct's joint selection (§7.18 rule 11) implements two adopted rules. Note 78 ('rule 8's feasibility is unchanged'): a type candidate is feasible by e_declared, rule 8's value on the declared law, where recorded; e (rule 4, the R_T law) stays the ranking value, the mode choice and e*. Note 81 rule 7: the last criterion before the canonical code is the least C, the distinct response carriers of the build; each type candidate names its 'carrier' (a string, or null for a drop onto the item's own objects, which note 81 §3 counts as no interface rule), and a candidate without the key is refused. C is not per type, so the fast path solves it exactly over the subsets of carriers two or more types could share, and returns 'too many' past 2^20 of them.

**Why.** Measured: grade 4's cnt.choose ranks at e 0 but has e_declared 0.999956, and joint_best found no feasible build, against rule 8. Rule 7 needs construct to count carriers across the build, which the per-type fast path could not. The fast path equals brute force on 5,400 random menus with shared, exclusive and null carriers (test_check JointSelection). Residual: the carrier names are the subject's interface data; construct counts them but cannot see whether two names are one carrier.

**Governs:** procedure/construct.py _score, joint_best

## 2026-11-26. A declared decision domain must give two outcomes

**Who:** Claude (procedure-p builder), from procedure-p review 5 F1

**What.** construct.decision_units refuses a computed decision whose declared domain, together with the bank's input tuples, gives it fewer than two outcomes: its written anchor over that Θ would not separate. Note 77 rule 3 carries a pointer. The restricted support that would let rule 3 step 1 anchor on a sampled row is grade4-tools' to store (certify enumerates Θ); until it is stored and check.py reads it, step 1 moves on.

**Why.** Review 5 F1: run always 'keep', domain ['<'], ['>'], bank ['='] gave a non-separating written anchor, against note 77 rule 4 (an item whose Θ gives the decision one outcome is not evidence for it and cannot be its gate). Grade 4's two declared domains give both outcomes, so nothing stored changes.

**Governs:** procedure/construct.py decision_units; note 77 rule 3

## 2026-11-26. The interfaces stage draws one number board per type over its results, and the chart's place labels

**Who:** Claude (item-compiler builder)

**What.** compile_items.ts no longer reads conventions.canvas.board_detents. For each number-board step type it reads that type's certified results R_T from the record's results runs and refuses a type with none, or with a value outside conventions.canvas.board_positions. It also refuses when board_positions is missing and a board is used. The instrument carries boards: {type: R_T}. The renderer draws one board per step type on the palette. Each detent is a value of R_T at its hundred-chart place (chart by hundreds, row by tens, column by ones), places outside R_T are left empty, and the drawn rows run from the first used to the last used. A drop names its step type. The chart's place labels come from the record's chart template (conventions.field_templates["chart-field"].places, lowest place first), drawn as column headings, and a chart family is refused without them.

**Why.** Decision 'Template selection counts only functional foils and sizes number boards to the type' (note 78 rule 5): a type's board has one detent per value of R_T at hundred-chart positions, with cells outside R_T not drawn. Note 79 §3: the place labels are part of the declared chart template. Reported by the common-sense review thread against compile_items.ts at c7a5db4: grade 4's record now writes board_positions and no board_detents, so the stage would refuse.

**Governs:** interfaces/scripts/compile_items.ts; interfaces/src/render/ItemView.tsx

## 2026-11-26. A number written into the chart is typed into the chart's next free row

**Who:** Claude (item-compiler builder)

**What.** In a chart family, a step whose product is a digit list that the chart does not place (pv.split's) is shown on the chart's next free given row, in the order the player writes the numbers. The rows are no longer bound to the trace's order, so two traces that order the rows differently no longer conflict. The renderer types a field with the parse 'digits, lowest place first' into that free row: one box per column under the place labels, with an Enter. It draws no separate field for it.

**Why.** Note 79 §2 and §3: the method writes each number into the chart, and the chart's place structure is the declared field template. Typing the digits in a box row away from the chart broke the fit to the written form, as the add_multi preview showed. The order of the given rows is not a step on any trace, so following the player's order poses nothing the trace lacks.

**Governs:** interfaces/src/engine/compile.ts; interfaces/src/render/ItemView.tsx

## 2026-11-26. Coin levels per building, priced on the reference path, and puzzle bonuses summed

**Who:** Claude, from the project lead's 2026-11-26 requirements (22:10, 22:20) and the 2026-11-24 balance target; note 85 passed review 5

**What.** The coin economy follows [note 85](theory/85-coin-parameters-from-the-balance-objective.md) (reviews 1–5; review 5 passed):

- **Puzzle bonuses are summed, then multiply income (rule B).** Income is Y = X·F with X the base production and F = 1 + Σ_p B_p. No price depends on F. (Amended 2026-11-26, [note 88](theory/88-puzzle-budget-and-monument-sizes.md) §1.) Each puzzle's full-score step B̄_p is at least the floor of note 88's Rule B′ (the least vector with B̄_p ≥ (k − 1)·s_max(t)·(1 + Σ_{q≠p open at t} B̄_q) at every t on the reference path), which keeps it the best upgrade. Above that floor, the budget and k are computed by note 88 §4 Prop. 4 from the project lead's 2026-11-27 rules (completion, leave one out with horizon δ₊, equal log shares k^(ℓ_max−1) = F_max), on a reference path with every puzzle at the curated best; puzzles that open too late for the leave-one-out rule are refused by name pending the question in note 88 §4. B_p(g) = B̄_p·log((1+ε)/(g+ε))/log((1+ε)/(g_best+ε)), with 0 < ε ≤ g_best where g_best > 0. Monument puzzles count in P_total, ordered by the reference's purchase time.
- **Each building has its own line of levels.** (Amended 2026-11-27, the project lead 00:36: a building's level is the count of its upgrades bought, not a specific item. The player chooses which of the building's flourishes each upgrade buys, in any order; they are mechanically identical, and price, gate and production depend only on the count.) Level ℓ multiplies that building's base production by k, is that building's flourish, costs p(ℓ) (the same on every building), and needs L ≥ τ(ℓ). Level 1 opens the building. There is no town-wide index.
- **Rule S (the schedule).** On the reference path (amended 2026-11-27, note 88 §4: the fastest member following the planner with every open puzzle at the curated best, from the planner simulator; before, ; note 88 §4 lists which guarantees then hold only for members at least as rich): p(ℓ) = δ₋·Y_ref(t_ℓ), τ(ℓ) = L_ref(t_ℓ − δ₊) (0 when t_ℓ < δ₊), ℓ_max = the reference frontier at completion t_c; δ₋ = 1 day (derived from the day lattice, decision "The game stamps practice on the memory model's day lattice"). δ₊ = 7 days (amended 2026-11-27: sourced from the project lead's statement of the longest absence to serve, `docs/vision/project-lead-in-own-words.md` §6; note 88 §2 item 4). So every opening is free.
- **Rule M (monuments).** Monuments open by the units their puzzles use (note 76 §4 item 6). (Amended 2026-11-27, note 88 §4c, review 7 passed: each monument holds exactly one puzzle and is its diegetic place, the project lead 00:42. (superseded by Rule M″ below, the project lead 2026-11-27 01:09). Its price is the coins the reference's base production earns over the return after its opening, p_j = C_j = ∫_{o_j}^{o_j+δ₋} X_ref dt, fixed then: more than a level (d·Y_ref), at most what a player earns in one daily session when its puzzle bonus makes up for its lag behind the reference's levels (players who skip puzzles need about 1.3 sessions), and the largest such, since "saving up for sounds right" and "a meaningful cost" (note 88 §4c Rule M″, review 12 passed with AH1–AH3 applied); the calculation refuses when d·Y_ref(o_j) ≥ C_j, where no price is both, and when the reference has not bought a monument by o_j + δ₋. (Earlier, note 88 §4c Rule M′, review 10 passed: zero is not always the least-budget price, but Prop. 7 shows the least budget is not the rule for a monument's price, since a price moves d, every member's coins and possibly the puzzle's opening, which Prop. 1's premise excludes; a monument whose only role is the place of its puzzle takes the one price that leaves the coin economy as it is without it. the other reading, a goal saved for, rests on the 2026-11-26 entry and its striking of "costs nothing"; the project lead is asked which he means, and the game runs on p = 0 meanwhile; the saving reading would need a saving length no source gives): it is bought, and its puzzle opens, at o_j or the next return; . The rest of Rule M stands.) The reference path saves for each open monument until bought, and Rule S's times are computed with them bought. A monument the reference would buy after t_c is refused. No member has purchases left after its content is complete.
- **k.** (Amended 2026-11-26, note 88.) The budget is now computed from k, so k* no longer fixes k. k is computed by note 88 §4 Prop. 4 (the least k solving its nested calculation in k and F_max), subject to Rule B′.
- Every value above is computed from the class pace data on the planner simulator's reference path, by one function per rule in `game/src/core` that takes the reference path as data, never typed (rule 12; the project lead, 2026-11-26 23:08: a number that comes from a calculation is implemented as that calculation, and trial and error is not a calculation). Figures such as κ ≈ 3.3 or k* ≈ 1.4 in note 85 illustrate outputs; they are not inputs. Where an input has no derivation yet, the tool refuses rather than taking a stand-in.

**Why.** The project lead (2026-11-26, 22:10 and 22:20) asked for puzzle bonuses that add and then multiply income, per-building upgrades with cheap catch-up for new buildings, and upgrades that finish when the content does with no busy work after; on 2026-11-24 he stated the balance target ("ride that edge"). Note 85 derives the schedule from that objective (O1 something affordable at each daily return, O2 not everything affordable, O3 nothing left after completion) and shows: a product of puzzle factors spreads income exponentially, so the sum is used; F outside prices makes every puzzle improvement shorten every wait; level ceilings for slower members are forced (Prop. 7); a goal at every ceiling and no post-content tail cannot both hold with shared prices (Prop. 8), and note 76 D3 with O3 choose no tail. It also fixes game review 15's dead zone (every level is both flourish and investment) and its openings that lengthened waits. What it cannot enforce: players outside note 11's class, the stated toy shares of full ceilings for slower members (up to about 39–46% of the slowest member's daily returns) until the simulator measures them, and k below k* if a bound on note 76 Prop. 6's compounding residual is adopted.

**Governs:** the puzzle bonus form, coin prices, knowledge gates of coin items, monument prices, the level factor k


## 2026-11-26. A template's response may differ from its product: the kit's product() says what it sets

**Who:** Claude (item-compiler builder)

**What.** TemplateKit gets an optional product(template, step, response, at). It returns the product, as canonical JSON, that a response sets at a step, or undefined when that cannot be computed yet. The compiler offers the kit's responses as before. A response is right exactly when its product is the step's result, and the compiler refuses a step where no listed response, or more than one, gives the result. A right commit sets the step's result. A wrong one kept in a test sets nothing, as now. G10 reads the product a move sets, not its response. Without product(), a response is its own product, so nothing changes for grade 4.

**Why.** Book I's cite template (content/euclid-book1/TRANSLATE.md §5, agreed with book1-translate): the player drops a proposition card, so the response is the card and the product is its result on the step's inputs. The trace stores the result, and §7.16 rule 4 makes the result the step's product. A wrong card's product waits on the production evaluator (theory 69 §5).

**Governs:** interfaces/src/engine/compile.ts

## 2026-11-27. Coin budget and level factor from the completion, leave-one-out and balance rules

**Who:** the project lead's rules of 2026-11-27 00:20 and 00:12; note 88 §4 by Claude, review 4 passed

**What.** The coin budget and the level factor k follow [note 88](theory/88-puzzle-budget-and-monument-sizes.md) §4, from the project lead's 2026-11-27 rules (completion, leave one out, balance in the limit; `docs/vision/project-lead-in-own-words.md` §6):

- **Reference.** Rule S's reference path is the fastest member following the planner with every open puzzle at the curated best (B_p = B̄_p). Members at least as rich keep all of note 85's guarantees. A member with F below F_ref waits up to F_ref/F_member returns for a level and has a post-content tail, both shortened by any puzzle improvement (note 88 §4 table).
- **Balance (c).** Equal log shares in the limit: k^(ℓ_max − 1) = F_max. (Amended 2026-11-27, note 88 §4b, review 5 passed: ℓ_max = 12 is a content input from the project lead's 00:33 message; levels cost d days of reference income with d computed by bisection so the reference finishes at t_c + δ₋, refusing if finish times are not ordered as d, O1 needs d ≤ δ₋, and k = F_max^(1/11) by monotone iteration.)
- **Leave one out (b).** With I_p = ∫_{o_p}^{t_c} X dt / X_c on the reference path and h = δ₊ = 7 days (the weakest reading the sources support), a_p = (h − δ₋)/(I_p + h) (amended 2026-11-27 for late puzzles, note 88 §4a, review 5 passed: the reference buys everything by t_c + δ₋, the last purchases are levels, and Rule M places the last monument early enough for its puzzles to meet the rule), B̄_p = a_p·F_max, F_max = 1/(1 − Σ_p a_p). This is first order and sufficient.
- **The calculation (note 88 Prop. 4, amended by §4d after game review 17; review 8 passed).** Both steps take the least sufficient value: the least v ≥ 1 with v ≥ T(v), where T is Φ(k, ·) for the budget F and F*(k)^(1/(ℓ_max − 1)) for k, computed on the path v produces. Bracket it by iterating v ← T(v) from 1 until v ≥ T(v), then bisect to adjacent doubles and return the upper end. Refuse if the iterates neither reach the requirement nor keep rising, if Σ a_p ≥ 1, at Rule B′'s ceiling, or if the bisection's evaluations show more than one sign change. On a step path the answer is the least evaluated v meeting the requirement. Report a jump across the requirement; at a jump, split the budget's slack by one common factor, B̄_p = c·a_p·F with c = (F − 1)/(F·Σ a_p). Report k = 1 for a course with no puzzles. Rule B′ must hold at the result.
- **Late puzzles.** While any puzzle makes Σ a_p ≥ 1, the calculation refuses and lists the puzzles latest-opening first with their a_p; none is excluded on its own. Whether the leave-one-out rule covers puzzles that open near the end is a question put to the project lead (note 88 §4).
- **Skills (d).** "Mastering every skill but one" is one lesson never passed; it blocks everything by construction (no building, no line, no monuments using its units). A lapsed unit is still mastered (note 88 §4a).
- **Where it runs.** One function per step in `game/src/core`, taking the simulator's reference path as data. Nothing is typed.
- **Monuments.** One puzzle each, priced at C_j, the reference's base coins over the return after its opening, and saved for (note 88 §4c Rule M″ from the project lead's 01:09 answer, Prop. 7; refused when a level then costs C_j or more); §2's φ and D_j are withdrawn.

**Why.** The project lead (2026-11-26 23:08) ruled that a number coming from a calculation is implemented as the calculation, never typed. On 2026-11-27 he stated the rules that set the puzzle and level rewards: everything bought at about content completion, a really good scorer missing one puzzle unable to buy everything in reasonable time, and levels and puzzles of equal importance in the limit. Note 88 §4 turns them into a calculation, and review 4 passed it. It supersedes note 85's chosen budget κ and k* as fixers of the budget and k. What it cannot enforce: the first-order leave-one-out wait understates the true wait (so the budget is sufficient, not least), existence and uniqueness of the solution are not proved (the calculation refuses when it cannot bracket one), and late-opening puzzles await the project lead's answer.

**Governs:** the puzzle budget, the level factor k, Rule S's reference path

## 2026-11-26. Book I: the translate stage's first part, the step types (note 15 §7.18 rules 6-9; note 69 §4)

**Who:** Build teaching interfaces for each skill

**What.** Book I's translate work is two stages. The first, types, runs before the sweep (it reads none) and runs tools/translate.py, which publishes the instrument of content/euclid-book1/TRANSLATE.md §1 as data and writes translation_types.json: for each step type of the bank, its candidate templates and e at every commit. Decisions take option-drop, suppositions suppose, base gestures their gesture's template, every other step cite. Cite counts every palette card on every legal binding of the visible carriers (note 69 §4 rule 4) and records e at the trace step's own binding beside it (the compiler's present offers). The second, translate, is the record (translation.json: layouts, certificates from note 83 and the sweep, the joint selection) and has no tool yet; translate.py --preview builds one family's record for a look.

**Why.** W3: the stage had no tool. The coordinator made this thread the stage's builder (2026-11-26 22:44 UTC). Measured on the bank: 81 step types, 1,215 commits; one type (g.point, at a free point, one commit) has no candidate with e > 0.

**Governs:** note 15 §7.18; note 69 §§4-5

## 2026-11-27. A carrier shows its subject's words through the kit's face

**Who:** Claude (item compiler builder)

**What.** TemplateKit gains an optional face(carrier, value): the words a carrier of a published template shows for a value. compileItem passes it to Item.face, and the renderer shows it in place of the plain value where it is defined. The subject's translate thread writes it in the subject's kit; the renderer and compiler hold no subject words. With it the renderer draws Book I's instrument as content/euclid-book1/TRANSLATE.md §§1 and 5 publish it: the figure from its carriers' values, the ordered operand group as a strip (a click appends, an entry's click removes), the palette's cards dropped on the strip or clicked to cite them on the group, and one row of option chips per step type.

**Why.** TRANSLATE.md §1 publishes fact-cards and proposition-cards 'in Book I's words' and §5 asks the item compiler for the figure carriers and the ordered operand strip. A face computed by the renderer would put subject words in a file that must hold none (ItemView's header), so the words come from the kit, the subject's chosen input (note 56 §4). Option chips per step type keep two decisions that share a template from showing as one vocabulary.

## 2026-11-27. Book I: a named figure whose centre the methods construct is read at half the bend (note 83's question left to translate)

**Who:** Build teaching interfaces for each skill (Book I translate builder)

**What.** A family may declare that its methods construct its named figure's centre (families.json figure.centre). The box then reads the named figure's corner triples at half the bend (productions.py declared_relations). bisect_parallelogram_from_point declares it. Recorded in content/euclid-book1/TRANSLATE.md §4.

**Why.** Note 83 left one question to the translate stage: a reading of two points, one the midpoint of two others, is that pair's coincidence at half its measure. The instrument (TRANSLATE.md §1) guarantees legibility only at the margin, and the learner sees the midpoint at half the pair's distance, so the half measure must clear it. Measured (W1): the sweep failed 8 of 7,500 grid draws on bisect_parallelogram_from_point, every one with the named figure between 1° and 2° from a collapse, at readings through the centre O or the line through it. With the declaration the box leaves those draws out and the family's sweep has no failure; the stored problem's least relation measure is 7.8°. The old code read the stop at the full bend, which admitted figures whose centre readings fall within the margin.

**Governs:** note 83; content/euclid-book1/TRANSLATE.md §4

## 2026-11-29. The reference path is the envelope of the fastest member playing the game's loop (note 90)

**Who:** Claude (thread: Build the reference-path simulator run), note 90 passed review 2

**What.** Note 88 §4's reference path (the fastest member following the planner) is computed by note 90 Rule R: a member with a session at every daily return who passes every task, playing the game's own loop (advance, which plans with planDay at the game's assumedBudget and daySeed, then completeToday, lesson price in inspiration included), run from every start residue modulo Q (the lcm of daySeed's period and every rotation period met); the path is their envelope: each building at the latest return any start builds its j-th, and the pointwise least mean amplifier and knowledge L at each return, through the latest t_c + δ₋. The run refuses a return that builds more than note 11's λ₊·δ₋ = 1 lesson, a return with a lesson open and none planned, and a DAG declaring puzzles, monuments or a capstone (the content contract does not say which units a puzzle uses). It is game/tools/reference_path.ts, stage game/reference-path. The path inherits the game's provisional TUNING.standardDayMin (the member's budget), PLANNER_HORIZON_DAYS and PLANNER_ROLLOUTS; it is the reference for the planner as it stands and goes stale when they change.

**Why.** No text said which run of the planner is 'the fastest member'. Note 11 fixes the pace (λ₊ = 1 a day, δ₋ = 1 day) and the outcomes of the fastest member (all passes); the game fixes the budget of a member who follows its plan; the planner reads the calendar, so equally fast members differ by start day, and note 85's envelope is the one combination at or below each of them. Review 1 measured that the planner's model misses the inspiration price that holds the stub's member at day 1, so the member plays the game's loop. Reviews 1-2 of note 90 (docs/reviews/theory/90-reference-path-member-review-*.md). What it cannot enforce: the start hour (returns at the day start; review 1 measured hours 0, 6, 12, 18 alike), a faster member by 'study more', and puzzles until the content contract declares them.

**Governs:** the reference path of note 88 §4; game/tools/reference_path.ts; stage game/reference-path

## 2026-11-30. A question a well-defined question can settle goes to the researchers

**Who:** the project lead (project chat, 2026-11-30 00:35 UTC)

**What.** A decision or an ambiguity that a well-defined question can clear up is sent to the outside researchers as an open-problem note, built by `research-asks.md` A1–A9 with `procedure/ask.py`. It is not put to the project lead, and it is not settled by improvisation or by a familiar convention. Claude's part is to orchestrate: decompose the question into the decisions it rests on, settle the inputs that are measurements, derive what can be derived (A4), send the rest as asks, apply each answer by its outcome table, and send follow-up questions until the decision is taken. A question that spans many decisions is run as a program with an index note, as [note 92](theory/92-coordination-research-program.md) does for how content work is coordinated. CLAUDE.md rule 2 and "How to settle an open question" carry this rule.

**Why.** The project lead, 2026-11-30 00:35 UTC: "You are the orchestrator; orchestrate the research. Just know that if a decision or ambiguity can be cleared up by a well-defined question, it can be sent to external researchers for clarification and possibly full resolution. You need to take note of how this is supposed to work." ([his words](vision/project-lead-in-own-words.md#how-the-work-is-coordinated)). Project memory is off, so the rule lives in the repository's standing guidance, where every coordinator and thread reads it.

**Governs:** CLAUDE.md rule 2 and "How to settle an open question"; every coordinator and thread

## 2026-11-30. Note 91 adopted: a commit where every legal response is a correct act that continues a route is free, not a required commit

**Who:** Claude (thread: Build teaching interfaces for each skill), note 91 after theory reviews 1-3 (review 3 passed, docs/reviews/theory/91-free-commits-review-3.md)

**What.** Note 91 §5 rules 1-5 are in force. A free commit (every legal response, at every θ of the certified Θ, is a correct act by the item's verdict and continues a stored route) is not a required commit of the resolution of problem 38 §3 or of note 15 §7.18 rules 8-9: the selection takes e over the type's other commits and records the free ones; the player still commits it, unscored; it is not an observation of the step's unit. A commit with a second legal binding, an option not alive somewhere in Θ, or a response from which no route goes on stays required. Pointers: resolution of problem 38 §3, note 15 §7.18 rule 8, note 72 §5.

**Why.** Refusing the families at such commits loses 30% of the sampled in-scope weight (7.5 of 25.0 units, 8 of 34 families) and gains no assessed act, since e = 0 there under every template (note 91 §§1, 3).

**Governs:** note 15 §7.18 rules 8-9; the resolution of problem 38 §3; note 72 §5; the translate selection and check.py's evidence check

## 2026-11-30. Evidence is taken over required commits; free commits are listed beside it (note 91 rule 1 in procedure-p)

**Who:** Claude (procedure-p builder), at the teaching-interfaces thread's request

**What.** Note 91 rule 1 in procedure-p. A step type's `min_evidence` (and a candidate's `e`) is the least e over its required commits; its free commits are listed beside it as `free_commits`, a list of commit sites (e.g. "problem:trace:step"). A type with no required commit under its template has `e` / `min_evidence` null, the least over an empty set (+inf), which only a non-empty `free_commits` can stand for. `construct._feasible` and the joint selection (`_score`, the decomposed e*) read e that way and never refuse a type for its free commits; `construct.select` carries `free_commits` into the selected type. `check.py`'s evidence check requires e > 0 where e is given, and a non-empty list of sites where it is null.

**Why.** Decision 2026-11-30 "Note 91 adopted: a commit where every legal response is a correct act that continues a route is free, not a required commit" puts note 91 §5 rules 1-5 in force and governs check.py's evidence check, but names no file on a Licenses line. Before this change check.py refused every type whose least e over all commits was not positive, so the 8 of 34 Book I families whose commits include free ones (7.5 of 25.0 units of sampled in-scope weight, note 91 §3) could not pass. Rules 2-5 (unscored display, unit observation, which commits stay required, certification over Θ by the record stage) belong to the record and item tools, not this check.

**Governs:** note 15 §7.18 rules 8, 11; note 91 §5 rule 1; procedure/README.md

## 2026-11-30. Grade 4 ranks drag templates whose responses leave R_T in a rank stage after certify

**Who:** Claude (grade 4 DAG thread)

**What.** A new grade 4 stage, rank (tools/rank.py), runs after certify and before record. It reads every certificate, takes R_T as the union of their results (note 78 §7.1), and for each family whose recorded responses for a context-drawn drag template include a value outside R_T, computes that template's least ranking e under note 78 rule 4's law, context by context: W = V ∩ R_T at a context with responses V, e = 1 − a/|W|. Families certified by enumeration are enumerated again over certify.py's support; families certified by proof state the least in PROOFS[fid]['rank'] and in the proof, and the replays may only refute it. The record takes that least for those families and the certificate's least evidence elsewhere, and refuses a template whose responses leave R_T where the rank stage has none. certify.py keeps finished families across a cut-off run (note 93 R2), so /procedure/resume.py is a declared input of certify and rank.

**Why.** The record refused card.largest_left, card.smallest_left and copy: their certificates show responses outside R_T (0, 9, and up to 999,995 shown values), and rule 4 counts only the responses in R_T at each context. The certificates store only the union of responses, which cannot give the per-context least, and R_T is known only after every family is certified. Storing every context's response set is not practical (tens of thousands of distinct sets per family for copy), so the least is computed once R_T is known.

**Governs:** content/grade4/procedure/pipeline.json; content/grade4/procedure/tools/rank.py; content/grade4/procedure/tools/translate.py; content/grade4/TRANSLATE.md §4

## 2026-11-30. Grade 4's rank stage states proof families' least in proofs/rank, never stamps a refused family, and certify declares the tools it runs

**Who:** Claude (grade 4 DAG thread)

**What.** Applies grade4-tools review 1 (docs/reviews/tools/grade4-tools-review-1.md). (1) The least copy ranking of the five proof families is 1/2, proved for every instance in content/grade4/proofs/rank/copy.md (at least two values of 0 to 9 are shown at every copy step), stated in tools/rank.py STATED with witnesses that attain it; the earlier 2/3 for closest_left and dec_closest, which the review refuted, and the unargued sections in the family proofs are removed. (2) rank.py writes a refused family with its failures and without the run's stamp, so the next run recomputes it, and the record refuses a rank file with failures. (3) The certify stage declares the tool files it runs (catalog, certify, chart, prove, teacher, translate) instead of tools/*.py, so a change to rank.py alone does not make certify stale; rank declares those plus rank.py and proofs/rank/*.md.

**Why.** Review 1 found the stated 2/3 refuted by instances of Θ, the stated values unargued (replays are a sample, rule 12), and a refused run that a rerun with the same inputs would pass as kept. Keeping the ranking's proof out of the certify inputs lets a correction to the ranking rerun only the rank stage.

**Governs:** content/grade4/procedure/pipeline.json; content/grade4/procedure/tools/rank.py; content/grade4/proofs/rank/copy.md

## 2026-11-30. A course's puzzles are a maximal feasible set (note 95)

**Who:** Claude, by research (note 95, review 3 passed); approved by the project lead, 2026-11-30 03:18 UTC

**What.** The set-level puzzle standard left open by the 2026-11-26 second-currency decision. P1: a course with puzzle content has at least one puzzle, and the set includes the earliest-opening candidate in the pool. P2: the set is a maximal feasible set from the candidate pool containing that candidate: no candidate can be added without breaking 'fewer than skills', note 76 Prop. 8 for each puzzle, or rule (b) and Rule M'' computed by game/src/core/coin-schedule.ts on the course's real reference path (note 90 Rule R); the calculation refuses a set outside it, and its maximality test is built with it. Which maximal set is chosen, when several exist, is a chosen content input (CLAUDE.md rule 12) whose recorded reason favours openings spread over the course. P3: applied once a DAG produced by procedure P exists; the only reference path now is the stub's. No research ask is sent.

**Why.** Note 95: the purpose of puzzles (note 76: something to think about between lessons) ranks sets by coverage, which never falls as puzzles are added; no sourced term favours fewer (each a_p depends only on its own opening, so adding puzzles makes none less outsized); ordering maximal sets needs the time players take to exhaust a puzzle, which is player behaviour an ask may not take up. The project lead, 2026-11-30 03:18 UTC: 'The puzzle count makes sense to me.'

**Governs:** docs/decisions.md#2026-11-26. A second currency for interactions besides learning, gated by knowledge held (its set-level standard); game/src/core/coin-schedule.ts; the ask draft `puzzle-set-standard` (withdrawn by note 105 §7 on 2026-11-30; kept in history at commit 02ff2f3d, `docs/ask-drafts/puzzle-set-standard.json`)

## 2026-11-30. The carrier search of the joint selection is exact by components

**Who:** Claude (procedure-p builder), from the grade 4 thread's measurement of its record

**What.** `construct._least_carriers` (the last two criteria of §7.18 rule 11, C of note 81 rule 7 then the code) searches each component separately: two step types are joined when some non-null carrier could be taken by both. C is the sum of the components' C (a carrier belongs to one component) and the code is compared entry by entry in key order (each entry belongs to one component), so the least (C, code) of the build is each component's least; within a component the search over used shared carriers is unchanged. "too many" now means a single component has more than the limit (2^20) of shared-carrier sets. `check.py` names the carrier search, not "a layout that requires a template", when that is where "too many" arose.

**Why.** Measured on grade 4's record (53b6114d): 190 step types, 27 carriers shared by two or more types (5 field kinds, 21 option sets, the tray), so the whole-menu search had 2^27 sets and `joint_best` returned "too many"; the record had no selection. Each of the 27 lies in its own component (sizes 28, 16, 13, 7, 6, 4, 3, 3, 3, 2 types ...), so the exact search is 27 two-way choices; it now returns the selection in 3 ms. The result equals brute force (procedure/tests/test_check.py, 300 random menus with several components and up to 6 shared carriers, beside the existing 400). The rule computed is unchanged: rule 11's order and note 81 rule 7's C.

**Governs:** note 15 §7.18 rule 11; note 81 rule 7

## 2026-11-30. Grade 4's record is its own tool, writes rule 8's e as min_evidence, and refuses a record without a selection

**Who:** Claude (grade 4 DAG thread)

**What.** The record and preview code moves from tools/translate.py to tools/record.py, and the record stage runs python3 tools/record.py; translate.py keeps the step types, candidates and evidence that certify.py and rank.py import, so a change to the record no longer makes the certificates stale. Grade 4's preview commands call python3 tools/record.py --preview {family} {out}/rec in place of translate.py --preview. The record writes each selected type's min_evidence as rule 8's e (e_declared, the declared law that feasibility and check.py's rule 8 test use) and its rule 4 ranking e as ranking_evidence; a template made ineligible by note 80 rule 6 carries e_declared 0, so the joint selection cannot take it; and the record refuses, writing nothing, when the joint selection gives no build or too many to compare. Moved code is unchanged: record.py on the current inputs reproduces translation.json and bounds.json byte for byte before these three changes.

**Why.** check-translate refused five types on rule 8: card.largest_left, card.smallest_left, cnt.choose and fac.pick_side because min_evidence held the ranking e (0) instead of rule 8's e (0.5 and above), and pv.tens because the selection took tile-to-cell, which rule 6 had made ineligible but whose e_declared stayed 0.9. Before the procedure-p carrier fix, the record also wrote an empty selection where it should have refused (construct, don't check). With the fixes, check.py --stage translate passes on a scratch copy. Each record fix had cost a three-hour recertify because certify imports translate.py.

**Governs:** content/grade4/procedure/pipeline.json; content/grade4/procedure/tools/record.py; content/grade4/procedure/tools/translate.py

## 2026-11-30. Grade 4 counts a check type's accepted field responses over the whole field, from stated accepted runs

**Who:** Claude (grade 4 DAG thread)

**What.** A grade 4 check production with whole-number responses states accepted_runs(inputs): the whole numbers its check accepts, as runs [lo, hi] with hi None for no end (cnt.choose [[1, None]], fac.pick_side [[2, 9]], rel.arrays the asked sizes). tools/translate.py counts a number-field's accepted responses over its whole language, 0 to 10^7 − 1, from the runs, where it had reused the count over the board's 435 cells. It reproduces the runs against the check on the whole board and at each run's ends, and refuses a disagreement or a check type that states none. The record's refusal names the types with no feasible template.

**Why.** Handed on from theory review 1 of note 98: cnt.choose's field accepts 9,999,999 of 10^7 responses, so rule 8's e is 10^-7, floored to 0, but the record showed 0.999956 (1 − 434/10^7). Counting a predicate over 10^7 values per context is not practical in certify (4,855 distinct cnt.choose inputs), so the production states the accepted set, and the board's range checks it.

**Governs:** content/grade4/procedure/productions.py; content/grade4/procedure/tools/translate.py; content/grade4/procedure/tools/record.py

## 2026-11-30. Grade 4's record refuses a type with no feasible template and its families, and selects over the rest

**Who:** Claude (grade 4 DAG thread)

**What.** Where a step type has no feasible template (rule 7(d)), tools/record.py records the type as refused with each candidate's reason, and records every family whose worked solutions use it (its written anchor included) as refused with the type named. It makes the joint selection, rule 6 and the commits over the other types and families. check.py --stage translate still fails, naming the type. Today this is cnt.choose ('choose a number and check it'), with between_units, dec_between and dec_less_model: rule 8's e of its field is 10^-7, and under note 91 §2 the commit is required, since later steps read the chosen number. It is an obstruction under note 69 §5 until the item compiler's production evaluator exists. The record also makes every template of a check type with whole-number responses ineligible where its check accepts more than one value at a commit whose product a later step reads (note 91 §2: the stored route goes on only from the trace's value, so the item and the production disagree). On the current bank that is cnt.choose and fac.pick_side ('a side chosen to try', other_rectangle), which theory review of note 98 handed on.

**Why.** The item compiler asked that the record refuse those families by name and let the rest through (its builder confirmed no reading of note 69 §5 unblocks them sooner). One refused type had made the whole record refuse, so no grade 4 family's selection was recorded, although rule 7(d) refuses the type, not the build.

**Governs:** content/grade4/procedure/tools/record.py

## 2026-11-30. The interfaces stage builds no family the record refuses, and the gate report lists it

**Who:** Claude (item compiler builder)

**What.** compile_items.ts skips every bank problem whose family the translation record marks refused (families[f].refused). It writes them into items.json under 'refused' with the record's reason, and compiles the rest. run_gates.ts lists them in report.md under 'Not built'. Nothing about a refused family is compiled or gated, and nothing is waived silently.

**Why.** A family with no feasible joint build is the resolution of problem 38's 'reportable obstruction' (§7.18 rule 11). Grade 4's record now refuses three families and an anchor on cnt.choose, which waits for note 69 §5's production evaluator (note 91 §2). Without this, one refused family blocks the interfaces stage for every other family, since the compiler refuses the whole run on one failing problem.

## 2026-11-30. A family refused under rule 7(d) is a reported obstruction

**Who:** Claude (procedure-p thread), on the grade 4 thread's question whether a family rule 7(d) refuses blocks the other families' interfaces

**What.** check.py's translate stage reads `refused: {types: {rule: reason}, families: {fid: {reason, types}}, lost_mass: {weight, of, share}}` in a subject's translation.json and reproduces each part: a refused type has a non-empty recorded candidate list and no candidate in it that is feasible under rule 8 and eligible (procedure-p review 12 F1); each reason starts 'rule 7(d):' and names the obstruction; each refused family names the refused types its traces use, and every family whose traces use a refused type is refused with it; lost_mass is the refused families' in-scope weight, recomputed from items.csv. Refused families and types are left out of the per-family checks and the joint selection (and so is a type only refused families use, since rule 11 selects the delivered build); all of these are printed as outstanding obligations after the pass, never as a pass of those families.

**Why.** The resolution of 38's Result line makes an uncovered case an outstanding obligation that is reported, not a pass and not a reason to withhold what is covered; note 15 §7.18 rule 7(d) refuses a type with no feasible template; rule 12 states a restricted scope with its lost mass, and the refusal is stated the same way. Without this, one obstructed type (note 69 §5) blocks every family's interfaces, which no rule asks for. Each part is a reproduction of the subject's construction (rule 12 of CLAUDE.md, note 56), not a hand-written list.

**Governs:** procedure/check.py translate stage

## 2026-11-30. Ranking e: the range exception for |R_T| ≥ 2 needs both §7.2's reason and its consequence (note 98)

**Who:** Claude (procedure-p thread), from note 98, which passed its theory review in round 19 (reviews 35 and 36, two independent readers)

**What.** Note 78 rule 4 is amended by note 98 §5. For a type with |R_T| ≥ 2, rule 11's "largest least e" uses g under the blind law uniform over the template's acts whose response lies in R_T, except when both (a) some template of the type has a context whose commit is required under it (note 91 §2) at which the item, by its verdict, accepts every value of R_T on every binding legal under that template's law, and (b) every template selectable for the type in rule 11's order (with a feasible drag template, its drag templates; eligible and feasible under rule 8, eligibility read under rule 4's law) has least ranking e 0. Then each template with such a context is ranked under rule 8's declared law at every context, and the type's other templates keep rule 4; the selection reads the switched e. Types with |R_T| = 1 stay under note 78 §7.2 (note 99). On grade 4's record it switches nothing: the card types fail (a), and cnt.choose and fac.pick_side are obstructions that the record refuses.

**Why.** Note 78 §7.2 switches the law on three links: knowing R_T is knowing the answer; so every template ranks 0; so every build's least e is 0 and rule 11's criterion stops separating. Note 98 §4 shows that each other option switches where one of the links fails, and so overrides rule 4's verdict on foils it was adopted to discount. The derivation decides (research-asks.md A4). Residuals from the passing reviews: (b)'s drag-first reading follows construct.joint_best's independent branch and assumes no layout requires a template (none does today); a switch of an unselectable template is inert; the binding count is note 99's.

**Governs:** note 78 rule 4; note 15 §7.18 rule 11 (largest least e); the record stage's ranking e

## 2026-11-30. A chart's numbers written in are the subject chart module's, the ones its given_rows counts

**Who:** Claude (item compiler builder)

**What.** For a chart family the interfaces stage takes, from the subject's chart module (procedure/tools/chart.py), which trace steps write a number into the chart: its SPLIT production, the steps observe() counts into given_rows. It passes them to compileItem as writtenIn. Only those steps go on the chart's given rows. Before this, the compiler treated any unplaced digit-list product as written in.

**Why.** The compiler and certify counted the given rows by different definitions, so 6 grade 4 families (larger_perimeter, mixed_add_sub, mixed_sub, round_cards, sum_times; 9 problems) were refused with 'more numbers are written into the chart than its N rows'. In those families the compiler had put the results of rel.join, geo.rect_sides, rel.perimeter, card.put and frac.of_parts on given rows, although none of them is written into the chart. Theory/79 §1 asks for the subject's one function, the one its certify stage counts with. With the change, all 6 compile.

## 2026-11-30. A unit step's options are its context's two unit words

**Who:** Claude (grade 4 thread)

**What.** At unit.perimeter and unit.area, an option-drop item lists the two options as this context's words: the results of the unit.perimeter and unit.area productions on the step's inputs (for example feet and square feet). The vocabulary in tools/translate.py still names them by role, the length unit or its square, which fixes m = 2 and the option set's carrier, so the evidence and the certificates are unchanged. Implemented in tools/record.py listed().

**Why.** Note 15 §7.18 rules 8 and 9: the responses an item lists are the options the template offers, and the right response is one of them. The record listed the role labels while the production's result is the context's word, so the right response was not listed and the item compiler refused rect_area_units MCAS-2026-21 and rect_perimeter_units MCAS-2025-4. Each listed word is computed by the production that implements its rule (note 56), not typed.

**Governs:** content/grade4/procedure/tools/record.py; content/grade4/TRANSLATE.md §3

## 2026-11-30. A commit's size is held per occurrence: the listed responses must agree, the size is the alive route's

**Who:** Claude (item compiler builder)

**What.** When one commit (signature) occurs in several traces of a problem, compile.ts requires only that the kit's listed responses agree across occurrences. The size of the response language is kept per occurrence, and the verdict's language membership, the weight of a wrong response and the counts of a state use the size of the first occurrence on a method still alive in that state (the first occurrence when none is). The refusals for a size below the listed count or below 2 use the least size.

**Why.** Grade 4's rounding families (estimate_total, round, round_test) share copy commits whose listed responses are identical in every trace but whose sizes differ by route, because the size is the length of the number being copied on that route. A route-dependent size is a fact of the route, not a conflict in the record, and the state already names the alive routes; refusing these problems was the compiler's defect, not the record's (grade 4 thread, cause 1).

**Governs:** interfaces/src/engine/compile.ts

## 2026-11-30. Chart products across methods: keys by Rule K, cells by Rule C″ (note 101)

**Who:** Claude (item compiler thread); note 101 round 13 passed by both readers (reviews 21, 22)

**What.** Note 101's rules are adopted for chart families whose instances have more than one worked solution. Rule K: a family takes instance keys (ordinals over the instance's distinct products, first occurrence, traces in stored order) when at every play over Θ they need no more copy commits than trace keys, and somewhere fewer; otherwise trace keys (place_of's today). Rule C″: within each (column, row) of an instance, the per-trace rank is kept when it gives each shared commit one cell and conflicting commits (one trace holds both, or one state can offer both) different cells; otherwise the lexicographically least among the least colourings of the conflict graph. Counts are maxima over Θ. compile.ts assigns cells by Rule C″ and no longer refuses a commit whose traces rank it differently; chart.test.ts tests it. Grade 4's chart.py (place_of with the family's kind of keys, Tally per instance), certify.py and prove.py, and compile_items.ts's call of place_of, carry Rule K and the counts.

**Why.** Note 101: rule 7(a) is per state, so commits never offered together may share a cell; under the adopted model of notes 80 and 81 cells are unpriced and the cell dimension ties, so by research-asks A1 the per-trace rule keeps running where valid and the least colouring changes what it draws least where it is not; copy commits are priced, so keys are chosen by dominance per play. Grade 4's 4 refused problems (closest_left ×2, MCAS-2024-40, MCAS-2025-38) then build, and no problem that builds today changes its cells.

**Governs:** interfaces/src/engine/compile.ts; content/grade4/procedure/tools/chart.py; note 79 §2.2; note 78 §2

## 2026-11-30. Book I record stage: tools/record.py writes translation.json, with supports outstanding until cell proofs exist

**Who:** the book1-translate builder (thread: Build teaching interfaces for each skill), on the coordinator's 2026-11-30 ask to resume the record stage

**What.** content/euclid-book1/procedure/pipeline.json gives stage translate a tool, tools/record.py. It reads translation_types.json and makes the joint selection with construct.select over the feasible candidates (free commits beside e, note 91). It refuses each type with no feasible candidate, and each family using one, with lost mass (decision "A family refused under rule 7(d) is a reported obstruction"). It records one layout per family (the figure layout, TRANSLATE.md §1) and the commits the kit reads (TRANSLATE.md §5). Written anchors are enumerated over their one instance. Every sampled family's support is recorded as outstanding, an uncovered obligation that check.py --stage translate names, until its cell proofs over the real ranges exist (resolution of problem 38 §6).

**Why.** W3: the stage had no tool (tool review F6). Grade 4's record is its own tool for the same reason (decision 2026-11-30 "Grade 4's record is its own tool"). The item compiler needs the record to compile and gate the families that are not refused. Certification is a separate obligation, and recording it as outstanding states it without passing it.

**Governs:** content/euclid-book1/procedure/pipeline.json stage translate; content/euclid-book1/procedure/tools/record.py

## 2026-11-30. A worked step's direction names the move, from the template's law

**Who:** Claude (item compiler thread), on tool review 1 F4

**What.** The compiled worked example's direction for each step is the move to make: what the record's pick and drop law for the step's template picks (the step's inputs as their carriers show them; a tray tile or a card for a law that picks one), where it drops (an option chip's word in quotes, a value on the number board, the step's chart cell, an empty place), and for a field template the entry typed, written back through the field's declared parse (digits highest place first for 'digits, lowest place first'; n/d for '[n, d]'; 'n unit' for '[n, unit]'). Words are the kit's face where the subject gives one; a given that is not a value (a story sentence) is named ('the story'). compile.ts composes it; types.ts declares the record's laws and field parses; chart.test.ts checks it, and that no internal id reaches it.

**Why.** Tool review 1 F4: the direction was '<rule> on <inputs>', internal ids that reached the player. The 2026-11-24 entry 'Every problem carries an annotated solution' (the project lead) says each annotation directs the player to make a specific move ('move this over here'); §7.16 rule 6 makes it the step's rule applied to its inputs. The record's laws and field parses (translation.json conventions, theory 69 §5) are the stored source of what a move picks and drops and how an entry is typed.

**Governs:** interfaces/src/engine/compile.ts (the script's direction)

## 2026-11-30. The town is a content file per subject, and the coin stages run for every subject with a DAG

**Who:** Claude (thread "Make the DAG and town data-driven"), on the project lead's request of 2026-11-30 17:56 UTC and his messages of 2026-11-23 21:08 and 2026-11-24 19:55

**What.** The game reads everything it shows about a subject from data, the town included, and the stages that price the coin economy run on every subject with a DAG.

- **The town file.** Each subject's town is `game/content/<subject>/town.json` (schema `mastery-town/1`, `TownFile` in `game/src/content/schema.ts`): where the hall, the wonder and each node's plot stand, each building's look (shape, hue), the flourishes (each building's line of levels; ℓ_max is their number, note 88 §4b) and where they sit around a house. It is a chosen input, the authored art of decision 2026-11-23 "Fixed, authored town layout", and it is the adapter of decision 2026-11-24 "Prototype scope" that maps the content onto the game. `procedure/coverage.json` claims it as chosen. `game/src/content/town.ts` (`townOf`) reads it, and `game/src/ui/Town.tsx` draws only what `townOf` returns: no position, look or flourish spot is decided in the drawing code.
- **What the file leaves out** is placed by game/README.md choice 1's stopgap and only that: a node with no plot stands on the spiral outside every authored plot, its look from a hash of its topic; with no file, the hall is at the origin, the wonder past the last building, and there are no flourishes. `townOf` refuses a plot for a node the DAG lacks and another schema. The loader's note says how many buildings stand on the stopgap, so a DAG drops in and plays before its town is authored.
- **Flourishes move out of the DAG.** `flourishes` leaves `DagFile`; it is town content. The stub's twelve move to `game/content/stub/town.json`, whose plots are seeded from the stopgap layout so the stub looks as it did.
- **The stub is a subject like any other.** Its DAG is `game/content/stub/dag.json`, its town, reference path and coin schedule sit beside it, and `game/src/content/package.ts` (`assemble`) builds every subject's package the same way, the stub included. A town or schedule written for another subject is not taken.
- **Per-subject stages.** `game/pipeline.json` reference-path runs `tools/reference_path.ts` with no argument: for every subject with a DAG (`tools/subjects.ts`: each `content/<subject>/dag.json` and the stub's) it writes `game/content/<subject>/reference.json`. coin-schedule runs `tools/coin_schedule.ts` the same way and writes `game/content/<subject>/coin-schedule.json` from that subject's path and its town file's flourishes. Both read `/content/*/dag.json`, so a new or rebuilt subject DAG makes them stale and `pipeline.py status game` names the rerun. The loader takes each subject's town and schedule by folder (`import.meta.glob`), so no game code names a subject.

Following the standing rule, no save needs converting: towns are keyed by subject and node id as before.

**Why.** The project lead asked (2026-11-24 19:55, project chat) for the learning DAG to be disentangled from the game "with a separate component tethering these together", and (2026-11-23 21:08) for a fixed, hand-made town with full artistic control; decision 2026-11-26 "No backwards compatibility" rests on the design being data-driven. Measured first (W1), at ca73635f: the game read nodes, units, items and minutes from a subject's dag.json, but the town's layout was a spiral formula and its looks a hash in `game/src/ui/Town.tsx` (README choice 1, a stopgap), the flourishes lived in the stub's DAG file, which `procedure/dag.py` does not write, and the reference-path and coin-schedule stages named `content/stub-dag.json`, with the schedule attached only to the stub in `stub.ts`. So a real subject's dag.json would have loaded with no authored town, no levels beyond the workshop and no coin schedule, while the stub ran the full economy.

W2: the town file both guides and refuses: the stage's status points a new DAG at the rerun, the loader's note names the buildings still on the stopgap, and `townOf` refuses plots that name no node. What it cannot enforce: whether a subject's town is authored at all (the stopgap stands in, and says so), or that its art is good; nor that a subject's town file carries its DAG's `subject` (a mismatched one is ignored and the note says no town is authored).

**Governs:** game/content/<subject>/town.json; game/src/content/town.ts, package.ts, load.ts, schema.ts; game/src/ui/Town.tsx; game/pipeline.json reference-path and coin-schedule; game/README.md choice 1


## 2026-11-30. Every lesson and guide is bounded at each commit site, over all methods

**Who:** Claude (item-compiler builder), on session review 1 S1

**What.** The session holds REFUSED_PER_SITE = 2 (theory/68 §5) and applies it to every item it runs; Item.refusedPerSite is removed. A lesson or guided session refuses to start on an item that has no site function (a test needs none). The compiler publishes cap.refused_in_lesson as 2s + 1 with s the distinct commit sites over all the item's methods, not over the longest route; note 68 §5's text is amended to match. Hand-written items (the game's stub and fallback) declare one commit site per item, the move's kind.

**Why.** Session review 1 (docs/reviews/tools/session-review-1.md) S1: the bound held only for items declaring site and refusedPerSite, and in the running game a fourth refusal at one site left a stub item open, against theory/68 §5 and note 44 item 4. Holding the number in the session and refusing siteless items makes the bound a construction of the session, not a check left to each item (note 56). The reviewer also measured 168 refusals with the item still open under a cap of 167 on a two-method item: a lesson can refuse at sites of one method while keeping commits of another, so only the count over all methods bounds it.

**Governs:** interfaces/src/engine/session.ts; theory/68 §5

## 2026-11-30. A monument opens when the units its puzzle's moves use are learned

**Who:** Claude (thread "Make the DAG and town data-driven"), at the coordinator's request of 2026-11-30 18:04 UTC, from notes 76, 88 and 90

**What.** The content contract says which units a monument's puzzle uses, so monuments enter the reference path and the coin schedule. Nothing here is a new rule: it applies the texts that already settle it.

- **Where they are declared.** Each monument is an entry of the subject's town (`monuments`): its id, its place, and its one puzzle (note 88 §4c) by id; `interfaces/src/<subject>/puzzles.ts` declares the puzzle's moves, as move kinds of the subject's catalog. The puzzle is a chosen input (note 76 §4 item 5). A DAG file that declares puzzles, monuments or a capstone is still refused by the reference path: they are town content.
- **Which units the puzzle uses** is derived, never written (note 76 §4 item 5: "the units its moves use, hence when it opens"): the unit that owns each of its moves in the catalog (`MoveSpec.unit`), `puzzleUnits` in `game/src/content/monuments.ts`. A move the catalog lacks is refused.
- **When it opens** (note 76 §4 item 6; note 88 §4c): when those units are learned, and a unit is learned when the lesson that introduces it is passed (note 88 §4a), so when the building of the node whose new unit it is stands. A unit of the catalog's base modules is known before the course. `monumentNeeds` gives the nodes; a unit no node introduces and no base module owns is refused. On each start of the reference run the monument opens at the first return after the last of those nodes is built (coin-schedule.ts's reading of Rule M, "the first return after its puzzle's units are learned"); on the envelope at the latest opening over the starts (note 90 §3). Each monument's puzzle is listed with its monument, so it opens at the monument's purchase.
- **The stage.** `game/pipeline.json` reference-path reads each subject's town file and, when it declares monuments, the subject's item module (`interfaces/src/<subject>/index.ts`, the stub's `game/src/content/stub.ts`), and refuses monuments on a subject with no module. The coin schedule reads the monuments from the path as it already did (Rules M, M″).

No monument is authored yet. Puzzles are chosen after a subject's DAG and interfaces are complete (decision 2026-11-26 on the second currency; note 95 P3), and no toy stand-in is written for a computed coin value (decision 2026-11-26 "Game constants: no toy stand-ins for note 85's computed coin values"); the stub's town has none.

**Why.** Note 90 §3 refused any monument "until the contract says which units each puzzle uses", and the coordinator asked for the contract instead of an open item. By CLAUDE.md "How to settle an open question" step 1 the governing texts settle it: note 76 §4 item 5 derives the units from the puzzle's moves, item 6 and note 88 §4c open a monument when they are learned, note 88 §4a reads a passed lesson as a mastered unit, and note 90 §3 already gives the envelope rule. So no note or ask is needed; this entry states the contract that implements them. Measured (W1): with a monument needing `add`, `sub` and `multf`, or `area_perim`, on the stub, the path opens it at returns 1, 6 and 8, and the coin schedule prices the first two and refuses the third by Rule M (the reference would buy it after completion), as note 88 intends.

What it cannot enforce: that a puzzle's declared move set is the one the puzzle really plays (the puzzle's own module, when puzzles are built, should export its move set so the town file names it instead of listing it); and the game screen does not yet draw or sell monuments (game/src/ui), which is the game-ui builder's work.

**Governs:** game/content/<subject>/town.json monuments; game/src/content/monuments.ts; game/tools/reference_path.ts; game/pipeline.json reference-path; note 90 §3

## 2026-11-30. Durations price each mode as the engine runs it, and refuse unbounded items (durations review 2)

**Who:** Claude (builder of durations), on review 2 of durations (docs/reviews/tools/durations-review-2.md)

**What.** procedure/durations.py prices an item in each mode the game runs it in (game/src/ui/Card.tsx). The practice item (lesson mode) is priced exactly, by search: right commits along the methods still alive, each method with its own deps and after; up to cap.refused_per_site refusals at every site offered on the way, each with its feedback line; and one refusal more ends the item. No item-wide total is applied, because the session enforces none. A scored item (test mode) is at most budget kept commits plus cap.undo.test undos and redos. The guided walk (the worked example, and 'Show me how' after a miss) is the script's directed commits, with up to cap.refused_per_site refused moves at each script step, priced at the dearest move offered there. A lesson is L = σ-(walk + practice + 2 tests), U = σ+(walk + practice + 3 tests), and H = U + σ+ walk. A review is paid even when missed: τ = H = σ+(test + walk), and L is σ- times the shortest submission (the prompt alone). Items are refused when they publish no per-site bound, no undo bound per mode (cap.undo), or a test cap not enforced at commit (cap.kept_at_commit); when a method's deps and after form a cycle; or when the script does not name its steps (script[].key). Note 67 §4 is amended to match.

**Why.** Review 2 measured the old bound on the 287 compiled grade 4 items. It found three blocking defects. D1: it applied a total refusal cap that the session does not enforce, and merged dependencies across methods, so it ran up to 32% low on 59 of 64 multi-method items. D2: tests are unbounded. D3: guided walks are commits, not reading. Also, undo is free in every mode (game/src/ui/ItemRunner.tsx; session.ts), so a lesson repeats without end too. Note 44 gives no finite τ or H for unrestricted retries. On the same compiled items, with undo set to zero, the new lesson maximum equals the review's independent oracle on all 281 items the oracle finishes, and refuses the 2 that can never complete (D5). What it cannot enforce: the walk is priced on seed 0's script, and the test bound can exceed the dearest feasible prefix (note 67 §6).

**Governs:** procedure/durations.py; note 67 §4


## 2026-11-30. An answer cell waits only on earlier decisions; a method that cannot complete is refused

**Who:** Claude (item-compiler builder), on durations review 2 D5

**What.** In compile.ts the answer-cell rule (note 79 §2.2) adds an after edge from an answer cell's step to a decision that shares an input with it only when that decision does not itself wait, through deps or after, on the cell's step. Such a decision comes later and is not the decision on the value the cell is written from. compileItem then refuses any item whose method's steps cannot all be ordered under deps and after.

**Why.** Durations review 2 D5: in GEN-closest_left-cmp.decide_more_places (both methods) and NYSTP-2026-19 (taught) the rule closed a cycle (43 and 37 steps), so the method had no execution and note 44's L was undefined, yet the item compiled. With the edge restricted, both compile and their methods order. With the old edge, the new refusal names both problems (measured). The refusal makes 'every method is executable' a construction of the compiler rather than a check left to durations (note 56).

**Governs:** interfaces/src/engine/compile.ts (answer-cell after edges)

## 2026-11-30. Each script entry in items.json names its step's key

**Who:** Claude (item-compiler builder), on durations review 2 D3

**What.** compile_items.ts writes key (the directed move's args[0], the commit site of that step) on every script entry, beside goal and direction.

**Why.** Durations review 2 D3 prices the guided walk and the worked example as executions of commits, which needs each directed step's site; without the key durations.py falls back to a coarser bound. The key is the value the compiler already computes for the move; nothing new is chosen.

**Governs:** items.json script[].key

## 2026-11-30. Durations price a scored item's repeated wrong commits exactly (durations review 3)

**Who:** Claude (builder of durations), on review 3 of durations (docs/reviews/tools/durations-review-3.md)

**What.** procedure/durations.py prices a scored item (test mode) by exact search over the engine's rules. Every commit is kept, at most budget in all. A wrong commit leaves its step undone (compile.ts apply), so the step stays on offer and no method dies. Only a step whose language holds a wrong response can take one. Along a path of right commits, the rest of the budget goes to the dearest such step offered so far. Past 200,000 states the bound is budget times the dearest step. Note 67 §4 is amended, and §6's false residual (the distinct-step sum as an upper bound) is removed.

**Why.** Review 3 R3-1 found the test bound below the engine's maximum on 172 of 270 grade 4 items (for example 2.18 against 14.57 minutes), so H was not a certificate. On the same scratch-compiled items, the new maximum equals the review's independent search (review3.py) on all 270 items it finishes. (Amended: that rule, theory 110 3b, was dropped in round 3, so the wrong-commit branch stays.)

**Governs:** procedure/durations.py; note 67 §4

## 2026-11-30. A worked example's steps follow the order the session offers them

**Who:** Claude (item-compiler builder), on durations review 3

**What.** compile.ts builds an item's script along a route: at each point, the earliest trace step whose deps and after edges are all committed. Trace order is kept wherever the session offers it. A step that an answer cell's after edge holds back waits until what it follows is committed.

**Why.** Durations review 3 found that 9 chart items' scripts direct a step before its after edges allow it (for example MCAS-2025-12, step 2). The guided walk accepts only the directed move, so it would stop at a move the session does not offer. Note 15 §7.16 rule 5 says the route takes the trace's steps in an order the trace allows. The order is now built that way, not checked afterwards (note 56). After the fix, all 9 problems' scripts follow their edges (measured on their 7 families); interfaces 70/70.

**Governs:** interfaces/src/engine/compile.ts (script order)

## 2026-11-30. Grade 4's ports pick is ordered, with (H) on unmixed signatures (note 104)

**Who:** Claude (grade 4 thread), from note 104, which passed its theory review in round 9 (reviews 17 and 18, two independent readers)

**What.** Note 104 §§3-4 and §5's interim are in force for grade 4's `ports` pick law (note 15 §7.18 rule 6, note 69 §4 rule 1). (1) The pick is ordered (§3, by fidelity: rule 7(a) and note 38 §1). (2) At single-input and bounded multi-input ports of an unmixed signature (no two ports of one sort of which one takes a list), the legal bindings are (H): every sort-respecting port function, compared up to the declared port symmetries (§4, by the adopted menus rule priced by the durations box and note 80). (3) At a `*` port the interim runs: pairwise distinct carriers, length at most the display's carriers of the port's sort. It is undecided, its cost is stated in §5, and the size bound that would replace it is research (draft pick-star-size-bound). (4) On a mixed signature no law is stated: every `ports` candidate of a type whose production has one is ineligible, and the type is refused only as rule 7(d) refuses any type (§1, §6 step 5). No grade 4 signature is mixed. Note 100 §2 item 4's declaration of (H-) stays withdrawn. The fix in note 104 §6 (publish (H) in TRANSLATE.md §1 and translate.py, the renderer's ordered pick in ItemView.tsx, the record's rule 7(a) test and its bindings.count wiring, detecting mixed signatures before calling count, which exits) is handed to the translate stage after the recertify run lands.

**Why.** The set pick fails rule 7(a) at 1,142 + 435 bank steps (679 credit another result) and refuses 119 families beyond what every law refuses; every ordered reading decodes every stored and sampled step. Among ordered readings the menus rule's information strictly increases with the legal set at the same modelled price, and (H) contains every other reading at single-input and bounded ports. At `*` lists no option attains the supremum (A4's first exit), so a bound is research. The cross-reuse clause on mixed signatures stops at A1's exit, since no grade 4 build needs it.

**Governs:** grade 4's ports pick law (note 15 §7.18 rule 6; note 69 §4 rule 1); note 100 §2 item 4

## 2026-11-30. A family's goal stated as a value reads as the kit's sentence for it

**Who:** Claude (interfaces builder), with the Book I thread

**What.** The item compiler takes a family's prompt from its requested result (note 15 §7.18 rule 1). When a family states that result as a value instead of words (Book I's anchor families in anchor_families.json: requested null, goal the anchor step's result, or what a decision decides), the prompt is the subject kit's goal(value), a new optional TemplateKit field. compile_items reads anchor_families.json beside domain/families.json, and refuses a family with neither a requested sentence nor a goal the kit phrases.

**Why.** Rule 1 preserves the givens and the requested result (resolution of problem 38 §1), not a publisher's wording. An anchor family has no source sentence; its requested result is the step's result, a value. Words for a value are the subject's (the kit's face() already holds them for carriers), so the kit phrases it and the compiler holds no subject words. Before this, all 124 Book I anchor families were refused for want of a sentence.

**Governs:** interfaces/src/engine/compile.ts (TemplateKit.goal); interfaces/scripts/compile_items.ts (the prompt)

## 2026-11-30. The session cites the 2026-11-24 decision for what differs by mode, not brainstorm 07 §5

**Who:** Claude (session builder)

**What.** session.ts's header and the comment on a test's one submission cite the decision 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences) and theory/110 (2.5, 3e) in place of brainstorm 07 §5. procedure/owners.json's session entry governs by the same decision, note 44 item 4, theory/68 and theory/110 (in review). Comments and the owners entry only; no behaviour changes.

**Why.** No decision adopts brainstorm 07 §5, and the 2026-11-24 decision that adopts note 25 points to brainstorm 07 §9 (note 68's question, struck 2026-11-30; theory/110 2.5). The citations pointed at an unadopted text (reviews 9, 10, 11 and 12 of theory/110, handed on).

**Governs:** interfaces/src/engine/session.ts (comments); procedure/owners.json (session entry)

## 2026-11-30. Durations price the Done that ends every run (theory 110 round 7, 4a open)

**Who:** Claude (builder of durations), on the session owner's report of theory 110 round 7 (review 12 B2)

**What.** The box gains a required feature 'done', one per Done click. Every run is priced with the Done it ends with: practice, test, and the walk's Next or Close. A practice item also gets a failed Done (its click and its line) at the start and after each accepted commit, except the one that completes it. A test is budget + 1 commits plus a Done, which covers both open forms of theory 110 §4a: F1 ends with a Done, and F2 ends at the first commit past budget. A box without 'done' is refused.

**Why.** Theory 110 round 7: under F1 a test run ends with a Done, which item_row did not price (review 12 B2), so U and H were below a reachable execution. The lesson's failed Dones were priced as a line with no gesture. Note 44 counts the work the player does.

**Governs:** procedure/durations.py; note 67 §4

## 2026-11-30. Book I: the box reads a stated bound with the stored figure's rounding error

**Who:** Claude (book1-tools builder, thread: Build teaching interfaces for each skill), on note 106 review 13's measurement, at the coordinator's request

**What.** - *A stated bound allows the rounding of the stored figure* (`productions.stated_bounds`, `side_ratio`, `box_check`; constants `STORED`, `FLOAT`). Each bound the box reads on the given figure (a length, a point's gap from a line, a ratio, every angle of a figure, the angles in turn round a point, and the domain's 1/5 ratio stop) passes when its measure lies within the bound widened by the error that rounding the given points to 9 places (`tools/trace.py` `pt`) puts into that measure, plus 1e-9 for the arithmetic. Before, each was read with a fixed 1e-9. Rule implemented: note 15 §7.18 rule 12 ("Certify the whole declared parameter set") with resolution 38 §6's P(θ), which reads "geometric bounds" at θ itself. DOMAIN.md declares each family's box, so a θ in the declared Θ meets each stated bound exactly. A computed test that rejects such a θ is a fault of the code. It is not P(θ) failing, and fixing it keeps the declared Θ (it narrows nothing). The slack's value follows from that rule and the rounding `trace.pt` applies. The numeric guard's decision (2026-11-26 "Book I's step builder and menu search after trace review 4", "Its tolerance is the bound on the error that rounding the stored points puts into each term of a fact") is the nearest precedent, not the governing text: it sets the guard in `tools/trace.py`, not the box.
- *Stage* (decision 2026-11-26 "Book I: trace review 14's box findings applied as input to translate's certification"; decision "A review answers its declared question; other findings are handed on to their stage"): the finding is the translate stage's certification of the parameter ranges, and this change is made for it. The code it changes is `productions.py`, a book1-tools file, which this thread builds (owners.json; any thread may change a tool). No stored trace changes: the trace, split-anchor, check, types, sweep and translate stages were rerun.
- *Defect measured* (W1): note 106 review 13, check item 6. In `square_secant_exceeds_diagonal` at the declared edge `BE_over_side` = 0.2, 63 of 400 draws were left out as "BE/AB outside [0.2, 5]", against 0 with the rounding removed. The least computed BE/AB − 0.2 was −4.5e-9, against a slack of 1e-9. Note 106 review 16, check item 6, measured every declared parameter edge (168 edges, 40 draws each): refusals that pass without the rounding at 4 edges in 2 families (`square_secant_exceeds_diagonal` `BE_over_side` at both ends, `isosceles_perpendiculars_sum` `AD_over_AB` at both ends). After the change: 0 of 168 edges, and 400 of 400 draws pass at 0.2 and at 0.8.
- *Guide and refuse* (W2): the box is the one object. It leaves out a figure off a bound by more than the rounding error, and keeps a figure within it. Test `test_a_declared_edge_passes_the_box`.
- *Residual* (W9): the margin tests (`within_margin`, 1e-6 in degrees) and the productions' incidence tests are not changed. Whether rounding can carry a reading across them at the shortest lengths of a box is not measured here; it is part of note 106 §10.2's `float_bound` inventory. The 1e-9 for float arithmetic is not itself a derived bound.

**Why.** The box refused declared parameter values at the edge of their ranges: each stated bound was read on the stored, rounded figure with a slack (1e-9) below the error that rounding puts into the measure. A refused declared θ would be a cell that every certificate form but O0 refutes (note 106), though the exact predicate admits it. So the fix belongs in the box's code, and keeps the declared Θ.

**Governs:** content/euclid-book1/procedure/productions.py stated_bounds, side_ratio, box_check

## 2026-12-01. Rule 2 restated from UNDERSTANDING.md §2 and §3

**Who:** The coordinator as organiser, on the project lead's approval of the audit of the Nov 30 changes (2026-12-01 02:53 UTC: "Go ahead."); carried out by Claude (thread 'Audit today's changes against the understanding')

**What.** CLAUDE.md rule 2 is restated from `UNDERSTANDING.md` §2 and §3 in the project lead's own words: the standard is objective correctness reached through mathematics, everywhere, process design included; an unsettled question is a research question by default and is never put to the project lead; `docs/theory/` is the research programme Claude runs, where the theory any part of the project needs is developed and the outbox for asks and answers; Claude is always searching for the most ambitious well-defined questions whose answers would reduce ambiguity anywhere in the project, not only when stuck; the search is kept in `docs/research-candidates.md`; theory was never a rulebook; the finished mastery, credit-assignment and scheduling research is a result to build on. "How to settle an open question" steps 3 and 4 no longer say a note "gives a rule": a note works the question out, and a rule that follows is carried to where it is enforced.

`docs/research-candidates.md` is kept as the start of that standing search. Its header no longer routes candidates through the reverted Q2 and V5, it says that candidates 2, 3, 4 and 7 build on the finished results and reopen none of them, and it gains entry 11 (note 92's programme).

**Why.** `UNDERSTANDING.md` lines 9 to 12, 15 to 24 and 50, and the project lead's words they quote: 2026-11-23 ("There's an objectively correct way to set up a mastery learning system"; "the most ambitious/ideally resolvable conjecture that would most benefit the project"), 2026-11-25 ("I have no authority here"), 2026-11-30 22:32 ("It was never meant to establish rules at all. It was to organize the development of the mathematical theory needed for any aspect of the project"), 22:46 ("You are supposed to be actively and ALWAYS searching for ambitious research questions ... It's not for getting unstuck") and 22:50 ("we finished that research project"). Candidates 2 and 4 were checked against line 24: candidate 4 takes note 25 C7's joint inference as given and asks how to apply it through FSRS's one grade per unit, which the README calls a stand-in; candidate 2 takes note 41's optimality under the true model as given and asks for the loss when the game's outside FSRS weights are not that model. Neither reopens the finished research.

**Governs:** CLAUDE.md rule 2 and 'How to settle an open question'; docs/research-candidates.md

## 2026-12-01. Durations read cap.kept_at_commit per mode

**Who:** Claude (durations builder), on the coordinator's report of theory 110 round 16

**What.** durations.py reads cap.kept_at_commit as a per-mode map keyed as cap.undo is (lesson, guide, test), and requires its test entry to be true before it prices a scored item. A single flag is refused. Pricing is unchanged: budget + 1 while 110 §4a's form is not in force. Tests and note 67 §4 follow.

**Why.** Theory 110 round 16, a draft round still in review and not adopted, writes cap.kept_at_commit per mode (its rule 3 and the paragraph after its rules); this entry follows that draft, so a later round that changes the shape reopens it. The single-True check would refuse every item, even once every mode holds the bound. Only the test's bound enters the pricing: a lesson keeps only accepted commits, and the walk follows its script.

## 2026-12-01. Note 112 adopted: no range on undo and encoding is sourced

**Who:** Claude (thread: Build the item compiler and gates stages), note 112 after theory reviews 1-12 (round 6 passed: reviews 11 and 12)

**What.** Note 112 is in force as a finding, not a rule. No study varies the withdrawal of a right commit in practice; the sources give only a null average over learners who choose whether to use freedoms next to it, which bounds no state of note 110 4d, so no range on how the practice item's encoding depends on the kept record is declared, and note 110 4e item 2 stays open. A per-state range that keeps a law where the permission lowers encoding (L- or Lc) would separate note 110's lessons-and-tests options, U3 ahead under either reading of the regret (note 112 §5); the practice item sets no lesson verdict, so the switch and the forfeit enter only through encoding or as time. That is what research-candidates and any later search for a source look for (note 112, What would change it).

**Why.** Both readers of round 6 report nothing (reviews 11 and 12; decision 2026-11-30 on two independent reviewers). Note 110 4e item 2 names the declared range it needs as note 112's result, and the result is that none is sourced.

**Governs:** note 110 4e item 2

## 2026-12-01. G3: an oracle that forwards to another oracle is not a call

**Who:** Claude (thread: Build the item compiler and gates stages), on the grade 4 gates run of 2026-12-01

**What.** G3's static test of the sources ignores a module's oracle defined as forwarding to another oracle on the same state (a line 'oracle: (s) => ….oracle?.(s) ?? []'). The forward is matched by its whole form: nothing before it on the line may name an oracle (tool review 4, G3-1). Every other call of an oracle outside engine/enumerate.ts and engine/gates.ts still fails G3. gates.test.ts plants the forward (passes), a forward with a different argument, a call after a forward on the same line, and a call under another key (all fail).

**Why.** G3 implements 'only search and the gates may call an oracle' (gates.ts, G3; brainstorm 08 §4 G3: no automation). The merged catalog of compiled items (compile.ts mergeCatalogs) defines each unit's oracle as a dispatch to the item's own module; that definition runs only when search or a gate calls the merged oracle, so it is the oracle, not a caller. Measured: G3 failed all 287 grade 4 items on that one line (gates report 2026-12-01), and no play path calls it. What it cannot enforce: a forward is recognised by its text on one line; a forward written another way still fails, which errs toward refusing.

**Governs:** interfaces/src/engine/gates.ts (G3)

## 2026-12-01. Grade 4's instances stage stores worked solutions of other instances for the gates

**Who:** Claude (grade 4 thread), on the item compiler thread's report of gates G4 and G16

**What.** A grade 4 stage, instances (tools/instances.py), runs after the record and before interfaces. For each family the record keeps (not refused, not a written anchor) it writes instances/<family>.json: seeds 1-90 (G4's fresh seeds) drawn by the family's own draw seeded 'instance:<family>:<k>' at the grid arguments where the draw has an instance (a proof family's cell representatives), and one instance per parameter the record lists (a cell's recorded instance, or the first instance of the draw's support at the parameter; none, written 'instances: 0', where the draw has none). Each carries every admitted method's worked solution in the bank's format, written by the taught methods (teacher.Trace checks each step by its production) and checked by the family's checker, as tools/build.py and tools/certify.py do. The interfaces stage reads instances/*.json. Seed 0 stays the bank problem. The stage also writes instance_commits.json: each instance's commits ({size, listed} per trace and step, keyed <family>@<seed> and <family>@θ<i> as the item compiler names the instances) by tools/record.py's commits under the record's selected templates, R_T and trays, since the record runs before it; the grade 4 kit reads them beside the record's. For the record to serve every instance, the certify stage records each type's templates that can commit it at every instance of Θ (certificates' templates), and the record makes a template that cannot ineligible (rule 7(d)), counts a family's Θ types in its tray and canvas, and refuses a family whose Θ uses a refused type.

**Why.** docs/tools/item-compiler-and-gates.md §1: G16 and G4's copy test need instances other than the bank problem, and only the subject's trace builder writes worked solutions. Every instance is already in the certified support Θ, and its worked solution is the one certify checks; storing it is a construction by the tools that produce the bank, so nothing is typed.

**Governs:** content/grade4/procedure/pipeline.json (stage instances); content/grade4/procedure/tools/instances.py

## 2026-12-01. Compiled items are posed on their family's stored instances

**Who:** Claude (thread: Build the item compiler and gates stages), on the grade 4 gates run of 2026-12-01 and the grade 4 thread's instances stage

**What.** A compiled item is posed on its family's stored instances. The interfaces stage (compile_items.ts) reads `procedure/instances/<family>.json`, the subject's instances stage (decision of the grade 4 thread declaring it). Each seed's and each recorded θ's instance is a problem of its own, with stored, step-checked traces. The stage compiles each one with compileItem, so a refusal is a finding about that instance or the record, and the stage writes nothing. It writes them to `interfaces/src/<subject>/instances.json` (declared as the grade 4 interfaces stage's output, with index_source.ts as its input), and each item record gains `budget_max`, the largest budget over the family's instances.

The module (index_source.ts) compiles an instance when it is first posed, and runs it against the one CATALOG, which dispatches on the state's item. `posedFamily` (compile.ts) gives the item:
- `at(seed)`: a stored problem of the item's pool; seeds past the stored ones wrap round them (the bank problem it compiles from is not posed, decision 2026-12-03 "The game's problems are our own");
- `atTheta(θ)`: undefined where the draw has no instance at θ;
- `answersOf(seed)`: its recognize steps' responses on that instance's script.

The Session poses the item at its seed (Item.at), with that instance's givens, budget, script and grade. `scriptOf` reads the posed script. G16 replays `atTheta(θ)` whole and skips a θ with no instance. A preview writes an empty instances.json.

**Why.** G4's copy and recognition tests and G16 failed on every compiled item (250 and 287 of 287, gates report 2026-12-01). A compiled item posed one stored problem, so every seed was that problem and no θ could be replayed. docs/tools/item-compiler-and-gates.md §8 records that instances need their own stored, step-checked traces, which only the subject's trace builder writes (note 56 §4: items are compiled from the traces, never written). G4 replays fresh instances (brainstorm 08 §4; P §7.9 item 9), and G16 replays the recorded parameter support (§7.18 rule 12). Each instance's budget is its own methods' length (note 110 3d), so the session runs the posed one. What it cannot enforce: the merged catalog checks that a move kind's static fields agree only across the bank items, not across instances compiled at load; and the game's bundle carries every instance.

**Governs:** interfaces/scripts/compile_items.ts; interfaces/src/engine/compile.ts (posedFamily); Session; G4; G16; items.json budget_max

## 2026-12-01. Grade 4 stages that call translate.candidates declare bindings.py and construct.py

**Who:** Claude (grade 4 thread), on grade4-tools review 3 F1

**What.** The grade 4 stages types, certify, rank, record and instances declare tools/bindings.py and /procedure/construct.py among their inputs, since translate.candidates calls bindings.py (note 104 §6) and bindings.py imports construct.py.

**Why.** Review 3 F1 measured that a change to bindings.py left those stages current while their outputs changed (543 lines of translation_types.json). A stage's inputs are every file its commands read (note 66).

**Governs:** content/grade4/procedure/pipeline.json

## 2026-12-01. A step type's row or board is captioned where an item draws several of one template

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 4 (C2)

**What.** Where an item draws two or more step types of one template whose drop is among a type's vocabulary or a type's board (grade 4 TRANSLATE.md §1: 'one chip of the type's option vocabulary', 'one detent of the type's board'), each row or board is captioned with the subject's words for its step type, TemplateKit.typeName(rule), published in items.json's instrument as names. The worked direction names the row ('onto "<=" under "<name>"') or board ('on the "<name>" number board'). The interfaces stage refuses an item that needs a caption the kit does not give. The rows and boards stay drawn whole for the item.

**Why.** Review 4 (C2) measured NYSTP-2026-16 drawing eight unlabelled boards and four identical rows of method chips, with the worked direction saying 'onto 2 on the number board'. The record poses one vocabulary row and one board per step type, so a row's place is the step it serves and has to be legible. Showing a row only at its step would say what comes next, which the instrument drawn whole avoids (ItemView). The words are the subject's (the compiler holds none, as with face and goal).

**Governs:** interfaces/src/engine/compile.ts (TemplateKit.typeName, directions); interfaces/scripts/compile_items.ts (instrument.names); interfaces/src/render/ItemView.tsx

## 2026-12-01. Compiled items take an act on every legal binding (note 69 §4)

**Who:** Claude (item-compiler builder), from tool review 4's F3; coordinator's go-ahead 2026-12-01

**What.** The item compiler follows note 69 §4 rules 1-4 (tool review 4, F3).

- **Acts on every legal binding (rule 1).** A template whose pick binds `ports` takes an act (step type, binding, response) on every legal group of visible carriers. Where the record's law says `pick.order: "ordered"`, the group is a sequence under the subject's published reading (grade 4's (H): tools/translate.py PORTS_LAW, one of tools/bindings.py LAWS; note 104). Otherwise it is a set of distinct carriers that fits a signature. Ports come from productions.py through construct.port_table; each shown value's sorts from SORTS and REFINE. A value may be in two sorts (Book I's points made with facts). interfaces/src/engine/bindings.ts holds the grammar and the readings. interfaces/scripts/check_bindings.ts reproduces bindings.count and bindings.decodes on every stored context; run_gates reports it as gate B.
- **The verdict (rule 2, as replaced by "Items are playgrounds, not replays of one stored method").** An act is right when its response is its production's result on its actual inputs.
- **Wrong acts (rule 3).** A wrong act kept in a test sets its product. The product is the carrier `wrong:<k>`, in the chart cell of a step on the same binding, else on its type's product carrier, and later acts may bind it. No mode refuses it. After a wrong commit, an act off a step's own binding is graded by the subject's bounds table (theory/79 §2.2; grade 4's bounds.json). Outside the bounds it is unscored. Where the table does not tabulate the act (a typed input, a field type), it is unscored and logged `ungraded`, as the decision of 2026-11-26 leaves typed inputs to code or a declared field-language bound.
- **Counts (rule 4).** m is the legal groups times the responses, and a the accepted (binding, response) pairs. The groups are counted by sort where each carrier is in one sort, else enumerated.
- **Refusals at compile.** The compiler refuses a ports type with no ports, sorts or reading (note 69 §5). It refuses a trace step whose own inputs are not a legal group, since no pick decodes to them (§7.18 rule 7(a)).
- **What compile_items writes.** It puts each item's ports, the sorts of every value it can show, the reading and the bounds table into items.json. `cap.refused_in_lesson` counts every legal group as a site: exactly where sorts are disjoint, and bounded otherwise. script[].key names the compiled step; the move names the binding.
- **The renderer.** It commits the act of the target's step type on the picked group. A field template shared by two or more ports types of an item is drawn once per type, captioned with the kit's words. A shared field would name no step type, so its act would not decode to one step (§7.18 rule 7(a)). compile_items refuses an item that needs such a caption the kit does not give.
- **The search is unchanged.** The route search, G10, G12 and G14's guess rate still walk the listed acts: each enabled step's binding with its listed responses. report.md says so. Rule 5 stays open (research candidate 12). Where a wrong binding is tried is research candidate 13.

**Why.** Tool review 4 measured F3 in play. Under grade 4's ordered pick, the right carriers picked in another order were neither committed nor counted, which is the guard §7.18 rule 7(c) forbids. Grade 4's record counts those bindings in m. Note 69 §4 is adopted, and note 104 publishes (H).

Measured on 2026-12-01:

- **Grade 4's bank.** The legal groups at one context reach 10^116, so the acts are judged by a predicate (accepts), not listed.
- **Grade 4 compile.** Under a copy of the record with the ordered law, every grade 4 bank problem compiles except where the kit gives no caption. 41 field step types need captions: 25 on number-field, 5 on equation-field, 12 on relation-field. 91 of 296 bank items have two field types that share a template and a sort word.
- **Reproduction.** check_bindings agrees with tools/bindings.py on 5,329 contexts' counts and 15,152 groups' decodings.
- **Book I.** 147 of 158 Book I families compile, with no timeout. Book I's record states no order. Four families whose steps bind one point twice are refused under the set law: anchor.rec.on_line, csc1873aug_6, csc1874jan_6 and its oblong variant. Its renderer draws an ordered strip, so this is a finding for Book I's translate stage.

The listed acts stay the search's space. Rule 5 needs the productions run on other bindings, and too many bindings to list.

**Governs:** interfaces/src/engine/compile.ts, bindings.ts, session.ts, types.ts; interfaces/scripts/compile_items.ts, index_source.ts, run_gates.ts, check_bindings.ts; interfaces/src/render/ItemView.tsx; content/grade4/procedure/pipeline.json (interfaces and gates inputs)

## 2026-12-01. A ports law that states no order is refused at compile (review 5)

**Who:** Claude (item-compiler builder), from tool review 5

**What.** The item compiler refuses a template whose pick binds `ports` when the record's law states no `pick.order`, instead of reading the group as a set of distinct carriers. Each law then has one reading, shared by the compiler, the counts and the renderer (which draws a ports pick as an ordered strip). Also: the strip's hint is shown only for ordered picks and reads "Click what you pick to put it here, in order."; `compile_items.ts`'s refusal summary counts the bank problems the refusals name, not the refusal lines.

**Why.** Tool review 5 (docs/reviews/tools/item-compiler-and-gates-review-5.md), finding I5-1: the compiler read an unordered ports law as a set while ItemView drew the same law as an ordered strip, and Book I's TRANSLATE.md §1 states ordered with repeats, so one law had two readings. Note 104 publishes a reading per law; a law that publishes none has no group the compiler may count (note 69 §4 rule 4) or judge (rule 1), and a default is an invention (CLAUDE.md rule 1). Note 56 §1: a construction refuses inputs it cannot build from. I5-2 and I5-3 are the review's renderer and summary findings.

**Governs:** interfaces stage; item compiler

## 2026-12-01. Ordered groups over carriers in two sorts are counted exactly (note 69)

**Who:** Claude (item-compiler builder), from Book I's translate builder's report

**What.** Where a display carrier is in two sorts (Book I), the item compiler counts a ports type's legal ordered groups exactly with `bindings.countFree`, never by enumerating them up to a limit or by an upper bound: the words over the display's carriers that some signature parses, each `*` run no longer than the reading's reach (as `countOrdered` and grade 4's `bindings.count`), counted once each by the subset construction of the signatures' automaton over classes of carriers that fit the same ports. It handles two variadic ports and overlapping signatures. It counts only under a free reading (no cap, no repeater limit, every run may repeat: "H*", "H_D"); a display with a carrier in two sorts under any other reading is refused at compile. `refused_in_lesson`'s sites use the same exact count in place of `boundGroups`. Gate B (`check_bindings.ts`) reproduces either form a subject's `bindings.annotate` gives: sorts as counts by sort (`countOrdered`) or as the list of each display carrier's sorts (`countFree`), with `bindings.count` taking the same form.

**Why.** Book I's translate builder reported that with its ordered law ("H*", TRANSLATE.md §1) `compile_items euclid-book1 --dry-run` ran two hours without finishing: overlapping sorts sent every count to `countByEnumeration`, up to 200,000 groups per call at every step. Note 69 §4 rule 4 needs m exact (legal groups times responses), and note 56 §1 needs a construction that refuses what it cannot build rather than one that runs unbounded or bounds. Under a free reading, legality depends only on each position's sorts, so the legal groups are a regular language over the carriers and counting its words is exact and polynomial; under caps it depends on carrier identities, where no count is written, so the compiler refuses. Gate B could not reproduce a subject whose `bindings.count` cannot take counts by sort; the list form lets it.

**Governs:** interfaces stage; item compiler; gates stage gate B

## 2026-12-01. Acts accepted and groups counted share the reach (review 7)

**Who:** Claude (item-compiler builder), from tool review 7

**What.** Three fixes from tool review 7 of item-compiler (docs/reviews/tools/item-compiler-and-gates-review-7.md). R7-1: `legalOrdered` takes the display's carriers' sorts and refuses a repeating `*` run longer than the reading's reach, the bound `countOrdered`, `countFree` and grade 4's `bindings.count` put on it, so the session accepts exactly the groups it counts; the compiler's trace-step check and act acceptance and `check_bindings.ts` pass the display. R7-2: a free reading is counted by `countFree` on every display, not only where a carrier is in two sorts. R7-3: a ports type's site count is at least 1, as m is.

**Why.** Note 69 §4 rule 4 makes m the legal groups times the responses, and rule 1 makes the item take an act on every legal group. These are the same set only if acceptance and counting share one reading. Review 7 found that the session accepted more groups than the count in 223 of 428 random star cases (R7-1). The reach is the bound note 104's reading states and that bindings.count applies, and bindings.decodes' docstring states it for a `*` run too. Review 7 also found that countOrdered's Bell-number partitions under H* left 2 Book I problems over 60 s each (R7-2). countFree is exact on single-sort displays and agrees with countOrdered there (bindings.test.ts; the review's 2,216 cases). R7-3 keeps the site count consistent with m's guard.

**Governs:** interfaces stage; item compiler; gates stage gate B

## 2026-12-01. Book I's ports pick is ordered, read as TRANSLATE.md §1's every ordered tuple

**Who:** Claude (book1-translate builder, thread: Build teaching interfaces for each skill), on item compiler review 5 (I5-1), at the coordinator's request

**What.** - *Book I's `ports` laws are ordered* (`tools/translate.py` CONVENTIONS laws `option-drop`, `state`, `fact-field`: `pick.order: "ordered"`; `law_grammar` gains `pick.order`). Rule implemented: TRANSLATE.md §1, "Selecting an operand group" (Book I's published instrument convention, §7.18 rule 6): a click appends a carrier "in order, and a carrier may be appended more than once … every ordered tuple of visible carriers of the ports' sorts is a legal binding". The record now says what the convention already said, so the compiler reads the law the renderer draws (item compiler review 5, I5-1; decision 2026-12-01 "A ports law that states no order is refused at compile (review 5)").
- *The published reading* (`tools/translate.py` PORTS_LAW = "H*"; new `tools/bindings.py` LAWS, mixed, decodes). In note 104 §1's terms TRANSLATE.md §1 is no cap on a carrier's uses at single-input ports, no bound on how many carriers repeat, repeats allowed in `*` and bounded runs, and a `*` run reaching the display's carriers of its sort: the tuple grade 4's bindings.py names "H*". `decodes` is rule 7(a) under it, as grade 4's and as `interfaces/src/engine/bindings.ts` legalOrdered.
- *m is the reading's count* (`tools/bindings.py` count, displays, annotate; `tools/translate.py` legal_bindings). Rules implemented: note 69 §4 rule 4 (m counts the legal groups, here TRANSLATE.md §1's every ordered tuple) over the display the compiler lays (note 56 §4: givens, each component some step reads, earlier products; a supposition's scope from its figure and arguments). A group is a word of carriers some signature parses, counted once however many signatures parse it; a `*` run counts every ordered run up to the display's carriers of its sort (the reading's reach), and inputs past a production's `extras` are the step builder's. Book I's sorts overlap, so the count is over the list of every display carrier's sorts, the form `interfaces/src/engine/bindings.ts` countFree takes (decision 2026-12-01 on countFree), and `annotate` gives gate B that list. Measured against the old legal_bindings: it counted a word two signatures parse twice, a `fact*` port as one group (every visible fact at once, the menu search's monotone shortcut, tools/menus.py), cut a triangle production's ports to its facts though the traces bind its vertices, and read facts off the display rather than its carriers. On the rerun no step type's mode or template changed and the same 5 of 158 families stay refused; minimum evidence rose on 45 types and fell on 19 (largest fall 0.913 to 0.889). Because TRANSLATE.md §1 lets a carrier be appended any number of times, it also says what a mixed signature takes (one carrier at both ports), so count and decodes read one (`fig.area_split`, a cite type, the only one); gate B, whose session code states no reading there, leaves them out. Checked by `tools/test_bindings.py` against an enumeration of every word on the traces' small displays.
- *Residual* (W9). The compiler lays a read component of a product as `String(value)[k]`, where Book I's walk reads `facts_of(value)[k]` (34 reads in 19 problems): the compiler's display differs from this count there until the kit or compiler names a subject's components (reported to its builder). `check_bindings.ts` cannot yet serialize Book I's refinements (a frozenset in its port table); with that one change it agrees on 57 contexts and 643 groups. The size bound of a `*` run is note 104's open question for every subject.

**Why.** The compiler now refuses a ports law that states no order, and before that it read Book I's laws as sets, against Book I's own published convention: 4 Book I problems whose steps bind one point twice were refused. Stating the order and its reading in the record makes the compiled pick follow the convention the player is shown.

**Governs:** content/euclid-book1/procedure/tools/translate.py CONVENTIONS laws, PORTS_LAW; content/euclid-book1/procedure/tools/bindings.py

## 2026-12-01. Component reads follow check.py; gate B reads Book I (note 56 §3)

**Who:** Claude (item-compiler builder), from Book I's translate builder's report

**What.** The item compiler reads a component input `…#k` with one function, `componentOf`, which reads it the way procedure/check.py does: an element of a list, or the k-th fact of a construction's result (an object carrying `facts`), and nothing for any other value. It no longer reads the k-th character of a number or a string, at any of the five places it read a component. Gate B's check_bindings.ts serializes frozenset refinements (default=sorted, as compile_items does). It passes the display to a subject's `bindings.decodes` when that function takes `display=`, so the reach bound is reproduced. compile_items' refusal summary reads a problem id that is followed by `/` or a space.

**Why.** Book I's translate builder reported that compile.ts read a product's component as String(value)[k]. That gives Book I's 34 `step:sN#k` reads in 19 problems the wrong value and sort on the display. procedure/check.py is the reader every stored trace passes, and it defines `#k` as a list element or a fact of a result carrying facts, with no character reading (§7.16 rule 9: reading a cell on display). On grade 4, all 3,803 `#k` reads are of lists, so nothing there changes. Gate B could not run on Book I: the port table's frozensets could not be serialized, and Book I's decodes needs the display for the reach that legalOrdered applies (decision "Acts accepted and groups counted share the reach (review 7)"). With both fixes, Book I agrees on 57 contexts and 643 groups, and grade 4 still agrees on 5,329 and 15,152. The summary missed Book I's "problem/method step" refusal form (I5-3 follow-up).

**Governs:** interfaces stage; item compiler; gates stage gate B

## 2026-12-01. No byte-for-byte checks

**Who:** Claude, on the merits (note 115 §2); the waste was pointed out by the project lead on 2026-12-01, and the decision rests on the argument below, not on who pointed it out

**What.** No check in this repository compares bytes for identity.

This covers any check whose verdict is "these bytes equal those bytes", directly or through a digest of the bytes:
- a file's or an output's content hash stored and compared later (the ledger's input and output hashes, a unit trace's file hashes, the kernel blessing's file hashes, a review or tool review bound to hashes, a frozen ask's render hash, the status block's hash);
- a rebuild compared byte for byte with what is stored (`verify.py --full`, `pipeline.py` reproduce);
- tests that assert two files or records are byte-identical.

Whether something is stale, and whether a stored result may be reused, is decided by what affects results, not by byte identity. What replaces each check is worked out per check (note 115), and each check is removed or replaced by the workflow-correction procedure. Until a check is replaced, it stays only as far as removing it would leave a stage with no rule at all. No new byte-for-byte check is added from today.

A digest used as a key for data (for example `certify.py`'s instance digest, which deduplicates instances) is not a check and is not covered.

**Why.** A byte-identity check answers the wrong question. What a check here has to decide is whether something that affects a result changed since the result was made, and byte identity stands in for that badly: it reports a change for a comment, a reformatted JSON file, a fresh clone or a reinstalled library that affects nothing, so it forces recomputation and re-review for nothing (the five-hour recheck of grade 4 rested on it, and note 114 hashed about 107 files for every unit at every check); and where the question is instead "is what is stored exactly what the tool would write", it guards against hand edits that the edit guard and rule 13 already refuse where they are made, so it buys no protection that matters. The information it reaches for is already kept, for free: git records which tracked files changed since any commit, and survives a clone. So staleness and reuse are decided by git's record of what changed and by the form that affects results (a syntax tree, a parsed value), and nothing is hashed to be compared later (note 115 §2). The same standard holds beyond this case: a check whose cost is real and whose verdict decides nothing that matters is waste, and finding and removing such waste is part of the work, without waiting for anyone to point it out.

**Governs:** every check in the repository: procedure/, interfaces/, game/, tests

## 2026-12-02. A count past the largest double is held at it (review 8)

**Who:** Claude, replacing the 2026-12-01 refusal from tool review 8.

**What.** Where a ports type's count of legal groups, its m (that count times the type's responses) or the item's commit sites pass the largest double, the item compiler holds the value at `Number.MAX_VALUE` (`compile.ts` `big`) instead of refusing the item.

**Why.** Tool review 8's finding R8-1: countFree returns Infinity past about 1.8e308, and Infinity silently turned presentation's 1 − a/m into 1. Refusing the item kept Infinity out, but it also refused valid stored problems, such as four `estimate_total` problems and MCAS-2024-40, whose displays only have very many legal groups. The count is at least the largest double, so holding it there gives a lower bound on m. Then a/m is an upper bound on the guess rate and 1 − a/m a lower bound on the evidence, the conservative direction for every gate, and no Infinity reaches them.

**Governs:** interfaces stage; item compiler

## 2026-12-01: Process has to earn its place

- **Decided by:** the project lead (thread "Strip unjustified bureaucracy from the workflow", 2026-12-01); argued
  on its merits below.
- **What:** Every piece of process (a review requirement, a gate, a hook, a certificate, a ledger, a
  licence, a form a document must take) must show, before it is added and while it stays, the concrete
  failure it prevents, with evidence, a proof or at least a sound argument, and that the failure costs
  more than the process does. Process that cannot is presumed harmful and removed. No automated run
  should take more than about 15 minutes; a longer one means the procedure is wrong, not that it needs
  resuming machinery.
- **Why:** Process has costs that are easy to see after the fact and hard to see when adding it: each
  check slows every change it touches, and checks compound. The record shows it. Before this entry the
  repo held 723 review files (note 105 alone had 63, note 106 had 58 over 15 rounds, note 114 had 52);
  the push gate ran about 9 minutes of tests and the verifier on every code push and retried when main
  moved; of the last 50 commits on main, 8 touched content, game or interface source, and most of those
  were answers to reviews or licensing. The project lead: before, "the quality of the output was bad, but there
  was still output being made. Now, I'm waiting days on end for nothing to happen, which is worse than
  poor quality outputs." UNDERSTANDING.md §6 already said to make the right thing easy and cut checks
  that only make the wrong thing hard.
- **Removed:** the commit, merge and push gates (`procedure/githooks`, `procedure/hooks/git_gate.py`)
  and `procedure/push.py`; the edit guard (`protect.py` is a no-op left for old settings); the kernel
  list and licensing (`procedure/kernel.json`, Licenses lines, `Licensed-by:`); the verifier
  (`procedure/verify.py`); ledgers, staleness and unit reuse (`ledger.json`, `procedure/resume.py`,
  notes 93, 114, 115); tool ownership and tool reviews (`procedure/owners.json`,
  `procedure/tool-reviews.json`, `docs/reviews/tools`); mandatory two-reader theory review rounds and
  their records (`docs/reviews/theory`, notes 96, 97, 103, 107, 113); the research-ask construction
  A1–A9, `procedure/ask.py`, `procedure/check_ask.py`, ask readings and freezing (notes 105, 109, 111);
  `procedure/decide.py`; the coverage list; `docs/status.md`, `docs/workflow-correction.md` and the two
  audits; the DAG builder's C12 refusal to drop ids a saved town used (rule 15 already erases towns);
  grade 4's certify and rank stages (whole-support certificates; note 106 withdrawn), replaced by P §7.18
  rule 12 as amended: Θ is the small pool the game poses, enumerated in full; the game's stage-inputs
  closure test.
- **Kept, each for its stated reason:** see CLAUDE.md "What stays and why".
- **Supersedes:** every earlier entry, wherever it is, that requires something listed under Removed:
  among them 2026-11-26 "Research asks are constructed, not checked", "Tools are the only write path"
  (its guard, ledger and kernel parts), "Change the workflow by its own procedure", 2026-11-30 "Two
  independent reviewers read each review round of a theory note", "Reviews run until clean", "The push
  gate runs the test suites; there is no CI", "Any thread may change a tool", and 2026-12-01 "No
  byte-for-byte checks" (its aim stands, as part of this entry). Where an older entry conflicts with this
  one, this one holds.

## 2026-12-01: The town is a folder per subject, with a folder per building

**Who:** Claude (thread "Check the town is fully data-driven"), on the project lead's questions of 2026-12-01 17:43, 17:52 and 17:55 UTC

**What.** A subject's town is the folder `game/content/<subject>/town/`, laid out in `game/TOWN.md`: `layout.json` (where the hall, the wonder and each plot stand, by node id, and the growth scale), `monuments.json`, and per building `buildings/<node id>/building.json` (its own upgrades: id, icon, name, in level order; every building has the same number, ℓ_max, which the coin-schedule stage reads from these files and which the game and the stage refuse to see differ, note 88 §4b), `buildings/<node id>/building.svg` and `buildings/<node id>/<upgrade id>.svg` (each upgrade's art drawn over the building in the building's own frame), and optional `scenery/*.svg` and `monuments/<id>.svg`. Every drawing the town makes is an SVG file; none is in code and none is text inside JSON. What a town leaves out comes from `game/content/town-defaults/`; a building with no art gets a placeholder house tinted by its topic, a node with no place the stopgap spiral (game/README.md choice 1). An art file the town would not draw is refused with its path. The single `game/content/<subject>/town.json` and the shape/hue looks are gone.

**Why.** The project lead asked whether every part of the town is data-driven: the buildings' art, the layout, what buildings stand on, the upgrades and how they change the art. Measured at aa08d222: layout, buildings and upgrade definitions were data, but every drawing was SVG in `game/src/ui/Town.tsx`, a look was only a shape index and a hue, and upgrades never changed a building's art. A first fix moved the art into the single town file as SVG strings; the project lead pointed out (17:52, 17:55) that this was not thought through: every building and every upgrade is meant to have its own art, and a thread should be able to design one building without opening a giant file of art written as text. So the unit of the files is the building: its art and its upgrades' art live in its own folder, named by its DAG node (the tether), as real SVG files; layout and monuments are each one small file because each is changed for its own reason.


## 2026-12-01. Lessons are priced at a careful correct run, not the worst case

**Who.** Claude, on the coordinator's request to make grade 4's pacing work (the project lead: process must earn its place).

**What.** `procedure/durations.py` plans a node's lesson and review at the typical run: a careful learner (every feature at its slow cost a+, speed σ+) who takes the shortest correct path, with no refusals and no undo. Lesson τ is the walk, the practice item and two scored items. H adds the walk, and a review is a scored item plus its walk. Note 44's worst-case bounds stay in each item's row, but the game no longer plans by them. A mode whose undo bound the item does not publish is priced with no undo.

**Why.** Priced at note 44's worst case, a one-step grade 4 lesson came to 10.5 minutes and the longest to 755 minutes. 84 of 270 lessons exceeded the game's 15-minute budget, so the planner could plan none of them. At the careful correct run, lessons take 3.3 to 136 minutes, with a median of 4.1.


## 2026-12-01. No cap on the lessons a player takes

**Who.** The project lead ("a student can take as many lessons as they want"; and
2026-11-25: "why would we want to limit the number of things the player
sees?"). Written down by Claude.

**What.** The game offers every ready lesson (every unbuilt node whose
prerequisites are learned) at all times, however many lessons the day's
plan holds, how many the player has taken, or how long the lesson is
(`game/src/core/game.ts` `lessonChoices`). The planner's day plan is a
recommendation: its scores only order the offer, best first. The price and
the harvest cap still decide what the player can pay for. When the day's
research is done the game replans with more time (`studyMore`, now called
by the screen, as decision 2026-11-24 "No daily goal" already said: "If the
player keeps going, it replans with the extra time"); each extra round
holds at least the longest single task, so no lesson or research is too
long to ever be offered. A
lesson failed today waits for a later day (amended the same day by "A
lesson ends at its third wrong answer, from Math Academy's question
window").

**Why.** No source supports a cap. The chain that produced one: the
scheduler research (note 01, `sim/mastery_sim.py`) models a learner with a
daily time budget B, a modelling device for choosing which tasks to do in
a given time. The prototype (2026-11-25) turned the plan's lesson count
into slots the player could not exceed; note 11 (2026-11-24) recorded the
simulator's 15-minute pace as λ₊ = 1 lesson a day; the "more" bubble that
let the player keep going was removed the same day for being a contextual
mechanic (the project lead asked for a plain fast-forward instead, not for a limit),
which left no way to study past the plan; note 47 then sized the menu at
one more than the planned lessons; note 90 made λ₊ a refusal. No message
of the project lead's asks for any of it, and no observed failure motivated it.



## 2026-12-01: A lesson ends at its third wrong answer, from Math Academy's question window

**Who.** The project lead (2026-12-01 19:02: "it actually does make sense to end a
lesson after a certain amount of tries. Forcing the player to wait for
another lesson ... we can copy what Math Academy does ... a bad idea to
give a player infinite retries, allowing them to build up maximum
frustration"). The number derived by Claude (thread "Derive the underived
game constants").

**What.** No move is refused ("Items are playgrounds, not replays of one
stored method"), so a try is a wrong submitted answer (end state). An
answer is a fresh problem answered once, as Math Academy counts it
(decision 2026-12-02 "A lesson's practice tries are fresh problems (note
127)"). A lesson's practice fails at its third wrong answer, and a
lesson failed today is not offered again until a later day
(`lessonChoices`); every other ready lesson stays on offer. Undo stays
free in every mode. The three is computed, not typed:
`LESSON_WRONG_ANSWERS = MA_KP_QUESTIONS − LESSON_AGREEING_SCORED`
(`game/tools/constants.py` `lesson_wrong_answers`), read by
`game/src/ui/Card.tsx`.

**Why.** Design A6 names Math Academy as the model. Math Academy publishes
its window: "If a student is unable to demonstrate mastery of a KP within
2-5 questions, then they “fail” the lesson" (*The Math Academy Way* FAQ,
justinmath.com/the-math-academy-way-faq/, read 2026-12-01). A knowledge
point there is a worked example and then practice questions on one type
of problem, which is this game's lesson: the guided walk, one practice
item with feedback, then the scored items of note 42 Q2 (one skill per
lesson, design A4). Copying the window means a lesson fails as soon as it
can no longer show mastery within MA_KP_QUESTIONS = 5 answers. After w
wrong answers on the practice item, the earliest pass is those w, one
right answer, then a = 2 agreeing scored items: w + 1 + a answers. That
fits within 5 while w ≤ 2, so the practice item ends at the third wrong
answer. The scored items keep note 42's certified rule (a third only if
the first two disagree), so one path, two wrong practice answers and then
a split, reaches a sixth answer; note 42's error certificate governs that
tie, since cutting it would raise the false-fail rate on that path from
about 0.03 to about 0.19 (at the declared channel error 0.10).

Math Academy's own account also gives the wait: a failed lesson is halted
and the student moves on to unrelated lessons before re-attempting it,
because consolidation makes the second attempt pass about 80% of the time
and continued hammering "typically results in lots of frustration"; if a
student fails twice at the same knowledge point the system assigns
remedial reviews on that point's key prerequisites. Note 42 Q3 says the
same about the stop ("A fail stops the lesson and reschedules it"), and
its remediation is decided by the planner's objective (decision
2026-12-01 "Prerequisite remediation is decided by the planner's objective
(note 42 Q3)").



## 2026-12-01: The planner's seed counts the town's days

**Who.** Claude (thread "Fix coin pacing for short lessons").

**What.** The game gives the planner its state in the town's own days: time counts from the lattice day the town was founded (`GameState.founded`), with every unit's last practice shifted by the same amount (`game.ts` townState). The rollout seed (daySeed) and the rotation phase (course-schedule.ts phaseOf) therefore read the town's day, not the calendar day. The reference-path run (note 90 Rule R) plays one start (Q = 1).

**Why.** Memory depends only on t − last, so the shift changes no recall and no plan's content; it changes only what the seed and the rotation phase see. Neither has any meaning tied to the date: the seed drives Monte Carlo rollouts, and the rotation only needs a consistent phase. Reading the calendar made two players with identical histories get different plans because they started on different days, and made Rule R's envelope run every start day modulo daySeed's period (100) and every rotation period met. On grade 4 one start takes about six minutes, so the stage would take hours, against decision 2026-12-01 "Process has to earn its place" (no automated run over about 15 minutes). Reading the town's days removes the difference at its source: every start with the same history is the same member, and the envelope over them is that member, exactly.


## 2026-12-01. Lessons and reviews are graded by time against par

**Who.** The project lead (2026-11-24: "tracking wasted or unproductive moves + time spent against mastery"; 2026-12-01: speed against a par summed over the intended solution's steps should map onto analogs of easy, medium and hard ratings, and undo takes no time back). The bands were worked out by Claude.

**What.** In a passed scored item, each skill gets a grade from its own time (note 25 C7a's exclusive time; the project lead 2026-11-24, "we can detect which skill the player is slow on"). Each kept commit owns the wall time since the commit before it was kept: the session's onset to its release, which includes refused tries and undos. The first commit also owns the time spent reading the prompt. An undo takes nothing back: the undone commit keeps its time, while par counts only the commits that stand, so needing an undo shows up as time. A unit's par is the sum over its standing commits of one commit of its step, priced at the fast end and the slow end of the subject's Keystroke-Level Model box (durations.json). The first commit's unit also gets the prompt's lines. `procedure/durations.py` `item_par` writes these into the DAG as `items[id].par` (`commit`, `read`, and the whole item's `fast` and `careful`). Par is the fast end: the steps' own time. A time within the box, up to its slow end, is FSRS's Easy. Up to r² times par, where r = slow end / fast end, it is Good. Past that it is Hard (`game/src/core/pace.ts`; bands revised the same day, see Why). A lesson's passed scored items are summed unit by unit. A failed item has no pace, and its right commits are Good, as is a unit with no commit. Every success the item observes takes its grade in the FSRS-4.5 transition: the stability increment is multiplied by w15 = 0.2272 on Hard and w16 = 2.8755 on Easy (`FSRS_HARD_PENALTY`, `FSRS_EASY_BONUS`). A passed lesson's new unit starts at w1, w2 or w3 (1.40, 3.71 or 13.82 days) for Hard, Good or Easy. Difficulty stays fixed at 5. The planner still simulates every future success as Good.

**Why.** It had been asked for twice and never built. Timing was logged (note 25 C7 wants it read), but `blame.ts` read only correctness, and the memory model took only Good successes. The project lead's spec says that within a small multiple of par, or better, is easy, with medium and hard bands past that. The bands need no new constant.

- **Par.** The Keystroke-Level Model box's fast end (Card, Moran and Newell; Kieras 1993) is each step's own time with one quick mental operator. A drag is M + P + B + P + B ≥ 2.4 s, so the project lead's 0.5 s a step is below what a drag can take, and par comes from the box instead.
- **The small multiple.** It is the box's own spread, r = slow end / fast end: about 1.9 for a drag, more where a prompt is read. Anywhere inside the box the step was executed as a skilled user executes it, with no effort beyond one routine mental step per move. That is the easy recall the project lead describes. The box's slow end is also the careful run the game plans lessons by (decision 2026-12-01 "Lessons are priced at a careful correct run, not the worst case"), so a lesson done at its planned length is Easy at its edge.
- **The next bands.** Past the box the time is extra effort. Note 25 C7a models log time as the response, so a band is an interval of log(time/par), and the only unit the project lead's spec supplies on that axis is the small multiple, log r. His "a scale for medium and hard past that" is then a scale in that unit: medium is the next step, up to r² times par, and Hard is everything past it. Any other edge would need a constant his words do not give.
- **First version.** A first version on the same day made Easy only at or under the fast end. That left Easy out of reach for anyone slower than an expert, which is not the project lead's spec, so it was revised.

**Open.** These are recorded in `docs/research-candidates.md` §4. FSRS's weights were fitted where Good is the usual success and Easy is rare. Here a careful player gets Easy, and its 2.9× bonus may grow stability faster than the model predicts. This is the first thing to measure in a playtest. Time is attributed to the unit that commits next. Note 25 C7a's leakage weights (time spent planning another unit) and its speed intercept per player are not modelled. Units inside a compact call share its time, though no item has one. Time away from the screen counts as time. The box's speed σ = [1, 1] is unsourced for children. FSRS's Hard and Easy weights were fitted to self-reported Anki grades, not to timed grades.


## 2026-12-01: A correction resumes where the attempt went wrong (note 25 C5)

**Who.** The project lead (2026-11-24 23:16: the guide is used "as explanations for the correct solutions of failed problems", focused "specifically on those salient steps"); the rule is decision 2026-11-24 "Rules for composed skill tests (theory/25)", Corrections. Built by Claude (thread "Build missing mastery mechanics").

**What.** "Show me how" after a missed scored item no longer replays the problem from its first step. `interfaces/src/engine/correction.ts` reads the attempt's kept commits (undo withdraws one) and keeps, in the attempt's order, each sound commit that is enabled on the state restored so far and matches a script step not yet matched; an unsound commit and everything that consumes its product are left out. The kept set is an ideal of the attempt compatible with the item's script up to reordering independent moves (C5a). The guide session (`Session`'s `resume`) restores those commits as the starting state (they are the player's own; the guide plays nothing) and directs the remaining script steps in script order. The restoration is checked by running the rest to a passing grade; if a reordering does not survive the moves' labels, the prefix is shortened from its end, and the empty prefix is the whole script. Explanations (C5c): every remaining step whose unit or compact hole the attempt observed wrong is directed; every other step keeps the graph's default marking. Each item has one stored script per seed, so C5b's choice of reference is trivial.

**Why.** The decision adopted C5 as a build rule on 2026-11-24 and it was never built: `Card.tsx` started the guide from step 1 and `annotate.ts` marked steps by the graph only.

**Open.** C5c's optional steps use the default marking, not the closed-form rule D < A + (1 − p)F, which needs declared explanation lengths no content supplies.

## 2026-12-01: Prerequisite remediation is decided by the planner's objective (note 42 Q3)

**Who.** Note 42 Q3 ("Remediate a prerequisite first if its own call-tree evidence makes that intervention preferable to retrying the new unit under the declared scheduling loss"); listed as not built in the first version of 2026-12-01 "A lesson ends at its third wrong answer, from Math Academy's question window". Built by Claude (thread "Build missing mastery mechanics").

**What.** A failed lesson records the earlier units its evidence observed failing (`Event.failed`). Each day, for a ready lesson whose last attempt failed with such units, and while no unit of them has been practised since, the game scores two first days with the planner's own evaluator at today's budget (`planner.ts` `scoreFirstDays`: today's planned actions plus the retry, or plus research on the built nodes that own the failed units). If the remediation scores strictly higher, the lesson is held for the day and that research joins the day's reviews (`DayPlan.remediate`, `remediation` in `game.ts`). Otherwise the lesson is offered as usual.

**Result.** On the planner's model a lesson attempt also practises every earlier unit of its node (`applyDay`; the game's blame does the same), so a retry that fits the day does everything the remediation does and may also teach the new unit. In the stub towns tested (prerequisite stability 0.05 to 30 days, retry 1 to 12 days after the failure) the retry always scores higher, and nothing is held. Math Academy's fixed rule (remedial reviews after a second failure) is not adopted: it is the comparison baseline (decision 2026-11-24 "The scheduler is derived"), and under the declared loss it would cost the player a day's chance at the lesson for no model gain.

**Open.** If a lesson model is adopted in which a failed attempt does not practise its prerequisites, or a retry that does not fit the day is compared, the same code decides with it.

## 2026-12-01: Monuments are bought with coins and their puzzles pay on the hypervolume

**Who.** Claude (thread "Build monument buying and puzzle slot"), at the coordinator's request after an audit found the project lead's 2026-11-26/27 monument and puzzle design unbuilt; the project lead asked for the puzzles themselves to come after the skill graph.

**What.** The game now builds what the governing texts already settle; nothing here is a new rule.

- **The puzzle contract** (`interfaces/src/engine/puzzle.ts`): a puzzle declares its move kinds (from the subject's catalog), givens, a solved test, its metrics (each with the worst value counted and the ideal), the scores of its curated solutions and its ε. A subject's puzzles are `interfaces/src/<subject>/puzzles.ts` (`PUZZLES`). The town's `monuments.json` names each monument's one puzzle by id (note 88 §4c), and the units its moves use, so its opening, are read from the puzzle's own move set (note 76 Prop. 8 condition 1). This closes the gap decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned" left: the set the schedule reads is the set the puzzle plays.
- **The puzzle slot**: the session's new play mode offers the puzzle's moves only, keeps every move and grades none; the game records no memory, inspiration or planner time for it (Prop. 8 condition 2).
- **Score to income** (`game/src/core/puzzles.ts`): the player's non-dominated solutions are kept, their hypervolume in the box from the reference point to the ideal point gives the gap g = 1 − H/H* (note 82 R3), and the bonus is note 85 §1's B_p(g) with B̄_p from the coin schedule and g_best the curated solutions' gap. F = 1 + Σ B_p over the puzzles of the monuments bought (rule B). The project lead's 2026-11-26 message named a convex hull; note 76 Prop. 8 replaced it with the hypervolume, because a hull pays nothing for a non-dominated solution inside it. The project lead accepted the area measure on 2026-12-01 20:02 (entry "Puzzle score shown as a radial chart; the area measure kept").
- **Buying** (`coins.ts`, `src/ui/Monument.tsx`): an open monument is bought once for its Rule M″ price p_j = C_j, which the coin schedule now publishes (`CoinSchedule.monuments`, from the reference run it already priced them on). Buying opens its puzzle. While the schedule prices no monument (no reference path, or a refusal), it is not for sale and the panel says why.
- **Grade 4** has three monuments with placeholder puzzles (`interfaces/src/grade4/puzzles.ts`): a gate item's givens posed as a free workspace with that item's moves, solved by its own grade, scored on moves kept. They are labelled placeholders on screen and in the loader's note, until the real set is chosen (decision 2026-11-30 "A course's puzzles are a maximal feasible set").

**Why.** Decisions 2026-11-26 (second currency, coin levels and puzzle bonuses summed), 2026-11-27 (Rule M″) and 2026-11-30 (monument openings) fixed every rule here; the screen still said "Buying it with coins isn't in this version yet". ε has only the bound 0 < ε ≤ g_best, so it is the puzzle's chosen input, and the question of fixing it by a rule is research candidate 15.


## 2026-12-01: A player who holds a skill skips to the items that count; placement is dominated on grade 4

**Who.** The project lead (2026-11-24 23:18: a player who already has a skill "can quickly go through the instructions by actually just solving it very quickly ... making sure the player isn't stuck on revisions for stuff that they've clearly already mastered"); note 25 C6c and note 43 Q3. Worked out and built by Claude (thread "Build missing mastery mechanics").

**What.** During a lesson's worked example and its practice item the card offers "Skip to the ones that count", which goes straight to the scored items (`Card.tsx`). This is note 25 C6c's "advance the gate" action. The release rule is unchanged: note 42's certificate bounds both conditional errors by 0.028 "uniformly over the ranges, the initial prerequisite states and all allowed teaching outcomes", so the votes certify the same with the teaching skipped. A skip that fails is a failed lesson (no inspiration, back on a later day). A fast pass is graded by its pace (decision 2026-12-01 on speed grading), so the new unit starts at Easy's first stability and its reviews come later, which is the part of the project lead's request about revisions.

The guide's delay stays 0 (decision 2026-11-26), and walkthrough timing is still not read. The commit-before-reveal race of C6a needs a delay on every instructional step, so every novice waits. Turning a fast walkthrough into a decision then needs either a prior on how many players already hold a new unit, which nothing declares, or a conditional error bound. The walkthrough supplies one vote, because repeated commits of one unit in an item are not extra votes (note 42), and one vote at the declared g ≤ 0.10 is worse than the lesson's 0.028. The skip button needs neither: the player has the private information and the gate still certifies.

**Placement (note 43 Q3) is not built, because on grade 4 it costs more than teaching.** The grade 4 DAG has 283 nodes of depth at most 3. Its width is 186, so the minimum chain cover has 186 chains, none longer than 2, and Q = Σ⌈log₂(s_j + 1)⌉ = 283 queries: the chain search probes every node. A placement error per node equal to the lesson's (δ = 0.028), with a whole gate item as the block at note 42's declared channel (q⁻ = g = 0.10, q⁺ = 1 − s = 0.90, h = 0.8), needs m_v = ⌈(2/h²) ln(Q/δ)⌉ = 29 items per query by note 43's rule, or 15 by the exact binomial majority. That is 4,245 to 8,207 whole items, against at most 4 whole items plus the worked example per lesson (about 1,132 for the course) even for a player who knows everything. Placement per node at the lesson's own error, without the familywise budget, is the lesson's two or three scored items, and that is exactly the skip above. Placement becomes worth building for a subject whose DAG has long chains, where binary search labels many nodes per query. *(2026-12-01: the project lead put placement out of scope for this version; it is on [the long-term wish list](wish-list.md).)*

## 2026-12-01: The LP rounding candidate is in the game's planner

**Who.** Decision 2026-11-24 "The scheduler is derived" ("LP rounding (08) stays in as one of its candidate plans"); the game's port had left it out for lack of an LP solver. Built by Claude (thread "Build missing mastery mechanics").

**What.** `planDay` scores an eighth candidate, `lp`, the simulator's `policy_lp`. It is theory/08's band-limited LP over the learned nodes' review rates, randomized pairwise rounding at constant cost with the fair coin, then lessons by the Math Academy-style rule. The LP is solved exactly by a bounded-variable simplex (`game/src/core/lp.ts`). Each unit's term Σ_h c_{u,h} min(1, hY_u) is concave and piecewise linear, so it is carried by one bounded variable per piece under one row. That gives the simulator's optimum (tested against its own formulation) with one row per unit, and solves a grade 4 state with every unit learned in about 60 ms. LP_GROUPS and LP_TOLERANCE are sourced from the simulator.

**Measured.** Grade 4 is in the regime where candidates are used as they are, at every budget from 15 to 60 minutes (`courseSchedule` is "outside"). The simulator, 120 days and 6 learners, rollout planner with and without the LP candidate, average daily score: toy graph default 19.68 ± 0.07 vs 19.30 ± 0.06, slow 18.98 vs 18.06, weak implicit 18.58 vs 17.91. On the 200-topic graph: default 65.6 ± 0.9 vs 67.2 ± 1.1, slow 54.6 ± 0.9 vs 55.7 ± 0.8. It is better on the toy graph and within noise on the large one, so the 2026-11-24 decision stands.

## 2026-12-01: Collapse/expand and the multi-skill review pool are not separate mechanisms

**Who.** Claude (thread "Build missing mastery mechanics"), checking two items an audit listed as never built.

**What and why.** *Note 25 C2 (choosing compact or expanded form per item).* The choice exists only where a commit has compact holes. No compiled item has one: `interfaces/src/engine/compile.ts` emits no `holes`, and no kit declares them. With nothing to collapse, there is no form to choose, and the expanded form is the only one. C2 applies when a kit first declares a compact call.

*Problems with extra prerequisites join a skill's review pool once those are learned (the project lead 2026-11-24 19:55).* Under procedure P a problem that needs more units than a node is a gate problem of a node that contains it (edges are containment, decision 2026-11-25). That node can be built, and reviewed, only once its prerequisites are learned. Its review practises every unit it contains (`applyDay`, `practise`), and the planner covers due units by whichever learned node reviews them per minute best (`maReviews`). So the multi-skill problem enters the skill's review once its prerequisites are met, through the containing node. A node's own review item is posed on a fresh stored instance each time (`Item.at`).

## 2026-12-01: Per-unit outcomes are note 25 C7b's update on items without compact holes

**Who.** Claude (thread "Build missing mastery mechanics"), on the audit item "note 25's joint per-skill update replacing the blame.ts stand-in" and decision 2026-11-24 "Rules for composed skill tests (theory/25)" ("joint (not independent) per-unit updates").

**What.** C7b: "An exact observed retrieval is a point mass"; joint, correlated beliefs arise only from an ambiguous compact failure. In every compiled item each commit has one owning unit and no compact holes (`compile.ts` emits none). So the joint posterior of a scored attempt is the point mass on its commits' observed outcomes, which is what `blame.ts` computes. Blame follows the end state ("Items are playgrounds, not replays of one stored method", rule 5): an abandoned or undone wrong act docks nothing. Pace grades on passed items are unchanged.

**Open.** A kit that declares compact holes needs the joint belief carried through the scheduler. Advancing independent per-unit states from soft outcomes is exactly what C7b forbids. Its other departures (a lesson's items merged into one update, a second practice on the same day dropped) are research candidate 4.

## 2026-12-01: Puzzle score shown as a radial chart; the area measure kept

**Who.** The project lead, 2026-12-01 20:02 UTC (project chat), on the area-versus-convex-hull question; recorded by Claude (thread "Build monument buying and puzzle slot").

**What.** A puzzle's income keeps note 76 Prop. 8's measure, the hypervolume (area, in two metrics) of the region the player's solutions dominate, in place of the convex hull the project lead first named (verbatim 915). The puzzle panel shows it as a radial chart: one axis per metric, each solution's scaled scores as a polygon. The bonus is computed from the dominated region, not from the polygons' drawn area, because a polygon's area depends on the order of the axes.

**Why.** The project lead: "I'm actually perfectly fine with that. That's intuitive and fairly easily viewable, and you can indicate that pretty easily to the player." Note 76 Prop. 8: the hull pays nothing for a non-dominated solution inside it; the dominated region is strictly monotone.

**Governs:** game/src/core/puzzles.ts; game/src/ui/Monument.tsx

## 2026-12-01: Items are playgrounds, not replays of one stored method

**Who.** The project lead, 2026-12-01 20:13 UTC (project chat): "It was never supposed to be the case that every lesson or skill only has one solution. In the sense that you have to replay exactly a particular set of steps, and if you don't replay those steps, it's wrong. ... you want a general playground, which is restricted in such a way that you're pushed to do the right thing. You're not supposed to have a bunch of guardrails there. ... the students should 100% be able to shoot themselves in the foot, which is why we have an undo button ... The student should not be docked for making a wrong step." His words on the subject, all of them, are now in [`docs/vision/interfaces-in-the-project-leads-words.md`](vision/interfaces-in-the-project-leads-words.md), which governs every interface, item, lesson, test, guide and puzzle. Origins traced and the reversal worked out by Claude (thread "Rebuild lessons as free drag playgrounds").

**What.** The game's items, in every mode, and its puzzles are built from one library of skill components (one per unit, decision 2026-11-24 "Interfaces never perform a step that is a skill"). An item offers components and givens and states a goal; the player may apply any offered component to any legal group of visible carriers with any response.

1. **Every act is kept, in every mode.** No mode refuses a move for being wrong. Undo is free.
2. **An act is right when its response is its production's result on the act's actual inputs** (the subject's `productions.py` `run`, or `check` for a decision, run in the game), not when it matches a stored step. Outside the production's bounds it is unscored.
3. **An attempt is judged by its end state.** It passes when the goal holds the problem's answer and that answer's derivation (the acts its value was made by, back to the givens) is all right acts. Any valid derivation passes, stored or not. Acts off the derivation (dead ends, abandoned work) are not judged. There is no cap on kept moves; a longer route costs only time.
4. **Wrong moves are never counted one by one.** Their cost is time, which grades the attempt against par (decision 2026-12-01 "Lessons and reviews are graded by time against par"): all time spent in a unit's component is that unit's time, kept or undone, right or wrong.
5. **Blame follows the end state.** A passed attempt credits each unit with a right act on the answer's derivation, graded by its time. A failed attempt fails each unit whose wrong act stands in the work toward the goal, and each unit every valid derivation needs that the player never applied rightly. A wrong act the player abandoned or undid docks nothing. Right acts elsewhere are observed as successes (note 25 C7b's point mass).
6. **A try is a submitted end state.** A lesson's practice fails at the third wrong submission (not the third wrong move), each submission on a fresh instance (decision 2026-12-02 "A lesson's practice tries are fresh problems (note 127)"), and the lesson waits for a later day, as decision 2026-12-01 "A lesson ends at its third wrong answer, from Math Academy's question window" asks; its per-step count is withdrawn because steps are no longer refused.
7. **The stored worked solution is the intended solution**, one among those an item accepts: the guide the player walks ("Show me how", the first explanation, the correction after a failure), the check that the item is solvable, and the par. It is not the item's definition, and an unstored valid method is accepted, never refused.
8. **The guess rate (G14) is the chance that random play reaches a passing end state**, which under rule 3 needs a valid derivation, so it is bounded by the sum over valid derivations of each one's product of a/m; the shortest derivation dominates.
9. **Containment (P §7.13) is read over every valid derivation the item's components admit**, not over the stored traces alone, since those are the routes the item now accepts.

**Where the replay philosophy came from.** Not from the project lead; each piece was Claude's:

- *Lessons refuse a wrong move.* Brainstorm 07 §1 item 5 and §5's table (2026-11-24, Claude's design), carried into decision 2026-11-24 "Interfaces never perform a step that is a skill" as "Consequences (Claude)": "differing only in feedback after a move". The project lead's rule there was only that no skill step is automated.
- *The interface is the trace.* P §7.16 rules 4, 5 and 11 (2026-11-25, decision "The worked solution comes first"). The project lead's complaint was that the guide read "Write 66." and "does not reflect the reasoning required to solve the problem": a complaint about the guide. The fix made the stored trace also the definition of the item: "every trace step is one player commit" (rule 4), "the interface's admitted routes, replayed, must be the trace's steps" (rule 5), and a route matching no stored trace "fails until its method's trace is written ... or the interface refuses it" (rule 11).
- *An act is right only if it is a stored step.* Note 56 §4 and `compile.ts` ("each trace step is one commit ... with the step's result as the only accepted response"), and note 69 §4 rule 2 as adopted on 2026-12-01 ("An act is right exactly when it equals an enabled step of a method still alive").
- *Wrong moves docked.* Notes 68 and 110 (a bound on refused commits per site), the scored item's cap on kept commits ("a wasted commit fails the item"), and `blame.ts` (a failed attempt fails every unit with a wrong commit, undone or not; a kept right commit the script does not use "was a wasted move" and fails).

Measured on 2026-12-01 (note 116 B1): 322 of grade 4's 389 compiled items have exactly one stored method, so most items accepted exactly one sequence; and no component could run a skill on numbers a puzzle or the player chooses.

**Why the reversal is right on the project's own terms.** Containment edges are "executed on every admitted route" (P §7.13); a route the item refuses is not thereby not a route of the problem, so refusing unstored methods made the DAG depend on which traces were written. Per-skill evidence is better measured by time in each component (the project lead 2026-11-24 23:21) than by matching a script, which counted a correct alternative as a wrong move. And puzzles need components that run a skill on any values (note 116 B1), which a replay cannot do.


**Open.** How a choose or recognize unit is observed when the player's choice shows only in which component they use (research candidate). Per-unit par on a route other than the stored one: today a unit's par prices each of its standing commits (pace.ts), so a dead end left standing adds par as well as time; pricing only the answer's derivation needs the derivation in the session log.

## 2026-12-01: Answers to standing questions are protected

**Who.** The project lead, 2026-12-01 20:18 UTC (thread "Protect answers to the project's questions"): "there's a large set of questions that need firm, permanent, absolute solutions that are supposed to guide this project ... things that come from answers to those questions, those cannot be gotten rid of. They can be replaced, but as long as the question is there, the answer to that question can't be removed. And how are you making sure that that's actually respected?" Built by Claude.

**What.** [`docs/questions.md`](questions.md) is the registry of every governing question (the project lead's, the theory notes', the brainstorms'): each with its current answer, where that answer is written, and anchors on the code or content implementing it. It also has the answers removed (with what replaced them) and the questions withdrawn (only by the project lead). CLAUDE.md states the rule in its opening section. `procedure/answers.py`, run as the pre-commit hook (`procedure/githooks/pre-commit`, set by `procedure/env-setup.sh`), refuses a commit where a current answer's anchor no longer resolves, where an answer cites a wholly superseded decision or withdrawn note, or where, against the last commit, a question leaves without the project lead's withdrawal or an anchor leaves an answer with no replacement named. It reads only text and runs in about 0.15 s.

**Why, under "Process has to earn its place".** (1) The failure happened: on 2026-12-01 the storehouse capacity (note 11 Q1's answer; ae1e3b19), the DAG-pricing, forcing and template-selection rules of P §7.9–§7.18 (b8df15b8), and note 44's day-budget guarantee (d4429801) were removed in one afternoon, each with a local reason and none with a check of the question it answered; the project lead found the first. (2) Fixing the cause directly: the cause is that no thread could see what question a mechanism answers, and the registry is that fix. The hook only makes a thread look at the registry at the moment of removal, which a document alone did not (the answers were all written down in notes 13 and 14 and in P). (3) It would have caught it: ae1e3b19 deleted `export const capacity` from economy.ts, an anchor of Q-PACING, so the commit is refused until a replacement is named. The cost per commit is about 0.15 s, plus one table row when an answer really changes. (4) Trial: removed if its first 20 refusals catch no real removal of an answer; count them in this entry.

**Withdrawn hook reinstated in part.** Decision "Process has to earn its place" removed `procedure/githooks` with the gates it held; this restores the directory with this one hook only.

**Audit of 2026-12-01's removals.** In questions.md under "Answers removed", each with its question, what replaced it and a proposed path. Pending, with no answer in force: Q-PACING and Q-PLAYTIME's leftover surplus (note 117). Replaced by a convention, not a derivation: Q-DURATIONS (careful run; whether a day's plan fits has no answer), Q-DAGCHOICE (least realization), Q-FORCING and Q-ROUTES (bounded search), Q-TEMPLATE (least guessable, then fewest carriers). Replaced and approved by the project lead: Q-LESSONS-PER-DAY, Q-TRIES, Q-UNDO, Q-PLAYGROUND, Q-THETA, Q-ASKS. Nothing was reverted.


## 2026-12-02: When the constraints leave a number free, the knobs go to the project lead as candidate constraints

**Who.** The project lead, 2026-12-02 00:30 UTC: "If the constraints aren't enough, to uniquely determine a number, then you have to characterize (or ask researchers to characterize) the knobs which can be used to add new constraints. I would expect you to run common sense suggestions by me, but so far you've just done guess and check."

**What.** When the goals and research do not determine a value: characterize each free knob (what it is, its admissible values under the existing constraints, what each setting trades off), by Claude or by a self-contained research ask; propose common-sense additional constraints to the project lead to pick from; compute the value from the constraints once he picks. He picks goals, never values (12-01 20:54). Until then the value is listed in design.md Part B. A value is never fixed by guess and check, by simulating a stand-in player, or by Claude's own choice.

**Why.** The reference player (notes 85, 88, 90) and the values computed on it were exactly such a fix, with no goal behind it (the project lead 12-02 00:25). Written into CLAUDE.md (top section, rule 2, "How to settle an open question") and design.md (header, Part B); it replaces the wording that underdetermined values never go to him.

## 2026-12-02: Skill prices grow by one multiplier, scaled from the first lesson to the end harvest

**Who.** The project lead, 2026-12-02 00:49 and 00:56 UTC (no refund; first lesson earns 1; "~a billion inspiration per day" by the end, "what would you harvest the next day" with everything mastered; lessons keep paying for the next skill; "the first lesson to be free, and the first 5 or so reward enough to unlock the next") and 02:04 ("Let's do it B": a lesson's full harvest buys about one next skill). Derivation: design.md Part D item 2, from the 121 answer (Theorem 1, eqs. 7–9) and the 118 answer.

**What.** After n skills bought, the next costs P₁·q^n and a credited minute earns s·q^n·h, h the mean over learned units of ln(1 + S). From the course (N skills, shortest lesson L₋, review minutes r_i) and the memory model (m = ln(1 + S₀), M = ln(1 + S_max)):
- the first lesson earns 1: s·q·m·L₋ = 1;
- the day after everything is mastered (every unit at S_max, reviewed once per S_max) harvests 10⁹: s·q^N·M·Σr_i/S_max = 10⁹, so q^(N−1) = 10⁹·m·L₋/(M·Σr_i/S_max);
- B, one lesson per ripening window always funded (121 answer eq. 8 with J = 1, f = 0): a = s·m·L₋/P₁ = q, so P₁ = 1/q²;
- the starting fund buys the first six skills back to back (the free first and the "first 5 or so"): X = P₁·max((q⁶ − 1)/(q − 1), q + 1), the second term the least fund of eq. 9;
- no share of the price is freed on a first attempt.

Computed by `skillEconomy` in `game/src/core/economy.ts` when the content loads. On grade 4: q ≈ 1.0768, P₁ ≈ 0.86, a starting fund of about 7.3 first prices.

**Supersedes.** The flat price (one mean lesson's minutes × the rate, posted at the day's start), the town-wide rate scale with its town-hall 1, the starting store of 48/25 buildings and the freed share of 2/25 (decision 2026-11-24 "Finishing a construction frees resources for the next", as to its size and existence).

## 2026-12-02: Buying a skill starts its first lesson

- Who: the project lead, 02:42 ("I think it makes sense that buying immediately starts the initial lesson tutorial").
- What: paying for a skill opens its first lesson, and the player buys no other skill until that lesson is taken (passed or failed). A paid skill stays paid: closing its lesson unfinished loses nothing, and every later attempt is free. Failed lessons do not block purchases (their retries are free and do not break the chain theorem, 123–124 answer §5.1).
- Why: the 123–124 answer (§4) shows the chain guarantee does not reach a history that pays for two skills before taking either; eq. I.11 fails on all 513 grade 4 forks for that history under option B. With one paid lesson at a time, every purchase is followed by its lesson, the protocol the 121 answer's Theorem 1 covers, so option B's guarantee holds.
- Code: `game/src/core/game.ts` `unstarted`, `buy`; `game/src/ui/App.tsx` `onBubble`.
- Supersedes: nothing (the purchase protocol was unstated).

## 2026-12-02: A lesson's practice tries are fresh problems (note 127)

- Who: derived by Claude ([note 127](theory/127-practice-tries-are-fresh-problems.md), thread "Compare initial lessons with Math Academy"); built at the coordinator's request.
- What: a lesson's practice is a run of fresh instances of its practice item, each answered once (one Done, as a scored item has). A wrong one is followed by the guide's correction from the player's own attempt (note 25 C5), then a fresh instance. The third wrong instance fails the lesson, which waits for a later day; a right one moves on to note 42's scored items, unchanged. Inside an instance the playground is unchanged (every move kept, undo free).
- Why: decision 2026-12-01 "A lesson ends at its third wrong answer, from Math Academy's question window" copies Math Academy's window, which counts fresh questions, each followed by its solution; the game counted resubmissions of one open instance and could show no correction until the lesson had failed (interfaces §4 asks for one after a wrong problem). Note 42 Q2 allows any teaching before scoring, so its certificate is unchanged. The three is unchanged.
- Code: `game/src/ui/Card.tsx` (`tryDone`, the `fix` stage); `interfaces/src/engine/session.ts` (a lesson item has one submission); `procedure/durations.py` (one practice instance has one Done).
- Supersedes: three wrong submissions of one practice instance (decision 2026-12-01 "Items are playgrounds", rule 6, as to what a try is on).

## 2026-12-02: No problem is posed twice while an unseen one is left

- Who: the project lead, 03:00 ("I don't think a retry should repeat the same problem").
- What: every problem the game poses from an item's family (the worked example, each practice instance, each scored item, each review, on any day, a failed lesson's retry included) is drawn at random from the family's stored problems that the player has not been shown. Once every one has been shown, the one shown longest ago comes back. "Show me how" walks the problem just missed, on purpose. The town keeps, per item, the problems shown, oldest first (`GameState.seen`); items with no stored instances keep a random seed.
- Why: a lesson's item, its gate item and its review item are one item on every grade 4 node, and seeds were drawn at random modulo the family's 1 to 11 problems, so a worked example, a practice problem, a scored item and a later retry could repeat one another.
- Limit: 34 of grade 4's 284 families hold 3 or fewer problems (11 hold only the bank problem), fewer than one worst-case lesson poses (a worked example, three practice problems, three scored items), so in those families a repeat is still forced. Growing those pools is content work (the instances stage).
- Code: `game/src/ui/instances.ts` `pickSeed`; `game/src/core/game.ts` `recordSeen`, `withSeen`; `game/src/ui/Card.tsx` `pose`.

## 2026-12-02: Practice may look back at the worked example

- Who: the project lead, 03:01 ("For the look back, I guess it can be fine. The question is how it would be accessed. I guess there could be a button in the problem-solving interface."); the choice was put to him by note 127 §6.
- What: a practice problem shows a "See the example" button among its controls. It opens the worked example's guide (the same problem as the lesson's walk-through) in place of the practice problem, which stays as the player left it; "Back to my problem" or finishing the walk returns to it. Scored items have no such button: note 42 Q2 scores them unaided.
- Code: `game/src/ui/ItemRunner.tsx` `onLookBack`; `game/src/ui/Card.tsx` (`peek`).

## 2026-12-02: A skill's pool holds the problems it poses to any player who never fails (note 129)

- Who: the project lead, 03:34 ("These happen AFTER the lesson. Do we have enough problems for all the skills?"); derived by Claude (note 129).
- What: each family's posed pool holds POOL_PROBLEMS problems, its bank problem and POOL_PROBLEMS − 1 draws. POOL_PROBLEMS = the longest lesson (1 + LESSON_WRONG_ANSWERS + MAX_SCORED = 7) plus the reviews from S0_HARD to S_MAX on the all-Hard passing path at TARGET (23), so 30, computed by `game/tools/constants.py` `passing_reviews`; `content/grade4/procedure/tools/pool.py` reads it. A player who never fails a review is shown no problem twice on the model's schedule. For every other player, see the entry below "A repeat is harmless where the pool holds the family's draws (note 129 §3)".
- Why: the pool of about ten per skill was never derived from what a skill poses, and reviews draw from the same pool as the lesson.
- Supersedes: about ten stored problems per skill (P §7.3 step 1, §7.18 rule 12; Q-POOL). UNDERSTANDING.md §4's "About 10 problems per skill (11-24)" is the project lead's confirmed text and is left for him to change.


## 2026-12-02: Copying the worked example is held to the guess bound (note 131)

- Who: Claude (thread "Compare initial lessons with Math Academy"), at the coordinator's request to fix G4's copy failures through the governing procedure.
- What: the share of an item's posed problems on which the worked example's answers, copied, are right is held to MAX_GUESS, the bound G14 holds random play to (G4, replacing an unsourced quarter). An item posed as several problems side by side takes the fewest that bring both random play's rate and the copy rate to MAX_GUESS (`interfaces/scripts/compile_items.ts`). The pool draws every seed as a problem not yet in it (`content/grade4/procedure/tools/pool.py`); 89 items' pools had held a problem twice.
- Why: note 42's verdict needs a player without the skill to pass a scored vote with probability at most 0.10; copying the example is a way every player has, and its rate is computed exactly on the pool. Skills whose problems are too few for any group of consecutive pool problems keep failing G4 (note 131 §2).
- Supersedes: G4's "copied > fresh / 4" (no source); pool seeds drawn without regard to the problems already in the pool.

## 2026-12-02: Pools are stored and sized by each problem's recall (note 129 §3)

- Who: the project lead, 13:01 ("What is the objective, well-defined mathematical problem whose solution would tell you the result"), 14:25 ("Why are you generating problems on the fly?"), 14:27 ("repeating a problem is not in and of itself a bad thing ... if the last time a player saw a problem was a month ago, it's highly unlikely that they remember that problem"), 14:28 ("We're literally modeling forgetting curves"); derived by Claude (note 129 §3).
- What: every problem the game poses is a stored problem built ahead and gated; nothing is generated during play. The game's memory model (component FSRS-4.5) is applied to each problem shown, its first stability set by that posing's outcome (Again when its solution was shown). A repeat may cast a scored vote when its recall is at most MAX_GUESS = 0.05, the share of note 42's guess bound held for remembering (note 131 §1). For every player who never fails a review, 23 stored problems keep every repeat under that; POOL_PROBLEMS = 30 holds it. Players who fail reviews are open (design Part D item 6).
- Why: a repeat is harmful only when the player can pass it by recalling the problem, and the game already models recall. The earlier worst case (a player with perfect memory) was the wrong model: it required pools to grow without bound, and growing them during play poses problems no gate has checked.
- Supersedes: "A repeat is harmless where the pool holds the family's draws (note 129 §3)" (pools must grow as used where m > 0.10), and ask 130 (deleted; the memory law it asked for is the game's own model).

## 2026-12-02: A pass credits the units it executed and the node's own unit (note 133)

- Who: derived by Claude (note 133), from note 42's channel, on the project lead's 14:26 question about what random problems cause.
- What: a passed scored problem observes success on the node's own unit and on the units (and compact holes) of its standing right acts, not on every unit of K(node). With no standing commits it credits K(node). Pools need not cover every case for the verdict: the verdict is on the node's own unit, which every problem of the family executes.
- Why: K(node) is read from the gate problem; 1,005 of grade 4's 3,270 composite pool problems skip some component, and a vote's pass probability does not depend on a unit it does not execute, so crediting it raised stability on units the player never used. The composite's own unit was never credited on a passed review, against the planner's model. This is Q-BLAME's answer ("a passed attempt credits each unit on the answer's derivation"), which the code had not followed.
- Supersedes: `blame.ts` crediting every component on a pass.

## 2026-12-02: A scored repeat is posed with other stored problems until recall meets the guess bound (note 129 §3)

- Who: derived by Claude (note 129 §3), on the project lead's 14:27–14:28 messages ("It's only a problem to keep repeating problems because the solution can be memorized", "We're literally modeling forgetting curves") and the coordinator's request to settle players who keep failing.
- What: each problem a player meets has its own memory under the game's model (first stability by that posing's outcome, w₀ when its solution was shown). An unmet problem is posed first; then the least likely recalled. A scored posing whose problem's recall exceeds MAX_GUESS is posed with the next-least-recalled stored problems side by side (`together`) until the product of their recalls is at most MAX_GUESS; a set too large to compile poses its longest leading part. The plan prices each task's group in its minutes on each day, today's and each rollout day's (`withGroups`), so the planner's objective decides whether a retry tomorrow is worth it.
- Why: P §7.18 rule 9's remedy for a scored problem passed without the skill too often, applied to recall; recalling one problem does not recall another, so the group's recall pass rate is the product. Under note 42's channel a group is one item with one channel mode, so it does not raise the error of a player who holds the skill. No rule caps a skill's posings after repeated failure, and none is added.
- Supersedes: posing the problem shown longest ago, alone.

## 2026-12-02: A group posed at play time is compiled without its m (note 129 §3)

- Who: Claude, at the coordinator's request to explain the groups that could not reach the guess bound.
- What: `compileItem` takes `sites: false` for stored problems posed side by side at play time (`Item.group`); it then neither computes the item's m and commit sites nor refuses where they exceed a double.
- Why: 30 of grade 4's 264 families could not compile a group of six, and `closest_left` not two, because rule 4's count of legal groups on the joined display passed the largest double (theory/69 §4 rule 4; decision on tool review R8-1, which refuses rather than carry Infinity into m). m measures an item for the gates and the lesson cap; a play-time group is never measured, and each member's m was computed and gated. With it, every family compiles six members and replays them to a pass. Pool size was not the cause, and the pools need not grow for it.
- Supersedes: posing the longest leading part of a group that compiles.

## 2026-12-02: the project lead's rulings are a standing list read before any work

- Who: the project lead, 16:43 ("Have you actually incorporated the feedback I'm giving in some permanent way?"), 16:45 ("If there's a genuine ambiguity, make sure to ask"), and his rulings of 12-01 to 12-02 quoted in design.md (Skill glossary "There is no topic", A6 "Sources say what content a skill contains, and nothing else", A7 generators, A3 daily play time, the header's "ask him" and "properties are guaranteed by derivation"); written by Claude.
- What: CLAUDE.md opens with "the project lead's rulings (read first)", one line per ruling pointing to the design.md section that quotes him in full. A ruling is recorded in the turn he gives it, as a general rule in the design.md section it governs, with its line in the list, and the code is checked against it. Existing code and content are never evidence of the design. "Topic" is removed from the game (`Node.topic`, the stub DAG's topic fields) and the docs: every DAG node is a skill. Q-SOURCES is added.
- Why: his rulings lived in transcripts and threads kept breaking them: the generator ruling was in P step 1 and design A7, yet grade 4's pools were drawn from generators (12-02). CLAUDE.md is the file every session loads, so the list is where a thread meets the rulings before it works.
- Supersedes: `Node.topic` (the town's placement hash now keys on the skill id); P §7.3 step 6 "Group stages into topics".

## 2026-12-02: Exams are content only

- Who: the project lead, 16:54, on a decision card ("May grade 4 problems still come from state exams, filtered by their standards tags?"), chose "Exams as content only".
- What: exam problems may still be sampled for what a skill contains, but no standard, tag or limit decides which skills exist, which problems are in a subject's domain, or how hard they are (design A6; P.md "Sources are evidence, nothing more"). Note 39 S3 is rewritten under it (next entry).
- Why: his 16:38 ruling ("Sources can inform what content a topic contains. That's it.") left open whether a source's tags may set scope; he settled it.
- Supersedes: see the next entry.

## 2026-12-02: A subject's scope is its goal, sampled whole (note 39 S3)

- Who: derived by Claude from design A6 (the project lead 12-02 16:38, 16:54) and the DAG procedure, at the coordinator's request.
- What: the goal names the target; the instruments built to sample it are taken whole; where an instrument covers more than the target, an item is in D exactly when its stored worked solution uses only the target's content. No tag, standard, reporting category or blueprint decides scope. Note 50 H1 follows (multi-part papers enter by the trace test). For grade 4, the project lead chose to keep the part already built (next entry).
- Why: in a mastery DAG scope is a goal set and its prerequisite closure; P builds the closure from the traces (§7.13), so scope needs only the goal, and goals are the project lead's. The old slice (the simulator's 22 topics, mapped to standards) had no source in his words, and a tag table is a source's organization deciding scope, which A6 forbids.
- Supersedes: S3 "A declared scope filters by the publisher's tags"; H1's tag filter; the "toy-graph slice" wording of the 2026-11-24 prototype scope.

## 2026-12-02: The grade 4 demo keeps the part already built

- Who: the project lead, 16:58, on a decision card ("Should the grade 4 demo cover all of grade 4 math?"), chose "Keep the current part".
- What: grade 4's D is the 360 `items.csv` rows now in scope; the 129 others stay out by his choice of the demo's goal. No content expansion and no further instrument (NAEP) for grade 4.
- Why: his reason, 16:58: "The grade 4 choice comes from me feeling its adequate in size. If this was intended for real release, I would have picked the other option." A release would cover all of grade 4. Scope is the goal (note 39 S3), and the goal is his; the part was first picked by standards tags, which A6 forbids, so it needed his word as a goal to stand.
- Supersedes: the reading "grade 4 mathematics, whole" in the previous entry.

## 2026-12-02: An item is in a subject's domain when the subject alone solves it

- Who: the project lead, 18:24 UTC, on a decision card ("Which later-book exam problems count as Book I problems?"), chose "Any solvable with Book I alone" over the recommended "Only those in Book I's own terms". Context: his 17:04 message that Euclid Book I must be ready for release with no skill missing (design A11).
- What: note 134 C4 and design A6: an item of a wider instrument is in D when it has a worked solution using only the target's definitions, postulates, axioms and propositions, plus the definition of any notion its statement uses; a property of such a notion is proved inside the solution from the target. An item is out only when no such solution exists. For Book I, notions of Books II–IV (the rectangle contained, touching, segments and arcs, inscribed and circumscribed figures, loci found by Book I conditions) no longer put an item out; every screen verdict that rested on them is redone. Each such definition a solution applies is a production of Π (note 134 §3 step 0).
- Why: the choice of which problems a master of the subject must solve is his goal; he set it.
- Supersedes: note 134 C4's "a notion that another part of the same text defines is not the target's", and the list of Book II–IV notions in `content/euclid-book1/DOMAIN.md` "The trace test".

## 2026-12-02. Outside standards are not incorporated

**Who.** Claude, after the project lead asked on 12-02 why grade 4 used outside standards and why the past decisions on generators were ignored.

**What.** No outside standard or source statistic is used. Note 132 is deleted and its question withdrawn; the per-parameter draws of P §7.18 rule 12 and their coverage checks are removed; gate G16 checks that every stored problem has a success. What a pool holds is decided by "2026-12-03: No stored problem is made by a program" below; the farthest-first pick over a generator's candidates that this entry first adopted was itself a generator and is gone.

**Why.** The project lead 12-02 16:38, replying to a report that a thread had used the published grade 4 standards: "Don't incorporate outside standards." On 12-03 he added that what problems a skill has is part of the skill's own definition, and that no rule may rely on or dictate the structure of skills (design A6).

## 2026-12-02. Stored problems are shown solvable by their own worked solutions

**Who.** Claude (grade 4 thread), on the coordinator's 18:50 brief (fix the interfaces rather than drop the problems they could not pose; resolve the search-limit failures).

**What.** Gate G16 shows each stored problem has a success by a witness: its own worked solution, every move one the route search tries at its state (`offered` in `interfaces/src/engine/enumerate.ts`, `scriptSuccess`), judged sound, ending in a passing state. It no longer runs a route search bounded at 20,000 states on each of the ~15,000 stored problems. Two interface defects the old search exposed are fixed in `interfaces/src/engine/compile.ts`: a stored step repeated in one method on the same inputs (re-reading a number for a second comparison) now has its occurrence in its move key, so the route search makes the repeat instead of taking it for the first; and the most commits one act can consume is bounded by its rule's ports (an unbounded run by the commits before it), not by the largest step of the item's worked solution, which an act binding more carriers exceeded. The end state also changes in two ways, which closed the three remaining G10 failures and the G14 one: a method's answers are the steps nothing else *in that method* reads (a step one method ends on and another reads further no longer leaves the first with no answer, which passed any state), and a stored step counts for a method only once the decisions that method makes it follow (`after`) are held, so a step two methods share, made under the other method's decision, does not answer for it.

**Why.** The claim G16 certifies is existence of a success; the worked solution is one, so the witness is exact where a bounded search can only fail to find it. The search's 20,000 states were a cap, not a derived number, and "no success within 20001 states" said nothing about the problem (a closest-decimal problem needed 71,631). The key and bound defects made the search miss routes the session accepts.

**Supersedes.** G16's bounded route search per stored problem.

## 2026-12-02: Where problem sets are few, we author them (note 39 S6)

- Who: the project lead, 19:52.
- What: a subject with few or no existing problem sets gets an authored problem set aimed at full coverage, with our own worked solutions, from which P derives the skills. Where instruments exist, S1–S5 still govern, and gaps they leave are filled with authored problems and worked solutions. What "full coverage" and "a gap" mean as a test is design Part D item 7.
- Why: his words (design A6): future subjects are often niche, new or cutting-edge, with few problem sets.
- Supersedes: note 39's "Where no such instrument exists" paragraph (its weights clause is kept in S6).

## 2026-12-02. A step whose answer never changes is not failed for copying

**Who.** The project lead, 19:52 UTC, on a decision card ("Let G4 skip the copy test for steps whose answer never changes?"), chose "Yes, exempt constant steps", on Claude's derivation in note 135.

**What.** A step type is constant when every occurrence in the subject's stored worked solutions (bank and pools) has one result (`interfaces/scripts/compile_items.ts` writes them to `items.json`; `run_gates.ts` passes them to G4). G4's copy test skips a script whose every move is of a constant type, and its recognition test skips recognitions of constant types. Everything else G4 checks is unchanged. With it, three constructions close the G4 failures a pool can fix: a family's generator explores its numbers' sizes and a number line's intervals (`dec_plot`, `order_whole`, `forms_compare`, `words_compare_test`), every candidate judged only as a valid problem of the skill; a written anchor's pool takes a tuple whose result it does not yet show before one farthest in its inputs, and passes over a tuple whose template offers no wrong response (random play passes it with probability 1, and no group lowers that); and how a group is posed is the decision "A posing is held against every player without the skill" below. G4's recognition test reads every stored method's recognitions, not only the worked example's. An item poses every stored problem of its family but its own, the family's other sampled problems included (P §7.3: the pool is the sampled problems and the chosen ones; `instances.py` `family`, `index_source.ts` `othersOf`). A chart family whose steps write numbers into the chart's given rows is grouped too, each member writing on its own chart's rows (`compile.ts` `writtenInOf`; the renderer gives each member's chart its own number row). G4 then passed on all 574 grade 4 items, against single strategies; against the mixing player of note 136 it fails 29 (below).

**Why.** Note 135: by note 42's model, a player who reproduces an answer that is the same on every problem has encoded the unit, so copying is not a skill-free pass there. Note 131 §2 had left that case open, and its finite-set case unbuilt; consecutive runs of a finite pool repeat the example group's tail, so no group size could bring the copy rate down.

**Supersedes.** Note 131 §2's "not built" finite-set case and its open constant case; note 128 §4's open question for the steps whose input their meaning fixes.

## 2026-12-02. A posing is held against every player without the skill

**Who.** Claude, from note 42's verdict rule (note 136); found by playing a lesson in the browser.

**What.** Note 42's g bounds every player whose unit is absent, whatever they do, not uniform random play: its certificate is stated given the class, on every history, and every player reaching the scored items has met the interface in the worked example and practice. Such a player mixes, per member of a group, recall of a problem shown before, an answer chosen without the skill (copying the worked example is one) and random play. The game draws each member's answer class uniformly from those it can still pose and poses that class's least-recalled problem; the best mix passes with at most Π (r + (1 − r)·max(m, g₁)), and members are added until that is at most MAX_GUESS (`interfaces/src/engine/skillfree.ts`, `game/src/core/problems.ts` `scoredSeeds`). Every posing (practice, scored items, reviews) is drawn this way, the worked example is the item's own group, and every member is recorded as met by its own seed. The item's group is the fewest problems a fresh posing needs; G4 holds that fresh rate, and the worked example's moves replayed per answer class, to MAX_GUESS. `groupAt` and repeated members in a group are removed: a problem shown twice in one group is answered the same way twice.

**Why.** A group's second scored posing repeated four of the first's five problems (members were not recorded), and copying some members while guessing the rest passed 39 of 86 grouped items above MAX_GUESS though each strategy alone was bounded.

**Result.** G4 fails 26 grade 4 decisions whose answer classes hold too few stored problems, and G14 fails 10 of them that had passed by repeating two problems; no posing of those problems holds the mixing player under the bound. Three pools that were short of a domain larger than they stored were filled (two regrouping items, one recall step; note 136 §6). The rest are steps whose whole input is a sign, a truth value or a digit made by the step before: whether P cuts such a step as its own skill is open (note 136 §5).

**Supersedes.** Note 131 §2's group size from the copy and random rates apart, and note 129 §3's group from the product of recalls alone.

## 2026-12-03: The demo is grade 4 alone; Book I is for the release game

- Who: the project lead, 00:54 UTC: "Euclid is not part of the demo, it's going to be part of the release game. The demo just has grade 4 content, and can finish before the euclid content is finished. In particular, after the euclid content is finished, the town art, along with building and upgrade art, will need to be made as we cannot reuse the grade 4 math art."
- What: the demo's finish depends only on grade 4. Book I stays release work, complete with every skill (2026-12-02 17:04), and its town, building and upgrade art is made new after its content is finished; grade 4's art is never reused for it.
- Why: his statement of the demo's goal (design.md A11).
- Supersedes: the reading that the demo holds two subjects.

## 2026-12-03: The subjects test the workflow; they are not the repo's point

- Who: the project lead, 00:55 UTC: "Neither content DAGs is the point of this repo. They are just the first things being made with the repo's workflow; used to test it, etc."
- What: grade 4 and Euclid Book I are described everywhere as the first content made with the workflow, used to test it, never as the repo's goal.
- Why: his statement of the repo's purpose (design.md A11).

## 2026-12-03: Grade 4's puzzles: card families, openings counted on the DAG, three monuments

- Who: Claude, finishing the puzzle work the project lead asked for on 2026-12-01 19:52 UTC (note 116), from note 116 §§3–4 and design.md Part D item 3.
- What: the grade 4 `puzzles` stage generates, measures and chooses puzzles from four card families (sum, difference, product, share). In each family the player makes numbers from digit cards, each card once, and combines them with one of the course's skills, aiming at a target. The target is the result of one arrangement that uses every card, so nearness trades against cards on every candidate. A puzzle's opening is the fewest lessons any player needs before its monument opens (the closure of the nodes introducing its units), not a return on the reference path. M4 compares the work the full bonus asks for (one shortest solution per curated front point) with the gate item of the skill the family performs. Column puzzles are laid out on a place-value chart derived from their stored solutions, and the target is stated, not laid on the table as a piece. Sum, difference and share are admitted (product has no trade-off), one puzzle each by M5, and each holds a monument in `game/content/grade4/town/monuments.json`.
- Why: note 116's run of 2026-12-03. The project lead ruled out the reference player on 2026-12-02 00:25, which the old tie-break and the 12-01 count rested on. M4's old reading refused every candidate with a trade-off, or compared with no skill at all.
- Supersedes: the tie-break by opening on the reference path (note 116 §4b of 12-01); the count of "at most 7, 5 if spread" (note 116 §5 of 12-01); M4 as the shortest front solution against fully contained skills. Monument prices and bonuses still come from the existing coin stages, on the stand-in player, until ask 126 (design Part D item 3).

## 2026-12-03: Grade 4's puzzles are generated as designs and filtered

- Who: Claude, on the project lead's rulings of 12-03 01:26 and 01:38 (note 116 "Puzzle design and quality").
- What: the puzzles stage generates puzzle designs at random from the kit's design space (note 116 §2), with no cap, until each set of skills has an instance that passes M1 to M4, and keeps one per set of skills. The design space holds chains of whole-number operations and every other grade 4 family whose givens are numbers, posed on card-made numbers (19 sets of skills, 4,257 designs). The count is one per set of skills with a passing puzzle: 10 (the 7 whole-number sets, rounding, and adding and subtracting mixed numbers; 2,306 designs generated). M3's bound is MAX_GUESS, the guess bound G14 holds items to, which M3 cites as its precedent. The nine other families fail M3 in every design. Each puzzle holds a monument in `game/content/grade4/town/monuments.json`. Note 138 §4 bounds the count by leave-one-out with a month's wall (P ≤ about 1700/(30 + T/2) for a course of T days); 10 holds for courses up to about 280 days.
- Why: the earlier stage filtered draws of four hand-designed kinds whose target rule had been tuned to pass, which is not generate-then-filter.
- Supersedes: the card families of the decision "Grade 4's puzzles: card families, openings on the DAG, three monuments" above (its openings on the DAG and M4 stand).

## 2026-12-03. A step whose whole input is a few symbols is a unit only where a posing certifies it

**Who.** Claude, from note 42's verdict rule and note 135 §2 (note 137); asked by the project lead, 12-03 00:19: "What is an example of a skill that only has 2 or 3 problems?"

**What.** Where a step's production declares its whole input domain V (a relation sign, a truth value, a side, a digit), holding its answers on V is holding the step, so recall is not skill-free, and the best a player without it does is to know how many tuples give each result and guess which: g* = Π n_o! / |V|!, least on a posing of all of V. Where g* > MAX_GUESS no posing certifies the step and it is no unit: it stays on the traces, the player commits it, and it is taught and graded as local work of every gate where it occurs (P §7.14 item 3), with no node, anchor or lesson (`construct.finite_units`, `anchor_order`'s `local`, `dag.py`). Where g* ≤ MAX_GUESS its item poses all of V together every time (`skillfree.ts` `wholeRate`, `scoredSeeds`). A domain may be declared on any production with a run.

**Why.** P's split made every step type a unit because a single-step problem exists, without asking whether that problem can certify it. On grade 4 that made 23 units of rules over two to ten symbols, each with a domain of two to ten problems, which every player who knows the answers' make-up passes at 1/10 to 1/2 however the problems are posed.

**Result.** Grade 4: 23 steps local (with `test.zero`, whose domain on D is a leftover 0 to 8, note 137 §5), 3 posed whole; 276 DAG nodes (was 301); G4 and G14 pass every item.

**Supersedes.** The single-step unit of every step with a finite domain (P §7.3 step 3 as applied); note 77 rule 3 step 3 is the case g* = 1 of this rule.

## 2026-12-03: Coin walls are unreasonable waits, not hard walls

- Who: the project lead, 12-03 01:59 UTC.
- What: rules (a) completion and (b) leave-one-out ask for an unreasonable wait, not an impossibility. A player who waits an extreme time (his example: a month) before finishing, and so can afford everything, has met the wall. "No, that contradicts what I said. Um, Waiting 1 month is exactly having to wait 1 month rather is the exact sort of wall that we're looking for. We're not looking for a hard wall. We're looking for an unreasonable wall. No player is going to wait for a month like that without just quitting the game entirely. Like, the opportunity cost doesn't make any sense. Like, it would be more effort to wait and come back than it would be just to do the next lesson. So that concern doesn't make any sense. Like when we say, oh, you shouldn't be able to get anything, that obviously doesn't prevent a player from waiting an arbitrarily long amount of time. But the fact that they do have to wait for an extreme amount of time is the wall." (12-03 01:59)
- Why: Claude argued (12-03 01:58) that a player who idles before its last lesson breaks (b) under any purchase-based price. The project lead ruled that idling is the wall working.
- Supersedes: that argument in ask 126. Ask 126 was rewritten on 12-03 from note 138's derivation: the walls are measured from each player's own last mastery, with no pace input and no cap.


## 2026-12-03: A short single-step pool is its whole domain, or written for by hand (note 128 §4)

- Who: Claude (thread "Finish grade 4 pools and buildings"), rewritten by the thread "Remove generated grade 4 problem pools" the same day.
- What: a written anchor whose stored inputs are fewer than POOL_PROBLEMS is completed in one of two ways. Where its input is a symbol of a finite carrier (a digit, signs, units, a shape, a place's unit, a row of empty places, a recalled square or double), its whole domain is declared and note 137 poses it whole or makes it local (`pv.zero_out`, `pv.all_zero` and `geo.side_count` are local). Otherwise it is written for by hand, one problem at a time (decision "No stored problem is made by a program"), and reported short until it holds 30. `fac.recall_pair`'s worked solution writes the pair with the least factor above 1; the item accepts every valid pair.
- Why: sampling every administration (LOG item 88) added none of these steps' inputs; note 39 S6 fills gaps in sampled banks with problems we write.
- Code: `content/grade4/procedure/productions.py` (domains, the pick), `tools/instances.py` `anchors`.

## 2026-12-03: Copying the worked example copies a gesture (note 139)

- Who: Claude (Book I thread), from note 131's copy bound and note 135 §2.
- What: G4's copy replay replays the example's gesture, the same piece dropped on the same visible carriers (a given by its id, a product by the move that made it), not its stored step, which handed the copier the carriers. Every stored problem but the sampled one has its points renamed (order-keeping, `tools/relabel.py`), and a written anchor's other problems are every occurrence of its step in the stored worked solutions, each posing its own result. A step posed alone whose piece is the step's own card, copied onto every stored problem, commits the same thing wherever it is posed alone and is the unit (note 135 §2 applied to what the player commits). The bank problem posed alone, which a group item is copied from, has its own catalog key.
- Why: 182 of 240 Book I items failed G4 because every stored problem of a family used the same letters and 88 anchors had no problem but their own; and the old replay counted a thrown copy as "not copied", so every grouped item passed G4's copy test untested.
- Result: Book I G4 237 of 239 pass (2 left: a step posable alone with only one answer, a figure with too many letters to rename); grade 4 unchanged, every gate passing.

## 2026-12-03: A choice among admitted methods is not a step (note 140)

- Who: Claude (Book I thread), from P §7.11 item 3 and §7.18 rule 9.
- What: a method choice is recorded as a decision only where one of its options is not a method the problem stores; where every option is, no option is wrong, and the traces part at their first differing step. Book I's solver drops such steps (`tools/solve.py` `solver`), and its `plan` anchor goes.
- Why: on Book I every plan step listed only stored methods, so every response was right: seven items failed G8 and G14 on it, and the anchor posed a free pick on no figure.
- Supersedes: note 54 C4 where every option is admitted.

## 2026-12-03: A pick is its own DAG node, and every atom has a single-step gate

- Who: Claude (Book I thread), from P §7.15 item 13, note 54 C2 and §7.15 item 7.
- What: (1) `procedure/dag.py` reads a step picked among rival results as two step types on one commit, its rule and its pick (`pick:<goal>:<rule>`, as `construct.step_types` does), so the pick is a unit of its own with the inference as its predecessor; a single picked step posed alone realizes the pick's node. Compiled steps carry their pick (`CompiledStep.pick`). (2) An atom that `construct.anchor_order` anchors by a sampled problem also gets a written single-step anchor (`tools/anchors.py`): the DAG's edges are containment, so the atom is its own node, and its gate needs a concrete item. A supposition stays without one (note 51).
- Why: the DAG builder read only each step's rule, so Book I's 132 picks were folded into their rules' nodes (several new units in one lesson); and 17 atoms first met in a whole sampled problem were nodes with no item, so no lesson could teach them.
- Supersedes: nothing written; the builder's behaviour.

## 2026-12-03: Whether the target alone solves an item is decided by its models (note 141)

- Who: Claude (Book I thread), from note 134 C4 and the project lead's choice "Any solvable with Book I alone" (12-02 18:24).
- What: an item whose known solutions cite results outside the target is in D exactly when its statement holds in every model of the target's axioms (completeness). For Book I the models are the Cartesian planes over Euclidean fields (Hartshorne §§19-23): a universal statement true in the real plane is in (Tarski transfer), a construction is in when its points come from lines and circles, and lengths of curves, areas bounded by arcs, limits and numbers stay out. Such an item enters D with no sketch, since every Book-I-only solution applies Book I's productions, all of them units already.
- Why: 71 readable parts were left undecided because no Book-I-only solution had been written, and a failed search decides nothing either way.
- Result: 67 in, 1 out, 3 still unreadable; the screen's 189 undecided parts are all ones whose statements cannot be read.

## 2026-12-03: The game's problems are our own

- Who: Claude (thread "Remove generated grade 4 problem pools"), after the project lead asked whether generators had come back after being removed twice (12-03 13:01), and said that external problems are only examined to identify skills (13:23) and that finding skills and making the game's problems are unrelated procedures (13:24).
- What: each skill's problems are a finite, complete set, and every problem in it has been looked at by us before release; nothing is posed that nobody has seen. How the set is made is up to us, and any tool, generators included, may help. Problems examined to find skills (external ones, and ones we write under note 39 S6 where sets are thin) are never posed. A pool short of POOL_PROBLEMS is reported short. Revised 2026-12-03 14:19: the project lead said the problem was never the use of generators but problems nobody had seen, so the earlier ban on programs making or picking stored problems is removed.
- Why: on 12-02 a generator's draws were renamed "candidates" and picked by a distance score; on 12-03 a program enumerated 308 single-step inputs up to 9,900,000 and called them "authored", citing a ruling he never made. Grade 4 also held 196 sampled problems whose numbers a generator drew from the item's description and 45 problems generated to extend the bank, and it posed its sampled exam problems, reworded with the exam's numbers, as each item's first problem. In each case problems were posed that nobody had looked at.
- Supersedes: the farthest-first pick over generator candidates (2026-12-02), the further draws for single-step pools (note 128 §2), the enumerated fill (note 128 §4 as first written), note 39 S2's "the generator writes its instances from the description", `tools/extend.py`, the families' draw functions and declared parameters, the parameter certificates of §7.18 rule 12 (`construct.param_domain`, `enumerated_support`, `cells_from_cuts`) and their decision of 2026-11-29, and `construct.far`.

## 2026-12-03: A skill's problems number 32, by the locked memory criterion (note 129 §3)

- Who: Claude (thread "Separate content-creation tasks into isolated threads"), asked by the coordinator to check the minimum of 30 against the locked section "A skill's problems".
- What: POOL_PROBLEMS is the number of posings the densest never-failing schedule makes (the longest lesson's 7 on day 0, then every review rated Hard at the target recall) within the time a problem solved Easy stays above recall MAX_GUESS (23,509 days on the game's model): 32. `game/tools/constants.py` `posings_within_recall` computes it; MAX_GUESS is declared once in `game/constants.inputs.json` and `interfaces/src/engine/presentation.ts` reads it from there.
- Why: the locked section asks that "no problem comes back while the player could still remember it". The 30 came from note 129 §2, which never repeats a problem before S_MAX on one path: a different criterion. Note 129 §3's own count under the locked criterion, 23, paired each path with its own grade's recall window and missed a player who solves one lesson problem fast and reviews slowly; with 30 problems that player's first repeat of the problem solved Easy came at recall 0.056, above the bound.
- Supersedes: POOL_PROBLEMS = 30 and `passing_reviews` (decision 2026-12-02 "A skill's pool holds the problems it poses to any player who never fails"), and the count of 23 in decision 2026-12-02 "Pools are stored and sized by each problem's recall".

## 2026-12-03: Content creation is split into tasks that never see what their output must not depend on

- Who: Claude, at the project lead's request (12-03 16:47 UTC: "if you gave them to separate threads, then it would literally be impossible for exam questions to make their way into skills because the skill problem creation thread wouldn't be exposed to exam problems in the first place").
- What: `procedure/tasks.md` lists every content-creation task, what each may and may never have in view, what crosses between them (made by tools, never typed), and how threads are organized: one thread per task type and subject, a thread never changes task type, briefs name paths and never paste content across a line, and each thread narrows its checkout to its row's paths. Its §5 lists where the current layout still crosses a line.
- Why: five failures (posed exam problems, skills taken from standards, a DAG computed from presentation outputs, answer-field items, puzzles that were posed families) each happened because one thread held both the material and the task that must not depend on it. Taking the material away removes the cause; the checks that caught them treated symptoms.
