# What makes a skill breakdown or a test problem objectively good

Theory note, 2026-11-24. The project lead's question: prerequisite breakdowns made by
an AI (or an expert) change from day to day, and so does the quality of the
test problems. Is there a mathematical theory that says how good a breakdown
of a skill into subskills is, and how good a problem is for testing a skill,
without judging plain-language descriptions? What theorems or conjectures
would settle the best process for building and extending the DAG?

The self-contained research ask is
[archive/16-skill-structure-ask.md](archive/16-skill-structure-ask.md).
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
treats that separately. The domain is given as a distribution of problems,
never as a list of named concepts. Before any data, the units (atoms) are the
classes of solution steps that never occur apart in the domain, and the
unnamed nodes are the gaps between minimal pairs of problems: what one
problem's solution does that its nearest simpler problem's does not. After
data, atoms are the factors of the transfer kernel, and the hypothesis that
the two coincide is testable. The section is organized as a procedure plus
theorems that the documented failure modes cannot occur under it, with what
remains confined to three named, testable hypotheses. The step size has a closed-form trade-off in
which steps that are too fine cost a bounded factor and steps that are too
coarse cost an exponential one.

What does not exist yet, and is the research ask: identifiability theory for
the dynamic model; a proof that the "best" breakdown is unique and how to
find it; and complexity results for building it from noisy proposers (an
LLM) plus learner data. Section 8 lists them; note 16 states them for
external researchers.

## 1. Literature map

### 1.1 The Princeton knowledge-graph work the project lead mentioned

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
  positive gate, as [08](archive/08-realistic-laws-answer.md) requires).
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
are worded. So the day-to-day disagreement the project lead describes can be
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
g_q from φ(q). What gets embedded matters. An embedding of problem *text*
clusters problems by topic vocabulary, which reproduces the named-concept
partition that §7.1 shows is too coarse. The input should be the problem's
solution trace, step by step: embed steps, cluster them into step types,
and choose the clustering resolution by its stability across resamples and
across repeated proposer runs; then merge inseparable steps (§7.3).

The embedding is judged by the same criteria, on **held-out problems**:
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

> Moved to [`procedure/P.md`](../../procedure/P.md) (decision 2026-11-30 "Note 15 §7 moves to procedure/P.md"). The numbering is kept there, so "note 15 §7.N" means P §7.N. Each heading below is kept as a pointer.

### 7.1 What the theory must exclude

Moved to [P 7.1](../../procedure/P.md#71-what-the-theory-must-exclude).

### 7.2 What is given: the domain as a problem distribution

Moved to [P 7.2](../../procedure/P.md#72-what-is-given-the-domain-as-a-problem-distribution).

### 7.3 The procedure

Moved to [P 7.3](../../procedure/P.md#73-the-procedure).

### 7.4 What the procedure guarantees

Moved to [P 7.4](../../procedure/P.md#74-what-the-procedure-guarantees).

### 7.5 Testing the hypotheses with learner data

Moved to [P 7.5](../../procedure/P.md#75-testing-the-hypotheses-with-learner-data).

### 7.6 Granularity: two grains, two criteria

Moved to [P 7.6](../../procedure/P.md#76-granularity-two-grains-two-criteria).

### 7.7 The documented cases, run through the procedure

Moved to [P 7.7](../../procedure/P.md#77-the-documented-cases-run-through-the-procedure).

### 7.8 What the follow-up results settle

Moved to [P 7.8](../../procedure/P.md#78-what-the-follow-up-results-settle).

### 7.9 Rules from the first trial run

Moved to [P 7.9](../../procedure/P.md#79-rules-from-the-first-trial-run).

### 7.10 Rules for the inputs the procedure takes on trust

Moved to [P 7.10](../../procedure/P.md#710-rules-for-the-inputs-the-procedure-takes-on-trust).

### 7.11 Rules for gates, generators and ties

Moved to [P 7.11](../../procedure/P.md#711-rules-for-gates-generators-and-ties).

### 7.12 Rules for pricing the DAG, decisions, forcing with coupled givens, and readings

Moved to [P 7.12](../../procedure/P.md#712-rules-for-pricing-the-dag-decisions-forcing-with-coupled-givens-and-readings).

### 7.13 Edges are containment in execution

Moved to [P 7.13](../../procedure/P.md#713-edges-are-containment-in-execution).

### 7.14 Choosing the gates, and what a gate certifies

Moved to [P 7.14](../../procedure/P.md#714-choosing-the-gates-and-what-a-gate-certifies).

### 7.15 Rules from the first independent review

Moved to [P 7.15](../../procedure/P.md#715-rules-from-the-first-independent-review).

### 7.16 The worked solution comes first (rules from the answer-only guides)

Moved to [P 7.16](../../procedure/P.md#716-the-worked-solution-comes-first-rules-from-the-answer-only-guides).

### 7.17 Three conflicts in this section, resolved (2026-11-25)

Moved to [P 7.17](../../procedure/P.md#717-three-conflicts-in-this-section-resolved-2026-11-25).

### 7.18 From a sampled family to a hands-on item (rules from note 38)

Moved to [P 7.18](../../procedure/P.md#718-from-a-sampled-family-to-a-hands-on-item-rules-from-note-38).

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
  atoms into stages and topics across learners of different bite size; and
  a proof that a proposer which can only name concepts cannot recover the
  atoms, while one asked about pairs of problems can.
- **S8. Trace atoms are behavioural atoms** (added with the §7 revision;
  answered in [note 18](archive/18-skill-atoms-and-granularity-answer.md)). Anchored Boolean factorizations of transfer are unique
  and recoverable in polynomial time; production-system learners with local
  updates satisfy the bridge; and no domain-only criterion (MDL included)
  can certify that a solver's step types are the learner's units.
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
4. ~~**Record every edge as a hypothesis with a reason and a confidence**,
   so the data can later overturn it.~~ Superseded (§7.17 item 3): an edge
   is a containment fact certified from the gate's routes, recorded with
   its certificate, and learner data never change it.
5. **Build node lists from traces and minimal pairs, not from named
   topics**: follow the procedure of §7.3, so that the guarantees of §7.4
   hold before any learner sees the content. The node count compared with a syllabus's named concepts is a
   description, not a test.

## References

- Abel, D., Hershkowitz, D. E. & Littman, M. L. (2016). Near optimal
  behavior via approximate state abstraction. *ICML*.
- Airasian, P. W. & Bart, W. M. (1973). Ordering theory: a new and useful
  measurement model. *Educational Technology* 13(5).
- Anderson, J. R., Corbett, A. T., Koedinger, K. R. & Pelletier, R. (1995).
  Cognitive tutors: lessons learned. *J. Learning Sciences* 4(2).
- Arora, S., Ge, R., Kannan, R. & Moitra, A. (2012). Computing a
  nonnegative matrix factorization, provably. *STOC*.
- Arora, S. & Goyal, A. (2023). A theory for emergence of complex skills and
  language models. arXiv:2307.15936.
- Barkallah, S., Bailey, L., Wen, K., Abouzaid, M. & Ma, T. (2026).
  Pseudo-formalization for automatic proof verification. arXiv:2605.20531.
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
- Donoho, D. & Stodden, V. (2003). When does non-negative matrix
  factorization give a correct decomposition into parts? *NeurIPS*.
- Düntsch, I. & Gediga, G. (1995). Skills and knowledge structures. *British
  J. Math. Stat. Psychology* 48.
- Ellis, K. et al. (2021). DreamCoder: bootstrapping inductive program
  synthesis with wake-sleep library learning. *PLDI*.
- Esary, J. D., Proschan, F. & Walkup, D. W. (1967). Association of random
  variables, with applications. *Annals of Mathematical Statistics* 38.
- Falmagne, J.-C. & Doignon, J.-P. (2011). *Learning Spaces*. Springer.
- Ferns, N., Panangaden, P. & Precup, D. (2004). Metrics for finite Markov
  decision processes. *UAI*.
- Ganter, B. & Wille, R. (1999). *Formal Concept Analysis: Mathematical
  Foundations*. Springer.
- Givan, R., Dean, T. & Greig, M. (2003). Equivalence notions and model
  minimization in Markov decision processes. *Artificial Intelligence* 147.
- Grünwald, P. (2007). *The Minimum Description Length Principle*. MIT
  Press.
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
- Koedinger, K. R. & McLaughlin, E. A. (2016). Closing the loop with
  quantitative cognitive task analysis. *EDM 2016*.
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
- Math Academy Podcast #4, part 2 (2024). Knowledge graph engineering:
  mental models and war stories.
  https://justinmath.com/math-academy-podcast-4-part-2/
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
- Plotkin, G. D. (1970). A note on inductive generalization. *Machine
  Intelligence* 5.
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
