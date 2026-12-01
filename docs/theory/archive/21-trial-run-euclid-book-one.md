# Trial run: the construction procedure on Euclid's *Elements*, Book I

Seventh research ask, 2026-11-24. This note runs procedure P of
[note 15 §7.3](../15-skill-structure-formulation.md#73-the-procedure), with the
rules of [§7.8](../15-skill-structure-formulation.md#78-what-the-follow-up-results-settle),
literally on Book I of Euclid's *Elements*. The goal is **not** a skill graph
for Book I. It is a list of the places where the procedure, followed to the
letter, could not be followed without a judgment call, each stated as a
question with an objective answer, in the style of notes
[16](16-open-problem-skill-structure.md) and
[19](19-open-problem-construction-ambiguity.md).

Ground rules for the trial, from Anthony:

- Euclid's order of propositions and his citations are **not** the
  prerequisite graph and are not evidence for any edge. At most they are one
  candidate breakdown, to be judged by the theory's criteria like any other.
- Named propositions are not skills. Using a move, combining moves, and
  recognizing when a move applies are separate candidate units.
- Euclid-specific examples stay in this note; notes 15 to 20 stay general.
- Declarative dragging ([brainstorm 06](../../brainstorm/06-declarative-dragging-for-skill-tests.md))
  is the default test interface, with wasted moves and time tracked against
  mastery.

Section 1 is the log of the trial: what was done at each step of P and where
a choice had to be made. Section 2 is the questions, most valuable first.
Section 3 lists what the procedure handled without trouble, and section 4 a
design conflict the trial surfaced, since settled.

**Pre-data resolution.** [Note 22 gives the proofs, counterexamples and
computational trial for T1–T10](22-euclid-book-one-resolution.md). Its
[minimum in-game experiments](22-euclid-book-one-resolution.md#minimum-in-game-experiments)
specify the randomized comparisons and timed drags needed to measure the
learner effects.

## Summary

| | Question | Kind of answer |
|---|---|---|
| [T1](#t1-the-problem-formats-decide-the-atoms-and-the-order) | Which problem formats belong in 𝒬. Free arbitrary fading leaves singleton atoms and no strict requirement order. Backward fading orders the last uses within each trace. | Proofs (T1a, T1c) and a reading-versus-performance experiment (T1b) |
| [T2](#t2-which-edges-to-ship-before-there-is-data) | Which edges to ship before data, given that traces carry no gate information | Decision theory, mathematical |
| [T3](#t3-a-step-typing-rule-for-proofs) | A step-typing rule for proofs: anti-unification always succeeds, so it needs a stopping rule; specializations and decision grain | Mathematical, then one transfer experiment |
| [T4](#t4-moves-that-can-be-derived-from-other-moves) | Moves derivable from other moves (cited results, tools) can never be forced by a correctness-graded item | Proved here (T4a); budget design mathematical; one experiment |
| [T5](#t5-the-interface-defines-the-trace) | The interface decides which steps the learner performs; lesson and test modes disagree | A checkable condition; two experiments |
| [T6](#t6-traces-that-depend-on-what-the-learner-already-has) | Traces and decision steps depend on the learner's current repertoire | Mathematical; one experiment |
| [T7](#t7-what-the-domain-of-a-deductive-subject-is) | What D is for a deductive subject; novel problems and search | Computational measurement; mathematical |
| [T8](#t8-long-items-and-evidence-from-each-move) | Long items: per-use error, pass targets, and per-move evidence | Mathematical; one experiment |
| [T9](#t9-when-a-construction-is-correct-and-what-a-case-is) | When a construction is correct, and whether configuration cases are atoms | Mathematical (decidability and cost) |
| [T10](#t10-recognition-that-gets-harder-by-degrees) | Recognition that gets harder by degrees, and asymmetric transfer | Experiment, then mathematical |

## 1. The trial

### 1.1 The domain (§7.2)

P starts from a domain (𝒬, D, ✓). Book I does not supply one.

- **No exercises.** §7.2 says source material is used only to estimate D:
  "its exercises, worked examples and exam problems are samples". Book I has
  23 definitions, 5 postulates, 5 common notions and 48 propositions, and no
  exercises. The propositions are its worked examples.
- **Three candidate domains.** A learner who "has mastered Book I" could be
  asked to (i) *use* its results: given a figure and data, conclude or
  construct something by citing results (D_use); (ii) *reproduce* it:
  construct or prove each proposition from what is allowed (D_reproduce);
  (iii) solve *new* problems in its system, the riders and deductions of
  nineteenth-century textbooks (D_rider). These have different Σ_D. The
  trial ran D_use ∪ D_reproduce and noted where D_rider would differ. **(T7)**
- **A proof problem is not just its statement.** "Prove that the base angles
  of an isosceles triangle are equal" is not a well-posed problem until it
  says what may be cited and which tools are offered. Euclid fixes this as
  "anything earlier", which is exactly the forbidden input. The only
  legitimate role found for the logical dependency graph is a *legality*
  constraint: a proof of X may not cite X or anything whose proof needs X.
  That constraint depends on the foundation (Hilbert's axioms take most of
  I.4 as an axiom, and then "prove I.4" is not a problem at all). **(T7c)**
- **The checker.** For constructions the dragging prototype grades the
  current figure. Replay on fresh givens needs a distribution and a rule
  for which of two intersection points a recorded move refers to after the
  givens move. **(T9)** For proofs, what counts as correct depends on
  whether diagrammatic inferences (that two circles meet, that a point lies
  inside an angle) must be stated. Euclid states none of them. **(T5)**

### 1.2 Traces (§7.3, steps 1 and 2)

Traces were written at the grain of a careful teacher's solution, tagging
each step as an operation [op], an inference [inf], a decision [dec] or a
structural step [struct], plus steps the interface computes [iface]. Three
examples, abbreviated.

**I.1, equilateral triangle on AB.**
1. [dec] A point at distance AB from A and from B is needed; points at a
   given distance from a given point lie on a circle.
2. [op] Circle centre A through B. 3. [op] Circle centre B through A.
4. [iface] C, a point where they meet. Euclid does not justify that they
   meet; the prototype computes it.
5. [op] Join CA, CB.
6. [inf] CA = AB and CB = BA: radii of one circle (definition 15).
7. [inf] CA = CB: things equal to the same thing (common notion 1).
8. [struct] So the triangle is equilateral (definition 20).

**I.5, base angles of an isosceles triangle.** Two methods with different
step types.
- *Euclid's:* extend the equal sides; cut off equal lengths on the
  extensions (cite I.3 or redo it); join across; two applications of
  side-angle-side (I.4), one used for the third side, one for the angles;
  subtract equal angles.
- *Pappus's (via Proclus):* the triangle ABC and the same triangle read as
  ACB satisfy side-angle-side, so the angle at B equals the angle at C. No
  construction, one application of I.4, matched to itself in a different
  vertex order.

**I.47, the Pythagorean theorem.** About twenty step instances: three
squares on the sides (cite I.46 three times, or redo it), a parallel through
the right-angle vertex (cite I.31), two joins, a straight-line check (I.14),
an angle sum to show two angles equal (common notion 2), side-angle-side
used for area equality, "a parallelogram is double a triangle on the same
base and between the same parallels" (I.41) four times, "doubles of equals
are equal", then "similarly" for the other half, and a final addition.

What writing these forced:

- **Cite or inline.** Every citation of a construction (I.1 inside I.2, I.3
  inside I.5, I.46 inside I.47) can be written as one step or as the whole
  construction. Both are correct traces of what a person does; which one a
  learner does depends on what they have and what the interface offers.
  **(T4, T6)**
- **Decisions with no settling feature.** §7.3 defines a decision as a
  choice between methods "together with the feature of the problem that
  settles the choice". Step 1 of I.1 fits. Euclid's extension of the sides
  in I.5 and the parallel in I.47 do not: nothing in the statement settles
  them. They are the proof's idea. **(T3c, T7)**
- **Structural steps.** Proof by contradiction (I.6, I.7, I.14, I.19, I.25,
  I.26, I.27, I.39, I.40, I.48), superposition (I.4, I.8), "similarly"
  (I.47) and case splits are steps about the shape of the argument. A trace
  is a *set* of step types, so they have to be reified as step types; the
  nesting that a contradiction scope adds is lost otherwise, the same issue
  as the nested-expression case in §7.1.
- **Multiplicity.** I.47 uses I.41 four times and side-angle-side twice.
  A set records each once. **(T8)**
- **Recognition as a separate candidate.** In I.47, before side-angle-side
  can be applied, the two triangles ABD and FBC have to be found among
  many in a crowded figure. That is not a choice *between methods*, so the
  trace format of §7.3 has nowhere to put it except as a decision, and its
  difficulty grows with the figure. **(T10)** Using a move (apply
  side-angle-side to named triangles), recognizing that it applies (find the
  triangles), and combining moves (the plan of I.47) came out as three
  different kinds of step, as Anthony expected.
- **One result, several conclusions.** I.4 concludes that the bases are
  equal, the triangles are equal and the remaining angles are equal. I.5
  uses it for the angles, I.47 for the areas. Whether those are one step
  type is the typing question. **(T3)**

### 1.3 Split and anchor (§7.3, steps 3 and 4)

Grouping by co-occurrence on the 48 propositions gave candidate atoms that
merely reflect a sparse bank (superposition steps co-occur only in I.4 and
I.8). Step 3 then asks, for each pair, for a problem in 𝒬 that uses one
and not the other. Every such request could be met by a faded worked
example: the same problem with some steps already carried out. "Given this
figure with the triangles marked equal by side-angle-side, conclude about
the angles" separates "apply I.4 for angles" from everything I.5 does
around it. So the outcome of step 3 depended entirely on whether such
problems are in 𝒬. With them, every step type is its own atom, and step 4
puts no constraint on the order. **(T1)**

Step 4 says "order the atoms so that each has an anchor"; the order is the
candidate prerequisite order. With faded problems in 𝒬 every order works.
Without them, anchors for decision steps were hard to write, and the
easiest order to write them in was Euclid's: an anchor for "apply I.4"
naturally sits on top of whatever I.4's position in the book makes
available. This is the same failure as §7.1, one level up. A proposer that
must pick among many valid orders picks the source's, every run the same
way. Nothing in P prevents it. **(T2)**

### 1.4 Fill gaps and package (§7.3, steps 5 and 6)

Euclid's propositions are almost all incomparable: few pairs have nested
atom sets, so almost every proposition is a minimal problem with a large
integrative set, and step 5 must build a one-atom chain to it. In this
trial the proposed intermediate problems were partial proofs. A chain
supplies the particular intermediate sets along it. T1a requires the
stronger assumption that every subset can be presented.

A rough count, a guess and not a result: about 20 operation and definition
steps, 70 result-application schemas (theorems with several conclusions
counted once per conclusion used), as many recognition steps, about 30 goal
types for choosing which result to use, a handful of structural steps, and
two or three proof-idea decisions per proposition, for 300 to 400 candidate
atoms against 48 propositions. That ratio matches the tenfold of §7.1, but
matching it is not evidence that the cut is right.

### 1.5 Test design

- The prototypes vary the choices and previews offered between lesson and
  test modes. A player can use a lesson preview without independently
  predicting its result. Whether this trains prediction is a transfer
  question. **(T5)**
- The geometry prototype computes intersections. It can require selecting
  an apex while supplying its location. Whether the learner must establish
  that the intersection exists depends on D. **(T5, T7)**
- A proof card such as "SAS(ABD, FBC)" bundles recognition, execution and
  the choice of conclusion into one drag. **(T5c)**
- Move logs give per-move outcomes and wasted moves, which the binary
  response law does not use. **(T8)**

## 2. Questions, most valuable first

Notation is that of [note 19](19-open-problem-construction-ambiguity.md) §1.
Each question states what the trial ran into, the general issue, the
question, and partial results in decreasing order of value.

### T1. The problem formats decide the atoms and the order

**Trial.** Section 1.3: whether step 3 split anything, and whether step 4
ordered anything, depended only on which problem formats were admitted.

**Issue.** §7.3 treats 𝒬 as given ("every problem that can be posed"),
and Theorem 1 makes the atoms a function of (𝒬, τ, B). Note 19 calls B "the
one free input". The trial says 𝒬 is a second free input, at least as
consequential, because "every problem that can be posed" depends on the
formats one allows: whole problems, worked examples with steps removed,
instructed moves ("draw the circle centred A through B"), single-decision
probes ("which result applies next?").

**Proposition T1a (fading closure).** [Derived] Say 𝒬 is *closed under
fading* if for every q ∈ 𝒬 and every X ⊆ τ(q) there is a problem
q_X ∈ 𝒬, "q with every step instance whose type is outside X already
carried out and shown", with τ(q_X) \ B = X \ B. Then:
(i) the atoms are the single step types of Σ_D;
(ii) the family 𝓕 = {A(q)} is closed under subsets, hence accessible;
(iii) every atom has an anchor with no other atoms, so *every* order of the
atoms is an anchor order;
(iv) the implication relation (every problem using b uses a) is the
identity, so P yields no prerequisite edge.

*Proof.* (i) For σ ≠ σ′ in Σ_D pick q using σ and take X = {σ}. (ii) Take
q_X for X ⊆ A(q). (iii) and (iv) follow from X = {a}. ∎

Under *backward fading* only (the given problem has its first k steps done,
for each k), the realized sets are the type sets of the suffixes. For one
trace of distinct types, later steps precede earlier ones in the requirement
order. With several traces, an implication must hold in every trace that uses
the dependent type. Whole problems determine only whole-trace co-occurrence
and implication. Note 22 T1 gives the exact order with repeated types and
mixed formats.

So P's prerequisite order is an artifact of the format family, not a fact
about the domain or the learners. That is consistent with note 17 Q1
(requirements and gates are different relations, identified by different
experiments) and note 18 Q9 (traces carry no learner information), but
neither note says that the order P outputs in step 4 can be empty or
reversed, and §7.3 calls it "the candidate prerequisite order".

> **T1.** (a) For a stated set of format operators (fade a set of step
> instances, fade a prefix, supply a decision, probe a decision alone),
> characterize the atom partition and the implication order of 𝓕 as a
> function of the operator set, extending T1a. (b) [Empirical] Reading a
> supplied step is not obviously free. For a step type σ, is "check or use
> a supplied instance of σ" the same learner unit as "perform σ", a
> different unit, or base? Measure the transfer kernel between a faded
> problem that supplies σ and an anchor that requires σ, both directions,
> with note 18's practice–probe design. If reading σ is the same unit as
> performing it, fading does not remove σ from K(q) and T1a's collapse
> does not happen; if it is base, the collapse holds. (c) Given (a) and
> (b), state the requirement order P should output, and which of the
> theorems of §7.4 change.

Partial results: (b) for one step type with a homogeneous cohort; (a) for
prefix and suffix fading only.

**What it decides.** Whether P produces any prerequisite structure before
learner data, or only atoms.

### T2. Which edges to ship before there is data

**Trial.** With T1a, P gives atoms and no edges. A game needs a DAG on day
one. Section 1.3 showed what fills the vacuum: the source's order.

**Issue.** Learning gates G(a) are learner facts, identified by paired-delay
experiments (note 17 Q1), so before data the only information about them is
a proposer's prior. Shipping an edge a → b that is not a gate delays b
and narrows the player's choice of what to buy next. Omitting a real gate
makes b's lesson fail with probability about 1 − R_a until a is learned. The
anchor chosen for an atom also creates requirement edges: an anchor in
context (the step inside a real proof) needs that context's atoms first,
while a bare anchor needs none but may train a context-specific copy that
does not transfer (note 20 R1).

The shipped DAG is one DAG, common to all players
([decision 2026-11-24](../../decisions.md)); players differ only in their
frontier on it.

> **T2.** In the gate model of §2 with the checkpoint costs of note 18
> Q7(c), let each candidate gate e have prior probability p_e from a
> proposer, with possibly correlated errors. (a) Give the shipped DAG that
> minimizes expected learning time (and, separately, the minimax regret)
> over the prior, where a shipped non-gate costs the delay it causes along
> every path and a missing gate costs failed lesson attempts. Say whether
> the optimum is a per-edge threshold when losses separate, and what
> replaces it when delays compose along paths. (b) Add the anchor choice:
> each atom has a menu of anchors with different requirement sets and a
> prior over whether its contexts share one unit. Give the optimal anchors
> and the value of the transfer experiments of note 20 R1 for this
> decision. (c) Combine with note 17 Q4: the common DAG is revised for everyone
> as data arrives; give the exploration rule and its price against knowing the
> gates.

**Withdrawn, 2026-11-25:** part (c), and the framing "before there is
data", no longer apply. The DAG is fixed up front from content analysis and
is never revised from learner data
([decision](../../decisions.md#2026-11-25-the-dag-is-fixed-up-front-from-content-analysis)).
The open form of this question is [note 33](33-open-problem-content-blind-pricing.md).

Partial results: (a) with independent priors and a tree of candidate
edges; (a) for one edge, giving the threshold explicitly.

**What it decides.** What the day-one DAG is, and that it is chosen by
cost, not copied from the source's order.

### T3. A step-typing rule for proofs

**Trial.** Side-angle-side is used for the third side in one proof, for the
angles in another and for the areas in a third; in Pappus's proof of I.5 it
is applied to a triangle and itself. I.41 is applied to squares, which are
parallelograms. The proof idea of I.47 can be written as "draw the parallel
through A" (specific) or "to compare a square with a rectangle, relate both
to triangles on a common base between the same parallels" (general).

**Issue.** §7.3 types two step instances as one step when their schemas
generalize to a common one, using the least general generalization
(Plotkin 1970). But any two first-order schemas have a least general
generalization; if their conclusions have different head symbols it is a
bare variable, which merges everything. So the rule as written never
separates two instances and needs a stopping criterion. Two more choices
appear: (i) an instance that is a specialization of a type (a square used
where a parallelogram is required, a triangle matched with itself) belongs
to the general type and to a narrower one, and the rule must pick; (ii) the
lgg of a type changes when a new instance is added, so step types, and so
atoms, can change as the bank grows, and possibly depend on the order in
which instances are processed. Note 18 Q9 says no domain-only rule can be
certified correct; the question here is which rules have the basic
properties a rule must have, so that the candidates P hands to note 20's
transfer tests are well defined.

> **T3.** (a) Give a typing rule (for instance anti-unification constrained
> to preserve the conclusion's predicate and the multiset of premise
> predicates) and prove or refute that it is (i) invariant under relabelling
> of points and under the symmetries of a configuration, (ii) independent of
> the order instances are processed, and (iii) stable under bank growth:
> adding instances only merges classes, never moves an existing instance to
> another class. If no rule has all three, give the impossibility and the
> best pair. (b) For specializations, the typing is a choice in a lattice of
> generality. Under the R1 cost model of note 20 (certifying an atom costs
> order n_a experiments over its n_a contexts) and a prior on which
> generality learners use, give the typing that minimizes expected
> certification plus teaching cost. (c) [Empirical] For decisions, compare
> the specific and the general grain by transfer: does practising a proof
> idea in one proposition transfer to a new problem that needs the same
> general heuristic and none of the specific steps? The general grain
> predicts transfer, the specific grain predicts none.

Partial results: (a)(iii) alone; (c) for one heuristic.

**What it decides.** Whether P's candidate atoms are a function of the
traces at all, and the grain at which decisions enter the graph.

### T4. Moves that can be derived from other moves

**Trial.** Once I.1 is proved, constructing an equilateral triangle can be
one step or five. Once I.5 is proved, citing it can be replaced by
re-proving it inline. The same holds for every construction and theorem
in Book I that is used later.

**Proposition T4a.** [Derived] Let move m be derivable: every application of
m can be replaced by a sequence of other allowed moves with the same
effect. Then every problem solvable with m is solvable without it, so no
item graded only on correctness requires m, and under a gate that accepts
any correct method (note 20 R3) the atom "use m" has no anchor whose every
accepted solution contains it. *Proof.* Expand each use of m. ∎

A pass can still be statistical evidence for the move. Note 22 T4 gives
an example in which knowing the macro doubles the probability of passing.

This is note 20 R3's "an unrestricted committed bank with no method-forcing
operation cannot identify an unused alternative", with the alternative
always present: in a deductive subject, every lemma and every derived
construction has an inline alternative. The learner who cannot use the
lemma is not wrong, only slow, which is what Anthony's "wasted moves and
time spent against mastery" measures.

> **T4.** (a) Let an item carry a budget b on moves (or time). Call m
> necessary for q at budget b if every solution within b uses m. Give the
> least budget making m necessary in terms of the shortest solutions with
> and without m, and the response law with a budget (success needs the
> atoms of some solution within b recalled, plus execution within the
> time). State which results of notes 17 to 20 carry over when correctness
> is replaced by correctness within budget. (b) The alternative is to
> remove the expansion from the move set (offer the cited result but not
> the compass in that item). Compare the two designs by the information
> per item about "use m" and by what each certifies about D. (c)
> [Empirical] Production compilation (Anderson 1982) predicts that
> practising the expansion trains the compiled move and not the reverse.
> Measure both directions of transfer between "do the construction step by
> step" and "use it as one move".

Partial results: (a) for a single macro over a fixed move set; (c) for one
construction.

**What it decides.** How a gate certifies the use of a result, and whether
fluency is part of mastery in the graph rather than a separate statistic.

### T5. The interface defines the trace

**Trial.** Section 1.5. In lesson mode, the learner never decides which
drags are legal; in test mode they must. The prototype computes
intersections, so diagram reading is in no trace. A proof card bundles
several step types in one drag.

**Issue.** Brainstorm 06 already states the rule "a move whose result the
interface computes is not tested by that problem". The consequence for P is
that τ is a property of the pair (problem, interface), and the lesson and
test interfaces differ. Theorem 4 needs every atom of a gate item to be
taught in some stage; with τ_lesson ≠ τ_test that can fail without any
trace being wrong.

> **T5.** (a) For interfaces I with computed-step sets C_I, write
> τ_I(q) = τ(q) \ C_I. State the condition under which Theorems 4 and 5
> hold when stages are taught in interface L and gated in interface G
> (at least: every atom in τ_G of a gate item lies in τ_L of some stage
> problem), and say whether the dragging prototypes meet it. The expected
> answer is no for legality, with the repair of ending each stage in test
> mode; the question is whether that is sufficient. (b) [Empirical] Does
> practice in which σ is computed or previewed transfer to performing σ?
> This is T1(b) for interface-computed steps. (c) If one gesture performs
> several step types that learners acquire separately, the stage teaching
> it is a leap that a gesture-grain trace cannot see. Give a test, from
> transfer data, that the gesture vocabulary refines the learner's units,
> and its cost with note 20 R1's design.

Partial results: (a) alone; (b) for previews of legal moves.

**What it decides.** Which interface choices are safe for the guarantees,
and whether lesson mode and test mode can stay as designed.

### T6. Traces that depend on what the learner already has

**Trial.** A learner who has the equilateral-triangle tool, or who knows
I.5, solves later problems with different steps from one who does not.
The choice of which result to apply next is a choice among the results
already learned, a set that grows from a few to about forty-eight.

**Issue.** Hypothesis (T) gives one trace per problem. Here the trace of q
depends on the learner's repertoire S, and the step type of a decision
("choose side-angle-side here") depends on which alternatives S contains.
Adding a result can create new decision steps for problems already
mastered, and can lower success on them (interference, which notes 16 and
19 assume absent).

> **T6.** (a) Define τ(q | S) for repertoire S, with traces monotone in the
> sense that more moves never lengthen the shortest solution. Extend
> inseparability, anchors and accessibility to this setting and state
> which of Theorems 1, 3 and 4 survive. (b) In a learner model where the
> choice of move is a learned classifier over problem features (one
> applicability condition per move, or one discrimination per confusable
> pair), give the conditions under which the decision units are one per
> move rather than one per pair, and the number of anchor problems each
> case needs. (c) [Empirical] Test for interference: does learning a new
> result lower calibrated success on decisions that were already mastered?
> Note 18's two-sided disjoint-pair test applies; the question is the
> sign.

Partial results: (b) for two moves with one feature each; (a) for tool
unlocks only.

**What it decides.** Whether "recognizing when a move applies" is a fixed
set of atoms or must be re-taught as the repertoire grows, and whether
interleaved review must be scheduled for discrimination.

### T7. What the domain of a deductive subject is

**Trial.** Section 1.1. D_use, D_reproduce and D_rider have different Σ_D.
D_reproduce contains, for each proposition, its proof idea: a decision used
in that proof alone. These atoms exist only because the proposition is in
D; they are memorized proofs, a named proposition reappearing as an atom.
D_rider asks for proofs nobody has written, found by search.

**Issue.** Theorem 4 (completeness) covers supp D. If D includes problems
not yet seen, every new problem may have a nonempty integrative set never
taught, unless decisions are typed at a general enough grain that finitely
many atoms cover all of them. And for a problem solved by search, knowing
every atom of the eventual proof does not imply finding it: the
conjunctive law ∏ R_u describes executing a known plan, not finding one.

> **T7.** (a) [Computational] For a generator of new problems in the
> subject (for instance random constructions with deductive closure and
> traceback, as AlphaGeometry generates training theorems; Trinh et al.
> 2024), measure the number of distinct decision types under a T3 typing
> rule as the bank grows. Saturation means a finite Σ_D and a completeness
> guarantee is possible; growth means it is not. (b) Give a response law
> for problems solved by search, for instance success when a search over
> the recalled moves and heuristics finds a proof within budget, and state
> what replaces Theorem 4 under it. (c) For proof problems, the allowed
> citations and tools are part of the problem. Show that, in P, the logical
> dependency graph enters only through this legality constraint, and give
> the condition under which two foundations proving the same theorems
> yield the same atoms.

Partial results: (a) on a small generator; (c) alone.

**What it decides.** Whether a subject whose target is "prove new things"
can have a completeness guarantee, and how a target such as
D_reproduce, which adds memorization atoms, should be weighed against
D_rider.

### T8. Long items and evidence from each move

**Trial.** The I.47 trace has about twenty step instances, several types
used more than once. The dragging interface records every move, including
wasted ones.

**Issue.** The response law counts each atom once and puts everything else
in a per-item slip s_q. If execution can fail at each use, a learner with
every atom mastered and a one-percent error per use passes a
forty-instance proof about 67% of the time, so a 95% lesson or gate target
is unattainable at full mastery on long items. And a move log is many
observations per item, while the theory's tests (note 17 Q3) count one bit.

> **T8.** (a) [Empirical, then mathematical] Test whether multiplicity
> matters beyond s_q: compare items that differ only in how many times one
> mastered atom is used. If it does, give the response law with per-use
> error and restate Theorem 4 and the pass target for it (per stage, per
> move, or per item). (b) Give the likelihood of a move log under the atom
> model when the interface flags an illegal or wasted move and the learner
> continues, the information per item compared with the binary outcome,
> and whether wasted moves localize the unmastered decision atom at lower
> cost than note 20 R7's order n log n. (c) Say under what model time per
> move is a function of an atom's memory state (retrieval latency), so
> that "time against mastery" estimates recall.

Partial results: (a) the experiment alone; (b) for a single decision atom.

**What it decides.** Pass targets for long items, and whether the move
logs the interface already records sharpen gates and diagnosis.

### T9. When a construction is correct, and what a case is

**Trial.** Euclid proves I.2 for one position of the point; Proclus lists
others, where the extensions and the chosen intersection differ. A
learner's recorded construction refers to "the intersection C"; when the
givens move, two circle intersections can swap, so replay on fresh givens
must decide which one the move meant.

**Issue.** ✓ for constructions is replay on fresh givens, which needs a
distribution over givens and a semantics for branch choices. Cases look
like decision steps (which extension, which intersection) whose settling
feature is the configuration, so they are candidate atoms, and separability
for them is a question about real configurations: note 20 R6's
value-dependent case.

> **T9.** (a) Define a construction as a straight-line program over points
> with branch selectors at intersections, and correctness on a givens
> distribution G as correctness G-almost everywhere. Give the decision
> procedure and its complexity for a fixed program (first-order over the
> reals, so decidable by Tarski's method; the question is the cost and the
> form of a certificate), and the number of random replays that bounds the
> failure probability below ε, as in note 20 R6's sampling bound. (b) Give
> a branch semantics under which replay is well defined (for instance
> selection by orientation relative to named points) and show it is
> invariant under continuous motion away from tangencies. (c) For
> construction steps whose occurrence depends on the configuration,
> decide whether two steps are separable over all configurations, with its
> complexity.

Partial results: (a) for constructions with only circle–circle
intersections; (b) alone.

**What it decides.** The checker for every construction item, and whether
cases enter the graph as atoms.

### T10. Recognition that gets harder by degrees

**Trial.** Finding the two congruent triangles in I.47 is harder than
finding them in a figure with only two triangles. The same move is
recognized at many levels of clutter.

**Issue.** Atoms are Boolean and the transfer kernel T = M Γ Mᵀ is
symmetric. If practice on the crowded figure helps on the bare one more
than the reverse, as is often found for hard and easy variants, no
incidence matrix fits, and the difference is not item difficulty either,
since slip and guess are calibrated out. Note 20 R3 shows asymmetric
kernels arise when practice exercises different units than the probe
requires; graded recognition may be such a case.

> **T10.** (a) [Empirical] For one move at two or three clutter levels,
> measure both directions of transfer with note 18's design. Symmetric
> transfer is consistent with "clutter is one extra atom"; asymmetric
> transfer rejects every Boolean Gram model. (b) If asymmetric, give the
> smallest extension that fits (a practice incidence different from the
> requirement incidence, T = M Γ Nᵀ, or graded atoms with thresholds),
> its identification conditions with anchors, and what it does to the
> one-atom chain of Theorem 3.

Partial results: (a) alone.

**What it decides.** Whether recognition units can be atoms at all, or
need a graded model.

### Not asked

- **Whether Euclid's order is a good breakdown.** It is one candidate;
  T2 decides the shipped edges by cost, and note 18 Q9's whole-matrix test
  judges any candidate against data.
- **The base repertoire for Book I.** Note 20 R4 already gives the rule.

## 3. What the procedure handled

- **Citation is not prerequisite.** "Apply side-angle-side" and "prove
  side-angle-side" are different step types with different anchors. At no
  point did P need the proof of I.4 before its use. The logical dependency
  graph entered only as the legality constraint on proof problems (T7c).
- **Named propositions dissolved.** Each proposition became between a few
  and about twenty step types, most shared with other propositions. What
  remained specific to one proposition was its proof idea, which is an atom
  only if D asks for reproduction (T7).
- **The decomposition decision.** The area theorems (I.35 onward) prove
  figures equal by adding and removing pieces. The trace has a decision to
  decompose the figure into overlapping parts, the same unit the geometry
  area case in §7.1 found by data. P found it from traces.
- **Combining moves** is covered by integrative sets (Proposition 9c): the
  plan of a composite proof is the integrative part of its trace.

## 4. A design conflict the trial surfaced, now settled

[Decisions, 2026-11-23](../../decisions.md) fix an authored town layout with a
building per topic. Note 20 R2 (§7.8 item 2) says the bounded-price design
is shared one-atom stages with topics grouped *per player*. A fixed layout
fixes topics for everyone.

**Settled (Anthony, 2026-11-24):** the DAG is built in advance and is the
same for every player; what varies between players is only their
competency frontier on it. Topics are therefore fixed for everyone, and the
price is the one note 20 already gives for topics fixed before a player's
speed is known: review overhead returns, with sharp price
max{F_n(c₀, a+I+E), F_n(b₀, H)}. Per-player topic grouping is off the
table. None of T1 to T10 assumed per-player topics; where they speak of
the shipped DAG (T2), it is this one common DAG.

## References

- Anderson, J. R. (1982). Acquisition of cognitive skill. *Psychological
  Review* 89(4), 369–406. (Knowledge compilation.)
- Avigad, J., Dean, E. & Mumma, J. (2009). A formal system for Euclid's
  *Elements*. *Review of Symbolic Logic* 2(4), 700–768. (Which
  diagrammatic inferences Euclid leaves implicit.)
- Heath, T. L. (1908). *The Thirteen Books of Euclid's Elements*, vol. 1.
  Cambridge University Press. (Proclus's cases and Pappus's proof of I.5
  are in Heath's commentary.)
- Plotkin, G. D. (1970). A note on inductive generalization. *Machine
  Intelligence* 5.
- Renkl, A. & Atkinson, R. K. (2003). Structuring the transition from
  example study to problem solving in cognitive skill acquisition: a
  cognitive load perspective. *Educational Psychologist* 38(1), 15–22.
  (Forward and backward fading of worked examples.)
- Tarski, A. (1951). *A Decision Method for Elementary Algebra and
  Geometry*. University of California Press.
- Trinh, T. H., Wu, Y., Le, Q. V., He, H. & Luong, T. (2024). Solving
  olympiad geometry without human demonstrations. *Nature* 625, 476–482.
- Our notes: [15](../15-skill-structure-formulation.md) (procedure),
  [17](17-skill-structure-resolution.md), [18](18-skill-atoms-and-granularity.md),
  [19](19-open-problem-construction-ambiguity.md),
  [20](20-construction-ambiguity-resolution.md); brainstorm
  [06](../../brainstorm/06-declarative-dragging-for-skill-tests.md).
