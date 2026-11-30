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

Revised 2026-11-24 after Anthony's follow-ups. Before anything can be
organized into a graph, someone has to decide *what the skills are*, and how
finely to cut them. This is where AI breakdowns fail most often. The section
is built the way a mathematical answer should be: a positive procedure, and
theorems that the failure modes cannot occur when it is followed. §7.1 lists
the failures the theorems must exclude, from documented cases. §7.2 fixes
what is given. §7.3 is the procedure. §7.4 states what it guarantees, and
under which hypotheses; every failure ends up either impossible or a
violation of a named, testable hypothesis. §7.5 is how the hypotheses are
tested with learner data. §7.6 gives the two grains, §7.7 runs the
documented cases through the procedure, §7.8 records how the follow-up
results (notes 18 and 20) turn its remaining choices into rules, and §7.9
adds the rules from the first trial run (notes 21 and 22), and §7.10 the
rules for setting its inputs (notes 24 and 26), §7.11 the rules for
gates, generators and ties (notes 27 and 28), and §7.12 the rules for
pricing the DAG, reading decisions, forcing when givens are coupled, and
free readings (notes 29–32), §7.13 fixes the edges by containment in
execution, §7.14 says how gates are chosen and what they certify
(notes 33–35), §7.15 adds the rules from the first independent review,
§7.16 puts the worked solution first (reviewed in note 40), and §7.17
resolves three conflicts between earlier and later rules.

**Scope (decision 2026-11-25).** The DAG is fixed up front from content
analysis and never formed or revised from learner data. Wherever this
section uses a gate probability, a transfer kernel, a learning law or
"data" (§7.5, the priors of §7.10 item 1, the worlds of §§7.11–7.12), it
enters only as a fixed declared convention or as evaluation after release;
none of it changes an edge. The edges are fixed by containment in
execution (§7.13); the pricing rules decide only what containment leaves
open. For the lesson availability check and the review price of feasible
choices, see [note 34](34-content-blind-pricing-resolution.md).

### 7.1 What the theory must exclude

Asked for the skills in a subject, an LLM (or a textbook-trained expert)
lists the subject's *named* concepts: the section headings of a textbook.
Math Academy's experience says the right nodes are about ten times finer.
Skycak: "a typical calculus textbook might consist of 100 steps (10 chapters
× 10 sections in each chapter). But in our calculus course, we have about
1000 steps (~300 topics × 3-4 knowledge points …)"; their content is "about
10x more finely scaffolded than what you'd find elsewhere" (*The Math
Academy Way*, p. 217). Most of those steps have no common name. They are the
special cases, the choices between methods, and the combinations that a
textbook leaves to "a logical leap that wasn't explicitly covered" (p. 402).
When a lesson's pass rate falls short of their 94–95% benchmark ("75% or
something like that"), they find the knowledge point where learners fail
and add an intermediate one or split the topic; one curriculum author
estimates using the split tool about 500 times (Math Academy Podcast #4,
part 2).

Three documented cases show what the missing units look like.

- **Geometry area (DataShop; Stamper & Koedinger 2011).** A cognitive
  tutor's model had a component "compose-by-addition" for problems such as
  "the area of a square minus the area of a circle inside it". Its learning
  curve was flat: error rates did not fall with practice. In most of its
  problems the tutor's worksheet already had columns for the two
  intermediate areas; in four, the student had to set those subgoals
  themselves. Giving those four a new component, "decompose", lowered AIC
  and BIC, and a tutor redesigned around it reached mastery in 25% less time
  (Koedinger, Stamper, McLaughlin & Nixon 2013).
- **Writing expressions for story problems (Koedinger & McLaughlin
  2016).** On the "class" item, students wrote the two one-operator
  expressions 62+b and 62−f correctly 75% and 70% of the time, so both about
  53% of the time; they wrote the two-operator expression 62+62−f 13% of the
  time. The ratio 0.13/0.53 ≈ 0.25 is the probability of composing given
  both parts. The missing skill is placing one expression inside another,
  which no syllabus names. Practice on bare substitution problems, which
  look nothing like story problems but exercise that nesting, transferred
  to the story items.
- **Math Academy's stages.** A topic is a "vanilla" case and then one twist
  per knowledge point ("negative numbers or odd exponents", then "fractions
  or radicals"), the last often combining them. Even a narrow-sounding
  topic such as adding fractions with unlike denominators sits on two
  separate prerequisites, a version "using models" and "adding fractions and
  whole numbers" (*The Math Academy Way*, p. 70).

**The failure mode, stated exactly.** Named concepts partition problems by
*what is computed*: an area, an expression for a story, a sum of fractions.
The units learners acquire separately are distinguished by *what the solver
must produce or decide*: whether a subgoal is given or must be created, how
deeply one expression nests in another, which special case applies, which
representation is used. Those features cut across the named concepts, so
the partition by names is coarser than the partition learners need, and the
error is systematic, not random. It shows in data as flat or bumpy learning
curves, as a composite much harder than the product of its parts, and as a
pass rate that drops at one stage.

**Why names are the wrong units.** [Derived, informal] Names exist to
communicate content between people who already know it; they are a code
chosen for describing the subject compactly, and they name results, not the
moves that produce them. Nodes have to be chosen for something else: each
must be a single step a learner can take. The expert blind spot (Nathan &
Petrosino 2003) and the finding that experts omit a third to three-quarters
of decision steps (Clark et al. 2008) predict that the two codes differ
exactly at the decisions and compositions. A proposer that outputs names
will therefore under-split, every run the same way, so repeating it and
aggregating does not help (§5).

### 7.2 What is given: the domain as a problem distribution

**Definition (domain).** A domain is a triple (𝒬, D, ✓): a problem space 𝒬,
a target distribution D over 𝒬 (the problems someone with the skill must be
able to solve, with their frequencies), and a correctness checker ✓.
Mastering the domain means solving draws from D reliably over time (§2).

Source material is used only to estimate D: its exercises, worked examples
and exam problems are samples, and a generator can extend them. Its headings
and named concepts are never input to the construction below. That is a
deliberate choice, and it is the whole fix for §7.1 at the level of inputs:
the named partition cannot be reproduced if it is never read.

Choosing the skills bundles two further choices that should be kept apart.

1. **The atoms:** which distinctions between problems are real for
   learners. A fact about the domain and the learner population.
2. **The packaging:** how many atoms go into one lesson stage, and how many
   stages into one topic. An optimization that depends on how big a step
   learners can take (§7.6).

Which source material to sample, how to weight it, how a declared scope
restricts D, and what a build stores as the domain are settled in
[note 39](39-sampling-the-domain-resolution.md) (rules S1–S5: sample from
instruments built to sample the target, pool independent forms, filter a
scope by the publisher's tags, store the domain, and keep the source's
answer format out of the problem).

After the source methods are checked and their units anchored, bind the
givens to visible objects and choose a shared gesture for each step type.
Certify the layout, all admitted routes and the family parameter range
before selecting gates. The rules are §7.18 (from the
[resolution of problem 38](38-hands-on-task-resolution.md)).

### 7.3 The procedure

**In plain terms.** The only reliable way to find out what a skill consists
of is to look at the skill being exercised: a worked solution to a concrete
problem. Split the solution into its separate steps, even if you don't yet
understand them. For each step, find or write a problem that exercises it on
top of things already known. Recurse on any step that is itself unfamiliar
until every step is one the learner can already do. Then line up worked
solutions of slightly different problems: whatever the harder one's solution
does that the easier one's doesn't is a unit, and most such differences have
no name. (This is the procedure Anthony's group arrived at for self-study
with a notebook.) The rest of this section states it exactly; §7.4 proves
what it guarantees.

**Ingredients.**

- *The domain* (𝒬, D, ✓) of §7.2. 𝒬 contains every problem that can be
  posed, including practice problems outside the support of D.
- *Traces.* A trace is a worked solution to one problem, written as a list
  of separate steps. A step is either an *operation* (something done to the
  current state: simplify, substitute, compute an area) or a *decision*
  (choosing between methods or rules that could apply, together with the
  feature of the problem that settles the choice). A *solver* is a set Σ of
  step types and a map q ↦ τ(q) ⊆ Σ giving the step types in q's solution.
  The solver can be a program, a production system (Anderson et al. 1995),
  or solutions written step by step in a fixed format. Every trace must
  solve its problem, checked by executing it where steps are executable and
  by ✓ on the result.
- *The steps are the ones a person performs.* A fully formal derivation
  (every inference explicit, as a proof assistant needs) is the wrong trace:
  it spells out steps nobody performs separately, and it can take a
  different route from the one people take. What is wanted is the
  semi-formal solution a careful teacher would write: every step a learner
  actually takes, each one explicit. Over-detail within that is harmless
  (Theorem 2).
- *A concrete format: pseudo-formal solutions.* Barkallah, Bailey, Wen,
  Abouzaid & Ma (2026) write a proof as modules (P, c, π): premises, a
  conclusion and a short natural-language argument, linked by a DAG of which
  modules invoke which, and check each module on its own. Their "good"
  proofs bound each module's length, so each check needs little context.
  That is the trace format wanted here, with one change of criterion: they
  refine a module until a *verifier* can check it in one step; a trace
  refines a module to one production the *learner* performs. Section
  7.15 item 6 determines which such productions belong to B.
  Two additions turn module instances into step types.
  First, a decision (which method, because of which feature) is written as
  its own module, not left implicit in an argument. Second, two modules from
  different solutions are the same step type when their premise–conclusion
  schemas generalize to a common one with the problem-specific values
  abstracted away; the least general such schema is unique (anti-unification,
  Plotkin 1970). That makes the *candidate* step types a computation, but
  not a certified one: [note 18](18-skill-atoms-and-granularity.md) (Q9) shows that no computation on domain texts,
  checked solutions and traces, anti-unification included, can decide
  whether learners share a step across two contexts or learn it separately
  in each. Two correct solvers, one with a shared rule and one with a
  context-specific copy, see identical domain data. Whether two candidate
  instances are one step is settled only by transfer between them (§7.5).
  Their per-module checking supplies the "every trace solves its problem"
  requirement for proofs and other non-executable solutions.
- *The base repertoire* B ⊆ Σ contains the operations assumed reliable on
  entry. Declare B by the direct-gesture rule of §7.15 item 6.
- Where several solvers are possible, take the one with the shortest
  description of solver plus traces over D (minimum description length;
  Grünwald 2007), the criterion library-learning systems use to find
  reusable subroutines in a corpus of programs (Ellis et al. 2021). By the
  same result in [note 18](18-skill-atoms-and-granularity.md), MDL is a tie-breaking convention for the candidate,
  not a guarantee: it certifies the learner's units only if the solver
  language already excludes the wrong alternatives.

**Definitions.** Let Σ_D = (⋃_{q∈supp D} τ(q)) \ B, the new steps the
domain needs. Two steps σ, σ′ ∈ Σ_D are *inseparable* if every problem in 𝒬
whose trace contains one contains the other. An *atom* is an inseparability
class; A(q) is the set of atoms in τ(q). Order problems by q ≤ q′ iff
A(q) ⊆ A(q′); a *minimal pair* in a bank is q < q′ with no bank problem
strictly between, and its *gap* is A(q′) \ A(q). A problem's *integrative
set* is I(q′) = A(q′) \ ⋃_{q<q′} A(q), the atoms it needs beyond everything
below it. An *anchor* of atom a is a problem q_a with A(q_a) = {a} ∪ P,
where every atom in P comes earlier in a fixed order (it isolates a on top
of what is already known).

**Proposition 9 (gaps).** [Derived]
(a) The atoms of a bank are recovered as the union of all gaps of minimal
pairs together with the atom sets of minimal problems.
(b) A gap with more than one atom is a *leap*: going from q to q′ requires
learning several atoms with no problem in between that isolates one. A
leap of g atoms can be split by adding g − 1 problems with intermediate atom
sets, and no fewer.
(c) For any problem q′, its *integrative set*
I(q′) = A(q′) \ ⋃_{q<q′} A(q) is the set of atoms it needs beyond
everything below it. I(q′) ≠ ∅ means q′ carries content of its own, which
must be taught in some stage and tested by some gate item.

*Proof.* (a) Every atom a occurs in some problem; take a ≤-minimal problem
containing it; either it is minimal in the bank or it has a predecessor not
containing a, giving a minimal pair whose gap contains a. (b) A chain from q
to q′ through the bank increases the atom set strictly at each step, so it
has at most |gap| steps, and splitting into singletons needs |gap| − 1
intermediate problems. (c) Definition. ∎

Part (c) is the exact form of the skill guide's "ask what B needs beyond its
parts" and of the composition effect: an integrative atom is a step in the
composite's trace that is in none of its parts' traces. A named concept is,
in these terms, typically a *problem family whose internal minimal pairs
have not been written*: the textbook presents the vanilla case and the full
case, and the gap between them is a leap. The unnamed nodes are the gaps.

**Procedure P.**

1. *Sample.* Draw a bank Q₀ from D (the source's exercises and worked
   examples, extended by a generator).
2. *Trace.* Write τ(q) for every q in the bank, at the grain of a person's
   steps, and verify each.
3. *Split.* Group the steps in Σ_D into candidate atoms by co-occurrence in
   the bank. For each pair of steps in one candidate, try to write a
   problem in 𝒬 whose trace contains one and not the other; if one exists,
   add it to the bank and split the candidate. Repeat until no candidate
   splits. (Each split strictly refines a partition of the finite set Σ_D,
   so this terminates.) Co-occurrence only proposes candidates: a merge
   stands only with a stopping certificate that no problem in 𝒬 separates
   the pair (hypothesis (A), §7.4; §7.8 item 6). Executions, inferences and
   recognitions always have a separating problem, their own single-step
   gate (§7.15 items 9–10), so they are never merged (§7.17 item 2).
4. *Anchor.* Order the atoms so that each has an anchor in the bank; write
   anchors where missing. The order is a *requirement* order relative to
   the declared problem formats, not a learning-gate order; the edges
   shipped are the containment edges of §7.13, and the pricing of §7.9
   item 2 applies only to the choices containment leaves open (§7.17
   item 1).
5. *Fill gaps.* For every admissible atom set that will be taught, find a
   chain from the base to it that adds one atom at a time through atom sets
   that real problems have, adding problems where needed (Proposition 9b).
   This needs hypothesis (Acc) of §7.4: anchors alone do not guarantee it.
6. *Package.* A stage is a set of bank problems with the same atom set; a
   topic is a chain of stages along minimal pairs, the first stage being an
   anchor. Group stages into topics by the lesson-grain criterion of §7.6.
   Every integrative atom is taught by the stage whose problems first
   contain it.

Nothing in P reads a name. A proposer (an LLM, an expert) is used only for
local, checkable tasks: write a trace, write a problem whose trace contains
one given step and not another, write a problem between two given problems.

### 7.4 What the procedure guarantees

Hypotheses, each a stated assumption that can be tested (§7.5):

- **(T) Faithful traces.** τ(q) is the set of steps a learner who solves q
  performs, and every learner who solves q uses that method (one method per
  problem; see "Alternative methods" in note 16).
- **(Bs) Correct base.** Learners execute the steps in B reliably.
- **(H) Identical elements.** Learners follow the component model of §2
  with components equal to atoms: K(q) = A(q), and practice transfers
  between problems only through shared atoms, in the sense of §7.5 (a
  Boolean Gram transfer kernel on the scale where the response law makes
  it additive).
- **(A) Anchorability.** For any two steps that some problem in 𝒬 separates,
  P's search in step 3 finds such a problem, and every atom has an anchor
  in 𝒬. Concluding that *no* separating problem exists needs a stopping
  certificate (an exhaustive bank or a complete search), not just a failed
  attempt.
- **(Acc) Accessibility.** Every atom set that a problem in 𝒬 has, other
  than the empty one, contains an atom whose removal leaves an atom set
  that some problem in 𝒬 has. This is the "learning smoothness" axiom of
  learning spaces (§1.2) applied to atom sets. [note 18](18-skill-atoms-and-granularity.md) gives the counterexample
  without it: with admissible sets ∅, {a}, {a,b}, {c}, {a,b,c}, every atom
  has an anchor, yet the step from {c} to {a,b,c} cannot be split.

**Theorem 1 (the units are unique and do not depend on names).** [Derived]
Under (A), the atom partition P returns is the inseparability partition of
Σ_D over 𝒬. It is the unique coarsest partition of Σ_D such that every
problem's steps are a union of blocks. It is a function of (𝒬, τ, B) alone,
so two runs that agree on traces and base agree on the units, however
anyone names them.

*Proof.* Inseparability is an equivalence relation, and every τ(q) \ B is a
union of its classes. Conversely, if a partition has every τ(q) \ B as a
union of blocks, two steps in one block cannot be separated by any problem,
so each block lies inside an inseparability class. Step 3 merges only steps
it cannot separate and, under (A), separates every separable pair. ∎

*What this excludes.* A node that bundles separable steps, which is what a
named concept like "compose-by-addition" is, would be a block that some
problem exercises only partly. Theorem 1 says the output has no such block.
It also excludes the opposite error: two nodes that no problem can exercise
apart cannot both appear, because they would be one inseparability class.

**Theorem 2 (writing steps too finely is harmless; too coarsely is
detectable).** [Derived] (a) If a solver's step types are refined (a step
type replaced by a sequence of finer ones), the atoms change only by
splitting atoms whose finer steps some problem separates; finer steps that
always occur together merge back, and finer steps in B drop out. (b) If two
step types that some problem separates are written as one, Theorem 1's
partition is coarser than the one a faithful trace gives, and the merged
atom has a problem that exercises it only partly under (T), so its stage
mixes two atom sets.

*Proof.* (a) Inseparability is computed on the refined vocabulary; refined
steps with identical occurrence sets form one class. (b) By Theorem 1 applied
to the faithful vocabulary. ∎

**Theorem 3 (no leaps).** [Derived] Under (Acc), every admissible atom set
is reached from the base by a chain of admissible sets each adding exactly
one atom, so step 5 always succeeds and every stage's atom set exceeds the
one before it by exactly one atom. Under (H) and the gate model of §2, a
learner who has mastered every earlier stage then faces exactly one
unlearned atom at each new stage, so its lesson succeeds with probability
ρ_a ∏_{v∈G(a)} R_v, with no product over several new atoms. Without (Acc)
the theorem fails (the counterexample under (Acc)).

*Proof.* Apply (Acc) repeatedly, removing one atom at a time, to get a
descending chain to ∅; reverse it. Step 6 builds stages along it. ∎

*What this excludes.* The textbook "logical leap", where a worked example
shows one case and the exercise needs another, is a gap of two or more
atoms. Theorem 3 says P produces none, and Proposition 8 says why that
matters: the cost of a step grows exponentially in the atoms it adds.

**Theorem 4 (completeness: mastering the nodes means mastering the
domain).** [Derived] Under (T), (Bs) and (H), a learner whose recall is at
least r on every atom of every stage that P outputs answers a problem q
drawn from D correctly with probability at least
g_q + (1 − s_q − g_q) r^{|A(q)|}. In particular, there is no problem in D
that a learner who has mastered every node fails for want of a skill: the
only remaining causes are slip and forgetting.

*Proof.* Every atom of every problem in supp D occurs in some stage (step 6
teaches each atom where it first appears, including integrative atoms), so
every atom of A(q) is among those with recall at least r. Apply the
response law with K(q) = A(q). ∎

*What this excludes.* The composition effect as a failure: a learner who can
do both halves of a problem but not the whole. Under (H), the whole's
integrative atom is an atom of the bank, taught in a stage and tested in its
gate. So the ratio P(composite)/P(parts) is explained, not a surprise.

**Theorem 5 (the gate tests every unit).** [Derived] If each topic's gate
contains at least one problem from each of its stages, every atom the topic
adds is exercised in the gate by a problem whose other atoms are earlier
(an anchor-like problem), so a gate pass is evidence about every new atom,
with the information per item of Proposition 6.

*Proof.* Each stage's problems contain its new atom; their other atoms are
from earlier stages or earlier topics. ∎

**Theorem 6 (the grain).** [Derived for the state grain; the lesson grain
from [note 18](18-skill-atoms-and-granularity.md), Q7(c)] The state grain cannot be coarser than the atoms without
merging blocks some problem separates (Theorem 1), and finer tracking than
the atoms changes no decision (atoms are inseparable, so no action can
affect their parts differently). The lesson grain has an exact optimum,
not just a rule of thumb. Given measured within-cap stage success, attempt
and overhead costs, a pass target and review costs, the optimal stages and
topics are a shortest path over cut points. One-atom stages are within a
bounded factor of each learner's optimum when overheads are bounded relative
to per-atom costs: at most max{1 + (a + max(I+E, D))/c₀, 1 + H/b₀} in that
note's notation, and at most min(K, n) when per-atom success is at most
p₊ < 1. Both bounds are sharp. Coarse stages cost a factor exponential in
their size, as in Proposition 8. The asymmetry has a limit, though: with
heterogeneous learners and per-topic review overhead, *no* single common
catalog is within a constant factor of every learner's own optimum. The
price can grow linearly in the number of atoms, because a pass target that
forces slow learners into one-atom topics makes fast learners pay per-topic
review overhead many times over. "When unsure, split" is therefore sound
for stages and not, without bound, for topics. Note 20 resolves this: shared one-atom
stages with per-player topics have a bounded price (§7.8, item 2).

**Where the failure modes went.** Every failure in §7.1 is now either
impossible by Theorems 1–6 or a violation of a named hypothesis:

| Failure | Status |
|---|---|
| Named concepts as nodes | impossible: Theorem 1 |
| A node hiding two units | impossible under (T): Theorem 1, Theorem 2b |
| A step too big for learners (leap) | impossible under (Acc): Theorem 3 |
| Can do the parts, can't do the whole | impossible under (H): Theorem 4 |
| Different breakdowns on different days | confined to differences in traces and base, both checkable: Theorem 1 |
| Over-splitting | harmless for the units (Theorem 2a); bounded in cost with shared one-atom stages and per-player topics (§7.8, item 2) |
| Treating two contexts of one step as one unit, or one unit as two | not decidable from domain data alone (§7.3); settled by transfer, at a cost linear in the number of contexts (§7.8, item 1) |
| A step missing from a trace (expert blind spot) | a violation of (T); detected by the signatures in §7.5 |
| Learners lack a step assumed known | a violation of (Bs); detected as failure at the first stage using it |
| Transfer that doesn't follow shared steps | a violation of (H); detected by the cone test of §7.5 |

The choices the procedure still leaves open, and what would settle each,
are the research ask in [note 19](19-open-problem-construction-ambiguity.md).

The last four rows are what remains, and they are the right residue: each is
an empirical claim about learners or about a trace, testable with data, not
a matter of judgment about descriptions. The fourth from last is the main
limit on what can be done before data: the procedure produces the
candidate units without data, and certifying that two contexts share a unit
needs a transfer measurement.

### 7.5 Testing the hypotheses with learner data

The theorems of §7.4 rest on (T), (Bs), (H), (A) and (Acc); the first three are about learners and need data. This section defines the
behavioural quantities that test them.

An earlier version of this note defined problem types by equal response
probabilities and atoms by "never mastered apart in a reachable state". Both
definitions were wrong in ways that matter here.

- Equal response probabilities require equal slip and guess, so two problems
  that use the same skill but differ in difficulty were different types.
  Item difficulty leaked into the skill structure.
- "Reachable" depends on the teaching policy. Anything always taught
  together looked like one atom, which is the confound of Proposition 3, so
  atoms were not the population fact §7.2 needs.

**Definition (transfer kernel).** For problems r and q, let T(r → q) be the
change in a response score on q at a fixed later time caused by one
practice of r, compared with a time-matched control, averaged over a
reference distribution of learner states. T is defined by intervention
(practise r, or don't), so it does not depend on what a curriculum happens
to teach together. The score must be the one on which the learner model
makes practice effects add. In an additive-logit model (below) it is the
log-odds. In the conjunctive model of §2 it is the *log calibrated
success* log w_q with w_q = (p_q − g_q)/(1 − s_q − g_q): there the log-odds
kernel is asymmetric even for two problems using the same single atom, and
has no Boolean factorization at all ([note 18](18-skill-atoms-and-granularity.md), Q7(a) and Q9), while the log
calibrated success kernel is Σ_{u∈K(r)∩K(q)} log(r_u¹/r_u⁰), the shared
atoms' mean log gains in recall. Item slip and guess are calibrated out
either way, so item difficulty does not leak into the structure.

**Definition (behavioural types and atoms).** q and q′ are the same *type*
if T(r → q) = T(r → q′) and T(q → r) = T(q′ → r) for all r. Behavioural
atoms are the factors of T: the minimal Boolean matrix M and nonnegative
diagonal Γ with T = M Γ Mᵀ.

**Proposition 10.** [Derived] In the component model with additive
practice effects (the Additive Factors Model; Cen, Koedinger & Junker 2006),
where one practice adds γ_u to the log-odds of every later problem using u,
T(r → q) = Σ_{u ∈ K(r) ∩ K(q)} γ_u, so T = K Γ Kᵀ, with K the problem ×
component incidence. Types are classes of equal K(q), whatever s_q and g_q.
The same form holds in the conjunctive model on the log calibrated success
scale, with γ_u the mean log recall gain, when the update depends only on
the exercised atom's state ([note 18](18-skill-atoms-and-granularity.md), Q9). ∎

So in the component model, transfer between two problems is the weighted
count of shared components: Singley & Anderson's (1989) identical elements,
as a matrix identity. Koedinger and colleagues report that models using one
component matrix for both difficulty and transfer fit better across eight
datasets than models that separate them (as summarized in Koedinger &
McLaughlin 2016), which is evidence for this form.

**Bridge hypothesis (H).** The trace atoms of §7.3 are the behavioural atoms:
T = M_τ Γ M_τᵀ, with M_τ the trace incidence, for some Γ ≥ 0. [note 18](18-skill-atoms-and-granularity.md) (Q9)
proves this follows when learners are production systems in which each
practice changes only the exercised productions' scores and scores add in
the response; cross-production effects can break it.

**The test of H is the whole matrix.** Reject the proposed incidence M_τ
when the estimated kernel is farther than a calibrated threshold from the
cone {M_τ diag(x) M_τᵀ : x ≥ 0}; the distance is a linear program, and the
test has explicit size and power ([note 18](18-skill-atoms-and-granularity.md), Q9). It checks symmetry, gain sizes
and overlaps at once. The three single signatures below are weaker, and each
has a precise limit:

1. *No transfer without shared atoms:* T(r → q) ≈ 0 when A(r) ∩ A(q) = ∅.
   Estimating it needs a homogeneous cohort or known preparation strata;
   one response per learner from unobserved strata identifies only
   marginal effects.
2. *Transfer through shared atoms, whatever the surface:* practice on r
   helps q in proportion to their shared atoms even when r and q look
   nothing alike. The substitution-practice result of §7.1 is this
   signature.
3. *Composition residual:* if the composite's atoms are the union of its
   parts' atoms, then under the conjunctive law the calibrated success of
   the composite is at least the product of the parts' calibrated
   successes, *provided learners' recalls are associated* (all increasing
   functions positively correlated; Esary, Proschan & Walkup 1967).
   Pairwise correlation is not enough, and a prerequisite graph imposes no
   association between its incomparable branches. Raw rates must be
   calibrated for guessing: with guessing and rare parts the raw ratio can
   go to zero with no missing atom. A calibrated ratio below 1, like 0.25
   in §7.1 if calibration holds, rejects the joint prediction; it does not
   by itself say which atom is missing.

A flat or non-monotone learning curve is the weakest signature. A pooled
curve can have *zero* power: [note 18](18-skill-atoms-and-granularity.md) constructs a node with two atoms and a node
with one whose pooled score sequences are identical in law. Curves can also
drop from a shift in item difficulty, and stay flat with a tiny real gain.
The geometry case's flat curve was a hint, not a proof; the reliable test of
a suspected split is the labelled practice-then-probe experiment, which needs
order k Δ⁻² log(1/δ) experiments for a k-item node at detectable gap Δ, and
no fewer. No single signature is most powerful in general, and all three
together can miss a trace error that the whole-matrix test catches.

**Uniqueness from data: anchors again.** The trace construction is unique
given the traces (Theorem 1). Recovering the incidence matrix from transfer
data is harder, because Boolean
factorizations are not unique in general. The condition that restores
uniqueness in the analogous nonnegative factorization problem is
*separability* (Donoho & Stodden 2003), which also makes the factorization
computable in polynomial time (Arora, Ge, Kannan & Moitra 2012). For
topic models it says each topic has an "anchor word" that occurs only in
that topic.

The anchors of §7.3 play that role. In the plain-terms procedure, an anchor
is the exercise found for a step: one that exercises it on top of things
already known. The anchor condition is Gu &
Xu's identity-submatrix condition (§1.3) relaxed to survive a
hierarchy. Proposition 1 says a problem using B *alone* may not exist when B
executes A; an anchor only needs B *on top of things already known*, which
is exactly what a mastery curriculum's first stage of each topic provides.
**Theorem ([note 18](18-skill-atoms-and-granularity.md), Q8).** If the atoms have some order in which each has a
problem containing it and only earlier atoms, then the Boolean
factorization of T is unique among *all* positive representations (not only
anchored ones), has rank T atoms, and is recovered in O(k m²) operations by
repeatedly extracting a row whose entries are all 0 or equal to its
diagonal. The order and the anchor problems need not be known. With
estimated T the same peeling returns the exact supports when the error is
below 2^{-(k+1)} times the smallest gain, and the sample cost per entry is
explicit. Without anchors uniqueness can fail (two different minimum
factorizations on six problems exist), though it does not always fail. A
node for which no anchor can be written is not an atom: either it is a union
of atoms (split it) or a part of one (merge it).

The transfer kernel identifies the incidence and the gains. It does not
identify the gate relation (an introduction order fits several gate DAGs),
and it does not certify the learner's dynamics; [note 18](18-skill-atoms-and-granularity.md) gives the full
moment-inequality test for that.

### 7.6 Granularity: two grains, two criteria

**The state grain** is how finely the scheduler tracks memory. Take the
objective in §2 and note 16 §1.3 but define value on the domain, not on the
components: V = E Σ_t β^t P_t(correct on q ∼ D). (Valuing Σ_u v_u R_u, as
before, made the criterion depend on the components it was choosing.) The
state grain is the coarsest partition of atoms that is ε-decision-sufficient
for V (§6, definition 2). Merging inseparable steps (§7.3) is exact,
ε = 0. Further merges, of atoms that are separable but always learned and
forgotten at nearly the same rates, are approximate, and their cost is the
bisimulation-metric bound of §1.5.

**The lesson grain** is how much a stage teaches at once. Proposition 8
gives it in a toy model; one correction is needed.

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

1. **There is a best step size, and it is the learner's bite size.** Setting
   f′ = 0 gives k*(C₀ + c·k*) = C₀ / ln(1/p), so k* shrinks quickly as p
   falls.
2. **Too fine costs a bounded factor; too coarse costs an exponential one.**
   k = 1 is within (1 + C₀/c)/p of the best for every learner; a ten-atom
   step costs a slow learner ten times the optimum. In this toy model one
   fine-grained graph serves every learner nearly optimally, and a coarse
   one fails the slow ones badly. With per-topic review overhead that
   stops being true for topics (Theorem 6).
3. **Which pass rate the 95% benchmark is.** At the optimum the *first-try*
   success of a step, p^{k*}, is 0.81, 0.73, 0.64 and 0.49 in the four rows,
   far below 95%. An earlier draft of this revision read that as a
   contradiction with Math Academy's practice. It is not: their benchmark is
   the *lesson* pass rate, and a lesson is several stages each retried on
   its own within a cap. With p = 0.9 and k = 3 per stage, a stage passes
   first time with 0.73, within three attempts with 1 − 0.27³ ≈ 0.98, and a
   three-stage lesson with 0.98³ ≈ 0.94. The toy optimum and the benchmark
   agree once the same quantity is compared. Adding a separate cost F for a
   failed attempt does not change this much: at F = 10c the optimal k is
   unchanged for p ≥ 0.8.
4. **Measure stages, not atom counts.** Atoms differ in difficulty, so
   "k atoms" is not the right control variable. The measurable one is a
   stage's first-try success and its completion within the cap, and it must
   be measured jointly: two atoms with the same marginal success can favour
   opposite cuts depending on whether their successes are correlated. [note 18](18-skill-atoms-and-granularity.md)
   (Q7(c)) gives the exact optimum as a shortest path over cut points with a
   pass-target constraint. Choosing the target itself needs a price for a
   failed sitting or an external requirement; Math Academy's 94–95% is one
   such requirement.
5. **Stages pay the overhead once.** With stages retried on their own, the
   limit on atoms per topic comes from scheduling, not failure compounding:
   a topic is reviewed as a unit, so its atoms should be forgotten at
   similar rates (01, Proposition 2).

The numbers are only as good as the toy model: real failed lessons don't
always succeed on retry (a step that is too big can stall indefinitely),
which makes coarse steps worse than shown.

**The lower limit.** No stage can be finer than one atom (a stage teaching
"half an atom" has no problem that isolates it, §7.3), and each stage
carries overhead, so splitting stops at atoms. Between atoms and τ*, the
asymmetry in point 2 says: when unsure, split stages. Topics are
different: their size trades pass rates against shared review, and the
exact optimum of Theorem 6 decides it.

### 7.7 The documented cases, run through the procedure

These check that the procedure recovers what was observed; they are not a
breakdown of those subjects.

- **Geometry area.** In "area of square minus circle, intermediate columns
  given" the trace is: compute square area, compute circle area, subtract.
  Without the columns, the trace has one more step type: a decision to
  create the two area subgoals, cued by a part–whole figure. The two problems
  form a minimal pair whose gap is that decision, an atom by §7.3 and a
  named concept nowhere. The procedure recovers the split that LFA found.
  The flat curve was consistent with it, but by §7.5 a flat curve alone
  could not have proved it.
- **Story expressions.** The traces of 62+b and 62−f each use one
  expression-production step. The trace of 62+62−f also contains a step
  that substitutes one expression as an operand of another (the recursive
  production "expression → expression operator quantity"). That step is in
  neither part, so I(q′) ≠ ∅ (Prop. 9c). The composition ratio 0.25 is
  consistent with that, though by §7.5 a raw ratio needs calibration and
  association to count as evidence. The stronger evidence is transfer:
  substitution problems share the nesting step, so H predicts their
  transfer to story problems, which is what was observed. Forms such as 5·h−7
  that showed no composition effect are the ones a solver can produce with
  a single well-practised template, so their traces lack the nesting step.
- **Stages of a topic.** "Vanilla, then negatives, then fractions, then
  combined" is a chain of minimal pairs whose gaps are one atom each, with
  the last stage carrying the integrative atom of combining them. A pass
  rate that drops at stage 3 is a gap of more than one atom at stage 3,
  which is why adding an intermediate knowledge point fixes it.

### 7.8 What the follow-up results settle

The choices the procedure left open went out as [note 19](19-open-problem-construction-ambiguity.md)
and are answered in [note 20](20-construction-ambiguity-resolution.md). Each answer turns an open choice into a rule.

1. **Certify units with a linear number of experiments.** Testing that one
   candidate atom used in n contexts is really one unit, against every way
   of splitting it, costs Θ(n g_*⁻² log(1/δ)) practice–probe experiments,
   by a knockout tournament on a reference context; over all atoms the
   cost scales with Σ_a (n_a − 1). Recovering *how* a split atom divides
   costs Θ(n² g_*⁻² log(n/δ)), so the procedure should test intact-versus-
   split first and recover a partition only for atoms that fail. Pairwise
   "same unit?" probabilities from a proposer are not enough to price this;
   a joint prior over partitions is. Composite probes can be much cheaper
   than anchors for some tests, and on some composite banks distinct
   incidences have identical transfer, so the bank's probes must be chosen
   for the test.
2. **Share one-atom stages; give each player their own topics.** With
   independent atom attempts, one-atom stages shared by all players, with
   topics grouped per player, cost at most a factor 1 + (a + I)/c₀ over each
   player's own optimum (per-attempt and stage-introduction overhead over
   per-atom time), independent of the number of atoms, and the bound is
   sharp. Review overhead drops out entirely. This replaces the
   no-common-catalog result of Theorem 6 as the design rule. Two caveats:
   if topics must be fixed before a player's speed is known, review
   overhead returns, with sharp price max{F_n(c₀, a+I+E), F_n(b₀, H)},
   F_k(c,d) = k(c+d)/(kc+d); and if atom successes within a stage are
   correlated rather than independent, the price can again reach n, so
   joint stage success must be measured.
3. **Several methods: work on problem–method pairs.** The trace units are
   unique on rows (q, μ), one per verified method. Pooled transfer cannot
   identify which methods learners use, even with pure anchors; that needs
   diagnostics that select a method (marker problems). A gate that accepts
   any method can be tested directly on the item; certifying a specific
   method among m costs a factor m more.
4. **Price the effects of changing the base.** Moving one
   step out of the base changes only problems that use it, but it can
   change quadratically many minimal pairs, linearly many accessibility
   violations and every boundary of an optimized stage plan. Estimating d
   population threshold labels in note 20 R4's separated score model costs
   Θ(d Δ⁻² log(d/δ)) individually scored probes. For pre-release
   construction use §7.15 item 6. Compare complete designs over the
   declared cost horizon and population intervals.
   [Regret calculation, note 43](43-declaring-the-base-resolution.md#q2-the-cost-of-a-fixed-declaration)
5. **Repairing accessibility is a directed Steiner tree.** A repair exists
   exactly when every needed atom set is reachable from the empty set by
   one-atom additions through sets real problems could have. The smallest
   repair is NP-hard (even for union-closed families) but has an exact
   dynamic program, exponential only in the number of needed sets, and
   simple approximations; the same graph with leap costs gives the minimum
   total leap. If every interval must be smooth, not just reachable, the
   condition is that every inclusion cover differs by one atom.
6. **Inseparability can be certified for grammar-generated problems.** For
   problems generated by a context-free grammar, whether two productions
   can be separated is decided in linear time, with a certificate either
   way. With value-dependent decisions the cost ranges from polynomial
   (finite summaries) to undecidable (unbounded counters). For a sampling
   generator, N ≥ log(J/δ)/(−log(1 − ε)) clean samples certify, for J
   step pairs at once, that any separator has probability below ε; no
   sample from the target distribution certifies anything about practice
   problems outside it.
7. **A rejected graph can be repaired, at a price.** Searching edits in
   order of size, with a linear program at each, finds every smallest
   repair consistent with the data. The smallest repair is not always
   unique: two different single edits can fit one rejected matrix exactly.
   When every old atom keeps an anchor, one missing atom's support is read
   off the residual diagonals. Locating the error can cost much more than
   detecting it: order n log(n/δ) against a constant, in a bank of n
   problems.

After these results the procedure has one step-by-step form with a cost for
each step: candidates from traces (no data); intact-versus-split tests per
atom (linear in contexts); repair by edit search if the whole-matrix test
rejects; base chosen by expected cost; accessibility repaired by Steiner
tree; shared one-atom stages, with topics fixed in advance for every
player (decision 2026-11-24) at note 20's fixed-topic price. The remaining
assumptions are the learner-model ones: local updates, independent atom
attempts within a stage, and a known calibration.

### 7.9 Rules from the first trial run

A trial of P on a real subject ([note 21](21-trial-run-euclid-book-one.md),
answered in [note 22](22-euclid-book-one-resolution.md)) found choices P left
open. The answers turn each into a rule that needs no researcher. Only the
general rules are recorded here.

1. **Declare the formats before computing anything.** For each problem,
   list the format operators allowed on it (supply any set of step
   instances, supply a prefix, supply a decision, probe one decision alone)
   and take the reachable masks of active step instances. Atoms are the
   types with equal occurrence supports over those masks; a requires b when
   every mask containing b contains a. Consequences: with free supply of
   any instances every type is its own atom and there is *no* requirement
   order; with prefix supply only, later steps are required by earlier
   ones (backward-chaining order); whole problems alone give the
   composition order. Adding formats can only split atoms and remove
   implications. Publish the requirement order *and* the minimal contexts
   in which each atom can be introduced, since the order alone does not say
   which introductions are feasible. If supplied work must be read or used,
   give each supplied type a reading type (the same unit, a separate unit,
   or base) and compute rows with it. None of this identifies a learning
   gate.
   **Restricted by §7.13:** gate and target problems are whole problems
   (supplied work appears only in lessons' worked examples, decision
   2026-11-24), so the requirement order that fixes the DAG is the
   whole-problem composition order. Formats with supplied work shape
   lessons only and never remove an edge.
2. **Choose the one common DAG by expected cost.** A design is the common
   DAG plus one anchor per atom (every other atom of the anchor must precede
   it). For a finite menu of designs and a prior over worlds (true gates,
   transfer, learner process), compute expected study minutes L(d, w) per
   design and take the Bayes minimizer (or the minimax-regret one). Stage
   minutes at success s with cap l per sitting are I + d₀/s + D₀(1−u)/u,
   u = 1 − (1−s)^l. A per-edge rule, include e iff (1−p_e)·d_e ≤ p_e·f_e
   (d_e the cost of a spurious edge, f_e of a missing gate), is exact only
   when losses add; with path delays evaluate whole graphs, because the
   decision can reverse at the same marginals. Choose anchors in the same
   enumeration. An experiment is worth running iff it lowers the Bayes risk
   of the design choice by more than its cost; revisions over cohorts
   follow the corresponding dynamic program. Never fill the order from the
   source's presentation order.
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
4. **Derived moves need a budget to be tested.** A move m with a valid
   expansion is never forced by a correctness-only item. With a move or
   time budget b it is forced exactly when d_m ≤ b < d₀ (cheapest solution
   with m, cheapest without). The response law with a budget is
   p = g + (1−s−g) Σ_X Pr(X) H_b(X), H_b the chance the search and execution
   succeed by the deadline from recalled set X. The alternative design, a
   restricted tool palette, certifies use only in that tool context. Check
   every route, including other results that bypass m.
5. **Lesson and test interfaces must satisfy coverage and evidence.**
   Subtract interface-computed step *instances* (a whole type only when all
   its instances are supplied) and use one vocabulary across lessons, gates
   and targets. Coverage: every row used as a target or gate requires only
   units practised by then. Evidence: each unit introduced at a stage has a
   scored gate row containing it with all its other requirements earlier,
   and the gate's pass must actually depend on that row. Ending a stage in
   test mode suffices only if its final practice meets both conditions and
   introduces one new unit. A gesture that bundles separately learned units
   is a leap invisible at gesture grain; certifying it needs probes that
   separate the parts.
6. **Traces depend on the repertoire.** Index rows by (problem, available
   tools S, solution strategy π). Atoms are equal columns over all feasible
   rows. Plan no-leap teaching on the state graph of (S, mastered units),
   with each tool's unlock rule; accessibility of rows pooled across states
   is not enough, because an unlocked shortcut can remove the only one-unit
   route. Recognizing which move applies costs one decision unit per
   independently trained applicability detector (m anchors for m moves)
   under a per-move model, and up to one per confusable pair under a
   pairwise model; per-move scores fit pairwise choices only if log-odds
   sum to zero around every cycle.
7. **Coverage of new problems needs a search model.** For problems solved
   by search, p = g + (1−s−g) Σ_X K_b(q, X) Pr(X), K_b the chance the search
   policy finds and executes a proof within budget from recalled set X; with
   recall ≥ r on a taught route and its heuristics W_q, and conditional
   success ≥ α_q, p's calibrated part is at least α_q r^{|W_q|}. A sound,
   complete search gives no fixed-budget guarantee. A finite plateau of
   decision types on a generator is evidence only with a proof that the
   generator's signature space is finite. The logical dependency graph of a
   deductive subject enters only as the legality of citations within a
   problem; proving a result and using it can have disjoint rows. How much
   D weighs using, reproducing and new problems is a design input.
8. **Long items have a pass ceiling.** With n_u uses of atom u, each
   executing correctly with probability d_u,
   p = g + (1−s−g) ∏ R_u ∏ d_u^{n_u}. Check every whole-item pass target
   p*: it needs ∏R ≥ (p*−g)/[(1−s−g)∏ d_u^{n_u}], and a value above 1
   means the target is infeasible (40 uses at 0.99 cap a pass at 0.67).
   Whole-item outcomes cannot separate per-use error from item slip. A
   move log's likelihood is a forward recursion over latent states; it adds
   information beyond pass/fail exactly when the log's law given the
   outcome differs between hypotheses. Logs need opportunity onset, drag
   start and release times, alternatives offered and censoring, and
   latency alone gives no absolute recall.
9. **Answers that are procedures are checked by replay with exact branch
   semantics.** Record each branch choice by an orientation sign relative to
   ordered named operands, so replay is continuous away from degenerate
   cases. Correctness on a distribution of instances is decidable when the
   distribution is a stated mixture of semialgebraic strata (a failure set
   of lower dimension); in general it is not. m ≥ log(1/δ)/(−log(1−ε))
   replays on fresh held-out instances bound the failure rate by ε; no
   finite replay certifies zero. Configuration cases are separable exactly
   when the two occurrence flags can differ on a legal instance, an
   existential real-feasibility question.
10. **Practice and probe incidence may differ.** If transfer is asymmetric,
    model T = M diag(γ) Nᵀ, M what practice exercises and N what probes
    require; the smallest model is found by enumerating supports with a
    linear program. A chain of requirement sets is not a teaching chain:
    a stage teaches u only if its practice exercises exactly one new unit,
    u, and its gate requires it.

### 7.10 Rules for the inputs the procedure takes on trust

[Note 24](24-open-problem-procedure-inputs.md) asked how to set the inputs
§7.9 assumes; [note 26](26-procedure-inputs-resolution.md) answers. The
rules, each applied by the builder alone:

1. **Gates are not in the traces.** No trace-only rule can identify a
   learning gate. As a probability forecast, use 1/2. As a decision, with d
   the cost of a false edge and f of a missing gate, include an isolated
   edge iff d ≤ f (worst loss min{d, f}). For coupled decisions, tabulate
   loss for each design against each trace-compatible world and take the
   row with the smallest maximum (or solve the design-lottery LP, whose
   dual is the least-favourable prior).
2. **Flat first, then structure.** Check that every atom has a feasible
   anchor in the base alone. With w_e = p_e f_e − (1−p_e) d_e and C(G) the
   remaining whole-graph cost, the gain over flat is
   B(G) = Σ_{e∈G} w_e − [C(G) − C(∅)]; flat is optimal iff no feasible
   nonempty G has B(G) > 0. Single-edge tests can miss a profitable group.
   *(Width cap, banner 2026-11-25: the cap below answers the conditional
   in note 24 Q2, whose premise that a game needs unlock structure "for a
   sense of progression" no decision or result supports. It is not a rule
   until one does; see `docs/reviews/research-question-quality.md`,
   pattern 4.)* To cap how many atoms are open at once at k, the worst-case frontier is
   the width (largest antichain) of the remaining order, so require width
   ≤ k and minimize cost under it; with only an equal cost per arc, the
   minimum is k chains using n − k arcs.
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
4. **Unlock a tool at the best suffix.** With λ_t displaced inline uses at
   opportunity t, s_t minutes saved and v_t downstream practice lost per
   use, c_t menu cost and U_τ the unlock cost,
   F(τ) = Σ_{t≥τ} [λ_t(s_t − v_t) − c_t] − U_τ; unlock at the largest F,
   "never" included. If practice changes later success, use the two-value
   recursion over (locked, open) states instead. A common rule has no
   bounded price against each player's informed optimum; who controls the
   route is an input.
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
6. **Default search model.** Breadth-first over simple paths in a declared
   order of moves; cost = paths inspected + moves executed;
   K_b = 1{T(X) ≤ b}. The minimum budget for a pass target is read off the
   sorted completion times. Any other within-depth order needs at most
   (B+1) times the budget at branching B, and conversely.
7. **Distraction levels.** Keep the distraction level as an observable field
   on every practice and probe. With no promised transfer between levels,
   covering m target levels needs lessons at all m. With a lesson costing c
   and a repair h, plan all m levels when c < h and one when c > h.

### 7.11 Rules for gates, generators and ties

[Note 27](27-open-problem-gates-generators-ties.md) asked what §7.10 left
open; [note 28](28-gates-generators-ties-resolution.md) answers. The rules:

1. **Price every ordered pair.** Every ordered pair of distinct learnable
   atoms is a possible gate; data flow may order the search for evidence
   but never screens a pair out. With a declared lesson law, a pair can be
   dropped only if toggling its factor changes no lesson success at any
   admissible anchor and state. Choose the DAG by enumerating feasible
   designs (acyclic, anchors feasible, coverage, evidence, width) and
   minimizing the declared loss; that is exact. When acyclicity is the only
   coupling and weights add, w_uv = p f − (1−p) d (Bayes) or f − d (worst
   case), the best DAG is the subset recursion
   D(S) = max_{v∈S} [D(S∖v) + Σ_{u∈S∖v} max(0, w_uv)]. Anchors can reverse
   the best direction, so choose them in the same search.
2. **Self-pricing edges need no iteration.** Charge each false edge its
   delay in the design being priced, d_e(x, w), and minimize that loss
   jointly. The full candidate graph K wins iff J(K) ≤ J(H) for every
   feasible H.
3. **Families, members and plans.** Registry entries get family ids and
   member references (F, m); selecting a family, a member, and both at once
   are distinct output constructors. Count decisions by the choice sites
   the learner must resolve in the authored task, not by clicks. A plan is
   a registered composite production (typed ports, ordered production
   references, wiring, guards, scopes); choosing it is one decision, and its
   key is its canonical definition.
4. **Tool dates and the DAG are chosen together.** Enumerate (graph,
   anchors, unlock dates) jointly and evaluate each on its own reachable
   states. Alternating the two optimizations reaches only a coordinatewise
   optimum, which can be arbitrarily bad.
5. **Realizing a derivation as an item needs a concrete domain.** Declare
   the configurations, a replay test and the deployed checker; run the
   breadth-first queue on each candidate realization; accept one whose
   first goal has the intended trace within budget. For a route to be
   *forced* for any solver, require c_match ≤ b < c_other. A sufficient
   construction: path-shaped gadgets with private state and a single
   control token, composed in trace order (budget 2d + 1). No general
   algorithm decides realizability.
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
8. **A tied item certifies only what every route shares.** A pass shows
   the atoms common to all admitted successful routes, or the disjunction
   "some route's atoms are known". To gate one rule a, a separating budget
   must exist: c_a ≤ b < c_0; equal-length routes cannot be separated by a
   move cap. Price dropping, keeping as a disjunction, and forcing as
   alternative designs. Scope steps (assume the negation, discharge) take a
   polymorphic proposition, so they are one key across sorts; a step that
   derives a contradiction from two specific predicates keys on those
   predicates.
9. **Items that accept any valid answer.** Keep a trace per method and gate
   the disjunction; use a single trace as a certificate only when the
   format, palette or budget forces it; use the common atoms for necessity
   claims. Knowing a learner's method has a value priced by a regret table,
   with no universal bound.

### 7.12 Rules for pricing the DAG, decisions, forcing with coupled givens, and readings

[Note 29](29-open-problem-scale-delays-decisions.md) and
[note 30](30-open-problem-rigid-realization.md) asked what §7.11 left open;
[note 31](31-scale-delays-decisions-resolution.md) and
[note 32](32-rigid-realization-resolution.md) answer. The rules:

1. **Choosing the DAG is NP-complete in general; use exact blocks or a
   certified search.** Exact choice with anchors and a width cap is
   NP-complete (feedback arc set), even with additive weights. Split atoms
   into blocks with no allowed cross-block arcs or anchor requirements and
   a cost that is a sum of block costs (a global clock or a frontier-wide
   charge couples blocks), then combine block tables by width. Otherwise
   branch and bound over arcs and anchors, keep a priced incumbent U and a
   lower bound L, and report the gap U − L at any interruption. With
   additive weights only, the better of an order and its reversal earns at
   least half the optimal gain.
2. **Reference play law and its closed form.** Each block is a review
   allowance r_v (one minute if the base has a reviewable activity) plus
   the anchor's lesson minutes ℓ_v, m_v = r_v + ℓ_v; the player takes the
   available lesson of highest declared priority (equal by default, ties by
   atom id). With λ the price of a minute in which a uniformly chosen
   unfinished lesson is blocked, D(G) = Σ_t m_{v_t} B_t / k_t and
   C = Σ m_v + λD. With a common omission price f (= p·f₀ under a common
   prior), base-only anchors and no binding cap, sort lessons by
   increasing m; at position t with k lessons left, make that lesson a
   prerequisite of every later one while f > λ m_(t) / k, then open the
   rest together. Flat is optimal iff f ≤ λ m_(1) / n; a total order iff
   f ≥ λ m_(n−1) / 2; between them the optimum is a chain prefix then an
   antichain. With equal durations and width cap K the gain is
   Σ_k max{(k−1)c_k, (k−K)₊ c_k}, c_k = f − λm/k. If every acyclic truth
   order is admitted, worst omission loss is constant and flat wins. With
   anchors or other constraints, compare designs by closure size q through
   A_q(λ). Report ties under a declared tie rule; at equal durations in the
   total-order regime every permutation ties.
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
   obligation ([note 55](55-granted-results-and-obligations-resolution.md)). For a family, check per realization, or prove no realization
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
6. **Forcing is a two-distance test on each realization.** Define the
   claim as a predicate P on successful histories (for a combination atom:
   the parent consumed the child's output at the named port). Search the
   product of the replay state and a finite monitor for P, one charged move
   per edge (never one saturation round per move), and get d₊ and d₋.
   Unique shortest: d₊ < d₋; capped pass: d₊ ≤ b < d₋; correctness-only:
   d₋ = ∞. Exhaust realizations by a finite partition whose cells fix the
   replay graph. In any domain whose givens cannot be varied independently
   (consistency, conservation or incidence constraints), fixing the givens
   one step needs constrains the rest, so some cells are empty and the
   path-gadget construction of §7.11 item 5 may be unavailable; the
   two-distance test still applies. No finite closure bound
   decides the outer search in general.
7. **When no item forces an atom, price the remedies.** Drop it, merge it
   into a coarser atom some anchor forces, restrict the palette, or keep
   the tied item and certify only the disjunction; price each as a whole
   design against the same full-palette target. A palette mask is a format
   operator: declare it, enforce it in the checker, recompute routes and
   rows under the intersection. A restricted pass earns structural credit
   in its own format; no full-palette credit follows without a joint law
   (the sharp range is [0, 1]).
8. **Free readings are declared, global and certified.** The base grants
   stated givens and the literal outputs of declared readers of public
   cues; no unmarked reading unless declared. Each reader must be sound on
   every legal configuration with the same observation. Invariance alone
   does not make a fact free. Version the reading rule with the DAG; a
   per-item difference must be a declared format difference. Changing it
   triggers a rebuild of givens, traces, ties and forcing certificates.

### 7.13 Edges are containment in execution

Decision 2026-11-25 (Anthony): the DAG is fixed from content and never
from data. It restores the rule established at the start of the project:
sub-skills are read off an example execution. Each skill has one
interface; when its execution needs a sub-skill's result, the player
fills that hole through the sub-skill's interface, so a problem's
components are its call tree (decision 2026-11-24). Gates and targets are
whole problems with no supplied work (decision 2026-11-24).

Why the earlier sections lost the edges: §7.9 item 1 computed the
requirement order over all admitted formats, and with free supply (any
step supplied, single decisions probed alone) every step type can be
practised alone, which leaves no order. §7.10 item 1 then correctly found
that *learning gates* (whether learning b is easier once a is known, a
learner fact) are not in the traces, and the edge decision fell back on a
uniform prior, which makes the order arbitrary (note 33). But an edge here
is a *requirement*, not a learning gate: b's gate cannot be passed until a
can be executed, because a's execution is part of b's. That is a fact
about the content, decidable from the call tree, and being able to
practise a alone in a lesson does not change it.

The rule:

1. **Nodes.** One node per gate problem class (a skill with its own whole
   problem). Generate eligible gates from the registry’s whole-task grammar
   and select canonical feasible representatives. A tool is the node of
   the problem that provides it. Give a step a dedicated whole gate when
   it can certify the step with only base and declared earlier context.
   Otherwise its teaching home is the smallest gate requiring it on every
   route, if one exists. Count a use elsewhere as execution of that host
   only with a witness for the host’s whole skill. Other uses are local
   practice. [Construction, host test and proofs](35-containment-gate-resolution.md)
2. **Edges.** a → b iff a's node is executed on **every** admitted route
   of b's gate problem, with transparent tools expanded (§7.12 item 5).
   A sub-skill used on only some routes is not an edge; the gate
   certifies only what all routes share (§7.11 item 8). Publish the
   transitive reduction. Containment cannot create a cycle unless the
   bank has a circular call, which is a construction error.
3. **Nothing else adds an edge.** Pairs that containment leaves unordered
   stay unordered; the player chooses among them on the frontier. The
   pricing rules of §§7.10–7.12 apply only to the choices containment
   leaves open (which problem is a node's gate, merging, anchor choice,
   width and topic grouping), never to adding or ordering edges.
4. **Lessons may supply work.** Partly worked examples and single-step
   practice are lesson formats. They change what a lesson costs, never the
   edges.
5. **Only containment edges (decision 2026-11-25).** There is no other
   kind of edge. If B seems to need A without any route of B's gate
   executing A (B's explanation would make no sense without A), the trace
   is missing a step. Find the unrecorded step and add it if the gate
   grades it. A choice among options with foils grades the applicability
   check of each option, positive for the chosen one and negative for the
   rest, so those checks belong on the trace. If no graded step exists,
   the edge is not real, or the lesson leans on something its problem
   does not need, and the lesson should change.

### 7.14 Choosing the gates, and what a gate certifies

[Note 33](33-open-problem-content-blind-pricing.md) asked what §7.13 leaves
open; [note 34](34-content-blind-pricing-resolution.md) and
[note 35](35-containment-gate-resolution.md) answer. The rules:

1. **Generate the gate bank from the registry.** One candidate class per
   registered whole task (root production or registered plan, with its
   whole-interface goal), plus a dedicated gate for each step where one
   exists (item 3). Rank realizations by constructor count, then by a
   canonical encoding; keep candidates that replay as whole tasks, have a
   success and certify their claim on every scored success; take the
   least feasible tuple in stable class order. Adding practice items never
   changes the DAG; changing the registry, the checker's routes or the
   interface contract does. Over an infinite grammar, nonexistence needs
   an exhaustion argument or a domain proof, not a search cutoff.
2. **Edges come from validated calls.** For each route of gate v, S_r is
   the set of other whole nodes called on it; a sub-call counts as node u
   only if that execution fulfils u's whole contract. Edges are
   ∩_r S_r; publish the reduction. What the gate certifies depends on its
   scored claim: a whole-outcome gate certifies the outcome and the common
   calls; a required-method gate must force its method (d₊ ≤ k < d₋, or
   d₋ = ∞ uncapped); split into method nodes only when each method has its
   own scoreable whole gate. OR-prerequisites need an AND/OR graph
   contract; under the DAG contract they are not available.
3. **A step gets a dedicated gate iff one exists, and otherwise stays
   local.** x has a dedicated gate iff some unsupplied whole item has a
   success, every success executes x in its declared role, and every
   success's work lies within x and its frozen context. If none exists,
   give x a teaching home in the smallest gate that executes it on every
   route (only if x is that gate's one new unit, §7.15 item 1), but count an occurrence elsewhere as a call of that home only if
   it fulfils the home's whole contract; otherwise it is local work of the
   gate where it occurs. A merge is sound iff per-route called sets,
   intersected per gate, are unchanged by it.
4. **Every lesson must be available when it opens.** For the chosen lesson
   option of v (anchor, practice, a promised witness route), every other
   node it needs must precede v in the containment order: the least order
   of those requirements must be contained in G. With alternative routes,
   common-only edges can open a gate before any route is doable; then
   choose another realization or report that the gate cannot ship on this
   graph. Data flow, co-occurrence, citation and presentation order give
   no precedence.
5. **Price only the open choices, without guessing learner numbers.**
   Embedded practice credits review of earlier atoms (s_t = Σ_u min(due,
   served)), so a richer anchor can pay for its edge. Measure time in
   interface actions and review opportunities. Keep designs that are not
   dominated over the whole declared range of prices and that win
   somewhere; among them ship the fewest strict pairs, then the first in
   registry order. Omitted speculative learning gates are charged nothing.

### 7.15 Rules from the first independent review

An independent review of the trial DAG found gaps in §§7.13–7.14. The
rules that close them:

1. **One new unit per lesson, no co-introduction.** Every node's lesson
   introduces at most one unit not already mastered at its predecessors
   (steps that always occur together count as one unit). A step without a
   dedicated gate may be taught in a host only when it is the host's only
   new unit; otherwise realize a gate for it or split the host. This
   replaces the "teaching home" of §7.14 item 3. Build check: count new
   units per node on its witness route and fail above one. A node with no
   new unit teaches only the combination of its calls; it is allowed when
   its gate's scored claim is that combination.
2. **A gate is a set of items, each with routes.** It certifies the union
   over items of the calls common to all of that item's routes. Item 1
   still applies: a multi-item gate whose items introduce different units
   must be split into one gate per unit.
3. **The dedicated-gate test is role-neutral.** Choice and scope steps get
   dedicated gates by the same test as executions, inferences and
   recognitions, never by a blanket declaration.
4. **Calls are matched by contract.** A stretch of a route that matches an
   admitted route of a provider node counts as a call of that node whether
   or not the tool token appears. Expanding or contracting a transparent
   tool must leave every route's call set unchanged.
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
6. **Declare exactly the direct primitive operations as base.** Match
   each bounded production to the effect the player performs with the
   gesture. Keep that commit in the worked solution. Choosing where to
   apply an operation is a separate step. A certified free reading
   supplies a displayed input (§7.16 item 9). Account for every other
   active production when splitting and assigning units. Players who
   already hold units can demonstrate them on the fixed graph.
   [Base rule and placement guarantees, note 43](43-declaring-the-base-resolution.md)
7. **Generated gates are provisional until realized.** A gate generated
   from the registry needs one concrete item that replays, has a success,
   and passes the dedicated-gate test (and the two-distance test where a
   shortcut is possible). Until then it and its edges are reported as
   provisional.
8. **(Replaced by §7.16 item 4.)** ~~A choice is a step only where the
   interface poses it.~~ This let the interface decide what the trace
   records; the trace now decides what the interface poses.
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
    it was picked from is recorded as a distraction field, not part of the
    key, so adding cards does not multiply nodes. The choice's gate must
    present the union of the menus at which any caller makes that pick.
    Declared monotonicity: a correct pick among a menu certifies the same
    pick among any sub-menu, because the extra options only add foils.
    A choice gate realized at a smaller menu than some caller presents is
    provisional until it is rebuilt at the union.
    *Limited by [note 77](77-two-way-decisions-are-one-unit-resolution.md)
    (adopted 2026-11-26): a `choose` production with a `run` (a decision
    whose correct option is computed from its inputs) is keyed by goal,
    feature and option set, not by the option picked, and its anchor shows
    every outcome. This item's key stays for picks among rival productions
    and choices among admitted methods.*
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
12. **Certifying a gate's route set ([note 37](37-certifying-route-sets-resolution.md)).**
    An admitted route is a successful history with no successful history
    on a proper subset of its commits. Exhaustive search can need one
    inspection per reachable construction set; the savings come from
    proving which constructions a success needs and from contracting a
    provider to one move, which is sound only when every expansion of the
    caller's skeleton matches the caller's admitted routes in both
    directions. A search stopped at depth k proves only the admitted
    routes through k (plus separately proved longer witnesses); until the
    set is certified, the gate's edges are provisional. Among items that
    certify the same claims, pick the cheapest to certify under costs
    declared before searching.

### 7.16 The worked solution comes first (rules from the answer-only guides)

On 2026-11-25 the 4th-grade guide for perimeter read "Write 66." Every
4th-grade guide had the same shape: name a slot, state its value. That is
not a bad annotation; it is what the procedure as run produces, and so it
is fixed here, in the procedure, not in the guides.

**What went wrong.** Step 2 of procedure P (*Trace*) asks for the worked
solution a careful teacher would write, every step a learner takes. The
runs replaced it with its output: a route written as the list of unit ids
the gate grades (perimeter: `["geo.perim"]`). Base steps and decisions are
not units, so they had no place to go, and a step's input, operation and
result were never recorded at all. Everything downstream was built from
that list. Interfaces were realized to reproduce it ("the enumerated units
match the hand traces"), so one unit became one typed answer. The worked
example was defined as the gate's script on that interface, so it inherited
the loss, and its text had no source, so it was filled from a template.
§7.15 item 8 closed the loop: a choice went on the trace only if the
interface posed it, while the interface posed only what the trace listed.
A method that was never written down could not come back by any later
step, and no gate looked for it, because every gate compared the interface
with the unit list.

**Rules.**

1. **The trace is the worked solution, stored, and it is the primary
   artefact.** For every bank problem the trace lists every step a learner
   takes, base steps and decisions included. Each step records its inputs
   (givens or earlier steps' results), the one rule or base operation it
   applies, its result, and its reason in the learner's terms (what the step
   is for). A decision records the options and the feature of the problem
   that settles it. Unit ids are labels attached to steps after *Split*;
   a route of unit ids is a derived view, never the trace.
2. **A trace is checked step by step before anything is built on it.**
   Each step's result must follow from its recorded inputs by its recorded
   rule (executed where executable, by ✓ otherwise), and the last result
   must pass ✓. A step whose rule is "the answer to this problem" (no rule
   over stated inputs) fails, so an answer-only trace cannot be stored.
   An independent reviewer reads the traces, not only the interfaces, with
   one question: would a careful teacher accept this as showing every step
   a learner takes?
3. **Base means "not taught", never "not shown".** A base step stays on the
   trace and is performed by the player as a commit in the interface. It
   adds no unit and no edge, and the guide may mark it non-instructional
   (decision 2026-11-24), but it is not removed from the method.
4. **The interface is derived from the trace, not the reverse.** Every
   trace step is one player commit, made on the step's inputs as the
   interface lays them out (the thing worked on is the thing the step
   reasons about). A decision on the trace is posed as a commit. This
   replaces §7.15 item 8: what the interface poses follows the trace.
   How the inputs are laid out, and which gesture or field performs each
   step, is §7.18 (rules 7–10).
   Compact holes stay compact in the interface, but the callee's step is
   still on the trace, so the caller's reason can state it.
5. **Trace conformance is a gate.** For each item and seed, the
   interface's admitted routes, replayed, must be the trace's steps in an
   order the trace allows: each commit matched to one step, with the step's
   result as its value. A trace step with no commit, or a graded commit with
   no trace step, fails the gate. With rule 2 this makes an answer-only
   interface impossible unless the method truly is one step, in which case
   the step's rule and reason are still recorded and shown.
6. **The worked example is the trace, walked through the interface.** The
   guide's goal for a step is the step's reason; its direction is the
   step's rule applied to its inputs. There is no separate annotation to
   write, so there is nothing to fill from a template. Lesson items may add
   worked examples, but each is a trace held to rules 1 and 2.
7. **Minimal gates shrink the problem, never the method.** §7.14's
   smallest gate picks the smallest problem family that certifies the
   unit. It may not drop, merge or hide steps of that problem's trace to
   reduce the number of graded commits.

**Clarifications ([note 40](40-worked-solution-rules-review.md)).** A
review against the governing texts found rules 1–7 apply as written and
settled six unclear points:

8. **Calls are one step.** A use of another node is one *call step* of the
   caller's trace (inputs passed, rule "node u on these inputs", result
   u's output, the caller's reason), with u's trace under it as its
   expansion. Conformance matches the call step to one commit in the
   compact form and the expansion's steps in the expanded form. A value a
   later step uses is the result of some step, so a step folded into
   another commit, with no commit of its own, fails conformance.
9. **Readings are not steps.** A declared free reading (§7.12 item 8)
   makes a displayed value a step's input and has no commit. Any input
   that is not literally displayed is the result of a step, base or not,
   and that step is a commit.
10. **Decisions are fixed with the trace.** They are computed when the
    trace is written, by §7.12 item 3 and §7.15 items 10 and 13 applied to
    the item's declared palette (and declared mask), never to a built
    interface. A gate interface that supplies or fixes a trace decision
    fails conformance; lessons may supply decisions (§7.13 item 4).
11. **One trace per admitted method.** Every admitted route matches some
    stored trace and every stored trace is matched by some route. A route
    matching none fails until its method's trace is written and checked,
    or the interface refuses it. The route search finds untraced methods,
    shortcuts and ties; it never supplies a trace.
12. **Each step applies one registered production.** A base operation
    within the base's declared bounds, or one unit. A result another
    production computes is shown as an earlier step or a call step; a
    composite rule is a plan and is expanded. The step check executes the
    production on the recorded inputs and fails on inputs outside its
    ports or bounds as well as on a wrong result. This is also what "no
    rule over stated inputs" in rule 2 means.
13. **This section governs brainstorm 08** wherever that note makes the
    interface the source of a trace.

**Order of work.** Sample, then trace (rules 1–2, with the trace review),
then split and anchor (units labelled on trace steps), then translate the
families into hands-on items and derive the interfaces (rule 4, §7.18),
then gates including conformance (rule 5) and presentation (§7.18 rule
13), then the DAG. A run
that builds an interface before its traces pass rule 2 is not following P.

### 7.17 Three conflicts in this section, resolved (2026-11-25)

The audit of 2026-11-25 (`docs/audit-research-vs-workflow.md`) found
places where earlier text in §7 contradicts later rules, so two readers
following "exactly" could do different things. Each is settled here from
the results themselves, not by recency; the earlier text has been edited
to match.

1. **Edges: containment, not pricing (§7.3 step 4 against §7.13).**
   §7.9 item 2 prices *learning gates*: whether learning b is easier once a
   is known. Note 26 Q1 proves that no rule reading traces can identify a
   learning gate (every mixture probability of the gate gives the builder
   the same input), and the decision of 2026-11-25 forbids estimating it
   from data, so a priced learning-gate edge has no admissible evidence at
   all. A *requirement* is different: b's whole gate cannot be passed
   without executing a whenever a is called on every admitted route. That
   is decidable from the routes (note 37 certifies the route set), and note
   34 K1 proves that a lesson whose promised routes need a must have a
   before it in any order in which the lesson is available. So the edges
   are the containment order of §7.13, which is the only order both
   evidenced by content and required for availability; pricing keeps
   exactly the choices containment leaves open (§7.13 item 3).
2. **Merging: only with a certificate (§7.3 step 3 against §7.15 item
   9).** Theorem 1 defines atoms by inseparability over the whole problem
   space 𝒬, not over the bank, and holds only under (A), whose statement
   requires a stopping certificate before concluding that no separating
   problem exists. Co-occurrence in a finite bank is therefore a
   candidate, never a conclusion. For executions, inferences and
   recognitions a separating problem always exists: the single-step gate
   that presents exactly the step's premises (§7.15 item 10), which
   contains that step and no other unit. So they are never merged. A
   choice or scope step that the interface always poses together with
   another can stay merged only while no item can pose one without the
   other; if such an item is realized, the pair splits. Both texts were
   the same rule; step 3 now says so.
3. **Data and edges (§9 item 4 against the decision of 2026-11-25).** §9
   predates the decision. A containment edge is not a hypothesis with a
   confidence: given the certified route set, it holds or it doesn't, so a
   confidence threshold has nothing to act on. What learner data can still
   test are the hypotheses about learners ((T), (Bs), (H), §7.4) and the
   lesson grain, and only as evaluation after release (the scope note at
   the top of §7). §9 item 4 is struck to match.

4. **What counts as success for a route (§7.18 rule 1 against note 36,
   2026-11-26).** Note 36 calls a route irredundant when no proper part of
   it succeeds, and a reading of "succeeds" as "the final answer is
   accepted" makes every check and decision of a method optional, since
   dropping them still reaches the answer. §7.18 rule 1 defines ✓_G as
   decoding the final response and checking the source claim *including
   required scored work*, and §7.16 rule 5 requires a commit for every
   trace step; the decision of 2026-11-24 has the player commit every
   step. So the scored work is every step of a stored method, and a route
   succeeds when it completes one with its answer accepted. Over that
   ✓_G, a route is irredundant exactly when it contains no other stored
   method's steps, and a decision is committed before the step it
   settles (the step records it in `after`). Both texts were consistent;
   this states the reading.

The fourth conflict the audit listed (brainstorm 08 making the interface
the source of the trace) is settled by §7.16 rule 13.

### 7.18 From a sampled family to a hands-on item (rules from note 38)

[Note 38](38-open-problem-hands-on-tasks.md) asked how a sampled problem,
usually a short statement with an answer blank, becomes the hands-on item
the game poses; [its resolution](38-hands-on-task-resolution.md) answers.
This is P's *Translate* step: it runs after *Anchor* and before gates are
selected, and it produces the interfaces of §7.16 rule 4. Cited sections
(§1–§7 of the resolution) hold the proofs and the exact tests.

1. **The input is the family, and what is preserved is fixed first.**
   Preserve the givens, the requested result, relations a source figure
   encodes, and the checked methods. A publisher's wording, answer blank or
   multiple-choice format is not preserved (note 39 S5); an assessed act of
   writing or choosing must come from the family's work. At each parameter
   θ the translation returns (I, x, goal, ✓_G, b); ✓_G decodes the final
   response and checks the source claim, including required scored work.
   A family for which the construction fails has a reportable obstruction;
   a hands-on translation is not guaranteed to exist. (Resolution intro.)
2. **Medium steps are declared, never inferred.** A step is *medium* only
   if its key is a declared transport between declared representations of
   one value, copying every component unchanged, among forms declared
   interchangeable for the source claim and all later uses. A transport
   cannot discharge a production act, choice, applicability test or
   assessed form. Everything else is competence; with no declarations,
   every explicit operation is competence. Base membership never permits
   erasing an operation; a medium step still on the game trace is
   committed (§7.16 rule 3); free readings have no commit (§7.16 rule 9).
   If the typing rule puts an assessed production and an incidental copy
   under one key, refine the signature and re-run *Split*. No procedure
   recovers the medium class from unannotated traces and checkers (§1).
3. **Fidelity is tested at the ports.** Trace every input wire back through
   certified transports to its given or producing occurrence, and match the
   source and game diagrams per promised method: types, values under
   decoding, decision options and deciding feature, assessed roles, given
   versus requested ports, and *binding identity* (which object feeds which
   port, including repeated uses). The answer relation must agree in both
   directions on the declared responses. Report both the literal and the
   transport-contracted verdict. Every promised method has an admitted
   route; every admitted route matches a source method (§1).
4. **Matching traces does not preserve P's output; check the output.**
   Identical competence traces preserve the incidence table on a fixed
   bank, but a translation can still change the selected gate, an anchor,
   or a whole call (through one changed binding). The necessary and
   sufficient checks are: the separation bit for every relevant pair of
   protected keys; the anchor origins (or eligible witness sets) under the
   actual ranking; and each gate's column
   E_v = ∪_{compulsory j} ∩_{admitted h at j} C(h) of whole nodes executed
   in their contracted roles. When an existing graph is translated these
   must be equal; when P derives a new graph they come from the selected
   build (§1).
5. **Inverse forms.** An inverse stands in for a sampled draw only if it
   passes rule 3, gives the same information before each required choice,
   matches promised methods and routes in both directions, and carries the
   sampling law through the correspondence. Showing a result and asking
   for a preimage generally fails this. Otherwise an inverse is a distinct
   family: it may serve as practice of a forward component only if every
   admitted inverse route embeds the declared forward diagram (types,
   roles, values, wires), and every extra step is isolated by P with its
   own anchor. The bank keeps one faithful target realization per sampled
   obligation, with its original mass; an extra form needs its own sampled
   obligation or a required witness role and carries no source mass.
   Adding a form can change existing edges; check the columns of rule 4
   (§2).
6. **Instrument conventions are published before candidates.** Declare the
   carriers, base readers, one-drag templates (pick, drops, snap and
   rounding, displayed effects), field templates (language, editor, parse),
   canvas bounds, option vocabulary, error model, the able and blind
   response laws, and any bounds ε, N, d. These contain no list of types to
   be typed. The default laws: the able responder always gives a legal
   correct response; the blind responder is uniform on distinct semantic
   responses, one physical target per response (§3).
7. **A candidate commit for a step passes four checks** (§3 tests 1–4):
   (a) the picked and dropped carriers (or the field's bound objects) decode
   to the step's input occurrences, and every free reader is sound:
   O(z) = O(z′) implies v(z) = v(z′) on all legal configurations; (b) the
   table of the player's alternatives implements exactly the registered
   production at its key, both directions, and wrong acts set the product
   they express; (c) everything the interface shows at initialization, on
   hover, while snapping, on commit and on return has a declared origin in
   public givens, literal readers, certified transports or floor effects:
   no guard leaving only the correct target, no colouring by correctness,
   no preview of a unit's product before commit; (d) one parametrized
   template per step type, used in every occurrence (practice, gates,
   holes), never switched by family.
8. **Drag or entry is decided by evidence, and 𝒯 is an output.** At every
   required commit context h (base and medium commits included),
   e_h = P_able(success | h) − P_blind(success | h) = 1 − s_h − g_h under
   the declared laws. Discard any assignment with e_h ≤ 0 at some site or
   outside the declared bounds. Entry is faithful when the assessed act is
   producing the written string; a numeric or lexical result alone says
   nothing about the need to write. A scale that decodes the position the
   player chose may express a computed value in the same production; a
   scale that places the mark itself performs the computation. 𝒯 is the
   set of step types the selected build assigns fields (§3).
   *Amended by [note 91](91-free-commits-carry-no-evidence-resolution.md)
   (adopted 2026-11-30): a free commit, where every legal response is a
   correct act that continues a stored route at every θ of Θ, is not a
   required commit context; e is taken over the type's other commits.*
9. **Bounded one-drag existence.** With blind-uniform distinct
   destinations, m = |M| reachable destinations and a of them accepted, a
   bounded template exists iff at every required context 1 ≤ a ≤ ⌊εm⌋ and
   m ≤ N (and e > 0 where required). Count distinct reachable states for N
   and summed move masses for g. For a parametrized drag: the reachable
   image covers the required outputs and μ{accepted} ≤ ε. When a carrier
   state must mean the same response at all its uses, use one decoding
   variable per state, jointly across contexts (§3).
10. **Initial layout.** Place the public givens and the goal on available
    sites, reserve empty places for products, carry the same object
    forward (or through an audited transport). Every initially filled role
    has a source-given origin; given relations survive where a method uses
    them; a relation the player must establish (a role assignment, an
    order, a configuration) starts unestablished. Check every reachable
    display, preview and menu against the cues permitted at that stage,
    including how the generator chooses layout, option order and geometry
    across parameters (a layout chosen by the hidden answer leaks it). Keep
    only layouts with an unsupplied replay of every promised method and
    two-sided route matching. Arrangement is competence iff the registered
    act requires establishing the relation; otherwise it is a declared
    transport. "Some wrong arrangement is rejected" is not a valid test
    (§4).
    *Applied by [note 79](79-column-digits-and-slips-resolution.md)
    (adopted 2026-11-26): where a trace writes numbers into a chart
    (`pv.split`) and reads the answer off it (`pv.compose`), each
    product with a computed place goes in a chart cell whose row and
    count per column are maxima over the certified Θ, drawn from the
    start; types whose every occurrence has a cell take one shared tray
    (tile-to-cell, decoded by the cell); an answer cell waiting on a
    carry decision takes the gesture of the committed outcome. In a
    test, acts after any wrong commit stay available, unscored when
    their inputs are out of bounds and graded on their actual inputs
    otherwise (resolution of problem 38 §3).*
11. **Selecting the build, jointly.** Families sharing a step type share its
    template (rule 7d), so choose over joint tuples, not family by family,
    unless the joint selection is checked directly. Feasibility first: rules
    1–10, H1–H8 of note 38, P's anchors, compulsory gates, conformance,
    forcing, acyclicity and lesson availability, parameter coverage (rule
    12), and fixed columns when translating a fixed graph. Then, in order:
    fewest additional families for declared auxiliary obligations; most
    distinct original target types assigned a drag; fewest additional
    types requiring fields; largest minimum of e_h over required contexts;
    smallest maximum of medium commits on an admitted target route;
    smallest maximum of visible sentences; smallest declared certification
    cost (note 37 Q3). Ties: least canonical encoding of the whole tuple
    under renaming; a perfectly symmetric orbit is returned as the orbit.
    Report each gate's guess rate as accepted leaves over all leaves of
    the capped play tree under the stated stopping rule (§5).
    *Amended by [note 78](78-gesture-time-in-template-selection-resolution.md)
    (adopted 2026-11-26): (i) a drag is infeasible where the entry template
    has at least its e and is faster for every operator vector of the
    durations box, operators shared; (ii) "largest minimum of e_h" counts
    g under the blind law uniform over the template's responses in the
    type's recorded result set R_T, where |R_T| ≥ 2, and under rule 8's
    declared law where |R_T| = 1; (iii) a number board's detents are R_T
    at hundred-chart positions (rule 9's N is the range 0–199 on grade 4's
    canvas), infeasible outside that range or with one detent.*
    *Amended by [note 80](80-response-carriers-per-item-resolution.md)
    (adopted 2026-11-26): (iv) a drag template is infeasible where
    another drag with the same drag count and ranking e no worse has the
    lower worst-case count of inspected items at every required commit
    (the durations box's shared operators, a positive search slope);
    (v) a chart cell's tray offers the cell's declared language, 0–9.*
    *Amended by [note 81](81-learning-cost-in-template-selection-resolution.md)
    (adopted 2026-11-26): (vi) the last criterion before the canonical
    tie-break is the smallest number of distinct response carriers in
    the whole build, each counted once.*
    *Applied by [note 86](86-menu-exclusions-judged-rendered-resolution.md)
    (adopted 2026-11-26): a look that finds a template wrong prompts a
    reading of the family's checked method for the step's assessed act;
    a stated act, kept as a sourced input, is applied as feasibility
    before these criteria (its form under rule 8: language-complete
    templates pass, menus narrowed to results fail; its relation under
    rule 10, and a relation the signature lacks goes to the trace stage
    under rule 2); an unstated act changes nothing; a rerun that changes
    what a player sees attaches before and after previews.*
12. **Certify the whole declared parameter set.** Sampled seeds prove
    nothing about Θ. Enumerate a finite Θ; for an infinite Θ give finitely
    many cells covering Θ with a bidirectional replay correspondence per
    cell (§6 items 1–4). No total algorithm exists, so an incomplete search
    reports the uncovered cell or unproved implication as an outstanding
    obligation, and the family is not certified. If Θ is restricted to the
    cases a template supports, Θ′ is a different declared scope: record the
    lost cases and mass, condition the law, and recompute rule 4's checks
    on the retained domain (§6).
13. **The presentation gate.** A *statement-with-fields exercise* has its
    needed givens only as tokens of incidental text and every required
    commit as a result field. Every item must pass the replay predicate
    (§7): (1) every required given and live step input has a visible,
    model-bound carrier with an occurrence-level binding and a valid
    reading, and removing the incidental prompt text leaves every operand
    available; (2) at every offered commit, the step uses a field iff its
    type is in 𝒯, otherwise the selected drag on its input carriers; the
    product is a visible representation of what the player supplied; and
    the combined visible display, carriers and overlays included, has at
    most two sentences; (3) a within-cap success exists, every admitted
    route conforms bijectively to its game method and source diagram, and
    every promised method is witnessed. Through holes the child is checked
    in the caller's display and state context (overlay sentences, remaining
    cap); two screens that pass alone do not pass together automatically.
14. **What a build records per family:** source weight and bindings,
    checked methods, protected acts and interchangeable representations;
    the selected template per type (hence 𝒯); input and output bindings;
    initial layout; the certified parameter support; the replay
    certificate, per-step evidence, per-gate guess rate, anchor origins and
    gate columns. A witness shows realizability; a failed check names the
    binding, display, move or route; exhaustion proves infeasibility within
    the declared vocabulary. A translation of sampled instances never
    authorizes a different target distribution, an unproved family, or an
    edge inferred from two labels on one trace.

**Enforced in code** (each with planted-violation tests).
`procedure/check.py --stage translate` checks the record of rule 14
(published conventions, declared media, one mode and template per step
type, positive evidence), the joint selection of rule 11 (it enumerates
the recorded candidates jointly, or, when no layout requires a template,
decides the independent type and layout components exactly, which a test
checks against enumeration; the built tuple must be the least), and the parameter certificates of rule 12 (enumeration of the
whole declared set, or a partition into cells with representatives and
proof files). In `interfaces/src/engine/`: G11 (mode and template per
move, prompt length), G12 carrier binding (rule 7a, rule 13 parts 1–2:
givens on published carriers, operands are exactly the step's inputs by
origin, the product visible with the player's value), G13 display timing
(rule 7c: every visible or previewed object comes from a given, a
committed product, floor or text, nothing shows a pending result, display
and preview code never consult a checker), G14 counts (rules 8, 9, 11: m,
a and e at every commit, the declared ε and N, the record never
overstating e, and the item's guess rate under uniform complete play),
G15 gate columns (rule 4, against the record and the published DAG) and
G16 parameter support (rule 12: replay at every recorded parameter or
cell representative). What stays procedure text is in
[`docs/audit-research-vs-workflow.md`](../audit-research-vs-workflow.md).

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
  answered in [note 18](18-skill-atoms-and-granularity.md)). Anchored Boolean factorizations of transfer are unique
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
