# Open problem: composing skill-test interfaces

Resolved in [What a composed skill test measures](25-interface-composition-resolution.md).

Seventh research ask, 2026-11-24. Self-contained; section 1 restates what is
needed. Per the project's rule for research asks, it contains no subject
content and asks for no learner data: each question asks for a rule that can
be applied by whoever builds the skill graph and its problems, with no
experiment.

**What we're asking for.** As before: the strongest complete result on a
well-defined problem, stated first, with partial results as fallbacks.
Impossibility results and counterexamples are as useful as constructions
when they are tight. If a question is badly posed, a better formulation with
a reason is a result.

## 1. Setting

### 1.1 Units, traces, learners

- A finite set U of **units** (the skill graph's step types) and a set F of
  **floor** step types, disjoint from U. A problem's **trace** is a finite
  sequence of step instances, each of a type in U ∪ F.
- Learners follow the component model: unit u has recall R_u ∈ [0, 1]; an
  item q with requirement set K(q) ⊆ U is answered correctly with probability
  g_q + (1 − s_q − g_q) ∏_{u∈K(q)} R_u. For a single unit u with the others
  held fixed, the item's information about u is governed by the gap
  P₁ − P₀ = (1 − s_q − g_q) ∏_{v∈K(q)\{u}} R_v, and the per-attempt
  information is KL(Bern(P₁) ‖ Bern(P₀)).
- When several instances of units are observed separately within one item,
  the observation is a sequence, and its likelihood is a forward recursion
  over the latent unit states.

### 1.2 Interfaces

An **interface** I for a unit u is a labelled transition system:

- an input type X_u and an output type Y_u, with a checker
  ✓_u : X_u × Y_u → {0, 1};
- states S, an initial state s₀(x) for each input x, and a finite set of
  **moves** available in each state. Each move is labelled by the type of the
  step instance it commits (in U ∪ F), and is either **sound** (a correct
  instance of that type) or **unsound** (an instance of a modelled error);
- an output map from final states to Y_u.

The interface may itself perform step instances (computing a result,
filtering which moves are offered). Write C_I for the instances it performs.

**The floor rule.** Every instance in C_I has a type in F. Every instance of
a unit type is committed by the player.

**Holes.** A move of interface I_u may need a value of type Y_v for some unit
v ≠ u. Under the floor rule it cannot compute it. It leaves a **hole** h
labelled (v, x) with x ∈ X_v, which the player fills by running I_v on x. The
value y the player produces (correct or not) is substituted into the parent
state. Holes nest. A hole may be filled in one of two **forms**:

- **expanded:** I_v is run in full, and its moves (and its own holes) are
  observed;
- **compact:** the player supplies y directly; only ✓_v(x, y) is observed.

The record of an attempt is a **call tree**: the parent's committed moves,
with each filled hole's sub-record attached to the move that created it.
The attempt's realized requirement set is the set of unit labels in the call
tree (for compact holes, the hole's unit).

**Menus.** A move that is a choice among alternatives is offered as a finite
menu M of targets. Under the floor rule, when choosing among moves is a unit
(recognising which move applies), the menu must contain unsound options.

**Modes.** A lesson and a test of the same problem use the same interface,
the same menus and the same holes. They differ only in feedback after
committed moves.

### 1.3 What is known (from earlier notes)

- An item that computes instances drops their types from its trace:
  τ_I(q) = τ(q) \ C_I, so the floor rule makes τ_I(q) ∩ U = τ(q) ∩ U.
- Coverage: a gate or target row used at stage t must have its requirement
  set inside the units practised by then. Evidence: each unit introduced at a
  stage needs a scored row containing it whose other requirements are all
  earlier, and the gate's pass must depend on that row.
- A derived move (one with a valid expansion into other moves) is forced by
  a correctness-only item only under a budget b with d_m ≤ b < d₀, where d_m
  and d₀ are the cheapest solution costs with and without it.
- With n_u uses of unit u, each executed correctly with probability d_u, an
  item's success is g + (1 − s − g) ∏ R_u ∏ d_u^{n_u}, so long items have a
  pass ceiling.
- Under a per-move model, recognising which of m moves applies costs one
  decision unit per move; under a pairwise model, up to one per confusable
  pair. Per-move scores fit pairwise choices only if log-odds sum to zero
  around every cycle.
- A move log adds information beyond pass/fail exactly when its law given
  the outcome differs between hypotheses.

## 2. Questions, most valuable first

### C1. Is the call tree a well-defined requirement set?

**Issue.** The framework reads K(q) off the call tree of the intended
solution. That is well defined only if each step instance in a solution is
assigned to exactly one interface. Two things can break it. A step may be
performable either as a move of the parent or inside a child's interface
(two interfaces whose move sets overlap). And a child's output may be
reachable by more than one route through the interfaces (several methods).
Separately, the component model is stated per item; it is not obvious that
it composes, that is, that an item built from holes satisfies the response
law with K equal to the union of the call tree's labels when holes are
filled in compact form, and what replaces it when the parent's later moves
depend on the hole's value.

> **C1.** (a) Give conditions on a family of interfaces (move-set overlaps,
> output types, hole labels) under which every complete attempt has a unique
> labelled call tree, and an algorithm that checks them. Where they fail,
> give a canonical choice of tree (or show that none exists that is
> invariant under relabelling and independent of processing order).
> (b) Show that if each child interface satisfies the component model with
> its own requirement set, the composite satisfies it with the union, and
> state the extra assumptions needed (for instance, that the parent's
> success given the hole values doesn't depend on which correct value was
> produced). Give a counterexample when they fail. (c) State the floor rule
> as a checkable condition on an interface family, and show it is preserved
> by composition: a composite of floor-respecting interfaces respects it.

Partial results: (b) for one level of holes in compact form; (c) alone.

**What it decides.** Whether "a problem's components are fixed by its
construction" holds for composed interfaces, and the rule that keeps it true
when a new unit's interface is added.

### C2. The grain of observation

**Issue.** Two design choices trade time against what is observed. A hole can
be filled expanded (every sub-step observed) or compact (one bit for the
whole child). A composite gesture can be one committed move or split into one
commit per unit instance. Finer grain gives more observations and localizes
errors, but each extra commit costs time and adds a chance of a slip that is
not about any unit, and long items have a pass ceiling.

> **C2.** Fix a prior over the recall vector (R_u) for the units in an
> item's call tree, a cost in minutes per commit, a per-commit slip, and a
> decision the item serves: either a gate (decide whether every unit of the
> item is above a recall threshold) or diagnosis (locate the lowest-recall
> unit). (a) Give the policy that chooses, for each hole, expanded or
> compact, and for each composite gesture, joint or split, to minimize
> expected decision error plus cost, allowing the choice to depend on
> earlier observations in the same item. (b) Say whether an index rule
> (expand a hole iff a statistic of that hole alone exceeds a threshold) is
> optimal, or give a counterexample and the loss of the best index rule.
> (c) Allow uncertainty about whether the compact form exercises the same
> units as the expanded form (a compiled unit is a separate unit with its
> own recall, or the same units): give the policy under a prior on the two,
> and the cases in which the choice doesn't depend on that prior.

Partial results: (a) for one hole with two child units and the gate
decision; (b) alone.

**What it decides.** When a sub-skill's interface opens in full inside a
parent problem and when the player just gives its result; and how finely a
step that bundles several decisions should be split.

### C3. Menus for a decision

**Issue.** When choosing which move applies is a unit, a menu must include
unsound options. A menu that is too small raises the guess rate and can omit
the confusions the item is meant to detect; under the pairwise model it can
remove a discrimination unit from the item altogether. A menu that is too
large costs search time, which mixes the decision with visual search. The
natural default is the **grammar-closed menu**: every move the interface's
move grammar can form in the current state, sound or not.

> **C3.** Let a decision have a set of possible responses Ω, a correct
> response, and a finite set of error hypotheses, each a distribution over
> Ω (including a blind-guess hypothesis uniform over the menu). A menu is a
> subset M ⊆ Ω containing the correct response; responses outside M can't be
> made. (a) Give the menu maximizing the information about the decision
> unit, and about which error hypothesis holds, subject to a bound on |M| or
> on search cost growing with |M|. (b) Give the condition under which an
> item with menu M exercises the same decision units as the unrestricted
> item, under the per-move and under the pairwise model; in particular,
> which options must be present for each pairwise discrimination unit to be
> in the item. (c) Say when the grammar-closed menu is optimal, when it is
> dominated, and by how much. (d) Give the rule for menus that change size
> between items of the same unit, so that items stay comparable (or show
> they can't be, and what must be held fixed).

Partial results: (b) for the pairwise model with three moves; (a) without the
search-cost term.

**What it decides.** Which wrong options every choice in every interface
offers, without writing a new rule per interface.

### C4. Scoring moves after an error, and what hovering shows

**Issue.** A wrong hole value is carried forward: later moves act on a state
the intended solution never reaches. Those moves can still be locally
correct, and judging them against the state they acted on is standard. But
the wrong state can create holes the intended solution never needs, for
units that may not yet be covered, and it can make later steps easier or
harder than intended. Separately, dragging interfaces show the state a drop
would produce before the drop. The player can try a target and move away for
free, which turns predicting a move's result into trying it, and the record
of which targets were hovered and for how long is available.

> **C4.** (a) Under the component model with per-move observations, give
> the likelihood of a call tree in which an error is carried forward,
> including holes created only on the erroneous branch. Show whether scoring
> each later move by its local correctness is exact, and if not, the
> correction. (b) When a branch creates a hole for a unit outside the units
> practised so far, give the rule (drop the subtree, censor it, or keep it)
> under which estimates of the other units remain consistent, and the
> information lost. (c) Model an item with previews as an item with free
> undo within the time budget. Give the condition under which an item with
> previews forces the same units as the item without, extending the budget
> condition for derived moves, and the likelihood of a hover record (targets
> visited and dwell times) under a stated search model, with the condition
> under which it adds information about the decision unit beyond the drop.

Partial results: (a) for one error and one level of holes; (c) the forcing
condition alone.

**What it decides.** How a move log with errors and previews is scored,
which the framework needs before any log is used as evidence.

### C5. Which solution to show after a failure, and from where

**Issue.** Each problem carries an annotated intended solution (a script of
committed moves, in the call-tree form of §1.2). After a failure the
player redoes it under a guide that directs each move and advances only when
the player makes it. A failed attempt is a partial call tree that may follow a
different valid method from the script, and may contain moves that are
independent of each other and were made in another order. The guide should
start where the attempt first went wrong and should explain only the steps
that matter, but "first went wrong" is not obvious when moves commute or when
several solutions are valid, and the steps to explain depend on where the
error lies inside the tree.

> **C5.** Let a problem have a finite set of valid solutions, each a
> labelled call tree, with an independence relation on moves (two moves
> commute if applying them in either order gives the same state). A failed
> attempt is a labelled call tree with at least one unsound move or wrong
> hole value. (a) Define the earliest point of divergence between an
> attempt and the set of valid solutions so that it is invariant under
> reordering commuting moves (traces up to commutation), and give an
> algorithm for it. (b) Give the rule for choosing the reference solution
> to show: the valid solution that agrees with the attempt the longest under
> (a), or the one minimizing an edit distance between call trees, and the
> conditions under which the two agree. (c) Given each unit's recall
> estimate and the location of the error in the attempt's tree, give the
> rule for which steps of the reference solution are directed move by move
> with explanation and which the player does unaided with only the goal
> named, minimizing expected guide length
> subject to every step containing the error's unit being explained. Show
> whether the rule "explain the stage's own units, and any hole whose
> subtree contains the error" is optimal under a stated model, or give the
> correction.

Partial results: (a) alone; (b) for two valid solutions.

**What it decides.** Where the correction after a failure starts, which
solution it follows, and which steps it explains.

### C6. Turning guide timing into evidence of mastery

**Issue.** In the guide of C5 the player makes every move. Each step first
names its goal, then after a delay δ reveals the direction (which move to
make). A correct move made before the reveal is an unaided decision; one
made after is directed. A player who already has the skill can finish the
guide quickly, and that should let the scheduler shorten teaching or reviews
of skills the player clearly has. But move time mixes retrieval with reading
and motor time that differ between players, and a long δ makes the guide
tedious for those who need it.

> **C6.** Let a guide step have a decision unit u with recall R_u. The
> player's move time is t = t_motor + (retrieval or reading time), where an
> unaided correct move needs retrieval succeeding before δ and a directed
> move happens after reading the revealed direction. Assume per-player
> motor and reading times with stated priors, estimated from the player's
> own directed moves and calibration moves. (a) Give the likelihood of a
> guide's record (per step: unaided or directed, correct or not, times) as
> a function of the recall vector, and the conditions under which it
> identifies R_u (relative to the per-player nuisance terms) or only orders
> players. (b) Give the reveal delay δ, possibly per step and adapted
> within the guide, that maximizes information about the units minus a cost
> of waiting for players who need the direction. (c) Give the rule for
> acting on the evidence: when unaided performance in a guide justifies
> shortening a lesson, moving a gate earlier, or skipping a scheduled
> review, with the error rates of each decision, and show whether the
> evidence can ever replace a gate row (the evidence condition of §1.3) or
> only reorder it.

Partial results: (c) for one unit with known nuisance times; (a) alone.

**What it decides.** How a player who already knows a skill gets through
teaching and reviews fast, without letting reading speed stand in for
mastery.

### C7. From per-interface times and errors to per-unit evidence

**Issue.** Every committed move belongs to a node of the call tree, so each
observation (a move's correctness, its onset-to-commit time) is labelled by
the unit whose interface it was made in. That allows attribution per unit
instead of per item, and so reviews scheduled for the unit that is actually
weak. The scheduler theory was derived assuming each component's outcome is
observed separately, while a whole-item game observes one bit per item; the
call tree lies between the two. But time spent in one node may serve
another (planning a child step during a parent pause), errors in a child
change the parent's later state (C4), and slowness and failure need a joint
model, since a unit can be slow and right.

> **C7.** (a) Give a joint model of correctness and time per call-tree
> node, as a function of the node's unit's memory state and per-player
> nuisance terms, in which time spent in a node can be partly caused by
> other units in the tree (a stated leakage model), and the likelihood of a
> whole call tree under it. Give the conditions under which per-unit memory
> states are identified from call trees, and what leakage does to that.
> (b) Give the rule that turns a call tree into per-unit updates for the
> scheduler (a retrieval outcome, a strength of evidence, or a censored
> observation per unit instance), consistent with C4's treatment of
> carried-forward errors, and say when "slow but right" should count as a
> weak success rather than a success. (c) Bound the planner's loss when
> it observes call trees, compared with observing every component's outcome
> separately (the model the scheduler was derived under) and with observing
> one bit per item, as a function of tree depth and the share of units
> observed only in compact form.

Partial results: (b) without leakage; (c) for one level of holes.

**What it decides.** How per-skill slowness and errors feed the review
schedule, and whether the scheduler's existing results carry over to the
game's actual observations.

### Not asked

- Whether a given compact and expanded form are the same unit for real
  learners, whether previews transfer to prediction, and other questions
  that need learner data. The framework needs rules that hold under stated
  priors, not estimates.
- Interface usability (slips caused by the interface itself), beyond the
  per-commit slip parameter in C2.

## 3. What the answers would decide

| Answer | Decides |
|---|---|
| C1 | Whether a composed problem's requirement set can be read off its construction, and what must be checked when a unit's interface is added |
| C2 | When a sub-skill opens in full inside a parent problem, and how finely bundled gestures are split |
| C3 | The wrong options every choice offers |
| C4 | How logs with carried-forward errors and previews are scored |
| C5 | Where a correction after a failure starts, which solution it follows, and which steps it explains |
| C6 | How fast, unaided moves in the guide count as evidence of mastery, and the hint delay |
| C7 | How per-skill times and errors from the call tree feed the review schedule, and how much better that is than per-problem pass/fail |

The design these feed into is in
[brainstorm 07](../../brainstorm/07-composing-skill-interfaces.md).
