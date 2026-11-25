# Open problem 38: turning a sampled problem into a hands-on task

2026-11-25. Procedure only (decision 2026-11-24): no subject content, no
learner data. Every question asks for a rule that whoever builds the skill
graph and its problems can apply alone. Self-contained; §1 restates what is
needed.

**What we're asking for.** As before: the strongest complete result on a
well-defined problem, stated first, with partial results listed as
fallbacks. Impossibility results and counterexamples are as useful as
constructions when they are tight. If a question is badly posed, a better
formulation with a reason is a result.

## 0. The problem in one paragraph

The construction procedure takes its problems from source material: a bank
of exercises sampled from a target distribution, each a short statement
that names some given values and asks for a result. It then writes a worked
solution for each, splits the solutions into units, and derives one
interface per unit from the worked solutions. The game, however, poses
every problem as a direct-manipulation task: the givens are objects on a
canvas, each step of the solution is a gesture on those objects, and text
is limited to two short sentences. No step of the procedure says how a
sampled statement becomes such a task, what must stay the same when it
does, or which of several possible tasks to build. Followed literally, the
procedure keeps the statement and adds an entry field for each result,
which satisfies every check it has and violates the game's constraints.
We want the missing step defined: a map from sampled problems to tasks,
the invariant it must preserve, conditions under which it exists, and a
content-only rule that fixes it.

## 1. Setting

### 1.1 Source domain and worked solutions

- **Source domain.** A problem space 𝒬_S, a target distribution D_S on
  𝒬_S, and a correctness checker ✓_S. A source problem s ∈ 𝒬_S is a
  *statement*: a finite sequence of sentences (and possibly a static
  figure) from which given values x(s) = (x₁, …, x_k) can be read, and a
  requested output y. Source material is used only to estimate D_S: its
  exercises are samples, and a generator extends them.
- **Families.** In practice the bank is a set of families: a template with
  parameters θ ranging over a declared set Θ, with s(θ) the instance. A
  generator draws θ subject to declared constraints.
- **Worked solutions (traces).** Each problem has a trace τ(s): a finite
  sequence of steps. A step t records its inputs in(t) (given values or
  earlier steps' results), one rule r(t) that it applies, its result
  out(t), and its reason (what the step is for). A *decision* step records
  the options and the feature of the problem that settles it. The trace is
  checked step by step: out(t) follows from in(t) by r(t), and the last
  result passes ✓_S. The step dependency graph Dep(τ) has an arc t → t′
  when out(t) ∈ in(t′).
- **Step types.** Steps from different problems share a type by a stated
  rule (anti-unification of their input–result schemas). Σ is the set of
  types.
- **Base and floor.** B ⊆ Σ is the declared base: step types learners
  already perform reliably, including the primitive operations performed
  directly with the interface's gestures. Base steps stay on the trace and
  are performed by the player; they are not taught. U ⊆ Σ \ B is the set of
  *units* (the skill graph's step types, from the procedure below). The
  *floor* F is every step type that is not a unit.
- **The procedure (P).** Sample a bank from D_S; write and check a trace
  for every problem; split step types into units by whether some problem's
  trace contains one and not the other; anchor each unit with a problem
  that isolates it; derive interfaces from traces; choose gate items;
  read edges off gate items' routes (§1.4).

### 1.2 Interfaces

An interface is a labelled transition system with a display.

- **States and display.** States S, an initial state s₀(x) for each input
  x, and a display map that gives each state a finite set of visible
  objects O(s), each with a position and a visible value or shape, plus at
  most two sentences of text.
- **Moves.** In each state a finite set of moves. A move is a *gesture*:
  - a **drag**: the player picks up a visible object o and drops it; the
    states reachable by the drag are declared in advance as a finite set,
    or as a family with continuous parameters solved from the pointer and
    rounded in the model (declarative dragging: the interface lists, for
    each draggable object, the states a drag can lead to; the engine
    renders each candidate and snaps to the nearest);
  - an **entry**: the player types a number or a word into a field.
- **Commits.** A move that changes the model is a commit. Each commit is
  labelled by the step type it performs and is *sound* (a correct instance
  of that type) or *unsound* (an instance of a modelled error). A commit's
  *operands* are the objects the gesture picks up or drops onto; its
  *product* is the object or field whose value the commit sets.
- **Output and checker.** An output map from final states to answers, and
  a checker that reads the model, never the pixels.
- **Floor rule.** Write C_I for the step instances the interface performs
  by itself (computing a value, filtering which moves are offered, showing
  a preview of a move's result). Every instance in C_I has a type in F.
  Every instance of a unit type is committed by the player.
- **Holes.** When a move needs a value another unit produces, it leaves a
  hole labelled with that unit and its input; the player fills it through
  that unit's own interface, opened in place, and the value (right or
  wrong) goes back to the parent. Each unit has exactly one interface, used
  wherever the unit is used, in lessons and tests alike.
- **Guess rate.** For an item with a finite move graph, g is the
  probability that a uniformly random admissible play passes the checker.
  It is computable from the declared reachable sets.

### 1.3 Game items and their routes

A **game item** is q = (I, x, goal, ✓_G, b): an interface, an input, a
goal display (within the text budget), a checker, and a move cap b. A
*route* is a sequence of sound commits from s₀(x) to a state ✓_G accepts.
A route is *admitted* if it is within b and irredundant (no proper subset
of its commits is itself a success). q has its own trace τ(q), and
**trace conformance** requires that every admitted route, replayed, is the
steps of τ(q) in an order τ(q) allows: each commit matched to one step,
with the step's result as the commit's product value, and no graded commit
without a step.

### 1.4 What the skill graph reads off items

- A **gate item** is a whole, unsupplied problem (no step done in advance).
- **Edges are containment.** For units a and b with gate items, a → b iff
  a's node is executed on every admitted route of b's gate item. Nothing
  else adds an edge.
- **Fixed from content.** Every node and edge is fixed before release by
  analysis of content. No choice in the construction may depend on learner
  data.

Because edges are read off admitted routes, and routes depend on the
interface, **the form in which a problem is posed changes the graph.** If
the givens of an item arrive already arranged in a working layout, the
step that arranges them is absent and so is any edge it would have
carried; if the player must arrange them, the step is present.

### 1.5 The constraints a game item must satisfy

These are fixed by the project. Treat them as hard constraints. The source
of each is in brackets (decisions are in `docs/decisions.md`, note 15 is
the procedure).

- **H1. Direct manipulation by default.** Every commit is a drag, except
  commits whose step type lies in a declared set 𝒯 ⊆ Σ of *typed* steps,
  which may be entries. The extent of 𝒯 is a project parameter; answers
  should hold for any 𝒯 and say how they depend on it. [Decision
  2026-11-24: skill tests use declarative dragging; typed input stays
  where the answer is a number or a word.]
- **H2. Text budget.** At most two sentences are visible at once.
  [Anthony, 2026-11-25, in `docs/vision/gameplay-in-anthonys-words.md`:
  all text short and sweet, two sentences at once at most.]
- **H3. No textbook-style statement.** No step of τ_G(q) has, as its only
  role, extracting a given value from text; a given value is a visible
  object or a declared reading of one (H8). [Decision 2026-11-24: avoid
  textbook-style problems for ordinary skills where possible. The
  operational form here, that a story or statement adds a reading step
  the skill does not teach and so blurs per-skill blame, is from the
  project's exploration notes, not a decision; T7 asks for the exact
  condition.]
- **H4. Floor rule** (§1.2), including previews: a preview that shows the
  result of a unit step before the commit counts as the interface
  performing it. [Decision 2026-11-24: interfaces never perform a step
  that is a skill.]
- **H5. The trace comes first.** The interface is derived from the trace.
  Every trace step, base steps and decisions included, is one player
  commit, and the commit acts on the step's inputs *as the interface lays
  them out*: the thing worked on is the thing the step reasons about.
  [Note 15 §7.16 rules 1–5.]
- **H6. Gate items are whole and unsupplied** (§1.4). [Decisions
  2026-11-24 and 2026-11-25; note 15 §7.13.]
- **H7. One interface per unit; holes; same moves in lessons and tests**
  (§1.2). [Decision 2026-11-24.]
- **H8. Readings are declared.** Reading a value off a visible object
  (a length off a scale, a count off a group) is free only if it is a
  declared reader in the base, sound on every legal configuration that
  shows the same thing. Any other reading is a step the player performs
  and the trace records. [Note 15 §7.12 item 8, §7.15 item 6.]
- **Guess rate.** The guess rate g of every gate item is computed and
  reported. No bound on it is fixed by the project; where a question
  below uses a bound ε, ε is a declared parameter.

## 2. What happened

In the first run, the bank was sampled from source exercises, each a
statement of one or two sentences naming the givens and asking for a
value. Items were built by keeping the statement as the item's text and
adding one entry field per graded result. Every check the procedure has
passed: the traces solved their problems, the interfaces performed no unit
step, and the enumerated routes matched the traces. The items were
rejected because they are textbook exercises in a card: the givens are
text, the steps act on nothing visible, and every commit is an entry (H1,
H3, H5). An earlier exploration had posed the same kind of competence as a
single drag of an object whose resulting shape carried the answer, with a
computable guess rate.

The failure is in the procedure, not in the items. H5 says a commit acts
on the step's inputs as the interface lays them out, but nothing says how
the inputs are laid out. If they are laid out as the statement presents
them (as tokens in sentences), H5 is satisfied by an entry field next to
the sentence. Conversely, if the statement is redrawn as objects, nothing
says which objects, which gestures, or what may change in the process, and
since the graph is read off the resulting routes (§1.4), each such choice
can change the graph. Building the content is the builder's job; what is
missing is the rule.

## 3. Questions, most valuable first

### T1. The invariant

A **translation** is a map φ from source problems (or families) to game
items. Write τ_S(s) for the source trace and τ_G(φ(s)) for the item's
trace. Some steps of τ_S belong to the statement's medium (reading a value
from a sentence, copying it into a working layout, writing the final
value), and some steps of τ_G belong to the canvas (picking up an object,
reading a declared scale). Call these *medium steps*; the rest are
*competence steps*.

> **T1.** (a) Give a definition of medium step that is decidable from
> traces, checkers and the declared base alone (for example: a step whose
> rule is a declared reader or a representation change that is the
> identity on values), and prove it is closed under the step-typing rule.
> (b) Define φ to be *faithful* if there is a bijection between the
> competence steps of τ_S(s) and of τ_G(φ(s)) that preserves step type
> and the dependency graph Dep restricted to competence steps. Prove or
> refute: if φ is faithful on every bank problem, procedure P run on
> φ(bank) yields the same units, anchors and containment edges as P run
> on the bank, up to medium units. (c) If (b) is false, give the weakest
> additional condition on φ under which it holds, and a counterexample
> showing the condition is needed.

Partial results, in decreasing order of value: (b) for units and edges
only; (a) alone with a soundness proof.

### T2. Re-posing: forward and inverse forms

A source problem asks for a result computed from givens. A hands-on item
can pose it **forward** (the givens are objects; the player's gestures
produce the result as an object's state) or **inverse** (the result is
shown as a constraint; the player builds givens that satisfy it). Inverse
forms usually have several correct answers and low guess rates, but they need different steps: a search or an inversion where the
source needed a forward computation.

> **T2.** (a) State a test, computable from the traces and the item's
> admitted routes, for when an inverse form of family 𝔽 is an admissible
> stand-in for 𝔽 in the bank: for example, that every competence step type
> of 𝔽's forward traces is executed on every admitted route of the
> inverse item (containment), and that the extra step types it adds are
> units with their own anchors. (b) If an inverse form passes the test but
> adds step types, it is a different problem in 𝒬 with its own place in
> the graph. Say whether the bank should then hold both forms, one, or
> the inverse only, under the objective of T5, and prove the choice does
> not change edges between units that both forms contain.

### T3. When a step has a hands-on commit

For a trace step t with inputs of declared types and a result of a
declared type, a **hands-on commit** for t is a drag whose operands are
the objects carrying in(t), whose product is an object whose model state
encodes out(t), whose reachable set is declared, and under which the
interface performs no unit step (no preview of out(t) when t is a unit).

> **T3.** (a) Give necessary and sufficient conditions on a step's input
> and result types, and on the declared readers, for a hands-on commit to
> exist with per-commit guess rate at most ε and a reachable set of at
> most N states (or a continuous family of dimension at most d). Treat at
> least: results from a finite set; results in a bounded range of
> integers or rationals with a declared resolution; results that are
> objects (positions, shapes, arrangements); decisions among options.
> (b) Show which step types have no hands-on commit under these bounds.
> Those are a lower bound on 𝒯; give the bound as a function of ε and N.
> (c) A drag whose product's value is read off by a declared reader (for
> example a mark on a scale) moves a computation into a placement. Say
> when such a placement is the same step type as the computation it
> replaces under the typing rule of §1.1, and when it is a different type.

### T4. Layout

A **layout** for item q assigns each value on τ_G(q) (each given and each
step result) to a visible object or field, with positions. H5 says commits
act on inputs as laid out, so the layout fixes which steps exist: if two
givens must be brought into a working arrangement before a step can act on
them, and the initial layout already has them so arranged, that
arrangement step has been performed by the layout.

> **T4.** (a) Give a rule that fixes the initial layout from the source
> trace and the declared base alone, such that (i) no competence step of
> τ_S(s) is performed by the initial layout or by the interface, and
> (ii) no competence step is added that is not on τ_S(s). (b) Arranging
> the givens is sometimes a competence step and sometimes a medium step.
> Give a criterion, decidable from traces and checkers, that separates
> the two (for example: an arrangement is a competence step iff some
> problem in 𝒬_S has a trace in which a wrong arrangement leads to a
> result that ✓_S rejects). (c) Prove that the layout rule of (a) gives
> the same graph for two builders who agree on the traces, or show the
> least extra convention that makes it so.

### T5. Choosing among admissible items

After T1–T4 a sampled problem can still have several faithful, admissible
items (different objects, gestures, forward or inverse form), and by §1.4
different choices can give different graphs. The graph must be fixed from
content, so the choice needs a rule, not taste.

> **T5.** (a) Define a content-only objective for choosing among the
> admissible items of a family, using only quantities computable before
> any learner data: for example, lexicographically, the number of entries
> (commits in 𝒯), then the number of medium steps, then the guess-rate
> bound g, then the number of sentences, then the cost of certifying the
> item's route set. Give the objective you can best defend and say what
> each term protects. (b) Prove that the choice can be made per family,
> independently of the other families, without changing the graph; or
> give the coupling (for example through shared units' interfaces, H7)
> and an order of choices that makes the result unique. (c) Say whether a
> canonical item exists under your objective, or show that ties are
> unavoidable and give a tie rule that is invariant under renaming.

### T6. Families and generators

The translation is applied to families, and the generator draws new
instances.

> **T6.** (a) Give a check, with a finite certificate, that a family
> translation φ_𝔽 is faithful (T1) and admissible (H1–H8) for every θ ∈ Θ,
> not only on sampled θ: for example, by partitioning Θ into finitely many
> cells on which the replay graph of the item is constant, as in the
> forcing test for gate items. (b) A hands-on item adds constraints the
> source did not have (bounded canvas, finite resolution, reachable sets
> of bounded size). Give the rule for restricting Θ so these hold, and
> prove that the restriction leaves the family's step types and the
> graph unchanged, or say what it changes.

### T7. A gate that excludes the prose exercise

The procedure's existing gates (trace conformance, the floor rule, route
certification) all passed on items that are statements with entry fields.

> **T7.** Give a condition on an item, checkable by replaying its
> interface specification, that holds of every item satisfying H1–H8 and
> fails for an item whose givens are text and whose commits are entries
> outside 𝒯. A candidate: every commit's operands include the visible
> objects carrying in(t) of its trace step; no commit's inputs are tokens
> of the statement; every result is the state of a visible object; the
> number of entries equals the number of trace steps whose type is in 𝒯.
> Prove that the condition is decidable from the specification, that it
> is preserved by composition through holes, and that it is not
> satisfied vacuously (an item cannot meet it by hiding steps, which T1's
> faithfulness forbids).

## 4. What the answer must be

Rules a builder can apply alone, stated for any domain whose problems are
sampled as short statements and posed as direct-manipulation items. Each
rule should say what to compute, when it is exact, and what to report when
it is not. Where a rule depends on the typed set 𝒯, the error bound ε, or
the state bound N, give the dependence explicitly. Nothing in an answer
may depend on learner data, on subject content, or on a judgment that two
builders could make differently.

The most useful single result is T1(b) with T4, because together they say
what a translation must preserve and what the initial layout may do, and
everything else is a choice among translations that meet them.
