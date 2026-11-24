# What makes a skill breakdown or a test problem objectively good

Theory note, 2026-11-24. Anthony's question: prerequisite breakdowns made by
an AI (or an expert) change from day to day, and so does the quality of the
test problems. Is there a mathematical theory that says how good a breakdown
of a skill into subskills is, and how good a problem is for testing a skill,
without judging plain-language descriptions? What theorems or conjectures
would settle the best process for building and extending the DAG?

The self-contained research ask is
[16-open-problem-skill-structure.md](16-open-problem-skill-structure.md).
This note is the reasoning behind it, and what it already means for us.

Tags, as in [01](01-formulation.md): **[Lit]** established in the cited
literature; **[Derived]** follows from the stated model by an argument given
here; **[Conjecture]** a proposal that needs proof or data.

## 0. Short answer

Yes, with one shift in what a breakdown *is*. The plain-language skill names
are not the object. The object is what the breakdown predicts about learners:

- which problems use which components (a Q-matrix, K(q) ⊆ U, as in
  [01 §2.1](01-formulation.md));
- which components a lesson needs to succeed (the learning gate);
- how each component is forgotten and refreshed.

Two breakdowns that make the same predictions are the same breakdown, however
they are worded. Two that predict differently can be compared against
learners' answers, and one of them is wrong. That removes subjective judgment
of descriptions, and it turns "different breakdowns on different days" into a
measurable distance between predictions (§5).

With that shift, four objective criteria exist, and they have literature
behind them:

1. **Faithfulness:** how well the breakdown, as a statistical model,
   predicts learners' answers on held-out learners *and held-out problems*.
   This is what Learning Factors Analysis and DataShop's model comparison
   already do [Lit].
2. **Identifiability:** whether the breakdown is pinned down by learner
   data at all. If two different breakdowns predict every possible data set
   equally well, no process can say which is right, and arguing about it is
   pointless. Psychometrics has sharp theorems here for static tests (Gu &
   Xu 2019, 2021) [Lit]. Our dynamic setting, with forgetting and implicit
   practice, has none yet, and it matters, because §3 shows the static
   theorems cannot tell the skill guide's two edge types apart.
3. **Decision sufficiency:** whether planning with the breakdown loses
   anything compared with planning with the true learner. A breakdown can be
   too coarse (it merges things the scheduler should treat differently) or
   needlessly fine (it splits things that never change a decision). The
   right grain is the coarsest one that loses nothing. For exact
   equivalence that coarsest structure is unique [Lit: bisimulation].
4. **Parsimony,** to choose among breakdowns that tie on 1–3.

A problem's quality as a test then has an objective meaning too: how much it
tells you about the component you're testing, given what you already know
about the learner. Under our component model this has a closed form (§4),
and the closed form derives several of the mastery-learning skill's rules
for writing diagnostics.

Before any of this, someone must decide what the skills *are*. Section 7
treats that separately: the right units are defined by learner behaviour
(problems that are interchangeable for every learner), most of them have no
textbook name, and the step size has a closed-form trade-off in which steps
that are too fine cost a bounded factor and steps that are too coarse cost
an exponential one.

What does not exist yet, and is the research ask: identifiability theory for
the dynamic model; a proof that the "best" breakdown is unique and how to
find it; and complexity results for building it from noisy proposers (an
LLM) plus learner data. Section 8 lists them; note 16 states them for
external researchers.

## 1. Literature map

### 1.1 The Princeton knowledge-graph work Anthony mentioned

- **Dedhia, Kansal & Jha 2025**, "Bottom-up domain-specific
  superintelligence: a reliable knowledge graph is what we need"
  (arXiv 2507.13966). A medical knowledge graph (UMLS diseases plus DrugBank,
  taxonomy relations removed). A *path* is "a sequence of connected triples
  that forms a relational chain between two entities". They sample paths of
  1–3 hops, have an LLM write a clinical question whose answer requires the
  whole chain plus a reasoning trace, filter with two other LLMs, and
  fine-tune QwQ-32B on 24,000 such items (supervised, no RL). Evaluated on
  their ICD-Bench (2–5 hops). They note paths longer than three hops "often
  traverse semantically unmeaningful and weak relations". [Lit, read]
- **Kansal & Jha 2026**, "Knowledge graphs are implicit reward models:
  path-derived signals enable compositional reasoning" (arXiv 2601.15160).
  Same graph and task generator. Adds RL (GRPO) with a reward for answer
  correctness plus a *path reward*: the share of the path's entities that
  the model's reasoning mentions. Training on 1–3 hops, evaluation on unseen
  4–5 hop questions, with reported gains over supervised-only training.
  [Lit, partly read]
- **Belova, Xiao, Tuli & Jha 2025**, "GraphMERT" (arXiv 2510.09580; TMLR
  2026). The extraction follow-up: a small graph-aware encoder that distills
  a domain knowledge graph from text (diabetes papers), scored on factuality
  (FActScore 69.8% vs 40.2% for a prompted Qwen3-32B) and on ontology
  validity (68.8% vs 43.0%). A later position paper from the group says it
  needs a seed graph showing how the domain's relations are used, a good
  corpus, and a fixed relation set. [Lit, abstract only]
- **Stephen & Jha 2026**, "Knowledge graph-driven expert-level reasoning
  for neuroscience" (arXiv 2605.25183). Builds the graph from one textbook
  with an LLM, keeps triples two other LLMs approve, extends it with
  GraphMERT, then runs the same path-to-question pipeline with SFT and RL.
  Its caveats: extraction errors are controlled only by LLM consensus, and
  the path reward measures mention of entities, not correct reasoning.
  [Lit, partly read]

**What this gives us.** The pipeline fixes each problem's skill content
*by construction*: the problem is generated from a path, so the set of
primitives it uses is the path's triples. In our terms that is a Q-matrix
with no tagging judgment. The compositional result (train on short paths,
succeed on longer ones) is the conjunctive component hypothesis, observed in
machine learners.

**What it does not give us.** Its graph is a graph of *domain facts*,
validated for factual accuracy. A mastery DAG is a claim about *learners*:
which pieces are learned, forgotten and refreshed separately. A graph can
be factually perfect and still be a bad breakdown, if its triples aren't the
units people actually learn. For a model trained on path-generated data the
two coincide, because the training data was built from the triples. For
people that is an empirical question, and it is exactly the question the
criteria in §0 answer. So the Princeton work supplies a good *generator* of
problems with known component sets. It does not supply a criterion for
whether the components are right.

### 1.2 Knowledge space theory (KST)

- A **knowledge structure** is the family of possible knowledge states, each
  a set of items a learner can solve (Doignon & Falmagne 1985; Falmagne &
  Doignon 2011, *Learning Spaces*). [Lit]
- **Canonical objects exist.** A finite knowledge space (closed under union)
  has a unique **base**. A structure closed under union and intersection is
  equivalent to a quasi-order (Birkhoff), whose Hasse diagram, the
  transitive reduction, is unique. A closure system has a unique minimum
  implication basis, the **Duquenne–Guigues basis** (Guigues & Duquenne
  1986), which is the canonical form of "conjunctive prerequisites" in
  general. [Lit]
- **Skill maps** (Doignon 1994; Düntsch & Gediga 1995; competence-based KST,
  Heller & Stefanutti and colleagues) explain states by latent skills: an
  item is solvable when the learner has the skills it needs (conjunctive) or
  any one of its alternative skill sets (competency model). Doignon 1994
  shows minimal skill maps for a finite knowledge space are unique up to
  relabeling, with as many skills as the base has elements. [Lit, from
  the book's account; not re-checked against the 1994 paper]
- **Identifiability in probabilistic KST** fails in specific, known ways:
  Spoto, Stefanutti & Vidotto 2012 and Heller 2017 give the conditions,
  e.g. slip and guess parameters trade off against states. [Lit]
- **Projections:** the trace of a knowledge space (or learning space) on a
  subset of items is again one (Falmagne & Doignon 2011). So a structure
  built on more items is consistent with the one built on fewer. This is the
  starting point for extension (§6). [Lit]

### 1.3 Q-matrices, cognitive diagnosis and identifiability

- **The Q-matrix** (Tatsuoka 1983) and conjunctive models (DINA: Junker &
  Sijtsma 2001) are our component model without forgetting. [Lit]
- **Identifiability of DINA**: necessary and sufficient conditions (Gu & Xu
  2019, *Psychometrika*): the Q-matrix contains an identity submatrix (each
  component has a problem that uses it alone), each component appears in at
  least three problems, and the columns of the rest are distinct. Q itself
  is identifiable from data under related conditions (Chen, Liu, Xu & Ying
  2015; Gu & Xu 2021, *Statistica Sinica*). [Lit]
- **Hierarchies break the identity condition.** When components are
  ordered by prerequisite, a problem using B "alone" may be impossible.
  Gu & Xu 2023 (*Psychometrika*, "Learning latent and hierarchical
  structures in cognitive diagnosis models") treat identifiability of the
  hierarchy and Q under this constraint; equivalent Q-matrices then exist
  that no static data separate. [Lit, abstract-level] §3 shows this
  is exactly the ambiguity the mastery-learning skill's step test is trying
  to settle.
- **Q-matrix validation** item by item: de la Torre 2008; de la Torre & Chiu
  2016 (the GDI). **Data-driven Q discovery**: Liu, Xu & Ying 2012;
  sparse factor analysis (SPARFA, Lan et al. 2014); matrix factorization
  (Desmarais & Naceur 2013). [Lit]

### 1.4 Discovering components from data (LFA and DataShop)

- **Learning Factors Analysis** (Cen, Koedinger & Junker 2006): search over
  splits and merges of a knowledge-component model, scored by the Additive
  Factors Model's fit (AIC/BIC, cross-validation). DataShop runs this
  comparison at scale (Stamper & Koedinger 2011; Koedinger, McLaughlin &
  Stamper 2012). [Lit]
- **It improves teaching, not just fit.** Data-driven component models
  redesigned into tutors produced learning gains in controlled studies
  (Koedinger, Stamper, McLaughlin & Nixon 2013; Liu & Koedinger 2017,
  "Closing the loop"). This is the strongest evidence that predictive fit
  tracks something real. [Lit]
- **The composition effect.** Learners who can do both halves of a two-step
  problem often fail the whole (Heffernan & Koedinger 1997). In a
  conjunctive model this shows up as a residual: the composite is harder
  than the product of its parts predicts, which means it has a component of
  its own (an "integrative" component). [Lit]
- **LLM-assisted discovery.** KCluster (EDM 2025, arXiv 2505.06469) clusters
  questions by LLM-judged similarity and reports component models that
  predict performance better than expert ones; Moore et al. 2024 generate
  and tag components from questions with an LLM. Both score the LLM's output
  against learner data, which is the move this note recommends. [Lit,
  abstract-level]
- **Prerequisites from data.** Ordering theory and item tree analysis
  (Airasian & Bart 1973; Schrepp 2003); causal discovery of prerequisites
  (Scheines, Silver & Goldin 2014); joint discovery with student models
  (Chen, González-Brenes & Tian 2016). [Lit]

### 1.5 Abstraction, sufficiency and representation

- **Bisimulation and model minimization** (Givan, Dean & Greig 2003): an
  MDP has a unique coarsest partition of states that preserves all
  transition and reward behaviour. Approximate versions and metrics (Ferns,
  Panangaden & Precup 2004; Li, Walsh & Littman 2006; Abel, Hershkowitz &
  Littman 2016) bound the value lost by planning on a coarser model. [Lit]
- **The simulation lemma** (Kearns & Singh 2002): if two models' transition
  laws differ by at most ε, every policy's value differs by
  O(ε/(1 − β)²). So predictive accuracy bounds decision loss. [Lit]
- **Minimal sufficient statistics of a process.** The causal states of
  computational mechanics (Shalizi & Crutchfield 2001; with inputs, Barnett
  & Crutchfield 2015) and predictive state representations (Littman, Sutton
  & Singh 2002): the unique coarsest summary of a history that predicts
  every future observation under every future action sequence. Applied to a
  learner, that is the canonical "knowledge state". [Lit]
- **Identifiable representation learning.** Nonlinear ICA and contrastive
  learning recover latent factors up to known symmetries under stated
  conditions (Hyvärinen & Morioka 2016; Khemakhem et al. 2020; Zimmermann
  et al. 2021). This is the template for proving that an embedding layer
  recovers components (note 16, Q6). [Lit]
- **Skill theories for language models.** Arora & Goyal 2023 model text as
  random combinations of skills on a bipartite graph; Okawa et al. 2023
  find compositional abilities emerging multiplicatively. Same
  conjunctive shape as ours, for machine learners. [Lit]

### 1.6 Testing

- **Optimal sequential testing**: Wald's SPRT; Chernoff 1959, "Sequential
  design of experiments": the asymptotically optimal choice of experiment
  maximizes the KL divergence between the hypotheses' outcome laws (see
  Naghshvar & Javidi 2013 for modern versions). [Lit]
- **Cognitive diagnostic computerized adaptive testing** selects items by
  KL or Shannon entropy over attribute profiles (Xu, Chang & Douglas 2003;
  Cheng 2009). [Lit]
- **Predicting item parameters from text** (difficulty, discrimination)
  before any data: Benedetto et al. 2023 survey. [Lit]

## 2. The formal setting

Everything here is the [01](01-formulation.md) component model, plus one
addition (the learning gate is made explicit) and one change of viewpoint
(problems, not topics, are primitive).

- **Problems.** A set 𝒬 of problems, possibly produced by generators. A
  topic is a set (or distribution) of problems D_T. Mastering T means a
  high success rate on problems drawn from D_T, stably over time; that is
  the skill guide's "can do all of it", made extensional.
- **Components.** A finite set U. Each problem q uses K(q) ⊆ U.
- **Response law.** P(correct on q) = g_q + (1 − s_q − g_q) ∏_{u∈K(q)} R_u,
  with each component's recall R_u from its memory state (component-FSRS in
  our engine). Slip s_q and guess g_q are properties of the *problem*.
  Polytomous version: each wrong answer category points to a set of failed
  components (the skill's error map).
- **Practice.** Answering q is a retrieval event for every u ∈ K(q)
  (implicit repetition).
- **Learning gate.** A lesson that introduces component u succeeds with
  probability ρ_u ∏_{v∈G(u)} R_v, where G(u) is u's gate set (a strictly
  positive gate, as [08](08-realistic-laws-resolution.md) requires).
- **Breakdown.** The tuple 𝔅 = (U, K, G, memory parameters). The words used
  to describe the components play no role in any criterion below.

**The skill guide's two edge types are two different kernels.** [Derived]
In this setting the mastery-learning skill's definitions become exact:

| Skill guide | In the model |
|---|---|
| Component edge A → B ("practising B executes A") | A ∈ K(q) for B's problems: A appears in the *response* and *practice* kernels of B |
| Coverage `all` / `some` | the share of D_B whose K(q) contains A |
| Familiarity edge A ⇢ B ("B's explanation needs A") | A ∈ G(B) but A ∉ K(q) for B's problems: A appears only in the *learning* kernel |
| Not an edge ("helpful background") | A in neither |
| "Failure implies failure" (QUERY) | P(fail B ∣ fail A) ≈ 1: a population statement, see Prop. 3 |
| One new idea per node | each topic adds exactly one component |
| What B needs beyond its parts | a residual in B's response law that its parts' product doesn't explain: B has an integrative component |

This is the dictionary that lets the skill's soft guidance be checked
against data rather than argued about.

## 3. What data can and cannot settle

**Proposition 1 (static data cannot see component edges under a
hierarchy).** [Derived] Suppose every learner who has component B also has A
(a prerequisite hierarchy, which mastery gating enforces), and responses are
observed at one time with recall either 0 or 1. Then a problem with
K(q) = {B} and one with K(q) = {A, B} have identical response laws.

*Proof.* B present implies A present, so ∏ over {A, B} equals the indicator
of B. ∎

So from cross-sectional data, "A is executed inside B" and "A is merely
learned first" are indistinguishable, and so are a component edge and a
familiarity edge. This is the same ambiguity Gu & Xu 2023 face with
attribute hierarchies, and it is why the identity-submatrix condition of
the DINA theorems (§1.3) fails for us: "a problem using only B" doesn't
exist when every B problem executes A.

**Proposition 2 (forgetting and practice make the difference visible).**
[Derived] In the dynamic model, the two Q-rows above give different laws as
soon as, with positive probability, a learner holds B with R_B > 0 while
R_A < 1. Two observable signatures separate them:

- *Decay:* with A ∈ K(q), success on B falls when A has gone unpractised,
  even if B was practised recently.
- *Refresh:* with A ∈ K(q), practising B postpones A's decay (A's next
  explicit result is better than its elapsed time alone predicts).

*Proof.* With R_A < 1, the products differ; refresh follows because a
practice event on q updates every u ∈ K(q). ∎

So the encompassing relation, which drives implicit-repetition credit, is
identified by *longitudinal* data, not by test scores. Whether the whole
breakdown is identified this way, and under what conditions on the problem
bank and the teaching policy, is open (note 16, Q1).

**Proposition 3 (the observed prerequisite order is confounded by the
curriculum).** [Derived] The KST surmise relation and ordering theory infer
"A before B" from P(B mastered and A not) ≈ 0. If every learner is taught A
before B, this holds whether or not B needs A at all. The causal question,
"would a B lesson succeed without A?", is a statement about the learning
gate G and is identified only when some learners attempt B without A.

This is Phillips & Kane's 1974 finding (a shuffled order "validated" almost
as well as the designed one), stated as a theorem about what data can show.

**Corollary (gated edges seal themselves).** [Derived] Under a scheduler
that never offers B before A has been learned, the likelihood of all data
the system collects does not depend on whether A ∈ G(B). A wrong gate edge
can therefore never be refuted by the game's own data. Only its component
role (A ∈ K(B)) can be, through Proposition 2.

That has a direct design consequence: the DAG must be validated with some
deliberate variation in order. Our game already has one source of it: the
player chooses which ready topic to build, which randomizes order among
topics that the DAG does not order. For edges that are in the DAG, the
only clean test is to occasionally offer a lesson whose gate is not met,
which costs learning time and conflicts with the mastery principle. How
much exploration is worth that cost is an open problem (note 16, Q4).

**Proposition 4 (wrong edges cost more than missing ones, with a
number).** [Derived] Let c₊ be the expected cost of adding a false edge
(credit wrongly passed to A when B is passed without A, so A goes untaught
or unreviewed) and c₋ the cost of omitting a true one (lost implicit-review
credit and a weaker hint when B fails). With posterior p that the edge is
real, adding it has expected cost (1 − p)c₊ and omitting it p·c₋, so the
Bayes rule is: **add the edge iff p > c₊ / (c₊ + c₋).** With c₊ = 3c₋,
that is p > 0.75.

This is the skill guide's "when unsure, leave it out", with a threshold that
can be computed once c₊ and c₋ are estimated in simulation.

**Proposition 5 (why fan-in should be small).** [Derived] Under the gate
model, a lesson with k gate components at recall r succeeds with probability
ρ r^k, and a failure's blame is split across k + 1 suspects (the new
component and each gate component, by [01 §2.4](01-formulation.md)). Both
the expected number of attempts and the diagnostic cost of a failure grow
with k, the first geometrically. The skill guide's 3–4 limit is a heuristic
reading of this; the model says the right limit depends on how fresh
prerequisites are kept, which the scheduler controls.

## 4. What makes a problem a good test

Fix a component u to test, and the current belief about the learner's other
components. Write π_q = ∏_{v∈K(q), v≠u} R_v for the chance the problem's other
components all work, and r_u for u's recall if it has been learned.

**Proposition 6 (diagnostic power of a problem).** [Derived] Under the
response law of §2, a problem's power to tell "u learned" from "u not
learned" is governed by the two success probabilities

  P₁ = g_q + (1 − s_q − g_q) r_u π_q  and  P₀ = g_q,

and the information per attempt is KL(Bern(P₁) ‖ Bern(P₀)) (or the reverse,
depending on which error is costlier; Chernoff 1959 says the asymptotically
optimal sequential test uses the divergence under the currently favoured
hypothesis). The gap P₁ − P₀ = (1 − s_q − g_q) r_u π_q.

Consequences, each a rule in the mastery-learning skill, now derived:

| Rule in the skill | Why, from the formula |
|---|---|
| "No untested side-skills" | every extra component multiplies the gap by its recall R_v < 1, and a failure can no longer be pinned on u |
| "Few operations; slips are common" | s_q grows with the number of steps and shrinks the gap by (1 − s_q − g_q) |
| "Free response, not bare multiple choice" | multiple choice sets g_q ≥ 1/(number of options) |
| "Wrong answers that point somewhere" | a polytomous response with an error map separates *which* component failed; its information is at least the binary one, and strictly more when error categories differ in likelihood across hypotheses |
| "An item a likely gap can pass shows nothing about that gap" | if a misconception still yields the key, P₁ = P₀ for that hypothesis: zero information |
| "Simplest problem that exercises all components" (placement) | for *placement*, the hypothesis is the whole down-set, so covering more components raises the information about the set; for *testing one new component*, the opposite holds. The two rules are optimal for different hypotheses |

**What is objective and what has to be estimated.** Given the breakdown,
the quality of a problem is a function of three numbers per problem: its
component set K(q), its slip s_q and its guess g_q (plus the error map's
likelihoods, for polytomous answers). All three are measurable from data:
item-level Q-matrix validation (de la Torre & Chiu 2016) checks K(q), and
slip and guess are ordinary item parameters. A problem with two defensible
answers, or a wrong key, shows up as a high slip rate among learners whose
other evidence says they have every component. Before any data, these
numbers have to be predicted from the problem itself, which is the job of
the embedding layer (§5).

**Gates and banks.** A mastery gate is a sequential test of "every
component of T is retrievable" against "at least one is not". Its error
rates follow from Proposition 6 summed over the gate's items. Two claims I
expect to hold but have not proved [Conjecture]: a gate needs, for every
component the topic adds (each stage's new decision), at least one problem
using it; and beyond that, the required gate length scales with the number
of distinct component sets in D_T, not with the size of the bank. This
would give the skill's "at least one item per stage" a derivation, and
answer [brainstorm 04](../brainstorm/04-problems-and-topics.md)'s "about
10 per skill" question properly.

## 5. Where embeddings fit, and how to make AI breakdowns comparable

**Extensional comparison.** [Derived] Any criterion that depends on a
breakdown only through its predictions is invariant to how the components
are worded. So the day-to-day disagreement Anthony describes can be
measured without reading the descriptions: run the breakdown on a fixed
sample of problems and compare what it induces. Two good candidates:

- the **overlap matrix** w(q, q′) = |K(q) ∩ K(q′)| / |K(q′)| (the
  encompassing weight of [01 §2.1](01-formulation.md), at problem level),
  compared entrywise;
- the **induced knowledge structure** (which sets of problems can be the
  solved set of a learner), compared by symmetric difference.

Both are invariant to renaming and to splitting text differently, and both
can be computed today, before any learner data. A repeated-run study (same
target, several runs, measure the spread) gives an objective number for
how inconsistent a breakdown procedure is, and lets us compare procedures,
including the mastery-learning skill's own.

**Consistency is necessary, not sufficient.** If an LLM's breakdowns are
draws from a distribution, averaging several runs (taking, say, the
structure closest to all of them in one of the metrics above) reduces
variance. It does not remove bias: LLMs systematically over-assert
prerequisites (Yang et al. 2024, arXiv 2402.14293, as summarized in the
skill's graph standards; not re-checked), and
correlated errors survive any amount of aggregation. Only learner data
corrects bias. So the LLM's role is a *prior* over breakdowns, and data is
the likelihood.

**The embedding layer.** A trained embedding φ(q) of each problem is the
practical way to extend a breakdown to new problems: predict K(q), s_q and
g_q from φ(q). It is judged by the same criteria, on **held-out problems**:
given learners' histories on the old problems, how well does the predicted
K(q) for a new problem forecast their answers on it? That is an objective
test of "semantic" skill assignment that never reads a description. A good
target for training φ is learner behaviour itself: two problems should be
close when the same learners, at the same moment, tend to get both right or
both wrong, after conditioning on everything else. Whether such an
objective provably recovers K (up to the equivalences of §3) is the
representation-learning analogue of the identifiability question (note 16,
Q6).

## 6. What "the objectively best breakdown" could mean

Three candidate definitions, from most to least ambitious. Each is
well-defined; which one is right is part of the research ask.

1. **The canonical knowledge state.** Define two learner histories as
   equivalent when they predict the same law for every future response
   under every future sequence of lessons and problems (the causal states of
   §1.5). This quotient is unique and needs no choices. [Lit for the
   construction] The conjecture is that under the component model it has the
   shape of a *product of per-component memory states over a lattice of
   down-sets*, and that the components and edges can be read off it as its
   irreducible elements, generalizing Doignon's minimal skill map. If true,
   "the" breakdown is a function of the learner population, and every
   breakdown procedure is an estimator of it. [Conjecture]
2. **The coarsest decision-sufficient breakdown.** Coarsen 1 until it would
   change the scheduler's decisions (exact bisimulation of the teaching
   problem). Unique for exact equivalence [Lit]; for ε-approximate
   equivalence, uniqueness generally fails (approximate equivalence is not
   transitive), so a canonical selection rule would be needed. [Lit for the
   general fact; its form here is open]
3. **The best-fitting breakdown in a model class,** by held-out prediction
   with a complexity penalty (the LFA/DataShop practice). Always computable;
   only as canonical as the class and the penalty.

In each case a process for building and extending the DAG is good to the
extent that it converges to the target structure: quickly, from cheap
proposals, and without being fooled by its own gating (Corollary to
Prop. 3).

**Extension.** Because traces of knowledge spaces on subsets are knowledge
spaces (§1.2), adding problems never contradicts the old structure restricted
to the old problems. It can *refine* it: a new problem that separates two
components that always co-occurred splits a component in two. The
mastery-learning skill's "expand lazily" and LFA's split-and-merge search are
both sequences of such local moves. The question that would settle whether
lazy, local building is safe is whether these moves are **confluent**: does
every order of local refinements end at the same structure? [Conjecture:
yes with exact data; with noisy data, yes with probability tending to one
under suitable thresholds.] (note 16, Q5)

## 7. Identifying the skills, and their grain

Added after Anthony's follow-up: before anything can be organized into a
graph, someone has to decide *what the skills are*. This is a separate
question from how they depend on each other, and it is where AI breakdowns
fail most often.

### 7.1 The failure mode

Asked for the skills in a subject, an LLM (or a textbook-trained expert)
lists the subject's *named* concepts: the section headings of a textbook.
Math Academy's experience says the right nodes are about ten times finer.
Skycak: "a typical calculus textbook might consist of 100 steps (10 chapters
× 10 sections in each chapter). But in our calculus course, we have about
1000 steps (~300 topics × 3-4 knowledge points …)"; their content is "about
10x more finely scaffolded than what you'd find elsewhere" (*The Math
Academy Way*, p. 217). Most of those steps have no common name. They are the
special cases, the choices between methods, and the combinations that a
textbook leaves to "a logical leap that wasn't explicitly covered" (p. 402). When Math Academy raises a lesson's pass rate, it does so by
"adding an intermediate knowledge point to a lesson, or occasionally even
splitting an entire topic into two or more different topics" (p. 305), and
it reports first-try pass rates of 95% that way.

The mastery-learning skill guards against this only indirectly: it warns
that experts omit a third to three-quarters of decision steps (Clark et al.
2008) and asks for a step-by-step novice solution with every decision listed.
It has no rule that says "a named concept is probably several nodes".

**Why names are the wrong units.** [Derived, informal] Names exist to
communicate content between people who already know it. They are a code
chosen for describing the subject compactly. Nodes have to be chosen for
something else: each one must be a single step a learner can take. Nothing
forces the two to coincide, and the expert blind spot (Nathan & Petrosino
2003) predicts they don't: experts no longer experience the intermediate
steps as separate. A proposer that can only output names will therefore
under-split systematically. Since every run makes the same omission,
repeating it and aggregating does not help (§5).

### 7.2 Two different choices

Choosing "the skills" bundles two choices that should be separated.

1. **The atoms:** which distinctions between problems are real for
   learners. This is a fact about the learner population, the same for
   everyone who builds the graph.
2. **The packaging:** how many atoms go into one lesson stage, and how many
   stages into one topic. This depends on how big a step learners can take
   (Math Academy's "bite size"), and is an optimization, not a fact.

Textbook sections fail on both: they hide atoms (two problem types the
learner must learn separately share one node, so the scheduler can't track
them separately), and they are too big a step (§7.4).

### 7.3 The atoms, defined by behaviour

**Definition (exchangeable problems).** Two problems q and q′ are
*exchangeable* for a learner population if, for every learner history,
(i) the probability of answering each correctly is the same, and (ii)
practising one has the same effect on every future answer as practising the
other. A **problem type** is an equivalence class of exchangeable problems.

This is the problem-level analogue of bisimulation (§1.5), and its quotient
is unique. It is what "one skill" means at the finest grain: a set of
problems that are substitutes for each other as far as any learner can tell.
Problems that differ only in their numbers are usually exchangeable;
"subtract with borrowing" and "subtract with borrowing across a zero" are
usually not, though no textbook gives them separate sections. That is the
point: the classes are defined by what learners do, and most of them have no
names.

**Definition (atoms).** Two problem types are in the same *atom* if no
learner, at any point of learning, can do one and not the other (the skill
guide's "learn-as-a-unit"; DLM's "if the nodes are unique, we should see
cases where the mastery status on the two nodes differs").

**Proposition 7.** [Derived] In the component model of §2, problems are
exchangeable iff they have the same K(q), s_q and g_q, and the atoms are
the components after merging those that never come apart (the second
equivalence in note 16, Q1).

The proposition is easy because it assumes the component model. The real
question runs the other way: given only learner behaviour, *does* a
component model with these atoms exist, and is the minimal one unique? In
the deterministic, static case the answer is classical: the solvable-problem
sets are explained by conjunctive skills iff they are closed under
intersection, and minimal skill maps are unique (§1.2). With slips,
forgetting and practice transfer, no such representation theorem is known
(note 16, Q7).

**How to find candidate atoms without going through names.** [Lit for the
methods; their use here is our proposal]

- **Vary the problems, not the vocabulary.** For a target problem, list the
  features one could change: the numbers, the representation, which
  quantity is unknown, special cases, which method applies. A feature is a
  candidate atom boundary if changing it changes the *solution trace*: a
  different operation or a different decision. This is cognitive task
  analysis (Clark et al. 2008) done on problems instead of on an expert's
  account, and it is the method behind Koedinger & Nathan's (2004)
  difficulty factors assessment, which found that story problems were
  easier than the equivalent equations, contrary to teachers' predictions.
- **Use a solver where one exists.** If problems are solved by an explicit
  rule system (a production system, as in cognitive tutors: Anderson et al.
  1995), the rules a problem fires are a candidate K(q) with no tagging
  judgment, and the transfer between problems is predicted by shared rules
  (Singley & Anderson 1989). This is the procedural analogue of the
  Princeton path generator (§1.1).
- **Then test with learners.** A real atom has a smooth learning curve:
  error rate falls steadily with practice opportunities. A node that hides
  two atoms shows a flat or bumpy curve, or stable partial success (some
  learners do one problem type and not the other). Learning-curve analysis
  is the standard diagnostic for this in DataShop (Stamper & Koedinger
  2011; Martin et al. 2011).

### 7.4 The packaging, and why erring fine is cheap

**Proposition 8 (step size).** [Derived; toy model] Suppose a lesson that
teaches k atoms at once costs C₀ + c·k minutes (C₀ is fixed overhead:
introduction, switching, a node to schedule and review) and succeeds with
probability p^k, retried whole on failure, where p is the learner's
per-atom success. Expected minutes per atom learned are

  f(k) = (C₀/k + c) / p^k.

With C₀ = 2c:

| Learner (p) | Best k | f(best) | f(1), finest | f(10), a "textbook section" |
|---|---|---|---|---|
| 0.97 (fast) | 7 | 1.59c | 3.09c | 1.63c |
| 0.9 | 3 | 2.29c | 3.33c | 3.44c |
| 0.8 | 2 | 3.12c | 3.75c | 11.2c |
| 0.7 (slow) | 2 | 4.08c | 4.29c | 42.5c |

Three things follow.

1. **There is a best step size, and it is the learner's bite size.** The
   optimum balances overhead (favouring big steps) against compounding
   failure (favouring small ones). Setting f′ = 0 gives
   k*(C₀ + c·k*) = C₀ / ln(1/p), so k* shrinks quickly as p falls. That is Math Academy's
   "bite size" made quantitative: it depends on ln(1/p), not on the
   content.
2. **Too fine costs a bounded factor; too coarse costs an exponential one.**
   The finest packaging (k = 1) is within (1 + C₀/c)/p of the best for every
   learner, and in the table within a factor of 2. A ten-atom step costs a
   slow learner ten times the optimum. So a single fine-grained graph serves
   every learner nearly optimally, and a coarse one fails the slow ones
   badly. That is the formal reason behind Math Academy's choice to keep
   topic size fixed and fine, and vary only the amount of practice.
3. **Stages are how you get both.** Teaching a topic as 3–4 stages, each
   retried on its own (Math Academy's knowledge points), pays the overhead
   once per topic while failure costs only one stage. The model then puts no
   limit on atoms per topic from failure compounding. The limit comes
   instead from scheduling: a topic is reviewed as a unit, so its atoms
   should be forgotten at similar rates (01, Proposition 2).

The numbers are only as good as the toy model: real failed lessons don't
always succeed on retry (a step that is too big can stall indefinitely),
which makes coarse steps worse than shown.

**Two grains, two criteria.** The atoms set the grain of the *state*: what
the scheduler must track (§6's decision sufficiency applies here). The
packaging sets the grain of the *actions*: what a lesson teaches at once
(Proposition 8 applies here). A breakdown can be right on one and wrong on
the other.

### 7.5 Using a move, recognizing it, and combining moves are different atoms

Added after Anthony's second follow-up. The units of §7.3 are not only
"moves" (a proposition, a rule, an operation). For each move there are at
least three kinds of atom, and a breakdown that has one node per move
silently merges them.

- **Execution** e_m: carrying out move m when you've been told to use it
  ("by Proposition I.4, the triangles are congruent; finish the step").
- **Recognition** d_m: seeing that m applies when nothing says so, and
  choosing it over the moves it could be confused with. Recognition is
  relative to a set of alternatives, so there can be one such atom per
  context of confusable moves, not just one per move.
- **Combination** i_{m→m′}: chaining moves, carrying the output of one into
  the input of the next, in an order the problem doesn't state. This is the
  "integrative" component of §1.4, revealed by the composition effect.

**In the component model.** [Derived] These are just different components,
and which ones a problem uses is a property of how the problem is posed:

| Problem | K(q) |
|---|---|
| Cued: "use m" | {e_m} |
| Uncued, m is the only plausible move | {e_m} plus a weak d_m |
| Uncued, among confusable moves C | {e_m, d_{m∣C}} |
| Multi-step, steps not given | {e_m, e_m′, d's for each step, i_{m→m′}} |
| Multi-step, broken into given parts | {e_m, e_m′} |

Two consequences follow directly.

1. **A gate built from cued problems cannot test recognition.** By
   Proposition 6, a problem whose K(q) lacks d_m carries no information
   about d_m. Lessons naturally produce cued problems (the lesson is about
   m, so m is the expected move), so a node that passes its gate on its own
   lesson's problems has shown e_m, not d_m. The mastery-learning skill's
   rule that a stem must not name the method addresses this, but only one
   item at a time; the node structure itself has no place for d_m.
2. **Each kind is identified by a contrast.** Recognition shows up as the
   gap between cued and uncued versions of the same problem, for learners
   who solve the cued version: if P(uncued) < P(cued) beyond what slips
   explain, a d-component exists. Combination shows up as the gap between a
   multi-step problem and the product of its steps given separately. These
   are exactly the designs of difficulty factors assessment (Koedinger &
   Nathan 2004) and the composition-effect studies (Heffernan & Koedinger
   1997), so they are objective tests, not judgment.

**Evidence that recognition is learned separately.** Interleaved practice,
where problem types are mixed so the learner must choose the method,
improves later test performance over blocked practice by large margins in
mathematics, and the benefit is attributed to learning to discriminate which
method applies (Rohrer & Taylor 2007; Rohrer, Dedrick & Stershic 2015). If
recognition were part of execution, blocked practice would teach it too.

**How many nodes, then?** [Derived, counting only] For a body of material
with M moves, a breakdown with all three kinds has

  N = M (executions) + R (recognition contexts) + I (combinations),

where R is the number of (move, set of confusable alternatives) pairs that
occur uncued in the target problems, and I is the number of move sequences
whose composite shows a residual. R and I are not free choices: R is read
off the target problem set, and I is bounded above by the number of
distinct adjacent move pairs in the target problems' solutions, and settled
below that by the composition test. So the node count is a measurable
function of the target problems and the learners, not of how anyone chose to
name things.

For Euclid's *Elements*, this means the count of propositions is only M,
the execution count, and probably not even that: a proposition whose proof
is the target is itself a combination of earlier moves, and its own use in
later proofs is a separate execution and recognition. I can't give a number
for N without the target problem set; the point is that the proposition
count is a lower bound on one of three terms, not an estimate of N. Each
term also still splits by the step-size rule of §7.4 if its lesson is too
big a step.

**What this asks of the theory.** The representation question of §7.3
(note 16, Q7(a)) has to allow components of all three kinds, and the
bank-design question (Q3) has to require, for each node, problems in every
posing that exercises its components: cued, uncued among the right
alternatives, and composite. Note 16, Q7(e) asks for the identifiability
and design results.

### 7.6 Symptoms that can be measured

| Symptom | Means |
|---|---|
| First-try lesson pass rate well below target (Math Academy: 95%) | the step is too big: split it or add a stage |
| Flat or bumpy learning curve on a node | the node hides several atoms |
| Stable partial success on a node's problems | the node hides several atoms |
| Learners pass a node's own problems but fail it inside mixed review | the node has a recognition atom its lessons never practised |
| Two nodes always passed and failed together | one atom split in two: merge |
| Near-perfect from the first problem, for most learners | step below everyone's bite size; harmless, but adds overhead |

All of these need learner data. Before data, the only objective checks are
the variation method of §7.3 and the extensional comparison of §5. A useful
cold-start number is the ratio of nodes to named concepts: if a breakdown of
a textbook chapter has about as many nodes as the chapter has sections,
Math Academy's experience says it is roughly ten times too coarse.

## 8. The theorems and conjectures that would settle the process

In order of how much they would decide. Note 16 states each precisely, with
fallbacks.

- **S1. Dynamic identifiability.** Exact conditions on the problem bank and
  the teaching policy under which (U, K, G, memory parameters) are
  identified by longitudinal answers, and the exact equivalence classes
  otherwise. Settles which questions about a breakdown data can answer, and
  therefore which disagreements are worth having.
- **S7. What the skills are, and their grain** (added after the others,
  listed here by value). A representation theorem saying when learner
  behaviour is explained by atoms, with the minimal set unique; the sample
  cost of detecting a hidden atom inside a node; the optimal packaging of
  atoms into stages and topics across learners of different bite size;
  identifiability of the three kinds of atom (execution, recognition,
  combination) from cued, uncued and composite problems; and
  a proof that a proposer which can only name concepts cannot recover the
  atoms, while one asked about pairs of problems can.
- **S2. Canonical structure.** Existence, uniqueness and characterization
  of the minimal decision-sufficient breakdown (definition 1 or 2 of §6),
  with a stability bound (a small change in the learner population moves it
  a little). Settles what "objectively best" means.
- **S3. Test value and bank design.** The optimal gate under the component
  model with forgetting, and the smallest bank that both identifies the
  structure and supports the gates. Includes whether path-composition
  generators (Princeton-style) produce identifying banks with high
  probability, despite the missing identity rows of Prop. 1.
- **S4. Building from noisy proposers.** Sample and query complexity of
  recovering the structure from a biased proposer (an LLM that over-asserts
  edges, with correlated errors) plus learner data; the optimal exploration
  rate given that gated edges seal themselves.
- **S5. Confluent extension.** That local split/merge refinement, in any
  order, converges to the same structure as building from scratch.
- **S6. Identifiable embeddings.** A training objective on problem content
  and learner data whose optimum recovers K up to the S1 equivalences, with
  generalization to unseen problems.

## 9. What this means for us now

Most of this needs data we don't have yet. Five things don't:

1. **Make problems, not topics, the unit**, and generate them by composition
   where the domain allows (4th-grade arithmetic does: a problem is a chain
   of operations). Then K(q) comes from the generator, not from tagging.
   This is the Princeton move, applied to procedures.
2. **Measure the breakdown procedure's consistency extensionally** (§5):
   several runs of the mastery-learning skill's procedure on the prototype's
   target, compared by overlap matrix. That gives a baseline number before
   anything else changes.
3. **Log what identifies structure.** Every answer with timestamps and K(q)
   (already the plan in [07](07-learned-models.md)), and the order in which
   the player chose ready topics. Prop. 2 needs the timing, and Prop. 3
   needs the order.
4. **Record every edge as a hypothesis with a reason and a confidence**, as
   the skill already requires, and add a confidence threshold
   (Prop. 4), so the data can later overturn it.
5. **Build the 4th-grade node list from problem variations, not from named
   topics** (§7.3), and compare the node count with the number of named
   concepts in a standard 4th-grade syllabus. Expect several times more
   nodes; about as many is the textbook failure mode.

## References

- Abel, D., Hershkowitz, D. E. & Littman, M. L. (2016). Near optimal
  behavior via approximate state abstraction. *ICML*.
- Airasian, P. W. & Bart, W. M. (1973). Ordering theory: a new and useful
  measurement model. *Educational Technology* 13(5).
- Anderson, J. R., Corbett, A. T., Koedinger, K. R. & Pelletier, R. (1995).
  Cognitive tutors: lessons learned. *J. Learning Sciences* 4(2).
- Arora, S. & Goyal, A. (2023). A theory for emergence of complex skills and
  language models. arXiv:2307.15936.
- Barnett, N. & Crutchfield, J. P. (2015). Computational mechanics of
  input–output processes. *J. Statistical Physics* 161.
- Belova, M., Xiao, J., Tuli, S. & Jha, N. K. (2025). GraphMERT: efficient
  and scalable distillation of reliable knowledge graphs from unstructured
  data. arXiv:2510.09580.
- Benedetto, L. et al. (2023). A survey on recent approaches to question
  difficulty estimation from text. *ACM Computing Surveys* 55(9).
- Cen, H., Koedinger, K. & Junker, B. (2006). Learning Factors Analysis.
  *ITS 2006*.
- Clark, R. E., Feldon, D., van Merriënboer, J., Yates, K. & Early, S.
  (2008). Cognitive task analysis. In *Handbook of Research on Educational
  Communications and Technology*, 3rd ed.
- Chen, Y., Liu, J., Xu, G. & Ying, Z. (2015). Statistical analysis of
  Q-matrix based diagnostic classification models. *JASA* 110.
- Chen, Y., González-Brenes, J. P. & Tian, J. (2016). Joint discovery of
  skill prerequisite graphs and student models. *EDM 2016*.
- Cheng, Y. (2009). When cognitive diagnosis meets computerized adaptive
  testing. *Psychometrika* 74.
- Chernoff, H. (1959). Sequential design of experiments. *Annals of
  Mathematical Statistics* 30.
- de la Torre, J. & Chiu, C.-Y. (2016). A general method of empirical
  Q-matrix validation. *Psychometrika* 81.
- Dedhia, B., Kansal, Y. & Jha, N. K. (2025). Bottom-up domain-specific
  superintelligence: a reliable knowledge graph is what we need.
  arXiv:2507.13966.
- Desmarais, M. C. & Naceur, R. (2013). A matrix factorization method for
  mapping items to skills and for enhancing expert-based Q-matrices.
  *AIED 2013*.
- Doignon, J.-P. (1994). Knowledge spaces and skill assignments. In
  *Contributions to Mathematical Psychology, Psychometrics, and
  Methodology*. Springer.
- Doignon, J.-P. & Falmagne, J.-C. (1985). Spaces for the assessment of
  knowledge. *Int. J. Man-Machine Studies* 23.
- Düntsch, I. & Gediga, G. (1995). Skills and knowledge structures. *British
  J. Math. Stat. Psychology* 48.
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
  cognitive diagnosis models. *Psychometrika* 88. arXiv:2104.02143.
- Guigues, J.-L. & Duquenne, V. (1986). Familles minimales d'implications
  informatives résultant d'un tableau de données binaires. *Math. Sci.
  Humaines* 95.
- Heffernan, N. T. & Koedinger, K. R. (1997). The composition effect in
  symbolizing. *Proc. Cognitive Science Society*.
- Heller, J. (2017). Identifiability in probabilistic knowledge structures.
  *J. Mathematical Psychology* 77.
- Hyvärinen, A. & Morioka, H. (2016). Unsupervised feature extraction by
  time-contrastive learning and nonlinear ICA. *NeurIPS*.
- Junker, B. W. & Sijtsma, K. (2001). Cognitive assessment models with few
  assumptions. *Applied Psychological Measurement* 25.
- Kansal, Y. & Jha, N. K. (2026). Knowledge graphs are implicit reward
  models: path-derived signals enable compositional reasoning.
  arXiv:2601.15160.
- Kearns, M. & Singh, S. (2002). Near-optimal reinforcement learning in
  polynomial time. *Machine Learning* 49.
- Khemakhem, I., Kingma, D., Monti, R. & Hyvärinen, A. (2020). Variational
  autoencoders and nonlinear ICA: a unifying framework. *AISTATS*.
- Koedinger, K. R. & Nathan, M. J. (2004). The real story behind story
  problems: effects of representations on quantitative reasoning. *J.
  Learning Sciences* 13(2).
- Koedinger, K. R., McLaughlin, E. A. & Stamper, J. C. (2012). Automated
  student model improvement. *EDM 2012*.
- Koedinger, K. R., Stamper, J. C., McLaughlin, E. A. & Nixon, T. (2013).
  Using data-driven discovery of better student models to improve student
  learning. *AIED 2013*.
- Lan, A. S., Waters, A. E., Studer, C. & Baraniuk, R. G. (2014). Sparse
  factor analysis for learning and content analytics. *JMLR* 15.
- Li, L., Walsh, T. J. & Littman, M. L. (2006). Towards a unified theory of
  state abstraction for MDPs. *ISAIM*.
- Littman, M. L., Sutton, R. S. & Singh, S. (2002). Predictive
  representations of state. *NeurIPS*.
- Liu, J., Xu, G. & Ying, Z. (2012). Data-driven learning of Q-matrix.
  *Applied Psychological Measurement* 36.
- Liu, R. & Koedinger, K. R. (2017). Closing the loop: automated data-driven
  cognitive model discoveries lead to improved instruction and learning
  gains. *JEDM* 9(1).
- Martin, B., Mitrovic, A., Koedinger, K. R. & Mathan, S. (2011).
  Evaluating and improving adaptive educational systems with learning
  curves. *User Modeling and User-Adapted Interaction* 21.
- Moore, S. et al. (2024). Automated generation and tagging of knowledge
  components from multiple-choice questions. *L@S 2024*. arXiv:2405.20526.
- Naghshvar, M. & Javidi, T. (2013). Active sequential hypothesis testing.
  *Annals of Statistics* 41.
- Nathan, M. J. & Petrosino, A. (2003). Expert blind spot among preservice
  teachers. *American Educational Research Journal* 40(4).
- Okawa, M., Lubana, E. S., Dick, R. P. & Tanaka, H. (2023). Compositional
  abilities emerge multiplicatively. *NeurIPS*.
- Phillips, D. C. & Kane, M. (1974). Hierarchies as tested by learning
  outcomes. (Cited in the mastery-learning skill's graph standards.)
- Rohrer, D., Dedrick, R. F. & Stershic, S. (2015). Interleaved practice
  improves mathematics learning. *J. Educational Psychology* 107(3).
- Rohrer, D. & Taylor, K. (2007). The shuffling of mathematics problems
  improves learning. *Instructional Science* 35.
- Scheines, R., Silver, E. & Goldin, I. (2014). Discovering prerequisite
  relationships among knowledge components. *EDM 2014*.
- Schrepp, M. (2003). A method for the analysis of hierarchical dependencies
  between items of a questionnaire. *Methods of Psychological Research* 8.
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
- Stamper, J. C. & Koedinger, K. R. (2011). Human-machine student model
  discovery and improvement using DataShop. *AIED 2011*.
- Stephen, J. & Jha, N. K. (2026). Knowledge graph-driven expert-level
  reasoning for neuroscience. arXiv:2605.25183.
- Tatsuoka, K. K. (1983). Rule space: an approach for dealing with
  misconceptions based on item response theory. *J. Educational
  Measurement* 20.
- de la Torre, J. (2008). An empirically based method of Q-matrix validation
  for the DINA model. *J. Educational Measurement* 45.
- *KCluster: an LLM-based clustering approach to knowledge component
  discovery* (2025). *EDM 2025*. arXiv:2505.06469.
- Xu, X., Chang, H. & Douglas, J. (2003). A simulation study to compare CAT
  strategies for cognitive diagnosis. *AERA*.
- Zimmermann, R. S., Sharma, Y., Schneider, S., Bethge, M. & Brendel, W.
  (2021). Contrastive learning inverts the data generating process. *ICML*.
