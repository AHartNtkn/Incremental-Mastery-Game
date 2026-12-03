# Research candidates: where "perfect" is not yet defined

The start of a standing, always-on search ([`UNDERSTANDING.md`](../UNDERSTANDING.md)
§3; CLAUDE.md rule 2). Claude is always searching for "ambitious research
questions whose solutions would reduce ambiguity for any part of the
project. It's not for getting unstuck, its for making things absolutely
perfect when it's not clear what perfection looks like yet" (the project lead,
2026-11-30 22:46 UTC). This list is never finished: a place is added
whenever one is found, and an entry leaves when its answer has landed.
Each entry names a place where the game or the pipeline runs a heuristic,
a convention, an interim or an unsourced parameter, and the mathematical
question whose answer would say what optimal means there.

An entry is a candidate, not an ask. It becomes an ask under CLAUDE.md
rule 11: the heuristic in force is the status quo, and "the rule the model
makes optimal" is the option it is compared with. A candidate Claude's own
derivation settles becomes Claude's research note instead. One whose inputs
have no source waits until they have one.

Candidates 2, 3, 4 and 7 build on the finished mastery, credit-assignment
and scheduling research (`UNDERSTANDING.md` §3: "a result to build on, not
the project's ongoing description"). Each takes those results as given and
asks only about a place where the running game departs from them: a
stand-in (4), a parameter from outside the project (2), a provisional
constant (3), or a computational limit (7). None reopens them.

Ranked by how much ambiguity the answer removes (how many decisions and
how much of the game it fixes) times how tractable it is.

| Rank | Candidate | Heuristic in force | State |
|---|---|---|---|
| 1 | Planning with an unknown daily budget | budget = mean study time of the last 7 days, at least 15 min | to build |
| 2 | Scheduling under a misspecified memory law | FSRS-4.5 default weights, fitted to Anki flashcards | to build |
| 3 | The objective where some lesson does not fit | δ = 1/180, and a Math Academy-style continuation outside the certified regimes | ask written: [note 120](theory/120-planner-discount-horizon-rollouts.md) |
| 4 | Credit assignment from a composite item | the blame rule, a stand-in for note 25 C7's joint update | to build |
| 5 | Undo, retries and the move cap as test design | free undo; a lesson ends at its third wrong answer (Math Academy's window, decision 2026-12-01) | to build |
| 6 | Pacing guarantees that cannot be gamed | frequency metrics of notes 11 to 13 | to build |
| 7 | Error of the planner's computational limits | 7 candidates, 10-day 8-sample rollouts, uncertified leaf grid | horizon and rollouts asked in [note 120](theory/120-planner-discount-horizon-rollouts.md); candidates and leaf grid to build |
| 8 | The price of the hard wall-clock guarantee | every task charged at its worst case U | to build |
| 9 | Coin schedule: the balance objective's tail | rules S, B′, M″; tail open (note 88 §4a) | to build |
| 10 | The grain of a unit | P's atoms from the traces; one new unit per lesson | to build |
| 11 | How the AI work is coordinated | the workflow rules in force (decisions, CLAUDE.md, `workflow-correction.md`) | program open: note 92 |
| 14 | Coin guarantees at every pace | the reference is the member who follows the plan at the game's budget; faster members are outside note 88's guarantees (note 90 §1 as amended) | to build |
| 15 | ε of the puzzle bonus | 0 < ε ≤ g_best, chosen per puzzle | ask written: [note 119](theory/119-puzzle-bonus-epsilon.md) |
| 16 | Coin prices in what has been bought | Rule S (β = 0) | asked: note 124 (122 answered) |
| 16 | κ for exponential topic prices on the study clock | flat price, one lesson's minutes × rate (against design A4) | asked: note 118 §4 |

## 1. Planning with an unknown daily budget

**Where.** `game/README.md` choice 5: "The day's budget is the mean study
time of the last RECENT_DAYS = 7 days with any study, and at least
TUNING.standardDayMin = 15 minutes (prototype-blockers 3)."

**Model.** The game's MDP: capped component FSRS memory (the code's law),
the planner's lesson and review actions, standard durations from
`procedure/durations.py`. The budget B_t of day t is not a constant: it is
revealed by play. Every certificate the planner uses is stated at a fixed
budget (note 49's hold regime, note 75's regime L, B_lesson).

**Question.** For the objective of note 46 (gain, then bias), what is the
optimal policy when the day's budget is unknown when the day is planned,
and B_t ranges over a declared set? Is there a policy whose worst case over
budget sequences in that set loses at most a stated amount of gain against
the policy that knows the sequence (competitive ratio), and how far from
it is the planner fed the 7-day mean?

**Known.** At a known fixed budget: notes 48, 49, 75 give certified rules
per regime. Nothing is known about varying budgets. The regimes are
separated by budget thresholds, so a budget that crosses B_lesson or the
hold budget from day to day switches the planner between regimes.

**Why it matters.** Every review date and lesson count is computed from B.
The 7-day mean is the one input every day's plan depends on, and it has no
derivation. Inputs to source first: the budget set (a sourced range, as
note 46 R3 allows: a minimax over a declared range).

## 2. Scheduling under a misspecified memory law

**Where.** `game/src/core/constants.generated.ts`: "FSRS-4.5 default
weights of the component memory model the scheduler plans over". Note 10's
caveat: "FSRS weights are fitted to Anki flashcards, not math procedures
... Model misspecification is the next thing to test, since it is where
planners usually lose to robust rules."

**Model.** The same MDP, with the true law's parameters θ in a declared set
Θ around the planned-with θ₀. Nothing may be fitted to learners (note 46
R3); a minimax over a declared range is admissible.

**Question.** Over Θ, what is the minimax regret (gain, then bias) of the
planner that plans with θ₀, and of the minimax-regret policy? Does a
policy that plans with some θ* ≠ θ₀ (or with a robust target) lower the
worst-case regret by more than the free guarantee? Which parameters of
FSRS does the decision depend on at all (a sensitivity order)?

**Known.** Note 41: with the true model, the planner is optimal; a
misspecified one can only lose in expectation. Note 10: simulation used the
true model. Nothing bounds the loss.

**Why it matters.** It is the one place where the whole scheduler rests on
numbers from outside the project. Input to source first: Θ.

## 3. The objective where some lesson does not fit

**Where.** `game/README.md` choice 5: below B_lesson the planner "scores
discounted daily integrals with the terminal value from theory/41 §3, and
the discount δ = 1/180 remains provisional there only"; outside the
certified regimes "the multi-node planner uses its Math Academy-style
continuation" with MA_TARGET = 0.9, 0.8, 0.95 and MA_MIN_READINESS = 0.45.

**Question.** In that regime, do gain-optimal policies exist with finite
bias (as note 49 showed from empty above it), and does a Blackwell-optimal
policy exist? On the named instances, what is the gain and bias loss of the
δ = 1/180 planner and of the MA continuation against it?

**Known.** Note 46 settled the objective's form (gain, then bias); notes
48, 49, 75 settled it in the other regimes. Draft `regime-l-terminal-value`
is related.

**Why it matters.** It removes the last provisional constant from the
scheduler, and the four MA constants with it.

## 4. Credit assignment from a composite item

**Where.** `game/README.md` choice 7 (blame): "A stand-in for the joint
per-unit update of theory/25 (an engine question)." Note 25 C7: "Infer the
units jointly from the tree. Depth and compact share alone allow losses
ranging from zero to nearly the planner's entire reward span."

**Model.** Note 25's availability model (one bit per unit per attempt,
P(Z_u = 1 | R) = R_u, verdicts conjunctive), and the game's FSRS update,
which takes one grade per unit.

**Question.** FSRS updates on a grade, not a posterior. Which map from the
observed tree to per-unit updates minimises the planner's loss (gain, then
bias) against the update a full posterior would give? What is the blame
rule's worst-case loss on the named items?

**Why it matters.** Every scored item's outcome reaches the memory through
this rule. It is a stand-in by the README's own words.

**Where the loss can come from today** (checked 2026-12-01). No compiled
item declares compact holes or recognitions (`MoveSpec.holes` and
`recognition` are declared in `interfaces/src/engine/types.ts` and produced
nowhere), so every commit is graded alone and owned by one unit: C7(b)'s
point-mass case, where the blame rule and the posterior agree. A failed
lesson does lapse each learned unit that made a wrong move and credits
those whose moves were right (`blame.ts`, `game.ts` `finishLesson`). The
rule departs from a full posterior only in four places, which bound the
question for now: a lesson's scored items are merged into one grade per
unit, failed if any item failed (`lesson.ts` `mergeOutcomes`; note 01 §2.4
multiplies per-item likelihoods); a unit already practised that day is not
updated again (README choice 13, FSRS-4.5's day lattice), so a later
failure the same day is dropped; a failed item with no wrong commit (early
Done, or the move cap) is put on the node's own unit; and commit times
(C7(a)) are logged but not read. *Since 2026-12-01 time is read per
unit* (decision "Lessons and reviews are graded by time against par"):
each commit's time since the previous one grades its unit Easy, Good or
Hard, with no leakage weights or player speed (C7a). The bands are the
durations box (Easy) and one more box-width on a log scale (Good). The
box's careful end prices every prompt line at the bank's longest line (28
words at 60 wpm), so an item's first skill reaches Hard late. FSRS's w15
and w16 were fitted to self-reported grades, where Easy is rare.

## 5. Undo, retries and the move cap as test design

**Where.** In lessons and tests the status quo runs, excluded: free undo
(U0), the cap checked at submission, Done retried with no act between, and
stubs with no budget (decision 2026-12-01 "Interim item bounds withdrawn:
the status quo runs (note 105 R8)", which withdrew the 2026-11-30 interim
U3; note 110 round 15). It runs until the undo decision for lessons and
tests (draft `undo-lessons-tests`) lands, and `durations.py` refuses every
item until then. Once note 110 passes, the guide takes U3. Note 68: three
tries at each commit site.

**Why it is unranked now** (note 110 4d). The class of encoding laws that
note 110 compares over is note 42 Q2's, and it lets encoding depend on the
first practice record. That record is a change within an item to what is
learned, and the player's undos are part of it. So there are laws on both
sides. Under L+, encoding happens only on a record that holds an undo, so
an accepted-cap undo option holds the node and U3 (no undo) never does.
Under L−, encoding happens only on a record with no undo, so U3 holds it
and that option does not. Each option's largest gain regret is therefore
one node, and the first level ties. The second level compares the regrets
at unequal gain, and the sources give that comparison two readings: R1 (h
enters only at equal gain, so the options tie) and R2 (Blackwell's constant
terms, each h at its own gain). No source chooses between them, so 4d
stops at A2 (draft `undo-lessons-tests`). In a scored item the class
allows no encoding (note 42 Q2 step 1), so there undo acts only through
the verdict and through time.

**Question.** Start from 4d's tie. Is there a criterion that the class
itself determines and that ranks the options? One candidate is the regret
at unequal gain, once a source fixes R1 or R2. Another is the objective the
model has beyond encoding: the information
an item gives the planner about each unit's availability bit (note 25's
expected information, or the planner's value of information) per minute of
standard duration, under a slip and guess model with sourced s and g
(rule 11's e = 1 − s − g). Which undo and retry rules maximise it under the
hard time bound (note 44 item 4)? Does undo lose information about slips?

**Why it matters.** It would turn the excluded status quo (undo in lessons
and tests) and the per-site cap into derived rules, and let `durations.py`
price items again.

## 6. Pacing guarantees that cannot be gamed

**Where.** Note 14, "Still open": "A version of the pacing problem whose
metrics can't be gamed: bounded waits per session instead of frequencies,
and a choice-based definition of 'money that matters' in place of the
arrival-wallet test."

**Question.** Under the harvest, cap and freed-share design, what is the
Pareto frontier between the worst wait per session and the worst idle
money per session, with "money matters" defined by the choices it forces
(the player can afford the offer and not one more, note 47)?

**Known.** Notes 12, 13: the frequency version's obstructions (the 38%
burst bound) and the refund fix.

## 7. Error of the planner's computational limits

**Where.** Choice 5: at most seven candidates, ten-day eight-sample
rollouts; regime L's leaf grid and truncation "are computational limits
with no certified error (note 75 §5)".

**Question.** A bound on the gain and bias loss from each limit at the
operating point, so the limits can be set by the loss they allow.

## 8. The price of the hard wall-clock guarantee

**Where.** Choice 10 and decision "Durations price each mode as the engine
runs it": every task is charged at its worst-case U.

**Question.** With the day replanned as tasks finish, how much gain does
charging U lose against any policy that meets the same guarantee?

## 9. Coin schedule: the balance objective's tail

**Where.** Note 88 §4a: the tail's length if content makes the rules
infeasible is open.

## 10. The grain of a unit

**Where.** P §7.3 and "one new unit per lesson".

**Question.** Under the component memory model, when does merging two
units that always occur together, or splitting one, change the optimal
objective value? A grain that the model makes optimal.

**Tractability.** Low; the decision that the DAG comes from content
analysis stands either way.

## 12. Certifying an item whose play tree or route search is too large to walk

**Where.** Gates G10 and G14 (`interfaces/src/engine/enumerate.ts`,
`presentation.ts` `itemGuessRate`; P §7.18 rule 11, §7.15 item 12). On
grade 4's 287 compiled items (gates run of 2026-12-01), 5 items' guess
rate was not computed within 2,000,000 distinct (state, depth) nodes,
and one item's route search stopped at depth 18 of 47. A probe at
8,000,000 nodes did not finish one of them in 15 minutes. The states are
the order ideals of the steps done, and on these items each method is
one connected poset of 27 to 88 steps, so the count does not factor by
components.

**Question.** For a compiled item (offers bound to the trace steps; a
wrong commit sets nothing and leaves its step offered; acceptance is
monotone in the steps done), give a proved upper bound on the item's
guess rate (accepted over all leaves of the capped play tree) computable
in time polynomial in the number of steps, and a certificate of route
conformance that does not enumerate the order ideals. Rule 11 asks for
"a proved bound, not a cutoff"; what is the tightest bound that is
polynomial?

**Why it is not trivial.** The per-commit bound (the largest a/m at one
commit) does not carry to the whole tree: once a method completes, later
commits keep the leaf accepted, so the accepted leaves of a response
family are not at most a of m.

**Tractability.** Medium; the poset structure and the offer law are
fixed by the compiler, so it is a counting problem on a known class.

**Since F3 (2026-12-01).** A compiled item now takes an act on every
legal binding of its template's pick law, and a wrong act kept in a
test sets its product, which later acts may bind (note 69 §4 rules
1-3). On grade 4's bank the legal groups at one context reach 10^116, so
the offered space cannot be listed at all. The guess rate and the route
search still walk the listed acts (each enabled step's binding with its
listed responses); rule 5 asks for the search over the offered space.
The question now covers that space too: a bound on the guess rate, and
a certificate that no untraced method exists, without listing the
bindings.

## 13. Where a wrong binding is tried

**Where.** The lesson's refusal bound (theory/68 §5, `session.ts`
REFUSED_PER_SITE) and note 69 §4 rule 3. Theory 68 §5 sources its bound
from studies where "a try is one response to one question", and takes
the commit site to be one trace step. Note 69 §4 rule 3 counts a wrong
act's refusal "at the commit site that the act's step type and binding
name". With acts on every legal binding, the two readings part: a
binding that is no trace step's names a site of its own. The compiled
items follow rule 3's text, so a lesson can refuse two tries at every
legal binding. On grade 4 the published bound `cap.refused_in_lesson`
is then 2s + 1 with s up to about 10^116, and the durations stage's
longest lesson grows with it.

**Question.** Which site does a wrong act on a binding that is no
enabled step's count at: its own (type, binding), the enabled step of
its type that it was most likely meant for, or its type as a whole? The
answer is a rule on the session's site function, derived from the
objective of note 46 with the range theory 68 §5 sourced.

**Why it is not trivial.** The per-binding reading keeps the bound
finite but makes it vacuous; the per-type reading lets one confused
binding end the item for a type with several steps; theory 68's sources
speak of questions, and the item never says which step a wrong binding
answers.

**Tractability.** Medium: the range and the objective are stated, the
options are three functions.

## 14. Coin guarantees at every pace

**Where.** Note 90 §1 and §5 as amended 2026-12-01. The student may take
as many lessons a day as they want, so no pace bounds note 11's class and
there is no fastest member. Coins come in over days from the buildings,
so a member who learns faster has fewer coins at each content state. Note
88's guarantees (O1 at each return, no post-content tail) hold only for
members at least as rich as the reference, which is now the member who
follows the plan at the game's budget. A member who studies beyond it can
wait for a level and finish buying after completion. Also: a lesson
longer than the day's budget is taken by the reference member from the
offer when the plan holds none (note 90 §2 as amended), a rule chosen as
the least departure from the plan, not derived from note 46's objective.

**Question.** Is there a coin design in the class 𝒟_K of note 11 (income,
prices and gates fixed functions of the learning history, no clock or
identity) under which rules (a)–(c) of note 88 §4 and O1 hold for every
member who passes every task, at every pace, with sessions δ₋ to δ₊
apart? If coin income per content state must fall with pace in any
design where coins accrue over clock time, what is the least loss, and
which members should the guarantees cover? A yes changes the coin
income rule; a no with the least loss fixes the reference by a
derivation rather than by the plan's budget.

**Known.** Notes 11–14 (pacing results for general pace bounds), 85, 88,
90; candidate 1 (planning with an unknown daily budget) and 3 (where a
lesson does not fit) are adjacent.

## 15. ε of the puzzle bonus

**Ask written:** [note 119](theory/119-puzzle-bonus-epsilon.md).

**Where.** `game/src/core/puzzles.ts` `puzzleBonus`, note 85 §1:
B_p(g) = B̄_p·log((1+ε)/(g+ε))/log((1+ε)/(g_best+ε)) with only the bound
0 < ε ≤ g_best (g_best > 0). Each puzzle carries ε as a chosen input
(`interfaces/src/engine/puzzle.ts`); grade 4's placeholders take the gap
of one move over the best, the finest step their one metric can show.

**Question.** Note 82 R3's premise, "each halving of the gap pays the
same", holds to within the ratio ε/g, and the pay beyond the curated
best, B_p(0)/B̄_p = log((1+ε)/ε)/log((1+ε)/(g_best+ε)), grows without
bound as ε falls. Is there an ε, as a function of the puzzle's metrics
(their resolution: the smallest gap a solution can show) and g_best,
that is optimal for the stated objectives: R3 as far down as solutions
can go, and the pay beyond the curated best bounded so that rules (b)
and (c) of note 88 §4, set at the curated best, still hold for a player
who beats it? Taking ε at the gap's resolution keeps R3 exact on every
step a solution can take; whether that bound on the overshoot is the
one the rules need is the open part. An answer fixes ε by a rule and
removes it from the puzzle's chosen inputs.

**Known.** Notes 76 (Prop. 8, hypervolume), 82 (R3), 85 (§1), 88 (§4,
"the pay beyond the curated best … stays a bounded reward outside the
balance").

## 11. How the AI work is coordinated

**Where.** The workflow rules in force: CLAUDE.md, `docs/workflow-correction.md`
and the decisions that adopted the rules of notes 93 to 97, 103, 105, 107
and 108.

**Why it is here.** "How to coordinate the AI work is itself a research
program for the external researchers. My own patches alone can't settle
it" (`UNDERSTANDING.md` §6, from the project lead 2026-11-30 00:33 to 00:35 UTC).
[Note 92](theory/92-coordination-research-program.md) is the
program's index: its §3 lists the decisions a coordination design rests
on, and each becomes an ask by A1 to A9. The in-house review rounds of the
process notes are not restarted (decision 2026-12-01 "Process notes:
open coordination questions go to the outside researchers").

Questions recorded here by name:
- What runs at a draft stopped at A2's exit whose status quo is excluded
  (A1's "keeps running if nothing is learned" against note 44 item 4).
  Instance: note 110's `undo-lessons-tests`, where U0 runs, excluded,
  and `durations.py` refuses every item until the draft lands (note 110
  4e; decision 2026-12-01 "Interim item bounds withdrawn: the status quo
  runs (note 105 R8)").
