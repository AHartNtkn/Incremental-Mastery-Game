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

3. **Type steps by a declared key, not by unrestricted generalization.** A
   step instance's key is (role: execute, infer, recognize, choose or
   manage proof scope; typed conclusion predicate; multiset of typed premise
   predicates; for a decision, its goal and feature schema when known), with
   names erased and canonicalized under the declared symmetries. Equal keys
   are one type. This is invariant under relabelling, independent of
   processing order, and stable under bank growth (old instances never
   change class). Anti-unification may describe a class but never unites
   different keys. A specialized instance belongs to the general type when
   it consumes the general premises; if checking that the special case
   meets them is work, that check is its own step. When a lattice of
   generalities is admissible, pick the partition minimizing certification
   cost plus expected teaching cost (for a tree, the minimum below v is
   min{J(v), Σ children}).

### 7.10 Rules for the inputs the procedure takes on trust

[Note 24](../docs/theory/archive/24-procedure-inputs-ask.md) asked how to set the inputs
§7.9 assumes; [note 26](../docs/theory/archive/26-procedure-inputs-answer.md) answers. The
rules, each applied by the builder alone:

3. **Keys come from a published signature.** Give sorts, predicates, goals,
   features, answer kinds and productions stable identifiers, each
   production a typed local template with ports, guard and symmetries. A
   choose step's key is (goal kind, consumed premise types, feature pattern,
   selected production id, menu class when relevant), with "grounds
   unrecorded" when no cue is annotated. A recognize step's key is (sought
   pattern, observation types, answer kind). The rule field is the
   canonical serialization of the template (least encoding over declared
   symmetries), never a caption. Two writers with the same signature and
   traces then get the same keys, and keys are stable as the bank grows.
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

3. **Families, members and plans.** Registry entries get family ids and
   member references (F, m); selecting a family, a member, and both at once
   are distinct output constructors. Count decisions by the choice sites
   the learner must resolve in the authored task, not by clicks. A plan is
   a registered composite production (typed ports, ordered production
   references, wiring, guards, scopes); choosing it is one decision, and its
   key is its canonical definition.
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

3. **Decisions come from the learner's context.** At each action site
   compute the menu: in-palette productions whose output matches the goal,
   with type-correct accessible bindings, grouped by the options the
   interface exposes. Emit a choice when at least two options remain and
   the learner selects; skip it when the interface supplies or fixes the
   option. A quiz with foils includes the foils in the menu. Emit a
   recognition where the learner must locate or classify among display
   candidates; a forced or free pick among equivalent witnesses is none.
   Keep one trace per admitted method. Keys use finite schema classes, so
   the vocabulary stays finite and old keys never change as the bank grows.
4. **A generated item's obligations come from matching its statement.**
   Register each result's premise patterns, conclusion pattern and side
   condition; r is an obligation iff some substitution maps its conclusion
   to the item's goal and its premises into the item's givens (premise
   weakening, guards hold). Then forbid every citation that reaches an
   obligation in the justification graph, on every route the checker
   accepts. A result the statement grants by name is a premise, not an
   obligation ([note 55](../docs/theory/55-granted-results-and-obligations.md)). For a family, check per realization, or prove no realization
   both matches r and cites some u ⇝* r.
5. **A plan is keyed by its fully expanded typed body.** Splice each
   transparent tool's registered body at its call site, with fresh local
   names and every use of a returned port rewired, then canonicalize and
   serialize. Opaque tools and primitives stay named operations. The
   selection is the same decision across palettes when menu, goal, grounds
   and supplied inputs agree; an unlock that supplies the plan or adds an
   alternative changes the decision record, not the plan's identity. At
   each unlock check the one-new-unit condition on practice and probe in
   the palette where each actually occurs.
8. **Free readings are declared, global and certified.** The base grants
   stated givens and the literal outputs of declared readers of public
   cues; no unmarked reading unless declared. Each reader must be sound on
   every legal configuration with the same observation. Invariance alone
   does not make a fact free. Version the reading rule with the DAG; a
   per-item difference must be a declared format difference. Changing it
   triggers a rebuild of givens, traces, ties and forcing certificates.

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
5. **Menus are declared; a pick does not grade the rejected options.**
   Declare the menu at each action site; the menu class is part of the
   choice's key. A correct pick grades the choice: recognising that the
   selected option applies, within that menu. It does not grade a judgment
   that each other option does not apply, because a player who knows when
   the selected option applies can reject the rest by complement (revised
   2026-11-25 after an interface review). A negative judgment is a unit
   only where the interface asks for it as an explicit commit, and it has
   its own key (Boolean answer kind). A unit that no gate's route calls is
   not a DAG node, even if a gate for it can be realized.
9. **Executions, inferences and recognitions are never merged by
   co-occurrence.** Two such steps that always appear together in the bank
   still get separate gates; co-occurrence in a finite bank is an artefact
   of the bank. Only choice and scope steps that the interface always
   poses together count as one unit.
10. **Locating premises, menus at inference sites, and gate palettes.** A
    step's gate presents exactly its premises, with no foils, so the only
    new unit is the step. Locating premises among foils is a separate
    recognition unit (keyed by the sought pattern) with its own gate. At
    an inference site, the menu is the in-palette rules whose output type
    matches the goal (§7.12 item 3); a choice is emitted only when that
    menu has two or more options and the player commits to one. A gate's
    palette is masked to the base, the node's strict predecessors and its
    own unit; the forcing test runs under that mask. A mask may also hide
    base moves; the gate then certifies its claim only in that masked
    format. Menu options present only as foils may sit in
    the palette without being predecessors: a pick grades recognising the
    selected option, not knowing the others (item 5). The forcing test
    still has to show that no foil can be used to succeed.
13. **One choice node per selected option; the menu is a distraction
    field.** A choice is keyed by its goal and the option picked; the menu
    it was picked from is not part of the
    key, so adding cards does not multiply nodes. The choice's gate must
    present the union of the menus at which any caller makes that pick.
    Declared monotonicity: a correct pick among a menu certifies the same
    pick among any sub-menu, because the extra options only add foils.
    A choice gate realized at a smaller menu than some caller presents is
    provisional until it is rebuilt at the union.
    *Limited by [note 77](../docs/theory/77-two-way-decisions-are-one-unit.md)
    (adopted 2026-11-26): a `choose` production with a `run` (a decision
    whose correct option is computed from its inputs) is keyed by goal,
    feature and option set, not by the option picked, and its anchor shows
    every outcome. This item's key stays for picks among rival productions
    and choices among admitted methods.*
    *Limited by [note 149](../docs/theory/149-rival-rule-choice.md)
    (2026-12-07): a pick among rival rules keeps this key, and its
    problems show both outcomes, sites where the card concludes the
    statement needed and sites where it has a binding of the goal's kind
    but concludes nothing needed, committed as an explicit negative. The
    negative's step applies the subject's negative-commit production and
    names the card in its pick (`pick.card`); it is keyed as that card's
    pick, never as a unit of its own (`construct.step_types`). The goal in
    the key is which of the card's conclusion kinds the step uses, one
    key per kind used, and only where one application concludes several
    kinds; a card concluding one kind has goal `any` (note 149 R1).*
    A choice written by hand on a trace is keyed the same way, by the
    option it selects, so hand and realized routes name one node. Where
    the commit is the selected inference itself, a choice's minimal gate
    is the pick, the recognitions the shown menu forces, and that
    inference: those are realized predecessors, and the choice is the one
    new unit. Every card on the shelf must have a binding, because an
    unbindable card shrinks the menu below the claim, and the bindings a
    foil needs can give the picked rule several bindings, which forces the
    recognition. A larger authored problem is never a choice's dedicated
    gate, so the choice does not bring that problem's content with it; if
    no minimal authored gate exists, the choice gets a generated one.
    A pick is graded only where it has a rival: another card on the
    same menu that has a binding at that point and concludes a statement of
    the same kind. Without a rival the card is named by what it concludes,
    so committing it is the inference alone and no choice event is
    emitted. A choice no admissible state can give a rival is never a unit
    and needs no gate. A palette exemption for cards outside a gate's
    predecessors covers only the certified menu of a realized choice gate
    for a choice the item makes on every route, never mere membership of
    the same shelf.
11. **Decision events may depend on move order; the shelf rule stays.**
    The menu at a commit is computed from the state the player is in, so a
    choice or negative judgment can appear on some orders of the same
    moves and not others. Each order is its own route. An event that is
    not on every admitted route of a gate is not certified by it and is not
    one of its units; that alone does not fail the gate, which fails only
    if its scored claim needs the event. To grade such a decision, realize
    a gate in which every admitted order reaches that menu.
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
14. **A statement is one production per separable case** (2026-12-07,
    from "a skill is anything a learner can get wrong on its
    own"). A statement whose cases differ in their hypotheses (two triangles
    equal by angle-side-angle or by angle-angle-side; a pair of lines
    parallel by an exterior angle or by interior angles) is one production
    per case: a learner can know one case's hypotheses and not the
    other's. A statement with several conclusions from one hypothesis is
    one production per conclusion *kind* only where two conclusions share a
    kind, since a pick (item 13) is keyed by the kind it concludes and so
    already separates conclusions of different kinds; conclusions of one
    kind that say the same thing of symmetric parts (the two remaining
    angles of two triangles) are one. Where the cases differ in hypotheses,
    a step names the statement and the case its inputs satisfy is the
    production applied, computed, never chosen by the writer (Book I's
    `productions.CASES`, `tools/trace.py`); where they differ in
    conclusion, the conclusion the step states is the production. Book I
    applies it as I.26 (two hypothesis cases), I.28 (two), I.29 (three
    conclusions of one kind), I.32 (two) and I.3 (cut off, or on a line).
