# Open problem: an objective theory of skill breakdowns and test problems

Fifth research ask, 2026-11-24. The earlier asks (02, 04, 06, 11) took the
skill graph as given and asked how to schedule lessons and reviews on it, and
how to price them. This one asks where the graph comes from: what makes one
breakdown of a skill into components better than another, what makes a
problem a good test of a component, and what process for building and
extending the graph provably gets it right. It is self-contained. The
reasoning behind it, and a longer literature map, are in
[15-skill-structure-formulation.md](../15-skill-structure-formulation.md).

[Resolution of Q1–Q6 on identifying and building a breakdown](17-skill-structure-resolution.md) · [Resolution of Q7–Q9 on skill atoms, lesson size and solution traces](18-skill-atoms-and-granularity.md) · [Follow-up questions on the construction procedure](19-open-problem-construction-ambiguity.md)

## Summary

An adaptive mastery-learning system needs a prerequisite graph (a DAG) of
topics, and for each topic a bank of problems. Today both are written by
experts or, increasingly, by language models, following natural-language
guidance ("one new idea per topic", "an edge needs a step where the
prerequisite is executed", "a test item should exercise every component").
The results are inconsistent: the same model asked the same question on
different days gives different graphs, and experts building structures for
the same items disagree substantially (Kambouri et al. 1994).

We want the criteria themselves to be mathematical, so that two breakdowns
can be compared without reading their descriptions, and so that a process
for building the graph can be shown to converge to the right one. Section 1
gives a concrete learner model in which a breakdown is a set of predictions,
not a set of names. Section 2 lists what is easy to show in that model,
including two facts that shape everything else: test scores taken at one
time cannot distinguish "A is executed inside B" from "A is learned before
B", and a system that gates lessons on its graph never collects data that
could refute a gate edge. Section 3 asks six questions, most valuable first.
Question 7, added after the first six were written, asks the prior
question of what the skills are in the first place, and at what grain. In
value it comes right after Q1. An addendum to Q7 corrects two of its definitions and adds
Q8 and Q9, on recovering the units from transfer data and on building them
from solution traces before any data.

**What we're asking for.** Earlier rounds taught us that the useful answer
is the strongest complete result on a well-defined problem, not the one most
likely to be easy. Each question states the full result first; partial
results are listed after it as fallbacks, not as the target. Negative
results (non-identifiability, impossibility, lower bounds) are as useful as
constructions, provided they are tight or come with the matching
construction. If you find the model itself is the wrong formalization of
the question in the title, a better formalization with a proof of why is a
result we want.

## Why this problem

- **Psychometrics has sharp identifiability theory, but static.** For
  conjunctive diagnosis models (DINA), necessary and sufficient conditions
  for identifying the skill profile distribution and the Q-matrix are known
  (Chen, Liu, Xu & Ying 2015; Gu & Xu 2019, 2021), and there is work on
  attribute hierarchies (Gu & Xu 2023). These theorems assume one test
  session. Our learners forget, and practice on one problem refreshes the
  components it uses.
- **Knowledge space theory has canonical objects, but deterministic.** A
  finite knowledge space has a unique base; a closure system has a unique
  minimum implication basis (Guigues & Duquenne 1986); minimal skill maps are
  unique up to relabeling (Doignon 1994). With slips, guesses and forgetting,
  identifiability fails in known ways (Spoto, Stefanutti & Vidotto 2012;
  Heller 2017), and the canonical objects lose their meaning.
- **Data-driven component discovery works, without guarantees.** Learning
  Factors Analysis searches splits and merges scored by model fit (Cen,
  Koedinger & Junker 2006), and component models found this way have
  improved tutors in controlled studies (Liu & Koedinger 2017). Nothing says
  the search converges, or to what.
- **Generating problems from a graph fixes their content.** Recent work
  generates training problems as paths in a knowledge graph, so each
  problem's set of primitives is known by construction, and trains models
  that generalize from short paths to longer ones (Dedhia, Kansal & Jha
  2025; Kansal & Jha 2026). Those graphs are validated for factual accuracy
  (Belova et al. 2025), which is a different question from whether their
  primitives are what *people* learn and forget separately.

The gap is a theory that joins these: a dynamic learner model in which the
breakdown is identifiable, a canonical "best" breakdown, and the complexity
of reaching it from cheap but biased proposals plus learner data.

## 1. Model

### 1.1 Problems, components, learners

- **Components.** A finite set U, |U| = N.
- **Problems.** A finite bank 𝒬. Each problem q has a component set
  K(q) ⊆ U, a slip s_q and a guess g_q with s_q + g_q < 1. A topic is a set
  of problems; it plays no role in the model beyond that.
- **Gates.** Each component u has a gate set G(u) ⊆ U \ {u}. The relation
  v ∈ G(u) is acyclic.
- **Learner state.** For each component, a learned flag ℓ_u ∈ {0, 1} and a
  memory state x_u = (S_u, e_u): stability S_u > 0 and days since last
  retrieval e_u. Recall is R_u = ℓ_u · f(e_u / S_u), with f continuous,
  strictly decreasing, f(0) = 1.
- **Actions.** Each day the teaching policy chooses lessons and problems.
  - A **lesson** on an unlearned u succeeds with probability
    ρ_u ∏_{v∈G(u)} R_v, ρ_u ∈ (0, 1]. Success sets ℓ_u = 1, S_u = S₀, e_u = 0.
    (A strictly positive gate: lessons can succeed with rusty prerequisites,
    just less often.)
  - A **problem** q yields an observation Y_q ∈ {0, 1} with
    P(Y_q = 1) = g_q + (1 − s_q − g_q) ∏_{u∈K(q)} R_u.
    It is a retrieval event on every u ∈ K(q) that has been learned: each
    such u independently succeeds with probability R_u, and its stability
    updates by S ← S·G(R, S) on success and S ← S·H(R, S) on failure, with
    e ← 0.
- **Memory law (Assumption M).** G ≥ 1, H ≤ 1; G nonincreasing in R and in
  S. Two concrete families: (i) exponential, f(x) = 2^(−x), G ≡ g, H ≡ h;
  (ii) FSRS-4.5 with difficulty fixed and stability capped (as in our
  earlier asks).
- **Population.** Learners are i.i.d. draws of per-learner parameters
  θ (a multiplier on stability gains and ρ) from a prior with full support
  on a compact set. A teaching policy π, possibly randomized, maps each
  learner's past observations to actions.
- **Data.** The trajectories (actions, observations, times) of n learners
  under π.

**Polytomous extension (optional).** Instead of Y_q ∈ {0, 1}, the learner's
answer falls into categories, one correct and several wrong; each wrong
category c has a likelihood depending on which components failed (an "error
map"). Results that use this extension should say so.

### 1.2 A breakdown

A **breakdown** is 𝔅 = (U, K, G, ρ, s, g, memory parameters). The natural
language that people attach to components and topics is not part of 𝔅, and
no criterion below depends on it. Two breakdowns are **equivalent** if they
induce the same law of trajectories under every policy.

Two named relations between components, which practitioners distinguish
and which this model makes exact:

- **Component edge** A → B: A ∈ K(q) for (some or all of) the problems that
  test B. Practising B then practises A.
- **Gate edge** A ⇢ B: A ∈ G(B). Learning B needs A, but practising B need
  not exercise A.

### 1.3 The objective that decisions are measured by

For decision-based questions (Q2, Q4) use the scheduler objective from our
earlier asks: maximize E Σ_t β^t Σ_{u} v_u R_u(t), β ∈ (0, 1), under a daily
time budget, where lessons and problems have known time costs. The
**decision loss** of a breakdown 𝔅′ against the truth 𝔅 is
V*(𝔅) − V(π_{𝔅′}; 𝔅): the value lost by running, in the true model, the
policy that is optimal for 𝔅′.

## 2. What we already know

Short proofs are in [note 15](../15-skill-structure-formulation.md) §3–§4.

**Fact 1 (one-time data hides component edges).** If every learner with B
learned has A learned, and recall is 0 or 1 at the moment of testing, then
problems with K(q) = {B} and K(q) = {A, B} have the same response law. So
static data cannot separate a component edge from a gate edge, or a gate
edge from no edge. It also means the "identity submatrix" condition of the
DINA theorems cannot hold for B when every B problem executes A.

**Fact 2 (forgetting reveals them).** In the dynamic model the two
Q-rows differ whenever, with positive probability, R_B > 0 and R_A < 1.
Signatures: success on B drops when A goes unpractised; practising B slows
A's decay.

**Fact 3 (gated edges seal themselves).** If π never teaches B while some
A ∈ G(B) is unlearned or rusty, then the data depend on whether A ∈ G(B)
only through the lesson success factor R_A, which π keeps near 1; in the
limit where A is always fresh when B is taught, the law of the data does
not depend on whether A ∈ G(B) at all. Likewise, the observed "A before B"
order (the knowledge-space surmise relation) is then an artifact of π.

**Fact 4 (asymmetric edge decision).** If a false edge costs c₊ and a missed
edge c₋, the Bayes rule adds an edge iff its posterior exceeds
c₊ / (c₊ + c₋).

**Fact 5 (fan-in).** A lesson with k gate components at recall r succeeds
with probability ρ r^k, and a failure's blame is spread over k + 1 suspects.

**Fact 6 (a problem's test value).** For testing whether component u is
learned, with π_q the probability that q's other components all work and
r_u the recall of u if learned, the success probabilities are
P₁ = g_q + (1 − s_q − g_q) r_u π_q and P₀ = g_q. Information per attempt is
KL(Bern(P₁) ‖ Bern(P₀)) or its reverse; the gap is
(1 − s_q − g_q) r_u π_q. Extra components cost a factor of their recall.

**Fact 7 (prediction bounds decisions).** By the simulation lemma (Kearns &
Singh 2002), if 𝔅′'s one-step laws are within ε of 𝔅's in total variation,
its decision loss is O(ε / (1 − β)²). The converse fails: a breakdown can
predict badly in ways that never change a decision.

**Fact 8 (step size, toy model).** If a lesson teaching k atoms (see Q7)
costs C₀ + c·k and succeeds with probability p^k, retried whole on failure,
the expected cost per atom is f(k) = (C₀/k + c)/p^k. Its minimizer solves
k(C₀ + c·k) = C₀ / ln(1/p), so the best step size falls quickly as p falls.
The finest packaging, k = 1, is within a factor (1 + C₀/c)/p of the best for
every learner; a step of ten atoms costs a learner with p = 0.7 about ten
times the best (C₀ = 2c).

## 3. Questions, most valuable first

### Q1. Dynamic identifiability

> **Q1.** Give necessary and sufficient conditions on the bank (K, s, g)
> and the policy π under which the breakdown 𝔅 is identified, up to
> relabeling of components, from the law of trajectories; and when they
> fail, characterize the equivalence classes exactly.

We expect the equivalences to be some or all of the following, and would
like to know whether the list is complete:

1. relabeling of U;
2. merging two components that every problem uses together, that have the
   same gate sets and memory parameters, and that are learned in the same
   lessons ("never come apart");
3. for pairs (A, B) where π never produces a lesson on B with A rusty or
   unlearned, the question of whether A ∈ G(B) (Fact 3);
4. for pairs (A, B) where π never produces R_B > 0 with R_A < 1, the
   question of whether A ∈ K(q) for B's problems (Fact 1);
5. trade-offs between ρ and the gate, and between slip/guess and recall, of
   the kind known in probabilistic knowledge structures (Heller 2017).

The ideal answer is a theorem of the Gu & Xu (2019) type for this model: a
short list of checkable conditions on (K, π), shown necessary and
sufficient, plus a consistent estimator, with rates in n. Statements of the
form "generic identifiability" (identified except on a measure-zero set of
parameters) are welcome if strict identifiability fails.

Acceptable partial results, in decreasing order of value:

1. Identifiability of the component relation (K) alone, with G known, for
   either memory family.
2. The same for exponential forgetting only.
3. The two-component case (U = {A, B}), with every relation pattern
   (component edge, gate edge, both, neither) shown distinguishable or not
   under explicit conditions on π.
4. Identification of the gate relation G from lesson outcomes alone, with
   K known.

### Q2. Is there a canonical "best" breakdown?

> **Q2.** Show that there is a unique minimal breakdown that is
> decision-sufficient for the objective in 1.3, characterize it, and show it
> depends continuously on the population.

Make this precise as follows. Treat a learner as a controlled stochastic
process (inputs: actions; outputs: observations). Two histories are
**predictively equivalent** if they induce the same conditional law of all
future observations under every future action sequence; the quotient is the
process's causal-state space (Shalizi & Crutchfield 2001; Barnett &
Crutchfield 2015), which is unique. A breakdown 𝔅′ is **decision-sufficient**
for 𝔅 if its decision loss is zero, and ε-sufficient if it is at most ε.

The full result would show:

- **Minimality of the component state.** After quotienting by the Q1
  equivalences, the component state (ℓ_u, x_u)_{u∈U} is the causal state of
  the learner process, or a precise description of what more it must be
  coarsened by.
- **Canonical decision-sufficient breakdown.** There is a unique coarsest
  decision-sufficient breakdown (in the sense of exact bisimulation,
  Givan, Dean & Greig 2003), with an explicit description: which components
  merge (we would guess: those with equal values, equal memory laws, and
  identical incidence in K and G), and whether that can ever be coarser
  than the Q1 quotient.
- **An approximate version that is still canonical.** ε-sufficiency is not
  transitive, so the coarsest ε-sufficient breakdown need not be unique. We
  want either a canonical selection rule (for example, thresholding a
  bisimulation metric, Ferns, Panangaden & Precup 2004) with a decision-loss
  guarantee and continuity in the population, or a proof that no such rule
  is continuous.
- **The deterministic limit.** With s = g = 0, no forgetting and hard
  gates, the canonical breakdown should reduce to known objects: the minimal
  skill map (Doignon 1994) and the Duquenne–Guigues basis of the closure
  system of feasible states. A proof of this correspondence is itself a
  useful result.

Acceptable partial results: the deterministic limit; the exponential
memory family; exact (ε = 0) sufficiency only.

### Q3. Optimal tests and the smallest good bank

> **Q3.** (a) Give the optimal sequential test of "component u is learned
> and retrievable" under the model, and its expected length as a function of
> the bank. (b) Give the smallest bank, per topic, that both satisfies Q1's
> identifiability conditions and supports tests with error at most δ.
> (c) Decide whether banks generated as random compositions are
> identifying.

(a) is a sequential design-of-experiments problem in Chernoff's (1959)
sense, but with nuisance parameters (the recall of the problem's other
components, which also change as a result of the test, since every problem
is practice). We want the asymptotically optimal rule and whether a simple
index (Fact 6's KL, recomputed after each answer) achieves it.

For a topic that adds a chain of decisions (practitioners call these
"stages"), we conjecture that a test needs at least one problem using each
decision's component, and that beyond that its length scales with the number
of distinct component sets among the topic's problems, not with the bank
size. A proof or counterexample settles how many problems a topic needs
(we currently use about ten, of which a review draws three to five).

(c) Consider a generator that samples problems as paths of length L ∼ 𝓛 in
a directed graph whose edges are components (the construction of Dedhia,
Kansal & Jha 2025, with components = triples or relation types). Each
problem's K(q) is its path's edge set. Fact 1 says such a bank cannot contain
"identity" problems for components that are only reachable through others.
Under what conditions on the graph and on 𝓛 is the bank identifying (in
Q1's sense) with high probability, and with how many problems?

Acceptable partial results: (a) with the other components' recall known;
(b) for a single chain topic; (c) for the static DINA model with a
hierarchy.

### Q4. Building the structure from a biased proposer plus learner data

> **Q4.** Give matching upper and lower bounds on the cost of recovering a
> breakdown with decision loss at most ε, from (i) a cheap proposer whose
> errors are biased and correlated, and (ii) learner data, including the
> cost of deliberately violating gates to test them.

Model the proposer (an LLM or expert) as answering, for any pair (A, B) and
relation type, whether the relation holds, with false-positive rate a and
false-negative rate b, a > b (proposers over-assert prerequisites; Yang et
al. 2024), and with errors correlated across repeated queries: a per-pair
latent bias plus per-query noise. Each query costs c_P. Learner data cost
c_L per learner-day, and an *exploratory* lesson, one taught with a gate
component unlearned or rusty (the only way to test a gate edge, Fact 3),
costs an additional c_X in lost learning.

The full result gives, for the minimax or Bayes cost:

- a lower bound showing what repeated proposals cannot fix (we expect:
  per-pair bias is not removable by repetition, so the number of learner
  observations needed per uncertain pair is bounded below independently of
  the number of proposals);
- the optimal allocation between proposals, passive learner data and
  exploratory lessons;
- the optimal exploration rate as a function of c_X, which is the formal
  version of the trade-off between "never teach on an unmastered
  prerequisite" and "a graph you never test can't be corrected".

Acceptable partial results: the order-only version (recover a partial order
on N components from noisy, biased pairwise queries plus noisy
observations of down-sets; Daskalakis et al. 2011 give the noiseless query
complexity of sorting a poset); or the gate-only version (G unknown, K known).

### Q5. Is local, incremental building safe?

> **Q5.** Define the local moves (add a problem, split a component, merge
> two components, add or remove an edge), each triggered by a statistical
> test. Show that with exact tests the moves terminate, and that every
> order of applying them reaches the same breakdown (confluence), equal to
> the canonical one of Q2; and that with noisy tests this holds with
> probability tending to one under suitable thresholds.

Practitioners build graphs lazily: a node's prerequisites are worked out only
when a learner fails it, and Learning Factors Analysis refines by local splits
and merges. A confluence theorem would mean the order in which content is
written, and the order in which learners happen to fail, cannot change the
final graph. A counterexample (two orders that reach different local optima)
would tell us which global check lazy building needs.

We also want a locality bound: when a new topic and its problems are added,
how many existing components can split and how many existing edges can
change? The trace of a knowledge space on a subset of items is a knowledge
space (Falmagne & Doignon 2011), so the old structure is never contradicted
on the old items, only refined. We'd like the refinement bounded.

Acceptable partial results: the deterministic case (closure systems with
exact membership data); confluence without the locality bound.

### Q6. An embedding that provably recovers components

> **Q6.** Let each problem have content x_q (text, or a structured
> generator description) and a learned embedding φ(x_q). Give a training
> objective on contents and learner data whose population optimum recovers
> K (up to the Q1 equivalences) as a function of φ, and bounds on how well
> it predicts K, s and g for unseen problems, in terms of the numbers of
> problems and learners.

This is the practical layer: new problems must get component sets and item
parameters before anyone has answered them. A natural objective makes two
problems close when the same learners, at the same moment, tend to succeed
or fail on both, after conditioning on their histories. Identifiability
results for nonlinear ICA and contrastive learning (Hyvärinen & Morioka
2016; Khemakhem et al. 2020; Zimmermann et al. 2021) are the template we
have in mind. We'd value either such a theorem or a reason the conjunctive,
hierarchical structure here defeats that template.

### Q7. What are the skills, and at what grain? (added later; ranks after Q1)

Everything above takes the component set U as given. In practice the first
and most error-prone step is deciding what the skills are. Proposers (LLMs,
and experts working from textbooks) list a subject's *named* concepts.
Math Academy, which builds such graphs at scale, reports that its courses
are about ten times finer than textbooks (about 1,000 steps for calculus
against a textbook's 100 sections), that most of its steps have no common
name, and that it raises lesson pass rates by adding intermediate steps or
splitting topics (Skycak 2026, pp. 217, 305). We want an objective account
of what the units are.

**Definitions.** Let the problem universe 𝒬 be large (all problems a
generator can produce), with no component structure assumed. A learner is a
controlled process whose actions are practising problems (or lessons) and
whose observations are answers.

- Problems q, q′ are **exchangeable** if for every learner history the
  probability of a correct answer on each is the same, and practising one
  has the same effect on the law of every future answer as practising the
  other. A **problem type** is an exchangeability class.
- Two problem types are in the same **atom** if no reachable learner state
  has one mastered and not the other (they are never acquired separately).

In the model of section 1, problem types are the classes of equal
(K(q), s_q, g_q), and atoms are components after merging those that never
come apart. The questions are about the converse, and about packaging.

> **Q7.** (a) Give conditions on observable learner behaviour under which
> a component model (section 1) with atoms as components exists, with the
> minimal one unique; and show which observable behaviour rules every such
> model out. (b) Give the sample cost of detecting that a set of problems
> treated as one node contains two atoms. (c) Give the optimal packaging
> of atoms into stages and topics for a population whose per-atom lesson
> success p ranges over [p₋, p₊], and the price of using one packaging for
> all of them. (d) Show that a proposer that can only answer with named
> concepts cannot recover the atoms, and give the query cost for a proposer
> asked about pairs of problems instead.

(a) is a representation theorem. In the deterministic, static case it is
classical: the families of solvable-problem sets explained by conjunctive
skills are exactly those closed under intersection, and minimal skill maps
are unique (Doignon 1994; Falmagne & Doignon 2011). We want the version with
slips, forgetting and practice transfer: axioms on the response law and on
how practice on one problem changes answers on others (for instance, a
transfer relation that is a union of "shared element" relations, in the
sense of Singley & Anderson 1989), under which the process is a component
model, and the uniqueness of the minimal one.

(b) is a mixture-detection problem: a node's problems are really two
atoms, learned at different times and forgotten at different rates, and
learners' answers on the node's problems are a mixture. How many learners
and answers are needed to detect the split, as a function of how far apart
the two atoms' learning and forgetting are? Is the learning-curve test used
in practice (a node's error rate should fall smoothly with practice; Martin
et al. 2011) optimal, or what replaces it?

(c) Extend Fact 8 to a realistic lesson model: a topic made of stages, each
retried on its own; a topic reviewed as one unit, so its stages share a
schedule; and learners whose p differs. The full result gives the optimal
packaging, shows whether one fixed fine packaging with per-learner practice
amounts (Math Academy's approach) is within a constant factor of each
learner's own optimum, and gives the factor. A proof that the asymmetry in
Fact 8 (fine costs a bounded factor, coarse an exponential one) survives in
the realistic model would settle the rule "when in doubt, split".

(d) formalizes the failure mode. Model the proposer's vocabulary as a
coarse partition of the atoms (named concepts are unions of atoms). A query
"which concepts does this subject contain?" returns blocks of that
partition, with noise. A query "do these two problems need different
steps?" returns, with noise, whether they are in different problem types.
We want a lower bound showing the first kind of query cannot recover the
atoms however often it is repeated, and matching upper and lower bounds on
the number of pairwise queries (plus learner data) needed to recover them.
Results on learning partitions and orders from pairwise queries (e.g.
Daskalakis et al. 2011 for posets) are the natural starting point.

Acceptable partial results, in decreasing order of value: (c) alone; (d)
without learner data; (a) without forgetting (static, noisy); (b) for two
atoms with exponential forgetting.

### Addendum to Q7 (later the same day): corrections and two more questions

Note 15 §7 was revised after this ask went out. Two corrections affect Q7,
and two new questions follow from the revision. If you are already working
on Q7, the corrections change definitions, not the questions.

**Correction 1: the definitions of problem type and atom.** As written above,
problems are exchangeable only if their success probabilities are equal for
every history. That makes two problems that use the same components but
differ in slip or guess different types, so item difficulty leaks into the
skill structure. And an atom was defined as "never mastered apart in a
reachable state", which depends on the policy: under a curriculum that
always teaches two things together they look like one atom (the same
confound as Fact 3). Use these instead.

- The **transfer kernel** T(r → q) is the change in the log-odds of a correct
  answer on q at a fixed later time caused by one practice of r, averaged
  over a reference distribution of learner states. It is defined by
  intervention and measured relative to q's own intercept.
- q and q′ are the same **type** if their rows and columns of T are equal.
- The **behavioural atoms** are the factors in a minimal decomposition
  T = M Γ Mᵀ with M Boolean (problems × atoms) and Γ ≥ 0 diagonal.

In the model of section 1 with additive practice effects (as in the
Additive Factors Model), T(r → q) = Σ_{u∈K(r)∩K(q)} γ_u, so T = K Γ Kᵀ and
types are the classes of equal K(q), whatever s_q and g_q. Q7(a) and (b)
should be read with these definitions.

**Correction 2: what Fact 8's pass rate is.** At the optimum of Fact 8 the
first-try success of a step is p^{k*}, between 0.49 and 0.81 for the learners
in note 15's table, which looks far from the 94–95% lesson pass rate that
Math Academy targets. The two are different quantities: a lesson is several
stages, each retried on its own within a cap. With p = 0.9 and k = 3 atoms
per stage, a stage passes first time with probability 0.73, within three
attempts with 0.98, and a three-stage lesson with about 0.94. For Q7(c), the
control variable should be a stage's completion probability within its
retry cap, not a count of atoms (atoms differ in difficulty).

**Background for Q8 and Q9: atoms before any data.** Note 15 §7.3 gives a
construction that needs no learner data. A solver writes each problem's
solution as a sequence of step types from a vocabulary Σ (operations, and
decisions between rules that apply to the same goal). With B ⊆ Σ the steps
the population already executes, two step types are *inseparable* if every
problem in the support of D whose solution contains one contains the other.
The *trace atoms* are the inseparability classes, giving a Boolean incidence
M_τ. Problems ordered by inclusion of atom sets have *minimal pairs*; a gap
of more than one atom is a leap, and A(q′) minus the union of the atom sets
of all problems below q′ is q′'s *integrative set*, the exact form of the
composition effect. Among solvers, prefer the shortest description of
solver plus traces over D (minimum description length).

Note 15 §7.3–7.4 turn this into a procedure with guarantees: under
hypotheses of faithful traces, a correct base repertoire, identical-elements
transfer and anchorability, the units it returns are unique and
name-independent, no stage adds more than one unit, and mastering every
stage implies success on every target problem up to slip and forgetting.
Q8 and Q9 ask for the two results those guarantees most depend on.

> **Q8 (identifiability of the transfer factorization under a
> hierarchy).** Call q_a an *anchor* of atom a if its atom set is {a} ∪ P,
> where every atom of P has an anchor earlier in a fixed order consistent
> with the gate relation. Show that if every atom has an anchor, the
> Boolean M in T = M Γ Mᵀ is identified up to relabeling and recoverable in
> polynomial time, from exact T and with rates from estimated T. Give the
> exact equivalence classes when some atoms lack anchors.

This is the Boolean, hierarchical analogue of separability in nonnegative
matrix factorization (Donoho & Stodden 2003; Arora, Ge, Kannan & Moitra
2012). Gu & Xu's identity-submatrix condition fails under a hierarchy
(Fact 1); the anchor condition is the weakest relaxation we can see that a
mastery curriculum satisfies by construction, since the first stage of each
topic adds one thing to known material. A counterexample (two Boolean
factorizations of the same T, both with anchors) is as useful as a proof.

> **Q9 (when do trace atoms equal behavioural atoms?).** Give conditions
> on the solver and on learners under which the trace incidence M_τ of the
> MDL-shortest solver equals the behavioural M of Q8, up to relabeling and
> merging inseparable columns. Identify which of these three signatures of
> a violation is the most sample-efficient test: (i) transfer between
> problems with disjoint traces; (ii) a composition ratio
> P(q′) / ∏ P(parts) well below 1 for a q′ with empty integrative set;
> (iii) a non-monotone learning curve on a set of problems with one trace
> atom set.

The working hypothesis behind Q9 is Singley & Anderson's identical elements:
transfer between problems runs through shared steps. Q9 asks when that is a
theorem about the model and the solver, rather than an assumption. A result
for production-system solvers with one production per step type would
already settle most of what we need. On (ii): under the conjunctive law
with small slip and guess, and with atoms positively associated across
learners (which a prerequisite order makes typical), the ratio is at least
1 when the integrative set is empty, so a small ratio is conservative
evidence of a missed atom. We would like the test's power as a function of
the number of learners.

Acceptable partial results: Q8 for exact T with every atom anchored; Q8
for a chain hierarchy; Q9 for the static case (T replaced by co-occurrence
of correct answers), or for a deterministic production-system learner.

### Not asked (yet)

- **Alternative methods.** Some skills can be done by either of two methods
  with different components (knowledge space theory's learning spaces,
  antimatroids rather than quasi-orders). We fixed one method per topic. If
  your results extend to disjunctive component sets, we want that.
- **Compensatory models.** We assume conjunctive composition. If a
  compensatory (additive in log-odds) model is the right one for some
  content, the questions change; a result saying which composition the data
  can distinguish would be welcome.
- **Negative transfer** (practice on one component suppressing another).
  Assumed absent.

## 4. What the answers would decide for us

- **Q1** decides which disagreements about a graph data can ever settle, and
  so which ones are worth arguing about when an LLM and an expert disagree.
  It also tells us what the game must log and vary.
- **Q2** decides whether "the best breakdown" is a well-defined target. If
  yes, every way of building the graph (an LLM, an expert, a data-driven
  search) is an estimator of the same object and can be scored against it.
  If no, the answer tells us which choice remains a judgment call.
- **Q3** decides how many problems each topic needs, how gates should be
  run, and whether we can generate problems by composition (with component
  sets known by construction) instead of tagging them.
- **Q4** decides how much to rely on LLM-proposed structure, and how often
  the game should test its own prerequisite edges at the cost of some
  learning time.
- **Q5** decides whether we can keep building the graph incrementally, as
  content is added and learners fail, or need periodic global rebuilds.
- **Q6** decides whether new content can be placed in the graph by an
  embedding model with a guarantee, rather than by judgment.
- **Q7** decides how we produce the node list in the first place: from
  variations of problems rather than from named concepts, how fine to make
  it, and which symptoms in learner data tell us a node must be split.
- **Q8** decides whether the units can be recovered from learner data
  uniquely, and what a problem bank must contain (an anchor per unit) for
  that to hold.
- **Q9** decides whether the node list can be built before any learner
  data, from solution traces, with a guarantee that data will confirm it.

## References

- Arora, S., Ge, R., Kannan, R. & Moitra, A. (2012). Computing a
  nonnegative matrix factorization, provably. *STOC*.
- Barnett, N. & Crutchfield, J. P. (2015). Computational mechanics of
  input–output processes. *J. Statistical Physics* 161.
- Belova, M., Xiao, J., Tuli, S. & Jha, N. K. (2025). GraphMERT: efficient
  and scalable distillation of reliable knowledge graphs from unstructured
  data. arXiv:2510.09580.
- Cen, H., Koedinger, K. & Junker, B. (2006). Learning Factors Analysis: a
  general method for cognitive model evaluation and improvement. *ITS 2006*.
- Chen, Y., Liu, J., Xu, G. & Ying, Z. (2015). Statistical analysis of
  Q-matrix based diagnostic classification models. *JASA* 110.
- Chernoff, H. (1959). Sequential design of experiments. *Annals of
  Mathematical Statistics* 30.
- Daskalakis, C., Karp, R. M., Mossel, E., Riesenfeld, S. J. & Verbin, E.
  (2011). Sorting and selection in posets. *SIAM J. Computing* 40.
- Dedhia, B., Kansal, Y. & Jha, N. K. (2025). Bottom-up domain-specific
  superintelligence: a reliable knowledge graph is what we need.
  arXiv:2507.13966.
- Doignon, J.-P. (1994). Knowledge spaces and skill assignments. In
  *Contributions to Mathematical Psychology, Psychometrics, and
  Methodology*. Springer.
- Donoho, D. & Stodden, V. (2003). When does non-negative matrix
  factorization give a correct decomposition into parts? *NeurIPS*.
- Falmagne, J.-C. & Doignon, J.-P. (2011). *Learning Spaces*. Springer.
- Ferns, N., Panangaden, P. & Precup, D. (2004). Metrics for finite Markov
  decision processes. *UAI*.
- Givan, R., Dean, T. & Greig, M. (2003). Equivalence notions and model
  minimization in Markov decision processes. *Artificial Intelligence* 147.
- Gu, Y. & Xu, G. (2019). The sufficient and necessary condition for the
  identifiability and estimability of the DINA model. *Psychometrika* 84.
- Gu, Y. & Xu, G. (2021). Sufficient and necessary conditions for the
  identifiability of the Q-matrix. *Statistica Sinica* 31.
- Gu, Y. & Xu, G. (2023). Learning latent and hierarchical structures in
  cognitive diagnosis models. *Psychometrika* 88.
- Guigues, J.-L. & Duquenne, V. (1986). Familles minimales d'implications
  informatives résultant d'un tableau de données binaires. *Math. Sci.
  Humaines* 95.
- Heller, J. (2017). Identifiability in probabilistic knowledge structures.
  *J. Mathematical Psychology* 77.
- Hyvärinen, A. & Morioka, H. (2016). Unsupervised feature extraction by
  time-contrastive learning and nonlinear ICA. *NeurIPS*.
- Kambouri, M., Koppen, M., Villano, M. & Falmagne, J.-C. (1994). Knowledge
  assessment: tapping human expertise by the QUERY routine. *Int. J.
  Human-Computer Studies* 40.
- Kansal, Y. & Jha, N. K. (2026). Knowledge graphs are implicit reward
  models: path-derived signals enable compositional reasoning.
  arXiv:2601.15160.
- Kearns, M. & Singh, S. (2002). Near-optimal reinforcement learning in
  polynomial time. *Machine Learning* 49.
- Khemakhem, I., Kingma, D., Monti, R. & Hyvärinen, A. (2020). Variational
  autoencoders and nonlinear ICA: a unifying framework. *AISTATS*.
- Liu, R. & Koedinger, K. R. (2017). Closing the loop: automated data-driven
  cognitive model discoveries lead to improved instruction and learning
  gains. *JEDM* 9(1).
- Martin, B., Mitrovic, A., Koedinger, K. R. & Mathan, S. (2011).
  Evaluating and improving adaptive educational systems with learning
  curves. *User Modeling and User-Adapted Interaction* 21.
- Shalizi, C. R. & Crutchfield, J. P. (2001). Computational mechanics:
  pattern and prediction, structure and simplicity. *J. Statistical
  Physics* 104.
- Singley, M. K. & Anderson, J. R. (1989). *The Transfer of Cognitive
  Skill*. Harvard University Press.
- Skycak, J. (2026). *The Math Academy Way* (working draft).
  https://www.justinmath.com/files/the-math-academy-way.pdf
- Spoto, A., Stefanutti, L. & Vidotto, G. (2012). On the unidentifiability
  of a certain class of skill multi map based probabilistic knowledge
  structures. *J. Mathematical Psychology* 56.
- Yang, R. et al. (2024). Leveraging large language models for concept
  graph recovery and question answering in NLP education. arXiv:2402.14293.
  (Our reading of the over-assertion finding comes from a secondary summary;
  please check it before relying on it.)
- Zimmermann, R. S., Sharma, Y., Schneider, S., Bethge, M. & Brendel, W.
  (2021). Contrastive learning inverts the data generating process. *ICML*.
- Our earlier notes: [01](../01-formulation.md) (the component model and
  scheduler objective), [10](../10-simulation-results.md) (simulations on it),
  [15](../15-skill-structure-formulation.md) (this question's longer
  formulation).
