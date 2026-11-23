# Deriving the mastery scheduler: formulation and the theorems we need

Theory note, started 2026-11-23. Question from Anthony: is there an
objectively correct mastery/spaced-repetition engine, derivable from a
mathematical model of forgetting plus skill overlap, and which theorems would
we need to prove to derive it?

Every claim below is tagged:

- **[Lit]** established in the cited literature.
- **[Derived]** follows from the stated model by a short argument given here.
- **[Conjecture]** my proposal or guess; not established, needs proof or data.

## 0. Short answer

Mostly yes, with one honest caveat. A "correct" scheduler has three layers,
and only two of them are things you can be right or wrong about:

1. **The model** (how memory decays, how skills overlap, how answers relate to
   memory). This is empirical science. It's settled by **out-of-sample
   prediction** of answers, not by argument. The literature has strong
   candidates for every piece.
2. **The objective** (what we want to maximize). This is a value choice, so
   it can't be derived. But there is a canonical, literature-standard choice
   (expected knowledge held over time), and once fixed nothing else is free.
3. **The policy** (what to schedule next). Given 1 and 2 this is a
   well-posed stochastic control problem (a POMDP). Its optimal solution *is*
   the correct scheduler. The theorems we need are the ones that make that
   solution computable and that show which simple rules (thresholds, indices,
   greedy covering) are exactly or nearly optimal.

The key modelling move (section 2): represent skill overlap as **shared
components**, not as weighted edges between topics. Math Academy's
encompassing graph then falls out as a *projection* of the component model,
and most of the 11 unpublished functions listed in
[`mastery-engine-sourcing.md`](../mastery-engine-sourcing.md) stop being
functions anyone has to invent (section 4).

## 1. Literature map

### 1.1 Forgetting and the spacing effect (single item)

- **Two-component / DSR models.** Memory state = stability S (time scale of
  forgetting) and retrievability R (current recall probability), plus item
  difficulty D. Wozniak, Gorzelańczyk & Murakowski 1995 (SuperMemo); FSRS
  (open-spaced-repetition, Ye et al.) is the current open, benchmarked
  descendant. **[Lit]** The empirical regularity that matters most for us:
  the stability gain from a successful review *decreases as R at review time
  increases* (reviewing early buys little), which is the spacing effect in
  DSR form. **[Lit]**
- **ACT-R activation model.** Pavlik & Anderson 2005 (*Cognitive Science*):
  each practice adds a memory trace; activation m = ln Σ t_j^(−d_j), where
  each trace's decay d_j depends on activation when it was laid down. The
  spacing effect is a *consequence* of the mechanism rather than a fitted
  rule. Retrieval latency ∝ e^(−m), so response time is evidence about
  memory too. **[Lit]**
- **Multiscale Context Model.** Mozer et al. 2009 (NIPS): a cascade of leaky
  integrators; also derives the spacing effect. Used by Lindsey et al. 2014
  (*Psych. Science*) for personalized review in a real classroom, which beat
  standard schedules on exams. **[Lit]**
- **Half-life regression.** Settles & Meeder 2016 (Duolingo): exponential
  forgetting with half-life log-linear in practice counts. Simpler and less
  accurate, but the model used in most of the optimality proofs below. **[Lit]**
- **Very recent:** Schill 2026 (arXiv 2610.10548) proposes a 7-parameter SBD
  model with near-FSRS accuracy on 10k Anki users, and schedules with a
  Whittle index (see 1.4), citing but not proving indexability. **[Lit,
  preprint]**

### 1.2 Skill overlap and transfer

- **Identical elements.** Thorndike & Woodworth 1901: transfer between tasks
  occurs to the extent they share elements. **[Lit]**
- **Singley & Anderson 1989**, *The Transfer of Cognitive Skill*: made this
  quantitative in ACT*; transfer between tasks is predicted by the number of
  shared production rules. Taatgen 2013 (*Psych. Review*, "The nature and
  transfer of cognitive skills", PRIMs) refines the element grain and makes
  quantitative transfer predictions. **[Lit]**
- **Knowledge components and the Q-matrix.** Koedinger, Corbett & Perfetti
  2012 (KLI framework); Tatsuoka's rule-space Q-matrix: each task is tagged
  with the set of components it requires. Conjunctive response models (DINA
  family) say a task succeeds iff all its required components are available,
  up to slip/guess. **[Lit]**
- **Knowledge tracing with forgetting over multi-skill items.** BKT (Corbett
  & Anderson 1995), AFM/LFA (Cen, Koedinger & Junker 2006), PFA (Pavlik, Cen
  & Koedinger 2009), and specifically **DAS3H** (Choffin et al. 2019, EDM),
  which combines a Q-matrix over skills with time-windowed forgetting
  features, and improves prediction over single-skill forgetting models.
  Choffin, Popineau & Bourda 2021 (*JEDM* 13(3)) extend spacing heuristics to
  multi-skill items, empirically only; they report the optimum as
  intractable and give no guarantee. **[Lit]**
- **Evidence that implicit repetition is real at long time scales.** Bahrick
  & Hall 1991 (*JEP: General*): retention of high-school algebra over up to 50
  years was near-flat for people who went on to take higher math, and decayed
  to near chance for those who didn't. Advanced coursework maintained the
  components it used. **[Lit]**
- **Caveat: negative transfer.** Retrieval practice of some items can
  suppress related unpractised items (retrieval-induced forgetting; Anderson,
  Bjork & Bjork 1994). Mostly shown for verbal material, not procedures, but
  it means "overlap only ever helps" is an assumption. **[Lit]**

### 1.3 Structure of the prerequisite graph

- **Knowledge Space Theory** (Doignon & Falmagne 1985; Falmagne & Doignon
  2011, *Learning Spaces*; the theory behind ALEKS). A knowledge state is a set
  of mastered topics; the "outer fringe" of a state is exactly our
  **frontier**. A prerequisite DAG with conjunctive prerequisites corresponds,
  by Birkhoff's theorem, to a quasi-ordinal knowledge space (closed under
  union and intersection). Learning spaces (antimatroids) generalize this to
  "either of these routes" prerequisites. **[Lit]** So the frontier and the
  learnability structure are already fully formalized; nothing to invent.

### 1.4 Optimal scheduling: what has been proven

- **Karush & Dear 1967** (*Management Science* 13(11)): optimal item
  presentation strategy for an all-or-none learning model; Atkinson 1972
  applied such model-derived strategies to vocabulary and beat learner-chosen
  orders. The earliest instance of exactly the programme Anthony is
  describing. **[Lit]**
- **Pavlik & Anderson 2008** (*JEP: Applied*): computing the optimal practice
  schedule from the ACT-R model; the optimal choice maximizes long-term
  activation gain per unit time. **[Lit]**
- **Novikoff, Kleinberg & Strogatz 2012** (*PNAS*, "Education of a model
  student"): combinatorial theorems about which spacing patterns are
  achievable/optimal for infinitely many items under an abstract forgetting
  model. **[Lit]**
- **Reddy, Labutov, Banerjee & Joachims 2016** (KDD): Leitner system as a
  queueing network; throughput-optimal arrival rates. **[Lit]**
- **Tabibian et al. 2019** (*PNAS*, "Memorize"): spaced repetition as
  stochastic optimal control of marked temporal point processes; under
  exponential forgetting with a quadratic cost on review intensity, the
  optimal review rate is proportional to 1 − R(t). A closed-form optimal
  policy. **[Lit]**
- **Hunziker et al. 2019** (NeurIPS, "Teaching multiple concepts to a
  forgetful learner"): objective = average area under recall curves; general
  problem is NP-hard; greedy is near-optimal with a data-dependent bound
  (via stochastic string-submodularity), reducing to the (1 − 1/e) factor in
  the ideal case. HLR memory, one concept per card, no overlap. **[Lit]**
- **Ye, Su & Cao 2022** (KDD, SSP-MMC): per-item scheduling as a stochastic
  shortest path problem solved by dynamic programming on a fitted memory
  model; deployed at MaiMemo; precursor of FSRS's optimizer. **[Lit]**
- **Restless bandits.** Whittle 1988; Weber & Weiss 1990 (index policies are
  asymptotically optimal under indexability plus a stability condition);
  weakly coupled MDPs and their Lagrangian relaxations (Hawkins 2003; Adelman
  & Mersereau 2008). Reviewing is naturally a restless bandit: every item's
  state evolves (decays) whether or not you touch it. **[Lit]**
- **POMDP teaching.** Rafferty, Brunskill, Griffiths & Shafto 2016
  (*Cognitive Science*): teaching as POMDP planning over a learner model.
  **[Lit]**

**What I could not find:** any optimality result for scheduling when one
practice event strengthens *several overlapping* skills under forgetting.
DAS3H and Choffin 2021 model it and simulate heuristics; Hunziker 2019 proves
guarantees without overlap; Math Academy has the heuristic without the
theory. That gap is exactly where our theorems live. **[Lit search; could be
incomplete]**

## 2. The formulation

### 2.1 Components, not weighted edges **[Conjecture: proposed formalization]**

- A finite set U of **components** (knowledge components / productions /
  "identical elements"), each with an importance measure μ(u) > 0 (e.g. the
  share of solve-time it accounts for).
- Each topic T has a component set K(T) ⊆ U. A topic's new content is the
  components it adds: K(T) \ ∪ K(prerequisites).
- Each component u has its own **memory state** m_u(t) (e.g. FSRS's (S, D,
  last review time), or an ACT-R trace list), giving retrievability R_u(t).
- **Response model.** A question on topic T is answered correctly with
  probability from a conjunctive-with-noise model, e.g.
  P(correct) = g + (1 − s − g) · ∏_{u∈K(T)} R_u(t), with slip s and guess g
  (DINA with forgetting). An IRT/Rasch-style compensatory version is the
  alternative; which fits math better is an empirical question (section 5).
- **Practice event.** Working a problem on topic T is a retrieval attempt on
  every u ∈ K(T). Each such u receives the memory model's update for a
  success or failure at its *own* current R_u. That is the whole of
  "implicit repetition".

The encompassing weight is then not a primitive but a derived quantity:

> w(A, B) = μ(K(A) ∩ K(B)) / μ(K(B)) = the fraction of B exercised by A.

This is Skycak's own informal reading of a weight ("the fraction of the
simpler topic practised by the advanced one"), made literal. **[Derived from
his stated semantics]**

### 2.2 How Math Academy's published structure falls out **[Derived]**

| Published rule | In the component model |
|---|---|
| Separate encompassing graph; prerequisite graph gives wrong credit | Prerequisite = "must have learned before". Credit = component overlap. They're different relations on the same sets, and only the second moves memory. |
| Credit flows down on a pass | A pass is evidence every u ∈ K(A) was retrieved, so each gets a success update. Encompassed topics share those u. |
| Full encompassing trunks pass credit unhindered | If K(C) ⊆ K(B) ⊆ K(A), all of C's components are exercised: w = 1·1 = 1, exactly. |
| Penalty flows up on a fail | Failing B lowers the posterior on B's components; every A with K(A) ⊇ those components now has lower predicted success. |
| Early reviews count less | The memory update itself gives less stability for retrieval at high R (spacing effect, 1.1). |
| Speed = ability / difficulty | Rasch: odds of success = e^(θ − b) = (e^θ)/(e^b), a ratio of ability to difficulty. |
| Due reviews are explicit, never left to implicit credit | Optimal-control consequence if implicit practice is less effective than explicit (see 4, item "speed < 1"). |

So the component model reproduces the published structure. That's the main
evidence it's the right formalization rather than a new invention.

### 2.3 Where the topic-level projection is exact, and where it isn't

**Proposition 1 (path products).** **[Derived; proof here]** Define w as
above, and consider a path A → B → C.

(a) If K(C) ⊆ K(B) ⊆ K(A), then w(A,B)·w(B,C) = w(A,C) = 1.

(b) In general, w(A,B)·w(B,C) = w(A,C) iff
μ(K(A)∩K(C)) · μ(K(B)) = μ(K(A)∩K(B)) · μ(K(B)∩K(C)).
If B *separates* A from C (K(A)∩K(C) ⊆ K(B)), this says: within K(B),
"exercised by A" and "used by C" are independent under μ normalized to K(B).

(c) The path product is neither an upper nor a lower bound (μ uniform).
Overestimate: K(A) = {x}, K(B) = {x, y}, K(C) = {y}: product (1/2)·1 = 1/2,
truth 0. Underestimate: K(A) = {x, z}, K(B) = {y, z}, K(C) = {x, y}:
product (1/2)·(1/2) = 1/4, truth 1/2.

(d) If the family {K(T)} is laminar (any two sets nested or disjoint), every
nonzero downward weight is 1. So **partial encompassings exist only when
overlaps are non-laminar, which is exactly when path products are inexact.**

(e) No rule for combining several paths (max, sum, noisy-OR) can recover
w(A,C) in general, because the path values don't determine μ(K(A)∩K(C)).

Proof sketch: (a), (b) by substituting the definition; (c) by the
examples; (d) because B ⊂ A gives w(A,B) = 1 and A ⊂ B means A is the
simpler topic; (e) by (c), since two configurations with identical path
weights can differ in direct overlap. ∎

Consequence: Math Academy's "credit fades along partial paths" is a
mean-field approximation of the component model (it assumes the independence
in (b)). Items 7 and 8 in the sourcing note (how credit fades and combines)
have a correct answer, and it's "don't propagate along paths; compute w(A,C)
from the component sets, or better, update components directly."

**Proposition 2 (the topic scalar is lossy).** **[Derived]** A single
per-topic memory scalar (repNum/memory) is a sufficient statistic for the
topic's recall only if all of the topic's components have the same memory
state. Partial credit gives different components different histories by
design, so a topic-level scalar is always an approximation once partial
encompassings exist. The component model carries no such loss.

### 2.4 Observations and inference **[Derived]**

- **A pass on A**: (ignoring slip) every u ∈ K(A) was retrieved; each gets a
  success update.
- **A fail on A**: under the conjunctive model,
  P(u was the failure | A failed) = (1 − R_u) / (1 − ∏_{v∈K(A)} R_v)
  (marginal; several can fail at once). Blame lands mostly on the weakest
  components, typically the newest one. This *derives* why "penalty up, no
  credit change down" is a good approximation: the newly added component
  usually carries the blame. It also predicts a small **down**-penalty to
  encompassed topics in proportion to their blame. That's a place where the
  derived rule and the published heuristic differ.
- **Several questions with mixed results**: multiply the per-question
  likelihoods. No separate "score to rawDelta" function is needed.
- **Response time**: under ACT-R, latency ∝ e^(−activation), so a slow
  correct answer is evidence of lower memory strength than a fast one. Speed
  then enters as an observation, not a separate knob.

### 2.5 Objective **[Value choice; literature-standard form]**

The policy picks tasks (lessons on frontier topics, reviews, later quizzes),
each costing time. I propose:

> maximize E ∫ e^(−δt) Σ_T v_T · P_T(t) dt

where P_T(t) is the probability the learner can do topic T at time t (0 if
not yet learned), v_T a topic's value, δ a discount rate (or use long-run
average reward instead of discounting).

- This is the "area under the recall curve" objective used by Tabibian 2019,
  Hunziker 2019 and Schill 2026, extended to include learning new topics.
  **[Lit for the form]**
- Lessons raise the sum by adding a new P_T; reviews keep existing P_T up;
  lesson success depends on prerequisites' components still being
  retrievable. So **the trade-off between learning and reviewing, and the
  need to keep prerequisites sharp, come out of one objective** rather than
  being separate rules. **[Derived]**
- The two genuinely free inputs are v_T (uniform v = "number of things you
  can currently do"; or weight by how much a topic unlocks) and δ (how far
  ahead we care). Those are the only places a human judgement enters.
- Game tie-in (principle 7) **[Conjecture]**: if outer-loop income is tied to
  the marginal value of each action under this objective, then the
  game-optimal and learning-optimal choices coincide by construction.

### 2.6 The control problem

State: belief over all component memory states (plus learner parameters).
Actions: tasks. Transitions: the memory model. Observations: answers and
times. This is a POMDP and, because components decay whether or not they're
practised, a **restless bandit with combinatorial (overlapping) actions**.
Exactly solving it is hopeless at course scale (Hunziker 2019 show NP-hardness
even without overlap), so the question becomes which tractable policies are
provably optimal or near-optimal. That's what the theorems are for.

## 3. The theorems we need

In dependency order. Each says what it would let us derive.

### T1. Single-component index (the due criterion)

**Statement wanted:** for one component under the chosen memory model (DSR
or ACT-R), with reward = discounted area under R and a charge λ per unit of
review time, the problem is **indexable** in Whittle's sense, and the
optimal policy is "review iff R falls below a threshold r*(S, D, λ)".
**Derives:** the interval, the due threshold, initial interval and growth
(sourcing items 1, 2): due ⇔ Whittle index ≥ current price of time.
**Status:** proven for HLR-type exponential forgetting in the
intensity-control form (Tabibian 2019); solved numerically per item (SSP-MMC
2022; FSRS's optimal-retention simulation); used without proof by Schill
2026. Not proven for DSR/power-law models as far as I found. **This is the
first thing to attack**, and it can be checked numerically before proving
(value iteration on a fitted FSRS, test monotonicity of the threshold).

### T2. Decomposition under overlap

**Statement wanted:** for the weakly coupled problem (a task touches several
components), the Lagrangian relaxation with one price λ on time gives a task
index ≈ Σ_{u∈K(task)} (component index gain) − λ·(task time), and the policy
"do the highest-index task" is within a bounded gap of optimal (asymptotically
optimal as the course grows).
**Derives:** task selection, including choosing an advanced review because it
knocks out several due components ("repetition compression", item 9).
**Status:** relaxation bounds for weakly coupled MDPs exist (Hawkins 2003;
Adelman & Mersereau 2008); asymptotic optimality of Whittle indices
(Weber & Weiss 1990) needs identical, independently-acted arms, which
overlapping tasks violate. Open.

### T3. Submodularity of within-session covering

**Statement wanted:** the value of a set (or sequence) of tasks in a session
is monotone and (string-)submodular in the components covered, whenever the
memory model's stability gain decreases with R (massing has diminishing
returns).
**Derives:** greedy repetition compression is (1 − 1/e)-near-optimal
(Nemhauser, Wolsey & Fisher 1978), and by Feige 1998 essentially nothing
polynomial does better. Turns Skycak's verbal heuristic into an algorithm
with a guarantee.
**Status:** Hunziker 2019 proved the analogous result without overlap, with
data-dependent constants. Extending to coverage functions over K(task) is my
conjecture. **[Conjecture]**

### T4. Aggregation error

**Statement wanted:** bounds on the prediction error of a topic-level
fractional-credit scheme relative to the component model, in terms of how
far {K(T)} is from laminar (Proposition 1d) and how heterogeneous component
states become (Proposition 2). A lumpability result in the Kemeny–Snell sense.
**Derives:** when it's safe to run the cheaper topic-level engine (Math
Academy's level of description), and how much accuracy that costs.
**Status:** Propositions 1–2 above are the easy half. The bound is open.

### T5. Lessons versus reviews

**Statement wanted:** under the objective in 2.5, the optimal policy is
still index-type across both kinds of action: a lesson's index is the
expected gain from acquiring the topic (which falls as its prerequisites'
R falls), and prerequisite reviews have their index raised by the lessons
they enable.
**Derives:** frontier pacing, "review prerequisites before teaching on top of
them", and the quantitative version of "prerequisites must be automatic".
**Status:** Open. **[Conjecture]**

### T6. Remediation as a sequential test

**Statement wanted:** after lesson failures, the posterior that a specific
prerequisite component is the bottleneck follows from 2.4; the optimal
trigger for remedial work is a sequential probability ratio test.
**Derives:** sourcing item on plateau remediation; replaces "two failures in
a row" with a likelihood threshold.
**Status:** SPRT optimality is classical (Wald & Wolfowitz 1948); applying it
here is routine once the model exists. **[Derived, modulo details]**

### T7. Identifiability of components from play data

**Statement wanted:** the component sets K(T) (a Q-matrix) and memory
parameters are identifiable from learners' response histories, so authored
components can be checked and refined against data instead of trusted.
**Status:** identifiability theory exists for static Q-matrix models (Chen,
Liu, Xu & Ying 2015, *JASA*; Xu 2017, *Annals of Statistics*); LFA (Cen et
al. 2006) refines Q-matrices empirically. With forgetting dynamics: open as
far as I found.

## 4. The 11 unpublished pieces, revisited

| Sourcing-note item | Where it now comes from |
|---|---|
| 1. Interval and growth | T1 (index threshold on the fitted memory model) |
| 2. Due threshold | T1 (threshold = price of time λ) |
| 3. Score to credit, mixed results | Likelihood of answers (and times) under 2.4 |
| 4. Early-review discount | Memory model's R-dependent update (1.1) |
| 5. Overdue decay | Same; plus the fail-blame formula in 2.4 |
| 6. Speed formula | Rasch/learner parameters, fit by likelihood |
| 7. Credit along partial paths / multiple paths | Proposition 1: compute from components, don't propagate |
| 8. Penalty attenuation | 2.4 blame posterior |
| 9. Task selection / compression | T2 + T3 |
| 10. Diagnostic, return from break | Adaptive testing on the same model; KST already covers placement (ALEKS) |
| 11. Encompassing graph and weights | Becomes authoring component sets K(T), then checked by T7 |

What remains genuinely empirical **[open, needs data]**:

- Which memory model fits *procedural math* best. Existing benchmarks (FSRS,
  SBD) are flashcards. Choose by held-out log-loss once we have data; until
  then FSRS is the best-validated default.
- Whether implicit practice inside a composite task is as effective as
  explicit practice (an efficacy η ≤ 1 per component or per learner).
  Math Academy's "speed < 1 ⇒ discard implicit credit" reads like η ≈ 0 for
  slow learners. I can't derive that; it's a parameter to estimate.
  **[Conjecture]**
- Conjunctive versus compensatory composition of components.
- Whether negative transfer (1.2) matters for arithmetic procedures.

## 5. Tension with principle 12

Principle 12 says "follow Math Academy, don't roll our own". This note
proposes something different in kind: not a variant of FIRe, but a model in
which FIRe's published rules are theorems or approximations, so the
unpublished parts are computed rather than chosen. Where the two disagree
(multi-path combination; a small down-penalty on failure) the model gives a
reason. Whether that counts as honouring principle 12 or replacing it is
Anthony's call, and the principle should be updated to say which.

## 6. Proposed next steps

1. Fix the formalization in 2.1 (component sets + per-component FSRS-style
   memory + conjunctive response) as the working ground truth.
2. Attack T1 first, numerically then formally: fit-free FSRS default
   parameters, compute the optimal single-component policy by value
   iteration, check threshold structure and indexability.
3. Build a small simulator over a toy 4th-grade graph with authored
   component sets, to test T2/T3 conjectures (greedy covering vs. exact
   optimum on small instances) before trying to prove them.
4. Write the component sets for the prototype's topics; derive w(A,B) from
   them and compare with how an expert would set encompassing weights.

## 7. Sent out for external research

[`02-open-problem-index-coverage.md`](02-open-problem-index-coverage.md)
states T1 (as Conjecture A) and T2/T3 (as Conjecture B) as one
self-contained open problem.

For this discrete-time review model, the universal T1 and T2/T3 conjectures
have counterexamples. The proofs and the attainable replication benchmark
are in the [resolution](03-index-coverage-resolution.md).
