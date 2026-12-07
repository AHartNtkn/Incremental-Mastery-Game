# Procedure P: identifying the skills and building a subject's items

## Philosophy: how skills are found

**What the search must produce.** Every skill a learner must master to reach the subject's goal, each one something a learner can get wrong while doing everything else in the problem right, with nothing left out and nothing taken as already known. A missing skill is never noticed by anyone. It just makes every lesson that needs it fail for a reason no lesson teaches. So completeness matters more than anything else here.

**Find skills by solving problems.** Take a set of problems covering the whole subject and solve each one step by step, as a careful learner would, writing out and checking every step. Use existing problem sets where they exist and cover the subject, and write our own where they're thin or missing. Every step is a candidate skill. A step is its own skill when some problem needs it at a point where the learner has already learned everything else that problem uses. Two steps are one skill only when no problem could ever need one without the other.

**Sources are evidence, nothing more.** An outside problem shows what the subject contains. Its name, chapter, standard, tags and answer format decide nothing, and it is never posed to a player. Neither is any problem we solved to find skills, including ones we wrote ourselves. Most skills have no name and no problem of their own in any source: they are the steps, choices and combinations that named problems silently bundle. So a correct breakdown comes out far finer than any table of contents, and a breakdown about the size of one has missed most of the skills.

**Edges come from the same solutions.** A comes before B when doing B always involves doing A. A skill is one way of doing something: where a problem can be solved in different ways, each way is a separate skill with its own edges. Nothing else adds an edge: not teaching order, difficulty, relatedness or how a textbook explains B.

**Reproducible.** Given the same problems and solutions, anyone following the procedure gets the same skills and the same graph.

**Where the graph starts.** Each subject states what it assumes every player can already do before starting it, such as reading its notation or counting. That is the base. Anything in the base is never taught or checked, so it is kept as small as possible: a step belongs there only if no player the subject is meant for could plausibly fail it. Everything else is a skill, even when it feels obvious.

**The graph.** A skill is anything a learner can get wrong on its own: an operation, recognising that a move applies, choosing between moves, or doing several skills together. The graph has one node per skill, and an edge from A to B when doing B always involves doing A. It is a fact about the subject, worked out from its content before release, the same for everyone, and independent of how any skill is presented.

- *The graph is fixed for everyone.* Player data never changes it. Only each player's frontier and memory differ.

## Philosophy: a skill's problems

**A finite set we have seen.** Each skill has a finite, complete set of problems made for it. Every problem a player can ever be shown is in that set, and we have looked at every one before release. Nothing is posed that nobody has seen. How the set is made is up to us.

**Made for this skill.** Each problem has its own set of prerequisite skills: the skill's own, plus any others the problem's writer chose to use. It exercises what the skill adds to that set, nothing more.

**It must take the skill to pass.** Guessing and random moves must not reach a passing answer. Repeating the worked example's moves must not pass a problem either, unless repeating those moves on new values is exactly what the skill is. Neither may the well-known wrong ways of doing the skill. A wrong method often gives the right answer on some problems and only fails on others. So each problem is chosen so that the common wrong methods give a wrong answer on it. A problem that can be passed without the skill doesn't count as evidence, and it is changed.

**It covers the whole skill.** Across the set, every case the skill includes appears, so passing them means being able to do all of it.

**Memory can't stand in for skill.** The set is large enough that when a problem comes back, the player is unlikely to remember its answer. A set that's too small is reported short.


## What a DAG covers

**What a DAG covers.** A DAG is built to cover a subject, such as fourth-grade math or Book I of Euclid. What belongs to a subject isn't sharply defined, and no rule settles it. The best guide is material described as being about that subject, especially problems for it shown with their full solutions. Most of the skills those solutions use should be fairly clear. Whoever builds the DAG has to make an honest effort to be thorough, including every skill the subject really involves and leaving out what isn't relevant to it.

## Methods don't assume what a skill looks like

**Methods don't assume what a skill looks like.** Skills come in many forms: a single operation, a choice between moves, several steps done together, and so on. Finding skills, writing their problems, grading answers and checking the results each use one method for every form of skill, with no special cases. If a method fails for some form, the method is fixed rather than given an exception.

## When a combination is its own skill

**When a combination is its own skill.** Doing several skills together is a skill of its own only when it needs something beyond them, such as deciding how they fit together. A problem that just uses skills the player already has, one after another, with nothing extra, is practice of those skills, not a new skill.

## The procedure

**The procedure.** This is how a subject's skills are found, so that the game can be built on them: the skill graph, and each skill's lessons and problems. Whoever builds a subject's content follows it. Its goal is the one in "What the search must produce": every skill a learner needs for the subject, with nothing left out. Each step's output is what the next step works from.

**Step 1: collect problems.** Gather problems for the subject from the material written about it: textbooks, problem sets, exams, and anything else that has problems, especially with full solutions. Each problem is stored with where it came from, what it gives and what it asks for. The source's answer format, such as multiple-choice options or a blank to fill in, isn't kept, because it's how the publisher marks the problem, not part of the problem. Where the material leaves part of the subject without problems, we write our own and mark them as ours.

**Step 2: write out a full solution to every problem.** For each problem collected in step 1, write the solution a careful teacher would show a student, with every step a student actually takes. That includes the easy steps and every point where the student must choose between methods. The later steps find the skills by comparing these steps, so a step left out is a skill that may never be found. Each step records what it works on (what the problem gives, or the results of earlier steps), the one skill it uses, what it produces, and why it's done. A choice records the options and what about the problem decides between them. Each step is checked by applying that skill to what it works on, and the solution must actually reach the answer, so a solution that only states the answer can't be stored. Steps the subject assumes every student can already do stay in the solution; they just aren't taught. Where a step uses another skill as a whole, it counts as one step, with that skill's own solution written out beneath it.

**Which skills are included.** A skill belongs to the subject when the material about the subject teaches it, even if other skills already solve the same problems. A digit-sum test for divisibility by three is a skill of a course that teaches it, though long division answers the same question. Skills the material doesn't teach aren't sought out. Where a subject has little written material, the honest judgment described in "What a DAG covers" decides instead. Skills are found only from the worked solutions, so every skill the material teaches must be used in at least one of them. If the material teaches a skill that none of the collected problems' solutions use, add a problem whose solution uses it.

**Step 3: sort the steps into skills.** Group the steps of all the solutions by the skill each one uses, and count each kind of choice between methods as a skill of its own. Two skills found this way are one skill only if it can be shown that no problem could ever need one without the other. It isn't enough that none of the collected problems separates them, because a problem outside the collection might. Every step of every solution is then labelled with its skill. Skills the subject assumes every student already has are its starting point, not skills it teaches.

**Naming the skill each step uses.** Step 3 groups steps by the skill each one uses, so everyone writing solutions has to name a step's skill the same way. The subject publishes a list of the skills its solutions use, each with what it takes in and what it produces, and every step names one skill from that list:

1. A skill is identified by what it takes in and produces, never by a caption or a description.
2. A fact that applies in different situations, each with its own conditions, is one skill per situation, because a learner can know one and not another. "A year is a leap year if it's divisible by 4 but not by 100, or if it's divisible by 400" is two skills.
3. A choice is named by what is being decided and the option picked. It's a step only where at least two options could actually be used at that point and the learner has to pick one. Picking an option shows the learner knows it applies, not that they know the others don't.
4. Finding the right pieces among others on the screen is a step of its own.
5. Several skills used together as one move are named by the full sequence they stand for.
6. Reading something already shown on the screen isn't a step.

**Step 4: connect the skills.** Skill A comes before skill B when every use of B in the solutions involves A. That means following a use of B back through the steps it builds on, as far as what the problem gives, always passes through A. Only then is an edge drawn from A to B, and only once every collected problem has been solved, since an unsolved one could show B used without A. Nothing else adds an edge. If a use of B can't actually be carried out without A, but its solution shows no A step, that solution is missing a step, and the fix is to add that step, not the edge. Edges already implied by others aren't drawn: if A comes before B and B before C, no separate edge goes from A to C.

**Step 5: build each skill's component.** Each skill gets a component in the shared library: the piece on the screen that the player drags to carry out the skill. The component follows these rules:

1. A move does exactly what the skill's rule does to whatever it's given. A wrong move isn't blocked; it shows its own wrong result.
2. Nothing gives the answer away before the player moves. There are no drop targets that only accept the right piece, no colouring by correctness, no previews of results, and no layout or order chosen by the answer.
3. Anything the player must work out, such as which piece goes where, starts out not worked out.
4. If several designs follow these rules, use the one that guessing beats least often.

## 7. Identifying the skills, and their grain

### 7.9 Rules from the first trial run

A trial of P on a real subject ([note 21](../docs/theory/archive/21-trial-run-euclid-book-one-ask.md),
answered in [note 22](../docs/theory/archive/22-euclid-book-one-answer.md)) found choices P left
open. The answers turn each into a rule that needs no researcher. Only the
general rules are recorded here.

### 7.10 Rules for the inputs the procedure takes on trust

[Note 24](../docs/theory/archive/24-procedure-inputs-ask.md) asked how to set the inputs
§7.9 assumes; [note 26](../docs/theory/archive/26-procedure-inputs-answer.md) answers. The
rules, each applied by the builder alone:

5. **New problems come from a typed constructor grammar.** One nonterminal
   per admitted (configuration, goal) pair; each constructor builds an
   instance and composes child solutions, emitting a fixed finite list of
   keyed local events (values enter keys only through declared finite
   classes). The productive, reachable constructors give the exact decision
   vocabulary, at most the total length of the local event lists. Give it a
   law (root weights; height slack L with probability 2^{−L−1}; uniform
   among completable productions). Certify coverage with
   N = ⌈log(J/δ)/(−log(1−ε))⌉ draws, or replay one witness per decision
   type for certainty.

### 7.11 Rules for gates, generators and ties

[Note 27](../docs/theory/archive/27-gates-generators-ties-ask.md) asked what §7.10 left
open; [note 28](../docs/theory/archive/28-gates-generators-ties-answer.md) answers. The rules:

6. **Derive the generator from the registry.** One nonterminal per type;
   for each production p with inputs s₁…s_k and output s, a constructor
   D_s → p(D_{s₁}, …, D_{s_k}); hypothesis leaves for givens; emit each
   production's events and its children's traces in port order. Its
   vocabulary is exactly the union of the registered emissions; compare a
   hand grammar by the two set differences of keys.
7. **Legality is a grammar filter.** Orient the justification graph from a
   result to what its justification needs. Proving r forbids citing any u
   with u ⇝* r. Specialize each sort by r, drop constructors citing a
   forbidden result, trim; cost O(R + J + g). A subproof with its own
   obligation adds its own forbidden set.

### 7.12 Rules for pricing the DAG, decisions, forcing with coupled givens, and readings

[Note 29](../docs/theory/archive/29-scale-delays-decisions-ask.md) and
[note 30](../docs/theory/archive/30-rigid-realization-ask.md) asked what §7.11 left open;
[note 31](../docs/theory/archive/31-scale-delays-decisions-answer.md) and
[note 32](../docs/theory/archive/32-rigid-realization-answer.md) answer. The rules:

4. **A generated item's obligations come from matching its statement.**
   Register each result's premise patterns, conclusion pattern and side
   condition; r is an obligation iff some substitution maps its conclusion
   to the item's goal and its premises into the item's givens (premise
   weakening, guards hold). Then forbid every citation that reaches an
   obligation in the justification graph, on every route the checker
   accepts. A result the statement grants by name is a premise, not an
   obligation ([note 55](../docs/theory/55-granted-results-and-obligations.md)). For a family, check per realization, or prove no realization
   both matches r and cites some u ⇝* r.

### 7.13 Edges are containment in execution

4. **Lessons may supply work.** Partly worked examples and single-step
   practice are lesson formats. They change what a lesson costs, never the
   edges.
### 7.15 Rules from the first independent review

An independent review of the trial DAG found gaps in §§7.13–7.14. The
rules that close them:

1. **One new unit per lesson, no co-introduction.** Every node's lesson
   introduces at most one unit not already mastered at its predecessors
   (steps that always occur together count as one unit). A step without a
   dedicated gate may be taught in a host only when it is the host's only
   new unit; otherwise realize a gate for it or split the host. This
   replaces the "teaching home" of §7.14 item 3. Build check: count new
   units per node on its witness route and fail above one. A gate problem
   class with no new unit is not a node: a combination is a skill only
   through a step beyond its parts, which is then its new unit (the
   project lead, 12-07 00:18; [note 147](../docs/theory/147-combination-skills.md)).
12. **Searching a gate's routes, bounded** (amended 2026-12-01, decision 2026-12-01 "Process has to earn its place"). The
    route search runs to a fixed state limit and is never required to
    finish. It looks for routes the stored traces don't cover (shortcuts,
    untraced methods); what it finds is checked against the traces, and a
    search that stops early is not a failure. The reason a search exists at
    all is real: a shortcut lets a player pass without the skill. The
    reason it was exhaustive was not: no recorded failure needed it, and it
    made one gates run take over 16 minutes.
    Built on the skill side as `procedure/routes.py` ([note 158](../docs/theory/158-route-search-over-the-step-library.md)):
    for each node, its gate is searched under its mask (item 10) for a
    route that never makes the node's new unit and passes the gate's end
    state; the search grows the closure of the givens under the step
    library, seeded by the traces (the lengths a `<sort>*` port takes, the
    results a production that only checks may give, and the answer boxes an
    `ends` production fills), to LIMIT moves. A gate item's route set is
    certified when that search finishes with no such route and its closure
    is every valid derivation (no scope the search does not open, no step
    the step builder completes, no production whose results it cannot
    list); a node is certified when all its gate items are. A shortcut
    is a skill-free strategy (the route's steps on the same places of
    whatever problem is posed) that passes every instance of the skill
    (for a step posed alone, its own problem, its production's other
    stored applications and its declared input domain, the route replayed
    on each; where a gate has no other instance, its own problem) and is
    not the skill itself: a route writing one answer on every instance is
    the skill on its evidence (note 135), and so is one whose answer is
    made by moves (a result that is one of its inputs, or its inputs as a
    list) from givens or parts of held steps' results, the worked
    example's moves repeated on new values, which is exactly what the
    skill is (the "It must take the skill to pass"); any other route
    passing every instance then writes the same end states. A route that
    passes only some instances is bounded by the posing's group (note 136)
    and reported as `partial`. A move is otherwise a step like any other,
    and a where-step is searched like any other unit (note 158 §3). A shortcut found is reported in the subject's
    `procedure/routes.json`.
