# Decisions

Things agreed on, with the date and a one-line reason. Brainstorm files are
exploration; this file is the record of what we have committed to.

> **2026-12-01:** the last entry, "Process has to earn its place", removes most of the workflow process
> recorded below (reviews, gates, kernel licensing, ledgers, certificates as stage requirements, the
> research-ask construction). Where an entry here requires any of that, that entry no longer applies.

## 2026-11-23: Topics are purchased, and the first lesson is the construction

- Once a topic's prerequisites are mastered, it becomes **available to buy**
  with the outer-loop currency. Buying it starts construction; the topic's
  first lesson *is* the construction.
- **Balance target (tuned by playtesting, not enforced by mechanics):** when a
  topic becomes available, the player can almost always afford at least one
  available topic, but not necessarily all of them. Waiting for money should
  be rare.
- **Why (Anthony):** paying affirms the topic's value before you have it;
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
- **Why (Anthony):** the player's real skill should be what determines their
  success. Mastery learning depends on an honest read of how close
  prerequisites are to automaticity. Pass people too permissively and they
  soon reach topics they aren't ready for, which causes the very frustration
  the hierarchy exists to prevent. The goal is honesty, not harshness.

## 2026-11-23: Fixed, authored town layout; no player placement

- Buildings appear in predetermined places. The player chooses *what* to
  build (which topics to buy), never *where*.
- **Why (Anthony):** the skill graph is a fixed structure, so the town can be
  too. That gives full artistic control: a hand-crafted setting with lots of
  visual variety that the player gradually reveals and builds up. Free
  placement wouldn't add much to this kind of game.

## 2026-11-23: The first prototype has exactly one project (wonder)

- One special structure, distinct from ordinary topic buildings, that the
  player works up to and completes with a capstone project drawing on many
  learned skills. It sits beside the graph rather than in it.
- **Why:** it demonstrates the concept. Mechanically it's just one special
  building, so adding more later won't change much.

## 2026-11-24: Income is a capped harvest funded by study

- Money comes from a **harvest**: studying (lessons and reviews, credited at
  each task's standard duration, not the time actually taken) sets how much
  the town has to produce, and what the player knows sets how fast it earns.
  The harvest then ripens over real time and the player returns to collect
  it. Its size and the rate it ripens at are visible during play.
- The harvest is **capped**: waiting longer never makes it bigger than what
  the player's study funded. So there's no runaway from staying away, and a
  week's absence doesn't leave a pile of money on return.
- **Why (Anthony):** it keeps money per topic fair between 15-minute and
  1-hour players (calendar-time income differed by about 7× in simulation,
  study time by about 1.5×), and the cap encourages returning rather than
  idling, the opposite of a normal idle game, which suits a learning game.
- **This revises** brainstorm 01's "income accrues continuously while you're
  away". Income still comes from what you know, but only while you study,
  delivered over the next day.
- **Ripening (Anthony, 2026-11-24):** one town-wide window of about a day,
  separate from the research bars, which stay the review timers.
- **Rate is tied to the review interval (Anthony, 2026-11-24):** each
  building's contribution to the harvest rate is an increasing function of
  the time until its next review. A review that lengthens the interval raises
  it; a failed review shortens the interval and so lowers it. This replaces
  brainstorm 02's "a review gives a permanent boost": the rate now tracks the
  memory state, honestly in both directions. Anthony's reason: the link
  between harvest and review time is what makes the system coherent.
- **Was open (now settled below):** *how much* the rate should grow with the interval. Anthony
  wants this derived from what we are optimizing, not tuned by feel. Posed as
  Q5 in [`theory/11`](theory/11-open-problem-economy-pacing.md). Also open:
  how failed lessons are credited. See
  [`brainstorm/03-fair-progress-across-playtimes.md`](brainstorm/03-fair-progress-across-playtimes.md).
  Research answers (2026-11-24): no g is derivable from the objectives alone;
  the numbers for each candidate and the burst problem that needs a small
  same-session refund are summarized in
  [`theory/14-economy-status.md`](theory/14-economy-status.md).
- **Rate chosen (Anthony, 2026-11-24): g(I) = log(1 + I)**, I the time until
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

> **Superseded in part (2026-12-01, "The storehouse has no capacity"):** the storehouse holds no
> fixed amount any more, and the freed share is no longer derived from it. The freed share itself,
> as a reward when a construction finishes, stands.

- The harvest storehouse holds a little less than two buildings' worth at
  current prices. When a building's first lesson is done, the resources tied
  up in its construction are **freed**, a small amount (on the order of
  5–10% of the price, to be tuned in a prototype). A player who has just
  built one therefore holds exactly enough for a second, if the scheduler
  offers another lesson that day.
- **Framing (Anthony):** it must read as a reward, never as a refund.
  Diegetically, the crews and materials used for construction come free once
  it's finished. It should appear as a gain at the moment the construction
  completes.
- **Why:** after a gap the scheduler may offer one lesson or two, and the
  economy can't know which. Without a payment at that moment, about 38% of
  sessions either leave money to spare or block an offered lesson (proved
  sharp; see [`theory/14-economy-status.md`](theory/14-economy-status.md)).
  The cap plus the freed resources clears both cases.
- **Depends on:** a building can't be bought without starting its lesson
  (decided 2026-11-23). If sites could be bought ahead and left idle, the
  player could buy two outright and the problem would return.
- **Freed when the lesson is attempted, pass or fail** (settled 2026-11-24
  on Anthony's ask for the objectively correct choice). The two options differ
  in exactly one case: the first lesson fails, and the scheduler then offers
  a lesson on a *different* new topic the same day. (A retake of the failed
  site needs no money, since retakes are free.) Freed-on-completion leaves
  the player short there, so money blocks a lesson the scheduler offered,
  which is the artificial waiting this mechanism exists to remove. It
  would also make a failed lesson cost something, against "a failed lesson
  never loses the purchase" (2026-11-23) and principle 9. Freed-on-attempt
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
- **Why (Anthony, backed by 13):** crediting failures pays slower learners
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
  Principle 12 is revised to match.
- **Why (Anthony):** the research settled it. Taken seriously as a research
  question, the correct scheduler doesn't match Math Academy, which looks like
  a heuristic.
- The long-horizon value includes continued maintenance and the lessons a
  unit opens. The true-model guarantee depends on the search and its terminal
  error. Validation on real learners remains open, since FSRS weights come
  from flashcards.
  [Derivation and rollout bounds](theory/41-learned-unit-value-resolution.md)

## 2026-11-24: Prototype scope

From [`prototype-blockers.md`](prototype-blockers.md).

- **Content, first prototype:** 4th-grade math (the simulator's toy-graph
  slice), with a developer fast-forward for the clock. Anthony playtests it.
  It validates the outer loop and that the system hangs together, not the
  learning. A follow-up prototype uses a subject Anthony doesn't know, to
  test real learning.
- **The learning content is decoupled from the game.** The DAG (topics,
  prerequisites, components, problems) is its own package, and a separate
  adapter maps it onto the game (topics to buildings and so on).
  ~~The DAG is expected to grow and change; the game less so.~~ Superseded
  by "The DAG is fixed up front from content analysis" (2026-11-25): the
  DAG is fixed before release and never revised from learner data.
- **The player picks which ready topic to build.** The planner decides how
  many lessons today and which frontier topics are ready; the player chooses
  among them. Simulated cost: none (`sim/frontier_choice.py`).
- **Platform:** a browser game for the prototype. Long-term, possibly a
  desktop companion app; not a constraint on the prototype.
- **Still open:** where problems come from (see
  [`brainstorm/04`](brainstorm/04-problems-and-topics.md)). The daily goal and
  the wonder are settled in the next entry.

## 2026-11-24: No daily goal; the wonder is the prototype's end goal

- **No daily goal.** The planner assumes about the study time of the
  player's recent days (15 minutes for a new player) and orders each day's
  tasks so stopping at any point leaves the best day possible: at-risk
  reviews first, then a lesson. If the player keeps going, it replans with
  the extra time. Anthony didn't want a goal as a feature, and the planner
  doesn't need one.
- **The wonder** unlocks once every building in the slice is built. Its
  ~~capstone is a multi-step set of problems that build on each other. It costs
  nothing and pays no income (paying would need its own fairness analysis).~~
  *Amended 2026-11-26 by "A second currency for interactions besides
  learning, gated by knowledge held" (note 76 Prop. 9): the wonder is a
  monument bought with the second currency, and its problems are open-ended
  puzzles that update no memory.* Finishing it ends the prototype.
- **Still open:** what the wonder's problems look like. Anthony wants
  something more ambitious than textbook word problems (and avoids
  textbook-style problems for ordinary skills too where possible). A
  recommendation is in
  [`brainstorm/05`](brainstorm/05-wonder-capstone-problems.md).

## 2026-11-24: Skill tests use declarative dragging by default

- **Default interface (Anthony):** skill tests are built as
  declarative-dragging interfaces (Dragology): a model state, the moves each
  drag can reach, and a grader that reads the final state. Typed input stays
  where the answer is a number or a word (bare computation, audit
  corrections). Reasoning and prototypes:
  [`brainstorm/06`](brainstorm/06-declarative-dragging-for-skill-tests.md),
  [`prototypes/dragging/`](../prototypes/dragging/).
- **Moves and time are tracked against mastery (Anthony).** Every drop is
  logged as a named move with its time, so wasted or unproductive moves
  (illegal moves, moves undone, moves that don't advance toward the goal) and
  time spent are recorded alongside the pass/fail result. How the engine
  turns them into evidence about memory is still an engine question
  (principle 12), like speed in brainstorm 04 §5.
  (~~Note 110 rule 7, adopted 2026-12-01: a guided walk offers no undo, so
  "moves undone" has no object in the guide; in lessons and tests undo is
  free until the draft `undo-lessons-tests` lands.~~ Superseded 2026-12-01
  by "No limits on tries or undo inside a lesson or walkthrough": undo is
  free in every mode, and every undo is logged. Decision 2026-12-01
  "Note 110 adopted: the guide is bounded at commit with no undo; lessons
  and tests keep the status quo until the undo draft lands".)
- ~~**Each problem template records its two switches (Claude, following from
  the above):** whether illegal moves are offered, and whether results are
  previewed.~~ Superseded by the next entry: no interface filters moves or
  computes skill steps, in any mode.

## 2026-11-24: One fixed DAG for everyone; players differ only in their frontier

- **Decision (Anthony):** the skill DAG is built in advance and is the same
  for every player. What varies from player to player is their competency
  frontier on it, not the DAG or its grouping into topics.
- **Consequence:** topics (buildings) are fixed for everyone, consistent
  with the authored town layout (2026-11-23). This rejects the per-player
  topic grouping that note 20 R2 found has the bounded price; the cost of
  fixed topics is the one note 20 already gives for topics fixed before a
  player's speed is known (review overhead returns). Surfaced by the trial
  run in [`theory/21`](theory/21-trial-run-euclid-book-one.md) §4.

## 2026-11-24: Research asks are about procedure only

- **Rule (Anthony):** questions sent to the researchers are about the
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

- **Rule (Anthony):** if a step corresponds to a skill anywhere in the DAG,
  the player performs it; the interface never automates it. An interface may
  do only what the DAG doesn't teach (and what paper and the drawing tools do
  by themselves).
- **Composition (Anthony's ask; design by Claude in
  [`brainstorm/07`](brainstorm/07-composing-skill-interfaces.md)):** each
  skill has one interface, used wherever the skill is used. When a parent
  skill's move needs a sub-skill's result, it leaves a hole that the player
  fills through the sub-skill's own interface, opened in place. A problem's
  components are its call tree.
- **Consequences (Claude):** *(as to refusing a move in a lesson, superseded 2026-12-01 by "Items are playgrounds, not replays of one stored method")* lessons and tests offer the same moves and
  compute the same things, differing only in feedback after a move; choices
  include wrong options where recognising the right move is a skill; units
  are kept out of a problem only by choosing the problem, never by computing
  them. Open questions are in
  [`theory/23`](theory/23-open-problem-interface-composition.md).

## 2026-11-24: Every problem carries an annotated solution

- **Supplied work only in lessons (Anthony):** a worked step shown as given
  appears in lessons' worked examples, never in gate or target problems.
- **Annotated solutions (Anthony):** each problem carries its intended
  solution as a step-by-step script in its own interface, used as a guide
  the player walks through at their own pace. The guide never plays a step:
  each annotation directs the player to make a specific move ("move this
  over here"), and it advances only when they make it (Anthony, corrected
  the same day).
  It serves as the first explanation, as the correction after a failed
  problem, and as a check that the problem is solvable.
- **Non-instructional steps (Anthony):** steps of skills the player has
  already mastered (fraction reduction inside linear equations) can be marked
  non-instructional, so the guide doesn't explain them and the explanation
  stays on the salient steps. The player still does them (Claude: consistent
  with the no-automation rule; the guide only names the goal).
- **Fast guides are evidence (Anthony):** a player who gets through the
  guide faster than its directions could be read probably already has the
  skill, and that should keep them from being stuck on teaching or reviews
  they don't need. (Claude: each step shows its goal first and its direction
  after a short delay, so a correct move before the direction appears counts
  as unaided; only unaided moves count, they can speed a player along, and a
  gate still certifies mastery. How to weigh the timing is
  [`theory/23`](theory/23-open-problem-interface-composition.md) C6.)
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
  [`theory/23`](theory/23-open-problem-interface-composition.md) C5.

## 2026-11-24: Blame is attributed per skill through the call tree

- **Observation (Anthony):** every move happens inside a known skill's
  interface, so slowness and errors can be attributed to the skill in use,
  not to the whole problem. That identifies under-practised skills with much
  higher fidelity than whole-problem pass/fail, and reviews go to the skill
  that is actually weak.
- **Consequence (Claude):** the game observes close to the per-component
  outcomes the scheduler results assumed, which narrows the gap flagged in
  [`brainstorm/04`](brainstorm/04-problems-and-topics.md) §3. Details in
  [`brainstorm/07`](brainstorm/07-composing-skill-interfaces.md) §4; how to
  turn per-interface times and errors into per-skill evidence is
  [`theory/23`](theory/23-open-problem-interface-composition.md) C7.

## 2026-11-24: Rules for composed skill tests (theory/25)

The researchers' answers to
[`theory/23`](theory/23-open-problem-interface-composition.md) are in
[`theory/25`](theory/25-interface-composition-resolution.md). Adopted as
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

- **Rule (Anthony):** when a question is appropriate for the researchers,
  write it up as a self-contained note in `docs/theory/` (next free number),
  commit it, and tell Anthony it is there. Do not ask whether to send it.
  The procedure-only rule above still applies.

## 2026-11-25: The DAG is fixed up front from content analysis

- **Rule (Anthony):** "We are not evolving the DAG over time. That's not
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

- **Rule (restored at Anthony's prompt):** sub-skills and edges are read
  off example executions. a → b iff a is executed on every admitted route
  of b's whole gate problem (its call tree, tools expanded). Nothing else
  adds an edge; unordered pairs stay unordered. Note 15 §7.13.
- **Why it had been lost (Claude):** the trial admitted partly worked
  problems and single-decision probes as gate formats, which contradicts
  the 2026-11-24 rule that supplied work appears only in lessons. With
  those formats every step can be practised alone, so the requirement
  order was empty, and the edge decision fell back on a uniform prior.

## 2026-11-25: Only containment edges exist

- **Rule (Anthony):** the DAG has containment edges only. An apparent need
  for any other kind of edge (for example "B's explanation makes no sense
  without A") signals a trace deficiency: find the unrecorded step (for
  example "rule out the other test") and add it to the trace, but only if
  the gate actually grades it. If no graded step exists, the edge is not
  real, or the lesson leans on something the problem doesn't need.
- **Recognition is a skill with its own gate (Claude, following
  brainstorm 07 and Anthony's early rule):** menus offer wrong options, so
  recognising whether a move applies is graded. Recognition steps get
  dedicated gates and edges like any other step.

## 2026-11-25: One new unit per lesson; review recommendations decided

- **Rule (Anthony):** a lesson never bundles several skills; each lesson
  introduces one new unit and gates on it. Note 15 §7.15 item 1.
- **Independent review of the Euclid DAG (Claude decided each
  recommendation):** see `content/euclid-book1/LOG.md` item 35. The
  general rules are note 15 §7.15.

## 2026-11-25: Anthony is the future Euclid learner; reports carry no Euclid content

- **Rule (Anthony, via coordinator):** Book I was chosen because Anthony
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

- **Rule (Anthony, via coordinator):** a guide that only states the answer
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

- **Rule (Anthony approved, via coordinator; replaces an earlier version
  that was too specific to one failure):** the project's research,
  procedures and decisions are binding. Find what governs a piece of work
  and follow it exactly, never substituting a shortcut, a familiar
  convention or an invention.
- **When nothing settles a question, or the governing text is unclear,
  treat it as a research question** and work toward an objective answer by
  default, rather than asking Anthony to rule on it (Anthony, 2026-11-25:
  "treating it as a research question, trying to find an objective answer
  is what should be done by default").
- **Done means the governing procedure produced the work** and the work has
  been checked against the governing documents, not only that its own
  checks pass.

## 2026-11-25: Skills come only from procedure P; problems are hands-on tasks

Restored from the first version of the entry above (commit ced61d9), whose
specific rules were dropped when it was generalized. Anthony approved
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
decision requires (no new choice of Anthony's is involved).

- **Lesson offers (note 41 §5).** The lessons offered each day are the k
  best lesson scores q_v given the day's reviews, ~~one per lesson left; a
  best k-subset loses nothing against the scheduler choosing, whichever
  the player picks~~ (superseded: the offer is one more than the lessons
  left, see "The lesson offer is one more than the lessons planned"
  below). This replaces the readiness cutoff of 0.45, which no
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

## 2026-11-25: Open problems meet the question standard

- **Rule (Claude, on Anthony's question whether the research questions are
  well-posed enough to be useful):** every open problem written from now on
  meets Q1–Q12 of
  [`reviews/research-question-quality.md`](reviews/research-question-quality.md#the-standard-for-future-open-problems)
  and ends with a recorded latitude check. When an answer is applied, every
  parameter its rule depends on cites where its value comes from; a value
  copied from an example in the answer is not a derivation, and an unowned
  parameter is an open question, not a default.
- **Why:** the review graded 19 asks. The mathematics was sound, but 13
  left the deciding quantity (a cost ratio, a time box, a discount, a play
  law, a menu size, or the objective itself) undeclared, delegated to the
  researcher, or measured by a gameable proxy, and two had optimal answers
  that violate a project requirement the ask never stated (note 11's
  log-growth objective; note 41's menu of one). The answers were correct
  and conditional, and the conditions were filled later by conventions
  nobody derived.
- **Applies with:** the procedure-only rule of 2026-11-24.
- **Added after problem 48 (Claude):** Q13, every requested quantity
  must be finite and well defined on the stated domain, checked on its
  simplest instance. Problem 48 Q2 passed Q1–Q12 and still asked for the
  regret of an infinite objective.
- **Replaced 2026-11-26** by "Research asks are constructed, not
  checked" below: the items are now properties that the construction in
  [`research-asks.md`](research-asks.md) guarantees.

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

## 2026-11-25: The lesson offer is one more than the lessons planned

*Superseded 2026-12-01 by "No cap on the lessons a player takes": every
ready lesson is offered at all times.*

- **Rule (Claude, from research note 47):** with ℓ lessons left today
  and F the feasible frontier, offer min(ℓ + 1, |F|) lessons: the top
  scores of note 41 §5 for ℓ = 1, and for ℓ ≥ 2 the (ℓ + 1)-set with the
  best worst-case ℓ-subset (top scores when values add). Each offer's loss
  certificate (41 §5) is recorded.
- **Why:** note 41 §5's objective had no term for choice, so it returned
  a menu of one on one-lesson days, which cancels the decision that the
  player chooses what to build (2026-11-24) and makes the economy's
  non-abundance test ("the offered lessons and one more") impossible to
  fail. ℓ + 1 is the least offer that meets both, and by 41 §5 the best
  one under that constraint. [Note 47](theory/47-lesson-menu-size.md).
- **Code:** `game/src/core/game.ts` (`lessonChoices`), test in
  `core.test.ts`. The exact joint selection for ℓ ≥ 2 is not built; the
  game uses top single scores.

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
and proofs](theory/48-bias-terminal-value-resolution.md)

## 2026-11-25: The deficit form holds only at the hold budget; problem 49 posed

- **Finding (Claude, [note 49](theory/49-open-problem-planner-certificates-and-quitting.md) §2):**
  keeping every node at its ceiling needs a daily review of every maximal
  node, B_hold = Σ_{v maximal} (1.5 + 0.5|K(v)|) minutes. Below B_hold
  every policy loses at least a fixed positive amount each day, so its
  total deficit is infinite and note 46's deficit form ranks nothing. At
  or above it (and with every lesson affordable) the deficit is finite.
  The stub course is above it at 15 minutes (B_hold 11.5). A 200-node
  course at that budget is below it unless it has at most 7 maximal nodes.
- **Status of δ:** δ = 1/180 stays provisional. Whether it can be removed
  is open problem 49: Q1 above B_hold, Q2 below, where it also asks
  whether the bias criterion ranks policies at all. Q3 re-poses the quit
  question with a finite payoff (knowledge held τ days after stopping,
  worst case over every τ). Problem 48's Q2 was ill-posed because its
  payoff was infinite (question standard Q13).

## 2026-11-25: Course guarantees at and below the hold budget

- **At the hold budget**, a stationary optimizer has finite total ceiling deficit. The computed upper-to-lower ratios exceed ten on S1, H1 and H2. The planner keeps its provisional discount for scoring. It constrains the daily action to acquire one lesson, train all units with spaced reviews, and cover them daily once capped. Under repeated daily play at the stated budget this attains the ceiling gain. The day event bounds its bias loss in node-days.
- **Below the hold budget**, when every lesson fits, the planner uses a cyclic basket of maximal reviews with a rest day between baskets during maintenance. Both the real first action and its rollout continuation observe the schedule. The gain-loss bounds on L1, L2 and L3 are 0.05, 0.20 and 0.15 nodes. A gain-optimal policy with finite bias exists from empty. Attainment of a finite maximum in Q2(b) is still open.
- **For quitting in regime H**, use the finite retention payoff and minimax relative regret across all allowed courses, horizons and start states. Its value is one for every positive hazard in the three ranges, for every delay-blind policy. Choose the full-gain continuation among the ties. From empty its C2 gains on S1, H1 and H2 are 0.999985, 6.999772 and 19.996804 nodes, with certified total deficits below $10^{13.12147}$, $10^{86.48342}$ and $10^{237.32713}$ node-days. These are conservative bounds on continuing play. The class supremum permits starts unreachable from empty and courses of unbounded finite size. [Derivations and numerical certificate](theory/49-planner-certificates-and-quitting-resolution.md)

## 2026-11-26: Research asks are constructed, not checked

- **Rule (Claude, on Anthony's request that the episode of problems 45,
  48 and 49 become permanent guidance, and his challenge to the first
  version):** a research ask is built by the construction A1–A9 of
  [`research-asks.md`](research-asks.md). It starts from a pending
  decision and the status quo, fixes every input from a source, builds the
  domain from reachable states of named instances including the operating
  point, and has Claude evaluate every option first. Only then does it
  name one unknown per unseparated comparison, with a cut derived from the
  comparison, derive the outcome table, and write the questions from it.
  Each step has exits that stop the ask. The properties Q1–Q20 hold by
  construction, and that file says which step guarantees each one.
- **Why:** the first version this day added Q14–Q20 to the checklist and
  a shape checker. Anthony pointed out that checks applied after writing
  only look rigorous, and that nothing stops a failing check from being
  edited. The record agrees. Note 48 met Q1–Q12 and its own latitude
  check, and still asked for an infinite payoff. Note 49 met Q1–Q13 and
  still took a worst case over instances that never occur. In both, the
  question was written before the quantities under it were worked out.
  Under the construction those quantities come first: A4 at the operating
  point finds the infinite payoff and the objective that ranks nothing
  below the hold budget, and A3 rules out unreachable starts and
  unbounded courses. The step-by-step history is in `research-asks.md`.
- **Check:** `procedure/check_ask.py` (tests in
  `procedure/tests/test_check_ask.py`) verifies only that the
  construction's trail is present and linked, for asks numbered 54 and
  above: a source for every input, a derived cut for every unknown, one
  unknown per question, a not-determined row, and the freeze. It cannot
  judge a step, and it can be edited. Relaxing it or `research-asks.md`
  needs an entry here in the same commit.
- **Replaces:** the checklist form of "Open problems meet the question
  standard" (2026-11-25). Its items are kept as the properties the
  construction guarantees.

## 2026-11-26: Book I target weights (note 15 §7.9 item 7)

- **Decided by Anthony, 2026-11-24 23:10** (decision card recorded in
  [`vision/anthony-in-his-own-words.md`](vision/anthony-in-his-own-words.md)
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

- **Rule (Claude, on Anthony's question of 2026-11-26: "Are checks really
  the best way to do this? … once these tests start failing, nothing will
  stop you from editing those tests", and "this isn't about the research
  requests, in particular"):** every artefact is made by a construction
  whose steps give its property. A value the procedure determines is
  computed by the one function that implements its rule and is never
  written by hand; only chosen inputs are written. A check stays only as
  (a) a reproduction of a construction, (b) an independent oracle, or (c)
  judgment or proof no function decides, and the commit that adds one says
  which and why. The inventory of every check, its construction and what
  stays is [note 56](theory/56-correct-by-construction-resolution.md).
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

## 2026-11-26. Reproduce the first-cap probability bounds from the C2 updates

For note 49's physical recurrence calculation, the numerical certificate multiplies the age-one Good probabilities until the first capped successor. It encloses the upper probability by the strength-growth inequality proved for every review age. Outward rounding on both calculations certifies the probability bounds used for L1 and L2. [Derivation](theory/49-planner-certificates-and-quitting-resolution.md#physical-recurrence) · [Certificate](theory/certificates/49-course-bounds.py)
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

## 2026-11-26. Price a common lapse by the stability actually lost

For the five-root gain comparison, the certificate integrates the recall advantage over the days before the review and bounds the negative derivative of log lapse strength at that review. Taking their ratio on outward-rounded cells gives the reward available per expected unit of reversed log strength. This is the quantity the calibrated continuation spends when its simulated strength is corrected. [Derivation](theory/49-planner-certificates-and-quitting-resolution.md#cap-exchange-tail) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26. Check the five-root gain comparison against observed grades

For note 49, Codex used the C2 probabilities of the grades actually observed to bound the cost a controller could foresee while a root went unreviewed. The numerical certificate also checks how much a matched review contracts an initial strength difference. In the two-root residual problem it combines that contraction with the recall lost while the single slot keeps serving one root. It verifies the resulting 7129 node-day threshold for the range of the bias and the 175 node-day bound at a capped state. [Derivation](theory/49-planner-certificates-and-quitting-resolution.md#cap-exchange-tail) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26. Require at least three rotating roots in the five-root gain comparison

Codex proved that two fully learned roots sharing one slot have a bias range below 1120 node-days. The certificate tracks the probability of each successful review as the roots reach the stability cap, then bounds the cost of matching the ages and the bias error from the remaining difficulty differences. Combined with the gain comparison in note 49, this rules out a maximizing five-root stationary component with only two rotating roots. The remaining comparisons must allow three or more roots to rotate. [Proof](theory/49-planner-certificates-and-quitting-resolution.md#two-root-bias-range) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26. Use the one-slot pair bias to price joint reviews

Codex located the maximum two-root bias at two fresh capped roots of anchor difficulty. The certificate bounds the expected deficit of reaching the age-zero, age-one pair and the effect of its residual difficulty, giving a bias range below 50 node-days. Charging a simultaneous review against this one-slot value proves that every pair must share review dates at positive lower expected frequency on L1. The certificate also checks the maximum surplus over a run of such reviews on three roots. [Proof](theory/49-planner-certificates-and-quitting-resolution.md#two-root-review-price) · [Numerical certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26: Book I's step builder and menu search after trace review 4

- **Decided by:** Claude (Book I thread), applying the rules named below
  to the findings of Book I's trace review 4
  (`content/euclid-book1/reviews/trace-review-4.md`).
- **What:**
  - *One name, one place* (`productions.py`, module docstring). The
    constructions, marks and points taken refuse to make a point where a
    point already is. Every production refuses one point given in two
    roles, by name or by place, unless its enunciation lets those letters
    fall together (`SHARE`). Rule implemented: §7.16 rule 12 (the check
    fails on inputs outside its ports) and the module's rule that facts
    are never assumed from the drawing. ~~A case where a construction would
    land on an existing point is a degenerate figure, kept out of the
    family's box by DOMAIN.md's "angles stop 1° short of a degenerate
    figure".~~ *(Superseded by [note 59](theory/59-degenerate-figures-resolution.md)
    D3 and [note 60](theory/60-degenerate-figures-names-resolution.md): a
    method meets its own coincidences, and a construction landing on a
    drawn point names it once.)*
  - *Ports are held whole* (`_held`, `expand`). The count of every port is
    held against the inputs, not only typed fact ports. Rule implemented:
    note 57 R3.
  - *The numeric guard allows exactly the rounding error*
    (`tools/trace.py`, `numeric`). Its tolerance is the bound on the error
    that rounding the stored points puts into each term of a fact, so a
    true fact never fails, however short its lines. Rule implemented: the
    guard is an independent oracle (note 56) that must not refuse a true
    step; it had refused true steps at the 1° end of a declared box.
  - *A fault is not a refusal* (`tools/menus.py`, `search`). A production
    refuses a binding only by an AssertionError; any other exception makes
    the menu incomplete. Rule implemented: note 57 R2.
  - *The last step's goal is what the check reads* (`tools/menus.py`,
    `productions.read_by_check`). Rule implemented: note 58 L1.
- **Why:** each change implements the named rule. None was made to let a
  stored trace pass: every refusal they produced was fixed in the inputs
  (a solver's step or a family's box).

## 2026-11-26. Distinguish the raw cap crossing from a confirmed common cap

For note 49, Codex bounded the cost of repeated near-threshold returns generated by a finite list of review histories after cooling at the cap. The proof uses the ratio of the two difficulty offsets during shared practice and counts the possible lapse before observing a proposed cap return. The numerical certificate evaluates the FSRS update before clipping. It verifies that a first Good after any lapse stays below the cap, and brackets a departure difficulty where two Goods just reach it. These margins determine which histories can require a private repair in the comparison. [Proof](theory/49-planner-certificates-and-quitting-resolution.md#cap-threshold-difficulty) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26: Book I's step builder after trace review 5

- **Decided by:** Claude (Book I thread), applying the rules named below
  to the findings of Book I's trace review 5
  (`content/euclid-book1/reviews/trace-review-5.md`).
- **What:**
  - *One name, one place, held everywhere.* The step builder
    (`tools/trace.py`) refuses any new point at the place of any drawn
    point; the replay (`figure_findings`, which `check.py` runs) reports
    one; ~~every construction refuses its new point at an input's place in
    the one held implementation that the builder, the search and the
    replay all call~~ *(superseded after review 6: a construction's point
    at a drawn place is accepted under that place's name only)*. Rule
    implemented: the decision after review 4 and note 56 §1 (one rule, one
    implementation).
  - *No step a learner does not take.* The builder refuses a join of a
    straight line already drawn, and a solver's trace is refused when it
    produces a line that no later step uses beyond its end. Lines are
    drawn only as far as a meeting point needs, after a recognition of
    where it lies. Rule implemented: note 15 §7.16 rule 1.
  - *Degenerate figures* are those of the item, never of a method (note
    59).
- **Why:** each change implements the named rule; every refusal it
  produced was fixed in the solvers' steps or the families' boxes.

## 2026-11-26. Test the five-root gain by returning to capped roots

For problem 49 Q2(b), Codex derived an exact comparison between the five-root gain and the gain from reserving daily reviews for capped roots. If they tie, some residual starts admit no gain from any finite-mean excursion that restores the caps, after accounting for the residual bias at return. If the five-root gain is higher, that improvement is unbounded from every residual start. The arithmetic certificate prices the extra review capacity and the recovery of capped roots using the C2 update. The comparison still requires identifying which case holds on L1. [Proof and empty-start consequence](theory/49-planner-certificates-and-quitting-resolution.md#capped-excursions) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26. Compare the two grades of a capped review on L1

For problem 49, Codex bounded the bias difference between review outcomes by assigning the same capped test to two independent roots and continuing with the more valuable outcome. At a five-root gain tie, this gives an alternative for exact memory preparation. If the common finite-age anchor is absent from the calibrated residual set, very late tests must recur even under ordinary grades. The cutoff is 8000 days for four residual roots and 12000 for three. The certificate checks the separate frequency bounds on paths of Goods using the C2 integral and lapse recovery price. [Proof](theory/49-planner-certificates-and-quitting-resolution.md#paired-cap-tests) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26. Test periodic review paths when joint preparation fails on L1

For problem 49, Codex proved that failure of joint preparation under a five-root gain tie has a finite periodic witness on the all-Good path. If just one root on that period receives reviews at positive age, each such review occurs after more than 231 million days and the residual bias varies by more than 230 million node-days. The certificate checks the age bound and the implied change in bias between two possible lapse outcomes. [Proof](theory/49-planner-certificates-and-quitting-resolution.md#periodic-cap-tests) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26: Book I's step builder after trace review 6

- **Decided by:** Claude (Book I thread), applying the rules named below
  to the findings of Book I's trace review 6
  (`content/euclid-book1/reviews/trace-review-6.md`).
- **What:**
  - *One test of one place* (`productions.same_place`, `place_of`,
    `named_once`). The productions, the step builder, the search and the
    replay use one tolerance and one function for "the same place". A
    construction whose point lands on a drawn point is accepted under that
    point's own name only, and refused under any other. Rule implemented:
    note 56 §1 and note 60.
  - *Meetings and feet at a drawn point are recognized.* `rec.meets` now
    also offers "at" each end of either line, and the new recognition
    `rec.foot` says where a construction's point will fall on a line
    (between its ends, beyond one, or at one). A meeting at a drawn point is that point.
    Rule implemented: note 59 D3 and note 15 §7.16 rule 1 (a decision
    records its options and the deciding feature).
  - *The replay holds the builder's refusals* (`figure_findings`,
    `dead_produces`). It reports a join of a line already drawn and a
    line produced that nothing uses beyond its end; the builder calls the
    same function, and refuses given points at one place. Rule
    implemented: note 56 (a check stays only as a reproduction of a
    construction).
  - *A family's letters for one place* (`families.json` "one_name";
    `productions._given_names`, `_constructed_names`). Where two of a
    family's given points fall together, the family names the place once;
    a point the family constructs is found by its declared place and
    keeps the name the trace gave it. The check and the last step's
    reader apply both. Rule implemented: note 60 E2.
- **Why:** each change implements the named rule. The coincidences the
  review found are now cases each method meets, inside the box.

## 2026-11-26. Price a shared pair of review slots on L1

For problem 49, Codex bounded the expected cost of keeping two roots when their joint allocation changes between one and two slots. Each one-slot day costs at most 0.00008050 node-days after accounting for recovery. The C2 five-root gain exceeds 4.9998434 nodes. A tie with the residual three- or four-root schedule requires every maximizing residual law to fill its slots on more than 62.37% of days. The five-root bias maximum from empty remains open. [Proof](theory/49-planner-certificates-and-quitting-resolution.md#shared-review-slots) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26. Distinguish a possible difficulty reset from one the scheduler actually reaches

For problem 49, Codex proved that the three- and four-root optimal review calendars both contain finite windows that would reset a tagged difficulty under successive lapses. The scheduler can change the calendar after seeing a grade. On the actual stochastic process a rotating label either resets or repeatedly holds a root of stability below 12 fresh for fourteen days. Under strict five-root gain separation, every calibrated policy returns in uniformly bounded mean time to one of those weak-root runs or to a finite set of exact memory states. Whether the reachable continuations attain the greatest bias remains open. [Proof](theory/49-planner-certificates-and-quitting-resolution.md#clamp-calendars) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26: Book I's step builder after trace review 7

- **Decided by:** Claude (Book I thread), applying the rules named below
  to the findings of Book I's trace review 7
  (`content/euclid-book1/reviews/trace-review-7.md`).
- **What:**
  - *Free points on a construction's line* (`productions.FREE_ON`,
    `free_place_ok`; `Trace.tool(at=)`; `solve.free_point`). A
    construction whose point only names the line it makes accepts that
    point anywhere on the line, and the solvers take it away from the
    figure and from the points they will mark. Rule implemented: note 61
    F3.
  - *Snapping* (`solve.SNAP`, applied where a solver is registered, and
    each family's constraints). A configuration within the angle margin
    of an exact relation among the givens is on it, and the relation is a
    stated datum, with case-dependent hypotheses where it adds one
    (`_case` with "else"). A degenerate set is left out with its margin.
    Rule implemented: note 61 F2, F4.
  - ~~*Only a construction names a drawn point once.*~~ A mark or a point
    taken is refused at any drawn place, in the builder and the replay.
    Rule implemented: note 60 and the decision after review 6. *(Since
    review 8 no step names a drawn point once: see "trace review 8
    applied".)*
  - *The replay checks inside suppositions* the refusals the builder makes
    there (`_builder_refusals`). Rule implemented: note 56.
- **Why:** each change implements the named rule. The bands the review
  found are gone because no configuration lies between a relation and its
  margin.

## 2026-11-26. Price lapse recovery when comparing five-root review calendars

For problem 49, Codex derived bounds on both the cost of an omitted slot and the recovery deficit incurred by a positive-age test. On unrestricted C2 benchmark L1 the certified gain exceeds 4.9998589 nodes per day. A scheduler that avoids every thirteen-test calendar capable of resetting difficulty loses at least 0.00000055 nodes per day. A scheduler can still react to observed grades by changing the dates, so this gain bound alone leaves the maximum bias from empty undetermined. [Proof](theory/49-planner-certificates-and-quitting-resolution.md#clamp-calendars) · [Certificate](theory/certificates/49-course-bounds.py)

## 2026-11-26. Charge a finite prefix against its best continuation on the same reporting clock

For problem 49, Codex proved that a finite bias supremum on L1 or L2 permits a policy that preserves the entire supremum through every finite prefix. The boundary value is evaluated on the distribution of the endpoint states because all branches contribute to the same reporting date. Attainment still requires the terminal average in (PL) to vanish. On L1 a day spent reviewing the sole fresh first root has a certified cost above 4.01452 node-days whenever the supremum is finite. Whether a gain-optimal policy attains a finite maximum bias from empty on L1 is still open. [Proof and interval check](theory/49-planner-certificates-and-quitting-resolution.md#prefix-bias)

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

## 2026-11-26. Price a capped lapse in the five-root gain comparison

For problem 49, Codex proved that every four-root maximizer with three review slots has more than 0.00000478 capped lapses per day. If adding the fifth root and fourth slot earns exactly one additional daily cap, the mean difficulty offset at those lapses must be below $2.3\times10^{-23}$. The tail estimate charges preparation only on days a fresh cap is omitted and permits review dates to depend on the grades. The actual maximizing law's mean and the existence of a finite bias maximum from empty are still open. [Proof and interval certificate](theory/49-planner-certificates-and-quitting-resolution.md#difficulty-at-cap-lapses)

## 2026-11-26. Count isolated capped omissions on the five-root benchmark

For problem 49, Codex bounded the cost per omitted review by integrating the recovery cost after a lapse on strength intervals. Combining that lower bound with the time the alternating pair spends below the cap proves that every gain-optimal L1 scheduler from empty, against each player, has more than 0.1854 isolated age-one cap tests per day in lower limiting expectation. Each occurs in three days of full slot use. On a course with a bounded Bellman bias, the waiting estimate applies from each calibrated history of this one-slot-short independent-root model. If the five-root gain comparison is strict, attainment can be tested at the physical states just after a lapse in this pattern. Attainment there remains open. [Proof and arithmetic certificate](theory/49-planner-certificates-and-quitting-resolution.md#isolated-cap-omissions)

## 2026-11-26. Bound stopped surplus through the first isolated capped lapse

On L1, Codex bounded expected reward above optimal gain by 5.312 node-days through any bounded stop up to the first isolated capped lapse, with an additional cost proportional to elapsed time. Every gain-optimal policy from empty sees these lapses infinitely often almost surely. The first-lapse recursion tests finiteness on physical post-lapse states and gives an explicit deadline error for each bounded terminal payment. The full bias maximum still depends on behavior across repeated returns. The interval check reproduces the endpoint, time and cross-grade price bounds from the C2 recovery calculation. [Proof](theory/49-planner-certificates-and-quitting-resolution.md#first-isolated-lapse)

## 2026-11-26. Locate capped lapses with four strong peers on L1

For problem 49, Codex proved that every gain-optimal L1 scheduler from empty revisits a state with one newly lapsed capped root and four peers of strength above 1215 days. The interval certificate prices the recovery of the lapsed root and sums the available reward on tests below the cap between consecutive lapses. A bounded reporting tree needs a positive-probability path to at least 32 such marks to earn positive expected excess from empty. This localizes the return calculation for maximum bias; the unrestricted limit remains open. [Proof and numerical bounds](theory/49-planner-certificates-and-quitting-resolution.md#strong-peers)

## 2026-11-26. Book I: trace review 8 applied

- **Who:** Claude, applying notes 61–63 to trace review 8
  (`content/euclid-book1/reviews/trace-review-8.md`, Response).
- **What:**
  - *Stated data* (`productions._case` "stated", `incident`,
    `_split_data`; `solve.stated`; `procedure/check.py`). A snapped
    incidence is a parameter of the problem ("on", written by the snap) and
    a given fact ["line", "AEB"]. `rec.on_line`, `rec.meets`, `rec.foot`
    and `rec.sector` read an exact relation only from such a datum (or the
    letters) and refuse a figure that shows one with no datum. `check.py`
    admits a positional fact as an input when it is a given. Rule
    implemented: note 61 F1–F2.
  - *Joint snaps* (`solve._frame_snap`, `OutsideBox`). Within the margin of
    two lines, the figure moves to their meeting only if it is within the
    margin; otherwise, or where the meeting is degenerate, the box leaves
    the configuration out. Rule implemented: note 62 G4.
  - *Witnesses* (`solve._bp_witness`, the perpendiculars' snap, the
    scalene margin measured on E). A relation is measured on every point
    a reading shows it through. ~~A narrow triangle of three drawn points
    shows the relation whose gap is its shortest side, so a reading counts
    for a relation only when that relation's gap is the side that makes it
    narrow.~~ Withdrawn: see "Book I: trace review 9 applied" (note 64
    J2–J3). Rule implemented: note 62 G3.
  - *Collapses* (families.json "collapse", `productions.collapse_gap`,
    `box_check`, `collapse_reading`). A family names the points whose
    falling on one line is its degenerate collapse; the box leaves out its
    margin by note 61 F4's measure, and a reading within the margin of a
    declared collapse, which no free choice avoids, leaves the
    configuration out. Rule implemented: note 60 E1, note 61 F4, note 63
    H4.
  - *Scale* (families.json "scale", `figure_scale`; `figure_findings`
    takes the family). Rule implemented: note 63 H5.
  - *No point named once* (`productions.new_place` replaces
    `named_once`; `Trace.tool` refuses a free point not placed by
    `free_point`). Rule implemented: note 61 F3.
  - Tests changed: the drawn-point tests now expect refusal, the meeting
    at a drawn point reads a datum, and the snaps' test covers the stated
    data, the foot at C and G4. Each change states the rule above.
- **Why:** each change implements the named rule. The reading check (note
  62 G2), run on sweeps of every family, found the relations and bands
  these declare.

## 2026-11-26. Compare the fifth root at consecutive cap losses

For problem 49, Codex certified the minimum recovery time in omitted unit-days. A cap lapse needs more than 2485 such days before the unit can cap again, even with the easiest difficulty and all subsequent grades Good. The five-root comparison uses that time to cool the spare. A gain tie now requires long four-root omissions with at least twelve realized peer lapses and 79 vacant-slot days before a potentially order-reversing lapse. The arithmetic check covers the recovery bound, the two intervention prices and the resulting frequency and difficulty bounds. The maximizing law's rates and the maximum bias from empty remain open. [Proof and certificate](theory/49-planner-certificates-and-quitting-resolution.md#cap-recovery-omissions)

## 2026-11-26. Count recent simultaneous caps in the low-budget bias comparison

For problem 49, Codex bounded the gain earned before two recently reviewed roots reach maximum stability together. The certificate charges each omitted review against the strength gained on success and the cost of recovery after a lapse. On L1 every gain-optimal schedule from empty has a fresh cap alongside a fresh or age-one cap on more than 0.29% of mornings in lower limiting expectation. The same stopping bound locates near-maximal bias states on the three- and four-root residual courses. [Proof and numerical certificate](theory/49-planner-certificates-and-quitting-resolution.md#recent-cap-pair)

## 2026-11-26. Book I: trace review 9 applied

- **Who:** Claude, applying note 64 to trace review 9
  (`content/euclid-book1/reviews/trace-review-9.md`, Response).
- **What:**
  - *One measure per form* (`productions.apart_deg`, `off_line_deg`,
    `bend_deg`; `collinear`, `side`, `collapse_gap`). Three points on one
    line are measured by the bend at the middle point, read on the shorter
    arm; a point on a line by its gap; two points by their distance. Nothing
    drawn enters a measure, so the drawn-line bookkeeping and
    `collapse_reading` are removed. The narrow-triangle rule of the review-8
    entry is withdrawn: note 64 J2–J3 replace it. Rule implemented: note 64
    J1–J3.
  - *Snaps* (`solve._frame_snap`, `_snap_iso`). A relation is measured by
    its own form, the point moves to the foot of its perpendicular in the
    figure, and a move over the margin, or a reading of points the statement
    fixes within the margin of a relation the figure is not near, leaves the
    configuration out. Rule implemented: note 64 J3–J4.
  - *Scale* (`figure_scale`, `scale_of`; families.json "scale" removed).
    Rule implemented: note 64 J5.
  - *No cut for a method* (`Trace.step`: every reading within the margin
    is refused; `no_common_segment` takes E off AC at right angles, and its
    box cut is withdrawn). Rule implemented: note 64 J6.
  - *The statement's incidences* (families.json hyp "lines";
    `Trace.__init__` states them as givens; `productions.given_lines`,
    `step_lines`, `add_line`; `collinear` refuses three named points on one
    line that no given, stated or constructed straight line holds;
    `incident` accepts a constructed line; `_family_check` compares
    straight lines by their points, their order being co-exact). Rule
    implemented: note 61 F1–F2.
  - *Menus* (`menus.search`): a rival is held to the trace's own checks, the
    reading check and the incidence check included. `ax.subst` refuses a
    positional fact. Rule implemented: note 62 G2, note 64 J6, note 57 R2.
  - *Unlogged readings* (`_I32_cor1` reads each corner's turn by `side`;
    `_meets` logs the angle between the two lines). A point's place on a
    circle is a construction's own check, not a reading. Rule implemented:
    note 64 J2.
  - *Recognitions settled by data*: a recognition opens a case split
    wherever the learner finds the case from the figure or the data (the
    diagonal, the centre, the secant's side). Where the statement's own
    names settle it (the vertex, which has the point's one name), none
    opens it. Rule implemented: §7.12 item 3, note 60 E2.
  - Tests: `test_one_measure_per_form`, `test_snap_moves_in_the_figure`,
    `test_incidence_needs_a_datum`; the corner test uses the scale of note
    64 J5. Each states the rule above.
- **Why:** each change implements the named rule.

## 2026-11-26. Book I: trace review 10 applied

- **Who:** Claude, applying note 65 to trace review 10
  (`content/euclid-book1/reviews/trace-review-10.md`, Response).
- **What:**
  - *The item's readings* (`productions.item_figure`, `item_readings`;
    `box_check` runs them for every family; `solve.ANSWER` holds the
    construction a statement fixes, from the given figure, for the one
    family whose answer is unique). `_bp_witness` is removed. Rule
    implemented: note 65 K1.
  - *No snap gated by a method* (`solve._snap_about`). Two given lines
    within the margin of one straight line are one, whatever the method;
    two pairs snap together; a line within the margin of two others is left
    out. The stated-line method takes the stated line wherever it falls
    round B. Rule implemented: note 65 K1, note 62 G4.
  - *One move measure* (`productions.snap_move`; `solve.FIGURE` gives each
    snapping family's given figure; the solver wrapper measures every
    snap's move on the points, after the best similarity, at the figure's
    scale). The foot snap's own check is removed in its favour, and
    `_snap_iso` takes `figure_scale` of the given figure. Rule
    implemented: note 65 K2, note 64 J4–J5.
  - *A method's reading is the method's* (`isosceles_equal_to_triangle`
    takes as its base the first side whose apex falls apart from the
    opposite corner, and its box cut is withdrawn;
    `bisect_parallelogram_from_point` takes the diagonal whose ends lie
    farther from the line through E and the centre). Rule implemented:
    note 64 J6, note 61 F3.
  - *Readings by what they ask* (`collinear(..., ask=)`: a reading of
    whether one point lies on the line of two others logs that point's
    gap; `on_ray`, `between`, `incident` and the line tests pass it;
    `rec.meets` logs each end's gap from the other line). Rule
    implemented: note 64 J2.
  - *The polygon's sides* (`exterior_angles_four_right`: every side at
    least a fifth of the longest). Rule implemented: note 65 K4.
  - *Family texts*: every family states the item's readings; the
    parallelogram's, the angles-about-a-point and the perpendiculars' snap
    texts and the isosceles answer's base choice are restated.
  - Tests: the shadowed test is renamed `test_builder_refuses_a_given_place`
    and its fixture states the line; `test_item_readings_are_the_items`,
    `test_one_move_measure`, `test_point_on_line_reads_the_gap`. Each
    states the rule above.
- **Why:** each change implements the named rule.

## 2026-11-26. Quantify the gain from a third rotating root

For problem 49, Codex used the two-root bias to price an exchange of fresh caps before a proposed omission. Counting the exercises between cap losses gives a certified three-root gain advantage above $7.9\times10^{-238}$ nodes. This supplies a finite bound from the model parameters on the three-root bias range and strengthens the necessary clustered-lapse rate for a five-root gain tie. The five-root maximum bias from empty remains open. [Proof, recursions and numerical certificate](theory/49-planner-certificates-and-quitting-resolution.md#priced-cap-loss)
## 2026-11-26: Grade 4 certificates: what the checks implement

- **Decided by:** Claude (grade 4 DAG thread), after translation reviews
  22 and 23, under the rule that a changed check names the rule it
  implements (note 56 §6).
- **What, and the rule each implements:**
  - `certify.py` refuses a family whose checker accepts every wrong
    answer near the right one, and also tries one far off (10r + 1): §7.18
    rule 1 (✓_G checks the source claim). The old perturbations (r ± 1)
    could not tell a range answer's checker from a vacuous one.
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
  - Declared ranges of givens are set to the draw's support: they
    describe it (`families.json` `ranges`); they are not parameters.
- **Why:** each old version let a family be recorded certified while a
  rule it names was unmet; the reviews found the cases.

## 2026-11-26 — Gain certificates for replayed review schedules

For problem 49, Codex derived the exact gain loss of an optimal independent-root schedule replayed from different memories. Only roots eventually reviewed daily can contribute. Their physical strengths on the daily tail determine the loss. The interval check enumerates all sixteen histories of a four-test C2 calendar because a single reversed lapse leaves the terminal cap probabilities undetermined. It also verifies the gain loss of the grade-based schedule from two initially capped roots. Whether the five-root optimal gain admits a daily root, and whether the greatest bias is attained from empty, remain open. [Proof and numerical certificate](theory/49-planner-certificates-and-quitting-resolution.md#daily-replay-gain)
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

## 2026-11-26 — At most two roots can stay on daily review on L2

For problem 49, Codex compared a feasible seven-slot rotation with a bound on what seventeen roots can earn in four slots. Holding the other three daily loses at least 0.000022176 nodes of gain. The outward interval certificate covers every protected strength, difficulty and integer review age. It supplies an explicit positive lower frequency for intervals in which eighteen distinct roots reach the cap under a gain-optimal policy from empty. Whether some policy attains a finite maximum bias remains open. [Proof and numerical certificate](theory/49-planner-certificates-and-quitting-resolution.md#twenty-root-rotation)

## 2026-11-26 — Pricing forecast errors during long omissions on five roots

For problem 49, Codex bounded unrestricted stopped reward on L1 by a finite constant plus any positive price times the expected number of wrong forecasts on three selected roots. The forecast asks whether one long omission will last through a specified age. Its answer can be recorded without altering the scheduler's actions. The certificate checks the trigger ages over the protected stability range. Any policy with bias above negative infinity at the optimal gain and summable expected forecast errors must produce cap-reaching strings on all five physical roots at positive lower frequency. Whether the unrestricted bias ceiling stays finite as the error price tends to zero, and whether the greatest bias is attained, remain open. [Proof and arithmetic](theory/49-planner-certificates-and-quitting-resolution.md#long-gap-forecast)

## 2026-11-26. Tools are the only write path (note 66)

**Who:** Claude, on Anthony's advice (offered as advice, not a ruling) that a
design should make the right thing easy and the wrong thing hard at once.

**What.** [Note 66](theory/66-tools-as-the-only-write-path-resolution.md)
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

## 2026-11-26 — The last root before full cap attainment

For problem 49, Codex bounded unrestricted stopped excess on L1 and L2 by a constant times the cube of the iterated logarithm of the horizon. Before all first caps, a separate bound charges only the last root's terminal precision. The interval certificate checks whether a root still at lesson strength can be prepared arbitrarily close to its first cap with probability bounded away from zero, using the actual lapse clip and two positive-age Goods. It can, so a bound for optimizing policies must account for the reward earned during preparation. [Proof and certificate](theory/49-planner-certificates-and-quitting-resolution.md#last-root-excess)

## 2026-11-26. Workflow changes follow docs/workflow-correction.md; one builder per tool

> **Superseded** by [decisions.md, "2026-11-30. Any thread may change a tool (note 92 C4)"](decisions.md#2026-11-30-any-thread-may-change-a-tool-note-92-c4) (2026-11-30). Only its one-builder-per-tool part no longer applies; workflow-correction.md and the rest of the entry stand.

**Who:** Claude, on Anthony's advice (offered as advice, not a ruling): the
workflow will keep being edited, so permanent meta-principles for correcting
it are needed, and each tool should have one responsible thread at a time,
built and then checked independently.

**What.** [`workflow-correction.md`](workflow-correction.md) holds the
principles W1–W11 and an eight-step procedure for any change to a stage,
tool, constructor, check, gate, guard, verifier, `CLAUDE.md` rule or the
research-ask construction. Each principle is derived from a failure this
project had (note 66 §1, the research-ask history), not from convention.
Grades of past and future workflow changes go in
[`reviews/workflow-changes.md`](reviews/workflow-changes.md); rule 12 is
graded there first. [`procedure/owners.json`](../procedure/owners.json)
names each tool's files and stages, its single builder thread and a separate
reviewer; the coordinator assigns. `procedure/verify.py` parses it (an input
parse: one tool per file and per stage, reviewer not the builder) and
`pipeline.py status` shows each stage's builder and reviewer.

**Why.** Rule 12 was a reaction written before measuring (W1); its tool was
never put on the path (W3); its edit clause guided and blocked nothing (W2,
W6). Builder and reviewer in one thread certify their own list (rule 3).

## 2026-11-26: Problem 49's draft results checked against its outcome table; nothing new applied

> **Superseded** by [decisions.md, "2026-11-26. Problem 49 answered: the high-budget planner row applies, Q2(b) selects note 46, quitting stays as applied"](decisions.md#2026-11-26-problem-49-answered-the-high-budget-planner-row-applies-q2b-selects-note-46-quitting-stays-as-applied) (2026-11-26). The text below no longer applies; follow the pointer.

**Who:** Claude, on Anthony's note that the researchers are still working
and have published substantial partial results.

**What was checked.** The research note
[`49-planner-certificates-and-quitting-resolution.md`](theory/49-planner-certificates-and-quitting-resolution.md)
as it stood at commit `c3a0992` (2026-11-26 14:09 UTC), a draft that may
still be revised. Every result added since the decision "Course guarantees
at and below the hold budget" (2026-11-25) was read against the outcome
table of [problem 49](theory/49-open-problem-planner-certificates-and-quitting.md)
§1, cell by cell as [`research-asks.md`](research-asks.md) A6 reads a
partial answer. Problem 49 is the only open research ask in the
[theory index](theory/README.md); note 14's pacing question is unposed.

| Part | State of the draft | Row | Action |
|---|---|---|---|
| Q1 | Ratios U/L above 10 on S1, H1, H2 (unchanged) | Q1 partial | Already applied 2026-11-25 |
| Q2(a) | Gaps 0.05, 0.20, 0.15 nodes (unchanged) | gap at most 1 node | Already applied 2026-11-25 |
| Q2(b) exists | A gain-optimal policy exists from empty | excludes "no gain-optimal policy" | none |
| Q2(b) finite | A finite-bias gain-optimal policy exists; the bias supremum is finite under fixed difficulty (the game's model) on either curve, and under the game's curve with varying difficulty; under C2 with varying difficulty only a growing bound (cube of the iterated logarithm on L1 and L2) | excludes "±∞ for every gain-optimal policy" and "all tie" | none |
| Q2(b) attained | Open, including on L1 under fixed difficulty; the note's own example outside C2 shows the gap is real | not determined | status quo |
| Q3 | Class-wide value one for every delay-blind policy (unchanged) | loss above 1% | Already applied 2026-11-25 |

**Result.** No row changes. The new results since 2026-11-25 (rotation
of at least three of five roots on L1 and eighteen of twenty on L2,
lapse-frequency and omission bounds, the iterated-logarithm growth bounds,
the attainment tests at recurrent states) all narrow Q2(b)'s attainment
cell without deciding it. By A6, a partial answer lands in the
no-decision row, so the status quo stands: the planner keeps δ = 1/180
provisional, uses the basket rotation below the hold budget, and the day
log reports the gain-loss bound and "equal-gain bias loss uncertified".
`game/src/core/course-schedule.ts`, `planner.ts` and `game.ts` already do
this; no code changed.

**Nothing was applied from the draft.** If a later revision of the note
changes any result in the table above, this check is redone from that
revision. The draft's new gain numbers on L1 (for example an optimal
five-root gain above 4.9998589) are lower bounds on g\*, not certified
gains of a stated rule for every DAG within C5. They tighten neither ḡ
nor the implemented rule's g_, so the day log's gain-loss bound is
unchanged.

## 2026-11-26. Notes, decisions, coverage, tool reviews, grades and status are written by tools (sweep T5, T6, T9-T12)

**Who:** Claude (thread 'Build tools that make right work easy'), assigned by the coordinator from the sweep in docs/audit-workflow-tools.md, following Anthony's advice that tools should make the right thing easy and the wrong thing hard.

**What.** Seven items of the sweep ([`audit-workflow-tools.md`](audit-workflow-tools.md) §4) are built. Each is a tool that guides and a refusal at the point of action (W2):

1. **Theory notes (T5).** `procedure/note.py new` is the one allocator of note numbers. It takes "Next free number", writes the skeleton and the index row, and moves the counter. `ask.py send` numbers through it. The guard refuses creating `docs/theory/NN-*.md` any other way, and refuses editing the counter. `verify.py` re-derives the index (rows, files, duplicate numbers, counter).
2. **Decisions (T6).** `procedure/decide.py add` writes an entry in one heading format, "## YYYY-MM-DD. Title", with **Who/What/Why**, and optionally **Governs** and **Supersedes**. It writes a banner pointing back in each superseded text, in the same run. The guard refuses adding, changing or removing a `decisions.md` heading by hand; body edits pass. `verify.py` reports a Supersedes target without its banner.
3. **Coverage (T9).** `verify.py` warns about tracked files under `content/`, `interfaces/src/`, `game/content/` and `docs/theory/certificates/` that no stage, kernel class or `procedure/coverage.json` glob claims.
4. **Tool reviews (T10).** `pipeline.py review-tool <tool> --verdict --file --by` binds the reviewer's verdict to the hashes of the tool's files. Only the reviewer that `owners.json` names may record it, never the builder. `pipeline.py tools` and `verify.py` show a built tool whose review is missing or no longer covers its files.
5. **Asks (T11).** `ask.py send` writes the researchers' snapshot to `/mnt/project-files/theory/` when that folder exists. `ask.py grade` files an answered ask in the grade table. It refuses C or D unless a changed line of `research-asks.md` or `ask.py` names the amended step. The guard refuses hand edits of the grade rows.
6. **Status (T12).** CLAUDE.md "Status of the work" carries a block generated by `pipeline.py status --write-claude`. `run`, `adopt`, `review` and `review-tool` refresh it. The guard refuses hand edits inside it, and `verify.py` warns when it is stale.
7. **Pipelines that are not a subject's** (for T7 and T8). `procedure/pipelines.json` names folders that hold a `pipeline.json` and a `ledger.json`. A stage may declare `"stdout"` (one command whose output goes to a declared output) and `"requires"` (programs; status and run say when one is missing, and `verify --full` skips the stage). `pipeline.py classify` adds a glob to a kernel class and needs a heading added in this commit. The two new pipelines join the subject class, and `pipelines.json` and `coverage.json` join the procedure class.
8. **Ownership.** A tool marked missing may name a stage that its builder has not declared yet, and a stage pattern may be a glob. Before this, `verify.py` refused every commit while the new assignments named stages still to be built.

**Why.** Measured first (W1), from the sweep's inventory. Note numbers were allocated by hand and collided (item 18). Decision headings come in four formats, and superseded text was banner-marked by hand or not at all (item 19). Nothing listed files that no stage owns (item 26). A tool review bound to nothing, so a reviewed tool could change silently (item 25). Snapshots and grades were manual steps of rule 11 (items 16, 17). The status in CLAUDE.md was hand-kept and drifted (item 24). T7 and T8 could not declare a pipeline outside `content/` (measured by the T7 thread: `pipeline.py` and `verify.py` hard-coded `content/<subject>/procedure/`).

Residual (W9). A shell write gets past the guard. `verify.py` catches the index, banners, the status block and coverage at commit; it does not catch a decisions heading typed in a shell, which only bypasses the format. The judgment parts (an entry's what and why, a review's verdict, an ask's finding) stay with their authors and reviewers. Coverage is a warning until the Book I legacy (S6), the research certificates (T7) and the game content (T8) are declared by their owners.

**Governs:** docs/theory numbering, docs/decisions.md entries and banners, procedure/coverage.json, procedure/tool-reviews.json, the research-question grade table, CLAUDE.md's status block, procedure/pipelines.json

## 2026-11-26. The DAG and the standard durations are built by shared stages (note 67)

**Who:** Claude, builder of dag-builder and durations (procedure/owners.json, assigned by the coordinator after Anthony's message on tool ownership)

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

**Why.** Builds items T7 and T8 of [`audit-workflow-tools.md`](audit-workflow-tools.md) §4, by the procedure of
[`workflow-correction.md`](workflow-correction.md). Governing rules: CLAUDE.md rule 12 (a
value the procedure determines is computed by the function that implements its rule, never
typed) and rule 13 / [note 66](theory/66-tools-as-the-only-write-path-resolution.md) §3 (one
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

Residual (W9): ~~the gate refuses when it runs; `verify --commit` reports a stale gate only as a
warning~~. Closed by the pipeline builder in `0441fc3`: under `verify --commit` a gate whose inputs
changed since its last run is an error, and the commit hooks run it. What remains is the allowlist itself,
whose entries are judgments the game-constants reviewer checks.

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

## 2026-11-26. A lesson item ends at a declared bound on refused commits; the bound's value is open

*Briefly superseded on 2026-12-01 by "No limits on tries or undo inside a lesson or walkthrough", then restored the same day by "A lesson ends after three tries at a step and waits for a later day".*

> **Superseded** by [decisions.md, "2026-11-26. A lesson item allows three tries at each commit site"](decisions.md#2026-11-26-a-lesson-item-allows-three-tries-at-each-commit-site) (2026-11-26). The text below no longer applies; follow the pointer.

**Who:** Claude (item compiler and gates thread), on the coordinator's assignment of session.ts

**What.** - The session (`interfaces/src/engine/session.ts`) takes a declared bound N
  on refused commits per item (`Item.refusedCap`) and ends the item, failed,
  at the N-th refusal in a lesson or guided session. The compiler passes it
  through and publishes it as `cap.refused_in_lesson`.
- No item declares N yet: its value is open (theory/68 §4), so
  `cap.refused_in_lesson` stays null and `procedure/durations.py` keeps
  refusing, as note 44 requires.
- `session.ts` joins `owners.json` (tool `session`), builder the item
  compiler and gates thread, assigned by the coordinator.

**Why.** Note 44 item 4 needs every execution finite and says the bound is part of
the declared task specification; rule 8 forbids committing a step for the
player, so reaching the bound can only end the item (theory/68 §1). Note 42's
certificate holds for any N, and nothing in the repository prices the
learning value of a retry against its time, so the value is left open
rather than chosen from the cost side alone (theory/68 §2).

**Governs:** interfaces/src/engine/session.ts; theory/68

## 2026-11-26. Tool reviews 1 answered: git hooks are the commit gate; blessings name their licence; asks can be built

**Who:** Claude (thread 'Build tools that make right work easy', builder of pipeline, ask-builder, theory-notes, decisions), answering the reviews by the thread 'Review the pipeline and records tools'.

**What.** The first independent reviews of four tools ([pipeline](reviews/tools/pipeline-review-1.md) and [ask-builder](reviews/tools/ask-builder-review-1.md) failed; [theory-notes](reviews/tools/theory-notes-review-1.md) and [decisions](reviews/tools/decisions-review-1.md) passed, with findings) are answered at the step that let each failure through (W5):

1. **The commit gate is git's, not the editor's** (pipeline F1, F2). `procedure/githooks` holds pre-commit, pre-merge-commit, pre-push and post-commit hooks that run `procedure/hooks/git_gate.py`. Every procedure tool installs them by setting `core.hooksPath`. Commit and merge verify the staged tree, not the working tree, with HEAD's verifier. Push verifies the pushed commit with the remote's verifier, against the remote's commit (`VERIFY_BASE`), which catches cherry-picks, reverts and rebases. The editor guard's own commit check is removed.
2. **A run sees writes anywhere in the repository** (F3). The snapshot covers every file that differs from HEAD, ~~and a refused run undoes the stray writes that git can restore~~ (superseded: a refused run lists them and touches nothing, decision 2026-11-26 "A refused stage run lists stray changes and never undoes them").
3. **Records are not what a tool review binds** (F4). `kernel.json` and `tool-reviews.json` are left out of a tool's reviewed files.
4. **Reasons for a blessing** (F5, F6; decisions F3). A file reason must be a governing file (a review or a theory note), never the blessed file itself. A heading reason must name the file on the entry's **Licenses:** line (`decide.py add --licenses`). `bless` refuses otherwise, and `verify --commit` checks every new blessing.
5. **Reviews name their reviewer** (F7). `pipeline.py review` takes `--by` and refuses the builder of the reviewed stages' tool.
6. **Coverage** (F8). A stage's inputs no longer claim a file. The derived Book I domain files are excluded from the chosen inputs.
7. **A stale gate refuses the commit.** Asked by the game-constants thread: under `--commit`, a stage with `gate: true` whose inputs changed since it passed is an error.
8. **Asks** (ask-builder F1–F6).
   - `set` no longer crashes, and the tests now run the commands.
   - A6 refuses an unknown whose two sides select the same option.
   - A2 requires a model input and refuses a source note whose index status is in flight.
   - The snapshot is written after the commit on main, not by `send`.
   - `grade` refuses a note that is not an answered question. A regrade needs `--reason`, which is recorded. C or D needs a change inside the named step's section of `research-asks.md` or its parser in `ask.py`.
   - `verify` applies the A8 freeze to every sent ask.
9. **Decisions** (F1, F2). The banner check looks under the named heading. `verify --commit` refuses a heading added since HEAD that does not have `decide.py`'s format.
10. **A glob in owners.json names its stages' owner** (research-certificates review 1, F2): `owner_of_stage` matches globs, as `check_owners` does.
11. **Kernel classes.** Added `procedure/githooks/*`, plus `interfaces/scripts/*.ts` and `interfaces/src/engine/*.ts` at the item-compiler builder's request.

**Why.** The reviews measured each defect by reproducing it (W1). The commit check never ran in this project's threads: five commits on main failed their HEAD's verifier. The one tool for asks could not build an ask.

Residual, restated in note 66 §4:
- `--no-verify` skips the git hooks.
- A clone where no procedure tool has run has no hooks.
- A pushed range is verified at its tip only.
- The editor guard still binds only sessions started in the repository. Its refusals that `verify` does not repeat (the grade rows, the counter's value, the status block, which `verify` only warns about) hold only there.
- `owners.json` is not kernel. Who reviews is the coordinator's assignment, and a thread could rename itself into it; the review file and the commit log show who did.
- An undeclared read leaves a stage "current" (pipeline F9). Only `verify --full` shows its effect.
- Two branches can both allocate the same note number (theory-notes F1). The push gate refuses the second push, not the second allocation.
- A thin decision entry still licenses whatever it names. Judgment stays with the review.

**Governs:** the commit and push gates, kernel blessings, tool and content reviews, research asks, decisions.md entries

**Licenses:** `procedure/*.py`, `procedure/hooks/*.py`, `procedure/tests/*.py`, `procedure/coverage.json`, `procedure/githooks/*`, `interfaces/scripts/*.ts`, `interfaces/src/engine/*.ts`

## 2026-11-26. Game constants: values tied to the certificate they claim, sources read (review 1 fixes)

**Who:** Claude, the "Generate game constants from research" thread (builder of game-constants), applying game-constants review 1 (F2, F3, F5) under CLAUDE.md rule 12 and W5

**What.** The fixes for review 1 of game-constants (`docs/reviews/tools/game-constants-review-1.md`):

- **F2. Values are now checked against what the certificate certifies.** `game/tools/constants.py`
  reads `verify_game_exponent` in `docs/theory/certificates/49-course-bounds.py` (parsed, not
  run). From it the tool takes the floor, the cap, the certificate's own stage-length rule,
  the block length and the exponent e in the claim "product < 2^e". The stage refuses unless
  the game's floor and cap are the same, every stage length matches, the block is the same,
  and 2 × success bits = e. The research stage being current means that source ran and its
  assertion held. The certificate script is left untouched. The review's experiment (floor
  1/2000) is now refused, and that refusal is a test.
- **F3. Sourced values are read, not copied.** W, FACT, DECAY, DIFF, S_MAX and RHO now name
  the module-level binding they read from `sim/mastery_sim.py` (`"read"`). Only literal
  arithmetic is evaluated. The file is a declared input of the stage, so editing it makes the
  stage stale. The stub's minutes now cite README choice 10, and the cost ratio cites its
  decisions heading (F5).
- **F4.** The literals gate (entry "Core modules type no number outside the generated
  constants") moved the 7-day window into `RECENT_DAYS`.
- **sim/.** `procedure/coverage.json` gets a `sim/` root: scripts as code, `README.md` as a
  document, `results/` frozen.
- `game-constants` is `partial` until F1 lands (the constructor, gate and tests join a kernel
  class, which is the pipeline builder's change) and the re-review passes.

**Why.** Review 1 failed the tool for F1 and F2. Under F2 a derived value could leave the certificate
that the decision named as its oracle, and nothing would notice. W5 says to fix the step that
let this through. That step is the generator, which never compared its result with the
certificate's claim. It now refuses instead. W9 residual: the reader knows the present shape of
`verify_game_exponent`. If the research changes that shape, the stage refuses ("no longer has
the shape this reader knows") until the reader is updated with a decision.

**Governs:** game/tools/constants.py; game/constants.inputs.json; game/pipeline.json; procedure/coverage.json (sim/ root)

**Licenses:** `game/pipeline.json`, `procedure/coverage.json`, `game/tools/*.py`

## 2026-11-26. game/tools constructors and gates are kernel (subject class)

**Who:** Claude (builder of the pipeline tool), at the request of the game-constants builder after game-constants review 1, F1.

**What.** Add `game/tools/*.py` (the constants constructor, the literals gate and their test) to the kernel's subject class, like each subject's `productions.py` and `pipeline.json`. A change to them is blessed with a decision or a governing file. Their current versions are blessed under this entry.

**Why.** Game-constants review 1, F1 (blocking): how a research result becomes a game constant could change with no record (W7). Subject class, not procedure, because each one is the constructor or gate of one pipeline (the game's).

**Governs:** procedure/kernel.json classes; game/tools/*.py

**Licenses:** `game/tools/*.py`

## 2026-11-26. A CI check verifies every push to main; licences name files

> **Superseded** by [decisions.md, "2026-11-30. The push gate runs the test suites; there is no CI"](decisions.md#2026-11-30-the-push-gate-runs-the-test-suites-there-is-no-ci) (2026-11-30). The text below no longer applies; follow the pointer. Only its CI check (item 1) is withdrawn: its other items, including that a licence names files, stand.

**Who:** Claude (builder of the pipeline tool), on the coordinator's request after tool reviews 2.

**What.** The three residuals of the second tool reviews ([pipeline](reviews/tools/pipeline-review-2.md), [ask-builder](reviews/tools/ask-builder-review-2.md)), all passed, are answered:

1. **A gate independent of clones (R1).** `.github/workflows/verify.yml` runs on every push to main. It first runs the verifier as it was before the push, with `--commit` against that commit, which is the pre-push judgment for pushes made where no hook ran. It then runs `verify.py --full`. The workflow joins the kernel's procedure class. `verify --full`'s clean export links installed `node_modules`, the toolchain, so npm stages rebuild there.
2. **Licences name files (R2).** `decide.py add --licenses` refuses `**`, a bare `*` and a name without an extension. `verify.licenses` ignores such a pattern in an existing entry.
3. **`--amends` (ask R1).** It is stated in `research-asks.md` as a judgment residual: the tool checks where the change lies, not that it repairs the step.

**Why.** The reviewer reproduced each residual (W1). Residuals of this change (W9):
- CI reports a failure after the push: it marks main red but cannot unpush. Nothing makes a thread look at it, beyond the next `verify` run, which shows the same errors.
- A branch protection rule that requires the check would refuse the direct pushes to main that CLAUDE.md prescribes. This session's GitHub access also cannot set one, so none is set.
- The julia stages are skipped in CI (`requires`).

**Governs:** .github/workflows/verify.yml; decide.py --licenses; procedure/verify.py

**Licenses:** `.github/workflows/verify.yml`, `procedure/verify.py`, `procedure/decide.py`, `procedure/tests/test_decide.py`

## 2026-11-26. dag.py refuses every containment cycle, binds givens by identity, and certifies its realization search (review 1 of dag-builder)

**Who:** Claude, builder of dag-builder (procedure/owners.json), on review 1's findings

**What.** procedure/dag.py: (F1) every cycle of distinct nodes is refused (§7.13 item 2; note 35 L2); the merge of mutually containing families is removed, since an alias needs a declared registry equivalence (L1). (F2) a call binds each provider given to one host carrier across all its uses (binding identity, §7.18 rule 3; L1 'wiring'). (F3) the realization search is certified: its result is L1's least feasible tuple only when every passed-over realization is refuted alone, tested at the largest mastered set any choice could give; otherwise it refuses as coupled. Refusals of exhausted families are worded as claims about the bank's compiled problems, not the registry (§7.14 item 1). Note 67 C2, C4, C5 and §6 amended to match.

**Why.** Review 1 (docs/reviews/tools/dag-builder-and-durations-review-1.md) failed dag-builder on F1-F3 and F6: the merge reinterpreted a construction error, the call test lost binding identity, and the greedy search was claimed equal to L1's without proof.

**Governs:** procedure/dag.py; note 67

**Licenses:** `procedure/dag.py`, `procedure/tests/test_dag.py`

## 2026-11-26. A stage's guard requires only the stages before it

**Who:** Claude (builder of procedure-p and the pipeline tool), at the dag-builder thread's report (note 67 §6).

**What.** `pipeline.py run` and the clean rebuild in `verify.py` give each command the id of the stage being run (`PIPELINE_STAGE`). `guard.provenance_findings` then counts only the stages before that one in the subject's order. Called outside a run, it still counts every stage.

**Why.** Note 15 §7.16's order of work makes a stage depend on the stages before it, not on itself. The guard counted the calling stage too, so `procedure/dag.py`, which calls `require_procedure_p` first (note 67 C11), would refuse its own first run and every rerun. Reported by the dag-builder thread, which cannot change guard.py (W8).

**Governs:** procedure/guard.py; procedure/pipeline.py run

**Licenses:** `procedure/guard.py`, `procedure/pipeline.py`, `procedure/verify.py`, `procedure/tests/test_pipeline.py`, `procedure/tests/test_guard.py`

## 2026-11-26. CI installs Julia and requires every recorded stage to rebuild

> **Superseded** by [decisions.md, "2026-11-30. The push gate runs the test suites; there is no CI"](decisions.md#2026-11-30-the-push-gate-runs-the-test-suites-there-is-no-ci) (2026-11-30). The text below no longer applies; follow the pointer.

**Who:** Claude (builder of the pipeline tool), answering pipeline review 3, F1.

**What.** The verify workflow installs Julia 1.10 (julia-actions/setup-julia), the version the certificates' stdlib-only scripts use, and runs `verify --full` with `VERIFY_REQUIRE_ALL=1`. Under that variable a stage whose `requires` is missing is an error, not a warning, so CI cannot pass while skipping a stage.

**Why.** Review 3 measured that CI warned on the 8 Julia research stages and never rebuilt them, so their recorded outputs were never reproduced by any gate (W3, W4).

**Licenses:** `.github/workflows/verify.yml`, `procedure/verify.py`

## 2026-11-26. Compiled items lay out their givens on the family's carriers and run on one catalog

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 1 of item-compiler and gates

**What.** compileItem lays out each given, and each component of a given that a step reads, on the published carrier template the subject's kit assigns it under the family's layout_id (note 15 §7.18 rule 10), and each committed result on the published carrier the kit assigns the step's commit template; it refuses a family with no layout_id or an unpublished carrier. A commit's operands are the carriers of its inputs, a given's component included. A product carrier shows the value as the trace stores it. The interfaces stage emits CATALOG, one catalog for all of a subject's items (mergeCatalogs: each move kind dispatches on the state's item to that item's compiled spec), as the game's content contract and audit T1 name; the gates stage runs every gate on CATALOG, the catalog the game runs.

**Why.** Review 1 (docs/reviews/tools/item-compiler-and-gates-review-1.md) F1: G12 failed on every compiled item because compile.ts showed every given under the template 'given', so §7.18 rule 10's layout was not compiled; F2: index.ts exported CATALOGS where game/src/content/load.ts reads CATALOG. Measured with a stand-in kit on grade 4's first 60 bank problems: the 52 that compile (the rest lack a translated step type) give 24 of 24 exhausted items passing G12 on the merged catalog, which also fixed operands of products whose sig contains '#'.

**Governs:** interfaces/src/engine/compile.ts

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/types.ts`, `interfaces/src/engine/compile.test.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/scripts/run_gates.ts`

## 2026-11-26. A lesson item allows three tries at each commit site

*Briefly superseded on 2026-12-01 by "No limits on tries or undo inside a lesson or walkthrough", then restored the same day by "A lesson ends after three tries at a step and waits for a later day".*

**Who:** Claude (thread: Build the item compiler and gates stages), owner of session.ts, by theory/68 §5

**What.** In a lesson or guided session the third refusal at one commit site ends the item, failed, and the corrective walk follows (Item.refusedPerSite = 2; a compiled item's site is the trace step its commit tries; in a guided walk, the directed step). A compiled item publishes cap.refused_per_site = 2 and cap.refused_in_lesson = 2s + 1, s its longest route's commits. Tests are unchanged.

**Why.** Theory 68 §5: the declared range sourced from Attali 2015, Schwerter, Wortha and Gerjets 2022 and Kortemeyer 2014 (encoding rises with a second try, may with a third, gains nothing from a fourth at the same site) separates the options under minimax regret in bias, attained only at three tries per site. Ask construction A4's second exit: decide, no ask sent.

**Governs:** interfaces/src/engine/session.ts

**Supersedes:** `docs/decisions.md#2026-11-26. A lesson item ends at a declared bound on refused commits; the bound's value is open`

**Licenses:** `interfaces/src/engine/session.ts`, `interfaces/src/engine/types.ts`, `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`, `interfaces/scripts/compile_items.ts`

## 2026-11-26. Durations price refusals at the sites the session offers, under its per-site cap (theory 68 §5; note 67 §4)

*Briefly superseded on 2026-12-01 by "No limits on tries or undo inside a lesson or walkthrough", then restored the same day by "A lesson ends after three tries at a step and waits for a later day".*

> **Superseded** by [decisions.md, "2026-11-30. Durations price each mode as the engine runs it, and refuse unbounded items (durations review 2)"](decisions.md#2026-11-30-durations-price-each-mode-as-the-engine-runs-it-and-refuse-unbounded-items-durations-review-2) (2026-11-30). The text below no longer applies; follow the pointer.

**Who:** Claude, builder of durations (procedure/owners.json)

**What.** procedure/durations.py reads cap.refused_per_site and cap.refused_in_lesson. An item's longest execution along method m refuses, up to the per-site cap each, the sites the session offers along m (m's steps, and another method's step whose dependencies are shared steps while that method is alive), dearest first, within refused_in_lesson; an item ended by one more refusal is bounded by completing m with the dearest site refused once more in place of m's cheapest commit. Feedback lines are counted per refusal. Note 67 §4 amended.

**Why.** The session now enforces three tries per commit site (decision 'A lesson item allows three tries at each commit site', theory 68 §5). Pricing every refusal at the item's dearest step overstated U, which note 44 sets as the exact maximum payable time, and so widened every spread.

**Governs:** procedure/durations.py; note 67 §4

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-11-26. G10 matches a commit to a trace step only if it acts on that step's givens

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 2 of item-compiler and gates

**What.** The route search records, for each commit, the givens it acts on (the origins of its operand carriers on the item's display, where the item has a display and the move declares operands). G10's matcher (conformance.ts matchRoute) realizes a trace step by a commit only if the commit's givens are the step's givens. G12 binds each commit to the step it realizes with givens; only when no trace matches that way does it fall back to rule, result and consumption, so a commit on the wrong givens is still reported as a binding failure.

**Why.** Review 2 (docs/reviews/tools/item-compiler-and-gates-review-2.md) finding 1: matchRoute ignored which givens a step reads, so where two methods apply one rule with one result to different givens, G12 checked a route against the other method's step (6 of 167 items failed) and G10 could pass a route that applies a step to the wrong givens, contrary to §7.16 rule 5 and §7.18 rule 7a (binding identity). Measured with the reviewer's stand-in kit on grade 4's whole bank: 247 of 247 exhausted items pass G10 and G12.

**Governs:** interfaces/src/engine/conformance.ts

**Licenses:** `interfaces/src/engine/conformance.ts`, `interfaces/src/engine/enumerate.ts`, `interfaces/src/engine/presentation.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-11-26. A kit's responses at a step are asked per trace occurrence

**Who:** Claude (thread: Build the item compiler and gates stages), at the request of the grade 4 thread

**What.** TemplateKit.responses receives the trace step it poses (bank problem, trace index, trace step id). A compiled step shared by several traces is asked once per occurrence, and the compiler refuses the item if the answers (size and listed responses) differ.

**Why.** Note 56 §5 item 5: the kit's language is the one definition the translate tool counts with. translate.py's counts depend on what the trace has shown before the step (copy, ord.next), not on the step's inputs alone, so the kit can read the record's per-step counts only if it knows which trace step it is posing. One commit must have one language, so disagreeing occurrences are refused rather than picked.

**Governs:** interfaces/src/engine/compile.ts

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-11-26. A compiled move names its step by an opaque key

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 1 F4

**What.** A compiled item's moves carry the step as an opaque key (c0, c1, ...) in args[0], not the step's sig, which contains the step's result. The compiler maps the key back to the step; items.json records each step's key beside its sig, and the gates stage maps routes back to sigs for routes.json.

**Why.** Review 1 F4: every offer's args[0] held the correct result before the commit, which a kit that rendered or keyed on it would preview, against §7.18 rule 7(c) (no preview of a product before commit). With an opaque key no offer carries the result. The direction text half of F4 stays open: no stored source gives a step's rule in player words for every production.

**Governs:** interfaces/src/engine/compile.ts

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/scripts/run_gates.ts`

## 2026-11-26. Julia certificate stages pin OpenBLAS threads and kernel (research-certificates review 2)

**Who:** Claude, the "Generate game constants from research" thread (builder of research-certificates), applying research-certificates review 2 under note 66 §3 (a clean rebuild must reproduce the stored outputs)

**What.** - Every Julia stage in `docs/theory/certificates/pipeline.json` now runs as
  `env OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Prescott julia --startup-file=no <script>`.
  Each transcript was rerun under that command and recorded. The scripts are unchanged.
- ~~CI must use the same Julia patch version the transcripts were recorded with, 1.10.5.~~
  Measured on CI (run 17, at `3089015`): with the OpenBLAS pins, Julia 1.10.14 reproduces all
  eight Julia transcripts recorded here under 1.10.5. CI pins 1.10.14 (decision "CI pins Julia
  1.10.14"; 1.10.5 cannot run on the runner).

**Why.** Research-certificates review 2 (`docs/reviews/tools/research-certificates-review-2.md`) and CI
run 45845330571 found that three transcripts differ on CI: fsrs-average-gain, fsrs-high-price
and fsrs-stopped-comparison.

Measured here (W1): `fsrs_average_gain.jl` gives a different transcript with
OPENBLAS_NUM_THREADS=1 than with 2. `OPENBLAS_CORETYPE=Haswell` changes all three transcripts.
The three scripts print floats from sparse solves (`\`), which go through OpenBLAS, so the
printed last digits depend on the thread count and on the kernel OpenBLAS picks for the CPU.
The certified claims are the scripts' assertions, and those hold either way.

The review offered three options:
- Printing only outward-rounded values would mean editing the research scripts, which stay
  untouched inputs.
- Declaring the stages non-reproducible would drop the comparison.

So the stage takes option (2) and pins the platform. One thread, plus the generic x86-64
kernel that every x86-64 CPU runs, makes the BLAS arithmetic identical across machines. Julia
itself contracts no FMA without an explicit `muladd`.

Residual (W9): a non-x86 runner, or another Julia patch version, could still print different
digits. If CI differs after the pin, these three stages become `"reproducible": false`, with
this entry amended.

**Governs:** docs/theory/certificates/pipeline.json

**Licenses:** `docs/theory/certificates/pipeline.json`

## 2026-11-26. dag.py reads declared registry equivalences from the translation record (note 35 L1; note 67 C5)

**Who:** Claude (dag-builder thread)

**What.** The dag stage reads translation.json families[F].same_task = G (with a non-empty why) as the subject's declared registry equivalence: F and G are one problem class, one node whose realizations are both families' compiled items, both families listed on it. Equivalences naming an absent family, the family itself, or a chain are refused. Grade 4's dag stage takes translation.json as an input.

**Why.** Note 35 L1 allows aliases only under declared registry equivalences, and the builder refuses every cycle (review 1 F1). The grade 4 subject has a pair it judges one task and proposed this key; the builder needs a declared place to read it from so the alias is the subject's declaration, never the tool's inference.

**Governs:** procedure/dag.py; note 67 C5

**Licenses:** `procedure/dag.py`, `procedure/tests/test_dag.py`, `content/grade4/procedure/pipeline.json`

## 2026-11-26. CI pins Julia 1.10.5

> **Superseded** by [decisions.md, "2026-11-26. CI pins Julia 1.10.14, which runs on the runner and reproduces the transcripts"](decisions.md#2026-11-26-ci-pins-julia-11014-which-runs-on-the-runner-and-reproduces-the-transcripts) (2026-11-26). The text below no longer applies; follow the pointer.

**Who:** Claude (builder of the pipeline tool), at the research-certificates builder's request.

**What.** The verify workflow installs Julia 1.10.5, the exact patch release the research transcripts were recorded with, instead of the latest 1.10.

**Why.** The transcripts print floats from sparse solves, and their last digits depend on the BLAS build and kernel. The research stages now pin the OpenBLAS threads and kernel (decision 'Julia certificate stages pin OpenBLAS threads and kernel (research-certificates review 2)'). A floating minor version could change the bundled OpenBLAS under them, so the CI rebuild would no longer match.

**Licenses:** `.github/workflows/verify.yml`

## 2026-11-26. CI pins Julia 1.10.14, which runs on the runner and reproduces the transcripts

> **Superseded** by [decisions.md, "2026-11-30. The push gate runs the test suites; there is no CI"](decisions.md#2026-11-30-the-push-gate-runs-the-test-suites-there-is-no-ci) (2026-11-30). The text below no longer applies; follow the pointer.

**Who:** Claude (builder of the pipeline tool), from CI runs 17 and 18

**What.** The verify workflow installs Julia 1.10.14 instead of 1.10.5.

**Why.** Measured (W1): CI run 18 (877e04d), pinned to 1.10.5, failed before any check ran. `julia --version` stopped with "libopenlibm.so: cannot enable executable stack as shared object requires: Invalid argument": the runner image refuses the executable stack that 1.10.5 ships with. CI run 17 (3089015) resolved "1.10" to 1.10.14 with the OpenBLAS thread and kernel pin. Its `verify.py --full` under VERIFY_REQUIRE_ALL=1 rebuilt every recorded stage, the three research transcripts that had differed included, with 0 errors. So 1.10.14 is a patch that both runs and reproduces. Pinning it keeps the reason of the superseded entry (a floating patch could change the bundled OpenBLAS) without the version that cannot start.

Residual (W9): a runner image change could break 1.10.14 the same way. That shows as a setup failure, not a silent mismatch.

**Supersedes:** `docs/decisions.md#2026-11-26. CI pins Julia 1.10.5`

**Licenses:** `.github/workflows/verify.yml`

## 2026-11-26. G2 looks for the session mode, not the gesture

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 1 F1; Anthony cleared gate edits while the tool is incomplete (2026-11-26 15:44)

**What.** G2's source test removes the two forms of the step type's gesture before it looks for a mode: the MoveSpec field declared as an object key (mode:, typed drag or entry) and a read of the translation record's field (types[...].mode). It then fails a module source on any other word mode, the session's Mode type, a Session, or a mode's name (lesson, test, guide) in quotes. compile.ts names the gesture only in those two forms.

**Why.** Review 1 F1: G2 failed on every compiled item because its pattern matched the gesture field. G2 implements brainstorm 08 §2 G2 (mode blindness): a module must not be able to see whether the session is a lesson, a test or a guided walk. The gesture is fixed per step type by the translation record (§7.18 rule 7d) and is the same in every session mode, so naming it reveals nothing. The narrowed test still refuses every way a module can learn the session mode: from the session object (Session, its Mode type, or a .mode read off anything other than the record's types), or by comparing against a mode's name; a move function that takes a mode argument is caught by the arity check, and any behaviour that differs between lesson and test by the random-walk property test, both unchanged. gates.test.ts plants each leak (a mode read off a context, a bare mode variable, a mode name in a ternary inside the gesture key, the Mode type, a Session) and the two gesture forms. Measured: compile.ts passes; 40 of 40 grade 4 items pass G2 on the merged catalog with a stand-in kit.

**Governs:** interfaces/src/engine/gates.ts

**Licenses:** `interfaces/src/engine/gates.ts`, `interfaces/src/engine/gates.test.ts`, `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-11-26. G2 exempts only the gesture's whole forms

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 3 of item-compiler and gates

**What.** G2's source test removes a mode: key only with a gesture's value: the record read mode: tr.types[<identifier>].mode, or a drag/entry literal or union (mode: "drag", mode?: "drag" | "entry"). A mode: key with any other value is a mode reference and fails, as do every other mode, Mode, Session and quoted mode name. This narrows the exemption of "G2 looks for the session mode, not the gesture".

**Why.** Review 3 (docs/reviews/tools/item-compiler-and-gates-review-3.md): deleting every mode: key let const { mode: m } = ctx and { mode: currentSessionMode() } pass, leaks the earlier pattern caught. Exempting only the whole gesture forms restores them; gates.test.ts plants both, plus a record read beside a ctx.mode read, and compile.ts still passes.

**Governs:** interfaces/src/engine/gates.ts

**Licenses:** `interfaces/src/engine/gates.ts`, `interfaces/src/engine/gates.test.ts`

## 2026-11-26. Compiled items take their offers from the display; until then the gate report says so

**Who:** Claude (thread: Build the item compiler and gates stages), by theory/69 on tool review 1 F3

**What.** Theory 69 §4 is the rule for compiled items. Offers come from the display: every legal binding of visible carriers to a step type's ports, each with every response of its template. The verdict alone uses the traces, and an untraced but production-correct act is refused there (§7.16 rule 11). A wrong act sets the product it expresses: kept in a test, shown then refused in a lesson. The counts and the route search cover that space. The compiler follows it once port sorts, a production evaluator and the templates' pick and drop laws exist as data (theory 69 §5). Until then the gates stage's report.md states that G10, G12 and G14 ran on the trace-restricted move space.

**Why.** Review 1 F3: the compiled item bound each offer's operands to a trace step and set no product on a wrong act, against §7.18 rule 7(b) and (c). Theory 69 settles the apparent conflict with §7.16 rule 11 (refusal is a verdict, not a guard on the offer) and finds the inputs the construction needs. Reporting the residual where each gate reports is W9.

**Governs:** interfaces/scripts/run_gates.ts

**Licenses:** `interfaces/scripts/run_gates.ts`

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

**Licenses:** `procedure/construct.py`, `procedure/check.py`, `procedure/tests/test_check.py`, `procedure/tests/test_construct.py`

## 2026-11-26. Book I: trace review 11 applied

**Who:** Claude, applying notes 70 and 71 to trace review 11 (content/euclid-book1/reviews/trace-review-11.md, Response)

**What.** - *The item's figure* (`productions.statement_figure`, `construct_point`; every family declares `figure` with `named`, `draws` and `extents`): the box reads the givens, the points the conclusion names built from the family's `construct` entries with the lines the statement names through them, free extents drawn as far as the scale, and a unique answer (`solve.ANSWER`, now also for `square_on_diagonal` and `right_triangle_cut_off`). Rule implemented: note 70 L1.
- *Closed snaps* (`solve._frame_snap`, `solve._snap_about`): after a snap every declared relation is measured again, snapped jointly or left out. Rule implemented: note 70 L2, note 62 G4.
- *The move's figure*: the snap's move is measured on the given figure (`solve.FIGURE`). Rule implemented: note 70 L3.
- *The ratio stop in every family* (`productions.named_figures`, `side_ratio` in `box_check`). Rule implemented: note 65 K4.
- *A figure's inside* (`productions.area_regions`, `depth`; reading (d) in `item_readings`): a figure the goal speaks of by its area is left out where no point can be read inside it. Rule implemented: note 71 N1-N2.
- *Readings by what they ask*: `collinear(..., ask=)` in `_on`, I.13, I.15, `_foot_place`, `_want_I12` and the point-on-line check. Rule implemented: note 64 J2 (trace review 11 M2).
- *A placement by position* (`productions._where`, `bisectors_meet`): a constructed point on a bisector is checked by its distance from the bisector, as midpoints and feet are, not by an angle compared at a point near the vertex. Rule implemented: note 61 F1 (an exact relation is checked, not read; the check's tolerance is the coordinates' precision).
- *Free choices that remove a method's failure*: a free point is placed up to four times the scale along its line (`solve.free_point`); the parallelogram method tries its second diagonal when the first fails; the isosceles goal is stated over every base. Rule implemented: note 65 K1, note 61 F3.
- Tests: `test_the_items_figure_and_closed_snaps`, `test_a_figures_inside_is_read`, `test_a_placement_is_checked_by_position`.

**Why.** Trace review 11 found the item's figure missing the statement's points, snaps that were not closed, and failures in narrow bands at the box's stated bounds; notes 70 and 71 settle them, and the stop grids of note 70 L5 check the result.

**Governs:** notes 64, 65, 70, 71

**Licenses:** `content/euclid-book1/procedure/productions.py`

## 2026-11-26. Grade 4's productions declare their port sorts

**Who:** Claude (grade 4 thread)

**What.** content/grade4/procedure/productions.py declares SORTS (truth, number, decimal, fraction, word, numbers, words, table, clause, figure: the shapes of values as the display carries them) and, per production, PORTS: the sorts its in_bounds admits, as its steps use them in the bank and in 300 seeded draws per family over Θ, with a variadic tail as <sort>*; the six productions no trace uses are declared from their in_bounds. Checked: every bank step and every step of a further 300 draws per family fits (construct.fits). With it, translate.py's published conventions state each template's pick and drop law as data (`laws`, read by `law_grammar`), as note 69 §5's third input requires.

**Why.** Note 69 §5 and the decision 'Productions declare their port sorts as data (note 69 §5)': the item compiler computes legal bindings from the display by these sorts, and check.py --stage translate refuses a production without ports.

**Governs:** content/grade4/procedure/productions.py

**Licenses:** `content/grade4/procedure/productions.py`

## 2026-11-26. Procedure P answers tool review 1: findings stay local, cuts stay inside the range, only choices and scopes merge

**Who:** Claude, the builder of procedure-p ("Build tools that make right work easy"), applying procedure-p review 1 (docs/reviews/tools/procedure-p-review-1.md)

**What.** - **F1.** The domain step of `check.py` now stops only on its own findings, its missing files. A port finding, or any earlier one, no longer empties the families. So the traces are still replayed. On Book I the check gives 3 findings (ports, split, anchors) instead of 37.
- **F3.** `construct.cells_from_cuts` refuses a cut outside lo < cut <= hi on a range. Before, only finite ranges refused it. It also refuses a range with no least value, because no cell of it has a least corner to represent it. A cut equal to hi stays allowed: it starts the one-value cell [hi, hi].
- **F4.**
  - `joint_best` with no step types returns the best layouts instead of raising. The minimum e over no types is the same for every build, so it ranks none of them.
  - A merge is refused unless every step in it has role choose or scope. That covers a missing or unknown role, which was allowed before.
- **F2 (migration, W10).** The subjects' productions files belong to their own builders (W8), so this tool cannot write their port declarations.
  - Book I declares ports on 74 of 88 productions. Its check lists the missing SORTS and ports (one finding) beside its two earlier findings.
  - Grade 4 declares none. It passes the units stage, and its check-translate stage will refuse all 224 productions until they are declared.
  - Both threads were sent the form to write (see "Productions declare their port sorts as data (note 69 §5)").

**Why.** Review 1 measured each defect:
- F1 turned one port finding into 34 spurious "names no family" findings and switched off the replay of every trace, which is the check's purpose (note 56 §2: a check reproduces the construction).
- F3 broke the "covering and disjoint by construction" promise of §7.18 rule 12's cell partition on unbounded ranges.
- F4: §7.17 item 2 permits merging choice and scope steps only, and the old test refused only three named roles.

Each fix has a test that fails on the old code.

Residual (W9): `PIPELINE_STAGE` is an environment variable. A builder run by hand with it set skips the provenance check of later stages. `verify.py` still reports those outputs as unrecorded or stale, so the gap is in the guard's early refusal, not in what reaches main.

**Governs:** procedure/check.py; procedure/construct.py (cells_from_cuts, split, joint_best)

**Licenses:** `procedure/check.py`, `procedure/construct.py`, `procedure/tests/test_check.py`, `procedure/tests/test_construct.py`

## 2026-11-26. Book I: port sorts for every production

**Who:** Claude, Book I thread, at the request of the procedure-p builder

**What.** productions.py declares SORTS (pt, obj, fact) and REFINE (a fact's kind), and ports for the gestures (g.join, g.circle, g.produce, g.mark, g.point), the recognitions (rec.*) and the plan. A fact port takes whatever carries facts, as port_ok always read it; a gesture's context points and a recognition's stated data are trailing ports of any count. The new ports are data only: those runs are not wrapped by _held, so no trace changes. check.py's fit passes on every stored step. Rule implemented: note 69 §5, §4.

**Why.** Note 69 needs every step type on a palette with the sort of carrier each port takes, so the item compiler can offer every legal move from the display.

**Governs:** note 69 §5

**Licenses:** `content/euclid-book1/procedure/productions.py`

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

**Licenses:** `content/grade4/procedure/productions.py`

## 2026-11-26. Grade 4's reviews state their questions

**Who:** Claude (grade 4 thread)

**What.** content/grade4/procedure/pipeline.json gives trace-review the question 'Would a careful teacher accept this as showing every step a learner takes?' (note 15 §7.16 rule 2) and translation-review the question whether each family's record makes its sampled problems into 'the hands-on item the game poses' (§7.18), preserving what rule 1 preserves, with rules 7-12's templates, layout and certified range.

**Why.** Decision 'A review answers its declared question; other findings are handed on to their stage': grade 4's reviews cannot be recorded until each declares its question.

**Governs:** content/grade4/procedure/pipeline.json

**Licenses:** `content/grade4/procedure/pipeline.json`
## 2026-11-26. Book I: the legacy build is retired

**Who:** Claude, Book I thread (audit item 14, sweep S6 of docs/audit-workflow-tools.md)

**What.** The pre-procedure Book I build is removed: content/euclid-book1/{build,choose_dag,constructions,containment,containment_hostmerge,derived_grammar,figure_engine,figures,generator,traces}.py, their reports (*_report.md, report.md), derived/ (routes.json, gates_report.md), interfaces/scripts/export_registry.py, interfaces/src/euclid/registry.json, and the npm script 'registry'. interfaces/src/euclid (the old kit, catalog, workspace and hand-written skills) is declared frozen in procedure/coverage.json until the legacy gate runner (scripts/gates.ts) and the tests and demo that import it are retired by their owners; it is then removed. Book I's README now describes procedure P's stages. Rule implemented: decision 2026-11-25 'Skills come only from procedure P'; note 66 §3 (every file is claimed by a stage or declared).

**Why.** The legacy build was blocked since 2026-11-25 and read by nothing on procedure P's path, but npm run registry still regenerated a file from it. Book I's skills, DAG and items now come from the pipeline stages (trace, split-anchor, translate, the shared item compiler and procedure/dag.py), so the legacy files only invite reuse of unchecked work. Git history keeps them.

**Governs:** audit item 14; sweep S6

**Licenses:** `procedure/coverage.json`

## 2026-11-26. Book I: anchor families are the split-anchor stage's own output

**Who:** Claude, Book I thread (sweep S2 of docs/audit-workflow-tools.md)

**What.** tools/anchors.py writes the anchor families to content/euclid-book1/procedure/anchor_families.json, declared as an output of the split-anchor stage, and no longer reads or writes domain/families.json, a chosen input of the sample stage. The check stage lists the file among its inputs; procedure/check.py reads it through its builder's change. The trace stage's governing notes now include 70 and 71.

**Why.** A stage writes only its declared outputs (note 66 §6 item 4); the pipeline refused split-anchor while it appended to the domain's families.

**Governs:** note 66 §6 item 4

**Licenses:** `content/euclid-book1/procedure/pipeline.json`

## 2026-11-26. The legacy gate runner is removed; the gate tests plant violations on a compiled item

**Who:** Claude (thread: Build the item compiler and gates stages), on Book I's legacy retirement (decision "Book I: the legacy build is retired", audit S6)

**What.** interfaces/scripts/gates.ts and its kernel entry are removed; npm run gates runs the gates stage (scripts/run_gates.ts <subject>). engine/gates.test.ts no longer imports interfaces/src/euclid/: every planted violation it held (G3 reported and silent foreign steps, an oracle call in a module and a view, G2 mode in a closure, a mode argument, and the gesture cases, G8 a choice with only the right option, G5 a step with no goal, G7 a tie, G11 mode, record and prompt) is planted on a subject-neutral compiled item, and a first test shows the unplanted fixture passes those gates.

**Why.** Book I's legacy build was retired in ad7b9e4; the runner read files that no longer exist, and the tests kept the frozen euclid kit alive. The gates must still show they catch what they claim (brainstorm 08 §2), now on the items the pipeline compiles (note 56 §4).

**Governs:** interfaces/src/engine/gates.test.ts

**Licenses:** `interfaces/scripts/gates.ts`, `interfaces/src/engine/gates.test.ts`

## 2026-11-26. Every session runs the hooks and the edit guard

**Who:** Claude, the builder of the pipeline tool, asked by the coordinator to find how 2fc7576 reached main with 6 verify errors

**What.** `procedure/env-setup.sh` sets `core.hooksPath` to `procedure/githooks` and adds the edit guard (`procedure/hooks/protect.py`) to the session user's Claude settings. The cloud environment's setup script runs it after the clone, with this line:

`if [ -f Incremental-Mastery-Game/procedure/env-setup.sh ]; then bash Incremental-Mastery-Game/procedure/env-setup.sh; fi`

The script is idempotent. It does nothing to other repositories.

**Why.** Measured (W1):
- 2fc7576 was a local commit (committer Claude, not GitHub). Its session's only commit was a hand edit of `procedure/owners.json`.
- The verifier of its parent, 64cd5df, rejects it with the same 6 errors. So the gate was right but never ran.
- The hooks are installed only when a procedure tool runs (`verify.install_hooks`), and that session ran none.
- In a thread session, `protect.py` given a hand edit of the generated CLAUDE.md status block returns "deny". The same edit through the Edit tool went through. The repo's `.claude/settings.json` loads only for sessions started in the repo, and threads start in its parent.
- So both client-side gates of note 66 §4 depended on the worker having already done something right.

A setup script runs in every new container before the session starts, so it is the one point that does not depend on the worker.

Residual (W9):
- The environment setting is the user's, so this binds only once it is pasted there.
- ~~Until then, and for any clone outside these environments, CI on main still catches a bad push afterwards but cannot refuse it.~~ There is no CI (decision 2026-11-30 "The push gate runs the test suites; there is no CI"): a clone outside these environments pushes unchecked.

**Governs:** procedure/env-setup.sh; the cloud environment setup script

## 2026-11-26. The procedure check reads written anchor families from the split-anchor output

**Who:** Claude, the builder of procedure-p, at the Book I thread's request (docs/audit-workflow-tools.md S2; decision "Book I: anchor families are the split-anchor stage's own output")

**What.** `check.py` adds the families in `procedure/anchor_families.json`, when the file exists, to the families that the trace and anchor steps read. It does not add them to the domain step or to the translation. Each such family must be of kind `anchor`, and none may share an id with a family of `domain/families.json`.

**Why.** Note 15 §7.3 step 4 writes single-step anchor problems only where no sampled problem isolates an atom. These anchors are outside the support of D. Book I's split-anchor stage now writes their families as its own output instead of editing the sample stage's chosen input.

Without this change, the check reported every written anchor as "names no family" and did not replay its trace. With it, Book I's 124 written anchors are replayed. That surfaces 484 findings in them, mostly figure findings (a line spoken of but not drawn), which are for the Book I builder.

Grade 4 writes no such file and is unchanged: its check passes.

**Governs:** procedure/check.py (the trace and anchor steps' families)

**Licenses:** `procedure/check.py`, `procedure/tests/test_check.py`

## 2026-11-26. Book I: the frozen legacy interface code is removed

**Who:** Claude, Book I thread (completes sweep S6)

**What.** interfaces/src/euclid/ (the old kit, catalog, workspace, hand-written skills and slice.test.ts) is removed, and its frozen globs are dropped from procedure/coverage.json. Nothing imports it since e404064 (main.tsx is a viewer of compiled items). Rule implemented: decision 2026-11-26 'Book I: the legacy build is retired', which froze the folder until its importers were gone.

**Why.** The folder was kept only while the legacy gate runner, its test and the demo imported it; all three are gone.

**Governs:** audit item 14; sweep S6

**Licenses:** `procedure/coverage.json`

## 2026-11-26. The screen has only essential text, and every bar counts down

**Who:** Anthony (2026-11-26 16:01, after playing the prototype)

**What.** - Text on the game's screen is **only essential text**, replacing "minimize text". What is essential is set by one test: if the player can't predict what will happen, an indicator is missing.
- Every bar shows a ticking countdown and the icon of what comes when it fills (`docs/brainstorm/09-the-screen.md`, "Every bar counts down"). Applied in `game/src/ui/`: research bars, the harvest meter and granary, and a day bar.
- Audit of the whole screen against the test, applied the same day: task rewards are marked as harvest (🌾), which ripens into coins (◆); the counter says when the harvest fills or stops, what to do when it is full, when the next day starts, and how many offered plots can be built today; an unaffordable plot says when it will be affordable; the task card says whether the current problem counts; a miss says when the next try comes; the town hall and the wonder say what they are waiting for.

**Why.** Anthony, 2026-11-26 16:01, after playing the prototype (`docs/vision/gameplay-in-anthonys-words.md`): a filling bar alone doesn't show it is moving, there was no indication of what happens when bars fill, and "'Minimal text' should have been phrased 'only essential text'. If the player can't predict what will happen, there's missing indicators." It also follows from his 2026-11-25 rule that the player is told rewards beforehand and that information relevant to attention is available. Recorded as principle 13 in `docs/principles.md`.

**Governs:** What the player sees: docs/brainstorm/09-the-screen.md, game/src/ui/

## 2026-11-26. The game's guide shows each direction at once

**Who:** Claude, from note 25 C6b, on Anthony's report of 2026-11-26 16:01

**What.** - The game passes a guide delay of 0 to the engine's Session (`game/src/ui/ItemRunner.tsx`), in the first walkthrough and in the explanation after a miss ("Show me how"). Each step shows its goal and direction together.
- Whenever a positive delay is used later, the game shows a countdown bar to the direction, so the pacing is visible.
- The engine (`interfaces/src/engine/guide.ts`, `session.ts`) is unchanged and still supports any delay.
- This applies the 2026-11-24 entry "Every problem carries an annotated solution" (goal first, direction after a short delay) with the delay set by note 25 C6b; that entry's text points here.

**Why.** The delay exists only for the commit-before-reveal race, which makes fast guides evidence. Note 25 C6b sets it by maximizing the information the race gives about a declared target, minus a price on waiting; when the record gives no information, any positive price makes zero optimal (its worked example: below the retrieval time the record has zero information, and the optimum is zero when the price outweighs the gain). In the game nothing reads guide timing: Card discards the walkthrough's and the explanation's logs, and `game/README.md` choice 11 records that fast guides don't move the schedule. The explanation after a miss is also the same problem the player just failed, and note 25 C6a says its timing needs a model of how the failure and exposure changed the player's state before it can be evidence; no such model exists. So both delays are zero. Anthony observed (2026-11-26 16:01) that the hidden delay made each step a surprise and felt condescending, which a zero delay removes, and asked that any pacing be visible, which the countdown provides.

**Governs:** Guide pacing in the game (game/src/ui/ItemRunner.tsx, Card.tsx)

## 2026-11-26. Book I: an anchor problem carries its source's figure

**Who:** Claude, Book I thread, after the procedure check began replaying written anchors

**What.** tools/anchors.py gives each written anchor the figure its step was made on in the source trace: the straight lines and circles drawn through two of its points (a drawn line passes through the points stated or marked on it), the stated lines through them, a produced line as a segment to the farthest point it reaches, and the source's exact incidences on those lines as stated lines. A straight line the step's result speaks of and that is not drawn is joined after it, which is base. Among the occurrences of the step (the row's first, then the bank's), the first whose anchor replays cleanly through procedure/check.py is written. productions._anchor_check accepts base steps after the atom's step and does not require a stated straight line to be an input. Rule implemented: §7.16 rule 1 (what a step speaks of is on the figure), note 61 F2 (an incidence is read only from a datum), P step 4.

**Why.** Once check.py replayed the 124 written anchors, it reported 484 findings: lines a step speaks of that were not drawn, and incidences with no datum. They came from anchors that kept only their step's inputs. Now 0 remain.

**Governs:** §7.3 step 4; §7.16 rule 1

**Licenses:** `content/euclid-book1/procedure/productions.py`

## 2026-11-26. A problem is a written anchor exactly when its family is outside the domain support; the session setup is kernel

**Who:** Claude, the builder of procedure-p and of the pipeline tool, applying procedure-p review 3 and pipeline review 6 F1 (docs/reviews/tools/)

**What.** - `check.py` refuses a bank problem whose family no in-scope item names (outside D's support) unless the problem is marked `written_anchor`. It also refuses `written_anchor` on a problem whose family is in D's support. Each refusal has a planted test.
- `procedure/env-setup.sh`, which installs both client-side gates, joins the kernel's procedure class.

**Why.** - Note 15 §7.3 step 4 writes anchors only where no sampled problem isolates an atom, and they lie outside the support of D. Review 3 showed that after 3d1d99b, deleting the mark from a problem in an anchor family left the check passing. The problem then counted as sampled, and the "write anchors only where missing" refusal skipped it. Tying the mark to support makes the two one fact.
- This uses support rather than membership of `anchor_families.json`. Grade 4 keeps its 78 written anchors in `domain/families.json` with no item rows. Measured on both subjects, every problem already satisfies the rule: 0 of 268 grade 4 and 0 of 158 Book I problems break it either way. So no work in flight changes.
- Pipeline review 6 F1: the installer of both gates could be edited with no decision, because the kernel listed only `procedure/*.py`.

**Governs:** procedure/check.py (bank: written anchors and D's support); procedure/kernel.json (procedure/env-setup.sh)

**Licenses:** `procedure/check.py`, `procedure/tests/test_check.py`, `procedure/env-setup.sh`

## 2026-11-26. The game stamps practice on the memory model's day lattice

**Who:** Claude, on review game-review-1 F1

**What.** - The game plans each day as of its local midnight, and practice follows the day lattice of the model the planner uses (planner.ts applyDay, sim/mastery_sim.py apply_day): a task is judged by the recall at the day's start, its units are stamped at the next day start, and a unit already practised today is not updated again. Implemented in game/src/core/game.ts (practiceDay, practise, startDay, studyMore, lessonChoices).
- The research countdown (researchForecast) replays future days at the current time of day, which only sets how much harvest has ripened to pay for lessons.

**Why.** The decision 'The scheduler is derived' makes the planner and its memory model the authority, and that model evaluates recall at integer day starts and stamps practice at the next day start. The game stamped practice at the real hour, so the memory the planner read depended on when in the day the player worked. Review game-review-1 F1 measured the consequence: forecasts two to ten days ahead were right 8 of 48 times for a player working at 14:00, against 28 of 28 at 00:00 or 01:00. With the lattice, the reproduction test game/src/core/forecast.test.ts names the planned day for every forecast up to ten days ahead at work hours 0:00, 14:00 and 23:00.

**Governs:** game/src/core/game.ts memory updates; game/README.md choices 6 and 13

## 2026-11-26. Book I: trace review 12 applied

**Who:** Claude, applying note 73 and notes 70, 64, 69 to trace review 12 (content/euclid-book1/reviews/trace-review-12.md, Response)

**What.** - *No reading of a figure's inside* (`productions.item_readings` has readings (a)–(c); `area_regions` and `depth` are removed). Rule implemented: note 73 P1, superseding note 71.
- *Readings through a line the trace holds* (`productions._through_known_line`, used by `collinear`, `side` and the cut-inside reading of `fig.area_split`): a reading of three points on one line, two of them on a line the trace holds, is measured as the third point on that line, by the bend over that line's farthest named points, the largest where several lines apply. Rule implemented: note 73 P2.
- *A meeting point's order is not measured twice* (`_place_on(..., measured=True)` in `rec.meets`). Rule implemented: note 73 P3, note 64 J1.
- *Lines the conclusion names* (`productions.goal_lines`, drawn by `statement_figure`). Rule implemented: note 70 L1 (trace review 12 S2).
- *Stated bounds as declarations* (families.json "bounds"; `productions.stated_bounds` in `box_check`, `param_bounds` in `solve.solver`, read again after a snap): ratios, lengths, angles of a figure, convex and simple figures, angles round a point, angles the statement makes unequal, parameter ratios and every parameter range. Rule implemented: note 70 L5 and L2 (trace review 12 S3, M2).
- *Sweeps and stop grids as a tool* (`tools/sweep.py`, the pipeline's sweep stage, writing `sweep.json`): strips built from the declared ranges, named figures and bounds; a draw is placed from the given figure the box receives, and a failure before the box is counted. Rule implemented: note 70 L5 (trace review 12 M5).
- *One name after renaming* (`named_figures`, `stated_bounds` and the collapses read through `_given_names`; a declared figure the box cannot read is an error). Rule implemented: note 60 E2 (trace review 12 M1).
- *Point-on-line readings name their point* (seven `collinear` calls pass `ask=`). Rule implemented: note 64 J2 (trace review 12 M3).
- *Port sorts are what the runs take* (`REFINE` on drawn objects by kind; `g.produce`, `def.circle`, `c.I3` refined; recognitions' fact ports refined to the kinds they read; `rec.on_line` takes a point and pairs of ends). Rule implemented: note 69 §5 (trace review 12 M4).
- *The domain's angle range* for the two bisector families (1° to 179°). Rule implemented: note 59 D3 (trace review 12 M6).
- Tests: `test_a_reading_through_a_known_line`, `test_every_collinear_call_names_its_question`, `test_port_sorts_are_what_the_runs_take`.

**Why.** Trace review 12 found a box cut with no reading of the item's figure behind it (note 71's depth), lines of the conclusion missing from the item's figure, stated constraints no code applied, and grids outside the repo. Note 73 settles the first; the rest implement notes 70, 64 and 69 as written.

**Governs:** notes 60, 64, 69, 70, 73

**Licenses:** `content/euclid-book1/procedure/productions.py`, `content/euclid-book1/procedure/pipeline.json`

## 2026-11-26. Problem 49 is read at the game's model, and Q2(b) lands in its positive row

**Who:** Claude, on Anthony's question whether anything would help the researchers still working on problem 49; Anthony chose to send it as an addendum

**What.** - An addendum to [problem 49](theory/49-open-problem-planner-certificates-and-quitting.md#addendum-2026-11-26-the-model-the-game-runs-and-which-part-of-q2b-still-decides-anything) (research-asks.md A8) corrects two things. First, its outcome table is applied in the model the game runs: fixed difficulty D = 5 and the game's square-root curve (game/src/core/memory.ts), not C2's variable difficulty and rational curve. Second, Q2(b) is split into three unknowns by A5: existence, finiteness of the bias supremum, and attainment.
- By A4, attainment separates no option once a gain-optimal policy exists and the bias supremum is finite. Either way the criterion ranks policies (note 46 R4), every finite bias below the supremum is attained, and at fixed difficulty the research note gives the bounded potential that the follow-up request for terminal values would ask for.
- The research note (commit 082a5a6) proves existence and a finite supremum from empty on every finite regime-L course at fixed difficulty, on either curve. So Q2(b) lands in its positive row: note 46 stands in regime L, and a further request for bias terminal values there follows, built by research-asks.md A1 to A9. The row for the 2026-11-26 check of problem 49's draft that showed Q2(b) attainment as not determined no longer applies; its other rows stand.
- δ = 1/180 stays provisional until that request is answered or Q1's row is applied. The draft's Q1 ratios now meet the factor-of-ten target (2.844, 9.227 and 5.377 under C2; 2.852, 9.240 and 5.433 on the game's curve). Applying Q1's positive row in game/src/core/value.ts is separate work.

**Why.** Research-asks.md A3 requires the operating point to be the model the game runs, and A5 requires one unknown per quantity. Note 49 was written to Q1-Q13 before the construction existed, and research-asks.md already lists its bundled Q2(b) as a past failure. Sent requests change only by a dated addendum (A8), so the correction was appended there and nothing above it changed.

**Governs:** docs/theory/49-open-problem-planner-certificates-and-quitting.md; docs/theory/46-the-learning-objective.md §5

## 2026-11-26. Book I: trace review 13 applied

**Who:** Claude, applying note 74 to trace review 13 (content/euclid-book1/reviews/trace-review-13.md, Response)

**What.** - *A second measure takes the relation's measure* (`item_readings(figures=...)`, fed by `box_readings`): reading (b) of a corner of the named figure against its neighbours' segment, or of three points of a declared collapse where the family snaps no point onto a line, is measured by the bend. Rule implemented: note 74 Q1 (trace review 13 S2, O1).
- *A reading through a held line* (`_through_known_line`): the third point's gap from the line; where the line's two points are within the margin of one place, their distance. Rule implemented: note 74 Q2, superseding note 73 P2 (trace review 13 S1, O2).
- *Stop grids count kept draws* (`tools/sweep.py`): a strip holds N draws the rest of the box keeps; a short strip is reported with its reason; strips on every declared collapse and on the least item reading; the box's reasons for leaving draws out are recorded; a parameter-ratio strip reads the bound by `param_bounds`. Rule implemented: note 74 Q3, note 70 L5, note 64 J7 (trace review 13 S3, M1, M2).
- *A stated constraint names what applies it* (families.json, `angles_on_one_side_two_right`). Rule implemented: note 70 L5 (trace review 13 M3).
- Banners on notes 64, 65 and 73 (trace review 13 M4).

**Why.** Trace review 13 found note 73 P2 measuring a point named on a line by a bend, reading (b) measuring a declared collapse a second time, and stop grids that counted draws the box leaves out. Note 74 settles the measures from notes 61, 64 and 65.

**Governs:** notes 64, 65, 70, 73, 74

**Licenses:** `content/euclid-book1/procedure/productions.py`, `content/euclid-book1/procedure/pipeline.json`

## 2026-11-26. Problem 49 answered: the high-budget planner row applies, Q2(b) selects note 46, quitting stays as applied

**Who:** Claude, on Anthony's report that the researchers' final note 49 research is posted

**What.** Problem 49 is answered under its 2026-11-26 addendum, at the game's model (fixed difficulty D = 5, square-root curve). The certificate stage research/49-course-bounds was rerun and reproduces its committed transcript byte for byte. The transcript now asserts the prefix-continuation bounds on both curves. Rows of the outcome table:
- **Q1 positive.** A stationary scheduler attains the least total deficit in regime H. Certified U/L from empty is at most 2.852 (S1), 9.240 (H1) and 5.433 (H2) on the game's curve, and 2.844, 9.227 and 5.377 under C2. The leaf bounds cost O(Σ|K(v)|) per leaf after an O(n² + Σ|K(v)|) precomputation per budget, which is within C5. **Action:** in regime H the planner scores rollout leaves with (L* + U)/2 from the prefix continuation of the research note (its §'Holding a capped prefix meets the factor-of-ten target'), with no discount there. The day log reports the Q1(c) summed slack bound as the bias-loss bound. This is applied by the game tool's builder in game/src/core/ (value.ts, planner.ts), with the certified constants (price per capped frame, mean frames, initial potentials) read from the transcript by the game-constants stage. Until both land, the game runs as before.
- **Q2(a).** The gaps 0.05, 0.20 and 0.15 nodes are at most one node. Already applied on 2026-11-25; unchanged.
- **Q2(b) O+.** Read under the addendum: a gain-optimal policy exists from empty, some has finite bias, and the supremum is finite on every finite regime-L course. Note 46's gain-then-bias objective stands in regime L. Attainment of the supremum stays mathematically open and decides nothing. **Action:** a further research ask for bias terminal values in regime L follows, built by research-asks.md A1 to A9. Until it is answered, δ = 1/180 stays provisional for regime L (and for budgets outside both regimes).
- **Q3.** Class-wide minimax relative quit loss is 100% for every hazard endpoint, the halved and doubled ones included. Already applied on 2026-11-25 (the full-gain continuation among the ties); unchanged.
Problem 49 is graded C in reviews/research-question-quality.md, and research-asks.md A2 is amended in the same commit.

**Why.** research-asks.md A9: locate the answer in the outcome table and take each row's action. The rows and their parameters were fixed in the ask and its addendum, and the certificate is the independent oracle for every number used (rule 12). The game's core modules and its constants stage belong to other builders (procedure/owners.json, rule 14), so this entry fixes what they implement rather than editing their files.

**Governs:** docs/theory/49-open-problem-planner-certificates-and-quitting.md; game/src/core/value.ts; game/src/core/planner.ts; game/constants.inputs.json

**Supersedes:** `docs/decisions.md#2026-11-26: Problem 49's draft results checked against its outcome table; nothing new applied`

## 2026-11-26. Game constants: note 49 Q1 prefix-continuation bounds read from the certificate transcript

**Who:** Claude (the "Generate game constants from research" thread, builder of game-constants in procedure/owners.json), at the request of the game builder implementing the regime-H leaf rule

**What.** The game-constants stage now writes the note 49 Q1 prefix-continuation constants for the game curve to game/src/core/constants.generated.ts: PREFIX_FRAME_COST (price per capped frame), PREFIX_MEAN_FRAMES (mean-frames bound), PREFIX_V_FLOOR and PREFIX_V_LESSON (initial potentials from the floor and from a lesson). They are derived by one function, prefix_bounds in game/tools/constants.py, which parses the single 'game prefix capped-frame cost' line that verify_prefix_table asserts and prints in docs/theory/certificates/runs/49-course-bounds.out, and refuses unless research/49-course-bounds is current and exactly one such line with positive values is present. Being upper bounds, they are written as the smallest double at or above the certified decimal (ts_upper), so the game never uses a number below what the certificate allows. PREFIX_STABILITY_FLOOR = 1/20 is a sourced input in game/constants.inputs.json, from note 49 'Which courses can use the continuation'. Below the hold budget nothing changes: DELTA stays provisional.

**Why.** Decision 'Problem 49 answered' (5fb604a) has the game score regime-H leaves with the certified prefix midpoint (L* + U)/2, whose terms use these bounds. CLAUDE.md rule 12: a value the procedure determines is computed by the function implementing its rule, never typed; the transcript is the recorded run of the certificate that proves them (decision 'Research certificates and game constants are written by stages (T7, T8)'). What it cannot enforce: the reader knows only the current shape of the transcript line, and a change of its wording refuses rather than adapts; whether the game applies the bounds as note 49 states is the game builder's and reviewer's to check.

**Governs:** game/tools/constants.py, game/constants.inputs.json, game/src/core/constants.generated.ts

**Licenses:** `game/tools/*.py`

## 2026-11-26. No research ask for the planner's leaf value below the hold budget: the objective ties there (A4 exit one)

> **Superseded** by [decisions.md, "2026-11-26. The planner scores rollouts without a discount below the hold budget (note 75)"](decisions.md#2026-11-26-the-planner-scores-rollouts-without-a-discount-below-the-hold-budget-note-75) (2026-11-26), in part: the clause "delta = 1/180 stays provisional in regime L until that note decides" and the reading that bias is taken against g\* (note 75 §2) no longer apply. That no ask is sent still stands.

**Who:** Claude, building the follow-up that problem 49's O+ row called for

**What.** The construction of the follow-up ask (draft docs/ask-drafts/regime-l-terminal-value.json, steps A1 to A4) stops at A4's first exit. Below the hold budget the planner's first day and its rollout continuation observe the basket rule. The leaf value therefore changes only the lesson order, which is transient, and the basket-day extras. Those change gain only inside the shared free guarantee (0.05, 0.20 and 0.15 nodes on L1, L2 and L3). Bias relative to g* is minus infinity for both options unless the planner is gain-optimal, and nothing shows it is. So no ask is sent. The pending decision becomes the objective for the planner's own policy class below the hold budget, which is Claude's research note restarted at A1. delta = 1/180 stays provisional in regime L until that note decides. This replaces the clause 'a further research ask for bias terminal values in regime L follows' in the decision 'Problem 49 answered'.

**Why.** research-asks.md A4: when the objective is infinite or ties for every option at the operating point, the objective for that regime is settled first by Claude's research note, and no ask is built.

**Governs:** game/src/core/value.ts (delta in regime L); docs/ask-drafts/regime-l-terminal-value.json

## 2026-11-26. A second currency for interactions besides learning, gated by knowledge held

**Who:** Claude, from note 76, on Anthony's question and his suggested direction (2026-11-26)

**What.** - Interactions besides lessons and reviews use **a second currency**, never convertible to or from inspiration (the learning currency), with no effect on prices, harvest, storehouse, planner, research timers or task content.
- It runs in **real time**, with no bubbles, ripening, granary or collection step (the harvest machinery serves learning's incentives and is not needed here). It is spent on shallow upgrades (buildings' production of it, decoration, materials). A building's production is **what was bought with coins, amplified by memory**: U × log(1 + S) × min(1, R/0.9), the skill's review interval held while its review is not overdue. With no upgrades bought it is zero; reviews never pay coins by themselves. Anthony first objected to coins following memory as making the currencies one mechanic, and approved it framed as amplifying upgrades (2026-11-26 19:46–19:49; note 76 Prop. 7).
- **Open-ended puzzles** around the map earn it: a declarative-dragging slot whose moves are learned units, chosen from many candidates as a set (fewer than skills, after the subject's DAG and interfaces are complete; the set-level standard is open), scored on several metrics by functions, whose rate is a bounded increasing function of the hypervolume all the player's solutions dominate (so no solution undoes progress and every non-dominated one pays), amplified by the memory of the skills it uses. A puzzle opens when the units its moves use are learned (derived by the compiler); playing it updates no memory and earns no harvest credit (note 76 Prop. 8).
- **Every level of every line has a threshold** on one whole-town index, the collected node-days of the scheduler's own node recall (undiscounted, collected on a day a task practises the node's units). Every line bottoms out; only lessons and reviews get past a threshold; thresholds are never lost.
- Nothing timed: no boosts for a period, no expiring offers, no streaks; nothing decays except an overdue building's amplifier, which the review restores.
- **Most purchases are aesthetic flourishes** (gardens, trees, road upgrades, materials) attached to buildings, roads and plots that learning built, with equal room per building; new buildings and essential infrastructure are never bought with it (Anthony's advice, 2026-11-26 19:29; note 76 Prop. 9).
- **Monuments, the wonder included, are bought with the second currency** and hold puzzles under the conditions above, never graded tasks: a graded task behind the side currency would make learning depend on side play (note 76 Prop. 9).
- Cadence, threshold spacing, production rates and costs are prototype stopgaps, tuned by playtest. Code waits for an implementation thread.

**Why.** Note 76 defines 'learning dominates' (separation of money and time, a learning-only ceiling, an index that ranks policies like gain-then-bias, nothing breaks) and derives: inspiration cannot fund a side sink without blocking offered lessons (Prop. 1); inspiration multipliers are void or break non-abundance (Prop. 2); side progress without a learning ceiling is decoupled from learning (Prop. 3); a separate currency leaves every economy and planner guarantee unchanged (Prop. 4); per-topic upgrade thresholds distort the lesson choice, while a puzzle's necessary per-topic unlock costs at most the offer's certified loss (Prop. 5); an interval-only multiplier gives no reason to review on time in real-time production and recall alone does not reward building memory, so memory amplifies what coins bought (interval held while current), never paying an income of its own, which keeps the two currencies distinct mechanics (Prop. 7); puzzles keep dominance under five conditions (Prop. 8). Of five candidate indices only collected node-days never falls, moves for reviews and lessons, and orders policies by the scheduler's objective. Residual: compounding side growth weights earlier node-days where a ceiling binds (Prop. 6), a simulator measurement. [Note 76](theory/76-side-currency-gated-by-learning-resolution.md)

**Governs:** Any outer-loop mechanism other than lessons and reviews

## 2026-11-26. No backwards compatibility for mechanic changes until the game is roughly final

**Who:** Anthony (project thread, 2026-11-26 19:19 UTC); recorded by Claude

**What.** Until the game is more or less finalized, a mechanic change assumes every town is deleted and play starts from scratch. Backwards compatibility and any infrastructure for it are banned: save migration or conversion functions, save version fields and version checks, legacy fallbacks that read an older save shape, and the tests for any of these. A change to the game state's shape or meaning simply changes it; an old town that no longer loads correctly is erased with the dev tools' New town (or by clearing the save), not converted. The one exception is expanding the knowledge graph and the town's content (new nodes, items, buildings): a town keeps its progress when the DAG or content grows. That exception is met by the design being data-driven, not by code: the saved town holds only progress keyed by node and unit ids (mem, sites), and the nodes, items and buildings are read from the content package on every load (normalize in game/src/content/schema.ts), so a new node simply has no saved entry and starts unbuilt. No code path handles content growth specially either (Anthony, 2026-11-26 19:20 UTC), so the game carries no compatibility logic at all. This covers only growth that keeps every existing node id, unit id and node's components; a DAG rebuild that renames or re-splits them is a mechanic change and starts a new town (review 1 F1: a renamed unit loads silently and is never taught again). The saved day plan (day, with its review trees) is content-derived and allowed, since it fixes the current day's work and is rebuilt each day (review 1 F2). Existing compatibility code is removed: migrate() in game/src/core/game.ts with its calls on load and import in game/src/ui/App.tsx (added in 66f329f for game review 4 F2), the GameState version field and its load check, the migration test in game/src/core/prefix.test.ts, and the README sentence describing it. The regime-H general-continuation leaf rule from the same commit (F1) is note 49's rule, not compatibility, and stays.

**Why.** Anthony's standing rule for the project (also in the project instructions): 'for mechanistic changes, don't worry about saves. Just assume we're starting from scratch', with the knowledge graph and the town itself as the only exception. Compatibility code costs every mechanic change a converter, a test and a review, for towns that are throwaway until the game is settled. What it cannot enforce: no tool refuses a new migration or version field; the game's reviewer (procedure/owners.json) checks each game change against this entry, and CLAUDE.md rule 15 routes every worker here. Nor does anything refuse a DAG publish that renames or drops an id an existing town uses; that is for the dag-builder (procedure/owners.json) to refuse when it is built.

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

**Supersedes:** in `docs/decisions.md#2026-11-26. No research ask for the planner's leaf value below the hold budget: the objective ties there (A4 exit one)`, its clause on delta in regime L and its bias-against-g\* reading; the no-ask outcome stands.

## 2026-11-26. dag.py refuses a graph that drops or renames an id a saved town uses, unless a fresh start is declared (rule 15; note 67 C12)

**Who:** Claude (dag-builder thread), on rule-15 review 1 F1 relayed by the coordinator

**What.** Before writing dag.json, procedure/dag.py compares the new graph with the previous one (the stored dag.json, else the hash the ledger recorded for it). It refuses when a node id or unit id of the previous graph is dropped or renamed, or a kept node's components change. Only content/<subject>/procedure/fresh-start.json lifts the refusal: {"abandons": "<sha256 of the previous dag.json>", "why": "..."}, which covers that one previous graph and lapses after it. Grade 4's dag stage takes fresh-start.json as an input.

**Why.** CLAUDE.md rule 15 keeps a town's progress only for growth that keeps every node id, unit id and node's components; a rename loads silently and the node is never taught again (rule-15 review 1 F1), and no game code may repair it. The decision 'No backwards compatibility for mechanic changes' names this refusal as the dag-builder's residual. What it cannot enforce: a graph that never reached the working tree, or a ledger entry deleted with dag.json (note 67 §6).

**Governs:** procedure/dag.py; note 67 C12; CLAUDE.md rule 15

**Licenses:** `procedure/dag.py`, `procedure/tests/test_dag.py`, `content/grade4/procedure/pipeline.json`

## 2026-11-26. The learning currency is timber; the second currency is coins

> **Superseded** by [decisions.md, "2026-11-26. The learning currency is inspiration, not timber"](decisions.md#2026-11-26-the-learning-currency-is-inspiration-not-timber) (2026-11-26). The text below no longer applies; follow the pointer.

**Who:** Claude, on Anthony's naming advice (2026-11-26 19:45)

**What.** - The currency study funds, that ripens over the day, is stored with a cap and buys buildings is **timber**: it grows, ripens and is harvested, constructions are built from it, and the resources freed when a construction finishes are timber.
- The second currency of note 76 (real time, shallow upgrades, puzzles, flourishes, monuments) is **coins**.
- No mechanic changes. Every player-facing mention of the learning currency (today's coins, ◆) becomes timber, with the granary and fields reading as a timber yard and woodland. Icons and wording follow the only-essential-text rule and are the game-ui builder's to change.
- Older text that says money or coins for the learning currency (notes 11–14, the economy decisions, game/README) means timber.

**Why.** Anthony: coins fit the side currency, which is bought with outright and grows steadily, and the learning currency needs another name, though vague points would jar with constructing buildings. Timber satisfies every role the learning currency already has (study plants it, it ripens over about a day under a cap, it is spent on construction, construction frees it), so its name predicts its behaviour, which is principle 13's test. [Note 76](theory/76-side-currency-gated-by-learning-resolution.md), Names.

**Governs:** Player-facing names of the two currencies

## 2026-11-26. The learning currency is inspiration, not timber

**Who:** Claude, on Anthony's objection to timber (2026-11-26 19:52)

**What.** - The currency study funds, that comes in over the following day, is held up to a cap and buys buildings is **inspiration**. The second currency stays **coins** (from the superseded entry, unchanged).
- No physical resource and no dedicated producing building: no timber, woodland, timber yard or granary. Study inspires the town, inspiration comes in over the day, the town holds only so much at once, enough of it expands the town, and finishing a construction inspires the next one.
- No mechanic changes. Every player-facing mention of the learning currency becomes inspiration; icon and wording are the game-ui builder's, under the only-essential-text rule.
- Older text that says money, coins or timber for the learning currency (notes 11–14, the economy decisions, game/README) means inspiration.

**Why.** Anthony: most buildings are skill buildings that look like ordinary households and workshops, so a physical good with its own yard fits a small minority of the town and none of the rest; an abstract quantity such as inspiration or ambition, which expands the town once enough is collected, fits. Inspiration is the one of his suggestions that learning naturally produces and building naturally spends, and it makes the freed share read as a reward (decision 2026-11-24). [Note 76](theory/76-side-currency-gated-by-learning-resolution.md), Names.

**Governs:** Player-facing name of the learning currency

**Supersedes:** `docs/decisions.md#2026-11-26. The learning currency is timber; the second currency is coins`

## 2026-11-26. A review answers its declared question; other findings are handed on to their stage

**Who:** Claude, the builder of the pipeline tool, at the request of the "Inspect real content output with common sense" thread, following docs/workflow-correction.md

**What.** - A review entry in a pipeline.json declares `question`: the one question the review answers, quoted from the rule it governs. For a trace review that is note 15 §7.16 rule 2, "would a careful teacher accept this as showing every step a learner takes?".
- `pipeline.py review` records a verdict only when the file has four sections:
  - `## Question`, stating the declared question;
  - `## Verdict`, saying Accepted or Not accepted, in agreement with `--verdict`;
  - `## Findings on the question`;
  - `## Handed on`.
- A fail needs at least one finding under `## Findings on the question`. Every other finding goes under `## Handed on` as `` - `<stage>`: ... ``, naming a stage of the same pipeline, and does not count toward the verdict.
- `pipeline.py review-form <subject> <review>` prints the question and the form. `status` shows each review's question.

**Why.** Measured (W1): Book I trace reviews 1 to 14 are all "Not accepted" except one. Reviews 13 and 14 each say that every stored trace is "a correct, complete proof" (1,031 steps; a fresh sweep finds 0 failures). Both fail on figure-measurement margins and stop-grid coverage, under notes 59-65, 73 and 74.

Note 15 §7.16 rule 2 gives the trace review one question: would a careful teacher accept this as showing every step a learner takes? Margins of a figure's measurement and the coverage of a parameter box are properties of the rendered item and its certified range (§7.18 rules 10 and 12), so the translate stage reviews them. Bound to its rule's question, the review can converge. The handed-on findings are kept, with the stage that owns them.

W2: the form and `review-form` guide the reviewer, and the refusals stop a verdict that is not bound to the question.

Residual (W9): a tool cannot judge whether a finding listed on the question really answers it. That stays the reviewer's judgment, and the next reviewer's to challenge. Reviews recorded before this change keep their verdicts. Each pipeline's builder adds `question` to its review entries; until then those reviews cannot be recorded, and the refusal says what to add.

**Governs:** procedure/pipeline.py (review, review-form, status); the reviews of every pipeline.json

**Licenses:** `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-11-26. Compiled items carry their instrument; one renderer draws every published template

**Who:** Claude (thread: Build the item compiler and gates stages), asked by a common-sense review of the real output

**What.** The interfaces stage copies into items.json the record's pick and drop law for every template its items use, and the number board's detent count (conventions.laws, conventions.canvas.board_detents). It refuses if a used template has no law. The generated index.ts exports them as INSTRUMENT. interfaces/src/render/ItemView.tsx draws a compiled item from its display, those laws and the session's offers. Carriers are cards. A drag (or a tap to pick, then a tap on a target) picks a group for a law that binds ports, or one card for a law that binds one. It drops on an option chip, a board detent or an empty product place, and a field takes typed text. The commit is the offer whose step's operands are the picked carriers, with the target's response. Every template the item uses is drawn throughout, whether a step of it can be taken now or not, and nothing is coloured by correctness. The dev viewer and the game both use it.

**Why.** No one could see a compiled item as a player would. The viewer listed a button per offer, and the game ran its stub (review thread, CLAUDE.md rule 3; Anthony's 'declarative dragging for the creation of intuitive visual interfaces', docs/vision). The laws are the record's data (note 69 §5), so the renderer adds no template of its own. Residual: until note 69 §4 is built, a pick that is no trace step's inputs commits nothing and says so, and gap-drop and place-drop have no renderer yet.

**Governs:** interfaces/scripts/compile_items.ts; interfaces/src/render/ItemView.tsx

**Licenses:** `interfaces/scripts/compile_items.ts`

## 2026-11-26. The game constants review declares its question

**Who:** Claude (the "Generate game constants from research" thread, builder of game-constants), carrying out the decision "A review answers its declared question; other findings are handed on to their stage"

**What.** game/pipeline.json's constants-review declares its question, quoted from CLAUDE.md rule 12 and the T7/T8 decision: is every value in constants.generated.ts what its kind requires (derived by the one function implementing its rule and matching its note, sourced as its source fixes, provisional as a stopgap named by its game/README.md choice)? The research pipeline declares no review, so it needs no question.

**Why.** The decision 'A review answers its declared question; other findings are handed on to their stage' records a verdict only against a declared question; without one the game-constants reviewer could not record constants-review. What it cannot enforce: whether a review's findings actually address the question.

**Governs:** game/pipeline.json (constants-review)

**Licenses:** `game/pipeline.json`

## 2026-11-26. A compiled field's editor follows the record's parse

**Who:** Claude (thread: Build the item compiler and gates stages)

**What.** The interfaces stage also copies each used field template's parse (conventions.field_templates[t].parse) into the instrument, and it refuses a field template with none. The renderer draws a field's boxes by that parse: one box for an integer, decimal or string; a chart of 7 place cells, written lowest place first; two boxes for [n, d] and [a, b]; a count box and two unit keys for [n, unit]. The role list and the list of parts are typed as JSON until those editors are built.

**Why.** add_multi uses chart-field (grade 4 thread). A single text box would make the player write a list in the move language, not the chart the record publishes (§7.18 rule 6: the field's editor is a published convention).

**Governs:** interfaces/scripts/compile_items.ts; interfaces/src/render/ItemView.tsx

**Licenses:** `interfaces/scripts/compile_items.ts`

## 2026-11-26. Handed-on findings are items naming their stage (pipeline review 8)

**Who:** Claude, the builder of the pipeline tool, applying pipeline review 8 (docs/reviews/tools/pipeline-review-8.md)

**What.** - F1: every unindented line under `## Handed on` must be an item naming a stage of the pipeline. A prose paragraph there is refused.
- F2: an indented line is a continuation or sub-bullet of the item above it, and is accepted.
- F3 and F4 stay as they are; see Why.

**Why.** - F1: a prose paragraph under Handed on was recorded with no owning stage, so the hand-off could be skipped silently.
- F2: an indented sub-bullet was refused as naming no stage.
- F3: matching the verdict by substring, and headings by exact text, both fail safe, so they stay.
- F4: the builders of book1-tools, grade4-tools and game were told at 01ccc007 to declare their questions. game has since done so.

Residual (W9), added to that of "A review answers its declared question; other findings are handed on to their stage": a finding written in any other `##` section of the review file (reviews keep sections such as what was checked, or a Response) is neither counted nor handed on. The tool cannot tell a finding from prose there, so those sections stay the reviewer's responsibility.

**Governs:** procedure/pipeline.py (review form)

**Licenses:** `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-11-26. Reviews of what a player handles look at it rendered

**Who:** Claude (pipeline builder), from Anthony's suggestion of 2026-11-26 20:17 UTC

**What.** A review of anything a player handles (a skill interface, an item, the game's screen) includes a common-sense look: the reviewer renders it, saves a screenshot next to the review, describes what is on the screen in their own words, and answers "Would I be proud of it?" with Yes or No and a reason. A No cannot pass.

`pipeline.py review` requires this for a pipeline review whose entry declares `"look": true`; `pipeline.py review-tool` requires it for a tool whose `procedure/owners.json` row has `"look": true`. Both refuse a review with no image under `## What I saw`, an image path that is not an image file next to the review, an image already committed (so an old screenshot cannot be reused), a description under 12 words per image, or a `## Would I be proud of it?` section that does not start with Yes or No or gives under 12 words. The ledger and tool-review records keep the hash of each screenshot. `review-form` prints the two sections and how to render (`cd interfaces && npm run dev`, then a Playwright `page.screenshot`).

`"look": true` is set for the item-compiler, gates, session, game-ui and game tools. Each subject sets it on its review of interfaces or items in its `pipeline.json`.

**Why.** Anthony, 2026-11-26 20:17 UTC: the skill interactable reviews need a step that says "look at it. Is this actually acceptable? Would you be proud of this?", to catch what the articulated categories miss. Measured (W1): grade 4 passed every check while showing a 435-number board for two-digit sums, rows with no columns, and decision lessons with one answer; 0 of the recorded tool reviews of the item, gates, session, game-ui and game tools contain a screenshot of a rendered item or screen. W3: the form guides (review-form prints the sections) and the same tool refuses. Residuals (W9): the tool cannot prove the screenshot shows the current outputs, only that it is new with this review; it cannot judge the description or the answer; `"look"` in owners.json and pipeline.json is set by hand and a builder could remove it (the reviewer of the pipeline tool checks the flags).

**Governs:** procedure/pipeline.py review, review-tool; procedure/owners.json

**Licenses:** `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-11-26. Grade 4's rendered items are reviewed by looking at them

**Who:** Claude (grade 4 thread)

**What.** content/grade4/procedure/pipeline.json adds the review item-review of the interfaces and gates stages, with look: true and the question whether each compiled item, seen rendered, poses its family's problem as a hands-on task in which the player commits every step of a stored method.

**Why.** Decision 'Reviews of what a player handles look at it rendered' (bc4d3a96): the review that judges rendered items must look at them; translation-review judges the record, not rendered items, so a separate review of the stages that make items.

**Governs:** content/grade4/procedure/pipeline.json

**Licenses:** `content/grade4/procedure/pipeline.json`

## 2026-11-26. The look's screenshot is a new image file under the review's folder

**Who:** Claude (pipeline builder), from pipeline review 10

**What.** Implements three clauses of 'Reviews of what a player handles look at it rendered' that review 10 found unenforced: an image file is recognised by its PNG, JPEG or WebP signature, not its name (F1); the path resolves under the review's folder, and one outside it is refused rather than crashing (F2); an image whose content is a blob already in HEAD is refused under any name (F3).

**Why.** Pipeline review 10 (docs/reviews/tools/pipeline-review-10.md) showed a 0-byte empty.png, ../../../../game/x.png and a renamed committed screenshot all passed. Residual unchanged: the pride answer is read from its first word (F5), and the tool cannot judge the description.

**Governs:** procedure/pipeline.py look_errors

**Licenses:** `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-11-26. A computed decision is one unit, keyed by its feature

**Who:** Claude (common-sense review thread), from note 77 after theory reviews 1-6

**What.** Note 77's rules 1-5 are adopted. A choose production with a run is typed by (choose, goal, feature, option set); the option picked is its result. It declares no picks, and construct refuses a choose production with both a run and picks. Its unit's anchor is constructed by anchor_order in three steps: a sampled row only if its family's certified support, restricted to the parameters where the trace's atoms are the unit plus earlier ones, gives every outcome the run returns on the bank (applies where Θ is enumerated or proof cells state the atoms); else the family step:<production> over the bank's input tuples plus the production's declared input domain; else, with no declared domain and one outcome on the bank, the decision is committed but is not a unit. construct refuses a declared domain on which in_bounds or run fails, or that omits an outcome the bank shows. An item whose Θ gives the decision one outcome is not evidence for it and cannot be its gate. §7.15 item 13's key stays for picks among rival productions and choices among admitted methods; note 15 §7.15 item 13 carries the pointer.

**Why.** Note 77 (docs/theory/77-two-way-decisions-are-one-unit-resolution.md): keyed by outcome, 41 of 55 grouped decision units had anchors a constant responder passes (note 38 C4); the key and the anchor construction remove that by construction. Passed theory review 6 (docs/reviews/theory/77-two-way-decisions-review-6.md). Implementation: procedure-p (construct.split typing, anchor_order, the refusals) and grade4-tools (drop picks, merge the 26 groups, declare the sign domains of cnt.decide_keep and card.decide_places_free). Residual: a computed decision written as a check falls outside the scope; the trace review catches it.

**Governs:** procedure/construct.py split and anchor_order; content/grade4/procedure/productions.py decision productions; note 15 §7.15 item 13

**Licenses:** `procedure/construct.py`, `procedure/tests/test_construct.py`, `content/grade4/procedure/productions.py`

## 2026-11-26. Template selection counts only functional foils and sizes number boards to the type

**Who:** Claude (common-sense review thread), from note 78 after theory reviews 1-6

**What.** Note 78's rules 2, 4 and 5 are adopted into note 15 §7.18 (pointer under rule 11). Rule 2: a drag template is infeasible at a step type when, at every required commit, the entry template has e at least the drag's and is faster for every operator vector of the durations box, operators shared. Rule 4: rule 11's largest least e uses g under the blind law uniform over the template's responses in R_T, the type's certified result set, where |R_T| >= 2, and rule 8's declared law where |R_T| = 1; rule 8's feasibility is unchanged. Rule 5: a number board for type T has one detent per value of R_T at hundred-chart positions (hundreds, tens, ones as chart, row, column), cells outside R_T not drawn; it is infeasible when R_T has a value outside 0-199 (two charts on grade 4's canvas) or one value. R_T is recorded: certify.py records each type's sorted whole-number results; prove.py's proofs declare them and replays refuse a result outside them.

**Why.** Note 78 (docs/theory/78-gesture-time-in-template-selection-resolution.md): grade 4 put every one of 47 number-board types on a 435-cell board although 31 never exceed 20, because rule 11 ranked e computed over padding. Passed theory review 6 with V1's wording (docs/reviews/theory/78-gesture-time-review-6.md). Applying rule 5 waits on the certify stage recording results and being re-run: the certificates predate the families (rel.arrays 60 vs 50, cnt.prev 10,499 vs 9,949). Implementation: grade4-tools (certify.py, prove.py, translate.py, TRANSLATE.md §1 board convention). Residual: the hundred-chart layout's last step over a 29-wide grid is a chosen convention; slips and fit to the written form are in note 79.

**Governs:** note 15 §7.18 rules 9 and 11; content/grade4/procedure/tools/certify.py, prove.py, translate.py; content/grade4/TRANSLATE.md §1

## 2026-11-26. check.py reproduces note 77's decision anchors

**Who:** Claude (procedure-p builder), implementing the decision 'A computed decision is one unit, keyed by its feature'

**What.** The implementation of 'A computed decision is one unit, keyed by its feature' in procedure-p: construct.signature refuses a computed decision with picks and a bad declared domain (construct.decision_declarations); construct.decision_inputs computes the bank's input tuples; construct.anchor_order places a computed decision by rule 3's three steps and returns the constant ones. check.py's anchor step passes the sampled bank's decision inputs (construct.decision_inputs) to construct.anchor_order and compares anchors.json's 'constant' list (note 77 rule 3 step 3) with the constructed one, as it compares the order and the anchors. It passes no support function, so rule 3 step 1 moves on from every sampled row until a stored artefact records the restricted support a check can read.

**Why.** Rule 12: the check reproduces the construction rather than restating it; without the inputs anchor_order refuses a subject with computed decisions, and without the comparison a stored 'constant' list could differ from the construction unseen.

**Governs:** procedure/check.py anchors

**Licenses:** `procedure/check.py`, `procedure/construct.py`, `procedure/tests/test_construct.py`

## 2026-11-26. Column digits are committed at their chart cell; acts after a wrong commit are graded on their actual inputs

**Who:** Claude (common-sense review thread), from note 79 after theory reviews 1-9

**What.** Note 79's results are adopted (pointer under note 15 §7.18 rule 10). In a family whose traces use pv.split and pv.compose, the layout is a chart: each product with a computed place (traced back to pv.split components) has a cell; each key's row (answer row if pv.compose reads it at every parameter, carry, regroup, else working) and the cell counts per column and row are maxima over the certified Θ, recorded by certify.py or stated by proof cells, and drawn at every parameter. A new carrier, the tray tile, and template, tile-to-cell (one tray per item, the union of R_T over its tray types; decoded by the cell), are declared for types whose every occurrence has a cell. A no-carry answer digit read by pv.compose under a key read only sometimes is a missing copy step (trace review). An answer cell waiting on a carry decision takes no gesture until it is committed, then the gesture of the committed outcome. In a test, after any wrong commit, acts stay available: out of bounds they are unscored, in bounds they are graded on their actual inputs; the session sets the right/wrong mark and a boolean unscored, and blame.ts skips unscored entries. The bounds table covers drag-carried inputs only; typed inputs need in_bounds and run as code or a declared field-language bound.

**Why.** Note 79 (docs/theory/79-column-digits-and-slips-resolution.md): the traces give every column digit a place, but all 108 grade 4 families took the neutral rack, so 503 bank commits put answer digits on a board apart from the numbers, failing rule 10. Passed theory review 9 (docs/reviews/theory/79-column-digits-and-slips-review-9.md) with EE1 applied. Owners: grade4-tools (chart layout, rows and counts, tray, bounds table, copy steps via the trace review), item-compiler and session (tray template, unscored and grading on actual inputs), game (blame.ts skips unscored). Open: the physical-size premise of the slip bound, put-back, long-division bring-down, time before practice.

**Governs:** note 15 §7.18 rule 10; content/grade4 translation layouts; interfaces/src/engine/session.ts log marks; game/src/core/blame.ts

## 2026-11-26. The session log marks each act on its actual inputs after a wrong commit in a test

**Who:** Claude (item-compiler and session builder)

**What.** Each session log entry carries the act's operand values (inputs), its mark for its unit (right) and unscored. The mark is the verdict until a wrong commit is kept in a test. After one, it is the item's gradeAct: the response against the production's run on the act's actual inputs, unscored when those inputs are outside the production's bounds. Undo restores the state before the wrong commit (where undo is offered: lessons and tests, not the guide, by note 110 rule 7; decision 2026-12-01 "Note 110 adopted: the guide is bounded at commit with no undo; lessons and tests keep the status quo until the undo draft lands"). A compiled item's gradeAct reads the operands' values from the state. While its offers bind each step to its trace inputs (theory 69 §4 not yet compiled), those are the trace step's inputs, so right is the trace verdict and unscored is false, as note 79 §2.2 states for that case.

**Why.** Note 79 §2.2 (rule of review 8 DD1), adopted 2026-11-26: blame.ts reads each entry's mark and skips unscored entries, and the grading belongs in the session log.

**Governs:** interfaces/src/engine/session.ts; interfaces/src/engine/compile.ts

**Licenses:** `interfaces/src/engine/session.ts`, `interfaces/src/engine/types.ts`, `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-11-26. Compiled items lay a chart family out on its chart, with a digit tray

**Who:** Claude (item-compiler builder)

**What.** For a family whose layout_id is chart, compileItem places each trace product in the cell the record reserves for it. The product's key is (column, production, ordinal), from the subject's placing function (grade 4: tools/chart.py place_of, the one certify counts with). The cell is the key's row in families[f].rows and the product's rank in that column and row, in trace order. A digit list the chart does not place is a number written into the chart, on the next given row. It refuses a chart family with no chart or rows, no placing function, more products in a column and row than the chart's counts, or one commit in two cells. An answer cell's step follows the decision taken on the value it is written from (the step's after), so the cell takes no gesture until that decision is committed. The item publishes its layout (chart and tray) and cellOf(key), the cell a commit writes; each cell is bound to one product, so this is public. A component of a product that a step reads is its own carrier once the product is committed, as a given's component already was, and a move's operands name it. A product's displayed value keeps a number a number. TraceStep.result is typed unknown, as traces store lists. The renderer draws the chart in full from the start (carry and regroup rows, the numbers written in, working and answer rows), the tray's tiles, and drops a tile or a dragged card on a cell as the commit that cell names.

**Why.** Note 79 §§2.1-2.2 (adopted 2026-11-26): the digit is committed at its place, the chart is drawn in full with counts fixed per family, tile-to-cell decodes by the cell, and the answer cell waits for the committed outcome. Note 79 §1: the place is computed from the stored inputs.

**Governs:** interfaces/src/engine/compile.ts; interfaces/src/render/ItemView.tsx

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/types.ts`, `interfaces/src/engine/chart.test.ts`

## 2026-11-26. The interfaces stage places chart products with the subject's placing function

**Who:** Claude (item-compiler builder)

**What.** When a family's layout is chart, compile_items.ts calls the subject's procedure/tools/chart.py place_of on every trace of that family's problems, once, at compile time, and refuses if the module is missing. It passes the places to compileItem and stores them with the family's chart, rows and tray in items.json. The generated index.ts rebuilds each item from those stored values, so the game never runs Python.

**Why.** Note 79 §1 and §2.2: the place is computed from the stored inputs, and certify counts the chart with the same function (grade 4 tools/chart.py, agreed with grade4-tools), so the compiler and certify cannot place a product differently.

**Governs:** interfaces/scripts/compile_items.ts

**Licenses:** `interfaces/scripts/compile_items.ts`

## 2026-11-26. A chart's given rows may be listed as given cells, and a product in a cell sits on a chart-cell

**Who:** Claude (item-compiler builder)

**What.** ChartLayout.given_rows is optional. When it is absent, the rows the numbers are written into are the record's cells with row "given", as grade4-tools writes them. The compiler gives every product that the chart places in a working, carry, regroup or answer cell the published carrier chart-cell. It does not ask the kit, because the kit's productCarrier has no layout and place_of decides which products have cells.

**Why.** Note 79 §2: a product's reserved place is its chart cell. grade4-tools' record lists the given rows as cells, and the kit cannot tell a cell product from a rack product without the layout.

**Governs:** interfaces/src/engine/compile.ts

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/types.ts`, `interfaces/src/engine/chart.test.ts`

## 2026-11-26. A chart cell's tray offers its digits, and a faster drag of equal evidence dominates

**Who:** Claude (common-sense review thread), from note 80 after theory reviews 1-3

**What.** Note 80's results are adopted (pointer under note 15 §7.18 rule 11). (1) The tile-to-cell tray of note 79 offers a chart cell's declared language, 0-9 (as the chart-field's one digit per place), not the union of R_T; a tray is a cell's response language shared by every type writing into the cell, unlike a type's board (note 78 rule 5). So pv.zero_out and pv.all_zero take the tray in every family; pv.add_ten and pv.digit_up keep boards. (2) Rule 6: a drag template A is infeasible at a step type when another drag template B with the same drag count and ranking e at least A's has the lower worst-case count of inspected items (carriers plus values, serial search) at every required commit of every instance; under the durations box with shared operators and a positive slope B is then faster for every operator vector. For the chart digit types the board's bound exceeds the tray's by n_t + r - 11, which gives boards for pv.ones and pv.tens jointly.

**Why.** Note 80 (docs/theory/80-response-carriers-per-item-resolution.md): under note 79 the zero types were typed in all 12 families (177 bank commits) inside otherwise dragged charts, and tray against board tied under rule 11. Passed theory review 3 (docs/reviews/theory/80-response-carriers-review-3.md). Implementation: grade4-tools (tray language in TRANSLATE.md §1 and the record; rule 6 in the selection). Open: whether rule 11 counts interface rules to learn (note 81), which decides the carry case.

**Governs:** note 15 §7.18 rule 11; content/grade4/TRANSLATE.md §1; the grade 4 record's template selection

## 2026-11-26. Template selection breaks remaining ties by the fewest response carriers in the build

**Who:** Claude (common-sense review thread), from note 81 after theory reviews 1-2

**What.** Note 81's rule 7 is adopted (pointer under note 15 §7.18 rule 11 (vi)). The last criterion of rule 11, before the canonical tie-break, is the smallest C, the number of distinct response carriers in the whole build, each counted once (an interface rule is learned once). Under it the carry case is pv.ones on the 0-9 tray and pv.tens on its board (rule 6 still decides pv.tens). A per-rule learning time that could place the criterion above rule 6 is an optional ask, which exits at A2 until the course plan counts carrying-column commits.

**Why.** Note 81 (docs/theory/81-learning-cost-in-template-selection-resolution.md): under notes 78-80 tray and board tied for pv.ones and the canonical tie-break decided it; cognitive complexity theory (Bovair, Kieras and Polson 1990) gives the direction that each distinct rule costs learning time before practice. Passed theory review 2 (docs/reviews/theory/81-learning-cost-review-2.md). Implementation: grade4-tools (rule 7 in the record's template selection).

**Governs:** note 15 §7.18 rule 11; the grade 4 record's template selection

## 2026-11-26. Coin prices scale with bought production, and puzzles pay on a bounded log gap scale

> **Superseded** by [decisions.md, "2026-11-26. Coin levels per building, priced on the reference path, and puzzle bonuses summed"](decisions.md#2026-11-26-coin-levels-per-building-priced-on-the-reference-path-and-puzzle-bonuses-summed) (2026-11-26). The text below no longer applies; follow the pointer.

**Who:** Claude, from Anthony's requirement (2026-11-26 project chat) that there always be an incentive to build up

**What.** The coin economy follows note 82's rules R1–R4, so that below the ceiling
every reachable state offers an investment that shortens the wait to the
next goal by a fixed fraction θ, an affordable goal, or the last part of a
goal where waiting is the play (property I(θ, η)):

- **R1.** Every coin price is b·Î^β, with Î the high-water mark of bought
  base production (memory excluded) and 0 ≤ β < 1.
- **R2.** Upgrade ladders are multiplicative with constant factor k and
  satisfy b_c/b_G ≤ θ − k^(β−1); additive upgrades are not used.
- **R3.** A puzzle pays a·Î·m̄·log((1+ε)/(g+ε)) with g its hypervolume gap,
  g = 1 at the reference point, and 0 < ε ≤ g_best where g_best > 0. It is
  strict for every improvement, including beyond the curated best, and
  bounded at the ideal point.
- **R4.** Each goal tier is a geometric ladder whose cheapest open rung
  costs at most h hours of income at the start of the game with full
  memory.
- Every investment's buy button shows the wait to its goal before and
  after the purchase, both at the current income.

β, θ, h, the ladders' ratios and the threshold spacing of note 76 are
**playtest stopgaps**: no stated objective weighs the incentive to build
up against time at a ceiling (note 82 Prop. 5), so their values are set
by playtest, not derived. The ask that would derive them
(`docs/ask-drafts/coin-incentive-strength.json`) stops at A2 until that
objective has a source.

**Why.** Note 82 shows fixed prices fail at both ends (Prop. 1), that R1–R4 meet I(θ, η) in every state below the ceiling (Props. 2–4, R2), and that the ceiling trade-off cannot be removed (Prop. 5). Independent review 3 passed.

**Governs:** Prices, returns and unlock cadence of coins; note 82

## 2026-11-26. Grade 4's record writes the place-value chart, the tray and the bounds table

**Who:** Claude (grade 4 thread, grade4-tools builder)

**What.** Grade 4's tools implement notes 78-81 on their side. certify.py records each type's whole-number results (as runs), the whole-number responses of context-drawn drags, the inputs of check types and the place-value chart (tools/chart.py: each product's column from its stored inputs, its key, row and the cells per column and row over Θ). prove.py's proofs declare results and a chart, and replays refute them. translate.py --record ranks e over R_T (note 78 rule 4) and records rule 8's e as e_declared, sizes each number board to R_T at hundred-chart positions (rule 5), offers tile-to-cell on the 0-9 tray where every occurrence has a chart cell (notes 79, 80), applies note 80 rule 6 between a board and the tray, labels each candidate's response carrier for note 81 rule 7, gives chart families (and the written anchors of chart steps, cut to one column) the chart layout with the rack infeasible, refuses a selected build whose canvas lower bound exceeds the canvas (review 10 FF3), and writes the per-item bounds table to bounds.json. pipeline.json declares bounds.json as a record output and tools/chart.py as an input of types and record.

**Why.** Decisions 'Template selection counts only functional foils and sizes number boards to the type', 'Column digits are committed at their chart cell; acts after a wrong commit are graded on their actual inputs', 'A chart cell's tray offers its digits, and a faster drag of equal evidence dominates' and 'Template selection breaks remaining ties by the fewest response carriers in the build' assign these to grade4-tools. The proofs' chart counts are the most their replays show, not yet argued column by column; they are flagged for the translation review.

**Governs:** content/grade4/procedure/tools/certify.py, prove.py, translate.py, chart.py; content/grade4/TRANSLATE.md §§1, 2, 4, 5; content/grade4/proofs

**Licenses:** `content/grade4/procedure/pipeline.json`

## 2026-11-26. Joint selection: feasibility on the declared law, and the fewest carriers last

**Who:** Claude (procedure-p builder), implementing notes 78 and 81 in construct.joint_best at the grade 4 builder's request

**What.** construct's joint selection (§7.18 rule 11) implements two adopted rules. Note 78 ('rule 8's feasibility is unchanged'): a type candidate is feasible by e_declared, rule 8's value on the declared law, where recorded; e (rule 4, the R_T law) stays the ranking value, the mode choice and e*. Note 81 rule 7: the last criterion before the canonical code is the least C, the distinct response carriers of the build; each type candidate names its 'carrier' (a string, or null for a drop onto the item's own objects, which note 81 §3 counts as no interface rule), and a candidate without the key is refused. C is not per type, so the fast path solves it exactly over the subsets of carriers two or more types could share, and returns 'too many' past 2^20 of them.

**Why.** Measured: grade 4's cnt.choose ranks at e 0 but has e_declared 0.999956, and joint_best found no feasible build, against rule 8. Rule 7 needs construct to count carriers across the build, which the per-type fast path could not. The fast path equals brute force on 5,400 random menus with shared, exclusive and null carriers (test_check JointSelection). Residual: the carrier names are the subject's interface data; construct counts them but cannot see whether two names are one carrier.

**Governs:** procedure/construct.py _score, joint_best

**Licenses:** `procedure/construct.py`, `procedure/tests/test_construct.py`, `procedure/tests/test_check.py`

## 2026-11-26. A declared decision domain must give two outcomes

**Who:** Claude (procedure-p builder), from procedure-p review 5 F1

**What.** construct.decision_units refuses a computed decision whose declared domain, together with the bank's input tuples, gives it fewer than two outcomes: its written anchor over that Θ would not separate. Note 77 rule 3 carries a pointer. The restricted support that would let rule 3 step 1 anchor on a sampled row is grade4-tools' to store (certify enumerates Θ); until it is stored and check.py reads it, step 1 moves on.

**Why.** Review 5 F1: run always 'keep', domain ['<'], ['>'], bank ['='] gave a non-separating written anchor, against note 77 rule 4 (an item whose Θ gives the decision one outcome is not evidence for it and cannot be its gate). Grade 4's two declared domains give both outcomes, so nothing stored changes.

**Governs:** procedure/construct.py decision_units; note 77 rule 3

**Licenses:** `procedure/construct.py`, `procedure/tests/test_construct.py`

## 2026-11-26. Game constants: the coin economy's stopgaps and its two R2/R4 derivations

> **Superseded** by [decisions.md, "2026-11-26. Game constants: coin levels by note 85 Rule S, on a toy reference path until the simulator's class run"](decisions.md#2026-11-26-game-constants-coin-levels-by-note-85-rule-s-on-a-toy-reference-path-until-the-simulators-class-run) (2026-11-26). The text below no longer applies; follow the pointer.

**Who:** Claude (the "Generate game constants from research" thread, builder of game-constants), at the request of the game builder implementing coins (notes 76 and 82)

**What.** constants.inputs.json gains ten provisional coin inputs under game/README.md choice 14 (COIN_PRICE_EXPONENT beta, COIN_LADDER_FACTOR k, COIN_INCENTIVE_THETA theta, COIN_INVEST_GOAL_RATIO b_c/b_G, COIN_GOAL_LADDER_RATIO r, COIN_GOAL_HOURS h, COIN_BASE_PRODUCTION, COIN_FLOURISH_LEVELS, COIN_THRESHOLD_FIRST, COIN_THRESHOLD_RATIO). game/tools/constants.py derives COIN_GOAL_BASE = (h/24) Î^(1-beta) ln(1+S0) (note 82 R4, S0 from the FSRS weights) and COIN_INVEST_BASE = (b_c/b_G) COIN_GOAL_BASE, both provisional by propagation, and refuses unless 0 <= beta < 1 (R1), k^(1-beta) > 1/theta and b_c/b_G <= theta - k^(beta-1) (R2). Irrational derived values are computed as 50-digit Decimals and written as the nearest double.

**Why.** Decision 'Coin prices scale with bought production, and puzzles pay on a bounded log gap scale' makes beta, theta, h, the ladder ratios and the threshold spacing playtest stopgaps, and R1, R2 and R4 the rules their values must satisfy. CLAUDE.md rule 12: the bases a rule determines from those choices are computed by the function implementing it, and a construction refuses inputs that break the rule. What it cannot enforce: R2 for per-building lines at their actual shares (note 82), and R4's income model (one opened building, income Î ln(1+S0) a day), which is the game builder's reading of note 76 and is reviewed with coins.ts.

**Governs:** game/tools/constants.py (coin_ladder_admissible, coin_goal_base); game/constants.inputs.json (COIN_*)

**Licenses:** `game/tools/*.py`

## 2026-11-26. Book I: trace review 14's box findings applied as input to translate's certification

**Who:** Claude, applying note 83 to trace review 14 (content/euclid-book1/reviews/trace-review-14.md); the trace review's declared question per the decision 'A review answers its declared question; other findings are handed on to their stage'

**What.** - *Every declared relation read once* (`declared_relations`, `item_readings`, `relation_through`): snapped incidences take part in Q1 per relation; a reading of points the statement constructs on a relation's lines (families.json `figure.on_lines`), or tied to a relation through the held lines and parallels, takes the relation's measure, in the item's readings and in a method's. Rule implemented: note 83 R1-R2 (trace review 14 S1, O1).
- *One angle stop* (families.json): the bound on each angle of a named figure is removed and each named triangle declares its collapse. Rule implemented: note 83 R3 (trace review 14 S3).
- *No reading between unrelated figures* (`figure.apart`, DOMAIN.md). Rule implemented: note 83 R4 (trace review 14 S2).
- *A held line fixes a line through two points apart* (`_through_known_line`). Rule implemented: note 83 R5 (trace review 14 M1).
- *Grids* (`tools/sweep.py`): strips on each snapped relation (families.json `relations`, `relation_measure`), short strips' reasons from their counts, and R2's oracle. Rule implemented: note 83 R6 (trace review 14 M2, M3).
- *The sweep stage moves after check* (pipeline.json), as the input to the translate stage's certification of the parameter ranges: the trace and its gates no longer wait on the box's grids.
- *The trace review's question* (pipeline.json): "Would a careful teacher accept this as showing every step a learner takes?" (note 15 §7.16 rule 2).
- Evidence: the bank regenerates with no stored trace changed; a full sweep at n 100 gives 3,400 sweep draws with 0 failures and 22,701 kept grid draws with 1 failure, a two-point reading note 83 leaves to the translate stage. The sweep stage is left stale until that stage's certification takes it up.

**Why.** Trace review 14's findings concern the box and its grids, which the decision 'A review answers its declared question; other findings are handed on to their stage' hands on to the translate stage's certification of the parameter ranges (note 15 §7.18). The work was in flight and is kept as that stage's input.

**Governs:** notes 64, 65, 74, 83; note 15 §7.16 rule 2

**Licenses:** `content/euclid-book1/procedure/productions.py`, `content/euclid-book1/procedure/pipeline.json`

## 2026-11-26. A family's items can be previewed without a pipeline run

**Who:** Claude (pipeline builder), from the second common-sense inspection's proposal

**What.** python3 procedure/pipeline.py preview <subject> <family> [--out DIR] runs the commands the subject declares as 'preview' in its pipeline.json ('{family}' and '{out}' substituted) in a scratch copy of the working tree, and copies the images they render to DIR with preview.json (subject, family, HEAD, whether the tree differed from HEAD, each image's hash). Nothing it runs reaches the repository, a ledger or a derived file, so the write path (rule 13) is unchanged. A subject without a 'preview' is told who supplies it: the subject's tools compile one family's items from current inputs, and the item compiler's builder renders them. The look step ('Reviews of what a player handles look at it rendered') and theory reviews about what a player sees attach its images.

**Why.** Measured (W1): no grade 4 item can be seen before a whole-subject certify-record-interfaces cycle of 2.5 hours or more, because record correctly refuses partial runs; notes 77-81 went through 27 theory-review rounds about what a screen would show with no screenshot, while rendering the compiler's own 47 + 38 fixture took about 20 minutes and showed the problems at once (second common-sense inspection). Residual (W9): a preview is not the build; its images show the current inputs, not a recorded build, and it renders nothing until a subject declares its commands.

**Governs:** procedure/pipeline.py preview; content/<subject>/procedure/pipeline.json 'preview'

**Licenses:** `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-11-26. The interfaces stage draws one number board per type over its results, and the chart's place labels

**Who:** Claude (item-compiler builder)

**What.** compile_items.ts no longer reads conventions.canvas.board_detents. For each number-board step type it reads that type's certified results R_T from the record's results runs and refuses a type with none, or with a value outside conventions.canvas.board_positions. It also refuses when board_positions is missing and a board is used. The instrument carries boards: {type: R_T}. The renderer draws one board per step type on the palette. Each detent is a value of R_T at its hundred-chart place (chart by hundreds, row by tens, column by ones), places outside R_T are left empty, and the drawn rows run from the first used to the last used. A drop names its step type. The chart's place labels come from the record's chart template (conventions.field_templates["chart-field"].places, lowest place first), drawn as column headings, and a chart family is refused without them.

**Why.** Decision 'Template selection counts only functional foils and sizes number boards to the type' (note 78 rule 5): a type's board has one detent per value of R_T at hundred-chart positions, with cells outside R_T not drawn. Note 79 §3: the place labels are part of the declared chart template. Reported by the common-sense review thread against compile_items.ts at c7a5db4: grade 4's record now writes board_positions and no board_detents, so the stage would refuse.

**Governs:** interfaces/scripts/compile_items.ts; interfaces/src/render/ItemView.tsx

**Licenses:** `interfaces/scripts/compile_items.ts`

## 2026-11-26. Compiled items are previewed by the game's renderer, one screenshot per item

**Who:** Claude (item-compiler builder)

**What.** interfaces/scripts/preview.ts <items.json> <out> takes a compiled-items/1 file (any subset of a subject's items, made by the subject's preview command). It writes it beside a generated index.ts into interfaces/src/__preview__ and serves interfaces/preview.html (src/preview.tsx) with vite. With the preinstalled Playwright it screenshots each item through ItemView twice: <item>-start.png as posed, and <item>-end.png after the first method's worked example is committed move by move through a lesson session. It removes the folder afterwards. It exits non-zero on a console error or on any refused move of the worked example. The generated index.ts text moves to scripts/index_source.ts, used by the interfaces stage and the preview alike.

**Why.** Decision 'A family's items can be previewed without a pipeline run': the pipeline builder's pipeline.py preview runs a subject's declared commands in a scratch copy and collects the images. The render half belongs to item-compiler. Decision 'Reviews of what a player handles look at it rendered' needs these screenshots. One index source keeps the preview from drawing items differently from the game's module.

**Governs:** interfaces/scripts/preview.ts; interfaces/scripts/index_source.ts; interfaces/scripts/compile_items.ts

**Licenses:** `interfaces/scripts/compile_items.ts`, `interfaces/scripts/preview.ts`, `interfaces/scripts/index_source.ts`

## 2026-11-26. A preview's writes outside its copy are refused and undone

> **Superseded** by [decisions.md, "2026-11-26. A preview lists changes to the real tree and never undoes them"](decisions.md#2026-11-26-a-preview-lists-changes-to-the-real-tree-and-never-undoes-them) (2026-11-26). The text below no longer applies; follow the pointer.

**Who:** Claude (pipeline builder), from pipeline review 12

**What.** pipeline.py preview compares the real repository's changed and untracked files (git status) before and after each preview command; a change there is undone where git can and the preview is refused. Images whose names collide once flattened are refused, not overwritten. The no-preview message names the subject's interfaces builder.

**Why.** Pipeline review 12: the copy links the real node_modules, so node_modules/.. and module real paths resolve into the repository, and 'nothing it runs reaches the repository' did not hold. Residual (W9): a write inside a git-ignored path (an installed node_modules folder) is not seen.

**Governs:** procedure/pipeline.py preview

**Licenses:** `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-11-26. A preview lists changes to the real tree and never undoes them

> **Superseded** by [decisions.md, "2026-11-26. A blessing may cite the existing decision whose text the change implements"](decisions.md#2026-11-26-a-blessing-may-cite-the-existing-decision-whose-text-the-change-implements) (2026-11-26), in part: the preview prints the changes it lists and no longer refuses for them, and the clause "a preview does not run alongside edits to the same tree" no longer applies. That it never undoes a change still stands.

**Who:** Claude (pipeline builder), from pipeline review 13

**What.** pipeline.py preview refuses when the real repository's changed or untracked files differ around a preview command, lists them, and touches nothing. A preview does not run alongside edits to the same tree: a change made meanwhile is reported as the command's possible write. This replaces the undo of 'A preview's writes outside its copy are refused and undone'.

**Why.** Pipeline review 13: the comparison sees every change to the working tree, not only the command's, so the undo could delete a review written during a 20-minute render or revert a builder's edit, and blame the command.

**Governs:** procedure/pipeline.py preview

**Supersedes:** `docs/decisions.md#2026-11-26. A preview's writes outside its copy are refused and undone`

**Licenses:** `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-11-26. The interfaces stage compiles one family into a file for a preview, and scripts are type-checked

**Who:** Claude (item-compiler builder)

**What.** compile_items.ts <subject> --family <id> --out <items.json> compiles only that family's bank problems, from the record in procedure/, into the given file. It writes no index.ts and nothing under interfaces/src. The pipeline stage passes neither flag. This fixes a duplicate declaration (places) in 65d2c30e that stopped the stage from loading. It went unseen because interfaces' tsconfig covered src only, so npm run typecheck now also checks scripts/ (tsconfig.scripts.json). preview.ts dedupes React, since pipeline.py preview links node_modules into its copy, and it reports a page that does not render together with its console errors. Grade 4's preview commands, run from content/grade4/procedure in the scratch copy: python3 tools/translate.py --preview {family} {out}/rec; cp {out}/rec/translation.json translation.json; cp {out}/rec/bounds.json bounds.json; npm --prefix ../../../interfaces run -s compile -- grade4 --family {family} --out {out}/rec/items.json; npm --prefix ../../../interfaces run -s preview -- {out}/rec/items.json {out}.

**Why.** Decision 'A family's items can be previewed without a pipeline run': the item compiler supplies the render half, and the one compiler, not a second one, has to make the previewed items. Measured: add_multi from translate.py --preview compiles and renders 2 items, 4 screenshots, with no console errors.

**Governs:** interfaces/scripts/compile_items.ts; interfaces/scripts/preview.ts

**Licenses:** `interfaces/scripts/compile_items.ts`, `interfaces/scripts/preview.ts`

## 2026-11-26. A refused stage run lists stray changes and never undoes them

**Who:** Claude (pipeline builder), from pipeline review 14's note

**What.** pipeline.py run, when files the stage does not own changed during the run, refuses, lists them, leaves the ledger unchanged and touches nothing. A stage does not run alongside edits to the same tree. This replaces the undo in 'Tool reviews 1 answered' item 2 (struck there), as 'A preview lists changes to the real tree and never undoes them' did for preview.

**Why.** Pipeline review 14 (note): the comparison sees every change made during the run, not only the tools', so the undo could revert or delete someone's edit made during a long stage and blame the stage. Measured: the grade 4 builder's first Euclid check run was spoiled when edits made during it were restored. Residual: a stray write by the tools is now left for the person running the stage to undo.

**Governs:** procedure/pipeline.py run

**Licenses:** `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-11-26. A number written into the chart is typed into the chart's next free row

**Who:** Claude (item-compiler builder)

**What.** In a chart family, a step whose product is a digit list that the chart does not place (pv.split's) is shown on the chart's next free given row, in the order the player writes the numbers. The rows are no longer bound to the trace's order, so two traces that order the rows differently no longer conflict. The renderer types a field with the parse 'digits, lowest place first' into that free row: one box per column under the place labels, with an Enter. It draws no separate field for it.

**Why.** Note 79 §2 and §3: the method writes each number into the chart, and the chart's place structure is the declared field template. Typing the digits in a box row away from the chart broke the fit to the written form, as the add_multi preview showed. The order of the given rows is not a step on any trace, so following the player's order poses nothing the trace lacks.

**Governs:** interfaces/src/engine/compile.ts; interfaces/src/render/ItemView.tsx

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/chart.test.ts`

## 2026-11-26. Review findings are measured defects, and behaviour-preserving changes need no review round

**Who:** Claude (thread: Find and cut overregulation in the workflow), from Anthony's remark of 22:50 UTC and note 87

**What.** - A review fails, and a change starts, only on a defect shown on the stored work, on the work in flight, or on an input the tool's ordinary use produces, which includes any input the tool's own rules reach from a state ordinary use produces (a reachable game state, a parameter in a governing note's domain). A failure the reviewer can produce only with an input ordinary use cannot produce (a hand-made file, a path no command writes, a write no declared command makes) is a residual line (W9), not a finding; if it later turns up in real work it is measured and W5 applies (note 87 R1; workflow-correction.md W1).
- A rename, a comment or wording change, or an inputs-only rerun of a stage the ledger records that changes no output value (only text such as a `why`), with the tool's tests unchanged and passing, needs no tool review round; a rerun that changes a value is reviewed. The builder says so in the commit message; the next review of a behaviour change covers it and can challenge the claim (note 87 R2; workflow-correction.md W8).

**Why.** Measured (W1, note 87 §1): pipeline reviews 10, 12, 13 and 14 turned planted inputs no worker had produced (a 0-byte PNG, a ../ path, a renamed screenshot, a write through node_modules/..) into four decisions and three kernel changes, one of which, an undo, would have deleted a review written during a render; verify's commit gate already covered derived files. 7 of 72 tool review files reviewed renames, comments or a `why` text only and found nothing; nothing required those rounds (verify.py tool_review_state only reports). Residual (W9): what ordinary use produces, and whether behaviour is kept, stay judgments the next reviewer can challenge.

**Governs:** docs/workflow-correction.md W1 and W8; every tool and theory review

## 2026-11-26. A blessing may cite the existing decision whose text the change implements

**Who:** Claude (thread: Find and cut overregulation in the workflow), note 87 R3 and R4; implementation handed to the pipeline tool's builder (W8)

**What.** - R3: a change to a procedure-class kernel file may be blessed by an existing decisions.md entry that already names the file on its **Licenses:** line, when the change brings the file into line with that entry's text (a review's fix, or a clause the entry states). The commit message says what the old code misread (W7). A new entry is needed only when the change alters the rule the file implements. verify.py's 'needs a decisions.md entry added in this commit' refusal is narrowed to that case; until the pipeline builder lands it, the verifier still asks for a new entry.
- R4: pipeline.py preview prints the changes it sees in the real tree around a command and does not refuse for them; the clause 'a preview does not run alongside edits to the same tree' of '2026-11-26. A preview lists changes to the real tree and never undoes them' no longer applies. The commit gate (verify.py through the git hooks) stays the gate for derived files.

**Why.** Measured (note 87 §1): 65 of 165 decisions.md entries (101 of 254 KB) exist to license a kernel change, and at least 19 restate text an earlier entry already decided (review fixes, clauses carried out, a pinned version bumped then superseded within the hour). Every thread reads the decisions that mention its task, so the restatements are a reading cost on all work. Subject-class kernel files may already cite a review or note; R3 gives procedure files a narrower form of the same. 'To make it pass' stays refused: the cited entry must state the behaviour produced, and the tool's reviewer checks the diff against it. R4: the preview's refusal duplicates the commit gate for derived files, and otherwise only refuses a 20-minute render because the worker edited something meanwhile. Residual (W9): a misdescribed fix can cite an old entry; the tool review catches it.

**Governs:** procedure/verify.py kernel_findings; procedure/pipeline.py preview; CLAUDE.md rule 13

**Supersedes:** `docs/decisions.md#2026-11-26. A preview lists changes to the real tree and never undoes them`

## 2026-11-26. verify and pipeline carry out note 87 R3 and R4

**Who:** Claude (pipeline builder), implementing '2026-11-26. A blessing may cite the existing decision whose text the change implements'

**What.** verify.py's commit check and pipeline.py bless accept, for a procedure-class kernel file, a blessing that cites an entry already in HEAD when that entry's **Licenses:** line, as it stands in HEAD, names the file; otherwise a new entry is still needed. A Licenses line added to an old entry in the same commit does not count. pipeline.py preview prints the changes it sees in the real tree and does not refuse for them. pipeline.py run keeps refusing a run whose tools changed files the stage does not own: that refusal is the stage's provenance (rule 13), not a duplicate of the commit gate, and R4 does not name it.

**Why.** The entry it implements has no Licenses line, so this one licenses the files. Reading the cited entry's Licenses from HEAD closes the hole R3 would otherwise open: any old entry could be made to license any file by editing its Licenses line in the blessing commit.

**Governs:** procedure/verify.py check_kernel; procedure/pipeline.py bless, preview

**Licenses:** `procedure/verify.py`, `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-11-26. The look's image checks warn, and the status block leaves CLAUDE.md

**Who:** Claude (thread: Find and cut overregulation in the workflow), note 87 R5 and R6, from note 87 review 1 §3; implementation handed to the pipeline tool's builder (W8)

**What.** - R5: pipeline.py look_errors' image checks (image signature, under the review's folder, not a blob in HEAD) print a warning and no longer refuse. The look itself (a screenshot, a description, and a Yes or No to 'Would I be proud of it?', where a No cannot pass) stays a refusal.
- R6: pipeline.py status --write-claude writes the generated status block to docs/status.md; CLAUDE.md keeps one line linking it, and the edit guard's generated region moves with it. Until the builder lands it, the block stays in CLAUDE.md.

**Why.** Note 87 review 1 §3. R5: the three checks came from pipeline review 10's planted inputs, which R1 makes residuals; the look they serve stays. R6: 84 of the last 400 first-parent commits on main touch CLAUDE.md, 43 of them review or status commits, and concurrent threads resolve conflicts there by hand; the block's one protection, current state on start, is kept by the linked file and by pipeline.py status, the first command rule 13 requires. Residual (W9): a reused or misplaced screenshot is no longer refused; the next reviewer sees the warning in the record.

**Governs:** procedure/pipeline.py look_errors and status --write-claude; procedure/hooks/protect.py GENERATED; CLAUDE.md status section

**Licenses:** `procedure/pipeline.py`, `procedure/verify.py`, `procedure/hooks/protect.py`, `procedure/tests/test_pipeline.py`, `procedure/tests/test_protect.py`

## 2026-11-26. A look that finds a wrong template prompts a reading of the source's assessed act

**Who:** Claude (thread: Re-inspect content generation with common sense), note 86, passed review 4

**What.** Adopt note 86 §7. (1) A look that finds a step's template wrong, or an act already applied without a family source, prompts a reading of the family's checked method for the step's assessed act. A stated act is kept as a sourced chosen input, written before candidates, and applied by §3.1 as feasibility ahead of rule 11: its form under rule 8 and resolution §3 (c,d) (templates offering the string's full declared language pass, menus narrowed to results or finished values fail, rule 9 keeps multi-character strings in fields), its relation under rule 10, and a relation the registered signature lacks goes to the trace stage under rule 2. If no template survives, the family has a reportable obstruction unless the vocabulary is extended under rule 6 and re-certified. An unstated act changes nothing. (2) A finding the source does not settle becomes a rule 11 proposal only by derivation from the objective with sources in range. (3) A proposal, or a rerun after an act is recorded or removed, that changes what a player sees attaches before and after previews, and its review looks at them. Grade 4's assessed acts move from the WRITTEN constant in translate.py into a sourced input file read by the tool; that change is grade4-tools' through docs/workflow-correction.md and needs its own licensing decision.

**Why.** A screen judged wrong was being answered by new rule 11 criteria built from sources outside their range (notes 78-81) and reviewed without a screen. The source's act is what rule 1 already says decides; this routes the look's finding there, adds no selection criterion, and makes two builders reading the same source reach the same build (C1). Reviews 1-4 of note 86.

**Governs:** note 15 §7.18 rules 1, 8, 10, 11, 14; CLAUDE.md rule 5

## 2026-11-26. Coin levels per building, priced on the reference path, and puzzle bonuses summed

**Who:** Claude, from Anthony's 2026-11-26 requirements (22:10, 22:20) and the 2026-11-24 balance target; note 85 passed review 5

**What.** The coin economy follows [note 85](theory/85-coin-parameters-from-the-balance-objective-resolution.md) (reviews 1–5; review 5 passed):

- **Puzzle bonuses are summed, then multiply income (rule B).** Income is Y = X·F with X the base production and F = 1 + Σ_p B_p. No price depends on F. ~~The budget F_max = κ ≈ 3.3 (note 11's pace spread) is a stated choice. Each puzzle gets an equal relative step, B̄_p = r·(1 + Σ of puzzles opened earlier on the reference path), r = κ^(1/P_total) − 1; the construction may give the earliest puzzles larger steps within κ.~~ (Amended 2026-11-26, [note 88](theory/88-puzzle-budget-and-monument-sizes-resolution.md) §1.) Each puzzle's full-score step B̄_p is at least the floor of note 88's Rule B′ (the least vector with B̄_p ≥ (k − 1)·s_max(t)·(1 + Σ_{q≠p open at t} B̄_q) at every t on the reference path), which keeps it the best upgrade. Above that floor, the budget and k are computed by note 88 §4 Prop. 4 from Anthony's 2026-11-27 rules (completion, leave one out with horizon δ₊, equal log shares k^(ℓ_max−1) = F_max), on a reference path with every puzzle at the curated best; puzzles that open too late for the leave-one-out rule are refused by name pending the question in note 88 §4. B_p(g) = B̄_p·log((1+ε)/(g+ε))/log((1+ε)/(g_best+ε)), with 0 < ε ≤ g_best where g_best > 0. Monument puzzles count in P_total, ordered by the reference's purchase time.
- **Each building has its own line of levels.** (Amended 2026-11-27, Anthony 00:36: a building's level is the count of its upgrades bought, not a specific item. The player chooses which of the building's flourishes each upgrade buys, in any order; they are mechanically identical, and price, gate and production depend only on the count.) Level ℓ multiplies that building's base production by k, is that building's flourish, costs p(ℓ) (the same on every building), and needs L ≥ τ(ℓ). Level 1 opens the building. There is no town-wide index.
- **Rule S (the schedule).** On the reference path (amended 2026-11-27, note 88 §4: the fastest member following the planner with every open puzzle at the curated best, from the planner simulator; before, ~~the pointwise lower envelope of income and cumulative coins over note 11's class at each content state~~; note 88 §4 lists which guarantees then hold only for members at least as rich): p(ℓ) = δ₋·Y_ref(t_ℓ), τ(ℓ) = L_ref(t_ℓ − δ₊) (0 when t_ℓ < δ₊), ℓ_max = the reference frontier at completion t_c; δ₋ = 1 day (derived from the day lattice, decision "The game stamps practice on the memory model's day lattice"). δ₊ = 7 days (amended 2026-11-27: sourced from Anthony's statement of the longest absence to serve, `docs/vision/anthony-in-his-own-words.md` §6; note 88 §2 item 4). So every opening is free.
- **Rule M (monuments).** Monuments open by the units their puzzles use (note 76 §4 item 6). (Amended 2026-11-27, note 88 §4c, review 7 passed: each monument holds exactly one puzzle and is its diegetic place, Anthony 00:42. ~~Its price is 0, on the reading that a monument has no role but its puzzle's place~~ (superseded by Rule M″ below, Anthony 2026-11-27 01:09). Its price is the coins the reference's base production earns over the return after its opening, p_j = C_j = ∫_{o_j}^{o_j+δ₋} X_ref dt, fixed then: more than a level (d·Y_ref), at most what a player earns in one daily session when its puzzle bonus makes up for its lag behind the reference's levels (players who skip puzzles need about 1.3 sessions), and the largest such, since "saving up for sounds right" and "a meaningful cost" (note 88 §4c Rule M″, review 12 passed with AH1–AH3 applied); the calculation refuses when d·Y_ref(o_j) ≥ C_j, where no price is both, and when the reference has not bought a monument by o_j + δ₋. (Earlier, note 88 §4c Rule M′, review 10 passed: zero is not always the least-budget price, but Prop. 7 shows the least budget is not the rule for a monument's price, since a price moves d, every member's coins and possibly the puzzle's opening, which Prop. 1's premise excludes; a monument whose only role is the place of its puzzle takes the one price that leaves the coin economy as it is without it. the other reading, a goal saved for, rests on the 2026-11-26 entry and its striking of "costs nothing"; Anthony is asked which he means, and the game runs on p = 0 meanwhile; the saving reading would need a saving length no source gives): it is bought, and its puzzle opens, at o_j or the next return; ~~A monument's size D_j … not yet determine it~~. The rest of Rule M stands.) The reference path saves for each open monument until bought, and Rule S's times are computed with them bought. A monument the reference would buy after t_c is refused. No member has purchases left after its content is complete.
- **k.** ~~k* = 1 + min over t and open p of [B̄_p/(1 + Σ_{q≠p, open} B̄_q)]/s_max(t) on the reference path. Conditional on rule B's split.~~ (Amended 2026-11-26, note 88.) The budget is now computed from k, so k* no longer fixes k. k is computed by note 88 §4 Prop. 4 (the least k solving its nested calculation in k and F_max), subject to Rule B′.
- Every value above is computed from the class pace data on the planner simulator's reference path, by one function per rule in `game/src/core` that takes the reference path as data, never typed (rule 12; Anthony, 2026-11-26 23:08: a number that comes from a calculation is implemented as that calculation, and trial and error is not a calculation). Figures such as κ ≈ 3.3 or k* ≈ 1.4 in note 85 illustrate outputs; they are not inputs. Where an input has no derivation yet, the tool refuses rather than taking a stand-in.

**Why.** Anthony (2026-11-26, 22:10 and 22:20) asked for puzzle bonuses that add and then multiply income, per-building upgrades with cheap catch-up for new buildings, and upgrades that finish when the content does with no busy work after; on 2026-11-24 he stated the balance target ("ride that edge"). Note 85 derives the schedule from that objective (O1 something affordable at each daily return, O2 not everything affordable, O3 nothing left after completion) and shows: a product of puzzle factors spreads income exponentially, so the sum is used; F outside prices makes every puzzle improvement shorten every wait; level ceilings for slower members are forced (Prop. 7); a goal at every ceiling and no post-content tail cannot both hold with shared prices (Prop. 8), and note 76 D3 with O3 choose no tail. It also fixes game review 15's dead zone (every level is both flourish and investment) and its openings that lengthened waits. What it cannot enforce: players outside note 11's class, the stated toy shares of full ceilings for slower members (up to about 39–46% of the slowest member's daily returns) until the simulator measures them, and k below k* if a bound on note 76 Prop. 6's compounding residual is adopted.

**Governs:** the puzzle bonus form, coin prices, knowledge gates of coin items, monument prices, the level factor k

**Supersedes:** `docs/decisions.md#2026-11-26. Coin prices scale with bought production, and puzzles pay on a bounded log gap scale`

## 2026-11-26. Game constants: coin levels by note 85 Rule S, on a toy reference path until the simulator's class run

> **Superseded** by [decisions.md, "2026-11-26. Game constants: no toy stand-ins for note 85's computed coin values"](decisions.md#2026-11-26-game-constants-no-toy-stand-ins-for-note-85s-computed-coin-values) (2026-11-26). The text below no longer applies; follow the pointer.

**Who:** Claude (the "Generate game constants from research" thread, builder of game-constants), at the request of the game builder implementing note 85

**What.** The coin inputs of note 82 (beta, theta, b_c/b_G, the goal ladder ratio and hours, flourish levels, threshold spacing) and its two derived bases are removed. COIN_RETURN_DAYS = 1 and COIN_GATE_LEAD_DAYS = 7 are sourced from the decision 'Coin levels per building, priced on the reference path, and puzzle bonuses summed'. COIN_LEVEL_FACTOR = 7/5 (a stand-in for k*, which needs puzzles) and COIN_TOY_DAYS = 200 are provisional under game/README.md choice 14; COIN_BASE_PRODUCTION stays. game/tools/constants.py derives COIN_LEVEL_PRICES and COIN_LEVEL_GATES by Rule S (coin_reference_schedule) on a toy reference path, labelled as a stand-in: one lesson a day, new buildings at m = ln(1 + S0), F = 1, no monuments, the cheapest affordable level bought first (oldest building on ties), the frontier's next level priced at delta_- Y_ref when the reference first buys it; tau(l) = L_ref(t_l - delta_+). The path is exact in units of u m. l_max is the toy frontier at its last day (6 at these inputs). p(1) = tau(1) = 0 come out of the rule. It refuses k <= 1 and decreasing prices.

**Why.** The decision says every value a rule determines is computed from the simulator's reference path, never typed, and that until that run exists the game's values are labelled stand-ins; Rule S is the rule, so the stand-ins are computed by it on a toy path rather than typed (CLAUDE.md rule 12). What it cannot enforce: that the toy resembles the class's lower envelope (it has no reviews, monuments or puzzles, and one lesson a day); the toy is replaced when the planner simulator's class run is declared as a research stage.

**Governs:** game/tools/constants.py (coin_reference_schedule); game/constants.inputs.json (COIN_*)

**Licenses:** `game/tools/*.py`

## 2026-11-26. Game constants: no toy stand-ins for note 85's computed coin values

**Who:** Claude (the "Generate game constants from research" thread, builder of game-constants), at the request of the game builder after Anthony ruled out stand-ins

**What.** COIN_LEVEL_PRICES, COIN_LEVEL_GATES, COIN_LEVEL_FACTOR and COIN_TOY_DAYS and the toy reference path in game/tools/constants.py (coin_reference_schedule) are removed. Note 85's computations (Rule S, rule B, k*) move into game/src/core, fed by the reference path as data, and the game offers no level whose numbers cannot yet be computed. The stage keeps COIN_RETURN_DAYS = 1 and COIN_GATE_LEAD_DAYS = 7 (sourced delta_- and delta_+) and COIN_BASE_PRODUCTION (u, the coin unit, provisional under choice 14).

**Why.** Anthony (via the game builder, 2026-11-26): values that come from a calculation are computed by that calculation, not entered as constants, so a toy stand-in typed into the constants is ruled out; this is CLAUDE.md rule 12 applied to the decision 'Coin levels per building, priced on the reference path, and puzzle bonuses summed'. What it cannot enforce: that the core computes Rule S from a declared reference path; that is the game tool's to review.

**Governs:** game/tools/constants.py; game/constants.inputs.json (COIN_*)

**Supersedes:** `docs/decisions.md#2026-11-26. Game constants: coin levels by note 85 Rule S, on a toy reference path until the simulator's class run`

**Licenses:** `game/tools/*.py`

## 2026-11-26. A template's response may differ from its product: the kit's product() says what it sets

**Who:** Claude (item-compiler builder)

**What.** TemplateKit gets an optional product(template, step, response, at). It returns the product, as canonical JSON, that a response sets at a step, or undefined when that cannot be computed yet. The compiler offers the kit's responses as before. A response is right exactly when its product is the step's result, and the compiler refuses a step where no listed response, or more than one, gives the result. A right commit sets the step's result. A wrong one kept in a test sets nothing, as now. G10 reads the product a move sets, not its response. Without product(), a response is its own product, so nothing changes for grade 4.

**Why.** Book I's cite template (content/euclid-book1/TRANSLATE.md §5, agreed with book1-translate): the player drops a proposition card, so the response is the card and the product is its result on the step's inputs. The trace stores the result, and §7.16 rule 4 makes the result the step's product. A wrong card's product waits on the production evaluator (theory 69 §5).

**Governs:** interfaces/src/engine/compile.ts

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-11-27. Coin budget and level factor from the completion, leave-one-out and balance rules

**Who:** Anthony's rules of 2026-11-27 00:20 and 00:12; note 88 §4 by Claude, review 4 passed

**What.** The coin budget and the level factor k follow [note 88](theory/88-puzzle-budget-and-monument-sizes-resolution.md) §4, from Anthony's 2026-11-27 rules (completion, leave one out, balance in the limit; `docs/vision/anthony-in-his-own-words.md` §6):

- **Reference.** Rule S's reference path is the fastest member following the planner with every open puzzle at the curated best (B_p = B̄_p). Members at least as rich keep all of note 85's guarantees. A member with F below F_ref waits up to F_ref/F_member returns for a level and has a post-content tail, both shortened by any puzzle improvement (note 88 §4 table).
- **Balance (c).** Equal log shares in the limit: k^(ℓ_max − 1) = F_max. (Amended 2026-11-27, note 88 §4b, review 5 passed: ℓ_max = 12 is a content input from Anthony's 00:33 message; levels cost d days of reference income with d computed by bisection so the reference finishes at t_c + δ₋, refusing if finish times are not ordered as d, O1 needs d ≤ δ₋, and k = F_max^(1/11) by monotone iteration.)
- **Leave one out (b).** With I_p = ∫_{o_p}^{t_c} X dt / X_c on the reference path and h = δ₊ = 7 days (the weakest reading the sources support), a_p = (h − δ₋)/(I_p + h) (amended 2026-11-27 for late puzzles, note 88 §4a, review 5 passed: the reference buys everything by t_c + δ₋, the last purchases are levels, and Rule M places the last monument early enough for its puzzles to meet the rule), B̄_p = a_p·F_max, F_max = 1/(1 − Σ_p a_p). This is first order and sufficient.
- **The calculation (note 88 Prop. 4, amended by §4d after game review 17; review 8 passed).** ~~Inner: F*(k) by iterating F = Φ(k, F) from 1, checked to rise and settle, refusing otherwise or when Σ a_p ≥ 1. Outer: the least k with (ℓ_max(k, F*) − 1)·log k ≥ log F*(k), found by the monotone iteration k ← min(F*(k)^(1/(ℓ_max(k) − 1)), next breakpoint of ℓ_max), with breakpoints found by bisection to adjacent doubles (no chosen grid), capped at Rule B′'s ceiling 1 + min_t 1/(s_max(t)·(P(t) − 1)). It reports any log-share gap left by ℓ_max's integer jump, refuses at the cap, and reports k = 1 for a course with no puzzles. Rule B′ must hold at the result.~~ Both steps take the least sufficient value: the least v ≥ 1 with v ≥ T(v), where T is Φ(k, ·) for the budget F and F*(k)^(1/(ℓ_max − 1)) for k, computed on the path v produces. Bracket it by iterating v ← T(v) from 1 until v ≥ T(v), then bisect to adjacent doubles and return the upper end. Refuse if the iterates neither reach the requirement nor keep rising, if Σ a_p ≥ 1, at Rule B′'s ceiling, or if the bisection's evaluations show more than one sign change. On a step path the answer is the least evaluated v meeting the requirement. Report a jump across the requirement; at a jump, split the budget's slack by one common factor, B̄_p = c·a_p·F with c = (F − 1)/(F·Σ a_p). Report k = 1 for a course with no puzzles. Rule B′ must hold at the result.
- **Late puzzles.** While any puzzle makes Σ a_p ≥ 1, the calculation refuses and lists the puzzles latest-opening first with their a_p; none is excluded on its own. Whether the leave-one-out rule covers puzzles that open near the end is a question put to Anthony (note 88 §4).
- **Skills (d).** "Mastering every skill but one" is one lesson never passed; it blocks everything by construction (no building, no line, no monuments using its units). A lapsed unit is still mastered (note 88 §4a).
- **Where it runs.** One function per step in `game/src/core`, taking the simulator's reference path as data. Nothing is typed.
- **Monuments.** One puzzle each, priced at C_j, the reference's base coins over the return after its opening, and saved for (note 88 §4c Rule M″ from Anthony's 01:09 answer, Prop. 7; refused when a level then costs C_j or more); §2's φ and D_j are withdrawn.

**Why.** Anthony (2026-11-26 23:08) ruled that a number coming from a calculation is implemented as the calculation, never typed. On 2026-11-27 he stated the rules that set the puzzle and level rewards: everything bought at about content completion, a really good scorer missing one puzzle unable to buy everything in reasonable time, and levels and puzzles of equal importance in the limit. Note 88 §4 turns them into a calculation, and review 4 passed it. It supersedes note 85's chosen budget κ and k* as fixers of the budget and k. What it cannot enforce: the first-order leave-one-out wait understates the true wait (so the budget is sufficient, not least), existence and uniqueness of the solution are not proved (the calculation refuses when it cannot bracket one), and late-opening puzzles await Anthony's answer.

**Governs:** the puzzle budget, the level factor k, Rule S's reference path

## 2026-11-26. Book I: the translate stage's first part, the step types (note 15 §7.18 rules 6-9; note 69 §4)

**Who:** Build teaching interfaces for each skill

**What.** Book I's translate work is two stages. The first, types, runs before the sweep (it reads none) and runs tools/translate.py, which publishes the instrument of content/euclid-book1/TRANSLATE.md §1 as data and writes translation_types.json: for each step type of the bank, its candidate templates and e at every commit. Decisions take option-drop, suppositions suppose, base gestures their gesture's template, every other step cite. Cite counts every palette card on every legal binding of the visible carriers (note 69 §4 rule 4) and records e at the trace step's own binding beside it (the compiler's present offers). The second, translate, is the record (translation.json: layouts, certificates from note 83 and the sweep, the joint selection) and has no tool yet; translate.py --preview builds one family's record for a look.

**Why.** W3: the stage had no tool. The coordinator made this thread the stage's builder (2026-11-26 22:44 UTC). Measured on the bank: 81 step types, 1,215 commits; one type (g.point, at a free point, one commit) has no candidate with e > 0.

**Governs:** note 15 §7.18; note 69 §§4-5

**Licenses:** `content/euclid-book1/procedure/pipeline.json`

## 2026-11-27. A carrier shows its subject's words through the kit's face

**Who:** Claude (item compiler builder)

**What.** TemplateKit gains an optional face(carrier, value): the words a carrier of a published template shows for a value. compileItem passes it to Item.face, and the renderer shows it in place of the plain value where it is defined. The subject's translate thread writes it in the subject's kit; the renderer and compiler hold no subject words. With it the renderer draws Book I's instrument as content/euclid-book1/TRANSLATE.md §§1 and 5 publish it: the figure from its carriers' values, the ordered operand group as a strip (a click appends, an entry's click removes), the palette's cards dropped on the strip or clicked to cite them on the group, and one row of option chips per step type.

**Why.** TRANSLATE.md §1 publishes fact-cards and proposition-cards 'in Book I's words' and §5 asks the item compiler for the figure carriers and the ordered operand strip. A face computed by the renderer would put subject words in a file that must hold none (ItemView's header), so the words come from the kit, the subject's chosen input (note 56 §4). Option chips per step type keep two decisions that share a template from showing as one vocabulary.

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/types.ts`

## 2026-11-27. Book I: a named figure whose centre the methods construct is read at half the bend (note 83's question left to translate)

**Who:** Build teaching interfaces for each skill (Book I translate builder)

**What.** A family may declare that its methods construct its named figure's centre (families.json figure.centre). The box then reads the named figure's corner triples at half the bend (productions.py declared_relations). bisect_parallelogram_from_point declares it. Recorded in content/euclid-book1/TRANSLATE.md §4.

**Why.** Note 83 left one question to the translate stage: a reading of two points, one the midpoint of two others, is that pair's coincidence at half its measure. The instrument (TRANSLATE.md §1) guarantees legibility only at the margin, and the learner sees the midpoint at half the pair's distance, so the half measure must clear it. Measured (W1): the sweep failed 8 of 7,500 grid draws on bisect_parallelogram_from_point, every one with the named figure between 1° and 2° from a collapse, at readings through the centre O or the line through it. With the declaration the box leaves those draws out and the family's sweep has no failure; the stored problem's least relation measure is 7.8°. The old code read the stop at the full bend, which admitted figures whose centre readings fall within the margin.

**Governs:** note 83; content/euclid-book1/TRANSLATE.md §4

**Licenses:** `content/euclid-book1/procedure/productions.py`

## 2026-11-29. Book I types stage: tool review 1 answered (blind law, right acts, places, suppositions, a tool tray)

**Who:** Build teaching interfaces for each skill (Book I translate builder)

**What.** translate.py publishes the blind law it computes (every legal binding) and counts in a every act equal to an enabled step of an alive method (note 69 §4 rule 2), with the step's own act in every ordering within sorts. Decisions count bindings × options. place-on reaches the edge of the figure's frame, crosses circles too, counts a by the objects the point is on, and is ineligible where no place makes the step. Suppositions are typed in the fact-field. join, produce and circle take one template, tool: a tool-card of the tray dropped on two points. State lists only non-empty sets. Card faces are a chosen input, domain/faces.json, copied into conventions.faces.

**Why.** Tool review 1 (docs/reviews/tools/book1-translate-review-1.md) failed the stage on F1-F5, each measured; the item compiler reported that one drop of a point on a point cannot say which of join, produce or circle is meant. Measured after the change: plan has e ≤ 0 at 18 of its 19 commits, in 8 problems of 8 families, where every option is a stored method (corrected after tool review 3, R3-1: the first count read a record truncated to 5 sites) (any choice is right under note 69 §4 rule 2), and the free point keeps e = 0; every other type has a candidate with e > 0.

**Governs:** note 15 §7.18 rules 6-9; note 69 §4; content/euclid-book1/TRANSLATE.md

**Licenses:** `content/euclid-book1/procedure/pipeline.json`

## 2026-11-29. The game pipeline declares the reference path (note 90)

> **Superseded** by [decisions.md, "2026-11-30. The town is a content file per subject, and the coin stages run for every subject with a DAG"](decisions.md#2026-11-30-the-town-is-a-content-file-per-subject-and-the-coin-stages-run-for-every-subject-with-a-dag) (2026-11-30) in its paths only: the stage now runs for every subject with a DAG and writes game/content/<subject>/reference.json. The rest below still applies.

**Who:** Claude (the "Generate game constants from research" thread, builder of game-constants, which holds game/pipeline.json), at the request of the reference-path thread

**What.** game/pipeline.json declares stage reference-path before the coin schedule: it runs `npx tsx tools/reference_path.ts content/stub-dag.json` (note 90 Rule R, the planner simulator's class run) and records its stdout as content/stub-reference.json. Its inputs are the DAG, the tool, the core modules (constants.generated.ts among them) and the content schema, so it goes stale when the provisional inputs it inherits change (TUNING.standardDayMin, PLANNER_HORIZON_DAYS, PLANNER_ROLLOUTS; note 90 §2). The tool belongs to the reference-path thread.

**Why.** Note 90 makes the reference path a derived artefact of the content and the game's own rules, and CLAUDE.md rule 13 writes derived artefacts only through a declared stage with recorded provenance; note 88 §4's coin schedule reads it. What it cannot enforce: that the path's provisional inputs are settled; the stage only records which ones it was run under.

**Governs:** game/pipeline.json (reference-path)

**Licenses:** `game/pipeline.json`

## 2026-11-29. The game pipeline computes the coin schedule at build time (notes 85, 88)

> **Superseded** by [decisions.md, "2026-11-30. The town is a content file per subject, and the coin stages run for every subject with a DAG"](decisions.md#2026-11-30-the-town-is-a-content-file-per-subject-and-the-coin-stages-run-for-every-subject-with-a-dag) (2026-11-30) in its paths and its ℓ_max source only: the stage now runs for every subject with a DAG, writes game/content/<subject>/coin-schedule.json, and reads ℓ_max from the town file's flourishes. The rest below still applies.

**Who:** Claude (game-constants builder), at the coordinator's request, agreed with the game builder

**What.** game/pipeline.json declares stage coin-schedule after reference-path. It runs game/tools/coin_schedule.ts, which calls coinSchedule of game/src/core/coin-schedule.ts with path = content/stub-reference.json's `path` (note 90 Rule R) and levels = the length of content/stub-dag.json's `flourishes` (ℓ_max is content, note 88 §4b), and records stdout as game/src/content/coin-schedule.generated.json. Its inputs include the core modules, so it goes stale when the calculation or any constant changes. The stage belongs to game-constants (procedure/owners.json); the calculation stays with the game builder, who switches the game to read the generated file.

**Why.** CLAUDE.md rule 12 and Anthony's ruling that a calculated value is implemented as the calculation: the schedule is a derived artefact, so it is written by a stage with recorded provenance (rule 13, note 66) instead of being recomputed at load, which review 19 measured at minutes on a course with puzzles.

**Governs:** note 85; note 88 §4; note 90

**Licenses:** `game/pipeline.json`

## 2026-11-29. Book I types stage: tool review 2 answered (a frame read from the visible points, the suppose drag row, tools on distinct points)

**Who:** the book1-translate builder, on tool review 2 (R2-1, R2-2) and the item compiler's report of same-point tool pairs

**What.** The figure's frame at a commit is the box of the points visible at that commit, widened on each side by a quarter of its larger extent (PAD = 0.25 in tools/translate.py); place-on offers only places inside it and is ineligible where none makes the step. The supposition records a drag row as ineligible with its reason. A tool takes two distinct points, so its m is 3·n·(n−1). Published in content/euclid-book1/TRANSLATE.md §1.

**Why.** The earlier frame was the box of every point the worked solutions draw, so the layout depended on the hidden answer (note 15 §7.18 rule 10). Rerun: no commit lost its place-on candidate; the tool rows' least m fell (27→18, 48→36) and e moved by at most 0.074. Same-point tool pairs make no object, so counting them inflated m.

**Governs:** content/euclid-book1/procedure/tools/translate.py frame_of, places, counts

## 2026-11-29. The reference path is the envelope of the fastest member playing the game's loop (note 90)

**Who:** Claude (thread: Build the reference-path simulator run), note 90 passed review 2

**What.** Note 88 §4's reference path (the fastest member following the planner) is computed by note 90 Rule R: a member with a session at every daily return who passes every task, playing the game's own loop (advance, which plans with planDay at the game's assumedBudget and daySeed, then completeToday, lesson price in inspiration included), run from every start residue modulo Q (the lcm of daySeed's period and every rotation period met); the path is their envelope: each building at the latest return any start builds its j-th, and the pointwise least mean amplifier and knowledge L at each return, through the latest t_c + δ₋. The run refuses a return that builds more than note 11's λ₊·δ₋ = 1 lesson, a return with a lesson open and none planned, and a DAG declaring puzzles, monuments or a capstone (the content contract does not say which units a puzzle uses). It is game/tools/reference_path.ts, stage game/reference-path. The path inherits the game's provisional TUNING.standardDayMin (the member's budget), PLANNER_HORIZON_DAYS and PLANNER_ROLLOUTS; it is the reference for the planner as it stands and goes stale when they change.

**Why.** No text said which run of the planner is 'the fastest member'. Note 11 fixes the pace (λ₊ = 1 a day, δ₋ = 1 day) and the outcomes of the fastest member (all passes); the game fixes the budget of a member who follows its plan; the planner reads the calendar, so equally fast members differ by start day, and note 85's envelope is the one combination at or below each of them. Review 1 measured that the planner's model misses the inspiration price that holds the stub's member at day 1, so the member plays the game's loop. Reviews 1-2 of note 90 (docs/reviews/theory/90-reference-path-member-review-*.md). What it cannot enforce: the start hour (returns at the day start; review 1 measured hours 0, 6, 12, 18 alike), a faster member by 'study more', and puzzles until the content contract declares them.

**Governs:** the reference path of note 88 §4; game/tools/reference_path.ts; stage game/reference-path

## 2026-11-29. Previews are shot at the record's canvas; a step's own options show only at the step

**Who:** Claude (item compiler builder)

**What.** interfaces/scripts/preview.ts shoots every item at a 1280 x 720 CSS px viewport, the canvas both subjects' records publish (conventions.canvas), instead of 900 x 1200. In the renderer, a step type whose steps all offer the same options keeps them as the type's vocabulary, drawn from the start (grade 4's signs). A step type whose steps offer different options poses each step's own options (Book I's figure cases), drawn only while that step is offered.

**Why.** Book I translate review 3 (content/euclid-book1/reviews/book1-translate-review-3.md) found two problems. At 900 px the canvas layout collapsed and the shelf stacked to about 4,450 px. Also 16 of 51 Book I decision commits name a point that the worked solution constructs later, so drawing their chips from the start showed part of the answer (note 15 §7.18 rule 7(c), rule 10, G13). The two records' laws read 'the option-chips of the type's vocabulary' (grade 4) and 'the option-chips of the step' (Book I). The renderer tells the two apart by the record's data, whether a type's steps offer the same options, and not by reading their prose.

**Licenses:** `interfaces/scripts/preview.ts`

## 2026-11-29. A declared range is integers unless marked real; real ranges are certified by half-open cells

**Who:** Claude (procedure-p builder), at the teaching-interfaces thread's request via the coordinator

**What.** A family parameter `{"range": [lo, hi]}` is the integers in [lo, hi]; `{"range": [lo, hi], "real": true}` is the reals in [lo, hi]. `construct.param_domain` returns a `RealInterval` for a real range and refuses an unmarked range with a non-integer endpoint, a `real` that is not true or false, and an empty range. A real range has no enumeration (`enumerated_support` refuses it) and is certified by cells: `construct.cells_from_cuts` cuts a real axis [lo, hi] at lo < c1 < … < ck < hi into [lo, c1), [c1, c2), …, [ck, hi]; each cell's box holds the interval's ends, `upper_open` lists the parameters whose upper end the cell excludes (only when some is), and the representative is the least corner, which lies in the cell. Integer and listed axes are unchanged (closed intervals of values, no `upper_open`). `check.py` reproduces the cells with `upper_open` and its residual partition test reads half-open ends. procedure/README.md states the declaration.

**Why.** Note 15 §7.18 rule 12 (resolution of problem 38, "Give finitely many inhabited cells and prove their disjoint union is Θ") requires the cells to partition the declared parameter set. Measured defect (workflow-correction W1): `param_domain` read every range as `list(range(int(lo), int(hi)+1))`; all 34 Book I families declare real ranges (90 with real endpoints such as [0.0, 1.0], 109 with integer-written endpoints such as turn_deg [0, 360]) and Book I's generator draws each uniformly (`tools/sweep.py` line 63, `rnd.uniform`), so [0.0, 1.0] became {0, 1}, the cells were integer intervals covering a measure-zero subset of Θ, and no certificate over them could cover the family. Grade 4's 25 ranges are integers drawn by `tools/certify.py` (`range(lo, hi + 1)`), so integers stay the meaning of an unmarked range; the kind is declared rather than read from how a number is written because Book I writes real ranges with integer endpoints. Half-open intervals with the last one closed are the partition of a real interval into finitely many inhabited pieces of positive width whose least corner lies in each.

**Governs:** note 15 §7.18 rule 12; procedure/README.md

**Licenses:** `procedure/construct.py`, `procedure/check.py`, `procedure/tests/test_construct.py`, `procedure/tests/test_check.py`

## 2026-11-30. Book I types stage: a point taken anywhere is placed on free places over the frame (theory review 1 of note 91, F1)

**Who:** the book1-translate builder, on theory review 1 of note 91 (F1)

**What.** place-on offers, for a point taken anywhere, the free places too: a grid over the commit's frame at the hit target's spacing. The place that makes the step is the trace's point within half the hit target, since later steps read where it is. Published in content/euclid-book1/TRANSLATE.md §1.

**Why.** Every offered place lay on a drawn object and the trace's point on none, so rule 9's coverage failed while the production accepted every place (a = m). Rerun: the free point has e = 0.44 at its 10 commits; the method decision is the one type left with e ≤ 0. [Corrected after theory reviews 2 and 3 of note 91: the free point has no candidate at any of its 10 commits (one template per type, §7.18 rule 7(d)), so two types have none, the free point and the method decision. R2-1: at the commit where the point is taken anywhere the production accepts all 135 grid places and the item only the trace's, which breaks rule 7(b) and credits unearnable evidence (e = 0.993). The grid is withdrawn; that commit is ineligible, an obstruction under note 69 §5 until the production evaluator exists.]

**Governs:** content/euclid-book1/procedure/tools/translate.py place_counts, grid, right_places

## 2026-11-30. A question a well-defined question can settle goes to the researchers

**Who:** Anthony (project chat, 2026-11-30 00:35 UTC)

**What.** A decision or an ambiguity that a well-defined question can clear up is sent to the outside researchers as an open-problem note, built by [`research-asks.md`](research-asks.md) A1–A9 with `procedure/ask.py`. It is not put to Anthony, and it is not settled by improvisation or by a familiar convention. Claude's part is to orchestrate: decompose the question into the decisions it rests on, settle the inputs that are measurements, derive what can be derived (A4), send the rest as asks, apply each answer by its outcome table, and send follow-up questions until the decision is taken. A question that spans many decisions is run as a program with an index note, as [note 92](theory/92-coordination-research-program-resolution.md) does for how content work is coordinated. CLAUDE.md rule 2 and "How to settle an open question" carry this rule.

**Why.** Anthony, 2026-11-30 00:35 UTC: "You are the orchestrator; orchestrate the research. Just know that if a decision or ambiguity can be cleared up by a well-defined question, it can be sent to external researchers for clarification and possibly full resolution. You need to take note of how this is supposed to work." ([his words](vision/anthony-in-his-own-words.md#how-the-work-is-coordinated)). Project memory is off, so the rule lives in the repository's standing guidance, where every coordinator and thread reads it.

**Governs:** CLAUDE.md rule 2 and "How to settle an open question"; every coordinator and thread

## 2026-11-30. Long stages keep finished units and do not lock the tree (note 93)

**Who:** Claude, by derivation (note 93), for note 92 C6

**What.** Note 92's decision C6 is taken by derivation ([note 93](theory/93-long-stage-runs-resolution.md), research-asks.md A4 second exit; no ask): `procedure/pipeline.py run` records a stage's inputs as hashed before its commands run, passes their digest as `PIPELINE_INPUTS_DIGEST`, lists without refusing changes to files the stage does not own, and leaves the stage stale when an input changed during the run (R1). A unit-by-unit stage tool keeps each unit's output stamped with that digest and skips units already stamped, through a shared helper `procedure/resume.py` (R2). The pipeline tool's builder implements R1 and the helper; grade 4's builder wraps `tools/certify.py`. Until then the old behaviour runs.

**Why.** Measured (note 92 §2.2): grade 4's certify stage (about 2.5 hours, 108 families) was cut off twice, by a 2-hour job limit and a stopped container, losing all progress each time, and the thread could not change its own inputs during runs because `run` refuses any other change in the tree. Note 93 §3 shows kept units strictly shorten the expected time to finish whenever runs can be cut off (and make a stage longer than a job limit finishable at all), keep the ledger's meaning, and that the tree lock protects nothing the edit guard and verify.py do not. Anthony asked for a setup where session length does not matter (2026-11-30 00:25).

**Governs:** procedure/pipeline.py run; procedure/verify.py stage_state; unit-by-unit stage tools

**Licenses:** `procedure/pipeline.py`, `procedure/verify.py`, `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-11-30. Reviews run until clean (note 92 C1, status quo kept)

**Who:** Claude, by derivation at the measured operating point (note 92 §4.2)

**What.** Note 92's decision C1 (when a review stops) is settled by derivation at the measured operating point (research-asks.md A4, second exit; no ask): the status quo stands, and a review re-reads the whole artefact until a round reports nothing. At the measured point (note 92 §4.2: about 0.5 non-defects per review, detection d ≈ 0.9, ι ≈ 0.5–0.58 defects introduced per defect fixed) re-review until clean has the highest rate of correct accepted work for every production time in range, and capping rounds accepts the defects that fixes make. The review tail's cost comes from how fixes are made, which note 92 opens as decision C9.

**Why.** Measured: M1 (793 findings judged by W1; `docs/theory/92-measurements/m1.py`) and M3 (7 defects found after a pass). 88% of theory findings are defects, and from round 3 on nearly all were introduced by the previous fix, so later rounds catch real defects rather than reviewer noise.

**Governs:** docs/workflow-correction.md W8; procedure/pipeline.py review, review-tool

## 2026-11-30. Any thread may change a tool (note 92 C4)

**Who:** proposed by Claude (note 92 §4.3); adopted by Anthony on the decision card, 2026-11-30 01:08 UTC

**What.** Note 92's decision C4 (who may change a tool): any thread may change any tool. It runs the tool's tests, and if the tool's last builder in `procedure/owners.json` is an active thread, it tells that thread in one message. `owners.json` keeps each tool's files, stages, governing text and status. Its builder field now records who last built the tool, which is not a permission. Builder and reviewer of a change stay different threads (W8's independent review stands). CLAUDE.md rule 14 and workflow-correction.md W8 and step 3 are amended to match.

**Why.** Anthony chose "Yes, open tool editing" on the decision card (2026-11-30 01:08 UTC); the choice relaxes a control, so it is his. The measured record (note 92 §4.3): waiting on builders cost 245 blocked minutes over 19 requests and a 70-hour stop when one builder hit a usage limit. The quality comparison first given here (0.15 against 0.02 defects per change) is withdrawn: M1 attributes each defect to the reviewed change, which is almost always the builder's, so it cannot see other threads' defects (note 92 review 1, F2); hand-resolved conflicts also touched tool files under the status quo (F1). Measurement M6 (defects attributed by blame of the fixed hunk, note 92 §4.3) then found other threads' changes no more defective on the record (0.014 against builders' 0.109 defects per change). Residual: those changes were made with the builder's leave, so they may have been easier. `m6.py` rerun on later history shows the rate under open editing, and C4 reopens as an ask if other threads' changes prove worse.

**Governs:** procedure/owners.json; docs/workflow-correction.md W8 and step 3; CLAUDE.md rule 14

**Supersedes:** `docs/decisions.md#2026-11-26. Workflow changes follow docs/workflow-correction.md; one builder per tool`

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

**Licenses:** `procedure/construct.py`, `procedure/check.py`, `procedure/tests/test_construct.py`, `procedure/tests/test_check.py`

## 2026-11-30. Grade 4 ranks drag templates whose responses leave R_T in a rank stage after certify

**Who:** Claude (grade 4 DAG thread)

**What.** A new grade 4 stage, rank (tools/rank.py), runs after certify and before record. It reads every certificate, takes R_T as the union of their results (note 78 §7.1), and for each family whose recorded responses for a context-drawn drag template include a value outside R_T, computes that template's least ranking e under note 78 rule 4's law, context by context: W = V ∩ R_T at a context with responses V, e = 1 − a/|W|. Families certified by enumeration are enumerated again over certify.py's support; families certified by proof state the least in PROOFS[fid]['rank'] and in the proof, and the replays may only refute it. The record takes that least for those families and the certificate's least evidence elsewhere, and refuses a template whose responses leave R_T where the rank stage has none. certify.py keeps finished families across a cut-off run (note 93 R2), so /procedure/resume.py is a declared input of certify and rank.

**Why.** The record refused card.largest_left, card.smallest_left and copy: their certificates show responses outside R_T (0, 9, and up to 999,995 shown values), and rule 4 counts only the responses in R_T at each context. The certificates store only the union of responses, which cannot give the per-context least, and R_T is known only after every family is certified. Storing every context's response set is not practical (tens of thousands of distinct sets per family for copy), so the least is computed once R_T is known.

**Governs:** content/grade4/procedure/pipeline.json; content/grade4/procedure/tools/rank.py; content/grade4/procedure/tools/translate.py; content/grade4/TRANSLATE.md §4

**Licenses:** `content/grade4/procedure/pipeline.json`

## 2026-11-30. Grade 4's rank stage states proof families' least in proofs/rank, never stamps a refused family, and certify declares the tools it runs

**Who:** Claude (grade 4 DAG thread)

**What.** Applies grade4-tools review 1 (docs/reviews/tools/grade4-tools-review-1.md). (1) The least copy ranking of the five proof families is 1/2, proved for every instance in content/grade4/proofs/rank/copy.md (at least two values of 0 to 9 are shown at every copy step), stated in tools/rank.py STATED with witnesses that attain it; the earlier 2/3 for closest_left and dec_closest, which the review refuted, and the unargued sections in the family proofs are removed. (2) rank.py writes a refused family with its failures and without the run's stamp, so the next run recomputes it, and the record refuses a rank file with failures. (3) The certify stage declares the tool files it runs (catalog, certify, chart, prove, teacher, translate) instead of tools/*.py, so a change to rank.py alone does not make certify stale; rank declares those plus rank.py and proofs/rank/*.md.

**Why.** Review 1 found the stated 2/3 refuted by instances of Θ, the stated values unargued (replays are a sample, rule 12), and a refused run that a rerun with the same inputs would pass as kept. Keeping the ranking's proof out of the certify inputs lets a correction to the ranking rerun only the rank stage.

**Governs:** content/grade4/procedure/pipeline.json; content/grade4/procedure/tools/rank.py; content/grade4/proofs/rank/copy.md

**Licenses:** `content/grade4/procedure/pipeline.json`

## 2026-11-30. Recurring defect kinds stay with review; no new automated guard on the remaining work (note 94 §2, note 92 C3)

**Who:** Claude, by derivation (note 94 §2, review 3 passed); approved by Anthony, 2026-11-30 03:18 UTC

**What.** Note 92's decision C3 (construction against inspection) is applied per kind of defect. A construction that removes a kind is built when its build cost plus its per-use cost over the remaining uses is at most the kind's expected defect cost on the remaining work, c_k × E[F_k], at both ends of the rate's 95% interval, and not built when the reverse holds at both ends. On the current record no new automated guard is built: the function-decidable parts of choice-untraced and step-omitted need 21 or more content artefacts to pay, against 10 remaining stages; domain-range's construction (grade 4 certification) is already in flight; the other decidable kinds lack a per-use cost or a sourced comparison. Judgment-only kinds stay with review. The comparison reopens when a kind recurs, when a cheaper construction is shown, or when subjects are added.

**Why.** Note 94 §2 on measurements M5, M8 and M8b: I1 is an expected rate, so building is better exactly when C_k + u_k × uses ≤ c_k E[F_k]. Anthony, 2026-11-30 03:18 UTC: 'I'm fine with no automated gaurds; they've costed a lot. Those can be decisions.' Residual: C_k is taken from comparable past constructions, and the kinds are judgments.

**Governs:** docs/workflow-correction.md W5, W6; note 56

## 2026-11-30. A course's puzzles are a maximal feasible set (note 95)

**Who:** Claude, by research (note 95, review 3 passed); approved by Anthony, 2026-11-30 03:18 UTC

**What.** The set-level puzzle standard left open by the 2026-11-26 second-currency decision. P1: a course with puzzle content has at least one puzzle, and the set includes the earliest-opening candidate in the pool. P2: the set is a maximal feasible set from the candidate pool containing that candidate: no candidate can be added without breaking 'fewer than skills', note 76 Prop. 8 for each puzzle, or rule (b) and Rule M'' computed by game/src/core/coin-schedule.ts on the course's real reference path (note 90 Rule R); the calculation refuses a set outside it, and its maximality test is built with it. Which maximal set is chosen, when several exist, is a chosen content input (CLAUDE.md rule 12) whose recorded reason favours openings spread over the course. P3: applied once a DAG produced by procedure P exists; the only reference path now is the stub's. No research ask is sent.

**Why.** Note 95: the purpose of puzzles (note 76: something to think about between lessons) ranks sets by coverage, which never falls as puzzles are added; no sourced term favours fewer (each a_p depends only on its own opening, so adding puzzles makes none less outsized); ordering maximal sets needs the time players take to exhaust a puzzle, which is player behaviour an ask may not take up. Anthony, 2026-11-30 03:18 UTC: 'The puzzle count makes sense to me.'

**Governs:** docs/decisions.md#2026-11-26. A second currency for interactions besides learning, gated by knowledge held (its set-level standard); game/src/core/coin-schedule.ts; the ask draft `puzzle-set-standard` (withdrawn by note 105 §7 on 2026-11-30; kept in history at commit 02ff2f3d, `docs/ask-drafts/puzzle-set-standard.json`)

## 2026-11-30. Two independent reviewers read each review round of a theory note (note 96, note 92 C2)

**Who:** Claude, by derivation (note 96, review 4 passed); adopted by Anthony on the decision card, 2026-11-30 03:19 UTC

**What.** Every artefact reviewed today stays reviewed in full (no sampling). Each round of review of a theory note is read by two independent reviewer threads; neither sees the other's findings before recording its own, and the round passes only if both report nothing. Review still continues until a round is clean (decision 2026-11-30 'Reviews run until clean (note 92 C1, status quo kept)'). Content reviews keep one reviewer until content's detection is narrowed. The paired reviews are measurement M10: capture-recapture on the two reviewers' findings re-measures theory's detection d, and the rule reopens if d falls below about 0.22 (two against three reviewers) or rises above the one-against-two cut (about 0.51).

**Why.** Note 96 on M9: blind re-checks of 52 past fix windows found 36 theory defects no review had found, and capture-recapture puts a full review's detection at 0.199 to 0.507 for theory. In the I3 model one reviewer has a lower I1 than two at every point of that interval and every t_p; three beats two only below about 0.22, where every option scores near zero, so by A6 two is kept. Sampled review leaves E[D0] of 9 or more defects in unreviewed artefacts and is separated against. Anthony chose 'Yes, two reviewers per round' (2026-11-30 03:19 UTC). Residual: detection rests on 52 windows and capture-recapture's independence; heterogeneous catchability makes a second reviewer's real gain smaller than modelled. Not yet enforced by a tool: pipeline.py review records one reviewer.

**Governs:** CLAUDE.md rule 3; the review procedure (pipeline.py review); docs/workflow-correction.md W8

## 2026-11-30. The carrier search of the joint selection is exact by components

**Who:** Claude (procedure-p builder), from the grade 4 thread's measurement of its record

**What.** `construct._least_carriers` (the last two criteria of §7.18 rule 11, C of note 81 rule 7 then the code) searches each component separately: two step types are joined when some non-null carrier could be taken by both. C is the sum of the components' C (a carrier belongs to one component) and the code is compared entry by entry in key order (each entry belongs to one component), so the least (C, code) of the build is each component's least; within a component the search over used shared carriers is unchanged. "too many" now means a single component has more than the limit (2^20) of shared-carrier sets. `check.py` names the carrier search, not "a layout that requires a template", when that is where "too many" arose.

**Why.** Measured on grade 4's record (53b6114d): 190 step types, 27 carriers shared by two or more types (5 field kinds, 21 option sets, the tray), so the whole-menu search had 2^27 sets and `joint_best` returned "too many"; the record had no selection. Each of the 27 lies in its own component (sizes 28, 16, 13, 7, 6, 4, 3, 3, 3, 2 types ...), so the exact search is 27 two-way choices; it now returns the selection in 3 ms. The result equals brute force (procedure/tests/test_check.py, 300 random menus with several components and up to 6 shared carriers, beside the existing 400). The rule computed is unchanged: rule 11's order and note 81 rule 7's C.

**Governs:** note 15 §7.18 rule 11; note 81 rule 7

**Licenses:** `procedure/construct.py`, `procedure/check.py`, `procedure/tests/test_check.py`

## 2026-11-30. Grade 4's record is its own tool, writes rule 8's e as min_evidence, and refuses a record without a selection

**Who:** Claude (grade 4 DAG thread)

**What.** The record and preview code moves from tools/translate.py to tools/record.py, and the record stage runs python3 tools/record.py; translate.py keeps the step types, candidates and evidence that certify.py and rank.py import, so a change to the record no longer makes the certificates stale. Grade 4's preview commands call python3 tools/record.py --preview {family} {out}/rec in place of translate.py --preview. The record writes each selected type's min_evidence as rule 8's e (e_declared, the declared law that feasibility and check.py's rule 8 test use) and its rule 4 ranking e as ranking_evidence; a template made ineligible by note 80 rule 6 carries e_declared 0, so the joint selection cannot take it; and the record refuses, writing nothing, when the joint selection gives no build or too many to compare. Moved code is unchanged: record.py on the current inputs reproduces translation.json and bounds.json byte for byte before these three changes.

**Why.** check-translate refused five types on rule 8: card.largest_left, card.smallest_left, cnt.choose and fac.pick_side because min_evidence held the ranking e (0) instead of rule 8's e (0.5 and above), and pv.tens because the selection took tile-to-cell, which rule 6 had made ineligible but whose e_declared stayed 0.9. Before the procedure-p carrier fix, the record also wrote an empty selection where it should have refused (construct, don't check). With the fixes, check.py --stage translate passes on a scratch copy. Each record fix had cost a three-hour recertify because certify imports translate.py.

**Governs:** content/grade4/procedure/pipeline.json; content/grade4/procedure/tools/record.py; content/grade4/procedure/tools/translate.py

**Licenses:** `content/grade4/procedure/pipeline.json`

## 2026-11-30. Grade 4 counts a check type's accepted field responses over the whole field, from stated accepted runs

**Who:** Claude (grade 4 DAG thread)

**What.** A grade 4 check production with whole-number responses states accepted_runs(inputs): the whole numbers its check accepts, as runs [lo, hi] with hi None for no end (cnt.choose [[1, None]], fac.pick_side [[2, 9]], rel.arrays the asked sizes). tools/translate.py counts a number-field's accepted responses over its whole language, 0 to 10^7 − 1, from the runs, where it had reused the count over the board's 435 cells. It reproduces the runs against the check on the whole board and at each run's ends, and refuses a disagreement or a check type that states none. The record's refusal names the types with no feasible template.

**Why.** Handed on from theory review 1 of note 98: cnt.choose's field accepts 9,999,999 of 10^7 responses, so rule 8's e is 10^-7, floored to 0, but the record showed 0.999956 (1 − 434/10^7). Counting a predicate over 10^7 values per context is not practical in certify (4,855 distinct cnt.choose inputs), so the production states the accepted set, and the board's range checks it.

**Governs:** content/grade4/procedure/productions.py; content/grade4/procedure/tools/translate.py; content/grade4/procedure/tools/record.py

**Licenses:** `content/grade4/procedure/productions.py`

## 2026-11-30. Grade 4's record refuses a type with no feasible template and its families, and selects over the rest

**Who:** Claude (grade 4 DAG thread)

**What.** Where a step type has no feasible template (rule 7(d)), tools/record.py records the type as refused with each candidate's reason, and records every family whose worked solutions use it (its written anchor included) as refused with the type named. It makes the joint selection, rule 6 and the commits over the other types and families. check.py --stage translate still fails, naming the type. Today this is cnt.choose ('choose a number and check it'), with between_units, dec_between and dec_less_model: rule 8's e of its field is 10^-7, and under note 91 §2 the commit is required, since later steps read the chosen number. It is an obstruction under note 69 §5 until the item compiler's production evaluator exists. The record also makes every template of a check type with whole-number responses ineligible where its check accepts more than one value at a commit whose product a later step reads (note 91 §2: the stored route goes on only from the trace's value, so the item and the production disagree). On the current bank that is cnt.choose and fac.pick_side ('a side chosen to try', other_rectangle), which theory review of note 98 handed on.

**Why.** The item compiler asked that the record refuse those families by name and let the rest through (its builder confirmed no reading of note 69 §5 unblocks them sooner). One refused type had made the whole record refuse, so no grade 4 family's selection was recorded, although rule 7(d) refuses the type, not the build.

**Governs:** content/grade4/procedure/tools/record.py

## 2026-11-30. The interfaces stage builds no family the record refuses, and the gate report lists it

**Who:** Claude (item compiler builder)

**What.** compile_items.ts skips every bank problem whose family the translation record marks refused (families[f].refused). It writes them into items.json under 'refused' with the record's reason, and compiles the rest. run_gates.ts lists them in report.md under 'Not built'. Nothing about a refused family is compiled or gated, and nothing is waived silently.

**Why.** A family with no feasible joint build is the resolution of problem 38's 'reportable obstruction' (§7.18 rule 11). Grade 4's record now refuses three families and an anchor on cnt.choose, which waits for note 69 §5's production evaluator (note 91 §2). Without this, one refused family blocks the interfaces stage for every other family, since the compiler refuses the whole run on one failing problem.

**Licenses:** `interfaces/scripts/compile_items.ts`, `interfaces/scripts/run_gates.ts`

## 2026-11-30. A family refused under rule 7(d) is a reported obstruction

**Who:** Claude (procedure-p thread), on the grade 4 thread's question whether a family rule 7(d) refuses blocks the other families' interfaces

**What.** check.py's translate stage reads `refused: {types: {rule: reason}, families: {fid: {reason, types}}, lost_mass: {weight, of, share}}` in a subject's translation.json and reproduces each part: a refused type has a non-empty recorded candidate list and no candidate in it that is feasible under rule 8 and eligible (procedure-p review 12 F1); each reason starts 'rule 7(d):' and names the obstruction; each refused family names the refused types its traces use, and every family whose traces use a refused type is refused with it; lost_mass is the refused families' in-scope weight, recomputed from items.csv. Refused families and types are left out of the per-family checks and the joint selection (and so is a type only refused families use, since rule 11 selects the delivered build); all of these are printed as outstanding obligations after the pass, never as a pass of those families.

**Why.** The resolution of 38's Result line makes an uncovered case an outstanding obligation that is reported, not a pass and not a reason to withhold what is covered; note 15 §7.18 rule 7(d) refuses a type with no feasible template; rule 12 states a restricted scope with its lost mass, and the refusal is stated the same way. Without this, one obstructed type (note 69 §5) blocks every family's interfaces, which no rule asks for. Each part is a reproduction of the subject's construction (rule 12 of CLAUDE.md, note 56), not a hand-written list.

**Governs:** procedure/check.py translate stage

**Licenses:** `procedure/check.py`, `procedure/tests/test_check.py`

## 2026-11-30. Ranking e: the range exception for |R_T| ≥ 2 needs both §7.2's reason and its consequence (note 98)

**Who:** Claude (procedure-p thread), from note 98, which passed its theory review in round 19 (reviews 35 and 36, two independent readers)

**What.** Note 78 rule 4 is amended by note 98 §5. For a type with |R_T| ≥ 2, rule 11's "largest least e" uses g under the blind law uniform over the template's acts whose response lies in R_T, except when both (a) some template of the type has a context whose commit is required under it (note 91 §2) at which the item, by its verdict, accepts every value of R_T on every binding legal under that template's law, and (b) every template selectable for the type in rule 11's order (with a feasible drag template, its drag templates; eligible and feasible under rule 8, eligibility read under rule 4's law) has least ranking e 0. Then each template with such a context is ranked under rule 8's declared law at every context, and the type's other templates keep rule 4; the selection reads the switched e. Types with |R_T| = 1 stay under note 78 §7.2 (note 99). On grade 4's record it switches nothing: the card types fail (a), and cnt.choose and fac.pick_side are obstructions that the record refuses.

**Why.** Note 78 §7.2 switches the law on three links: knowing R_T is knowing the answer; so every template ranks 0; so every build's least e is 0 and rule 11's criterion stops separating. Note 98 §4 shows that each other option switches where one of the links fails, and so overrides rule 4's verdict on foils it was adopted to discount. The derivation decides (research-asks.md A4). Residuals from the passing reviews: (b)'s drag-first reading follows construct.joint_best's independent branch and assumes no layout requires a template (none does today); a switch of an unselectable template is inert; the binding count is note 99's.

**Governs:** note 78 rule 4; note 15 §7.18 rule 11 (largest least e); the record stage's ranking e

## 2026-11-30. A chart's numbers written in are the subject chart module's, the ones its given_rows counts

**Who:** Claude (item compiler builder)

**What.** For a chart family the interfaces stage takes, from the subject's chart module (procedure/tools/chart.py), which trace steps write a number into the chart: its SPLIT production, the steps observe() counts into given_rows. It passes them to compileItem as writtenIn. Only those steps go on the chart's given rows. Before this, the compiler treated any unplaced digit-list product as written in.

**Why.** The compiler and certify counted the given rows by different definitions, so 6 grade 4 families (larger_perimeter, mixed_add_sub, mixed_sub, round_cards, sum_times; 9 problems) were refused with 'more numbers are written into the chart than its N rows'. In those families the compiler had put the results of rel.join, geo.rect_sides, rel.perimeter, card.put and frac.of_parts on given rows, although none of them is written into the chart. Theory/79 §1 asks for the subject's one function, the one its certify stage counts with. With the change, all 6 compile.

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/scripts/index_source.ts`, `interfaces/src/engine/chart.test.ts`

## 2026-11-30. A unit step's options are its context's two unit words

**Who:** Claude (grade 4 thread)

**What.** At unit.perimeter and unit.area, an option-drop item lists the two options as this context's words: the results of the unit.perimeter and unit.area productions on the step's inputs (for example feet and square feet). The vocabulary in tools/translate.py still names them by role, the length unit or its square, which fixes m = 2 and the option set's carrier, so the evidence and the certificates are unchanged. Implemented in tools/record.py listed().

**Why.** Note 15 §7.18 rules 8 and 9: the responses an item lists are the options the template offers, and the right response is one of them. The record listed the role labels while the production's result is the context's word, so the right response was not listed and the item compiler refused rect_area_units MCAS-2026-21 and rect_perimeter_units MCAS-2025-4. Each listed word is computed by the production that implements its rule (note 56), not typed.

**Governs:** content/grade4/procedure/tools/record.py; content/grade4/TRANSLATE.md §3

**Licenses:** `content/grade4/procedure/tools/record.py`

## 2026-11-30. A commit's size is held per occurrence: the listed responses must agree, the size is the alive route's

**Who:** Claude (item compiler builder)

**What.** When one commit (signature) occurs in several traces of a problem, compile.ts requires only that the kit's listed responses agree across occurrences. The size of the response language is kept per occurrence, and the verdict's language membership, the weight of a wrong response and the counts of a state use the size of the first occurrence on a method still alive in that state (the first occurrence when none is). The refusals for a size below the listed count or below 2 use the least size.

**Why.** Grade 4's rounding families (estimate_total, round, round_test) share copy commits whose listed responses are identical in every trace but whose sizes differ by route, because the size is the length of the number being copied on that route. A route-dependent size is a fact of the route, not a conflict in the record, and the state already names the alive routes; refusing these problems was the compiler's defect, not the record's (grade 4 thread, cause 1).

**Governs:** interfaces/src/engine/compile.ts

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-11-30. Chart products across methods: keys by Rule K, cells by Rule C″ (note 101)

**Who:** Claude (item compiler thread); note 101 round 13 passed by both readers (reviews 21, 22)

**What.** Note 101's rules are adopted for chart families whose instances have more than one worked solution. Rule K: a family takes instance keys (ordinals over the instance's distinct products, first occurrence, traces in stored order) when at every play over Θ they need no more copy commits than trace keys, and somewhere fewer; otherwise trace keys (place_of's today). Rule C″: within each (column, row) of an instance, the per-trace rank is kept when it gives each shared commit one cell and conflicting commits (one trace holds both, or one state can offer both) different cells; otherwise the lexicographically least among the least colourings of the conflict graph. Counts are maxima over Θ. compile.ts assigns cells by Rule C″ and no longer refuses a commit whose traces rank it differently; chart.test.ts tests it. Grade 4's chart.py (place_of with the family's kind of keys, Tally per instance), certify.py and prove.py, and compile_items.ts's call of place_of, carry Rule K and the counts.

**Why.** Note 101: rule 7(a) is per state, so commits never offered together may share a cell; under the adopted model of notes 80 and 81 cells are unpriced and the cell dimension ties, so by research-asks A1 the per-trace rule keeps running where valid and the least colouring changes what it draws least where it is not; copy commits are priced, so keys are chosen by dominance per play. Grade 4's 4 refused problems (closest_left ×2, MCAS-2024-40, MCAS-2025-38) then build, and no problem that builds today changes its cells.

**Governs:** interfaces/src/engine/compile.ts; content/grade4/procedure/tools/chart.py; note 79 §2.2; note 78 §2

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/chart.test.ts`, `interfaces/scripts/compile_items.ts`

## 2026-11-30. Book I record stage: tools/record.py writes translation.json, with supports outstanding until cell proofs exist

**Who:** the book1-translate builder (thread: Build teaching interfaces for each skill), on the coordinator's 2026-11-30 ask to resume the record stage

**What.** content/euclid-book1/procedure/pipeline.json gives stage translate a tool, tools/record.py. It reads translation_types.json and makes the joint selection with construct.select over the feasible candidates (free commits beside e, note 91). It refuses each type with no feasible candidate, and each family using one, with lost mass (decision "A family refused under rule 7(d) is a reported obstruction"). It records one layout per family (the figure layout, TRANSLATE.md §1) and the commits the kit reads (TRANSLATE.md §5). Written anchors are enumerated over their one instance. Every sampled family's support is recorded as outstanding, an uncovered obligation that check.py --stage translate names, until its cell proofs over the real ranges exist (resolution of problem 38 §6).

**Why.** W3: the stage had no tool (tool review F6). Grade 4's record is its own tool for the same reason (decision 2026-11-30 "Grade 4's record is its own tool"). The item compiler needs the record to compile and gate the families that are not refused. Certification is a separate obligation, and recording it as outstanding states it without passing it.

**Governs:** content/euclid-book1/procedure/pipeline.json stage translate; content/euclid-book1/procedure/tools/record.py

**Licenses:** `content/euclid-book1/procedure/pipeline.json`

## 2026-11-30. Packages are installed, not tracked, and CI is split by cost

**Who:** Claude (thread Fix repo hygiene and CI), from Anthony's audit of 2026-11-30

**What.** Repository hygiene, measured on main at ccaf1607 (2026-11-30) against an outside audit Anthony shared:

1. **Packages are installed, not tracked.** `interfaces/node_modules/` (3,866 of 5,408 tracked files, committed in ba6c1512) leaves the index; `.gitignore` covers `node_modules/`, `dist/`, `coverage/`, `.venv/`, `.pytest_cache/`, `*.log`, `.env*`, `.DS_Store`. `procedure/env-setup.sh` runs `npm ci` for `interfaces/` and `game/` (a clean clone could not run the game's tests: `vitest: not found`) and sets `pull.rebase true`. With the packages untracked, `git_gate.py`'s `checkout-index` no longer copies them on every commit and push, and `verify.export_head` links `node_modules` instead of copying it (the tracked files sorted before `package.json`, so the link was never made).
2. ~~**CI is split by cost.** `.github/workflows/verify.yml`: job `check` on pushes to main that touch more than `*.md`/`*.png` runs the verifier from before the push with `--commit` (unchanged), `pytest procedure/tests game/tools`, and the typecheck and Vitest suites of `interfaces/` and `game/`, with npm caching and `concurrency` cancelling superseded runs. Job `full` (`verify.py --full`, Julia, both packages) runs weekly and on `workflow_dispatch`, timeout 300 minutes.~~ Withdrawn by decision 2026-11-30 "The push gate runs the test suites; there is no CI": the workflow is deleted and the pre-push hook runs these checks.

3. **Certificates hold no run time.** `content/grade4/procedure/tools/certify.py`, `prove.py` and `rank.py` print the elapsed seconds and no longer store them; `grade4/certify` drops `"reproducible": false`.
4. **One row per note.** `verify.theory_findings` reports a note linked as the first cell of two index rows; the duplicate rows of notes 71 and 72 (the ones contradicting the notes' own status lines) are removed.
5. **The kernel's classes name existing files once.** `interfaces/scripts/gates.ts` (deleted with the legacy build) and four files already under `interfaces/src/engine/*.ts` leave the procedure class. `procedure/coverage.json` adds the root `interfaces/scripts/`; the six unreferenced `interfaces/scripts/e2e-*.cjs` scripts of the deleted Book I interface are removed.
6. **Short commit subjects.** `procedure/githooks/commit-msg` (`git_gate.py msg`) refuses a subject over 72 characters except `Merge `/`Revert `; detail goes in the body.
7. **No hand-kept status.** CLAUDE.md "Status of the work" and README.md "Status" point to the generated `docs/status.md`.
8. **A licence may name a file without an extension.** `verify.names_files` accepted only names with an extension even for a plain path, against its own docstring ("a path, or a glob ..."), so no entry could license a git hook; a plain path now names its file, and globs still need an extension.

**Why.** Measured (W1): 725 CI runs, every one since 2026-11-26 20:16 UTC failing in about 3 seconds with no steps ("recent account payments have failed or your spending limit needs to be increased"); the last green run, 45872128355, took 30 minutes for one push, with no concurrency limit, no path filter and no caching, at about 185 pushes a day. In the last 65 non-merge commits, 51 touch only `*.md`, `*.png` or reviews. Green CI ran none of the 217 Python tests or 148 Vitest tests. The certificates' stored `seconds` sum to 2.9 hours of run time, which is also why `--full` cannot run per push. README.md and CLAUDE.md status prose contradicted `docs/status.md` (grade 4 "bank pending", "translation stages not run"). Docs index rows for notes 71 and 72 appeared twice with conflicting statuses (introduced around 25c540b7) and `theory_findings` collected links into a set. Average commit subject 316 characters over the last 71 commits.

Residuals (W9): a push changing only `*.md`/`*.png` is judged by the pre-push hook alone, so a clone without hooks can push a broken theory index or decisions.md that CI sees only at the next code push (whose `--commit` run reads the whole tree). `--no-verify` skips the subject check. The stored grade 4 certificates and rank records still carry `seconds` until the stale `grade4/certify` and `grade4/rank` stages are next run (owner: grade4-tools builder); `--full` reports them until then. CI cannot run until the account's Actions billing is fixed. History is not rewritten: the 94 MB of packages stay in past commits.

**Governs:** repository hygiene; .github/workflows/verify.yml; procedure/env-setup.sh; commit messages

**Licenses:** `.github/workflows/verify.yml`, `procedure/env-setup.sh`, `procedure/verify.py`, `procedure/coverage.json`, `procedure/hooks/git_gate.py`, `procedure/githooks/commit-msg`, `procedure/tests/test_note.py`, `procedure/tests/test_git_gate.py`, `content/grade4/procedure/pipeline.json`

## 2026-11-30. A worked step's direction names the move, from the template's law

**Who:** Claude (item compiler thread), on tool review 1 F4

**What.** The compiled worked example's direction for each step is the move to make: what the record's pick and drop law for the step's template picks (the step's inputs as their carriers show them; a tray tile or a card for a law that picks one), where it drops (an option chip's word in quotes, a value on the number board, the step's chart cell, an empty place), and for a field template the entry typed, written back through the field's declared parse (digits highest place first for 'digits, lowest place first'; n/d for '[n, d]'; 'n unit' for '[n, unit]'). Words are the kit's face where the subject gives one; a given that is not a value (a story sentence) is named ('the story'). compile.ts composes it; types.ts declares the record's laws and field parses; chart.test.ts checks it, and that no internal id reaches it.

**Why.** Tool review 1 F4: the direction was '<rule> on <inputs>', internal ids that reached the player. The 2026-11-24 entry 'Every problem carries an annotated solution' (Anthony) says each annotation directs the player to make a specific move ('move this over here'); §7.16 rule 6 makes it the step's rule applied to its inputs. The record's laws and field parses (translation.json conventions, theory 69 §5) are the stored source of what a move picks and drops and how an entry is typed.

**Governs:** interfaces/src/engine/compile.ts (the script's direction)

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/types.ts`, `interfaces/src/engine/chart.test.ts`

## 2026-11-30. The push gate runs the test suites; there is no CI

**Who:** Anthony (no Actions billing, do not rely on CI); built by Claude, thread Fix repo hygiene and CI

**What.** Anthony, 2026-11-30 17:53 UTC: he will not pay for Actions billing, and the project must not rely on CI. So:

1. **`.github/workflows/verify.yml` is deleted**, with its weekly `verify --full` job, so nothing burns Actions quota when it resets; the kernel class `.github/workflows/*.yml` is removed with it.
2. **The pre-push hook is the test gate.** `procedure/hooks/git_gate.py push` runs the verifier from before the push (unchanged). When that passes and the pushed range changes more than `*.md` and `*.png` files, it runs on the same export, in parallel: `pytest procedure/tests game/tools`, and `npm run typecheck && npm test` in `interfaces/` and in `game/`, with the clone's `node_modules` linked in. Any failure refuses the push. Measured at 1610b8c8: about 30 s wall time (Python 25 s, game 28 s + 3 s typecheck, interfaces 8 s, run side by side). Missing packages refuse the push with "run bash procedure/env-setup.sh".
3. **`verify.py --full`** (every recorded stage rebuilt and compared) is run by hand, by a thread changing a stage's tool or a reviewer (W8 review from a clean export), with Julia 1.10.14 for the research stages (the version that reproduced their transcripts).
4. Item 2 of "2026-11-30. Packages are installed, not tracked, and CI is split by cost" is withdrawn; its other items stand.

**Why.** CI cannot run (725 runs refused for billing since 2026-11-26), and Anthony ruled it is not to be relied on. The checks the CI job ran must then run where every push already passes: the pre-push hook, which env-setup.sh installs in every cloud session. Running the suites at push rather than commit keeps commits cheap (most commits are prose) and judges exactly what reaches main, as the verifier part already does.

Residual (W9): `git push --no-verify` and a clone without the hooks push unchecked, and nothing after the push catches it any more; the next push from a hooked clone runs every suite on the whole tree and refuses until it is fixed. A prose-only push runs no suites. `--full` runs only when someone runs it.

**Governs:** procedure/hooks/git_gate.py push; testing; .github/workflows

**Supersedes:** `docs/decisions.md#2026-11-26. A CI check verifies every push to main; licences name files`, `docs/decisions.md#2026-11-26. CI installs Julia and requires every recorded stage to rebuild`, `docs/decisions.md#2026-11-26. CI pins Julia 1.10.14, which runs on the runner and reproduces the transcripts`

**Licenses:** `procedure/hooks/git_gate.py`, `procedure/tests/test_git_gate.py`

## 2026-11-30. The town is a content file per subject, and the coin stages run for every subject with a DAG

**Who:** Claude (thread "Make the DAG and town data-driven"), on Anthony's request of 2026-11-30 17:56 UTC and his messages of 2026-11-23 21:08 and 2026-11-24 19:55

**What.** The game reads everything it shows about a subject from data, the town included, and the stages that price the coin economy run on every subject with a DAG.

- **The town file.** *(Superseded in its file layout by 2026-12-01 "The town is a folder per subject, with a folder per building": the town is now the folder `game/content/<subject>/town/`, see game/TOWN.md.)* Each subject's town is `game/content/<subject>/town.json` (schema `mastery-town/1`, `TownFile` in `game/src/content/schema.ts`): where the hall, the wonder and each node's plot stand, each building's look (shape, hue), the flourishes (each building's line of levels; ℓ_max is their number, note 88 §4b) and where they sit around a house. It is a chosen input, the authored art of decision 2026-11-23 "Fixed, authored town layout", and it is the adapter of decision 2026-11-24 "Prototype scope" that maps the content onto the game. `procedure/coverage.json` claims it as chosen. `game/src/content/town.ts` (`townOf`) reads it, and `game/src/ui/Town.tsx` draws only what `townOf` returns: no position, look or flourish spot is decided in the drawing code.
- **What the file leaves out** is placed by game/README.md choice 1's stopgap and only that: a node with no plot stands on the spiral outside every authored plot, its look from a hash of its topic; with no file, the hall is at the origin, the wonder past the last building, and there are no flourishes. `townOf` refuses a plot for a node the DAG lacks and another schema. The loader's note says how many buildings stand on the stopgap, so a DAG drops in and plays before its town is authored.
- **Flourishes move out of the DAG.** `flourishes` leaves `DagFile`; it is town content. The stub's twelve move to `game/content/stub/town.json`, whose plots are seeded from the stopgap layout so the stub looks as it did.
- **The stub is a subject like any other.** Its DAG is `game/content/stub/dag.json`, its town, reference path and coin schedule sit beside it, and `game/src/content/package.ts` (`assemble`) builds every subject's package the same way, the stub included. A town or schedule written for another subject is not taken.
- **Per-subject stages.** `game/pipeline.json` reference-path runs `tools/reference_path.ts` with no argument: for every subject with a DAG (`tools/subjects.ts`: each `content/<subject>/dag.json` and the stub's) it writes `game/content/<subject>/reference.json`. coin-schedule runs `tools/coin_schedule.ts` the same way and writes `game/content/<subject>/coin-schedule.json` from that subject's path and its town file's flourishes. Both read `/content/*/dag.json`, so a new or rebuilt subject DAG makes them stale and `pipeline.py status game` names the rerun. The loader takes each subject's town and schedule by folder (`import.meta.glob`), so no game code names a subject.

Following the standing rule, no save needs converting: towns are keyed by subject and node id as before.

**Why.** Anthony asked (2026-11-24 19:55, project chat) for the learning DAG to be disentangled from the game "with a separate component tethering these together", and (2026-11-23 21:08) for a fixed, hand-made town with full artistic control; decision 2026-11-26 "No backwards compatibility" rests on the design being data-driven. Measured first (W1), at ca73635f: the game read nodes, units, items and minutes from a subject's dag.json, but the town's layout was a spiral formula and its looks a hash in `game/src/ui/Town.tsx` (README choice 1, a stopgap), the flourishes lived in the stub's DAG file, which `procedure/dag.py` does not write, and the reference-path and coin-schedule stages named `content/stub-dag.json`, with the schedule attached only to the stub in `stub.ts`. So a real subject's dag.json would have loaded with no authored town, no levels beyond the workshop and no coin schedule, while the stub ran the full economy.

W2: the town file both guides and refuses: the stage's status points a new DAG at the rerun, the loader's note names the buildings still on the stopgap, and `townOf` refuses plots that name no node. What it cannot enforce: whether a subject's town is authored at all (the stopgap stands in, and says so), or that its art is good; nor that a subject's town file carries its DAG's `subject` (a mismatched one is ignored and the note says no town is authored).

**Governs:** game/content/<subject>/town.json; game/src/content/town.ts, package.ts, load.ts, schema.ts; game/src/ui/Town.tsx; game/pipeline.json reference-path and coin-schedule; game/README.md choice 1

**Supersedes:** `docs/decisions.md#2026-11-29. The game pipeline declares the reference path (note 90)`, `docs/decisions.md#2026-11-29. The game pipeline computes the coin schedule at build time (notes 85, 88)`

**Licenses:** `game/pipeline.json`, `procedure/coverage.json`

## 2026-11-30. Every lesson and guide is bounded at each commit site, over all methods

**Who:** Claude (item-compiler builder), on session review 1 S1

**What.** The session holds REFUSED_PER_SITE = 2 (theory/68 §5) and applies it to every item it runs; Item.refusedPerSite is removed. A lesson or guided session refuses to start on an item that has no site function (a test needs none). The compiler publishes cap.refused_in_lesson as 2s + 1 with s the distinct commit sites over all the item's methods, not over the longest route; note 68 §5's text is amended to match. Hand-written items (the game's stub and fallback) declare one commit site per item, the move's kind.

**Why.** Session review 1 (docs/reviews/tools/session-review-1.md) S1: the bound held only for items declaring site and refusedPerSite, and in the running game a fourth refusal at one site left a stub item open, against theory/68 §5 and note 44 item 4. Holding the number in the session and refusing siteless items makes the bound a construction of the session, not a check left to each item (note 56). The reviewer also measured 168 refusals with the item still open under a cap of 167 on a two-method item: a lesson can refuse at sites of one method while keeping commits of another, so only the count over all methods bounds it.

**Governs:** interfaces/src/engine/session.ts; theory/68 §5

**Licenses:** `interfaces/src/engine/session.ts`, `interfaces/src/engine/types.ts`, `interfaces/src/engine/compile.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-11-30. The push gate retries itself over a busy main and reads what the tests read

**Who:** Claude (thread Fix repo hygiene and CI), from pipeline review 24

**What.** Pipeline review 24 (29c74193) passed the push gate and named two gaps; both are closed in `procedure/hooks/git_gate.py`:

1. **The suites run when a push changes what they read.** A push skips them only when every change is an edit of a `*.md` or `*.png` file the suites do not read. What they read is derived from the pushed tree: every declared stage input of every pipeline (`verify.expand`), `docs/decisions.md` (verify's headings, `game/tools/constants.py`'s sources) and every file `game/constants.inputs.json` cites as a source. A deleted or renamed file always runs them. Measured on main: 15 prose files are stage inputs (grade 4's proofs, `game/README.md`), plus `docs/decisions.md` and five cited theory and docs files.
2. **A retry after a race does not rerun the suites.** The gate keys the code it passed (the pushed tree minus the prose the suites do not read) in `.git/push-gate-passed`; a rebase over another thread's prose push keeps the key, so the retried push costs only the verifier. `procedure/push.py` pulls with rebase and pushes, retrying up to 6 times when origin/main moved during the gate. Threads push with `python3 procedure/push.py`.

**Why.** Measured (W1): review 24 showed a rename of a cited decisions.md heading passing as prose and turning `game/tools/test_constants.py` red for the next pusher, and the reviewer's push rejected five times on "cannot lock ref" with a gate of about 55 s, each retry rerunning every suite.

Residual (W9): a prose file read by a test through a path no stage declares and no constants source cites is still treated as unread; the next code push runs the suites on the whole tree and catches it. The retry still reruns the suites when the other thread's push changed code. The cache is per clone.

**Governs:** procedure/hooks/git_gate.py push; procedure/push.py

**Licenses:** `procedure/hooks/git_gate.py`, `procedure/tests/test_git_gate.py`, `procedure/push.py`

## 2026-11-30. A monument opens when the units its puzzle's moves use are learned

**Who:** Claude (thread "Make the DAG and town data-driven"), at the coordinator's request of 2026-11-30 18:04 UTC, from notes 76, 88 and 90

**What.** The content contract says which units a monument's puzzle uses, so monuments enter the reference path and the coin schedule. Nothing here is a new rule: it applies the texts that already settle it.

- **Where they are declared.** *(Superseded in its puzzle field by 2026-12-01 "Monuments are bought with coins and their puzzles pay on the hypervolume": the town names the puzzle by id and `interfaces/src/<subject>/puzzles.ts` declares its moves.)* Each monument is an entry of the subject's town file (`monuments` in `TownFile`, `game/src/content/schema.ts`): its id, its place, and its one puzzle (note 88 §4c), given as the puzzle's id and its move set, as move kinds of the subject's catalog. The puzzle is a chosen input (note 76 §4 item 5). A DAG file that declares puzzles, monuments or a capstone is still refused by the reference path: they are town content.
- **Which units the puzzle uses** is derived, never written (note 76 §4 item 5: "the units its moves use, hence when it opens"): the unit that owns each of its moves in the catalog (`MoveSpec.unit`), `puzzleUnits` in `game/src/content/monuments.ts`. A move the catalog lacks is refused.
- **When it opens** (note 76 §4 item 6; note 88 §4c): when those units are learned, and a unit is learned when the lesson that introduces it is passed (note 88 §4a), so when the building of the node whose new unit it is stands. A unit of the catalog's base modules is known before the course. `monumentNeeds` gives the nodes; a unit no node introduces and no base module owns is refused. On each start of the reference run the monument opens at the first return after the last of those nodes is built (coin-schedule.ts's reading of Rule M, "the first return after its puzzle's units are learned"); on the envelope at the latest opening over the starts (note 90 §3). Each monument's puzzle is listed with its monument, so it opens at the monument's purchase.
- **The stage.** `game/pipeline.json` reference-path reads each subject's town file and, when it declares monuments, the subject's item module (`interfaces/src/<subject>/index.ts`, the stub's `game/src/content/stub.ts`), and refuses monuments on a subject with no module. The coin schedule reads the monuments from the path as it already did (Rules M, M″).

No monument is authored yet. Puzzles are chosen after a subject's DAG and interfaces are complete (decision 2026-11-26 on the second currency; note 95 P3), and no toy stand-in is written for a computed coin value (decision 2026-11-26 "Game constants: no toy stand-ins for note 85's computed coin values"); the stub's town has none.

**Why.** Note 90 §3 refused any monument "until the contract says which units each puzzle uses", and the coordinator asked for the contract instead of an open item. By CLAUDE.md "How to settle an open question" step 1 the governing texts settle it: note 76 §4 item 5 derives the units from the puzzle's moves, item 6 and note 88 §4c open a monument when they are learned, note 88 §4a reads a passed lesson as a mastered unit, and note 90 §3 already gives the envelope rule. So no note or ask is needed; this entry states the contract that implements them. Measured (W1): with a monument needing `add`, `sub` and `multf`, or `area_perim`, on the stub, the path opens it at returns 1, 6 and 8, and the coin schedule prices the first two and refuses the third by Rule M (the reference would buy it after completion), as note 88 intends.

What it cannot enforce: that a puzzle's declared move set is the one the puzzle really plays (the puzzle's own module, when puzzles are built, should export its move set so the town file names it instead of listing it); and the game screen does not yet draw or sell monuments (game/src/ui), which is the game-ui builder's work.

**Governs:** game/content/<subject>/town.json monuments; game/src/content/monuments.ts; game/tools/reference_path.ts; game/pipeline.json reference-path; note 90 §3

**Licenses:** `game/pipeline.json`

## 2026-11-30. Durations price each mode as the engine runs it, and refuse unbounded items (durations review 2)

**Who:** Claude (builder of durations), on review 2 of durations (docs/reviews/tools/durations-review-2.md)

**What.** procedure/durations.py prices an item in each mode the game runs it in (game/src/ui/Card.tsx). The practice item (lesson mode) is priced exactly, by search: right commits along the methods still alive, each method with its own deps and after; up to cap.refused_per_site refusals at every site offered on the way, each with its feedback line; and one refusal more ends the item. No item-wide total is applied, because the session enforces none. A scored item (test mode) is at most budget kept commits plus cap.undo.test undos and redos. The guided walk (the worked example, and 'Show me how' after a miss) is the script's directed commits, with up to cap.refused_per_site refused moves at each script step, priced at the dearest move offered there. A lesson is L = σ-(walk + practice + 2 tests), U = σ+(walk + practice + 3 tests), and H = U + σ+ walk. A review is paid even when missed: τ = H = σ+(test + walk), and L is σ- times the shortest submission (the prompt alone). Items are refused when they publish no per-site bound, no undo bound per mode (cap.undo), or a test cap not enforced at commit (cap.kept_at_commit); when a method's deps and after form a cycle; or when the script does not name its steps (script[].key). Note 67 §4 is amended to match.

**Why.** Review 2 measured the old bound on the 287 compiled grade 4 items. It found three blocking defects. D1: it applied a total refusal cap that the session does not enforce, and merged dependencies across methods, so it ran up to 32% low on 59 of 64 multi-method items. D2: tests are unbounded. D3: guided walks are commits, not reading. Also, undo is free in every mode (game/src/ui/ItemRunner.tsx; session.ts), so a lesson repeats without end too. Note 44 gives no finite τ or H for unrestricted retries. On the same compiled items, with undo set to zero, the new lesson maximum equals the review's independent oracle on all 281 items the oracle finishes, and refuses the 2 that can never complete (D5). What it cannot enforce: the walk is priced on seed 0's script, and the test bound can exceed the dearest feasible prefix (note 67 §6).

**Governs:** procedure/durations.py; note 67 §4

**Supersedes:** `docs/decisions.md#2026-11-26. Durations price refusals at the sites the session offers, under its per-site cap (theory 68 §5; note 67 §4)`

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-11-30. An answer cell waits only on earlier decisions; a method that cannot complete is refused

**Who:** Claude (item-compiler builder), on durations review 2 D5

**What.** In compile.ts the answer-cell rule (note 79 §2.2) adds an after edge from an answer cell's step to a decision that shares an input with it only when that decision does not itself wait, through deps or after, on the cell's step. Such a decision comes later and is not the decision on the value the cell is written from. compileItem then refuses any item whose method's steps cannot all be ordered under deps and after.

**Why.** Durations review 2 D5: in GEN-closest_left-cmp.decide_more_places (both methods) and NYSTP-2026-19 (taught) the rule closed a cycle (43 and 37 steps), so the method had no execution and note 44's L was undefined, yet the item compiled. With the edge restricted, both compile and their methods order. With the old edge, the new refusal names both problems (measured). The refusal makes 'every method is executable' a construction of the compiler rather than a check left to durations (note 56).

**Governs:** interfaces/src/engine/compile.ts (answer-cell after edges)

**Licenses:** `interfaces/src/engine/compile.ts`

## 2026-11-30. Book I's step tests run in the push gate

**Who:** book1-translate builder, answering book1-tools review 1 B1

**What.** The python suite of the push gate also collects content/euclid-book1/procedure/tools (test_menus.py, 35 tests, about a second). The one failing test, test_a_reading_through_a_known_line, pinned bisect_parallelogram_from_point instances at 1.56 and 1.77 degrees. Under the 2026-11-27 decision "Book I: a named figure whose centre the methods construct is read at half the bend" those raise OutsideBox, as that decision intends. The productions stand, and the test's pins move to 2.2 degrees, where both instances pass.

**Why.** The suite was run by no gate and no stage, so a licensed change to the productions broke it without anyone seeing. The productions follow a decision and the test predates it, so the test is the side that changes.

**Governs:** procedure/hooks/git_gate.py SUITES; content/euclid-book1/procedure/tools/test_*.py

**Licenses:** `procedure/hooks/git_gate.py`

## 2026-11-30. A refused push is never retried: the gate does not rerun suites that failed

**Who:** Claude (thread Fix repo hygiene and CI), from the coordinator's report of 67edc3e8

**What.** 1. **`procedure/push.py` retries only git's own rejection of the ref** after the gate passed (` ! [rejected] … (fetch first|non-fast-forward)` or ` ! [remote rejected] … (cannot lock ref`), and never when the gate's refusal is in the output. A verifier or suite refusal stops it at once.
2. **The gate never reruns suites on code they failed on.** A failing suite records the code key (`.git/push-gate-failed`); a later push of the same code is refused without running anything, until the code changes. A failure that mentions a timeout says to give the test a limit that holds or make it faster.
3. Tests: `procedure/tests/test_push.py` (what is retried), `test_git_gate.py` (the same failing code is refused unrun).

**Why.** Measured (W1): a game test sat at vitest's 5 s timeout under the gate's parallel suites; the gate refused, push.py retried, and a retried run passed by luck, so the red test reached main at 67edc3e8 (fixed in 1afbb74b). push.py matched rejection words anywhere in the output, and the gate reran suites on code that had just failed.

Residual (W9): a flaky test that passes on its first run still gets through; a test close to its limit is not flagged before it fails, because vitest's report gives a test's duration but not its limit, and the limits are set per test (core.test.ts 30 s, forecast.test.ts 300 s). The failure record is per clone: another clone pushing the same code runs the suites afresh.

**Governs:** procedure/push.py; procedure/hooks/git_gate.py push

**Licenses:** `procedure/push.py`, `procedure/hooks/git_gate.py`, `procedure/tests/test_git_gate.py`, `procedure/tests/test_push.py`

## 2026-11-30. The push gate reads what the tests open, and push.py regenerates a conflicting status

**Who:** Claude (thread Fix repo hygiene and CI), from pipeline review 25

**What.** Pipeline review 25 (16d3e9ed) passed 0bcc6a0e and named two gaps; both are closed:

1. **The read set is traced, not listed.** The gate runs the Python suite with an audit hook (`sitecustomize` on `PYTHONPATH`, `git_gate.TRACE`) that records every `*.md`/`*.png` file under the export a test process opens, and keeps the last passing run's set in `.git/push-gate-reads`. A prose push skips the suites only when it edits files outside that set and outside the declared stage inputs, `docs/decisions.md` and the constants' sources. A clone with no traced run yet runs the suites on every prose change. Measured at 0bcc6a0e: the trace adds `docs/research-asks.md`, `docs/theory/README.md`, `docs/status.md`, `docs/reviews/research-question-quality.md`, `procedure/README.md` and `docs/theory/46-the-learning-objective.md` to the declared set.
2. **`procedure/push.py` resolves a conflict in `docs/status.md` alone** by regenerating it (`pipeline.py status --write`) and continuing the rebase; any other conflict stops it for the thread.

**Why.** Measured (W1): review 25 changed "### A5." to "### A5:" in docs/research-asks.md, which test_ask.py reads; the gate let it through as unread prose and test_grade failed for the next pusher. Most rebases of the day stopped on docs/status.md, which every thread regenerates.

Residual (W9): the node suites are not traced (their tests read JSON, not prose, at 0bcc6a0e); a file a Python test opens only on a path the last passing run did not take is unseen; since docs/status.md is read by a test, a push that changes it runs the suites.

**Governs:** procedure/hooks/git_gate.py push; procedure/push.py

**Licenses:** `procedure/push.py`, `procedure/hooks/git_gate.py`, `procedure/tests/test_git_gate.py`, `procedure/tests/test_push.py`

## 2026-11-30. The game's path stages declare their tools' whole import closure

**Who:** Claude (thread "Make the DAG and town data-driven"), on game review 22's notes (2) and (3) and the coordinator's request of 2026-11-30 18:30 UTC

**What.** Two corrections to the game's path stages, from game review 22's uncounted notes, applied at the coordinator's request.

- **The import closure is declared.** `game/pipeline.json` reference-path reads, besides the DAGs and town files, every source file its tool or a subject's item module can import: `tools/reference_path.ts`, `tools/subjects.ts`, `game/src/core/*.ts`, `game/src/content/*.ts`, and all of `interfaces/src/` (`**/*.ts`, `**/*.tsx`), tests excluded. The interfaces glob is wider than any one closure, so the stage may go stale on a change it does not read, but it never stays current over one it does. `game/tools/stage_inputs.test.ts` computes the closure (esbuild bundles each stage's tool and every subject's item module and reports the files it read) and fails if any file of it is not in the declared inputs as `procedure/verify.py`'s `expand` reads them. So the declaration is checked against a computed closure, not kept by hand. Measured before the fix: the stub's module pulled in `interfaces/src/engine/session.ts`, `guide.ts` and `annotate.ts`, which no input named.
- **No stage reads its own output.** The stub's item module (`game/src/content/stub.ts`) no longer imports the stub's coin schedule. The stub's package moves to `game/src/content/stub-package.ts`, so reference-path's closure does not contain coin-schedule's output.
- **The screen opens a monument by the path's rule.** A monument is shown from the lattice day after the last building it needs first stood, which is the return after it on the reference run (`openingOn`, which the coin schedule prices on). Before, the screen showed it the moment that building stood. `builtDays` reads each node's first passed lesson day from the town's lesson events, and `monumentOpen` compares it with today. A test checks that it agrees with `openingOn` return by return. Revisit only if monument purchase gives a sourced reason.

**Why.** Rule 13 and note 66: a stage's ledger can call it current only if its inputs include everything its commands read. Review 22 (3) found that the module input named only `interfaces/src/*/index.ts` and not what those modules import. Measured, the gap was three engine files (W1). Review 22 (2): the schedule prices a monument on its path opening (note 88 §4c, Rule M″), so a screen that shows it earlier contradicts the price it will be sold at. W2: the closure test refuses, through the push gate, any import that escapes the declared inputs. What it cannot enforce: files a tool reads at run time by path other than imports (dag.json, town.json and reference.json, which are declared by glob), and the subject modules that `reference_path.ts` imports by a computed path. Those are bundled as extra entries from `tools/subjects.ts`, so a module outside that list would be missed.

**Governs:** game/pipeline.json reference-path and coin-schedule inputs; game/tools/stage_inputs.test.ts; game/src/content/monuments.ts monumentOpen; game/src/content/stub.ts, stub-package.ts

**Licenses:** `game/pipeline.json`

## 2026-11-30. An environment failure is not held against the code, and a fresh clone traces its read set at setup

**Who:** Claude (thread Fix repo hygiene and CI), from pipeline review 26

**What.** Pipeline review 26 (0bdc4b73) F1 and its uncounted note:

1. **Only a code failure is recorded.** `git_gate.suites` returns whether a suite ran and failed for its code. A missing `node_modules`, an exit of 126 or 127 (no such command), or output naming a full disk, a missing command or a missing pytest or module is an environment failure: the push is refused with the message, but the code key is not written to `.git/push-gate-failed`, so the push runs again once `env-setup.sh` has run.
2. **A fresh clone traces at setup.** `git_gate.py trace` runs the Python suite on HEAD's export under the read trace and stores the read set on a pass; `procedure/env-setup.sh` starts it in the background, so a cloud session's first push of unread prose skips the suites without slowing setup.

**Why.** Measured (W1): review 26 pushed with node_modules missing; the gate recorded the code as failed, and after env-setup.sh the same push was refused unrun. Every cloud session is a fresh clone with no traced read set, so its first prose push ran every suite.

Residual (W9): an environment failure the signs above do not name is still recorded against the code; changing any code file clears it. A push made before the background trace finishes (about 30 s after setup) runs the suites. A committed seed read set was not chosen: it would be a derived file with no stage to write it (W4).

**Governs:** procedure/hooks/git_gate.py; procedure/env-setup.sh

**Licenses:** `procedure/hooks/git_gate.py`, `procedure/tests/test_git_gate.py`, `procedure/env-setup.sh`

## 2026-11-30. Durations read the tries per site that theory 110 publishes

> **Superseded** by [decisions.md, "2026-11-30. Durations drop tries per site and price a lesson's failed Done after each act (theory 110 round 3)"](decisions.md#2026-11-30-durations-drop-tries-per-site-and-price-a-lessons-failed-done-after-each-act-theory-110-round-3) (2026-11-30). The text below no longer applies; follow the pointer.

**Who:** Claude (builder of durations), on the session owner's report of theory 110

**What.** When a compiled item publishes cap.tries_per_site, procedure/durations.py also bounds each mode's maximum by that many tries at every site: lesson T·Σ(commit and feedback) plus undos, test the dearest budget + undos of T tries a site plus undos, and guide T tries at each script step plus undos. It takes the smaller of this bound and the one that already holds without it. A tries_per_site that is not a positive whole number is refused.

**Why.** Theory 110 (under review) counts every commit, accepted or refused, as a try at its site, three a site in every mode, with undo giving none back and undos bounded (cap.undo = 2s per mode). Without the tries bound, the undo term prices each undo as a fresh commit, which on grade 4 sizes (undo up to 294) overstates U several-fold. Both bounds are upper bounds under 110's rules, so the minimum is one too. If 110 changes in review, this entry and the code follow it.

**Governs:** procedure/durations.py; note 67 §4

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`

## 2026-11-30. push.py keeps both sides' appended decisions

**Who:** Claude (thread Fix repo hygiene and CI), at the coordinator's request

**What.** `procedure/push.py` resolves a rebase conflict in `docs/decisions.md` when both sides only appended to the common base: the result is the upstream text followed by the replayed commit's additions. If either side changed anything above the base's end, the push stops for the thread as before. Together with the regeneration of `docs/status.md`, these are the only conflicts it resolves. Tests: `procedure/tests/test_push.py` (`appended`, and a scratch push with both conflicts).

**Why.** Measured (W1): on 2026-11-30 this thread's last four pushes through push.py each stopped on a docs/decisions.md conflict in which both sides had only added an entry at the end (decide.py appends), each one resolved by hand by keeping both. The coordinator asked for the union to be automatic when both sides only appended.

Residual (W9): two entries with the same heading appended on both sides are both kept, and nothing refuses the duplicate heading; a reader sees two entries of one name.

**Governs:** procedure/push.py

**Licenses:** `procedure/push.py`, `procedure/tests/test_push.py`

## 2026-11-30. Each script entry in items.json names its step's key

**Who:** Claude (item-compiler builder), on durations review 2 D3

**What.** compile_items.ts writes key (the directed move's args[0], the commit site of that step) on every script entry, beside goal and direction.

**Why.** Durations review 2 D3 prices the guided walk and the worked example as executions of commits, which needs each directed step's site; without the key durations.py falls back to a coarser bound. The key is the value the compiler already computes for the move; nothing new is chosen.

**Governs:** items.json script[].key

**Licenses:** `interfaces/scripts/compile_items.ts`

## 2026-11-30. Durations drop tries per site and price a lesson's failed Done after each act (theory 110 round 3)

**Who:** Claude (builder of durations), on theory 110 round 2 reader B E5, relayed by the session owner

**What.** procedure/durations.py no longer reads cap.tries_per_site. The rule it followed ('every commit is a try') was dropped from theory 110 in review. Under 110 §3 a practice item's Done is offered again only after an act, so the lesson maximum prices one failed Done's line after every act. An item is refused unless it publishes cap.done_after_act = true: today Done can fail without end. cap.undo stays per mode, and its form (per run or per site, U2 or U3) waits on 110 §4.

**Why.** Theory 110 round 3 (e05591ac) derives that every bound is a state with no act, and that a lesson's Done needs an act since the last failed submission. Its round 2 reader found the dropped tries rule still live in this tool, its note and its decision. Note 44 refuses unrestricted retries, and a Done that fails again without end is one.

**Governs:** procedure/durations.py; note 67 §4

**Supersedes:** `docs/decisions.md#2026-11-30. Durations read the tries per site that theory 110 publishes`

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-11-30. Durations price a scored item's repeated wrong commits exactly (durations review 3)

**Who:** Claude (builder of durations), on review 3 of durations (docs/reviews/tools/durations-review-3.md)

**What.** procedure/durations.py prices a scored item (test mode) by exact search over the engine's rules. Every commit is kept, at most budget in all. A wrong commit leaves its step undone (compile.ts apply), so the step stays on offer and no method dies. Only a step whose language holds a wrong response can take one. Along a path of right commits, the rest of the budget goes to the dearest such step offered so far. Past 200,000 states the bound is budget times the dearest step. Note 67 §4 is amended, and §6's false residual (the distinct-step sum as an upper bound) is removed.

**Why.** Review 3 R3-1 found the test bound below the engine's maximum on 172 of 270 grade 4 items (for example 2.18 against 14.57 minutes), so H was not a certificate. On the same scratch-compiled items, the new maximum equals the review's independent search (review3.py) on all 270 items it finishes. (Amended: that rule, theory 110 3b, was dropped in round 3, so the wrong-commit branch stays.)

**Governs:** procedure/durations.py; note 67 §4

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-11-30. A worked example's steps follow the order the session offers them

**Who:** Claude (item-compiler builder), on durations review 3

**What.** compile.ts builds an item's script along a route: at each point, the earliest trace step whose deps and after edges are all committed. Trace order is kept wherever the session offers it. A step that an answer cell's after edge holds back waits until what it follows is committed.

**Why.** Durations review 3 found that 9 chart items' scripts direct a step before its after edges allow it (for example MCAS-2025-12, step 2). The guided walk accepts only the directed move, so it would stop at a move the session does not offer. Note 15 §7.16 rule 5 says the route takes the trace's steps in an order the trace allows. The order is now built that way, not checked afterwards (note 56). After the fix, all 9 problems' scripts follow their edges (measured on their 7 families); interfaces 70/70.

**Governs:** interfaces/src/engine/compile.ts (script order)

**Licenses:** `interfaces/src/engine/compile.ts`

## 2026-11-30. Grade 4's ports pick is ordered, with (H) on unmixed signatures (note 104)

**Who:** Claude (grade 4 thread), from note 104, which passed its theory review in round 9 (reviews 17 and 18, two independent readers)

**What.** Note 104 §§3-4 and §5's interim are in force for grade 4's `ports` pick law (note 15 §7.18 rule 6, note 69 §4 rule 1). (1) The pick is ordered (§3, by fidelity: rule 7(a) and note 38 §1). (2) At single-input and bounded multi-input ports of an unmixed signature (no two ports of one sort of which one takes a list), the legal bindings are (H): every sort-respecting port function, compared up to the declared port symmetries (§4, by the adopted menus rule priced by the durations box and note 80). (3) At a `*` port the interim runs: pairwise distinct carriers, length at most the display's carriers of the port's sort. It is undecided, its cost is stated in §5, and the size bound that would replace it is research (draft pick-star-size-bound). (4) On a mixed signature no law is stated: every `ports` candidate of a type whose production has one is ineligible, and the type is refused only as rule 7(d) refuses any type (§1, §6 step 5). No grade 4 signature is mixed. Note 100 §2 item 4's declaration of (H-) stays withdrawn. The fix in note 104 §6 (publish (H) in TRANSLATE.md §1 and translate.py, the renderer's ordered pick in ItemView.tsx, the record's rule 7(a) test and its bindings.count wiring, detecting mixed signatures before calling count, which exits) is handed to the translate stage after the recertify run lands.

**Why.** The set pick fails rule 7(a) at 1,142 + 435 bank steps (679 credit another result) and refuses 119 families beyond what every law refuses; every ordered reading decodes every stored and sampled step. Among ordered readings the menus rule's information strictly increases with the legal set at the same modelled price, and (H) contains every other reading at single-input and bounded ports. At `*` lists no option attains the supremum (A4's first exit), so a bound is research. The cross-reuse clause on mixed signatures stops at A1's exit, since no grade 4 build needs it.

**Governs:** grade 4's ports pick law (note 15 §7.18 rule 6; note 69 §4 rule 1); note 100 §2 item 4

## 2026-11-30. Durations price budget + 1 kept test commits and no failed Done after a refusal (theory 110 round 4)

> **Superseded** by [decisions.md, "2026-12-01. Durations price a scored item at its budget (interim F1)"](decisions.md#2026-12-01-durations-price-a-scored-item-at-its-budget-interim-f1) (2026-12-01). The text below no longer applies; follow the pointer.

**Who:** Claude (builder of durations), on the session owner's report of theory 110 round 4

**What.** procedure/durations.py prices a scored item at budget + 1 kept commits while theory 110 §4a leaves the cap's form open between F1 (no commit at kept = budget) and F2 (the first commit past budget is kept, logged and ends the item). A practice item's failed Done line is priced at the start and after each accepted commit or undo, never after a refused commit, per 110 rule 6 (cap.done_after_act). The entry 'Durations price a scored item's repeated wrong commits exactly' is amended: 110 3b, the rule it waited on, was dropped.

**Why.** Under either F1 or F2 at most budget + 1 commits are kept, so budget + 1 is an upper bound that holds whichever 4a settles. Rule 6 says a refused commit is not an act, so pricing a failed Done after a refusal overstated U.

**Governs:** procedure/durations.py; note 67 §4

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-11-30. Research asks meet note 105's usability rules (R1-R5, R7, R8)

**Who:** Claude (research-question thread), from note 105, which passed its theory review in round 16 (reviews 31 and 32, two independent readers)

**What.** Note 105's rules R1-R5, R7 and R8 are in force for the research-ask construction (docs/research-asks.md). R1: A1 names at least one row of CLAUDE.md's table 'Find what governs your task', and A2 disposes of every unit its rows list (the table is migrated to links first, by rule 14). R2: objective, constraint and model rows quote their source, rendered as the enclosing paragraph or list item; summaries only for computed rows. R3: each unknown is a fact the input rows fix, its terms quoted from sources; two readings of a source are A2's exit. R4: an outcome cell is generated (a quantity at its cut, or an indicator's proposition), and an ask has one unknown: more than one unseparated comparison at A4 is A5's exit, saved, waiting on note 111. R5: A1 lists components with scope, options are settings, an unknown's on covers what it decides, A7's fallbacks lie within it. R7: a draft is saved and staged at every exit and removed only by send or a withdrawing note. R8: before ask.py send, two independent readers pass the rendered draft against brief items 1-5 (brief 5 checks D4 by note 105's dominance test). A4's exits and A6's not-determined row stay as research-asks.md writes them, under a banner pointing to note 111, until note 111 is adopted. Note 105 §7's migration and the tool changes follow, citing this entry.

**Why.** Anthony, 2026-11-30: there need to be clearer standards for judging research questions so that a resolution is actually useful. Note 105 measured what let notes 100, 102 and 104's defects through (missing governing texts, paraphrased rows, claim-laden cells, beaten not-determined rows, no reader before sending) and derived which steps a parser can refuse and which only readers catch.

**Governs:** docs/research-asks.md A1, A2, A4's 2026-11-30 sentence and its evaluation of a family, A5, A6's cells and several-unknown sentence, A7, A8, A9; procedure/ask.py; procedure/check_ask.py; CLAUDE.md's table 'Find what governs your task' and rule 11

**Licenses:** `procedure/ask.py`, `procedure/check_ask.py`, `procedure/tests/test_ask.py`, `procedure/tests/test_check_ask.py`

## 2026-11-30. A family's goal stated as a value reads as the kit's sentence for it

**Who:** Claude (interfaces builder), with the Book I thread

**What.** The item compiler takes a family's prompt from its requested result (note 15 §7.18 rule 1). When a family states that result as a value instead of words (Book I's anchor families in anchor_families.json: requested null, goal the anchor step's result, or what a decision decides), the prompt is the subject kit's goal(value), a new optional TemplateKit field. compile_items reads anchor_families.json beside domain/families.json, and refuses a family with neither a requested sentence nor a goal the kit phrases.

**Why.** Rule 1 preserves the givens and the requested result (resolution of problem 38 §1), not a publisher's wording. An anchor family has no source sentence; its requested result is the step's result, a value. Words for a value are the subject's (the kit's face() already holds them for carriers), so the kit phrases it and the compiler holds no subject words. Before this, all 124 Book I anchor families were refused for want of a sentence.

**Governs:** interfaces/src/engine/compile.ts (TemplateKit.goal); interfaces/scripts/compile_items.ts (the prompt)

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/scripts/compile_items.ts`

## 2026-11-30. The session cites the 2026-11-24 decision for what differs by mode, not brainstorm 07 §5

**Who:** Claude (session builder)

**What.** session.ts's header and the comment on a test's one submission cite the decision 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences) and theory/110 (2.5, 3e) in place of brainstorm 07 §5. procedure/owners.json's session entry governs by the same decision, note 44 item 4, theory/68 and theory/110 (in review). Comments and the owners entry only; no behaviour changes.

**Why.** No decision adopts brainstorm 07 §5, and the 2026-11-24 decision that adopts note 25 points to brainstorm 07 §9 (note 68's question, struck 2026-11-30; theory/110 2.5). The citations pointed at an unadopted text (reviews 9, 10, 11 and 12 of theory/110, handed on).

**Governs:** interfaces/src/engine/session.ts (comments); procedure/owners.json (session entry)

**Licenses:** `interfaces/src/engine/session.ts`

## 2026-11-30. Durations price the Done that ends every run (theory 110 round 7, 4a open)

**Who:** Claude (builder of durations), on the session owner's report of theory 110 round 7 (review 12 B2)

**What.** The box gains a required feature 'done', one per Done click. Every run is priced with the Done it ends with: practice, test, and the walk's Next or Close. A practice item also gets a failed Done (its click and its line) at the start and after each accepted commit, except the one that completes it. A test is budget + 1 commits plus a Done, which covers both open forms of theory 110 §4a: F1 ends with a Done, and F2 ends at the first commit past budget. A box without 'done' is refused.

**Why.** Theory 110 round 7: under F1 a test run ends with a Done, which item_row did not price (review 12 B2), so U and H were below a reachable execution. The lesson's failed Dones were priced as a line with no gesture. Note 44 counts the work the player does.

**Governs:** procedure/durations.py; note 67 §4

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-11-30. Interim item bounds while note 110 is open

> **Superseded** by [decisions.md, "2026-12-01. Interim item bounds withdrawn: the status quo runs (note 105 R8)"](decisions.md#2026-12-01-interim-item-bounds-withdrawn-the-status-quo-runs-note-105-r8) (2026-12-01). The text below no longer applies; follow the pointer.

**Who:** Claude (research; the coordinator asked for a lawful interim)

**What.** Until note 110 is adopted, the session runs these interim bounds. Each places a feasible option, which no other option dominates, where the status quo is infinite. None of them decides 110's question.
- **No undo in any mode** (`UNDO_CAP`: lesson 0, guide 0, test 0; published as `cap.undo`).
  - The guide's 0 is 110 rule 7 (4d, separated).
  - In lessons and tests it is U3, one member of 110 4d's unranked class, placed without a source.
  - Its cost: each accepted-cap option attains at most one node over it, at a law on the kept record: one that needs an undo in the practice record, a method that only a switch reaches, or a kept record that is incomplete or reordered (note 112 §3; amended 2026-12-01). In a test, on the 12 items where a shorter method fits, U3 cannot recover a slip (110 4d, "The test leg").
- **The budget at commit** (110 rule 3, F1). Once the accepted commits reach `budget`, no commit is offered. A commit made through a typed entry there is refused with its reason, and nothing is logged (`cap.kept_at_commit`). With no undo, accepted equals kept, so the count needs no choice among 110's readings of the budget.
- **Done after an act** (110 rule 6; `cap.done_after_act`). A passing submission ends the item in every mode.
- **A finite budget** (110 rule 4). The game's stub and fallback items declare budget 1.

**Why.** `durations.py` refuses every item (note 67 §4) while the session does any of these:
- bounds no undo;
- does not enforce the test cap at commit;
- lets a practice Done fail again with no act between.

So the game has no priced item. Each of these status quos is infinite, which note 44 item 4 excludes ("cannot support a hard wall-clock guarantee").

Note 105 R8 brief 5 says that at a stopped draft the excluded status quo runs "until note 111 lands a replacement or note 109 settles one". This entry places U3 before either is adopted, by the route those notes research (note 109 §2 item 5; note 111 "What runs", case 3). It is their instance, listed in note 109 §1, and it holds only as far as they are adopted and rule on it (amended 2026-12-01, review 24 of note 110, B1). If they rule that the excluded status quo keeps running there, this entry is withdrawn and U0 runs. Within that route, a placement must be feasible and undominated, and is stated as unsourced, with its cost.

U3 is finite and meets 110 3c's deadline. No option dominates it. At a law where encoding needs a record with no undo, U3 holds a node that every accepted-cap option can lose. That holds under both readings of the bias term that review 21 B1 names.

F1 at the budget, Done after an act and a finite budget are each a finite option that 110 §3 derives. While no undo is offered, none of 110's open readings of what the budget counts arises (review 22 B1).

This entry does not decide which member of the class runs. 110's restart takes U3 as the status quo.

**Governs:** interfaces/src/engine/session.ts; items.json cap; procedure/durations.py

**Licenses:** `interfaces/src/engine/session.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/src/engine/gates.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-11-30. Theory holds mathematics; workflow rules live in docs/workflow.md

> **Superseded** by [decisions.md, "2026-12-01. Revert the Nov 30 framing changes; note 15 §7 stays in procedure/P.md"](decisions.md#2026-12-01-revert-the-nov-30-framing-changes-note-15-7-stays-in-procedurepmd) (2026-12-01). The text below no longer applies; follow the pointer.

**Who:** The coordinator as organiser (Anthony, 2026-11-30 22:33 UTC: "You're the organizer"), on Anthony's statement of what docs/theory is for; carried out by Claude (thread "Move rules out of theory notes")

**What.** The project's rules are moved out of the theory notes into the places where they are enforced.

1. **`docs/theory/` holds mathematics only.** It holds models, definitions, theorems and derivations, plus the asks to the outside researchers and their answers. Its purpose is to organise the mathematical theory the project needs. It is not a rulebook.
2. **Workflow and process rules are stated once, in [`docs/workflow.md`](workflow.md)**, each as a rule with no derivation, and enforced by `procedure/` tools where possible. CLAUDE.md points there. `decisions.md` stays as the dated log of how rules came to be, and rules are not read from it.
3. **Game and pipeline rules live in code and data with tests**, with a one-line pointer to the theory note that justifies them, where one exists. The rules in notes classed R (39, 40, 50 to 52, 54, 55, 57 to 65, 67, 69 to 74, 83, 86, 91) and note 15 §7 move there incrementally. §7 goes to `procedure/P.md`, and the tests cite rule ids.
4. **Process notes are historical:** 56, 66, 87, 92 to 97, 103, 105, 107 to 109, 111 and 113. Their in-flight review series stop (111 at round 11, 113 at round 1, 109). Their measurement scripts move to `docs/process-measurements/` (with this classification). Their rules in force are restated in workflow.md. Dropped and not carried over: 92 C1's "review until clean" and 96's re-review of the whole note, 97, 103 R2 and R3, 94, 107, 108, 109 and 111. 113 R2 survives as V2's "states its live instance".
5. **Theory review** (workflow.md V2) is two independent readers per round. A finding blocks only under V1 (note 87 R1's measured-defect test) and states its live instance. Other findings are recorded as follow-ups in the note. Once the blocking findings are fixed, one reader verifies the fixes, with no re-review of the whole note.
6. **Open questions** (workflow.md Q1 to Q3). Only mathematical questions go to a theory note or to the researchers. Process and design questions are the organiser's (the coordinator's) to decide from evidence, recorded here. When a held decision blocks the build, the organiser places an undominated feasible interim and records it with its cost. CLAUDE.md rule 2 and "How to settle an open question" are rewritten to match.
7. `procedure/note.py`'s skeleton no longer tells an author that a note "becomes a rule". It says that the note is mathematics and that rules using it live in code or in workflow.md.

**Why.** Anthony, 2026-11-30 22:31 to 22:33 UTC: "Why are rules stored in notes, of all things?" The theory folder "was never meant to establish rules at all. It was to organize the development of the mathematical theory needed for any aspect of the project". It was also the outbox for external research and the place answers were posted. And "You're the organizer, not them." The coordinator, as organiser, set the structure (thread "Move rules out of theory notes").

Measured at 0b28d3fe: 121 files in docs/theory. 39 are mathematics, 41 are mathematics that also state rules, 26 are game or pipeline rules with little mathematics, and 15 are process (docs/process-measurements/note-classification-2026-11-30.md). Every R and P note dates from note 39 (2026-11-25) on. The cause in the text was CLAUDE.md rule 2 and "How to settle" step 3, which sent every unsettled question to a theory note that "gives a rule". Since 2026-11-25, 770 of 1,152 non-merge commits touch theory, its reviews or ask drafts. Theory reviews fill 419 files (4.9 MB). Of 439 blocking findings on notes 85 to 111, 15% changed an act on stored work (M18). Grade 4's interfaces, gates, durations and dag stages have never run. The review rules (two readers, until clean) were enforced by no tool.

Residual (W8): whether a new note is mathematics, and whether a finding has a live instance, stay judgment. Nothing refuses a process note. The R notes' rules are not yet all in code with tests citing them; that migration is incremental, with note 110's game rules (cap, undo, Done) moving to session.ts and the compile spec once its current readers finish.

**Governs:** docs/theory/ (what it holds); docs/workflow.md; CLAUDE.md rules 2, 3, 11, 14 and "How to settle an open question"; theory review; procedure/note.py

**Supersedes (void: this entry was reverted on 2026-12-01 and the banners it wrote were removed):** `docs/decisions.md#2026-11-30. Reviews run until clean (note 92 C1, status quo kept)`, `docs/decisions.md#2026-11-30. Two independent reviewers read each review round of a theory note (note 96, note 92 C2)`, `docs/decisions.md#2026-11-30. A question a well-defined question can settle goes to the researchers`, `docs/decisions.md#2026-11-30. Recurring defect kinds stay with review; no new automated guard on the remaining work (note 94 §2, note 92 C3)`, `docs/workflow-correction.md`, `docs/theory/56-correct-by-construction-resolution.md`, `docs/theory/66-tools-as-the-only-write-path-resolution.md`, `docs/theory/87-workflow-overregulation-audit-resolution.md`, `docs/theory/92-coordination-research-program-resolution.md`, `docs/theory/93-long-stage-runs-resolution.md`, `docs/theory/94-fixes-and-construction-resolution.md`, `docs/theory/96-review-detection-resolution.md`, `docs/theory/97-reviewer-focus-resolution.md`, `docs/theory/103-rounds-per-note-resolution.md`, `docs/theory/105-usable-answers-resolution.md`, `docs/theory/107-review-overhead-and-materiality-resolution.md`, `docs/theory/108-cap-and-decisions-split-resolution.md`, `docs/theory/109-held-status-quo-resolution.md`, `docs/theory/111-a4-comparison-exits-resolution.md`, `docs/theory/113-findings-with-no-live-instance-resolution.md`

**Licenses:** `procedure/note.py`

## 2026-11-30. Note 15 §7 moves to procedure/P.md

> **Superseded** by [decisions.md, "2026-12-01. Revert the Nov 30 framing changes; note 15 §7 stays in procedure/P.md"](decisions.md#2026-12-01-revert-the-nov-30-framing-changes-note-15-7-stays-in-procedurepmd) (2026-12-01). The text below no longer applies; follow the pointer.

**Who:** Claude, carrying out step 6 of decision 2026-11-30 "Theory holds mathematics; workflow rules live in docs/workflow.md" (the organiser's plan)

**What.** Note 15 §7 (procedure P, §7.1 to §7.18) moves verbatim to [`procedure/P.md`](../procedure/P.md), with the same numbering and its links rebased. Note 15 keeps §§0–6 and 8 (the mathematics), and its §7 headings remain as pointers so every existing anchor link resolves. A citation of "note 15 §7.N" in code, data, a stage or a review means P §7.N. New citations write "P §7.N". Existing citations in kernel files and stage inputs are not rewritten, because a comment edit there would stale every stage that reads them for no change in behaviour. CLAUDE.md, `procedure/README.md` and the theory index now point to P.md. §7.1 and §7.4 to §7.7 are argument rather than rule, and return to note 15 once no rule section cites them. Giving each rule an id that tests cite follows tool by tool, as each tool is next changed.

**Why.** The organiser's step 6: game and pipeline rules live where they are enforced (workflow.md L2), and theory holds mathematics (L1). §7 was the one rulebook inside a theory note. 113 files cite it, and 18 of them are kernel files.

**Governs:** procedure/P.md; docs/theory/15-skill-structure-formulation.md §7; CLAUDE.md rule 4 and the governing table

## 2026-11-30. No undo in any mode; budget at commit; Done after an act

> **Superseded** by [decisions.md, "2026-12-01. Revert the Nov 30 framing changes; note 15 §7 stays in procedure/P.md"](decisions.md#2026-12-01-revert-the-nov-30-framing-changes-note-15-7-stays-in-procedurepmd) (2026-12-01). The text below no longer applies; follow the pointer.

**Who:** The coordinator as organiser (docs/workflow.md Q2); carried out by Claude (thread 'Build the item compiler and gates stages')

**What.** Every item runs with these rules in every mode (lesson, guided walk, test). They are game rules: they live in `interfaces/src/engine/session.ts` and in the caps the compiler publishes (`interfaces/scripts/compile_items.ts`), with tests that cite their ids (S1 to S5, listed in `docs/tools/item-compiler-and-gates.md` §4).
- **S1. No undo.** A kept commit is never withdrawn (`UNDO_CAP` 0 in every mode; `cap.undo` 0 per mode).
- **S2. The budget at commit.** The budget counts accepted commits; a commit a lesson refuses is not counted (the three-tries bound covers those). Once the count reaches the budget no commit is offered, and one made through a typed entry is refused with its reason and nothing logged (`cap.kept_at_commit`).
- **S3. Done after an act.** In a lesson, Done is offered again only after a kept commit since the last failed submission. In a guided walk, Done is offered once the walk is done. A test has one submission. A passing submission ends the item in every mode (`cap.done_after_act`).
- **S4. A finite budget.** The session refuses an item whose budget is not a whole number of at least 1. The game's stub and fallback items declare 1.
- **S5. No act offered and then declined.** At a bound the session offers no act and shows the reason (F1 of note 110).

This is final, not an interim. It replaces the entry "Interim item bounds while note 110 is open".

**Why.** Whether lessons and tests offer undo is not a well-defined mathematical problem. Note 110 showed that the objective does not rank the options under the declared class, and note 112 found no study that varies the withdrawal of a right move. So it is an empirical and design question, which the organiser decides from evidence (docs/workflow.md Q2).

The evidence:
- The closest studies show no learning gain from the freedom to go back over or vary practice work: Corbett and Anderson 2001 found equivalent tests, and Waalkens, Aleven and Taatgen 2013 found no effect on learning outcomes. Both measure group averages, and neither varies the withdrawal of a right move (note 112, reviews 3 and 4).
- The freedom costs practice time. Corbett and Anderson's constrained group finished fastest, and every undo adds an undo and a re-commit (note 44 item 2).
- No undo keeps durations and scoring simple. Every execution is finite with a published bound, so `durations.py` can price every item (note 44 item 4), and a test's budget means one thing.

The cost: on 12 grade 4 items a test slip cannot be recovered by undoing it and finishing a shorter method (note 110 4d, "The test leg"). The laws under which an accepted-cap option would attain one node more in a lesson (note 110 4d L+, note 112 §3's method and completion laws) are not excluded by any source.

S2, S3, S4 and S5 are note 110 §3's derived rules. The guided walk's S1 is note 110 4d's separated result.

**Governs:** interfaces/src/engine/session.ts; interfaces/scripts/compile_items.ts (cap); procedure/durations.py; notes 110 and 112

**Supersedes (void: this entry was reverted on 2026-12-01 and the banners it wrote were removed):** `docs/decisions.md#2026-11-30. Interim item bounds while note 110 is open`

**Licenses:** `interfaces/src/engine/session.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code

> **Superseded** by [decisions.md, "2026-12-01. Revert the Nov 30 framing changes; note 15 §7 stays in procedure/P.md"](decisions.md#2026-12-01-revert-the-nov-30-framing-changes-note-15-7-stays-in-procedurepmd) (2026-12-01). The text below no longer applies; follow the pointer.

**Who:** Claude, carrying out step 6 of decision 2026-11-30 "Theory holds mathematics; workflow rules live in docs/workflow.md" (the organiser's plan)

**What.** The 26 theory notes classed as game or pipeline rules (classification of 2026-11-30, `docs/process-measurements/note-classification-2026-11-30.md`) are historical records. The rule each one states is in force where it is implemented, and each of those places already cites its note:

| Notes | Where the rule lives now |
|---|---|
| 39, 40, 50 (sampling; §7.16 as written) | [`procedure/P.md`](../procedure/P.md) §7.2 and §7.16; `procedure/check.py`; `content/grade4/DOMAIN.md`, `content/euclid-book1/DOMAIN.md` and its `editions.py` |
| 51, 52, 54 (indirect proofs, supposed positions, picks) | `procedure/check.py`, `procedure/construct.py`, `procedure/README.md` (step format) |
| 55, 57, 58 (granted results, rivals, last step's goal) | `procedure/P.md` §7.12; `procedure/construct.py`; Book I's `productions.py` and `families.json` |
| 59 to 65, 70, 71, 73, 74, 83 (Book I figure, snap and reading conventions) | Book I's `procedure/productions.py` (its step builder), `tools/menus.py`, `tools/solve.py`, `TRANSLATE.md` |
| 67 (the DAG and durations stages) | `procedure/dag.py`, `procedure/durations.py`, the subjects' `pipeline.json` |
| 69 (offers and wrong acts) | `interfaces/src/engine/compile.ts`, `procedure/construct.py`, the translate tools, both `TRANSLATE.md` |
| 72 (stated-method realizations) | grade 4's `tools/extend.py`, `build.py` and `certify.py` |
| 86 (menu exclusions) | `procedure/P.md` §7.18 |
| 91 (free commits carry no evidence) | `procedure/check.py`, `procedure/construct.py`, the translate tools, `procedure/README.md` |

These notes are not reviewed or extended. A change to one of these rules is made in its code (with its test) or in P.md, by `decide.py add`, never by editing the note. Where a rule's code reads differently from its note, the code is what runs, and a defect in it is fixed in the code (workflow.md W5). The mathematics in note 64 (one measure for every reading) and note 65 (a snap's move) stays citable as a record.

**Why.** workflow.md L1 and L2. Each of these rules is already implemented in the code, data or spec named above, and that place already cites the note, so no rule text moves. What changes is which text is authoritative: the implementation, not the note.

**Governs:** docs/theory notes 39, 40, 50 to 52, 54, 55, 57 to 65, 67, 69 to 74, 83, 86 and 91

**Supersedes (void: this entry was reverted on 2026-12-01 and the banners it wrote were removed):** `docs/theory/39-sampling-the-domain-resolution.md`, `docs/theory/40-worked-solution-rules-review.md`, `docs/theory/50-sampling-from-historical-papers-resolution.md`, `docs/theory/51-indirect-proofs-in-traces-resolution.md`, `docs/theory/52-supposing-a-position-resolution.md`, `docs/theory/54-choices-at-inference-sites-resolution.md`, `docs/theory/55-granted-results-and-obligations-resolution.md`, `docs/theory/57-rivals-at-inference-sites-resolution.md`, `docs/theory/58-goal-of-the-last-step-resolution.md`, `docs/theory/59-degenerate-figures-resolution.md`, `docs/theory/60-degenerate-figures-names-resolution.md`, `docs/theory/61-reading-and-proving-coincidences-resolution.md`, `docs/theory/62-which-relations-snap-resolution.md`, `docs/theory/63-measuring-three-points-on-a-line-resolution.md`, `docs/theory/64-one-measure-for-every-reading-resolution.md`, `docs/theory/65-the-items-readings-and-the-snaps-move-resolution.md`, `docs/theory/67-dag-and-durations-stages-resolution.md`, `docs/theory/69-compiled-offers-and-wrong-acts-resolution.md`, `docs/theory/70-items-figure-closed-snaps-and-stop-grids-resolution.md`, `docs/theory/71-a-figures-inside-resolution.md`, `docs/theory/72-stated-method-gates-resolution.md`, `docs/theory/73-readings-through-known-lines-resolution.md`, `docs/theory/74-one-relation-one-reading-resolution.md`, `docs/theory/83-declared-relations-and-one-angle-stop-resolution.md`, `docs/theory/86-menu-exclusions-judged-rendered-resolution.md`, `docs/theory/91-free-commits-carry-no-evidence-resolution.md`

## 2026-11-30. Durations price a scored item at its budget (session rule S2)

> **Superseded** by [decisions.md, "2026-12-01. Revert the Nov 30 framing changes; note 15 §7 stays in procedure/P.md"](decisions.md#2026-12-01-revert-the-nov-30-framing-changes-note-15-7-stays-in-procedurepmd) (2026-12-01). The text below no longer applies; follow the pointer.

**Who:** Claude (durations builder)

**What.** durations.py prices a test at budget kept commits plus its one Done, not budget + 1. Its docstring and tests cite session rules S2 and S3 (docs/tools/item-compiler-and-gates.md §4) in place of theory 110 §4a and rule 6.

**Why.** S2 is final and in code (25679c02): accepted counts commits at commit time and offers() is empty once it reaches budget, so no commit is made past the budget. budget + 1 priced a commit the session never offers, which inflated tau and H.

**Supersedes (void: this entry was reverted on 2026-12-01 and the banners it wrote were removed):** `docs/decisions.md#2026-11-30. Durations price budget + 1 kept test commits and no failed Done after a refusal (theory 110 round 4)`

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-11-30. Book I: the box reads a stated bound with the stored figure's rounding error

**Who:** Claude (book1-tools builder, thread: Build teaching interfaces for each skill), on note 106 review 13's measurement, at the coordinator's request

**What.** - *A stated bound allows the rounding of the stored figure* (`productions.stated_bounds`, `side_ratio`, `box_check`; constants `STORED`, `FLOAT`). Each bound the box reads on the given figure (a length, a point's gap from a line, a ratio, every angle of a figure, the angles in turn round a point, and the domain's 1/5 ratio stop) passes when its measure lies within the bound widened by the error that rounding the given points to 9 places (`tools/trace.py` `pt`) puts into that measure, plus 1e-9 for the arithmetic. Before, each was read with a fixed 1e-9. Rule implemented: note 15 §7.18 rule 12 ("Certify the whole declared parameter set") with resolution 38 §6's P(θ), which reads "geometric bounds" at θ itself. DOMAIN.md declares each family's box, so a θ in the declared Θ meets each stated bound exactly. A computed test that rejects such a θ is a fault of the code. It is not P(θ) failing, and fixing it keeps the declared Θ (it narrows nothing). The slack's value follows from that rule and the rounding `trace.pt` applies. The numeric guard's decision (2026-11-26 "Book I's step builder and menu search after trace review 4", "Its tolerance is the bound on the error that rounding the stored points puts into each term of a fact") is the nearest precedent, not the governing text: it sets the guard in `tools/trace.py`, not the box.
- *Stage* (decision 2026-11-26 "Book I: trace review 14's box findings applied as input to translate's certification"; decision "A review answers its declared question; other findings are handed on to their stage"): the finding is the translate stage's certification of the parameter ranges, and this change is made for it. The code it changes is `productions.py`, a book1-tools file, which this thread builds (owners.json; any thread may change a tool). No stored trace changes: the trace, split-anchor, check, types, sweep and translate stages were rerun.
- *Defect measured* (W1): note 106 review 13, check item 6. In `square_secant_exceeds_diagonal` at the declared edge `BE_over_side` = 0.2, 63 of 400 draws were left out as "BE/AB outside [0.2, 5]", against 0 with the rounding removed. The least computed BE/AB − 0.2 was −4.5e-9, against a slack of 1e-9. Note 106 review 16, check item 6, measured every declared parameter edge (168 edges, 40 draws each): refusals that pass without the rounding at 4 edges in 2 families (`square_secant_exceeds_diagonal` `BE_over_side` at both ends, `isosceles_perpendiculars_sum` `AD_over_AB` at both ends). After the change: 0 of 168 edges, and 400 of 400 draws pass at 0.2 and at 0.8.
- *Guide and refuse* (W2): the box is the one object. It leaves out a figure off a bound by more than the rounding error, and keeps a figure within it. Test `test_a_declared_edge_passes_the_box`.
- *Residual* (W9): the margin tests (`within_margin`, 1e-6 in degrees) and the productions' incidence tests are not changed. Whether rounding can carry a reading across them at the shortest lengths of a box is not measured here; it is part of note 106 §10.2's `float_bound` inventory. The 1e-9 for float arithmetic is not itself a derived bound.

**Why.** The box refused declared parameter values at the edge of their ranges: each stated bound was read on the stored, rounded figure with a slack (1e-9) below the error that rounding puts into the measure. A refused declared θ would be a cell that every certificate form but O0 refutes (note 106), though the exact predicate admits it. So the fix belongs in the box's code, and keeps the declared Θ.

**Governs:** content/euclid-book1/procedure/productions.py stated_bounds, side_ratio, box_check

**Licenses:** `content/euclid-book1/procedure/productions.py`

## 2026-12-01. Revert the Nov 30 framing changes; note 15 §7 stays in procedure/P.md

**Who:** The coordinator as organiser, on Anthony's approval of the audit of the Nov 30 changes (2026-12-01 02:53 UTC: "Go ahead."); carried out by Claude (thread 'Audit today's changes against the understanding')

**What.** Nine commits of 2026-11-30, made between 22:39 and 22:50 UTC from a misreading of what `docs/theory/` and research are for, are reverted. One of them (the move of note 15 §7) is kept, with a new reason.

Reverted, file for file (an inverse patch of each commit, decisions.md excepted):
- `2fb3b43b` "Theory holds mathematics; workflow rules move to docs/workflow.md": `docs/workflow.md` (Q1 to Q3, V1 to V4 and the rest) is removed; CLAUDE.md rules 2, 3 and 14 and "How to settle an open question" return; the process notes lose their "historical" banners; the measurements return to `docs/theory/92-measurements/` and `105-measurements/`; `procedure/note.py`'s skeleton returns.
- `b0689874` and `1f54519c`, the two rewrites of CLAUDE.md rule 2 (rule 2 is restated separately, decision 2026-12-01 "Rule 2 restated from UNDERSTANDING.md §2 and §3").
- `e2ca6b68`, the ask send gate's "only findings that break the ask block": two readers who both report nothing again (note 105 R8).
- `4a6f3ff7`: reviews 24 of note 110 and 4 of note 112 return to the verdicts their readers recorded (both fail).
- `25679c02` "No undo in any mode ... final": the interim entry "Interim item bounds while note 110 is open" is in force again, note 110 and note 112 stay open, and `session.ts`, `compile_items.ts`, `compile.test.ts` and `docs/tools/item-compiler-and-gates.md` return to the interim's text (behaviour was unchanged by the reverted commit).
- `be151c64`: `durations.py` prices a test at budget + 1 again, with its tests. Pricing at the budget is right only if the session's refusal past the budget (the interim's F1) is the rule that runs; that is the durations builder's to re-land with the interim as its cause.
- `63fc5ec0`: the 26 notes classed R lose their "historical" banners.
- `54824572` is reverted and redone at once, so its content stands: note 15 §7 is in `procedure/P.md`, verbatim (§7.1 to §7.18, 1,725 lines, equal to note 15 §7 at `54824572^` once links are rebased; every relative link resolves), note 15 keeps a pointer heading for each subsection, and CLAUDE.md, `procedure/README.md` and the theory index point to P.md. P.md's header cites this entry.

decisions.md stays append-only. The reverted entries stay as records, each bannered here. The banners they wrote on older entries are removed, and their **Supersedes:** lines are marked void, so the older entries are live again: "A question a well-defined question can settle goes to the researchers", "Reviews run until clean (note 92 C1, status quo kept)", "Two independent reviewers read each review round of a theory note (note 96, note 92 C2)", "Recurring defect kinds stay with review; ...", "Interim item bounds while note 110 is open" (with its cost line as it was) and "Durations price budget + 1 kept test commits and no failed Done after a refusal (theory 110 round 4)". The 2026-11-25 clause "treat it as a research question" is unstruck.

Not redone here: moving the workflow rules out of theory notes into one rules file. `UNDERSTANDING.md` §7 calls it "right in substance but needs re-checking"; it will be redone from §3 and §6, not from the Q1 to Q3 split.

**Why.** `UNDERSTANDING.md` (Anthony's confirmed statement, 2026-12-01) and the audit of these commits (`/mnt/project-files/audits/2026-11-30-changes-vs-understanding.md`, read-only, approved by Anthony 2026-12-01 02:53 UTC: "Go ahead."):
- Q2 ("process and design questions are the organiser's to decide from evidence") and the narrowing of the 2026-11-25 clause contradict line 11 (the objective standard applies to "process design itself") and line 12 ("Unsettled questions are research questions by default").
- Making note 92 historical contradicts line 42: "How to coordinate the AI work is itself a research program for the external researchers."
- The "decision hinges" rule 2 and the ask gate's "unable to settle its decision" are what line 20 rejects: "The point is 'making things absolutely perfect when it's not clear what perfection looks like yet,' not getting unstuck."
- The final undo entry's reason, that undo "is not a well-defined mathematical problem ... the organiser decides", contradicts lines 11 and 12; the interim before it, with note 110 open, does not.
- The R notes' banners retired research results without moving any rule; the commit's reason was the "theory as overhead to cut" framing that line 48 names.
- The note 15 §7 move is what line 23 asks for: "It was never a rulebook. Operating rules don't belong in notes."

**Governs:** CLAUDE.md rules 2, 3, 11, 14; docs/research-asks.md A8; procedure/P.md; interfaces/src/engine/session.ts; procedure/durations.py; procedure/note.py; the theory notes' banners

**Supersedes:** `docs/decisions.md#2026-11-30. Theory holds mathematics; workflow rules live in docs/workflow.md`, `docs/decisions.md#2026-11-30. Note 15 §7 moves to procedure/P.md`, `docs/decisions.md#2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code`, `docs/decisions.md#2026-11-30. No undo in any mode; budget at commit; Done after an act`, `docs/decisions.md#2026-11-30. Durations price a scored item at its budget (session rule S2)`

**Licenses:** `procedure/note.py`, `procedure/durations.py`, `procedure/tests/test_dag.py`, `procedure/tests/test_durations.py`, `interfaces/src/engine/session.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-12-01. Rule 2 restated from UNDERSTANDING.md §2 and §3

**Who:** The coordinator as organiser, on Anthony's approval of the audit of the Nov 30 changes (2026-12-01 02:53 UTC: "Go ahead."); carried out by Claude (thread 'Audit today's changes against the understanding')

**What.** CLAUDE.md rule 2 is restated from `UNDERSTANDING.md` §2 and §3 in Anthony's own words: the standard is objective correctness reached through mathematics, everywhere, process design included; an unsettled question is a research question by default and is never put to Anthony; `docs/theory/` is the research programme Claude runs, where the theory any part of the project needs is developed and the outbox for asks and answers; Claude is always searching for the most ambitious well-defined questions whose answers would reduce ambiguity anywhere in the project, not only when stuck; the search is kept in `docs/research-candidates.md`; theory was never a rulebook; the finished mastery, credit-assignment and scheduling research is a result to build on. "How to settle an open question" steps 3 and 4 no longer say a note "gives a rule": a note works the question out, and a rule that follows is carried to where it is enforced.

`docs/research-candidates.md` is kept as the start of that standing search. Its header no longer routes candidates through the reverted Q2 and V5, it says that candidates 2, 3, 4 and 7 build on the finished results and reopen none of them, and it gains entry 11 (note 92's programme).

**Why.** `UNDERSTANDING.md` lines 9 to 12, 15 to 24 and 50, and Anthony's words they quote: 2026-11-23 ("There's an objectively correct way to set up a mastery learning system"; "the most ambitious/ideally resolvable conjecture that would most benefit the project"), 2026-11-25 ("I have no authority here"), 2026-11-30 22:32 ("It was never meant to establish rules at all. It was to organize the development of the mathematical theory needed for any aspect of the project"), 22:46 ("You are supposed to be actively and ALWAYS searching for ambitious research questions ... It's not for getting unstuck") and 22:50 ("we finished that research project"). Candidates 2 and 4 were checked against line 24: candidate 4 takes note 25 C7's joint inference as given and asks how to apply it through FSRS's one grade per unit, which the README calls a stand-in; candidate 2 takes note 41's optimality under the true model as given and asks for the loss when the game's outside FSRS weights are not that model. Neither reopens the finished research.

**Governs:** CLAUDE.md rule 2 and 'How to settle an open question'; docs/research-candidates.md

## 2026-12-01. Process notes: open coordination questions go to the outside researchers

**Who:** The coordinator as organiser, on Anthony's approval of the audit of the Nov 30 changes (2026-12-01 02:53 UTC: "Go ahead."); carried out by Claude (thread 'Audit today's changes against the understanding')

**What.** The in-house review series of the process notes that were stopped on 2026-11-30 (notes 109, 111 and 113 among them) are not restarted. The coordination questions they hold go to the outside researchers through [note 92](theory/92-coordination-research-program-resolution.md)'s programme, as asks built by A1 to A9; `docs/research-candidates.md` entry 11 points there. The rules these notes already gave, through the decisions that adopted them, stay in force until an answer lands. Notes 110 and 112 (undo, retries and the move cap) are game design, not process: they continue under the usual theory review, by their owner, from the failing reviews 24 and 4.

**Why.** `UNDERSTANDING.md` line 42: "How to coordinate the AI work is itself a research program for the external researchers. My own patches alone can't settle it" (Anthony, 2026-11-30 00:33: "I simply do not trust that you actually know what to do ... asking you to keep correcting the process will, at best, respond to direct observed failures without ever settling on a design that we should actually believe in"; 00:35: "this is a program ... orchestrate the research"). Restarting the in-house rounds would be the correction-by-patch that he rejected; dropping the questions would contradict line 12. Line 11 keeps notes 110 and 112 under research: the shape of interface composition is held to the objective standard.

**Governs:** the review series of the process notes (92 to 97, 103, 105, 107 to 109, 111, 113); note 92's programme; notes 110 and 112

## 2026-12-01. Research asks: any place where optimal is unclear, and one unknown per comparison

**Who:** The coordinator as organiser, on Anthony's approval of the audit of the Nov 30 changes (2026-12-01 02:53 UTC: "Go ahead."); carried out by Claude (thread 'Audit today's changes against the understanding')

**What.** In `docs/research-asks.md`, CLAUDE.md rule 11 and `procedure/ask.py`:
- **A1** starts from a place in the project where it is not yet clear what optimal is, whether the choice there is pending or already running (a provisional value, a stopgap, an interim, a heuristic, an unsourced parameter), and takes the one whose answer would most benefit the project. Its exit is "no place where the answer would land", not "no pending decision". The decision record (where it lands, components, options, status quo) is unchanged: it is what makes every answer usable.
- **One unknown per unseparated comparison.** The 2026-11-30 hold of note 105 R4, which stopped any ask with more than one unseparated comparison at A5's exit until note 111 lands, is lifted. `ask.py` takes one unknown for each of A4's unseparated pairs, U1, U2, ... in A4's order, each checked as before (R3, R4, R5 (c), (d)), with its own cells and not-determined row in A6 and its own question in A7. The rest of R4 (generated cells; a quantity or one indicator per unknown) stands. `check_ask.py` already took several unknowns and is unchanged. `procedure/tests/test_ask.py` builds a two-comparison draft through A7, renders it and checks it.

**Why.** Checked against `UNDERSTANDING.md` lines 17 and 20, as the audit approved by Anthony on 2026-12-01 asked. A1's input, "a decision the project must take and cannot take yet", and its exit made an ask a way to get unstuck. Line 20: "The point is 'making things absolutely perfect when it's not clear what perfection looks like yet,' not getting unstuck." The one-unknown hold sent no ask whose decision has two open comparisons, which narrows every ask to its smallest piece. Line 17: "The asks should be the most ambitious ones, not the most optimistic." The hold also waited on note 111, an in-house process note whose review series is not restarted (decision 2026-12-01 "Process notes: open coordination questions go to the outside researchers"), so it would never have lifted. A5's own first bullet, "One unknown per unseparated comparison", is the rule that note 105 R4 kept beside the hold.

**Governs:** docs/research-asks.md A1, A4's banner, A5, A6; CLAUDE.md rule 11; procedure/ask.py

**Licenses:** `procedure/ask.py`, `procedure/tests/test_ask.py`

## 2026-12-01. Durations price a scored item at its budget (interim F1)

> **Superseded** by [decisions.md, "2026-12-01. Durations price budget + 1 again: the interim F1 is withdrawn"](decisions.md#2026-12-01-durations-price-budget--1-again-the-interim-f1-is-withdrawn) (2026-12-01). The text below no longer applies; follow the pointer.

**Who:** Claude (durations builder)

**What.** durations.py prices a test at budget kept commits plus its Done, not budget + 1. Docstring, tests and note 67 §4 cite F1 as placed by the interim item bounds. Restated from the entry it supersedes, and still in force: a practice item's failed Done line is priced at the start and after each accepted commit or undo, never after a refused commit (theory 110 rule 6, cap.done_after_act); and the entry 'Durations price a scored item's repeated wrong commits exactly' stays amended as that entry said, because 110 3b, the rule it waited on, was dropped.

**Why.** The decision 2026-11-30 'Interim item bounds while note 110 is open' runs F1 (theory 110 rule 3): once the accepted commits reach budget, no commit is offered (session.ts). budget + 1 priced a commit the session never offers, which inflated tau and H. This re-lands be151c64, which c204fdac reverted with the S2 decision it cited; the cause is now the interim's F1.

**Supersedes:** `docs/decisions.md#2026-11-30. Durations price budget + 1 kept test commits and no failed Done after a refusal (theory 110 round 4)`

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-12-01. Interim item bounds withdrawn: the status quo runs (note 105 R8)

**Who:** Claude, on reviews 25 and 26 of note 110 (B1), from the texts in force

**What.** The interim item bounds are withdrawn, and the status quo runs again, as the texts in force say (note 105 R8 brief 5: "Meanwhile the status quo runs, dominated or excluded, until note 111 lands a replacement or note 109 settles one"; `docs/research-asks.md` A1: the status quo is "the option that runs now and keeps running if nothing is learned").

`interfaces/src/engine/session.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/src/engine/gates.ts`, `interfaces/src/engine/compile.test.ts`, `interfaces/src/main.tsx`, `game/src/ui/ItemRunner.tsx`, `game/src/content/stub.ts` and `game/src/content/fallback.ts` return to their text before `d882a4af`:
- undo is free and unbounded in every mode;
- the move cap counts kept commits and is checked at submit;
- a lesson's Done can be retried with no act in between;
- the stub and fallback items declare an unbounded budget;
- the compiler publishes no `cap.undo`, `cap.kept_at_commit` or `cap.done_after_act`.

(Since the decision 2026-12-01 "Note 110 adopted: the guide is bounded at commit with no undo; lessons and tests keep the status quo until the undo draft lands", this holds in lessons and tests only, apart from rules 4 and 6, which that entry lands in every mode.)

Each of these status quos fails note 44 item 4 ("cannot support a hard wall-clock guarantee"), and note 110 records them as excluded. Cost: `procedure/durations.py` refuses every compiled item (no undo bound per mode, no test cap enforced at commit, no Done-after-act bound), so no item is priced. That lasts until the undo decision for lessons and tests (`ask.py` draft `undo-lessons-tests`) lands, with its count and F1 there and `cap.undo` for those modes. Note 110's passing alone does not end it: in lessons and tests the count is a component of that draft, and F1 lands with the count, so U0 runs there whole until it lands (note 110 4e, round 15; reviews 27 and 28 B1).

**Why.** Reviews 25 and 26 of note 110 (round 13, both B1) found that no text in force licenses the interim.
- Note 105 R8 brief 5 and research-asks.md A1 keep the excluded status quo running at a stopped draft.
- No adopted text replaces an excluded status quo with an unsourced member (note 105 §3 item 2).
- The route the interim named (note 109 §2 item 5, note 111 case 3) covers neither this draft (stopped at A2's exit) nor any review that will run. The decision 2026-12-01 "Process notes: open coordination questions go to the outside researchers" stops their in-house series and keeps the adopted rules, R8 brief 5 among them, in force.
- The interim's only other authority was a request, which is not a source (CLAUDE.md rule 1; UNDERSTANDING.md §2).

So the interim's undo setting, and its three other settings, which would land only once note 110 passes, are withdrawn. Whether an excluded status quo may be replaced at a draft stopped at A2's exit is a coordination question, recorded by name in `docs/research-candidates.md` entry 11, which sends such questions to the researchers under note 92's programme.

**Governs:** interfaces/src/engine/session.ts; items.json cap; procedure/durations.py

**Supersedes:** `docs/decisions.md#2026-11-30. Interim item bounds while note 110 is open`

**Licenses:** `interfaces/src/engine/session.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/src/engine/gates.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-12-01. Durations price budget + 1 again: the interim F1 is withdrawn

**Who:** Claude (durations builder), on the coordinator's report of 20cab288

**What.** durations.py, its tests and note 67 §4 return to their text before be4ad38b: a scored item is priced at budget + 1 kept commits plus its Done, while theory 110 §4a leaves the cap's form open between F1 (no commit at kept = budget) and F2 (the first commit past budget is kept and ends the item). Still in force from the 2026-11-30 budget + 1 entry: a practice item's failed Done line is priced at the start and after each accepted commit or undo, never after a refused commit (theory 110 rule 6, cap.done_after_act); and the entry 'Durations price a scored item's repeated wrong commits exactly' stays amended as that entry said. While the session publishes no cap (kept_at_commit, undo per mode, done_after_act), durations refuses every compiled item, as expected.

**Why.** The pricing at budget rested on the interim's F1, which the decision '2026-12-01. Interim item bounds withdrawn: the status quo runs (note 105 R8)' withdrew. With 4a open again, budget + 1 is the bound that holds under either F1 or F2.

**Supersedes:** `docs/decisions.md#2026-12-01. Durations price a scored item at its budget (interim F1)`

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-12-01. Durations read cap.kept_at_commit per mode

**Who:** Claude (durations builder), on the coordinator's report of theory 110 round 16

**What.** durations.py reads cap.kept_at_commit as a per-mode map keyed as cap.undo is (lesson, guide, test), and requires its test entry to be true before it prices a scored item. A single flag is refused. Pricing is unchanged: budget + 1 while 110 §4a's form is not in force. Tests and note 67 §4 follow.

**Why.** Theory 110 round 16, a draft round still in review and not adopted, writes cap.kept_at_commit per mode (its rule 3 and the paragraph after its rules); this entry follows that draft, so a later round that changes the shape reopens it. The single-True check would refuse every item, even once every mode holds the bound. Only the test's bound enters the pricing: a lesson keeps only accepted commits, and the walk follows its script.

**Licenses:** `procedure/durations.py`, `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py`

## 2026-12-01. Note 112 adopted: no range on undo and encoding is sourced

**Who:** Claude (thread: Build the item compiler and gates stages), note 112 after theory reviews 1-12 (round 6 passed: reviews 11 and 12)

**What.** Note 112 is in force as a finding, not a rule. No study varies the withdrawal of a right commit in practice; the sources give only a null average over learners who choose whether to use freedoms next to it, which bounds no state of note 110 4d, so no range on how the practice item's encoding depends on the kept record is declared, and note 110 4e item 2 stays open. A per-state range that keeps a law where the permission lowers encoding (L- or Lc) would separate note 110's lessons-and-tests options, U3 ahead under either reading of the regret (note 112 §5); the practice item sets no lesson verdict, so the switch and the forfeit enter only through encoding or as time. That is what research-candidates and any later search for a source look for (note 112, What would change it).

**Why.** Both readers of round 6 report nothing (reviews 11 and 12; decision 2026-11-30 on two independent reviewers). Note 110 4e item 2 names the declared range it needs as note 112's result, and the result is that none is sourced.

**Governs:** note 110 4e item 2

## 2026-12-01. A unit is kept while everything its computation used is unchanged (note 114)

**Who:** Claude (research, note 114), from Anthony's question of 2026-12-01

**What.** Note 114 R2 replaces note 93 R2. A unit-by-unit stage tool runs each unit through `procedure/resume.py`: `resume.compute(out, f, *args)` runs `f(*args)` in its own Python process, watched from its first instruction, and writes the record with a trace of everything its computation used. That trace holds the AST of each module's top-level code and of each function that ran, every file read, directory listed, path's kind, environment variable and import resolution, the Python version, and the unit's function and arguments. `resume.kept(out, f, *args)` reuses the unit only while every traced item is unchanged. A unit is written untraced, so it recomputes next run, outside the pipeline, when an input moved during the run, when it started a process it cannot watch, or when the tool marks its record a refusal. Note 93 R1 is kept, and `pipeline.py run` now gives stage commands a fresh bytecode cache. Grade 4's `tools/certify.py` and `tools/rank.py` run their families this way.

**Why.** Measured (note 114 §1): of 432 certificates recomputed across four full certify runs on main, 75 changed, and none of 120 rank records did. The DAG thread's fifth run (about 5 h, after 39bff8c9 stopped storing run time) changed nothing. Note 93 R2 recomputed every unit on any byte change to any declared file. Note 114 Theorem 1 shows a deterministic unit whose trace still holds would run the same steps and give the same record. So the new rule is sound, and it recomputes only units whose used code or data changed. A declared core (unsound when the declaration is wrong) and sampled reproduction (misses a change that acts on one family) were rejected. Residuals: note 114 §5.

**Governs:** procedure/resume.py; procedure/pipeline.py run; unit-by-unit stage tools (grade 4 certify, rank)

**Supersedes:** `docs/theory/93-long-stage-runs-resolution.md#4. Rule`

**Licenses:** `procedure/resume.py`, `procedure/pipeline.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Note 110 adopted: the guide is bounded at commit with no undo; lessons and tests keep the status quo until the undo draft lands

*The guide's bound at commit and its no-undo rule are superseded 2026-12-01 by "No limits on tries or undo inside a lesson or walkthrough"; undo is free in every mode. Rules 4 (a whole-number budget) and 6 (Done after an act) stand.*

**Who:** Claude (thread: Build the item compiler and gates stages), note 110 after theory reviews 1-36 (round 18 passed: reviews 35 and 36)

**What.** Note 110 §5 is in force (rounds 1-18; round 18 passed, reviews 35 and 36). The draft `undo-guide` exits at A4 (the derivation decides), so this entry takes it. What lands:
- **The guide:** no undo (rule 7, U3; `UNDO_CAP.guide = 0`, published as `cap.undo.guide = 0`); the budget counts kept commits and no commit is offered when the count reaches it (rule 3, F1; `KEPT_AT_COMMIT.guide`, published as `cap.kept_at_commit.guide = true`); a done walk offers no commit (rule 5); Done is offered only once the walk is done.
- **Every mode:** the session refuses an item whose budget is not a whole number, and the game's stub and fallback items declare budget 1 (rule 4); in a lesson Done is offered again only after a kept commit or an undo since the last failed submission, and a passing submission ends the item (rule 6; `cap.done_after_act = true`); no act is offered and then declined (rule 1).
- **Lessons and tests:** what the budget counts is a component of the draft `undo-lessons-tests`, stopped at A2's exit, and F1 bounds a run only through a count, so neither lands there (note 110 4e). The status quo runs there, excluded, as note 105 R8 brief 5 says: undo free, the cap on kept commits checked at submission. `cap.undo` and `cap.kept_at_commit` are not published for those modes, so `procedure/durations.py` still refuses every item until that draft lands.

Note 68 §4 item 1's two halves are struck with a pointer to 110 4d. The decisions 2026-11-24 "Skill tests use declarative dragging by default" and 2026-11-26 "The session log marks each act on its actual inputs after a wrong commit in a test" carry a pointer to rule 7. G5 tests that a done walk offers no commit and no undo.

**Why.** Both readers of round 18 report nothing (decision 2026-11-30 on two independent reviewers). Note 110 §3 derives the finite budget, F1 and the submission rules; §4 derives U3 in the guide (draft undo-guide, A4 separated); 4e derives that in lessons and tests the count and F1 wait on undo-lessons-tests, so landing them there now would place a member of the tied class without the draft (note 105 §3 item 2).

**Governs:** interfaces/src/engine/session.ts; items.json cap; game/src/content/stub.ts and fallback.ts; procedure/durations.py

**Licenses:** `interfaces/src/engine/session.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/src/engine/gates.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-12-01. Note 114 round 2: traces beside the record, and the reads round 1 found

**Who:** Claude (research, note 114), on theory reviews 1-2 and pipeline review 28

**What.** Note 114 round 2 amends the rule of "2026-12-01. A unit is kept while everything its computation used is unchanged (note 114)":
- The trace is kept beside the record, at `<dir>/../traces/<dir name>/<name>`, and names the record's hash. A unit recomputed with an unchanged result therefore leaves its record's bytes, and every downstream reader, as they were. Grade 4's certify and rank stages declare their traces as outputs.
- The trace also records:
  - reads made while a module is imported (only the import system's own reads are excluded);
  - every def not nested in a function, including methods of a class under `if`, `try`, `with` or a loop;
  - a never-started function's kind and docstring (full bodies when a module that ran reads code objects);
  - the working directory;
  - every environment variable read;
  - an extension module's content.
- A unit whose process starts another through `fork_exec` (multiprocessing's spawn or forkserver) is written untraced, and pools in a unit default to `fork`.
- Counting as note 114 §1 does: taking 939ff2c6 as the baseline, four comparisons recomputed 432 certificates, of which 75 changed.

**Why.** Round 1 failed. Theory reviews 1 and 2 and pipeline review 28 each reproduced a unit kept with a stale record: a read during import, a method under `if`, a spawn pool, the working directory or a `PIPELINE_` variable, a never-started function's docstring or kind, and an extension module. Each is now in the trace or makes the unit untraced. Review 1 B2 showed that storing the trace in the record recomputes every downstream rank record whenever any certificate recomputes. Note 114 §2's option T′ (the trace beside the record) is sound wherever T is, and recomputes a subset of what T recomputes.

**Governs:** procedure/resume.py; grade 4 certify and rank stages

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`, `content/grade4/procedure/pipeline.json`

## 2026-12-01. G3: an oracle that forwards to another oracle is not a call

**Who:** Claude (thread: Build the item compiler and gates stages), on the grade 4 gates run of 2026-12-01

**What.** G3's static test of the sources ignores a module's oracle defined as forwarding to another oracle on the same state (a line 'oracle: (s) => ….oracle?.(s) ?? []'). The forward is matched by its whole form: nothing before it on the line may name an oracle (tool review 4, G3-1). Every other call of an oracle outside engine/enumerate.ts and engine/gates.ts still fails G3. gates.test.ts plants the forward (passes), a forward with a different argument, a call after a forward on the same line, and a call under another key (all fail).

**Why.** G3 implements 'only search and the gates may call an oracle' (gates.ts, G3; brainstorm 08 §4 G3: no automation). The merged catalog of compiled items (compile.ts mergeCatalogs) defines each unit's oracle as a dispatch to the item's own module; that definition runs only when search or a gate calls the merged oracle, so it is the oracle, not a caller. Measured: G3 failed all 287 grade 4 items on that one line (gates report 2026-12-01), and no play path calls it. What it cannot enforce: a forward is recognised by its text on one line; a forward written another way still fails, which errs toward refusing.

**Governs:** interfaces/src/engine/gates.ts (G3)

**Licenses:** `interfaces/src/engine/gates.ts`, `interfaces/src/engine/gates.test.ts`

## 2026-12-01. Note 114 round 3: start-up environment, loader data reads, traces as provenance

**Who:** Claude (research, note 114), on theory reviews 3-4 and pipeline review 29

**What.** Note 114 round 3 amends the note 114 rule:
- The trace records the start-up environment: the interpreter, and every `PYTHON*`, `LANG`, `LANGUAGE` and `LC_*` variable except the per-unit bytecode cache.
- A read whose immediate caller is importlib is dropped only when it is a module the import system loaded, or compiled bytecode. Data read through a loader (`pkgutil.get_data`) is traced.
- Stats of folders above the checkout are not recorded.
- `verify.py --full` does not compare a pipeline's `traces/` files, which are provenance like the ledger.

**Why.** Round 2 failed:
- Theory review 4 F1 reproduced a unit kept across `PYTHONOPTIMIZE`. Grade 4's `teacher.py` asserts, and its text reads use the locale's encoding.
- Theory reviews 3 B1 and 4 F2 reproduced a unit kept across a change to `pkgutil.get_data` data.
- Pipeline review 29 F4 showed that a clean rebuild cannot reproduce the traces: it runs outside the pipeline, and traces held folders above the checkout. The records stay compared.

**Governs:** procedure/resume.py; procedure/verify.py --full

**Licenses:** `procedure/resume.py`, `procedure/verify.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Grade 4's instances stage stores worked solutions of other instances for the gates

**Who:** Claude (grade 4 thread), on the item compiler thread's report of gates G4 and G16

**What.** A grade 4 stage, instances (tools/instances.py), runs after the record and before interfaces. For each family the record keeps (not refused, not a written anchor) it writes instances/<family>.json: seeds 1-90 (G4's fresh seeds) drawn by the family's own draw seeded 'instance:<family>:<k>' at the grid arguments where the draw has an instance (a proof family's cell representatives), and one instance per parameter the record lists (a cell's recorded instance, or the first instance of the draw's support at the parameter; none, written 'instances: 0', where the draw has none). Each carries every admitted method's worked solution in the bank's format, written by the taught methods (teacher.Trace checks each step by its production) and checked by the family's checker, as tools/build.py and tools/certify.py do. The interfaces stage reads instances/*.json. Seed 0 stays the bank problem. The stage also writes instance_commits.json: each instance's commits ({size, listed} per trace and step, keyed <family>@<seed> and <family>@θ<i> as the item compiler names the instances) by tools/record.py's commits under the record's selected templates, R_T and trays, since the record runs before it; the grade 4 kit reads them beside the record's. For the record to serve every instance, the certify stage records each type's templates that can commit it at every instance of Θ (certificates' templates), and the record makes a template that cannot ineligible (rule 7(d)), counts a family's Θ types in its tray and canvas, and refuses a family whose Θ uses a refused type.

**Why.** docs/tools/item-compiler-and-gates.md §1: G16 and G4's copy test need instances other than the bank problem, and only the subject's trace builder writes worked solutions. Every instance is already in the certified support Θ, and its worked solution is the one certify checks; storing it is a construction by the tools that produce the bank, so nothing is typed.

**Governs:** content/grade4/procedure/pipeline.json (stage instances); content/grade4/procedure/tools/instances.py

**Licenses:** `content/grade4/procedure/pipeline.json`

## 2026-12-01. Compiled items are posed on their family's stored instances

**Who:** Claude (thread: Build the item compiler and gates stages), on the grade 4 gates run of 2026-12-01 and the grade 4 thread's instances stage

**What.** A compiled item is posed on its family's stored instances. The interfaces stage (compile_items.ts) reads `procedure/instances/<family>.json`, the subject's instances stage (decision of the grade 4 thread declaring it). Each seed's and each recorded θ's instance is a problem of its own, with stored, step-checked traces. The stage compiles each one with compileItem, so a refusal is a finding about that instance or the record, and the stage writes nothing. It writes them to `interfaces/src/<subject>/instances.json` (declared as the grade 4 interfaces stage's output, with index_source.ts as its input), and each item record gains `budget_max`, the largest budget over the family's instances.

The module (index_source.ts) compiles an instance when it is first posed, and runs it against the one CATALOG, which dispatches on the state's item. `posedFamily` (compile.ts) gives the item:
- `at(seed)`: seed 0 is the bank problem; seeds past the stored ones wrap round them;
- `atTheta(θ)`: undefined where the draw has no instance at θ;
- `answersOf(seed)`: its recognize steps' responses on that instance's script.

The Session poses the item at its seed (Item.at), with that instance's givens, budget, script and grade. `scriptOf` reads the posed script. G16 replays `atTheta(θ)` whole and skips a θ with no instance. A preview writes an empty instances.json.

**Why.** G4's copy and recognition tests and G16 failed on every compiled item (250 and 287 of 287, gates report 2026-12-01). A compiled item posed one stored problem, so every seed was that problem and no θ could be replayed. docs/tools/item-compiler-and-gates.md §8 records that instances need their own stored, step-checked traces, which only the subject's trace builder writes (note 56 §4: items are compiled from the traces, never written). G4 replays fresh instances (brainstorm 08 §4; P §7.9 item 9), and G16 replays the recorded parameter support (§7.18 rule 12). Each instance's budget is its own methods' length (note 110 3d), so the session runs the posed one. What it cannot enforce: the merged catalog checks that a move kind's static fields agree only across the bank items, not across instances compiled at load; and the game's bundle carries every instance.

**Governs:** interfaces/scripts/compile_items.ts; interfaces/src/engine/compile.ts (posedFamily); Session; G4; G16; items.json budget_max

**Licenses:** `content/grade4/procedure/pipeline.json`, `interfaces/scripts/compile_items.ts`, `interfaces/scripts/index_source.ts`, `interfaces/scripts/preview.ts`, `interfaces/src/engine/compile.ts`, `interfaces/src/engine/session.ts`, `interfaces/src/engine/types.ts`, `interfaces/src/engine/annotate.ts`, `interfaces/src/engine/presentation.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-12-01. Grade 4 stages that call translate.candidates declare bindings.py and construct.py

**Who:** Claude (grade 4 thread), on grade4-tools review 3 F1

**What.** The grade 4 stages types, certify, rank, record and instances declare tools/bindings.py and /procedure/construct.py among their inputs, since translate.candidates calls bindings.py (note 104 §6) and bindings.py imports construct.py.

**Why.** Review 3 F1 measured that a change to bindings.py left those stages current while their outputs changed (543 lines of translation_types.json). A stage's inputs are every file its commands read (note 66).

**Governs:** content/grade4/procedure/pipeline.json

**Licenses:** `content/grade4/procedure/pipeline.json`

## 2026-12-01. Note 114 round 4: site under the watch, own-source data reads, helper hash

**Who:** Claude (research, note 114), on theory review 6

**What.** Note 114 round 4 amends the note 114 rule:
- A unit's interpreter starts without `site` (`-S`) and runs `site.main()` as its first watched step, so the `.pth` files, `sitecustomize`, `usercustomize` and the search path they build are read, run and imported under the watch.
- A read is the import system's own only when its caller and that caller's caller are both importlib. A loader's `get_data` called from anywhere else is a data read, even of a module's own source.
- The trace hashes the helper's whole code by AST, not only its serialisation, so a trace written by another version of `resume.py` is never held.

**Why.** Round 3 failed on theory review 6:
- G1: probe R3-1 kept a unit across a `usercustomize` module appearing in the user site, because `site` ran before the watch started.
- G2: probe R3-2 kept a unit across a change to a module's own source read through `pkgutil.get_data`, because that read's immediate caller was importlib's `get_data`.
- While fixing G1: a trace written by round 3's helper records no `site` reads, yet it was held under round 4's, since only the serialisation code was hashed. When in doubt, recompute.
Each has a test that fails on round 3's helper and passes now.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. A step type's row or board is captioned where an item draws several of one template

**Who:** Claude (thread: Build the item compiler and gates stages), on tool review 4 (C2)

**What.** Where an item draws two or more step types of one template whose drop is among a type's vocabulary or a type's board (grade 4 TRANSLATE.md §1: 'one chip of the type's option vocabulary', 'one detent of the type's board'), each row or board is captioned with the subject's words for its step type, TemplateKit.typeName(rule), published in items.json's instrument as names. The worked direction names the row ('onto "<=" under "<name>"') or board ('on the "<name>" number board'). The interfaces stage refuses an item that needs a caption the kit does not give. The rows and boards stay drawn whole for the item.

**Why.** Review 4 (C2) measured NYSTP-2026-16 drawing eight unlabelled boards and four identical rows of method chips, with the worked direction saying 'onto 2 on the number board'. The record poses one vocabulary row and one board per step type, so a row's place is the step it serves and has to be legible. Showing a row only at its step would say what comes next, which the instrument drawn whole avoids (ItemView). The words are the subject's (the compiler holds none, as with face and goal).

**Governs:** interfaces/src/engine/compile.ts (TemplateKit.typeName, directions); interfaces/scripts/compile_items.ts (instrument.names); interfaces/src/render/ItemView.tsx

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-12-01. Note 114 round 5: no carve-outs; everything outside the repo by content

**Who:** Claude (research, note 114), on theory reviews 7 and 8 and pipeline review 31

**What.** Note 114 round 5 removes the trace's carve-outs instead of adding another:
- Nothing is exempt by location. Every file of code outside the repository that ran, or that the unit's process holds, is kept by content, the standard library and site-packages included. Every file read is hashed wherever it lies. The interpreter's executable and shared libpython are hashed by content in the start-up record.
- A read is left out only when it is the import machinery loading a module: a source loader's `exec_module` calling its `get_code`, which reads that `get_code`'s source (or the bytecode this unit compiled from it) through `get_data`. Every other read, through a loader or not (`get_data`, `get_source`, linecache), is a data read.
- Every resolution of a module name is recorded at importlib's `_find_spec`, whether it comes from an import statement, `importlib.import_module` or `importlib.util.find_spec`. A finder's listing is left out only inside such a recorded resolution.
- Content hashes are reused within one process only while a file's device, inode, size, mtime and ctime are unchanged and its ctime was more than two seconds old when it was hashed.

**Why.** Round 4 failed on theory reviews 7 and 8 and pipeline review 31:
- Review 7 B1, review 8 H2: `sitecustomize.py` in the library directory was treated as standard library, so it was traced by path only.
- Review 8 H1: a loader's `get_source` of a module's own source was dropped by the two-frame importlib test.
- Found while fixing H1: `importlib.import_module` raises no import audit event, so a module it loaded that came to be shadowed was kept.
Four rounds each found a new carve-out hole. Removing the carve-outs closes the class: the trace exempts nothing by location, and the one read it leaves out is defined by what the interpreter does with it. Each finding has a test that fails on round 4's helper and passes now.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Note 114 round 6: module searches recorded at the file system

**Who:** Claude (research, note 114), on theory reviews 9 and 10 and pipeline review 32

**What.** Note 114 round 6 records module searches at the file system instead of at an import entry point:
- `FileFinder.find_spec`, the search of one folder, is wrapped. For the name it searches, it records the kind of every candidate the name could load: the name as a package folder, and the name with each loader suffix. The kind is the one the search saw, or missing when the name is not in its cache. This holds whoever called it: an import statement, `importlib.import_module`, `importlib.util.find_spec`, or a finder called directly.
- `_bootstrap_external._path_stat` is wrapped, so every stat a finder or loader makes is recorded with its kind. The one exception is the unit's own fresh bytecode cache.
- `PathFinder.find_spec` records the lookup and its search path, which `holds` re-resolves. It replaces the `_find_spec` wrapper.
- Every finder's cache is invalidated as the watch starts.
- A FileFinder's cache-filling listing is left out only when made for the wrapped `find_spec`, which records what the search used from it.

**Why.** Round 5 failed on theory reviews 9 and 10 and pipeline review 32. `importlib.util.find_spec` holds its own binding of `_find_spec`, so wrapping that name missed it, and a finder cache filled earlier hid the folder's listing. Patching one more entry point would leave the next binding open, so the record moves to the layer every route reaches.

The alternative was whole listings of searched folders. That is also sound, but a search uses only its candidates' presence, and whole listings would recompute every unit whenever any file appeared in a searched folder. The candidate kinds alone close probe R5-1 even with the lookup records switched off.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Compiled items take an act on every legal binding (note 69 §4)

*Rule 2 below ("The verdict uses the traces") is superseded by "Items are playgrounds, not replays of one stored method" (same day): an act is right when its response is its production's result on its actual inputs. A lesson no longer refuses a wrong act (rule 3).*


**Who:** Claude (item-compiler builder), from tool review 4's F3; coordinator's go-ahead 2026-12-01

**What.** The item compiler follows note 69 §4 rules 1-4 (tool review 4, F3).

- **Acts on every legal binding (rule 1).** A template whose pick binds `ports` takes an act (step type, binding, response) on every legal group of visible carriers. Where the record's law says `pick.order: "ordered"`, the group is a sequence under the subject's published reading (grade 4's (H): tools/translate.py PORTS_LAW, one of tools/bindings.py LAWS; note 104). Otherwise it is a set of distinct carriers that fits a signature. Ports come from productions.py through construct.port_table; each shown value's sorts from SORTS and REFINE. A value may be in two sorts (Book I's points made with facts). interfaces/src/engine/bindings.ts holds the grammar and the readings. interfaces/scripts/check_bindings.ts reproduces bindings.count and bindings.decodes on every stored context; run_gates reports it as gate B.
- **The verdict uses the traces (rule 2).** An act is right exactly when it equals an enabled step of a method still alive.
- **Wrong acts (rule 3).** A wrong act kept in a test sets its product. The product is the carrier `wrong:<k>`, in the chart cell of a step on the same binding, else on its type's product carrier, and later acts may bind it. A lesson refuses the act and counts it at the site its type and binding name. After a wrong commit, an act off a step's own binding is graded by the subject's bounds table (theory/79 §2.2; grade 4's bounds.json). Outside the bounds it is unscored. Where the table does not tabulate the act (a typed input, a field type), it is unscored and logged `ungraded`, as the decision of 2026-11-26 leaves typed inputs to code or a declared field-language bound.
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

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`, `interfaces/src/engine/chart.test.ts`, `interfaces/src/engine/bindings.ts`, `interfaces/src/engine/bindings.test.ts`, `interfaces/src/engine/session.ts`, `interfaces/src/engine/types.ts`, `interfaces/scripts/compile_items.ts`, `interfaces/scripts/index_source.ts`, `interfaces/scripts/run_gates.ts`, `interfaces/scripts/check_bindings.ts`, `content/grade4/procedure/pipeline.json`

## 2026-12-01. Note 114 round 7: lstat and readlink recorded and checked as made

**Who:** Claude (research, note 114), on theory review 11

**What.** Note 114 round 7 compares each file-system read by the call that made it:
- An `os.lstat`, or an `os.stat` with `follow_symlinks=False`, is recorded with the path's own kind (a link included) as `lstats`, and checked by `lstat`.
- An `os.stat` that follows links is recorded and checked by `stat`, as before.
- Each `os.readlink` is recorded with the target it returned as `links`, and checked by `readlink`.
- Note 114 §2 lists the over-recomputation this costs: a link retargeted to an equal file, or a path whose own kind changed. H2 names a link's target as a read.

**Why.** Theory review 11 B1 found that an lstat was recorded with the link's kind and checked with `stat`. A unit that resolves a link (realpath, `Path.resolve()`) therefore recomputed on every run. Comparing lstat with lstat alone would be unsound, because a link retargeted to another existing file keeps its kind. Recording the target as a read closes that. The test fails on round 6's helper and passes now.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. A ports law that states no order is refused at compile (review 5)

**Who:** Claude (item-compiler builder), from tool review 5

**What.** The item compiler refuses a template whose pick binds `ports` when the record's law states no `pick.order`, instead of reading the group as a set of distinct carriers. Each law then has one reading, shared by the compiler, the counts and the renderer (which draws a ports pick as an ordered strip). Also: the strip's hint is shown only for ordered picks and reads "Click what you pick to put it here, in order."; `compile_items.ts`'s refusal summary counts the bank problems the refusals name, not the refusal lines.

**Why.** Tool review 5 (docs/reviews/tools/item-compiler-and-gates-review-5.md), finding I5-1: the compiler read an unordered ports law as a set while ItemView drew the same law as an ordered strip, and Book I's TRANSLATE.md §1 states ordered with repeats, so one law had two readings. Note 104 publishes a reading per law; a law that publishes none has no group the compiler may count (note 69 §4 rule 4) or judge (rule 1), and a default is an invention (CLAUDE.md rule 1). Note 56 §1: a construction refuses inputs it cannot build from. I5-2 and I5-3 are the review's renderer and summary findings.

**Governs:** interfaces stage; item compiler

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`, `interfaces/src/engine/chart.test.ts`, `interfaces/scripts/compile_items.ts`

## 2026-12-01. Note 114 round 8: listings record each entry's own and followed kind

**Who:** Claude (research, note 114), on pipeline review 34 and theory review 14

**What.** Note 114 round 8: a directory listing records, for each entry, its name, its own kind (link, directory, file or other) and its followed kind (directory, file, other, or missing for a broken link). `holds` recomputes the listing the same way. Note 114 §4's watch list now names `os.readlink` with its target, and says that `os.lstat`, and `os.stat` with `follow_symlinks=False`, record the path's own kind.

**Why.** Pipeline review 34 J1 found that a `DirEntry`'s `is_file()`, `is_symlink()` and `is_dir(follow_symlinks=False)` answer from the listing, with no stat the watch sees, while the listing recorded only the name and `is_dir()`. It reproduced two stale reuses. Those three kinds are everything a `DirEntry` can answer, so recording them makes each answer a function of the recorded listing. Theory review 14 E1 found that §4's list omitted the round 7 wrappers. The new test fails on round 7's helper and passes now.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Note 114 round 9: every trace item recorded as the unit read it

**Who:** Claude (research, note 114), on theory review 16 and pipeline review 36

**What.** Note 114 round 9: every item of a trace describes the state the unit read, never a later one. Each item is either taken at the read, or taken after the run and bracketed back to the unit's start by a ctime.
- A listing records each entry's name and its own kind. The folder's ctime brackets both.
- An entry's answers about kinds (`is_symlink`, `is_dir`, `is_file`, `is_junction`, `stat`, with or without following) are recorded when the unit asks them. `os.scandir` yields entries that record an own-kind answer as an `lstat` of the path and a followed one as a `stat`.
- An environment variable is recorded with the value the unit read, at the read.
- The start-up environment is taken as the unit's interpreter starts.
- Every file read has its own ctime bracket, including the files folded into a fully read folder's digest.
- Every link on the way to a traced path is bracketed by its own ctime.

**Why.** Theory review 16 K1 and pipeline review 36 found that a listing hashed after the run recorded the new kind of a listed link's target that changed during the run, a target outside the listed folder. Recording at the read makes it structurally impossible for a record to postdate the computation.

Auditing every item for the same property found four more cases, each reproduced by a test that fails on round 8's helper:
- an environment variable hashed after the unit set it;
- the start-up environment taken after the run;
- a file of a fully read folder written in place during the run;
- a link on the way to a traced file retargeted during the run.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Note 114 round 10: the watch moves to the system-call layer

**Who:** Claude (research, note 114), on theory reviews 17 and 18 and pipeline review 37

**What.** Note 114 round 10 moves the watch below Python, to the system calls.
- Each unit runs under `strace -ff`. The tool's process reads the per-process logs (`resume.syscalls`) after the run. From them it takes:
  - every file opened for reading, hashed by content (the interpreter's libraries, the standard library and the helper included);
  - every listing;
  - the kind each `stat` and `lstat` returned;
  - each `readlink` target;
  - each `access` answer.
- A call the reader does not model makes the unit untraced: an exec, a chdir, a socket, `io_uring`, or a read of a pipe, socket or terminal. A missing tracer does too.
- The Python level keeps only what no system call shows: code by AST, which opens are module loads, a finder's cache answers, and environment reads. The `stat`, `lstat`, `readlink`, `scandir`, `_path_stat`, `PathFinder` and `fork_exec` wrappers are removed.
- The bracket start, the start-up environment and the helper's hash are taken in the tool's process before the unit's process exists. The tool's process builds and writes the record and the trace.

**Why.** Round 9 failed on three findings:
- Pipeline review 37 L1: `glob` holds `os.lstat` and `os.scandir` bound before the watch, and two stale reuses were reproduced. This is the same class as I1: any Python-level wrapper is skipped by a binding taken before it.
- Theory review 18 L1: the bracket started after the interpreter's start-up reads.
- Theory review 17 B1: the helper's hash was taken after the run.

The system-call layer has no binding to skip, and it sees the start-up reads. `strace` is installed here and `ptrace` is allowed. fanotify does not report stats, and a seccomp-notify supervisor would need C. Two new tests fail on round 9's helper and pass now. Overhead on grade 4's `forms_compare` is 8%.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Ordered groups over carriers in two sorts are counted exactly (note 69)

**Who:** Claude (item-compiler builder), from Book I's translate builder's report

**What.** Where a display carrier is in two sorts (Book I), the item compiler counts a ports type's legal ordered groups exactly with `bindings.countFree`, never by enumerating them up to a limit or by an upper bound: the words over the display's carriers that some signature parses, each `*` run no longer than the reading's reach (as `countOrdered` and grade 4's `bindings.count`), counted once each by the subset construction of the signatures' automaton over classes of carriers that fit the same ports. It handles two variadic ports and overlapping signatures. It counts only under a free reading (no cap, no repeater limit, every run may repeat: "H*", "H_D"); a display with a carrier in two sorts under any other reading is refused at compile. `refused_in_lesson`'s sites use the same exact count in place of `boundGroups`. Gate B (`check_bindings.ts`) reproduces either form a subject's `bindings.annotate` gives: sorts as counts by sort (`countOrdered`) or as the list of each display carrier's sorts (`countFree`), with `bindings.count` taking the same form.

**Why.** Book I's translate builder reported that with its ordered law ("H*", TRANSLATE.md §1) `compile_items euclid-book1 --dry-run` ran two hours without finishing: overlapping sorts sent every count to `countByEnumeration`, up to 200,000 groups per call at every step. Note 69 §4 rule 4 needs m exact (legal groups times responses), and note 56 §1 needs a construction that refuses what it cannot build rather than one that runs unbounded or bounds. Under a free reading, legality depends only on each position's sorts, so the legal groups are a regular language over the carriers and counting its words is exact and polynomial; under caps it depends on carrier identities, where no count is written, so the compiler refuses. Gate B could not reproduce a subject whose `bindings.count` cannot take counts by sort; the list form lets it.

**Governs:** interfaces stage; item compiler; gates stage gate B

**Licenses:** `interfaces/src/engine/bindings.ts`, `interfaces/src/engine/bindings.test.ts`, `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`, `interfaces/scripts/check_bindings.ts`

## 2026-12-01. Note 114 round 11: deny by default under /proc and on write calls

**Who:** Claude (research, note 114), on theory reviews 19 and 20

**What.** Note 114 round 11 makes the trace deny by default what its model does not name.
- **/proc.** Only the unit process's own `maps` and `stat` (a pid the tracer logged) are left out, and `/proc/self/exe` is left out of *links* (the binary is kept by content in `startup`). Any other read under `/proc`, or one that reaches it through a link, makes the unit untraced. `/proc/sys` tunables stay kept by content (H4). An opened file must be the one the tool's process resolves by the same path (the tracer's `-y` name), which also catches `/dev/stdin` and descriptor names.
- **Write calls.** A write call's answer is a read. A failed write call makes the unit untraced. A name the unit made (`mkdir`, `link`, `symlink`, `mknod`, an exclusive create) is recorded as free, and a file opened for writing as writable, under the new trace item *writes*, checked by `resume.writable` at the next run. A call that changes or removes a name is allowed only on a name the unit made in the run.
- **Overhead.** The note's §5 now gives review 19's measurement, about 1% on `forms_compare`, in place of 8%.

**Why.** Round 10 failed on theory reviews 19 (B1, B2) and 20 (M1, M2):
- `/proc/self/` and `/proc/<digits>/` were dropped wholesale, so the environment, any file (through `root` and `cwd`) and other processes' state were read and not kept. Four probes kept stale records.
- Write calls were skipped whatever they returned, so a failed `mkdir` told the unit that a name existed, and the unit was kept after the name was removed.

The coordinator's instruction for round 11 is the default-deny principle throughout: anything not positively modelled leaves the unit untraced. Two new tests reproduce the reviews' probes; both fail on round 10's helper and pass now. Grade 4's `certify` units stay traced: their writes are the pool's semaphores, made and removed by the unit.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Acts accepted and groups counted share the reach (review 7)

**Who:** Claude (item-compiler builder), from tool review 7

**What.** Three fixes from tool review 7 of item-compiler (docs/reviews/tools/item-compiler-and-gates-review-7.md). R7-1: `legalOrdered` takes the display's carriers' sorts and refuses a repeating `*` run longer than the reading's reach, the bound `countOrdered`, `countFree` and grade 4's `bindings.count` put on it, so the session accepts exactly the groups it counts; the compiler's trace-step check and act acceptance and `check_bindings.ts` pass the display. R7-2: a free reading is counted by `countFree` on every display, not only where a carrier is in two sorts. R7-3: a ports type's site count is at least 1, as m is.

**Why.** Note 69 §4 rule 4 makes m the legal groups times the responses, and rule 1 makes the item take an act on every legal group. These are the same set only if acceptance and counting share one reading. Review 7 found that the session accepted more groups than the count in 223 of 428 random star cases (R7-1). The reach is the bound note 104's reading states and that bindings.count applies, and bindings.decodes' docstring states it for a `*` run too. Review 7 also found that countOrdered's Bell-number partitions under H* left 2 Book I problems over 60 s each (R7-2). countFree is exact on single-sort displays and agrees with countOrdered there (bindings.test.ts; the review's 2,216 cases). R7-3 keeps the site count consistent with m's guard.

**Governs:** interfaces stage; item compiler; gates stage gate B

**Licenses:** `interfaces/src/engine/bindings.ts`, `interfaces/src/engine/bindings.test.ts`, `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`, `interfaces/scripts/check_bindings.ts`

## 2026-12-01. Note 114 round 12: every open of a file is a read of it

**Who:** Claude (research, note 114), on theory reviews 21 and 22

**What.** Note 114 round 12 treats every open of a file as a read of it.
- **Opens.** A file opened for writing without truncation is recorded in *files*, hashed and bracketed by ctime, like a read. The exceptions are a file the unit made (an exclusive create) and a write-only open that truncates. A unit that writes such a file moves its ctime and is untraced.
- **Descriptor calls.** The tracer does not show calls on a descriptor (`read`, `pread`, `lseek`, `fstat`, `mmap`). H2 now states why each is safe, by where its descriptor came from. The calls that take a descriptor or memory from another process (`pidfd_open`, `pidfd_getfd`, `process_vm_readv`, `ptrace`) and `open_by_handle_at` are added to the tracer and make the unit untraced.
- **The claim.** §16's "default deny throughout" is narrowed to the calls the tracer shows.
- **Tests.** The toy tools in `test_pipeline.py` log each computed unit from their main loop, outside the unit. An append to a shared log inside the unit is a read of the log's size, so no unit could be kept.

**Why.** Round 11 failed on theory reviews 21 (B1) and 22 (N1). A unit returned `open(f, 'a').tell()`, which is the file's size, read through the descriptor by an `lseek` the tracer does not show. It was kept after the file grew, because the open was recorded only as writable. The coordinator's instruction: record such a file by content and bracket it, or leave the unit untraced; trace the descriptor calls or justify in H2 why each is safe; and narrow §16's claim. One new test reproduces the probe. It fails on round 11's helper and passes now.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Book I's ports pick is ordered, read as TRANSLATE.md §1's every ordered tuple

**Who:** Claude (book1-translate builder, thread: Build teaching interfaces for each skill), on item compiler review 5 (I5-1), at the coordinator's request

**What.** - *Book I's `ports` laws are ordered* (`tools/translate.py` CONVENTIONS laws `option-drop`, `state`, `fact-field`: `pick.order: "ordered"`; `law_grammar` gains `pick.order`). Rule implemented: TRANSLATE.md §1, "Selecting an operand group" (Book I's published instrument convention, §7.18 rule 6): a click appends a carrier "in order, and a carrier may be appended more than once … every ordered tuple of visible carriers of the ports' sorts is a legal binding". The record now says what the convention already said, so the compiler reads the law the renderer draws (item compiler review 5, I5-1; decision 2026-12-01 "A ports law that states no order is refused at compile (review 5)").
- *The published reading* (`tools/translate.py` PORTS_LAW = "H*"; new `tools/bindings.py` LAWS, mixed, decodes). In note 104 §1's terms TRANSLATE.md §1 is no cap on a carrier's uses at single-input ports, no bound on how many carriers repeat, repeats allowed in `*` and bounded runs, and a `*` run reaching the display's carriers of its sort: the tuple grade 4's bindings.py names "H*". `decodes` is rule 7(a) under it, as grade 4's and as `interfaces/src/engine/bindings.ts` legalOrdered.
- *m is the reading's count* (`tools/bindings.py` count, displays, annotate; `tools/translate.py` legal_bindings). Rules implemented: note 69 §4 rule 4 (m counts the legal groups, here TRANSLATE.md §1's every ordered tuple) over the display the compiler lays (note 56 §4: givens, each component some step reads, earlier products; a supposition's scope from its figure and arguments). A group is a word of carriers some signature parses, counted once however many signatures parse it; a `*` run counts every ordered run up to the display's carriers of its sort (the reading's reach), and inputs past a production's `extras` are the step builder's. Book I's sorts overlap, so the count is over the list of every display carrier's sorts, the form `interfaces/src/engine/bindings.ts` countFree takes (decision 2026-12-01 on countFree), and `annotate` gives gate B that list. Measured against the old legal_bindings: it counted a word two signatures parse twice, a `fact*` port as one group (every visible fact at once, the menu search's monotone shortcut, tools/menus.py), cut a triangle production's ports to its facts though the traces bind its vertices, and read facts off the display rather than its carriers. On the rerun no step type's mode or template changed and the same 5 of 158 families stay refused; minimum evidence rose on 45 types and fell on 19 (largest fall 0.913 to 0.889). Because TRANSLATE.md §1 lets a carrier be appended any number of times, it also says what a mixed signature takes (one carrier at both ports), so count and decodes read one (`fig.area_split`, a cite type, the only one); gate B, whose session code states no reading there, leaves them out. Checked by `tools/test_bindings.py` against an enumeration of every word on the traces' small displays.
- *Residual* (W9). The compiler lays a read component of a product as `String(value)[k]`, where Book I's walk reads `facts_of(value)[k]` (34 reads in 19 problems): the compiler's display differs from this count there until the kit or compiler names a subject's components (reported to its builder). `check_bindings.ts` cannot yet serialize Book I's refinements (a frozenset in its port table); with that one change it agrees on 57 contexts and 643 groups. The size bound of a `*` run is note 104's open question for every subject.

**Why.** The compiler now refuses a ports law that states no order, and before that it read Book I's laws as sets, against Book I's own published convention: 4 Book I problems whose steps bind one point twice were refused. Stating the order and its reading in the record makes the compiled pick follow the convention the player is shown.

**Governs:** content/euclid-book1/procedure/tools/translate.py CONVENTIONS laws, PORTS_LAW; content/euclid-book1/procedure/tools/bindings.py

## 2026-12-01. Note 114 round 13: descriptor calls under default deny

**Who:** Claude (research, note 114), on theory reviews 23 and 24 and pipeline review 41

**What.** Note 114 round 13 puts the calls on descriptors under the same default deny as the other calls.
- **Descriptor calls.** The tracer shows every call on a descriptor (`%desc`), and network and System V IPC calls. A call is allowed only where its answer is one the trace holds or the unit's own processes made (`resume.DESC_CALLS`). The allowed calls are reads, `lseek`, `fstat` and `mmap` on files the trace holds by content; writes; `dup` and `close`; `fcntl`'s descriptor-flag commands; `ioctl` `TCGETS` and `FIOCLEX`; and `poll` and `epoll` on pipes the unit made. Any other call, including locks, `fstatfs`, extended attributes and other `ioctl`s, makes the unit untraced. So does any call on a descriptor no traced call made.
- **Brackets.** Every file the unit opens is in *files*, truncated ones included. Every file it made is bracketed by ctime. H5 states the one case that cannot be checked: a file the unit made and removed during the run. Grade 4's pool semaphores are such files.
- **Inheritance.** `compute` gives the unit `/dev/null` as its input and two pipes of its own as output and error, copied to the tool's as they come. The unit inherits nothing it can read.
- **Strings.** The tracer cuts strings at 4096 bytes, a path's limit. A call whose path was cut is untraced.

**Why.** Round 12 failed on theory reviews 23 (B1) and 24 (P1, P2) and pipeline review 41 (O1):
- A lock test, `fstatvfs`, extended attributes and `ioctl` flags were answered through the descriptor of a file the trace held by content. Their answers are not content, and they were neither recorded nor untraced.
- A truncating write open and an exclusive create were left out of every bracket.

The coordinator's instruction is to close both by the same default-deny rule, applied to descriptor calls, and not with new residuals. The one exception is H5. A file the unit made and removed has no ctime left to check, and no check after the run can tell another writer from the unit, so a hypothesis is the only option short of leaving every pool-using unit untraced.

Three tests reproduce the probes. They fail on round 12's helper and pass now. The cost is about 20 to 25% on `forms_compare`, because every read and write of the pool's pipes is now traced.

**Governs:** procedure/resume.py

**Licenses:** `procedure/resume.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Vitest suites turn the worker's event loop after every test

**Who:** Claude (thread "Stop push gate timing out on game tests"), on the item-compiler thread's report of refused pushes

**What.** The interfaces and game Vitest suites share one setup file, `interfaces/src/yield-between-tests.ts` (`test.setupFiles` in each package's `vite.config.ts`). After every test it waits one turn of the worker's event loop (`setImmediate`, the check phase, which comes after the poll phase that reads Vitest's RPC replies), so the worker reads the main process's reply to its progress report between tests. A single test that holds the worker for Vitest's 60 s RPC timeout by itself is failed by name, with the instruction to split it, since it has broken the worker's RPC whatever its own result.

No test, limit or suite the push gate runs is removed, shortened or skipped, and the gate itself (`procedure/hooks/git_gate.py`) is unchanged.

**Why.** Measured first (W1), at 7207860b. The item-compiler thread's last five pushes were refused four times by the push gate with Vitest's unhandled "[vitest-worker]: Timeout calling "onTaskUpdate"", never a failing test. Cause, read from Vitest 3.2.7 and reproduced: the worker sends a test's progress over birpc with a 60 s timeout (`DEFAULT_TIMEOUT`), and the reply is read only when its event loop turns; the runner moves from test to test on promise continuations alone, so a file of synchronous tests never turns it, and once the reply has waited 60 s the timer fires first. A scratch file of three synchronous 25 s tests, run alone, reproduces the error with all three passing (75 s, 1 error); with the setup file it passes with no error. `game/src/core/forecast.test.ts` holds three such tests (12–13 s each alone, 17–29 s under the gate's parallel suites), so on a loaded machine the file holds the loop past 60 s. On this machine the gate's suites passed both before (552 s) and after (583 s) the change, so the gate failure depends on load; the mechanism does not.

The setup file turns the event loop where Vitest does not, which is the step that let the failure through (W5), instead of lengthening limits or running suites one at a time (which would only make the window rarer and the gate slower). W2: the turn between tests is a construction (the reply cannot go unread across a test boundary); the per-test refusal names the one case it cannot construct away. Residual (W9): a single test that holds the worker 60 s still also raises the RPC error beside its named failure; a third Vitest package, or a config that drops `setupFiles`, has no turn, and nothing refuses that; a gate refusal recorded against code before this change stays recorded against that code (`git_gate.py` remembers failed keys), which a new commit clears. Also measured: the gate's suites took 552–583 s here, not the 30 s recorded in "The push gate runs the test suites; there is no CI"; that is not changed here.

**Governs:** interfaces/src/yield-between-tests.ts; interfaces/vite.config.ts; game/vite.config.ts

## 2026-12-01. Component reads follow check.py; gate B reads Book I (note 56 §3)

**Who:** Claude (item-compiler builder), from Book I's translate builder's report

**What.** The item compiler reads a component input `…#k` with one function, `componentOf`, which reads it the way procedure/check.py does: an element of a list, or the k-th fact of a construction's result (an object carrying `facts`), and nothing for any other value. It no longer reads the k-th character of a number or a string, at any of the five places it read a component. Gate B's check_bindings.ts serializes frozenset refinements (default=sorted, as compile_items does). It passes the display to a subject's `bindings.decodes` when that function takes `display=`, so the reach bound is reproduced. compile_items' refusal summary reads a problem id that is followed by `/` or a space.

**Why.** Book I's translate builder reported that compile.ts read a product's component as String(value)[k]. That gives Book I's 34 `step:sN#k` reads in 19 problems the wrong value and sort on the display. procedure/check.py is the reader every stored trace passes, and it defines `#k` as a list element or a fact of a result carrying facts, with no character reading (§7.16 rule 9: reading a cell on display). On grade 4, all 3,803 `#k` reads are of lists, so nothing there changes. Gate B could not run on Book I: the port table's frozensets could not be serialized, and Book I's decodes needs the display for the reach that legalOrdered applies (decision "Acts accepted and groups counted share the reach (review 7)"). With both fixes, Book I agrees on 57 contexts and 643 groups, and grade 4 still agrees on 5,329 and 15,152. The summary missed Book I's "problem/method step" refusal form (I5-3 follow-up).

**Governs:** interfaces stage; item compiler; gates stage gate B

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`, `interfaces/scripts/check_bindings.ts`, `interfaces/scripts/compile_items.ts`

## 2026-12-01. No byte-for-byte checks

**Who:** Claude, on the merits (note 115 §2); the waste was pointed out by Anthony on 2026-12-01, and the decision rests on the argument below, not on who pointed it out

**What.** No check in this repository compares bytes for identity.

This covers any check whose verdict is "these bytes equal those bytes", directly or through a digest of the bytes:
- a file's or an output's content hash stored and compared later (the ledger's input and output hashes, a unit trace's file hashes, the kernel blessing's file hashes, a review or tool review bound to hashes, a frozen ask's render hash, the status block's hash);
- a rebuild compared byte for byte with what is stored (`verify.py --full`, `pipeline.py` reproduce);
- tests that assert two files or records are byte-identical.

Whether something is stale, and whether a stored result may be reused, is decided by what affects results, not by byte identity. What replaces each check is worked out per check (note 115), and each check is removed or replaced by the workflow-correction procedure. Until a check is replaced, it stays only as far as removing it would leave a stage with no rule at all. No new byte-for-byte check is added from today.

A digest used as a key for data (for example `certify.py`'s instance digest, which deduplicates instances) is not a check and is not covered.

**Why.** A byte-identity check answers the wrong question. What a check here has to decide is whether something that affects a result changed since the result was made, and byte identity stands in for that badly: it reports a change for a comment, a reformatted JSON file, a fresh clone or a reinstalled library that affects nothing, so it forces recomputation and re-review for nothing (the five-hour recheck of grade 4 rested on it, and note 114 hashed about 107 files for every unit at every check); and where the question is instead "is what is stored exactly what the tool would write", it guards against hand edits that the edit guard and rule 13 already refuse where they are made, so it buys no protection that matters. The information it reaches for is already kept, for free: git records which tracked files changed since any commit, and survives a clone. So staleness and reuse are decided by git's record of what changed and by the form that affects results (a syntax tree, a parsed value), and nothing is hashed to be compared later (note 115 §2). The same standard holds beyond this case: a check whose cost is real and whose verdict decides nothing that matters is waste, and finding and removing such waste is part of the work, without waiting for anyone to point it out.

**Governs:** every check in the repository: procedure/, interfaces/, game/, tests

## 2026-12-01. Unit reuse and stage staleness by git and parsed form (note 115 R3, R4)

**Who:** Claude (note 115), carrying out decision 2026-12-01 "No byte-for-byte checks"

**What.** Note 115 R2, R3 and R4 replace the content hashes of unit traces and stage ledgers. A run records the commit it was made on (PIPELINE_BASE replaces PIPELINE_INPUTS_DIGEST). A repository file is unchanged while git reports no change to it since that commit, or, where git reports one, while what affects results is the same: a module's skeleton and the definitions that ran by syntax tree, a .json file's parsed value (types and key order kept), a stage's .py input by its syntax tree, procedure/resume.py by its syntax tree. A repository file that differed from the commit when it was read is held by its stat, in that checkout only, until a later run anchors it at a commit that holds it. A file outside the repository is held by its size and modification time, a kernel tunable by its answer, an environment variable by its value (a unit that reads a variable whose name marks a secret is not traced). Traces hold no record or helper hash; a stage's outputs are compared with nothing, so "hand-edited" is no longer a state, and one it wrote that is gone leaves it stale. `pipeline.py adopt` is removed with the byte-for-byte rebuild it relied on. The commit gate refuses a commit that touches a gate stage's inputs when the gate has not passed on them; in the commit and push gates an input read before it was committed is judged by its stat in the checkout, which git must report equal to what is committed. Old ledger records read "not run" and old traces are not held: each stage reruns once (docs/workflow-correction.md step 6).

**Why.** A unit's result depends on the code that ran and the data as parsed, not on the bytes of every file it opened. Hashing about 107 files per unit at every check was the cost behind the five-hour recheck, and it recomputed for changes (a comment, a fresh clone) that affect nothing; git already records which files changed, for free, and survives a fresh clone (note 115 §2).

**Governs:** procedure/resume.py, procedure/pipeline.py run and status, procedure/verify.py stage_state and its commit gate

**Licenses:** `procedure/resume.py`, `procedure/verify.py`, `procedure/pipeline.py`, `procedure/hooks/git_gate.py`, `procedure/hooks/protect.py`, `procedure/tests/test_pipeline.py`

## 2026-12-01. Bindings by commit and git, and no rebuild comparisons (note 115 R5, R6)

**Who:** Claude (note 115), carrying out decision 2026-12-01 "No byte-for-byte checks"

**What.** Note 115 R5 and R6. A review and a tool review record the commit they were made at and their files (each with its stat when it differed from that commit); they cover the files while git reports no change since, or the form (syntax tree, parsed value) is the same. A kernel file changed since BASE by what affects results needs its kernel.json blessing changed in the same change, with its decision; a comment-only edit needs none. A reading of an ask's draft records the draft's version (every `set` moves it) and each quoted paragraph as its source reads now; the rendered text given to the reader must name that version and hold those paragraphs. A sent ask stays frozen by git's account of which lines changed since the commit that added it. The push gate's code key is git's own name for the pushed tree without the unread prose. Removed: `verify.py --full` and its clean-export rebuild, the comparison of docs/status.md with a fresh render, a look's warning that an image's bytes are already committed, image digests in preview.json, and tests asserting byte identity (a refused or unchanged write is tested by modification time).

**Why.** Each of these asked whether stored bytes equal other bytes; note 115 §2 shows each question is either answered by git's record and the form that affects results (Q1), or guards against writers the edit guard and rule 13 already bind (Q2).

**Governs:** procedure/verify.py (reviews, tool reviews, kernel), procedure/pipeline.py (review, review-tool, bless, preview), procedure/ask.py readings, procedure/check_ask.py frozen asks, procedure/hooks/git_gate.py

**Licenses:** `procedure/verify.py`, `procedure/pipeline.py`, `procedure/ask.py`, `procedure/check_ask.py`, `procedure/hooks/git_gate.py`, `procedure/tests/test_pipeline.py`, `procedure/tests/test_git_gate.py`, `procedure/tests/test_decide.py`

## 2026-12-01. A group count past the largest double is refused (review 8)

**Who:** Claude (item-compiler builder), from tool review 8

**What.** The item compiler refuses an item when a ports type's count of legal groups on the full display, that count times the type's largest response set (m), or the item's site total is not a finite double. groupsAt also refuses a non-finite count at any state. The display only grows, so the full display's count bounds every state's.

**Why.** Tool review 8's finding R8-1, measured by the review thread: countFree returns Infinity past about 1.8e308, for example one `*` point port on 145 points, and nothing refused it. Infinity then flowed into m (note 69 §4 rule 4), into the lesson cap's sites, and into presentation's 1 - a/m, which silently became 1. Note 56 §1 says a construction refuses what it cannot build rather than write a bad value. The largest Book I count today is 9.6e293, so nothing currently stored is refused.

**Governs:** interfaces stage; item compiler

**Licenses:** `interfaces/src/engine/compile.ts`, `interfaces/src/engine/compile.test.ts`

## 2026-12-01. A blessing records the commit it was made at

> **Superseded** by [2026-12-01. Kernel changes are licensed by their commit, and no record is voided by its format (note 115 R7, R8)](#2026-12-01-kernel-changes-are-licensed-by-their-commit-and-no-record-is-voided-by-its-format-note-115-r7-r8): blessings, and with them the `at` field and the one-second collision it fixed, are removed.

**Who:** Claude (procedure-p / pipeline builder thread), on the push gate refusing every push on main at ce08e103

**What.** pipeline.py bless writes `at`, the HEAD commit id at which the blessing is made, in the file's kernel.json entry beside `because`, `class` and `blessed`. verify's kernel check is unchanged: a kernel file changed since BASE needs its entry to differ from BASE's.

**Why.** Since note 115 R5 a blessing holds no digest, so verify tells a blessed change from an unblessed one only by the entry differing from BASE's. Its only varying field was a UTC time to the second, so a blessing made in the same second as the one BASE holds left the entry identical and the blessed change was reported unblessed. Measured: test_kernel_edit_needs_a_new_decision failed 7 of 15 runs on main, and the push gate refused pushes on it. An entry committed in BASE was made at a commit before BASE, so a blessing made now records a different commit, and the difference no longer depends on timing (12 of 12 runs pass). Nothing is hashed (rule 16).

**Governs:** procedure/pipeline.py bless; procedure/kernel.json entries

**Licenses:** `procedure/pipeline.py`

## 2026-12-01. The fresh-start declaration names a commit, not a digest (note 115 C12)

**Who:** Claude (note 115)

**What.** procedure/dag.py's fresh-start declaration (note 67 C12) names a commit that holds the previous dag.json, and covers that graph while git reports no change to it since that commit by its parsed value (note 115 R2). A graph the ledger's last run recorded but that is no longer stored is read from that run's commit. The certificates pipeline's description stops promising hashes and a byte-for-byte rerun.

**Why.** C12 compared a stored sha256 of the previous graph with the digest the declaration states, which is a byte-identity check (decision 2026-12-01 "No byte-for-byte checks"), and after note 115 R5 it called verify.sha, which no longer exists, so a dag run would have crashed (measured: verify has no sha; procedure/dag.py line 491). What C12 needs is that the declaration covers exactly the previous graph; a commit that holds it, checked by git's record and the parsed value, says that without a digest, and lets a removed graph be read back instead of being reported lost. The first sweep of note 115 §1 missed it.

**Licenses:** `procedure/dag.py`, `procedure/tests/test_dag.py`, `docs/theory/certificates/pipeline.json`

## 2026-12-01. Kernel changes are licensed by their commit, and no record is voided by its format (note 115 R7, R8)

**Who:** Claude (note 115), on the measurement in note 115 §2a

**What.** Kernel files are licensed by the commit that changes them, and no record is voided by its format (note 115 R7, R8).

- `procedure/kernel.json` lists the kernel files and stores nothing about them; `pipeline.py bless` and `classify` are removed. A commit that changes a kernel file by what affects results, or the list itself, adds a decisions.md entry whose **Licenses:** line names the file, or cites in its message, as `Licensed-by: <heading>`, an entry that already named the file before the change (note 87 R3; a subject file may also cite a review or a theory note). The commit-msg hook checks it with HEAD's verifier on what is staged; the push gate checks it over the pushed commits' messages with the remote's.
- A ledger entry or a review recorded before note 115 is read at the commit HEAD's history held at its recorded time, not voided; only a real change (R2) or a commit missing from the clone makes it stale or uncovered. What changed since a review is shown as information for the next review, never as a stamp to renew.
- With these, from theory review 2 of note 115 and tool review 43 of the pipeline: a file outside the repository is held by the distribution that owns it, or the interpreter's build, or else its full stat (installed files carry clamped times, F1); a path flagged assume-unchanged or skip-worktree, or under a clean filter, counts as changed (F2); the edit guard's docstring and note 115 state the shell-write residual (F3); R1 says what the code does (F4).

**Why.** Measured on 2026-12-01 (note 115 §2a). The stamps and the voiding prevented nothing: once note 115 changed the record format, about 40 minutes of stage reruns all produced identical outputs, six review records were re-recorded with nobody reading anything, and grade 4's certify would have cost hours. Stripping the blessing digest took 67 re-stamps with no file changed, plus a two-push transition, and every concurrent kernel change conflicts on `kernel.json`. A licence's substance is the decision entry and the change it covers, and git already holds both: the commit, its diff and its message. A stamp only copies them and then has to be renewed. A record's base is a fact about the past that git can answer (`rev-list --before`), so a format change can't make it false. Caching stays, because rerunning when an input changed is the point. Judgment of a specific text stays (reviews, readings, frozen asks), as information about what has not been read yet.

**Governs:** procedure/kernel.json; the commit-msg and push gates; stage and review records

**Licenses:** `procedure/verify.py`, `procedure/pipeline.py`, `procedure/resume.py`, `procedure/hooks/git_gate.py`, `procedure/hooks/protect.py`, `procedure/decide.py`, `procedure/tests/test_pipeline.py`, `procedure/tests/test_git_gate.py`, `procedure/tests/test_protect.py`, `procedure/kernel.json`

## 2026-12-01: Process has to earn its place

- **Decided by:** Anthony (thread "Strip unjustified bureaucracy from the workflow", 2026-12-01); argued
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
  were answers to reviews or licensing. Anthony: before, "the quality of the output was bad, but there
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

**Who:** Claude (thread "Check the town is fully data-driven"), on Anthony's questions of 2026-12-01 17:43, 17:52 and 17:55 UTC

**What.** A subject's town is the folder `game/content/<subject>/town/`, laid out in `game/TOWN.md`: `layout.json` (where the hall, the wonder and each plot stand, by node id, and the growth scale), `monuments.json`, and per building `buildings/<node id>/building.json` (its own upgrades: id, icon, name, in level order; every building has the same number, ℓ_max, which the coin-schedule stage reads from these files and which the game and the stage refuse to see differ, note 88 §4b), `buildings/<node id>/building.svg` and `buildings/<node id>/<upgrade id>.svg` (each upgrade's art drawn over the building in the building's own frame), and optional `scenery/*.svg` and `monuments/<id>.svg`. Every drawing the town makes is an SVG file; none is in code and none is text inside JSON. What a town leaves out comes from `game/content/town-defaults/`; a building with no art gets a placeholder house tinted by its topic, a node with no place the stopgap spiral (game/README.md choice 1). An art file the town would not draw is refused with its path. The single `game/content/<subject>/town.json` and the shape/hue looks are gone.

**Why.** Anthony asked whether every part of the town is data-driven: the buildings' art, the layout, what buildings stand on, the upgrades and how they change the art. Measured at aa08d222: layout, buildings and upgrade definitions were data, but every drawing was SVG in `game/src/ui/Town.tsx`, a look was only a shape index and a hue, and upgrades never changed a building's art. A first fix moved the art into the single town file as SVG strings; Anthony pointed out (17:52, 17:55) that this was not thought through: every building and every upgrade is meant to have its own art, and a thread should be able to design one building without opening a giant file of art written as text. So the unit of the files is the building: its art and its upgrades' art live in its own folder, named by its DAG node (the tether), as real SVG files; layout and monuments are each one small file because each is changed for its own reason.

**Supersedes:** in 2026-11-30 "The town is a content file per subject, and the coin stages run for every subject with a DAG", the single town file `game/content/<subject>/town.json`.

## 2026-12-01. Lessons are priced at a careful correct run, not the worst case

**Who.** Claude, on the coordinator's request to make grade 4's pacing work (Anthony: process must earn its place).

**What.** `procedure/durations.py` plans a node's lesson and review at the typical run: a careful learner (every feature at its slow cost a+, speed σ+) who takes the shortest correct path, with no refusals and no undo. Lesson τ is the walk, the practice item and two scored items. H adds the walk, and a review is a scored item plus its walk. Note 44's worst-case bounds stay in each item's row, but the game no longer plans by them. A mode whose undo bound the item does not publish is priced with no undo.

**Why.** Priced at note 44's worst case, a one-step grade 4 lesson came to 10.5 minutes and the longest to 755 minutes. 84 of 270 lessons exceeded the game's 15-minute budget, so the planner could plan none of them. At the careful correct run, lessons take 3.3 to 136 minutes, with a median of 4.1.

**Supersedes:** note 44's τ = U as the minutes the game plans by.

## 2026-12-01. No cap on the lessons a player takes

**Who.** Anthony ("a student can take as many lessons as they want"; and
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
long to ever be offered. ~~A failed lesson can be retried at once.~~ A
lesson failed today waits for a later day (amended the same day by "A
lesson ends after three tries at a step and waits for a later day").

**Why.** No source supports a cap. The chain that produced one: the
scheduler research (note 01, `sim/mastery_sim.py`) models a learner with a
daily time budget B, a modelling device for choosing which tasks to do in
a given time. The prototype (2026-11-25) turned the plan's lesson count
into slots the player could not exceed; note 11 (2026-11-24) recorded the
simulator's 15-minute pace as λ₊ = 1 lesson a day; the "more" bubble that
let the player keep going was removed the same day for being a contextual
mechanic (Anthony asked for a plain fast-forward instead, not for a limit),
which left no way to study past the plan; note 47 then sized the menu at
one more than the planned lessons; note 90 made λ₊ a refusal. No message
of Anthony's asks for any of it, and no observed failure motivated it.

**Supersedes:** decision 2026-11-25 "The lesson offer is one more than the
lessons planned" and note 47. Note 75 §6 still scores the planner's
candidate days against the worst pick from its own top ℓ + 1 lessons; that
is the planner's model of the player, not a limit on the player, and is
left as it is. Note 90's λ₊ refusal is removed separately (thread "Fix coin
pacing for short lessons").

## 2026-12-01. No limits on tries or undo inside a lesson or walkthrough

*The scored item's cap on kept commits, kept below, is withdrawn by "Items are playgrounds, not replays of one stored method" (same day): a longer route costs only time.*


*The part on tries is withdrawn the same day by "A lesson ends after three
tries at a step and waits for a later day". The part on undo stands.*

**Who.** Claude, on Anthony's question of where else artificial limits
were put on the player (2026-12-01), and his 2026-11-24 rule that moves
undone are recorded as evidence.

**What.** The session (`interfaces/src/engine/session.ts`) no longer ends
a practice item or a guided walk after the third refused try at a step,
and undo is offered in every mode, the guided walk included. Every refused
try and every undo is still logged. The compiled items publish no bound on
either (`interfaces/scripts/compile_items.ts`), and `procedure/durations.py`
gives an item with no bound no worst-case minutes in that mode (None)
instead of refusing it. Gate G5 no longer requires a walk to refuse undo.
The scored item's cap on kept commits stays: in a test it is the scoring
rule that a wasted commit fails the item, not a limit on practice.

**Why.** Each of these limits had one source: note 44 item 4, which needs
every execution bounded for the day-budget certificate H, the proof that a
day's tasks fit the planned study time. Note 68 derived the three-try
bound from it, and note 110 the guide's lack of undo. Since decision
2026-12-01 "Lessons are priced at a careful correct run" the game plans
by the typical run, and since "No cap on the lessons a player takes" the
planned time limits nothing, so H is read by nothing. The limits cost the
player a failed lesson for a fourth try and a walkthrough they could not
step back in, and bought nothing. None traces to Anthony's words or to an
observed failure.

**Supersedes:** note 68; note 110 rules 3 (in the guide) and 7; decisions
2026-11-26 "A lesson item ends at a declared bound on refused commits",
"A lesson item allows three tries at each commit site", "Durations price
refusals at the sites the session offers", and the guide part of
2026-12-01 "Note 110 adopted".

## 2026-12-01: No lesson cap in the coin reference; λ₊ = 1 withdrawn

**Who.** Anthony ("The student should be allowed to do as many lessons as they want per day", 2026-12-01 18:41 UTC); worked out by Claude (thread "Fix coin pacing for short lessons").

**What.** Note 11's calibration λ₊ = 1 lesson a day and L̄ = 2 are withdrawn: no pace bounds the class. The reference-path run (game/tools/reference_path.ts, note 90 Rule R) no longer refuses a day that builds more than one lesson. Its member follows the game's plan at the budget the game gives it and takes as many lessons as the plan holds; on a day with a lesson open and none planned (every ready lesson longer than the budget) it takes the offer's first lesson. It refuses only a day with a node unbuilt and the offer empty.

**Why.** λ₊ = 1 was measured from the scheduler when a lesson took about 8.5 minutes, so the 15-minute day held one. Lessons are now planned at a careful correct run (grade 4 median about 4 minutes) and the planner fits several. The researched results do not depend on it: notes 12–14 are stated for any pace bounds and any L̄ ≥ 1, note 88's calculation runs on whatever path it is given (§4e varies the lesson rate b), and note 85's κ-based values were already withdrawn by note 88 §5. The one place the value bound was note 90's refusal. What changes in substance: there is no fastest member, so note 88's guarantees cover members at least as rich as the plan-follower; a member who studies beyond the plan can wait for a level or finish buying after completion (note 90 §5; research candidate 14).

**Supersedes.** Note 11 §1.1's λ₊ = 1 and L̄ = 2; note 90 §1's "one lesson at every daily return" and §4's one-lesson refusal; in 2026-11-29 "The reference path is the envelope of the fastest member playing the game's loop (note 90)", the refusal of a return that builds more than one lesson.

## 2026-12-01. A lesson ends after three tries at a step and waits for a later day

*Amended by "Items are playgrounds, not replays of one stored method" (same day): no move is refused, so a try is a wrong submitted end state, and the practice item ends at the third. The wait for a later day stands.*


**Who.** Anthony (2026-12-01: "it actually does make sense to end a
lesson after a certain amount of tries. Forcing the player to wait for
another lesson ... we can copy what Math Academy does ... a bad idea to
give a player infinite retries, allowing them to build up maximum
frustration"). Written down by Claude.

**What.** The session again ends a practice item or guided walk at the
third refused try at one step (`REFUSED_PER_SITE = 2`, note 68 §5), and
the compiled items publish that bound again. A lesson failed today is not
offered again until a later day (`lessonChoices`); every other ready
lesson stays on offer. Undo stays free in every mode.

**Why.** Math Academy, as its own book describes it (*The Math Academy
Way*, Skycak, working draft, the Remediation FAQ and Chapter 21): a failed
lesson is halted and the student moves on to unrelated lessons before
re-attempting it later, because consolidation makes the second attempt
pass about 80% of the time and continued hammering "typically results in
lots of frustration"; if a student fails twice at the same knowledge point
the system assigns remedial reviews on that point's key prerequisites.
The book does not publish how many misses fail a knowledge point; it says
only that a struggling student gets more questions. Note 42 Q3 already
says the same about the stop ("A fail stops the lesson and reschedules
it"), so the wait is research, not only convention. Three tries per step
is note 68's value; nothing published gives Math Academy's number, so it
stays. Not built yet: note 42 Q3's remediation of a prerequisite (Math
Academy's second-failure reviews).

**Supersedes:** the tries part of 2026-12-01 "No limits on tries or undo
inside a lesson or walkthrough", and "A failed lesson can be retried at
once" in "No cap on the lessons a player takes".

## 2026-12-01: The storehouse has no capacity

> **Audit (2026-12-01, thread "Protect answers to the project's questions"):** this removed the answer to a standing question, note 11 Q1 (no artificial waiting and money that matters), without a replacement. Anthony asked at 20:18 why it was removed. The question stays open in [`questions.md`](questions.md) Q-PACING; its replacement is note 117's work.

**Who.** Claude (thread "Fix coin pacing for short lessons"), on the coordinator's relay of the limits audit and Anthony's rule of 2026-12-01 18:41 UTC ("The student should be allowed to do as many lessons as they want per day").

**What.** The town's inspiration store has no capacity: what study credits comes in over the ripening window in full and nothing pauses it (game/src/core/economy.ts ripen). TUNING.storeBuildings is gone. TUNING.startBuildings (1.92) and TUNING.freedShare (0.08) keep their values as their own provisional inputs (game/README.md choice 3); neither is derived from a capacity any more.

**Why.** The capacity 1.92 prices and the freed share 2 − 1.92 were note 13's two-slot construction (decision 2026-11-24 "Finishing a construction frees resources for the next"): with at most L̄ = 2 lessons a session, a store just under two prices plus the freed share funds exactly a second lesson and never a third (zero blocking and zero abundance). With no cap on lessons, a third lesson is not a defect, so abundance has no cost, while any finite capacity blocks a player who studies more than it holds: at 1.92 a player who returns daily could build about two buildings a visit whatever they had studied. Removing it is the only setting that blocks nothing the study funded. Anthony's capped harvest is the other cap, and it stays: inspiration comes only from study, so waiting never brings more than the study funded (decision 2026-11-24 "Income is a capped harvest funded by study"), with or without a store limit. On the stub, the reference member was held by the price at return 1 only because of the capacity; it now builds at returns 0–6.

**Supersedes.** In 2026-11-24 "Finishing a construction frees resources for the next", the storehouse "holds a little less than two buildings' worth" and the freed share's derivation from it; game/README.md choices 3 and 4's capacity and pausing.

## 2026-12-01: The planner's seed counts the town's days

**Who.** Claude (thread "Fix coin pacing for short lessons").

**What.** The game gives the planner its state in the town's own days: time counts from the lattice day the town was founded (`GameState.founded`), with every unit's last practice shifted by the same amount (`game.ts` townState). The rollout seed (daySeed) and the rotation phase (course-schedule.ts phaseOf) therefore read the town's day, not the calendar day. The reference-path run (note 90 Rule R) plays one start (Q = 1).

**Why.** Memory depends only on t − last, so the shift changes no recall and no plan's content; it changes only what the seed and the rotation phase see. Neither has any meaning tied to the date: the seed drives Monte Carlo rollouts, and the rotation only needs a consistent phase. Reading the calendar made two players with identical histories get different plans because they started on different days, and made Rule R's envelope run every start day modulo daySeed's period (100) and every rotation period met. On grade 4 one start takes about six minutes, so the stage would take hours, against decision 2026-12-01 "Process has to earn its place" (no automated run over about 15 minutes). Reading the town's days removes the difference at its source: every start with the same history is the same member, and the envelope over them is that member, exactly.

**Supersedes.** Note 90 §3's Q as the lcm of daySeed's period and the rotation periods.

## 2026-12-01. Lessons and reviews are graded by time against par

**Who.** Anthony (2026-11-24: "tracking wasted or unproductive moves + time spent against mastery"; 2026-12-01: speed against a par summed over the intended solution's steps should map onto analogs of easy, medium and hard ratings, and undo takes no time back). The bands were worked out by Claude.

**What.** In a passed scored item, each skill gets a grade from its own time (note 25 C7a's exclusive time; Anthony 2026-11-24, "we can detect which skill the player is slow on"). Each kept commit owns the wall time since the commit before it was kept: the session's onset to its release, which includes refused tries and undos. The first commit also owns the time spent reading the prompt. An undo takes nothing back: the undone commit keeps its time, while par counts only the commits that stand, so needing an undo shows up as time. A unit's par is the sum over its standing commits of one commit of its step, priced at the fast end and the slow end of the subject's Keystroke-Level Model box (durations.json). The first commit's unit also gets the prompt's lines. `procedure/durations.py` `item_par` writes these into the DAG as `items[id].par` (`commit`, `read`, and the whole item's `fast` and `careful`). Par is the fast end: the steps' own time. A time within the box, up to its slow end, is FSRS's Easy. Up to r² times par, where r = slow end / fast end, it is Good. Past that it is Hard (`game/src/core/pace.ts`; bands revised the same day, see Why). A lesson's passed scored items are summed unit by unit. A failed item has no pace, and its right commits are Good, as is a unit with no commit. Every success the item observes takes its grade in the FSRS-4.5 transition: the stability increment is multiplied by w15 = 0.2272 on Hard and w16 = 2.8755 on Easy (`FSRS_HARD_PENALTY`, `FSRS_EASY_BONUS`). A passed lesson's new unit starts at w1, w2 or w3 (1.40, 3.71 or 13.82 days) for Hard, Good or Easy. Difficulty stays fixed at 5. The planner still simulates every future success as Good.

**Why.** It had been asked for twice and never built. Timing was logged (note 25 C7 wants it read), but `blame.ts` read only correctness, and the memory model took only Good successes. Anthony's spec says that within a small multiple of par, or better, is easy, with medium and hard bands past that. The bands need no new constant.

- **Par.** The Keystroke-Level Model box's fast end (Card, Moran and Newell; Kieras 1993) is each step's own time with one quick mental operator. A drag is M + P + B + P + B ≥ 2.4 s, so Anthony's 0.5 s a step is below what a drag can take, and par comes from the box instead.
- **The small multiple.** It is the box's own spread, r = slow end / fast end: about 1.9 for a drag, more where a prompt is read. Anywhere inside the box the step was executed as a skilled user executes it, with no effort beyond one routine mental step per move. That is the easy recall Anthony describes. The box's slow end is also the careful run the game plans lessons by (decision 2026-12-01 "Lessons are priced at a careful correct run, not the worst case"), so a lesson done at its planned length is Easy at its edge.
- **The next bands.** Past the box the time is extra effort. Note 25 C7a models log time as the response, so the bands are compared on a log scale, and the next band has the same width: up to r² times par is Good (medium). Past that is Hard.
- **First version.** A first version on the same day made Easy only at or under the fast end. That left Easy out of reach for anyone slower than an expert, which is not Anthony's spec, so it was revised.

**Open.** These are recorded in `docs/research-candidates.md` §4. FSRS's weights were fitted where Good is the usual success and Easy is rare. Here a careful player gets Easy, and its 2.9× bonus may grow stability faster than the model predicts. This is the first thing to measure in a playtest. Time is attributed to the unit that commits next. Note 25 C7a's leakage weights (time spent planning another unit) and its speed intercept per player are not modelled. Units inside a compact call share its time, though no item has one. Time away from the screen counts as time. The box's speed σ = [1, 1] is unsourced for children. FSRS's Hard and Easy weights were fitted to self-reported Anki grades, not to timed grades.

**Supersedes.** `game/README.md` choice 7's "Good on every success". Memory model: success transitions now take a grade.

## 2026-12-01: A correction resumes where the attempt went wrong (note 25 C5)

**Who.** Anthony (2026-11-24 23:16: the guide is used "as explanations for the correct solutions of failed problems", focused "specifically on those salient steps"); the rule is decision 2026-11-24 "Rules for composed skill tests (theory/25)", Corrections. Built by Claude (thread "Build missing mastery mechanics").

**What.** "Show me how" after a missed scored item no longer replays the problem from its first step. `interfaces/src/engine/correction.ts` reads the attempt's kept commits (undo withdraws one) and keeps, in the attempt's order, each sound commit that is enabled on the state restored so far and matches a script step not yet matched; an unsound commit and everything that consumes its product are left out. The kept set is an ideal of the attempt compatible with the item's script up to reordering independent moves (C5a). The guide session (`Session`'s `resume`) restores those commits as the starting state (they are the player's own; the guide plays nothing) and directs the remaining script steps in script order. The restoration is checked by running the rest to a passing grade; if a reordering does not survive the moves' labels, the prefix is shortened from its end, and the empty prefix is the whole script. Explanations (C5c): every remaining step whose unit or compact hole the attempt observed wrong is directed; every other step keeps the graph's default marking. Each item has one stored script per seed, so C5b's choice of reference is trivial.

**Why.** The decision adopted C5 as a build rule on 2026-11-24 and it was never built: `Card.tsx` started the guide from step 1 and `annotate.ts` marked steps by the graph only.

**Open.** C5c's optional steps use the default marking, not the closed-form rule D < A + (1 − p)F, which needs declared explanation lengths no content supplies.

## 2026-12-01: Prerequisite remediation is decided by the planner's objective (note 42 Q3)

**Who.** Note 42 Q3 ("Remediate a prerequisite first if its own call-tree evidence makes that intervention preferable to retrying the new unit under the declared scheduling loss"); listed as not built in 2026-12-01 "A lesson ends after three tries at a step". Built by Claude (thread "Build missing mastery mechanics").

**What.** A failed lesson records the earlier units its evidence observed failing (`Event.failed`). Each day, for a ready lesson whose last attempt failed with such units, and while no unit of them has been practised since, the game scores two first days with the planner's own evaluator at today's budget (`planner.ts` `scoreFirstDays`: today's planned actions plus the retry, or plus research on the built nodes that own the failed units). If the remediation scores strictly higher, the lesson is held for the day and that research joins the day's reviews (`DayPlan.remediate`, `remediation` in `game.ts`). Otherwise the lesson is offered as usual.

**Result.** On the planner's model a lesson attempt also practises every earlier unit of its node (`applyDay`; the game's blame does the same), so a retry that fits the day does everything the remediation does and may also teach the new unit. In the stub towns tested (prerequisite stability 0.05 to 30 days, retry 1 to 12 days after the failure) the retry always scores higher, and nothing is held. Math Academy's fixed rule (remedial reviews after a second failure) is not adopted: it is the comparison baseline (decision 2026-11-24 "The scheduler is derived"), and under the declared loss it would cost the player a day's chance at the lesson for no model gain.

**Open.** If a lesson model is adopted in which a failed attempt does not practise its prerequisites, or a retry that does not fit the day is compared, the same code decides with it.

## 2026-12-01: Monuments are bought with coins and their puzzles pay on the hypervolume

**Who.** Claude (thread "Build monument buying and puzzle slot"), at the coordinator's request after an audit found Anthony's 2026-11-26/27 monument and puzzle design unbuilt; Anthony asked for the puzzles themselves to come after the skill graph.

**What.** The game now builds what the governing texts already settle; nothing here is a new rule.

- **The puzzle contract** (`interfaces/src/engine/puzzle.ts`): a puzzle declares its move kinds (from the subject's catalog), givens, a solved test, its metrics (each with the worst value counted and the ideal), the scores of its curated solutions and its ε. A subject's puzzles are `interfaces/src/<subject>/puzzles.ts` (`PUZZLES`). The town's `monuments.json` names each monument's one puzzle by id (note 88 §4c), and the units its moves use, so its opening, are read from the puzzle's own move set (note 76 Prop. 8 condition 1). This closes the gap decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned" left: the set the schedule reads is the set the puzzle plays.
- **The puzzle slot**: the session's new play mode offers the puzzle's moves only, keeps every move and grades none; the game records no memory, inspiration or planner time for it (Prop. 8 condition 2).
- **Score to income** (`game/src/core/puzzles.ts`): the player's non-dominated solutions are kept, their hypervolume in the box from the reference point to the ideal point gives the gap g = 1 − H/H* (note 82 R3), and the bonus is note 85 §1's B_p(g) with B̄_p from the coin schedule and g_best the curated solutions' gap. F = 1 + Σ B_p over the puzzles of the monuments bought (rule B). Anthony's 2026-11-26 message named a convex hull; note 76 Prop. 8 replaced it with the hypervolume, because a hull pays nothing for a non-dominated solution inside it. Anthony accepted the area measure on 2026-12-01 20:02 (entry "Puzzle score shown as a radial chart; the area measure kept").
- **Buying** (`coins.ts`, `src/ui/Monument.tsx`): an open monument is bought once for its Rule M″ price p_j = C_j, which the coin schedule now publishes (`CoinSchedule.monuments`, from the reference run it already priced them on). Buying opens its puzzle. While the schedule prices no monument (no reference path, or a refusal), it is not for sale and the panel says why.
- **Grade 4** has three monuments with placeholder puzzles (`interfaces/src/grade4/puzzles.ts`): a gate item's givens posed as a free workspace with that item's moves, solved by its own grade, scored on moves kept. They are labelled placeholders on screen and in the loader's note, until the real set is chosen (decision 2026-11-30 "A course's puzzles are a maximal feasible set").

**Why.** Decisions 2026-11-26 (second currency, coin levels and puzzle bonuses summed), 2026-11-27 (Rule M″) and 2026-11-30 (monument openings) fixed every rule here; the screen still said "Buying it with coins isn't in this version yet". ε has only the bound 0 < ε ≤ g_best, so it is the puzzle's chosen input, and the question of fixing it by a rule is research candidate 15.

**Supersedes.** The town file's `puzzle: { id, moves }` (decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned", its "Where they are declared"): a monument names its puzzle by id and the puzzle module declares the moves.

## 2026-12-01: A player who holds a skill skips to the items that count; placement is dominated on grade 4

**Who.** Anthony (2026-11-24 23:18: a player who already has a skill "can quickly go through the instructions by actually just solving it very quickly ... making sure the player isn't stuck on revisions for stuff that they've clearly already mastered"); note 25 C6c and note 43 Q3. Worked out and built by Claude (thread "Build missing mastery mechanics").

**What.** During a lesson's worked example and its practice item the card offers "Skip to the ones that count", which goes straight to the scored items (`Card.tsx`). This is note 25 C6c's "advance the gate" action. The release rule is unchanged: note 42's certificate bounds both conditional errors by 0.028 "uniformly over the ranges, the initial prerequisite states and all allowed teaching outcomes", so the votes certify the same with the teaching skipped. A skip that fails is a failed lesson (no inspiration, back on a later day). A fast pass is graded by its pace (decision 2026-12-01 on speed grading), so the new unit starts at Easy's first stability and its reviews come later, which is the part of Anthony's request about revisions.

The guide's delay stays 0 (decision 2026-11-26), and walkthrough timing is still not read. The commit-before-reveal race of C6a needs a delay on every instructional step, so every novice waits. Turning a fast walkthrough into a decision then needs either a prior on how many players already hold a new unit, which nothing declares, or a conditional error bound. The walkthrough supplies one vote, because repeated commits of one unit in an item are not extra votes (note 42), and one vote at the declared g ≤ 0.10 is worse than the lesson's 0.028. The skip button needs neither: the player has the private information and the gate still certifies.

**Placement (note 43 Q3) is not built, because on grade 4 it costs more than teaching.** The grade 4 DAG has 283 nodes of depth at most 3. Its width is 186, so the minimum chain cover has 186 chains, none longer than 2, and Q = Σ⌈log₂(s_j + 1)⌉ = 283 queries: the chain search probes every node. A placement error per node equal to the lesson's (δ = 0.028), with a whole gate item as the block at note 42's declared channel (q⁻ = g = 0.10, q⁺ = 1 − s = 0.90, h = 0.8), needs m_v = ⌈(2/h²) ln(Q/δ)⌉ = 29 items per query by note 43's rule, or 15 by the exact binomial majority. That is 4,245 to 8,207 whole items, against at most 4 whole items plus the worked example per lesson (about 1,132 for the course) even for a player who knows everything. Placement per node at the lesson's own error, without the familywise budget, is the lesson's two or three scored items, and that is exactly the skip above. Placement becomes worth building for a subject whose DAG has long chains, where binary search labels many nodes per query. *(2026-12-01: Anthony put placement out of scope for this version; it is on [the long-term wish list](wish-list.md).)*

## 2026-12-01: The LP rounding candidate is in the game's planner

**Who.** Decision 2026-11-24 "The scheduler is derived" ("LP rounding (08) stays in as one of its candidate plans"); the game's port had left it out for lack of an LP solver. Built by Claude (thread "Build missing mastery mechanics").

**What.** `planDay` scores an eighth candidate, `lp`, the simulator's `policy_lp`. It is theory/08's band-limited LP over the learned nodes' review rates, randomized pairwise rounding at constant cost with the fair coin, then lessons by the Math Academy-style rule. The LP is solved exactly by a bounded-variable simplex (`game/src/core/lp.ts`). Each unit's term Σ_h c_{u,h} min(1, hY_u) is concave and piecewise linear, so it is carried by one bounded variable per piece under one row. That gives the simulator's optimum (tested against its own formulation) with one row per unit, and solves a grade 4 state with every unit learned in about 60 ms. LP_GROUPS and LP_TOLERANCE are sourced from the simulator.

**Measured.** Grade 4 is in the regime where candidates are used as they are, at every budget from 15 to 60 minutes (`courseSchedule` is "outside"). The simulator, 120 days and 6 learners, rollout planner with and without the LP candidate, average daily score: toy graph default 19.68 ± 0.07 vs 19.30 ± 0.06, slow 18.98 vs 18.06, weak implicit 18.58 vs 17.91. On the 200-topic graph: default 65.6 ± 0.9 vs 67.2 ± 1.1, slow 54.6 ± 0.9 vs 55.7 ± 0.8. It is better on the toy graph and within noise on the large one, so the 2026-11-24 decision stands.

## 2026-12-01: Collapse/expand and the multi-skill review pool are not separate mechanisms

**Who.** Claude (thread "Build missing mastery mechanics"), checking two items an audit listed as never built.

**What and why.** *Note 25 C2 (choosing compact or expanded form per item).* The choice exists only where a commit has compact holes. No compiled item has one: `interfaces/src/engine/compile.ts` emits no `holes`, and no kit declares them. With nothing to collapse, there is no form to choose, and the expanded form is the only one. C2 applies when a kit first declares a compact call.

*Problems with extra prerequisites join a skill's review pool once those are learned (Anthony 2026-11-24 19:55).* Under procedure P a problem that needs more units than a node is a gate problem of a node that contains it (edges are containment, decision 2026-11-25). That node can be built, and reviewed, only once its prerequisites are learned. Its review practises every unit it contains (`applyDay`, `practise`), and the planner covers due units by whichever learned node reviews them per minute best (`maReviews`). So the multi-skill problem enters the skill's review once its prerequisites are met, through the containing node. A node's own review item is posed on a fresh stored instance each time (`Item.at`).

## 2026-12-01: Per-unit outcomes are note 25 C7b's update on items without compact holes

*The wrong-commit and wasted-move rules here are reversed by "Items are playgrounds, not replays of one stored method" (same day), rule 5: blame follows the end state, and an abandoned or undone wrong act docks nothing.*


**Who.** Claude (thread "Build missing mastery mechanics"), on the audit item "note 25's joint per-skill update replacing the blame.ts stand-in" and decision 2026-11-24 "Rules for composed skill tests (theory/25)" ("joint (not independent) per-unit updates").

**What.** C7b: "An exact observed retrieval is a point mass"; joint, correlated beliefs arise only from an ambiguous compact failure. In every compiled item each commit has one owning unit and no compact holes (`compile.ts` emits none). So the joint posterior of a scored attempt is the point mass on its commits' observed outcomes, which is what `blame.ts` computes. One rule did not follow C7b: "failure on the node's own unit if no unit took the blame". It now follows the record. A failed attempt with no wrong commit either stopped early or wasted a move. Each remaining script step that was open where it stopped (enabled and sound at the restored state of its correction, note 25 C5) was an opportunity the player did not take, and C6a and C6c score a failure to respond as a failure (note 43: "Timeouts count as failures"). A kept right commit the script does not use was a wasted move. Those units fail (`leftUndone`). The node's own unit fails only when neither names a unit. Pace grades on passed items are unchanged.

**Open.** A kit that declares compact holes needs the joint belief carried through the scheduler. Advancing independent per-unit states from soft outcomes is exactly what C7b forbids. Its other departures (a lesson's items merged into one update, a second practice on the same day dropped) are research candidate 4.

## 2026-12-01: Puzzle score shown as a radial chart; the area measure kept

**Who.** Anthony, 2026-12-01 20:02 UTC (project chat), on the area-versus-convex-hull question; recorded by Claude (thread "Build monument buying and puzzle slot").

**What.** A puzzle's income keeps note 76 Prop. 8's measure, the hypervolume (area, in two metrics) of the region the player's solutions dominate, in place of the convex hull Anthony first named (verbatim 915). The puzzle panel shows it as a radial chart: one axis per metric, each solution's scaled scores as a polygon. The bonus is computed from the dominated region, not from the polygons' drawn area, because a polygon's area depends on the order of the axes.

**Why.** Anthony: "I'm actually perfectly fine with that. That's intuitive and fairly easily viewable, and you can indicate that pretty easily to the player." Note 76 Prop. 8: the hull pays nothing for a non-dominated solution inside it; the dominated region is strictly monotone.

**Governs:** game/src/core/puzzles.ts; game/src/ui/Monument.tsx

## 2026-12-01: Items are playgrounds, not replays of one stored method

**Who.** Anthony, 2026-12-01 20:13 UTC (project chat): "It was never supposed to be the case that every lesson or skill only has one solution. In the sense that you have to replay exactly a particular set of steps, and if you don't replay those steps, it's wrong. ... you want a general playground, which is restricted in such a way that you're pushed to do the right thing. You're not supposed to have a bunch of guardrails there. ... the students should 100% be able to shoot themselves in the foot, which is why we have an undo button ... The student should not be docked for making a wrong step." His words on the subject, all of them, are now in [`docs/vision/interfaces-in-anthonys-words.md`](vision/interfaces-in-anthonys-words.md), which governs every interface, item, lesson, test, guide and puzzle. Origins traced and the reversal worked out by Claude (thread "Rebuild lessons as free drag playgrounds").

**What.** The game's items, in every mode, and its puzzles are built from one library of skill components (one per unit, decision 2026-11-24 "Interfaces never perform a step that is a skill"). An item offers components and givens and states a goal; the player may apply any offered component to any legal group of visible carriers with any response.

1. **Every act is kept, in every mode.** No mode refuses a move for being wrong. Undo is free.
2. **An act is right when its response is its production's result on the act's actual inputs** (the subject's `productions.py` `run`, or `check` for a decision, run in the game), not when it matches a stored step. Outside the production's bounds it is unscored.
3. **An attempt is judged by its end state.** It passes when the goal holds the problem's answer and that answer's derivation (the acts its value was made by, back to the givens) is all right acts. Any valid derivation passes, stored or not. Acts off the derivation (dead ends, abandoned work) are not judged. There is no cap on kept moves; a longer route costs only time.
4. **Wrong moves are never counted one by one.** Their cost is time, which grades the attempt against par (decision 2026-12-01 "Lessons and reviews are graded by time against par"): all time spent in a unit's component is that unit's time, kept or undone, right or wrong.
5. **Blame follows the end state.** A passed attempt credits each unit with a right act on the answer's derivation, graded by its time. A failed attempt fails each unit whose wrong act stands in the work toward the goal, and each unit every valid derivation needs that the player never applied rightly. A wrong act the player abandoned or undid docks nothing. Right acts elsewhere are observed as successes (note 25 C7b's point mass).
6. **A try is a submitted end state.** A lesson's practice item ends, failed, at the third wrong submission (not the third wrong move), and the lesson waits for a later day, as decision 2026-12-01 "A lesson ends after three tries at a step and waits for a later day" asked; its per-step count is withdrawn because steps are no longer refused.
7. **The stored worked solution is the intended solution**, one among those an item accepts: the guide the player walks ("Show me how", the first explanation, the correction after a failure), the check that the item is solvable, and the par. It is not the item's definition, and an unstored valid method is accepted, never refused.
8. **The guess rate (G14) is the chance that random play reaches a passing end state**, which under rule 3 needs a valid derivation, so it is bounded by the sum over valid derivations of each one's product of a/m; the shortest derivation dominates.
9. **Containment (P §7.13) is read over every valid derivation the item's components admit**, not over the stored traces alone, since those are the routes the item now accepts.

**Where the replay philosophy came from.** Not from Anthony; each piece was Claude's:

- *Lessons refuse a wrong move.* Brainstorm 07 §1 item 5 and §5's table (2026-11-24, Claude's design), carried into decision 2026-11-24 "Interfaces never perform a step that is a skill" as "Consequences (Claude)": "differing only in feedback after a move". Anthony's rule there was only that no skill step is automated.
- *The interface is the trace.* P §7.16 rules 4, 5 and 11 (2026-11-25, decision "The worked solution comes first"). Anthony's complaint was that the guide read "Write 66." and "does not reflect the reasoning required to solve the problem": a complaint about the guide. The fix made the stored trace also the definition of the item: "every trace step is one player commit" (rule 4), "the interface's admitted routes, replayed, must be the trace's steps" (rule 5), and a route matching no stored trace "fails until its method's trace is written ... or the interface refuses it" (rule 11).
- *An act is right only if it is a stored step.* Note 56 §4 and `compile.ts` ("each trace step is one commit ... with the step's result as the only accepted response"), and note 69 §4 rule 2 as adopted on 2026-12-01 ("An act is right exactly when it equals an enabled step of a method still alive").
- *Wrong moves docked.* Notes 68 and 110 (a bound on refused commits per site), the scored item's cap on kept commits ("a wasted commit fails the item"), and `blame.ts` (a failed attempt fails every unit with a wrong commit, undone or not; a kept right commit the script does not use "was a wasted move" and fails).

Measured on 2026-12-01 (note 116 B1): 322 of grade 4's 389 compiled items have exactly one stored method, so most items accepted exactly one sequence; and no component could run a skill on numbers a puzzle or the player chooses.

**Why the reversal is right on the project's own terms.** Containment edges are "executed on every admitted route" (P §7.13); a route the item refuses is not thereby not a route of the problem, so refusing unstored methods made the DAG depend on which traces were written. Per-skill evidence is better measured by time in each component (Anthony 2026-11-24 23:21) than by matching a script, which counted a correct alternative as a wrong move. And puzzles need components that run a skill on any values (note 116 B1), which a replay cannot do.

**Supersedes.** P §7.16 rules 4, 5 and 11 as they read before today (amended there); P §7.18 rule 9's measure (amended there); note 69 §4 rule 2 (the verdict uses the traces); brainstorm 07 §1 item 5 and §5's lesson column (refusal); the "Consequences (Claude)" bullet of 2026-11-24 "Interfaces never perform a step that is a skill" as to refusal; the per-step count of 2026-12-01 "A lesson ends after three tries at a step and waits for a later day" (a try is now a submission); the scored item's cap on kept commits kept by 2026-12-01 "No limits on tries or undo inside a lesson or walkthrough"; and the wrong-commit and wasted-move rules of 2026-12-01 "Per-unit outcomes are note 25 C7b's update on items without compact holes". Gate G10 (trace conformance) becomes the solvability check: the stored trace replays as a valid derivation to a passing end state.

**Open.** How a choose or recognize unit is observed when the player's choice shows only in which component they use (research candidate). Per-unit par on a route other than the stored one: today a unit's par counts its acts on the player's own derivation.

## 2026-12-01: Answers to standing questions are protected

**Who.** Anthony, 2026-12-01 20:18 UTC (thread "Protect answers to the project's questions"): "there's a large set of questions that need firm, permanent, absolute solutions that are supposed to guide this project ... things that come from answers to those questions, those cannot be gotten rid of. They can be replaced, but as long as the question is there, the answer to that question can't be removed. And how are you making sure that that's actually respected?" Built by Claude.

**What.** [`docs/questions.md`](questions.md) is the registry of every governing question (Anthony's, the theory notes', the brainstorms'): each with its current answer, where that answer is written, and anchors on the code or content implementing it. It also has the answers removed (with what replaced them) and the questions withdrawn (only by Anthony). CLAUDE.md states the rule in its opening section. `procedure/answers.py`, run as the pre-commit hook (`procedure/githooks/pre-commit`, set by `procedure/env-setup.sh`), refuses a commit where a current answer's anchor no longer resolves, where an answer cites a wholly superseded decision or withdrawn note, or where, against the last commit, a question leaves without Anthony's withdrawal or an anchor leaves an answer with no replacement named. It reads only text and runs in about 0.15 s.

**Why, under "Process has to earn its place".** (1) The failure happened: on 2026-12-01 the storehouse capacity (note 11 Q1's answer; ae1e3b19), the DAG-pricing, forcing and template-selection rules of P §7.9–§7.18 (b8df15b8), and note 44's day-budget guarantee (d4429801) were removed in one afternoon, each with a local reason and none with a check of the question it answered; Anthony found the first. (2) Fixing the cause directly: the cause is that no thread could see what question a mechanism answers, and the registry is that fix. The hook only makes a thread look at the registry at the moment of removal, which a document alone did not (the answers were all written down in notes 13 and 14 and in P). (3) It would have caught it: ae1e3b19 deleted `export const capacity` from economy.ts, an anchor of Q-PACING, so the commit is refused until a replacement is named. The cost per commit is about 0.15 s, plus one table row when an answer really changes. (4) Trial: removed if its first 20 refusals catch no real removal of an answer; count them in this entry.

**Withdrawn hook reinstated in part.** Decision "Process has to earn its place" removed `procedure/githooks` with the gates it held; this restores the directory with this one hook only.

**Audit of 2026-12-01's removals.** In questions.md under "Answers removed", each with its question, what replaced it and a proposed path. Pending, with no answer in force: Q-PACING and Q-PLAYTIME's leftover surplus (note 117). Replaced by a convention, not a derivation: Q-DURATIONS (careful run; whether a day's plan fits has no answer), Q-DAGCHOICE (least realization), Q-FORCING and Q-ROUTES (bounded search), Q-TEMPLATE (least guessable, then fewest carriers). Replaced and approved by Anthony: Q-LESSONS-PER-DAY, Q-TRIES, Q-UNDO, Q-PLAYGROUND, Q-THETA, Q-ASKS. Nothing was reverted.

