# Open problem: the choices left in building a skill graph

Sixth research ask, 2026-11-24. Notes [17](17-skill-structure-resolution.md)
and [18](18-skill-atoms-and-granularity.md) answered the questions in
[16](16-open-problem-skill-structure.md). Note
[15 §7](../15-skill-structure-formulation.md#7-identifying-the-skills-and-their-grain)
now has a procedure for building a skill graph from worked solutions, with
theorems that rule out the common failure modes under five named
hypotheses. This ask covers the choices that procedure still leaves open:
places where two careful people following it could still build different
graphs, or where a hypothesis has no test that is cheap enough to use. It is
self-contained; section 1 restates what is needed.

**Resolution.** [Note 20 gives the proofs and counterexamples for R1–R7](20-construction-ambiguity-resolution.md).

**What we're asking for.** As before: the strongest complete result on a
well-defined problem, stated first, with partial results listed as
fallbacks. Negative results (impossibility, lower bounds, counterexamples)
are as useful as constructions when they are tight or come with the
matching construction. If a question is badly posed, a better formulation
with a reason is a result.

## 1. Setting

### 1.1 Domain, traces, atoms

- **Domain.** A problem space 𝒬, a target distribution D on 𝒬, and a
  correctness checker. 𝒬 includes practice problems outside the support of
  D.
- **Traces.** A solver assigns each problem q a worked solution, a finite
  sequence of steps, each an instance of a step type in a set Σ. A step is
  an operation or a decision (choosing between methods, with the problem
  feature that settles the choice). τ(q) ⊆ Σ is the set of step types in
  q's solution. Step instances from different problems are assigned to a
  common type by a stated rule, for instance anti-unification of their
  premise–conclusion schemas.
- **Base repertoire.** B ⊆ Σ, the step types the learners already execute
  reliably.
- **Atoms.** Σ_D is the set of step types, outside B, used by problems in
  the support of D. Two of them are *inseparable* if every problem in 𝒬
  that uses one uses the other. Atoms are the inseparability classes; A(q)
  is the set of atoms in q's solution, and M is the Boolean problem × atom
  incidence.
- **Anchors.** An anchor of atom a is a problem whose atom set is {a} plus
  atoms earlier in some order.
- **Accessibility.** The family 𝓕 = {A(q) : q ∈ 𝒬} is *accessible* if every
  nonempty F ∈ 𝓕 has an atom a with F \ {a} ∈ 𝓕 (the learning-space
  smoothness axiom). Under accessibility, every atom set is reached by
  adding one atom at a time.

### 1.2 Learners and the transfer kernel

Learners follow the component model of note 16 §1: each atom u has recall
R_u, a problem is answered correctly with probability
g_q + (1 − s_q − g_q) ∏_{u∈K(q)} R_u, and practising q is a retrieval event
for every u ∈ K(q). The identical-elements hypothesis is K(q) = A(q).

The **transfer kernel** T(r → q) is the change in log calibrated success
log w_q, w_q = (p_q − g_q)/(1 − s_q − g_q), at a fixed later time, caused by
one practice of r against a time-matched control, averaged over a reference
law of learner states. When updates depend only on the exercised atom's
state, T = M Γ Mᵀ with Γ ≥ 0 diagonal (note 18, Q9). Each entry is measured
by randomized practice-then-probe experiments on fresh learners, with a
known sampling bound (note 18, Q8).

### 1.3 What is known

- **Anchors give uniqueness.** If every atom has an anchor (order unknown),
  the Boolean factorization of T is unique among all positive
  representations and is recovered by a peeling algorithm in O(k m²)
  operations, with an explicit noise threshold (note 18, Q8).
- **Detecting a split in one node** of k problems at gap Δ costs
  Θ(k Δ⁻² log(1/δ)) practice–probe experiments, and pooled learning curves
  can have zero power (note 18, Q7(b)).
- **Whole-matrix test.** A proposed incidence M is tested by the distance
  from the estimated T to the cone {M diag(x) Mᵀ : x ≥ 0}, a linear program,
  with explicit size and power (note 18, Q9).
- **No domain-only certificate.** No function of domain texts, checked
  solutions and traces can decide whether learners share a step across two
  contexts or learn it separately in each; two correct solvers, one with a
  shared rule and one with context-specific copies, see the same domain
  data (note 18, Q9).
- **Packaging.** Given measured stage successes and costs, optimal stages
  and topics are a shortest path; one-atom stages are within a bounded
  factor of each learner's optimum under bounded overhead ratios; but no
  common catalog is within a constant factor of every learner's optimum when
  learners differ and topics carry review overhead, with a price that can
  grow linearly in the number of atoms (note 18, Q7(c)).
- **Gates.** Item requirements and lesson gates are identified separately by
  paired-delay experiments (note 17, Q1).

## 2. Questions, most valuable first

### R1. Certifying step identity at least cost

The procedure produces a candidate incidence M̂ from traces, with no
learner data. By the last result in §1.3, whether a candidate atom is one
unit or several context-specific copies can only be settled by transfer.
Measuring all of T costs Θ(m²) experiment cells. We want the least that
suffices.

**Alternatives.** Let 𝒜(M̂) be the incidences obtainable from M̂ by (i)
splitting a candidate atom a into copies, each used by a block of a
partition of the problems that use a, and (ii) merging candidate atoms. Each
atom of every alternative has gain at least g_* > 0.

> **R1.** (a) Give matching upper and lower bounds on the expected number
> of practice–probe experiments needed to decide, with error at most δ,
> whether the true incidence is M̂ or which member of 𝒜(M̂) it is. Give the
> design: which pairs (r, q) to measure, adaptively. (b) Do the same with a
> prior: the proposer gives, for each pair of step instances assigned to
> one type, a probability that they are the same unit, and the cost is
> averaged over that prior. (c) Say how the cost depends on the choice of
> probe problems: anchors isolate one atom, while composite problems mix
> several.

We expect (a) to be of order Σ_a n_a · g_*⁻² log(1/δ), where n_a is the
number of contexts (anchor-like problem types) in which atom a occurs, by
analogy with the node test in §1.3, and expect anchors to be the optimal
probes. The answer decides whether certifying a graph costs experiments in
proportion to its atoms and contexts or to the square of its problems.

Partial results, in decreasing order of value: (a) for exact anchors and
splits only; (a) for a single atom with n contexts; (b) with independent
pair priors.

### R2. Shared stages, personal topics

The no-common-catalog result in §1.3 comes from topics: a pass target that
forces slow learners into one-atom topics makes fast learners pay per-topic
review overhead many times over. A game can share the stages, which are
content, and let each player's topics, which are groupings of stages for
lessons and review, differ.

Use the checkpoint model of note 18 Q7(c): stage first-try success s_x(B),
attempt cap L, within-cap success u_x(B) = 1 − (1 − s_x(B))^L, costs
a, c_i, I, E, D, review costs H and b_i, review deadlines h_{xi}, and a
lesson pass target τ.

> **R2.** Let a catalog be a common partition of the atom order into
> stages, plus, for each learner type x, a grouping of those stages into
> topics feasible for x. (a) Bound the worst-case ratio, over types, of the
> best such catalog's cost to each type's own optimum, in terms of the
> overhead ratios alone, independent of the number of atoms and the range
> of types. Show the bound is sharp. (b) If no such bound exists, give the
> tight dependence and the instance that forces it. (c) Give the price
> when each learner's topic grouping must be chosen online, before their
> type is known, and revised from their pass/fail history.

We expect a bound of the form max{1 + (a + I + D)/c₀, …} with no review
term, since one-atom common stages carry only stage overhead and topic
grouping can then match each type's review schedule. A bound settles the
remaining packaging ambiguity: stages fixed and fine, topics per player.

Partial results: (a) for two types; (a) with equal deadlines; (c) for
known type families.

### R3. Problems with more than one method

Every result so far assumes one method per problem. Several of note 18's
counterexamples turn on this, and real learners use different methods.

**Model.** Each problem q has a finite set of methods μ, each with an atom
set A_μ(q). Two response laws are of interest: (i) *committed*: each learner
type uses a fixed method on each problem, chosen by a method profile π, and
is correct with the conjunctive probability for that method's atoms;
(ii) *disjunctive*: correct if some method's atoms are all recalled, as in
competence-based knowledge space theory (Heller et al. 2015) and learning
spaces that are antimatroids rather than quasi-orders.

> **R3.** (a) Characterize the transfer kernels each law produces. Under
> (i) we expect a mixture T = Σ_π w_π M_π Γ M_πᵀ over method profiles. Give
> conditions, analogous to anchors, under which the profiles, their
> weights and the incidences are identified, and an algorithm. (b) Extend
> the construction procedure: define atoms over the union of all methods'
> steps, state when they are unique, and state what replaces the no-leaps
> and completeness theorems. (c) Say whether a mastery gate can certify
> "can solve q by some method" without testing every method, and its cost.

Partial results: (a) for two methods on one problem; (a) under (i) with a
known profile set; (b) in the deterministic static case.

### R4. The base repertoire

B is the one free input. One fact is immediate: inseparability does not
depend on B, so removing steps from B leaves the classes among the old steps
unchanged and only adds steps, either as new atoms or into existing ones.
What is open is what that does to everything downstream, and how to choose
B.

> **R4.** (a) Bound how a one-step error in B changes the graph: the number
> of anchors, minimal-pair gaps, accessibility violations and stages
> affected, and whether the change is local (confined to problems using the
> step). (b) Give the cost of identifying B from placement data: the
> experiments needed to decide, for each candidate step, whether the
> population executes it with recall at least r₀, with matching bounds.
> (c) For a population whose members have different base repertoires, give
> the optimal common B, trading teaching steps some learners already know
> against omitting steps others don't, and its price relative to
> per-learner graphs.

Partial results: (a) alone; (b) for steps that each have an anchor
problem.

### R5. Repairing accessibility

Without accessibility, a jump between two atom sets may be impossible to
split into one-atom steps (note 18's counterexample: ∅, {a}, {a,b}, {c},
{a,b,c}). The procedure then has to add problems or accept a leap.

> **R5.** Given the realized family 𝓕 and the family 𝓡 ⊇ 𝓕 of atom sets
> that some problem in 𝒬 could have, (a) give the complexity of finding a
> smallest 𝓖 ⊆ 𝓡 with 𝓕 ∪ 𝓖 accessible, with an approximation algorithm
> if it is hard; (b) characterize when no accessible completion exists
> within 𝓡; (c) in that case give the minimum total leap size (sum over
> unavoidable multi-atom steps of their sizes, or the cost from the step
> size model) and an algorithm achieving it.

We expect (a) to be NP-hard in general, by analogy with Steiner problems on
the hypercube, and tractable when 𝓡 is closed under union.

### R6. Certifying that two steps cannot be separated

Merging two steps into one atom requires showing that no problem in 𝒬 uses
one without the other. A failed search is not a proof.

> **R6.** (a) For problems generated by a context-free grammar whose traces
> are the productions used, give the complexity of deciding separability of
> two productions (we expect polynomial time: delete one production and
> test whether the other is still useful), and the form of a certificate.
> (b) Extend to solvers whose decisions depend on values in the problem
> (attribute grammars, or decisions that test digits or signs), where
> separability may need constraint solving. Give the decidable classes and
> the complexity. (c) For a sampling generator, give conditions under which
> "no separator in N samples" certifies that separators have probability at
> most ε, uniformly over the step pairs.

Partial results: (a) alone; (c) alone.

### R7. Locating a missing step

The whole-matrix test rejects a proposed incidence without saying what is
wrong. The common error is a step missing from some traces (experts omit
decision steps), which shows up as an integrative atom or an unexpected
transfer.

> **R7.** Define the edits to an incidence: add an atom to some rows, remove
> one from some rows, split a column, merge two columns. Given an estimated
> T and a rejected M̂, (a) give conditions under which the smallest edit
> making M̂ consistent with T is unique, (b) give an algorithm and its
> sample cost for finding it, compared with the cost of rejection alone,
> and (c) give the experiments that best localize the error adaptively.

Partial results: (a) for a single missing atom in an anchored incidence;
(b) for exact T.

### Not asked

- **Gate edges.** Settled by the paired-delay experiment (note 17, Q1).
- **Negative transfer and interference.** Still assumed absent.

## 3. What the answers would decide

- **R1** decides what certifying a graph costs in learner data, and so how
  much of the graph can be trusted before a large player base exists.
- **R2** decides whether topic size stops being a design choice: if shared
  stages with personal topics have a bounded price, the game regroups per
  player.
- **R3** decides whether the procedure applies to content where learners
  use different methods, which is most content beyond drill.
- **R4** decides how to choose the one free input, and how bad an error in
  it is.
- **R5** decides when "no leaps" can be achieved and what to do when it
  cannot.
- **R6** decides when the merging step of the procedure can be certified
  rather than assumed.
- **R7** decides whether a rejected graph can be repaired by data, rather
  than rebuilt by judgment.

## References

- Falmagne, J.-C. & Doignon, J.-P. (2011). *Learning Spaces*. Springer.
- Heller, J., Stefanutti, L., Anselmi, P. & Robusto, E. (2015). On the
  link between cognitive diagnostic models and knowledge space theory.
  *Psychometrika* 80. (Competence-based knowledge space theory.)
- Plotkin, G. D. (1970). A note on inductive generalization. *Machine
  Intelligence* 5.
- Singley, M. K. & Anderson, J. R. (1989). *The Transfer of Cognitive
  Skill*. Harvard University Press.
- Our notes: [15](../15-skill-structure-formulation.md) (model and procedure),
  [16](16-open-problem-skill-structure.md) (previous questions),
  [17](17-skill-structure-resolution.md) and
  [18](18-skill-atoms-and-granularity.md) (their answers).
