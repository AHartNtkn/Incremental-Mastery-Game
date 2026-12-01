# What learner data can identify about skills

**Item requirements and lesson prerequisites can be measured separately, even when every problem uses several skills.** In a fresh cohort, move a fixed wait from just before one named lesson to just after it, keeping all other lesson times and the target time fixed. The change in a later item's success rate identifies whether it uses that component. The change in a later lesson's success rate identifies whether the component gates that lesson. This gives a target for building the graph and tests for correcting it. Optimal scheduling alone admits multiple incompatible minimal descriptions, and placing an unseen item requires an additional assumption about how content predicts its parameters. [Questions Q1–Q6](16-open-problem-skill-structure.md#q1-dynamic-identifiability) · [Results for Q7–Q9 on skill atoms and lesson size](18-skill-atoms-and-granularity.md) · [Model and motivation](../15-skill-structure-formulation.md)

| Question | Resolution |
|---|---|
| [Q1. Identification](#q1-identifying-item-requirements-and-lesson-gates) | Paired delays identify both edge types on any finite prerequisite DAG under stated timing and observation conditions. An explicit inverse recovers the homogeneous exponential model with one action per day. An observable-space criterion gives the full equivalence class for a specified general experiment. |
| [Q2. Canonical breakdown](#q2-what-a-minimal-breakdown-preserves) | Controlled prediction and exact reward bisimulation each have a canonical quotient. Two skills suffice to disprove uniqueness under zero decision loss and continuity of a smallest discrete approximation. The deterministic item closure has an explicit minimal conjunctive representation. |
| [Q3. Tests and banks](#q3-testing-a-learner-and-designing-the-bank) | A posterior recursion and a minimax linear program give optimal sequential tests. Practice can make the locally most informative item strictly suboptimal. Diagnosing every component needs one distinct witness per component. Passing a whole chain can take one final-stage item. Path-bank coverage has an exact probability. |
| [Q4. Cost of evidence](#q4-buying-proposals-and-learner-evidence) | Proposer overlap determines the error left by repetition. Even identifiable models have unbounded worst-case cost without a signal margin. Calibrated gate experiments admit matching cost bounds and an explicit exploration-price threshold. |
| [Q5. Incremental extension](#q5-updating-a-breakdown-as-evidence-arrives) | Exact local likelihood improvements can stop at the wrong row. Certified edits yield order independence. One new topic can affect $\lfloor v^2/4\rfloor$ old covers among $v$ old topics while preserving their order. |
| [Q6. Content transfer](#q6-predicting-the-requirements-of-an-unseen-item) | The trajectory likelihood identifies a decoder under separating experiments. With unrestricted content labels the exact risk is controlled by unseen mass. For a finite shared decoder class, a transfer bound separates content coverage from learner noise. |

A problem $q$ exercises the components in $K(q)$. A lesson on component $u$ requires the components in $G(u)$. If $R_v$ is the current recall of $v$, the probabilities of an item success and a first lesson success are, respectively,

$$
g_q+(1-s_q-g_q)\prod_{v\in K(q)}R_v,
\qquad
\rho_u\prod_{v\in G(u)}R_v .
$$

Practice resets the age of each learned component in the item and changes its stability according to its retrieval outcome. The scheduling objective is the expected discounted sum of weighted recalls, with discount $0<\beta<1$ and a daily time budget. Each result below states what the observer can measure or change. The examples with fixed stability are admissible exponential-memory learners with both update multipliers equal to one.

## Q1. Identifying item requirements and lesson gates

A paired-delay experiment on named lessons identifies both edge sets on arbitrary finite DAGs. It allows composite items, temporal dependence of responses, and an unknown strictly decreasing forgetting curve. The homogeneous exponential model admits an explicit inverse with one action per day. For the unrestricted model, the exact equivalence test is an observable linear space, generally infinite dimensional.

Controlled causal states describe a minimal predictor of an input-output process. Finite probabilistic automata admit polynomial-time equivalence checks via linear representations. The operator characterization below adapts that idea to the present action and observation interface. [Barnett and Crutchfield](https://arxiv.org/abs/1412.2690), [Tzeng](https://epubs.siam.org/doi/abs/10.1137/0221017).

### First specify the experiment

Fix a common action alphabet, initial law, observable lesson signal, and joint kernel of the response and the memory update. With named lessons the component labels are the lesson handles. Relabeling must carry the interface along with the graph. One cannot compare policies with different sets of lesson handles without specifying a correspondence. For an attempted lesson on a learned component fix a convention, e.g. an observable already-learned signal and no update. An all-unlearned start and logged success flags are assumptions of the constructive experiments below. The general operator test works with any specified interface.

Even the stated marginals do not specify the trajectory law. Take one learned component with recall $1/2$, a noiseless singleton item, and exponential gains $a>1$ and $b=1$. Let $T$ be retrieval success. In one admissible coupling $Y=T$. In another, conditionally independently sample $T$ and $Y$ with the same Bernoulli marginal. The next day's response after $Y=1$ has probability $2^{-1/(aS)}$ under the first coupling and $[2^{-1/(aS)}+2^{-1/S}]/2$ under the second. The natural explicit completion is to sample retrievals, then score the all-retrieved indicator through the item slip/guess channel. For calibration below we need only the independent component-retrieval marginals because we average over the first score.

### Exact equivalence for any logging policy

Include the fixed learner type in the hidden state $Z$. For model $B$ with initial law $\mu^B$, define its action-output operator by

$$
(T^B_{ay}\varphi)(z)=\mathbb E_B[\mathbf{1}_{\{Y=y\}}\varphi(Z')\mid Z=z, a].
$$

Time increments belong to the action alphabet, or can be represented by daily waits. For candidate models $B,C$, let $T_{ay}$ act block-diagonally on their two state spaces and set $\lambda=(\mu^B,-\mu^C)$. For a word $w=(a_1,y_1)\cdots(a_k,y_k)$ let $T_w$ be the ordered product. Let $V_\pi$ be the linear span of $T_w\mathbf 1$ over words whose product of logged conditional action probabilities is positive. Then

$$
B\equiv_\pi C\quad\Longleftrightarrow\quad
\lambda(v)=0\quad\text{for every }v\in V_\pi .
$$

**Proof.** The probability of the observed cylinder $w$ is the policy-weight product times $\mu^B T^B_w\mathbf 1$. Equality on supported cylinders gives the criterion by linearity, and cylinders determine the path law. For equivalence under every policy, take all words. One deterministic intervention can force the actions along any given word. The resulting space $V$ is the smallest linear space containing $\mathbf 1$ and invariant under all $T_{ay}$. For point identification up to relabeling, the test must separate truth from every candidate outside its relabeling orbit. This describes all equivalences, including nuisance-parameter tradeoffs.

For finite hidden spaces of combined size $D$, start with $\operatorname{span}\{\mathbf 1\}$ and adjoin its images under all $T_{ay}$ until stable. Every strict increase adds a dimension, so words of length at most $D-1$ suffice under full word support. History-restricted logging need not meet this bound. With continuous memory the space can be infinite-dimensional. The word argument here uses a countable daily alphabet. Continuous action randomization requires integration and conditional equality almost everywhere, or explicit discrete probe atoms.

Even without a structural inverse, the observable law can be estimated. Enumerate its countably many logged cylinder events $C_j$, $j\ge1$, and put $d(P,Q)=\sum_j 2^{-j}|P(C_j)-Q(C_j)|$. This is a metric on logged-law equivalence classes. For $n$ independent trajectories the empirical frequencies give $\mathbb E d(\hat P,P)\le1/(2\sqrt n)$ by the Bernoulli variance bound. Replacing one trajectory changes $d$ by at most $1/n$, so the probability of exceeding its expectation by $t$ is at most $e^{-2nt^2}$. In a well-specified measurable class, a fit within $a_n$ of the minimum empirical distance has true distance at most $2d(\hat P,P)+a_n$ by the triangle inequality. For a fixed observation horizon use only cylinders observable by that horizon. This rate measures prediction under the logging policy. Recovering an incidence bit requires separation in that metric or a calibrated intervention.

### How different physical models can give the same data

In unrestricted Assumption M, changing $H$ at $R=1$ affects only a failure with probability zero, under *every* bank and policy. Distinct admissible $H$ functions differing there alone yield identical trajectories even with labels fixed. Modifications beyond reachable support give further examples. For an empty item row, any allowed guess gives the same correct probability $1-s$. Co-occurring components can remain distinct. Independent retrieval draws can produce unequal stabilities, and separately named lessons can reach states with only one learned. A silent gate at recall 1 truly cancels, while a gate at constant $r<1$ rescales the baseline success if that baseline is free. A difference of latent-state conditional probabilities alone need not survive integration over the history-dependent posterior. Structural identifiability therefore depends on the parameter class and the observation experiment.

Even if lessons were allowed to acquire two components jointly, merging independently refreshed memories can change predictions. For two equal jointly learned exponential components with pre-review recall $0<r<1$ and unequal gains $a>b$, take the next-day decay factors after success and failure to be $x>y$. The normalized post-review mean at delay $d$ is $r^2(x^2)^d+2r(1-r)(xy)^d+(1-r)^2(y^2)^d$. Its three distinct bases have positive weights. A single homogeneous component has at most two bases. The finite-moment uniqueness argument below excludes equality across delays for calibrated scores.

An item can also identify a component through its *practice effect* even when the component is invisible in its immediate score. Keep $B$ unlearned throughout, and start $A$ learned with $S_A=e_A=1$ and both exponential update multipliers equal to one. On an item requiring either $\{B\}$ or $\{A,B\}$, the success probability is $g_q$ in both cases. A perfect singleton probe of $A$ the next day succeeds with probability $1/4$ in the first model and $1/2$ in the second, because the joint item reset the age of $A$. Accordingly the condition $R_B=0$ throughout the logged experiment does not itself make the two rows trajectory-equivalent.

### Which population lesson rates are identifiable

For a root $u$ repeatedly attempted until its first success on a fresh learner, let $X=\rho_u(\theta)$. The probability of $k$ successive failures is $\mathbb E[(1-X)^k]$. With arbitrarily long follow-up these identify the entire law of $X$. Indeed, agreement on polynomials implies agreement on continuous functions by uniform approximation on $[0,1]$, which determines a probability measure. The identifiable distribution is that of the effective rate. If $X=\rho_u\theta$ with an unknown and unnormalized population multiplier, its factorization is ambiguous. For instance one root with an empty problem bank has the same law after replacing $\rho_u$ by $c\rho_u$ and $\theta$ by $\theta/c$ whenever both models obey the probability bounds. If a known scale or prescribed support fixes $\theta$, this specific symmetry need not apply.

### Paired-delay identification theorem

Suppose learners begin unlearned, lesson successes are observed, the policy can leave idle slots, $f$ is positive and strictly decreasing at feasible finite ages, $S_0$ is fixed across learners, and $\theta$ affects the lesson probabilities multiplicatively through positive per-learner baseline rates $\rho_u(\theta)$. The latter may be correlated arbitrarily across $u$. Fix an order $u_1,\ldots,u_N$ in which all first lesson attempts succeed with positive probability. Such orders are precisely the topological orders. A missing parent forces failure, and in a topological order every finite-age gate factor is positive. An exploration policy assigning all permutations positive weight can find such an order by the first completed all-success trial. For independent trials, the chance of missing one through $m$ draws is $(1-\gamma)^m$ with $\gamma$ the positive unconditional probability of any successful ordering. This dimension-dependent discovery cost should be charged separately.

Use fresh disjoint cohorts to teach the indicated prefix once, with no problems. Fix any feasible timetable and an additional delay $d>0$. Compare the protocol inserting the delay just *before* lesson $j$ with the one inserting it just *after*. The target occurs after the modified lesson and at the same time in both schedules. Thus the time of lesson $j$ is later by $d$ in the before protocol, all other lesson times agree, and $j$ is older at the target in the after protocol. This includes delays before the first lesson and between the final prefix lesson and the target. Condition each cohort on success of all prefix lessons. With times fixed, the likelihood of this event given $\theta$ is

$$
\left[\prod_i\rho_{u_i}(\theta)\right]
\left[\prod_i\prod_{v\in G(u_i)} f\!\left(\frac{t_{u_i}-t_v}{S_0}\right)\right],
$$

where $t_{u_i}$ is the time of the lesson on $u_i$ and $t_v$ is the time of the named parent's lesson.

Only the second, type-independent factor changes between protocols. Thus the conditional population law agrees between the two success-selected cohorts. The first-attempt prefix avoids all retrieval updates and all failure-dependent stopping selection.

For an item $q$ following the full sequence the conditional response mean is

$$
g_q+\kappa_q\prod_{u\in K(q)} f\!\left(\frac{t-t_u}{S_0}\right),
\qquad \kappa_q=1-s_q-g_q>0 .
$$

The after-delay mean is strictly smaller exactly when $u_j\in K(q)$. For a lesson target $u_k$ following its prefix, the mean is $\mathbb E[\rho_{u_k}(\theta)\mid\text{prefix successes}]$ times the analogous gate product. Here the after-delay mean is strictly smaller exactly when $u_j\in G(u_k)$. The topological order rules out every later vertex as a gate. All positions together identify both relations, including transitively redundant direct gates and distinct components that every nonempty problem uses jointly. This argument permits lessons on different days. Strict decrease and nonnegativity of $f$ on $[0,\infty)$ already imply positivity at finite ages.

### Cohort sizes for paired delays

Let $L$ count protocol arms, $\eta>0$ be the minimum prefix-success probability, and $\Delta>0$ bound nonzero mean gaps from below. With $m$ independent entrants per arm, a binomial lower-tail bound gives at least $m\eta/2$ retained learners in every arm except with probability $L e^{-m\eta/8}$. Conditional on its retained count, an arm's binary observations are independent draws from the appropriate conditional law. Hoeffding's inequality and a union bound show that the probability of *any* edge error using threshold $\Delta/2$ is at most

$$
L e^{-m\eta/8}+2L e^{-m\eta\Delta^2/25}.
$$

Indeed, errors of at most $\Delta/5$ in all means suffice.

Unknown fixed gaps permit pointwise strong consistency with threshold $m^{-1/4}$ by the same summable tails. Rare prefixes and small discriminations preclude a uniform rate without lower bounds. Sharing delay locations takes $N+1$ schedules per item and $k$ per target lesson $u_k$, in addition to finding a feasible order.

### The complete homogeneous exponential model with one action per day

Assume a common initial stability $S_0>0$, finite common success and failure multipliers $a\ge1$ and $0<b\le1$, a homogeneous population, named observed lessons, an all-unlearned start, and a fixed scoring kernel. Every protocol below fits one action per day. Given support for the paired-delay and calibration protocols, **at least one item and no empty item rows are necessary and sufficient bank conditions** for identifying the entire parameter tuple in this subclass. An empty row hides its guess rate under every policy. Without items the retrieval multipliers never act. For sufficiency first recover $K,G$ by paired delays, then recover the numerical parameters as follows.

A blank cohort gives $g_q$. For a nonempty item $q$ of size $k$, use a fixed successful staggered teaching pass. Let $e_i$ be each required component's age at the first feasible terminal probe. Write $z=2^{-1/S_0}$ and $\kappa_q=1-s_q-g_q$. An additional $d$ days before that first probe gives

$$
p_d=g_q+\kappa_q z^{\sum_i e_i+kd},
\qquad
z=\left(\frac{p_1-g_q}{p_0-g_q}\right)^{1/k},
\qquad S_0=-\frac{\log 2}{\log z}.
$$

One item identifies $z$. For every row, $\kappa_q=(p_0-g_q)z^{-\sum_i e_i}$ gives its slip. The chance of first success on $u$ after its successful topological prefix is $\rho_u$ times its now known gate product. Division gives $\rho_u$.

Two more cohorts identify both retrieval multipliers. Fix any nonempty $q$. Use the same successful staggered teaching pass and wait until all $k$ recalls $r_i=z^{e_i}$ lie in $(0,1)$. Cohort 0 retrieves $q$ and retests it the next day. Cohort 1 waits one additional day before the first retrieval, then retests it the next day. Ignore the first score in both cohorts. The first-retrieval recalls in cohort 1 are $z r_i$. Write $x=z^{1/a}$, $y=z^{1/b}$ and $w=(x-y)/y\ge0$. Independent retrievals imply that the normalized second-score means $m_c=(p'_c-g_q)/\kappa_q$ satisfy

$$
m_c=y^k\prod_{i=1}^k(1+z^c r_iw),\qquad c\in\{0,1\}.
$$

The ratio $m_0/m_1=\prod_i (1+r_iw)/(1+zr_iw)$ strictly increases with $w$, since each factor has positive derivative $r_i(1-z)/(1+zr_iw)^2$. Thus the ratio determines $w$, including $w=0$ when the means agree. Recover

$$
y=\left(\frac{m_0}{\prod_i(1+r_iw)}\right)^{1/k},\quad
x=y(1+w),\quad
a=\frac{\log z}{\log x},\quad b=\frac{\log z}{\log y}.
$$

All denominators are positive or nonzero as required at each finite admissible parameter, and the ratio has positive derivative even at $w=0$. Empirical arm means followed by local inversion, projecting to the feasible range for sampling errors at a boundary, give pointwise $O_p(n^{-1/2})$ parameter error with a fixed positive fraction of $n$ independent entrants in each arm and positive prefix retention. The constants depend on the true parameters and arm probabilities. A joint problem suffices even when it is the only item in the bank.

An alternative calibration varies only the second lag. Its normalized retest mean at lag $d$ is $\prod_i[r_i x^d+(1-r_i)y^d]$. This is the $d$th moment of a positive measure on $x^j y^{k-j}$, $0\le j\le k$, with positive mass at the extreme bases $y^k,x^k$. The moments for $d=0,\ldots,2k+1$ determine the measure. The joint support of two candidates has at most $2k+2$ points, and the Vandermonde matrix on distinct points has full column rank. The zeroth moment equals one by definition. Taking $k$th roots of the extreme bases identifies $y,x$, including coincident bases. With common fresh teaching and equal initial retrieval recall $r$, the same first schedule gives normalized $k$th-root moments $M_t=rx^t+(1-r)y^t$. The two-lag inversion uses $x-y=\sqrt{(M_2-M_1^2)/(r(1-r))}$ and has $O_p(n^{-1/4})$ plug-in error at coalescence. Varying the first wait in the two-cohort design above retains the root-$n$ rate there.

For general FSRS parameters or an unspecified population mixture, the observable-space criterion still describes each fiber. It supplies no finite structural checklist for those cases.

## Q2. What a minimal breakdown preserves

Predictive compression, reward-preserving bisimulation, and zero decision loss define distinct objects. Controlled prediction and reward bisimulation each have a canonical history quotient after fixing their observables. The third admits incomparable optimal partitions even in a two-skill scheduler. Continuous near-optimal randomized decisions are possible. Requiring a minimum-size discrete partition can force discontinuity even among priors with the same two-point support.

The input-output causal-state construction is described by Barnett and Crutchfield. Reward- and transition-preserving state aggregation for finite MDPs is established by Givan, Dean and Greig. Ferns, Panangaden and Precup relate bisimulation distances to value differences. The deterministic skill-assignment result in Doignon assumes a finite knowledge space. Guigues and Duquenne give a canonical implication basis of a finite closure system. [Controlled causal states](https://arxiv.org/abs/1412.2690), [MDP bisimulation](https://cs.brown.edu/people/tdean/publications/archive/GivanetalAIJ-03.pdf), [Bisimulation metrics](https://arxiv.org/abs/1207.4114), [Skill assignments](https://link.springer.com/chapter/10.1007/978-1-4612-4308-3_8), [Canonical implications](https://www.numdam.org/article/MSH_1986__95__5_0.pdf).

### The controlled predictive state

Given any reachable history $h$, let $b_h$ be its posterior on learner type and physical state. Two histories have identical controlled predictions iff $(b_h-b_k)$ annihilates the observable span $V$ above (within the same model). Indeed, each test probability equals $b_h T_w\mathbf 1$. This description permits arbitrary adaptive future testing, since each finite controlled output word factors through its open-loop cylinder. The vector $(b_h T_w\mathbf 1)_w$ is a statistic of history, predicts every such word, and is a function of every statistic sufficient for all such predictions. This proves unique coarseness up to isomorphism on reachable histories. Under a positive-probability next output its updated coordinates are $b_h T_{ay}T_w\mathbf 1/(b_h T_{ay}\mathbf 1)$, so it has a recursive update. Physical state may be latent even for a singleton item (a slipped response hides whether stability increased) and may omit information. For the latter take two roots with a shared nonconstant $\rho$ multiplier. Compare A succeeding on its first attempt late today with A failing on an earlier day then succeeding today, keeping the first history idle that earlier day. Both histories end at the same physical state, but the extra failure downweights learners with high $\rho$, changing B's next lesson success. Reachability/observability of the augmented state alone does not make it the history statistic.

### Reward bisimulation

Fix the action interface and daily budget and take feasible action bundles as inputs. In the history MDP use $r(h,a)=\mathbb E[\text{one-period weighted recall}\mid h,a]$ with the same timing convention as the objective and $P_a(h,\cdot)$ the law of the next history. Start with one block if all actions are common, or partition by feasible action set. Repeatedly refine by each action's reward and transition masses on the preceding partition. The intersection of these partitions is the coarsest exact reward bisimulation in daily discrete finite alphabets, and the iteration terminates on finite reachable MDPs. In fact, reachable finite histories are countable. An intersection class is a decreasing intersection of preceding blocks, giving equality of its transition masses by continuity from above. Equality on arbitrary unions of classes follows from countable additivity. Any bisimulation refines each iterate by induction. Discounted value iteration, started at zero, remains constant on its classes and has a uniform limit.

A common maximizing action on each class induces an optimal policy. If outputs must also be reproduced, refine by the joint mass of observation and next block. This is a stronger specification than control alone. A quotient is generally a partition of histories or beliefs, not a skill deletion or merge within the family of named lessons. Equal incidence, values and memory do not merge independent acquisition events, named actions, or independent retrieval draws.

Reward bisimulation can be strictly coarser on a pair than observation equivalence with all values positive. Use two learned equal-valued skills, a sole joint problem, exponential daily recall factor $z=(\sqrt5-1)/2$ and gains $a=b=1$. At dawn with a full budget, reach $(z,z^4)$ by learning the two roots three days apart, finishing yesterday. Reach $(z^2,z^2)$ by joint retrieval two days ago. Their sums agree by $1+z^3=2z$. Under idle or ineffective lesson attempts the sum decays by $z$. Under a joint review it resets to 2 and then ages identically. All future expected rewards and transitions between sum classes therefore agree. Their next correct probabilities differ because their products $z^5$ and $z^4$ differ. Both histories have exactly the same learned flags and the same already-learned lesson signals. The reachable sector with both skills learned is closed, so equality there gives an equivalence even in the full model.

Conversely, states with swapped unequal recalls have equal observation predictions in this sector, whereas unequal skill values can make their immediate rewards different. A predictive quotient requires rewards as additional structure before it can support a reward-preservation theorem.

### Zero-loss partitions need not have a coarsest member

Interpret decision sufficiency of an aggregate as existence of an optimal history policy reading that aggregate. Specify a tie rule if a particular policy must be transferred. Consider two equal-valued unlearned roots with identical independent per-attempt success $p\in(0,1)$, exponential decay, logged outcomes, one affordable lesson per day, and unaffordable reviews. Attempts on learned skills have no effect. Each acquired skill contributes the same total discounted stream $C\beta^t>0$ starting at its success time $t$. Couple candidate policies by a common Bernoulli$(p)$ draw per day. A policy always teaching an unlearned skill obtains the first two successes of this stream at their earliest possible times, hence is optimal. A wasted attempt while a skill remains costs strictly in expectation.

Partition the history space into (i) histories whose B skill alone is learned, plus histories where neither is learned, and (ii) histories where A alone is learned. Assign fully learned histories to either block, say (i). Taking A in (i), B in (ii) is optimal. Another two-cell partition assigns neither to the A-alone block, acts B there, and acts A on B-alone. Assign fully learned histories to the B-alone block. Both partitions can be computed from the named recorded successes. Any common coarsening merges both one-learned cases with neither and thus has a single cell.

No open-loop policy is optimal. For any deterministic action sequence its first three lesson choices repeat some target. The repeated target may have succeeded and any attempt on the other target may have failed, with positive probability. Idling among the first three only makes waste possible earlier. Thus some positive-probability wasted attempt occurs while a skill remains. Randomizing open-loop sequences cannot eliminate that strictly positive expected loss. This includes a controller observing the clock. If availability explicitly displays mastery, that availability is an extra observation and has to be counted in the controller's information. These partitions implement optimal control. Bisimulation imposes stronger constraints. There is no partial order on arbitrary misspecified breakdown tuples specified by decision loss alone. The impossibility already holds for the natural order of history partitions.

### Population changes can force a jump in partition size

Fix the two-skill example. Let $d(p)>0$ be its minimum loss over open-loop policies. This minimum is attained because deterministic infinite action sequences are compact in the product of finite discrete action spaces and discounting gives uniform convergence of the finite-horizon payoffs. Randomization cannot increase the maximum.

For fixed $p_1\in(0,1)$ choose $0<\varepsilon<d(p_1)$. At a sufficiently low $p_0>0$ every policy is $\varepsilon$-sufficient. Indeed $V^*\le Cp_0/(1-\beta)$ by the success-time representation. Vary the population over $\mu_\lambda=(1-\lambda)\delta_{p_0}+\lambda\delta_{p_1}$. Both unrestricted optimal value and best open-loop value are Lipschitz in total variation. Any fixed policy has expected return linear in the initial type law, uniformly bounded by $R_{\max}/(1-\beta)$, and taking the supremum preserves the bound. For interior $\lambda$ near zero one cell suffices and for interior $\lambda$ near one at least two are needed. Thus any minimum-cardinality $\varepsilon$-sufficient discrete partition changes cardinality on a connected interval of priors, all of full support on the same compact two-point set. No such choice is continuous into a discrete set of partitions (or cardinalities). This argument does not rule out continuous near-optimal policies or an uncompressed model.

Even exact reward bisimulation can change discontinuously. Consider again the two histories that end when $A$ succeeds today, one containing an earlier failed attempt on $A$. At a point prior on a shared lesson success rate $p\in(0,1)$ their physical states and future kernels agree, hence they are bisimilar. Mix in any positive weight on a distinct rate $p'\in(0,1)$. Under the history with the extra failure, the likelihood receives the strictly decreasing factor $1-p$ as a function of the learner's rate. This strictly lowers the posterior mean rate relative to the other history. Teaching unlearned $B$ now has different success probabilities, and success and failure lead to different positive-valued next-dawn rewards. A reward-preserving partition must distinguish the histories. These mixtures converge to the point prior in total variation and both histories are feasible throughout. Here the type support changes at the limiting prior.

For finite $|A|\ge2$ add $\tau H(\pi(\cdot\mid h))$ each day to the reward and solve the discounted regularized control problem. Here $H$ is Shannon entropy. The Bellman operator $\tau\log\sum_a\exp[(r_a+\beta P_a V)/\tau]$ is a $\beta$-contraction by its sup-norm Lipschitz property, and the optimizing policy is the unique softmax of these action values. Since $0\le H\le\log |A|$, its unregularized loss is at most $\tau\log|A|/(1-\beta)$. Choose $\tau=\varepsilon(1-\beta)/\log |A|$. Under changes of prior in total variation with a fixed complete kernel, this policy is continuous at each history of positive limiting probability. Finite-horizon conditional probabilities and rewards vary continuously there by Bayes' rule. Branches of vanishing mass have bounded continuation value and vanish in the parent expectation. Uniform discounted tails give the infinite-horizon claim. This supplies a canonical approximate decision rule after choosing the counting measure on the named actions. It is sensitive to duplicated actions and returns no minimum-size skill graph. Metric thresholding by itself need not be transitive (three collinear points suffice).

### The deterministic gate order and item closure

In the no-forgetting, hard-gate, noiseless limit from an empty start with successful eligible lessons (or positive success when considering possibility), let $\le$ denote the transitive closure of prerequisites. The feasible learned sets are exactly the ideals of this poset. Induction on lessons gives necessity, and a topological ordering of any ideal realizes it. Thus $\operatorname{cl}_U(X)=\downarrow X$. The unique DAG transitive reduction is the Hasse diagram. A cover relation must be present since there is no intermediary and every comparable pair is linked by covers. For the canonical Guigues–Duquenne basis the pseudo-intents are exactly the singletons $\{u\}$ for nonminimal $u$. Each is nonclosed with all proper subsets closed. Any larger nonclosed $P$ contains some $u$ whose downward closure leaves $P$, so $\{u\}$ violates the pseudo-intent condition. Thus the canonical implications are $\{u\}\to(\downarrow u)\setminus\{u\}$ for nonminimal $u$. The canonical basis minimizes the number of implications, while other minimum-cardinality textual bases can exist (in a three-chain the conclusion of the largest singleton can be its immediate predecessor alone).

For items define $F(I)=\{q:K(q)\subseteq I\}$. On ideals $F$ preserves intersections and the minimum ideal solving every item in $X$ is $D(X)=\downarrow\bigcup_{q\in X}K(q)$. Thus the item-response family is a closure system with $\operatorname{cl}_{\mathcal Q}(X)=F(D(X))$. Rows $K(q)$ are visible in this static projection only through $\downarrow K(q)$. The set of maximal elements of that ideal is its unique minimal generator.

With two independent roots and rows $\{a\},\{b\},\{a,b\}$, response sets are $\varnothing,\{q_a\},\{q_b\},\{q_a,q_b,q_{ab}\}$. Union closure fails, so the hypothesis of a finite knowledge-space skill-assignment result is already absent.

There is an exact static analogue for *unrestricted independent skills and conjunctive items*. Let $C$ be the finite closed response family. A skill $u$ supplies $M_u$, the largest profile possible when $u$ is absent. Every response profile is the intersection of the $M_u$ for absent skills. Thus $\{M_u\}$ must generate $C$ under intersection. Each proper meet-irreducible in $C$ is indispensable, because when a finite intersection is that element one factor must equal it. Conversely every element is an intersection of the proper meet-irreducibles above it. Recursively express each reducible proper element as the intersection of two strictly larger ones, with the top equal to the empty intersection. Introduce one independent skill per proper meet-irreducible $M$ and assign it to $q$ iff $q\notin M$. This constructs $C$ exactly and proves uniqueness of the smallest such representation up to permutation. By complementing item sets the argument is the union-generation version for a disjunctive knowledge space. The item closure and this minimal static representation discard the timings, action handles, and values that govern scheduling. Two skills each required by one joint item yield only two static response profiles and a one-skill static representation, while the named two-lesson control interface still distinguishes the acquisitions.

For continuous clocks and general measurable action spaces, existence of regular conditional laws and the sigma-algebra of the quotient require separate hypotheses. The population continuity statements above use total variation in the initial type law and hold on common named action interfaces. A topology for unlabeled breakdowns or a normalization for changing the meaning of the available lessons cannot be inferred from an objective function.

## Q3. Testing a learner and designing the bank

The initial learned flag, the initial recall probability crossing a threshold, and the outcome of one future retrieval are three different targets. A test changes memory. Even perfect knowledge of current nuisance probabilities does not make a one-step information index asymptotically optimal. Once the target, available interventions and model class are fixed, both the sequential test and the bank-design problem admit exact characterizations.

Classical controlled sequential tests optimize information from repeated conditionally independent experiments. The Markovian controlled-sensing extension assumes **observable** finite-state Markov observations and positive transition kernels. Its asymptotic theorem does not automatically apply to hidden continuous stabilities or posterior mixtures. [Nitinawarat & Veeravalli, §§2–3](https://arxiv.org/pdf/1310.1844)

Dedhia, Kansal & Jha sample a starting node and then successive relation/entity neighbors. Their pipeline subsequently filters generated items. A high-probability coverage theorem needs the law of **accepted** paths or an explicit independence model for bank construction. [Dedhia et al., §3.1, figs. 2–3](https://arxiv.org/html/2507.13966v1)

### A posterior recursion for the optimal test

Complete the joint response/retrieval kernel, specify a time of diagnosis and fix two hypotheses or priors on them. For an initial target let the static bit be $H$, and let $b$ be the joint posterior of $(H,\theta,\ell,S,e)$ conditional on the actual history. An answer $y$ to action $a$ has predictive mass $p_b(y|a)$, and updates the joint law to $F(b,a,y)$, including the retrieval transition and passage of time. For a positive sampling cost $c_a$, false-positive penalty $L_{10}$ and false-negative penalty $L_{01}$, the Bayes value with $m$ steps left is

$$
\begin{aligned}
B_0(b)&=\min\{L_{01}b(H=1),L_{10}b(H=0)\},\\
B_{m+1}(b)&=\min\left\{B_0(b),\min_a\left[c_a+\sum_y p_b(y\mid a)B_m(F(b,a,y))\right]\right\}.
\end{aligned}
$$

Conditioning on the first choice proves the recursion. Its first minimizing action gives the test, including when and what to declare.

With a finite menu and costs bounded below, the decreasing limit equals the unrestricted optimal Bayes cost. Truncate any finite-risk rule at $m$ and use bounded terminal loss and finite expected sample count. An optimal minimizing rule has finite mean length by the cost lower bound and the usual stopped Bellman equality. Expected length under hypothesis $i$ solves $T_i=0$ at a stop, otherwise $T_i(b)=1+\sum_y p_i(y|b,a) T_i(F(b,a,y))$ on its reachable beliefs.

Fixed conditional errors and a chosen weighting of the two expected lengths can be handled directly. A terminal declaration has a vector of its two error probabilities and its two conditional expected costs. For action $a$, take a continuation vector per outcome and combine coordinate $i$ with $p_i(y|b,a)$, adding $c_a$ to the corresponding cost coordinates. Take the convex hull for ex-ante randomization. Select the cheapest feasible vector after intersecting with both error constraints. The finite-horizon recursion is exact by induction. For unrestricted time, the same first-step construction over almost-surely stopping policies defines the attainable region. A truncated finite-mean rule approximates its vector. Without a prior or a criterion for combining the two expected lengths, “optimal length” does not specify a scalar optimization.

### A minimax linear program for expected length

For finite actions and observations there is also a countable linear program for the exact optimal **minimax expected length** without any penalty tuning. At each finite history $h$, give the incoming policy weight $w_h$ to stop weights $s_{h0},s_{h1}$ and action weights $w_{ha}$, all nonnegative, with $w_\varnothing=1,\ s_{h0}+s_{h1}+\sum_a w_{ha}=w_h,\ w_{hay}=w_{ha}$ for each outcome $y$. Let $L_i(h)$ be the probability of that outcome string when its actions are forced, integrating the full hidden trajectory. Here $L_i(\varnothing)=1$. Minimize $t$ subject to

$$
\sum_h L_i(h)s_{h,1-i}\le\delta,\qquad
\sum_{h,a} L_i(h)w_{ha}\le t\quad(i=0,1).
$$

Multiplication by $L_i(h)$ recovers the actual history probability of choosing a branch. Conversely normalizing weights at each positive node gives the behavior policy. The nonnegative cost sum is precisely expected length, so finite $t$ ensures almost-sure termination in both worlds. If a feasible finite value exists, a minimizing sequence has a coordinatewise convergent subsequence in the countable product of unit intervals. Fatou's lemma preserves all bounds and local flow equalities pass to the limit. Thus the LP actually returns a test, and infinity characterizes infeasibility at finite mean. This is an operational answer for arbitrary completed hidden dynamics, possibly computationally expensive. The stationary bank example below also gives sharp closed-form asymptotics.

### A sharp floor for initial retrievability

Take one learned component, one perfect singleton, exponential recall, common stability $S$, and $G=H_{\mathrm{memory}}=1$. Consider two possible initial ages with recalls $r_0<\tau<r_1$. Waiting $t$ days until first probe gives a Bernoulli observation of mean $2^{-t/S}r_i$. The probe resets the age under either hypothesis and future conditional laws coincide. Every allowed test is thus a randomized postprocessing of a first probe at time zero. Delaying thins each potential success with probability $2^{-t/S}$. Under equal priors the infimal error is exactly $(1-r_1+r_0)/2$, attained by declaring the high-recall case on success. With complementary recalls this is also the minimax error. Replication on new learners answers a population question. Repeating this test on the same learner cannot diagnose their initial threshold to arbitrary accuracy. If the target is a fresh, unrealized retrieval bit conditional on known recall $r$, its conditional Bayes error before observing that draw is $\min(r,1-r)$.

### An item that a one-step information rule always overlooks

Test the permanent learned flag of $A$, use one problem each day, and give no lessons during the test. Set $S_A=S_B=1, f(x)=2^{-x}, G=H_{\mathrm{memory}}=1$. Under hypothesis 1 the initial recalls are $R_A=1/2,R_B=1/8$, and under hypothesis 0 only $A$ is unlearned. Two items have the same guess $1/4$. Item $q$ uses $A$ with discrimination $1-s-g=1/5$, and $w$ uses $A,B$ with discrimination $7/10$. Under 0 both have mean $1/4$ always. Under 1 the first gaps over guess are $1/10$ and $7/160$, respectively. If only $q$ has been used, its gap stays $1/10$ and $w$'s diminishes. Both directed Bernoulli KLs strictly increase with the positive gap at fixed null mean, so either greedy direction chooses $q$ forever. One use of $w$ refreshes $B$ whatever the answer. Daily repetitions subsequently give gap $7/40>1/10$.

Write $d_i(x)=D(\mathrm{Ber}(p_i)\|\mathrm{Ber}(p_{1-i}))$ with $p_0=1/4,p_1=1/4+x$. Write $\operatorname{kl}$ for Bernoulli relative entropy. For a common conditional error cap $0<\delta<1/2$, any rule has

$$
E_i\sum_{t\le T} D(p_i(\cdot|h_t,a_t)\|p_{1-i}(\cdot|h_t,a_t))\ \ge\ \operatorname{kl}(1-\delta,\delta).
$$

This follows from factorization of the stopped likelihood and data processing to the declaration. Each conditional term is at most $d_i(7/40)$, since yesterday is the most recent possible refresh. Always using $w$, discarding its first answer, and running the sequential likelihood-ratio test on the resulting i.i.d. responses gives both errors at most $\delta$ by likelihood-ratio crossing bounds. Wald's identity and bounded overshoots give $E_iT=(1+o(1))\log(1/\delta)/d_i(7/40)$. Thus this attains the sharp leading constant. Greedy has instead the strictly larger constant $1/d_i(1/10)$.

With only a single set $K=\{A\}$, fixed guess, and discrimination $\eta\downarrow0$, the same two bounds give length of order $\eta^{-2}\log(1/\delta)$. Set count alone cannot predict length. Exact duplicate actions with identical joint kernels have no effect on it. [Stopped change of measure, Kaufmann, Cappé & Garivier, Lemma 1](https://arxiv.org/abs/1407.4443)

### Exact bank size in a dynamic chain/poset experiment

Suppose the possible initial learned profiles are all ideals of a known finite prerequisite poset. During individual diagnosis no lessons are allowed, all item noise rates are calibrated, every component has a fixed known positive stability and $G=H_{\mathrm{memory}}=1$. Sample one item per day. For a component $u$ write $D_u=\{v:v\le u\}$. A family of items supports arbitrarily reliable individual tests for **every** learned flag if and only if for every $u$ it contains a witness $q$ with

$$
u\in K(q)\subseteq D_u.
$$

For necessity compare $D_u$ with $D_u\setminus\{u\}$, initializing common clocks identically. Any row containing $u$ but no witness also contains a component outside $D_u$, so its response is a guess in both worlds. Every other response is identical in law. Clocks of common learned components are deterministically reset whenever used. Coupling by the same observations gives indistinguishable transcripts for every item policy.

For sufficiency, repeatedly present a witness for $u$. If $u$ is absent its mean is $g_q$. If $u$ is present all row members are learned, and after one warm-up all their ages are one. The repeated mean exceeds $g_q$ by $h_q=(1-s_q-g_q)\prod_{v\in K(q)}f(1/S_v)>0$. Independent responses about that conditional constant mean let a midpoint test attain each conditional error $\le e^{-m h_q^2/2}$ after $m$ repetitions.

Each witness has the unique greatest component $u$, so distinct targets require distinct items. Exactly $|U|$ types suffice if each witness exists in the catalog, and otherwise no subbank works. On a chain the largest stage of each chosen row must cover every stage once. On the unrestricted Boolean profile space one needs singletons. This proves a chain statement under explicit experimental assumptions. It counts total available witnesses, so a topic can share witnesses with other topics. It identifies the *individual profile*. Unknown item and gate parameters require a separate experiment.

If the Q1 calibration design (blank starts, observed labeled lessons, reachability and controlled delays, as specified there) identifies every catalog row's incidence and the gates for the structural parameter class under consideration, combining its experiment with this diagnosis design gives the same minimum $|U|$ for the **two** obligations in their intersection, with the Q1 calibration of item parameters where assumed. Conditional on Q1's experiment, a composite can be calibrated even if no sampled row is a singleton. In the unrestricted parameter family no finite bank guarantees identification of unknown arbitrary memory functions on unvisited inputs, and the initial-recall test above can fail even with a perfect singleton. Without choosing a profile class, an observable parameter target, a catalog and a test target there is no universal count per topic.

### Passing a topic can require fewer items than diagnosing its stages

In the same fixed-stability experiment, consider only the binary question whether all components of a nonempty topic $U$ are learned. Assume the possible profiles are exactly the ideals on $U$ and all selected rows lie in $U$. Arbitrarily reliable tests exist exactly when the union of the selected rows contains every maximal element of $U$. If a maximal element $v$ is missed, the full ideal and $U\setminus\{v\}$ induce identical observations and updates on every selected row. Conversely, every proper ideal misses some maximal element. For each selected item use one warm-up followed immediately by a block of daily repetitions. Under full mastery each block mean exceeds the calibrated guess by the positive $h_q$ above. Under a proper ideal at least one tested row has constant mean $g_q$. Accept full mastery only when every block's empirical mean exceeds its midpoint. Hoeffding's bound and a union bound make both errors arbitrarily small. The minimum bank size is the set-cover number for the maximal elements using the available rows. **One item using the final stage suffices on a chain**, even if the item omits earlier stages. Identifying *which stage* is missing requires the separate witnesses proved above.

### Which path generators supply enough witnesses

Specify initial-vertex and transition probabilities, a length law and any filtering. Suppose the $m$ accepted path types are i.i.d. For the poset experiment define
$p_u=\Pr\{u\in K(P)\subseteq D_u\}$, computed by summing probabilities of supported paths (group repeated edge labels by their component identity). On a chain these are the masses of the largest stage. For unrestricted profiles they are the singleton-set masses. The witness events are disjoint. Coverage is possible with probability tending to one exactly when each $p_u>0$. Its exact probability after $m$ draws is

$$
\sum_{J\subseteq U}(-1)^{|J|}\Big(1-\sum_{u\in J}p_u\Big)^m.
$$

In particular the failure probability lies between $(1-p_{\min})^m$ and $\sum_u(1-p_u)^m$. The exact formula yields the smallest $m$ for target confidence, and $m\ge\log(|U|/\alpha)/p_{\min}$ suffices. Writing $n=|U|$, uniform witness probabilities $1/n$ exhibit the coupon-collector logarithm. For $Z$ missing types, $E Z=n(1-1/n)^m$ and $\operatorname{Var}(Z)\le E Z$ by pairwise nonpositive covariances, hence $\Pr(Z>0)\ge EZ/(1+EZ)$. Positive mass on each needed path, not graph reachability alone, controls sample size. Distinct starting-vertex laws on the same graph and length law can give a necessary witness mass zero or positive.

For any *other* structural/diagnostic criterion that is monotone under adding available action types, let $C$ be the finite accepted-type support (including item channels/costs where relevant) and let $B_j$ be its maximal failing subcatalogs. The generated bank fails exactly when its sample lies entirely in some $B_j$. Its failure probability is the inclusion-exclusion union of these events, whose intersection indexed by nonempty $J$ has probability $\nu(\cap_{j\in J}B_j)^m$. The full support passes iff success probability tends to one, assuming its types all have positive mass. If full support fails, failure is certain. A positive structural criterion should be instantiated here, e.g. row-wise identification under the Q1 experiment plus the profile witness condition above. Full-parameter Q1, static individual distinguishability, and calibration of the rows that happen to be sampled are different questions. In particular, adding item-specific unknown parameters need not define a monotone property unless the experiment calibrates new rows. A bank design that may share instruments or use several actions for a single trace is covered by this formula when fitted to fixed target parameters and a fixed catalog.

The unrestricted model specifies neither a target recall threshold nor a joint transition/observation kernel, prior over the hypotheses, time criterion or identifying action support. There is no numerical optimal test or bank size determined by its item row count. A theorem for a finite observable Markov chain cannot supply missing assumptions for this latent experiment.

For **full structural identification in the homogeneous exponential subclass**, the daily calibration theorem in Q1 gives a different, exact path criterion. With full protocol support, a nonempty sample of accepted problems identifies all sampled rows and all shared parameters exactly when every row is nonempty. If an i.i.d. accepted path has probability $p$ of an empty edge set, a bank of $m\ge1$ passes with probability $(1-p)^m$. Every nonempty bank succeeds when the generator always emits at least one edge, even without an identity row. When $p>0$ the probability can decrease as items are added because each new item brings its own unknown guess parameter. Individual diagnosis on those same paths still requires a witness for each component.

## Q4. Buying proposals and learner evidence

Marginal proposer error rates and positive within-pair correlation permit opposite conclusions about the value of repetition. The full learner class permits strictly positive decision loss with unlimited data and, even with blank starts and identifiable item incidence, unbounded minimax cost. For a specified menu of independent calibrated gate experiments the sharp first-order price is the reciprocal of the largest directed information per unit cost. The posterior stopping recursion gives the finite-risk allocation.

Yang et al. report a predominance of positive relationship predictions in their assessment and discuss a bias toward affirming relationships. Counts of positives and negatives depend on prevalence and do not imply a universal inequality between the two *conditional* error rates. Neither a persistent per-pair noise distribution nor costs for mastery learners are estimated there. [Yang et al., Appendix F](https://arxiv.org/html/2402.14293v1#A6)

The change-of-measure bound for adaptively selected independent samples is the testing inequality used below. Optimal controlled sensing with costs under regularity assumptions also has a primary treatment. [Kaufmann, Cappé & Garivier, Lemma 1](https://arxiv.org/abs/1407.4443) [Nitinawarat & Veeravalli](https://arxiv.org/pdf/1310.1844)

### What infinite repetition learns

Given truth $i\in\{0,1\}$, draw a pair-specific response propensity $Z\sim F_i$. Repeated proposer answers are i.i.d. Bernoulli$(Z)$ conditional on it. Its means are $a$ and $1-b$. Infinite repetitions recover $Z$ almost surely. Conversely, all proposals can be generated from $Z$. For equal prior odds the limiting Bayes error is exactly $(1-\operatorname{TV}(F_0,F_1))/2$, and their total available directed information is at most $J_i=D(F_i\|F_{1-i})$, even with data-dependent query counts when the learner and proposer channels are conditionally independent given truth. More precisely, revealing $Z$ for free bounds the proposer contribution in the joint stopped information budget.

For example, take $(a,b)=(.30,.20)$. Uniform laws on $\{.25,.35\}$ and $\{.75,.85\}$ have positive within-pair correlation and zero limiting error. On the common support $\{.1,.9\}$ let the high-point probabilities instead be $.25,.875$. The same two marginal error rates and positive correlation now give limiting error $3/16$ and finite $J_i$. With disjoint separated supports, a midpoint threshold and Hoeffding's bound attain error $\delta$ with $O(\log(1/\delta))$ proposals alone. Learners need not be purchased in that example. The actual cross-pair joint law, where pertinent, replaces the product of such channels.

### An irreducible scheduler loss

Use two already-learned components $A,B$ with equal initial ages and stabilities $e=S=1$, exponential forgetting, fixed stability, no gates, a budget of one action per day, and lessons with no effect on a learned flag. The only problems $q_1,q_2$ each use one component. In world 0 they use $A,B$ respectively, in world 1 they use $B,A$. Match item observation parameters across worlds. Exchanging the latent clocks couples every answer and next-state transition under every common history-dependent learner policy. The logged learner transcript is independent of the world even with unlimited exploration. The objective values attach to the **fixed named** components, $v_A=1,v_B=0$. They do not follow the clock permutation. Daily review of $A$ maximizes every future dawn's recall of $A$. An incorrect first choice costs at least $\gamma=\beta/4$ in value. The next dawn has recall $1/4$ instead of $1/2$. The other future dawns cannot compensate.

Strictly positive small $v_B$ works by a bounded reward perturbation, reducing the gap by at most $v_B/(1-\beta)$. If the two worlds' joint proposer propensities have overlap $\omega=1-\mathrm{TV}(F_0,F_1)>0$, even observing all propensities for free leaves average first-choice error at least $\omega/2$. The minimax expected scheduler loss is at least $\gamma\omega/2$. Independent overlapping two-point propensities on the finitely many differing incidences realize such an oracle. Choosing a Bayes orientation from those propensities and committing to it gives expected loss at most $\omega/[2(1-\beta)]$ under equal priors. Thus the equal-prior loss floor is of order overlap at fixed $\beta$. All finite-cost procedures inherit the lower bound. If reward observations or asymmetric blank-start calibration are admissible, the coupling must be reconsidered.

### Unbounded cost even from blank starts, with a matching instance rate

Use the same two orientations, now start all learners blank. Each first labeled lesson succeeds with certainty, subsequent lessons on that label have no effect. Set the common guesses to $1/2$ and discriminations to $\eta\in(0,1/4]$. The controlled clocks are deterministic given actions and orientation. Lessons give identical observations. Any item answer in the two worlds has means in $[1/2,1/2+\eta]$, hence per-day KL at most $C\eta^2$ with $C=16/3$ by $D(p\|q)\le (p-q)^2/[q(1-q)]$. In deployment, teaching $A$ first and always reviewing it attains maximal recall at every dawn. Choosing another first action loses at least $\beta/2$. Choosing the wrong second action after that lesson loses at least $\beta^2/4$.

For any learned output policy, simulate its first two choices along that deterministic lesson branch (including its private randomness). Declare the orientation indicated by its review after teaching $A$. Impute either orientation if it chose anything else. An incorrect declaration entails initial action loss at least $\gamma'=\beta^2/4$ in the corresponding randomized roll-out. Consequently its error probabilities are at most $\delta=\epsilon/\gamma'$ if expected scheduler loss is at most $\epsilon$ in each world. Revealing the persistent oracle first and summing the subsequent KL gives

$$
c_L E_i T\ \ge\ c_L[\operatorname{kl}(1-\delta,\delta)-J_i]_+/(C\eta^2),
$$

where $J_i$ is the two-world KL of the complete vector of propensities. No number of proposals can defeat the bound. For an upper bound, recruit independent blank learners, teach $A$ and pose $q_1$ next day. The two means differ by $\eta/2$. A midpoint test with $m\ge8\eta^{-2}\log(1/\delta')$ learners has conditional errors $\le\delta'$. Each is two paid days. Return the chosen orientation and use its optimal policy. Because total loss is at most $1/(1-\beta)$, taking $\delta'=\epsilon(1-\beta)$ suffices. Thus for bounded fixed $J_i$, fixed $\beta$ and small $\epsilon$ the matching cost is $\Theta(c_L\eta^{-2}\log(1/\epsilon))$, uniformly for $0<\eta\le1/4$. Letting $\eta\downarrow0$ proves infinite minimax cost even over these identifiable blank-start models. The information bound concerns expected loss over training and deployment. A probability-of-exceedance requirement needs its own confidence level.

### Sharp gate-only allocation with purchased fresh experiments

Fix one contested gate and two hypotheses $i=0,1$. Each independent new-learner protocol $k$ has known finite outcome law $P_i^k$, positive cost $c_k=d_k c_L+x_k c_X$ (days and exploratory lessons), and common support. Include all preparation days and observations in its specified law. The finite menu contains a separating protocol. A directly observed gate lesson on unlearned $B$, with other gate factors absorbed in known $0<\rho<1$, gives means $\rho$ without the contested gate and $\rho r$ with it, if $A$'s recall is prepared at $0<r<1$. Fresh-at-one passive lessons give zero information. Passive natural variation can have positive information if such contexts occur and are logged. Let $d_i^k=D(P_i^k\|P_{1-i}^k)$, $I_i^*=\max_k d_i^k/c_k$. Suppose all repeated proposer evidence about truth has finite $J_i$ as above. Under error constraints $\Pr_i(\hat i\ne i)\le\delta<1/2$, for each truth simultaneously,

$$
\inf E_i [\mathrm{cost}]\ \ge\ [\operatorname{kl}(1-\delta,\delta)-J_i]_+/I_i^*,\qquad
E_i [\mathrm{cost\ of\ attainable\ rule}]=(1+o(1))\log(1/\delta)/I_i^*.
$$

For the lower bound, reveal the latent oracle free, simulate the algorithm's queries, and sum per-protocol conditional divergences. The result is $J_i+\sum_k E_i N_k d_i^k$. Data processing to its declaration proves the claim.

For achievability, run $\lceil\sqrt{\log(1/\delta)}\rceil$ instances of a separating protocol, estimate the more likely truth, and select the maximizing information/cost mode for it. Run a fresh two-boundary likelihood-ratio test with boundaries $\pm\log(1/\delta)$ on this mode.

Conditional on pilot selection it has both errors at most $\delta$. Pilot error vanishes by the law of large numbers. On each fixed selected mode, Wald's identity and bounded log-likelihood overshoots give expected cost $(1+o(1))c_k\log(1/\delta)/d_i^k$. Each selected mode distinguishes both hypotheses by common finite support, so the vanishing chance of choosing the other truth's best mode has lower-order expected cost. The pilot itself costs $o(\log(1/\delta))$.

### When exploratory lessons pay for themselves

If there is one passive protocol with rate $d_i^D/c_D$ and one exploratory mode with rate $d_i^X/(d_X c_L+c_X)$, the asymptotically selected mode is exploratory exactly when its rate is larger, passive when smaller, and either or a mixture at equality. For $d_i^D>0$ the crossover price is $c_D d_i^X/d_i^D-d_X c_L$. With unique winning exploratory mode the corresponding leading count is $\log(1/\delta)/d_i^X$. With a strictly better passive mode an optimal first-order rule needs at most lower-order exploration. When passive information is zero and costs are finite the exploratory count stays logarithmic even as its unit price increases. This rate is for per-protocol purchases with unlimited fresh opportunities. An exogenous arrival rate, a hard cap or free passive data gives a different experiment.

For fixed nonvanishing Bayes penalties use the Q3 posterior recursion with actions propose, run passive protocol, or run exploratory protocol, now keeping the joint posterior over truth and latent propensities. Its stop cost for a reported breakdown $m'$ is $\lambda\sum_i b_i[V_i^*-V_i(\pi_{m'})]$, minimized over allowable reports. For a specified prior and penalty $\lambda$, it yields the exact finite-price Bayes allocation for the specified costs and loss. With two available terminal policies, zero correct-model loss and fixed wrong-model losses $\Delta_i>0$, expected loss $\le\epsilon$ in each world is exactly the conditional error constraint $\delta_i=\epsilon/\Delta_i$. The asymptotic formula becomes $\log(1/\epsilon)/I_i^*$ for fixed gaps.

If a single permitted policy is optimal in both worlds the requisite acquisition cost is zero. Outside that two-decision experiment the lower-bound argument must separate decision-good reports, since identifying an edge need not improve the scheduler.

### A gate that changes the optimal first lesson

The two-policy gate experiment has concrete scheduler instances. Start $A,B$ blank with $(v_A,v_B)=(1,3)$, $\rho_A=1,\rho_B=.8$, $\beta=1/20$, fixed stability one, exponential recall, and one action per day. Only the gate $A\in G(B)$ varies. Without it the expected next-dawn rewards for the first lessons $A,B$ are $.5,1.2$, respectively. With it they are $.5,0$. Problem/idle actions on a blank learner yield zero. The contribution of dawns $2,\ldots$ to any value belongs to $[0,4\beta^2/(1-\beta)]$, so a wrong first lesson incurs a uniform value gap of at least $\gamma_g=.5\beta-4\beta^2/(1-\beta)>0$. In each world all optimal policies have the indicated first action. Thus even for arbitrary output policies, the first choice supplies a two-world testing reduction with $\delta\le\epsilon/\gamma_g$. Identifying the world with error $O(\epsilon)$ gives the matching upper bound. An independent two-day gate protocol teaches $A$, then tries $B$ with $r=.5$. The respective means are $.8,.4$. The sharp positive-information, common-support allocation theorem applies when the purchased protocol menu consists of these specified channels.

### The price of testing a completely unlearned prerequisite

If fresh trials teach $B$ with $A$ unlearned, the outcome probability is zero with the gate and $\rho$ without it. For this single learner channel, buy trials until success or $m=\lceil\log(1/\delta)/[-\log(1-\rho)]\rceil$ failures. Declare the gate exactly in the latter case. The gate-world count is $m$, the no-gate expected count $(1-(1-\rho)^m)/\rho$, and both errors meet the bound. Per-trial gate-to-no-gate KL is $-\log(1-\rho)$, giving a matching first-order lower bound under the gate. Without a gate an error-controlled test must observe a success with probability at least $1-2\delta$. Declaring absence without a success has probability at most its probability on the all-fail gate branch, bounded by $\delta$. Wald's identity then gives $E_{\rm no\,gate}T\ge(1-2\delta)/\rho$. Thus the leading cost in this world is constant. Both lower bounds persist to first order with a free latent proposer oracle whose two laws have bounded likelihood ratios. The gate-world information budget gains only $J_i=O(1)$, and the all-fail declaration bound increases at most by the fixed likelihood-ratio ceiling.

A price per exploratory trial multiplies both counts. This asymmetry matters when a genuine zero-recall intervention is available.

### Fixed-confidence decision loss

For any two worlds let $A_i(\epsilon)=\{m:V_i^*-V_i(\pi_m)\le\epsilon\}$. If these good-report sets are disjoint and each world must return a good report with probability at least $1-\alpha$, with $0<\alpha<1/2$, using membership in $A_i$ as the testing event gives the lower bound $\operatorname{kl}(1-\alpha,\alpha)$ on stopped transcript KL, regardless of the claimed number of edge errors. For overlapping good-report sets those two worlds alone need no data if a common report is known. Conversely a procedure that identifies one of two known worlds with error $\alpha$ and deploys its optimal policy meets the fixed-confidence goal for every $\epsilon\ge0$. In the blank-start example an arbitrary (possibly randomized) output policy has disjoint good-report sets for $\epsilon<\beta^2/8$, since the probabilities of choosing the two mutually exclusive correct initial two-action sequences sum to at most one. Thus fixed-confidence bounds scale with $\log(1/\alpha)$ for these separated worlds, while expected-loss bounds scale with $\log(1/\epsilon)$.

The displayed finite-price comparison charges an attempt involving a *suspected* gate in either world. If the unobserved accounting cost depends on the true gate, write it as $c_{ik}$ and compare $d_i^k/c_{ik}$ in world $i$ in the first-order theorem. If an invoice is observable and reveals the gate, include the invoice in $P_i^k$. Its information may change the optimum, including the common-support assumption.

For the unrestricted cost question, specifying just $a,b,c_P,c_L,c_X$ leaves the latent overlap, learner calibration experiments, action costs in time, deployment value gaps and terminal decision criterion unresolved. The calibrated gate experiment shows which of those quantities determine the optimal allocation.

## Q5. Updating a breakdown as evidence arrives

Even an identified item with three named components admits a strict, incorrect local likelihood optimum. Order independence can be guaranteed for certified refinements of an explicit target. One new topic can change exactly as many as $\lfloor v^2/4\rfloor$ covers among $v$ old topics while preserving every old reachability relation.

The finite quasi-order/ideal-family correspondence gives the deterministic gate target below. Coarsest stable refinement for a finite observed MDP gives a different canonical target when the observations include the Markov state and the rewards and transitions are available. [Doignon and Falmagne, §§2–3](https://arxiv.org/abs/1511.06757), [Dean and Givan, 1997](https://cdn.aaai.org/AAAI/1997/AAAI97-017.pdf).

### Local population likelihood can terminate at the wrong incidence row

Fix the component inventory, gate-free deterministic lessons, a homogeneous population, exponential forgetting, $S_0=10$, and an item with known $s=g=0.1$. Teach three named components $A,B,C$ once, respectively 10, 20, and 31 days before the sole terminal probe. These known recalls are $2^{-1},2^{-2},2^{-3.1}$. A candidate row $D$ predicts $p_D=0.1+0.8\,2^{-\sum_{u\in D} e_u/10}$. The true row $AB$ has $p_*=0.2$. The eight day sums $0,10,20,30,31,41,51,61$ are distinct, so the response law identifies the entire row. Fixing the remaining parameters makes this a subproblem in which a practitioner is placing one item in an already calibrated graph.

Toggle one membership bit whenever the exact expected log loss decreases. With $L(p)=-0.2\log p-0.8\log(1-p)$, the values are

| $D$ | empty | $A$ | $B$ | $C$ | $AB$ | $AC$ | $BC$ | $ABC$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $L(p_D)$ | 1.863140 | .693147 | .526135 | .500545 | .500402 | .510809 | .523881 | .533177 |

From the empty row, $\varnothing\to A\to AB$ terminates at truth. The move $\varnothing\to C$ terminates at $C$ since all three neighbors have strictly higher loss. Even steepest descent selects $C$ on its first step. For a direct check, $p_C<p_*$, and adding $A$ or $B$ to $C$ decreases the prediction further. Also $p_C\in(.19,.20)$ gives $L(p_C)<.2\log(1/.19)+.8\log(1/.80)<.52<L(.9)$. Every strict path terminates on this finite graph. Consistency of each loss comparison makes both paths persist with probability tending to one because all their inequalities are strict. No ambiguity about latent aliases, finite-sample fluctuations or nuisance fitting is needed. A theorem covering *all* choices of update rule would be false in the opposite direction too, since certified refinements can succeed.

### A confluent rule for a finite identifiable candidate class

Fix a finite catalogue of possible actions and a finite class $\mathcal H$ of complete, comparably labelled candidates containing the truth. For each inequivalent pair select an admissible experiment and a binary trajectory event whose probabilities differ. Use policy equivalence for the chosen design family. The collection $J$ of tests is finite. Existence follows whenever some finite trajectory law separates each pair. Write $b_j(h)$ for the probability of its event under $h$. Keep the version space of all candidates consistent with measured coordinates. Adding a problem introduces its predeclared experimental coordinates. A split, merge or edge edit becomes certified when forced by every remaining candidate (choose fixed representatives within a law-equivalence class if physical presentation is desired). At each effective step query any coordinate still separating members, and intersect with $\{h:b_j(h)=b_j(h_*)\}$. Truth survives, at least one candidate is excluded, and a stopped space consists exactly of candidates equivalent to truth. Consequently every maximal sequence yields the same law class in at most $|\mathcal H|-1$ effective steps. Forced statements persist under intersection. The global check is whether *any* candidate still fits all acquired evidence. Testing a one-edit likelihood difference cannot implement that check in general.

If $m$ independent learners are available per experiment, let $\eta$ be the smallest positive difference between coordinate values in this finite table. Keep models with $|b_j(h)-\hat b_j|\le\eta/2$. Whenever every estimation error is $<\eta/2$, every tested distinction agrees with the exact algorithm. Hoeffding and a union bound give failure at most $2|J|\exp(-m\eta^2/2)$ for every ordering, including orderings chosen after looking at the data. One can dispense with a known $\eta$ for pointwise consistency by using threshold $t_m\downarrow0$ with $m t_m^2\to\infty$. A nonidentifying design yields its observable class. Realizing that class as a unique minimal component graph requires a separate Q2 result. Latent splits that introduce entirely new interventions need a common action interface. Finite termination presupposes a finite candidate catalogue or an additional stopping certificate.

### When item and gate edits commute

For a direct dynamic specialization, assume the Q6 calibration profiles below can be reached and the true $1-s_q-g_q$ is positive. For each item record the all-fresh probability minus the probability with $u$ alone set to $r<1$. This contrast is positive exactly for $u\in K(q)$. An analogous lesson test works in a homogeneous population when matched preparations keep the target $v$ unlearned, all other possible parents at the same positive recalls, and vary only $u$ from $1$ to $r$. Its contrast is zero for a nongate and equals $\rho_v(1-r)\prod_{w\in G(v)\setminus\{u\}}R_w>0$ for a direct gate. Require these preparations only for the pairs being decided and verify their feasibility. Admit every problem in a finite declared catalogue, fit each bit to its tested value, and group equal verified columns only when the requested output is the incidence quotient.

One bit change decreases Hamming distance to the true table by exactly one, so all maximal orders terminate at the same labelled table.

If enforcing acyclicity during gate edits, start from any acyclic candidate, enable every false-edge correction and delay a true-edge addition while it creates a cycle. Any such cycle contains a remaining false edge since the true graph is acyclic. Thus the delay creates no terminal error. For $J$ contrasts measured by two Bernoulli arms with $m$ independent learners per arm and positive contrasts $\ge d$, threshold at $d/2$. Simultaneous arm errors $<d/4$ suffice, giving failure at most $4J\exp(-m d^2/8)$. This confluence covers actual stochastic multiplicative gates even when they are transitively redundant for the reachability order. The assumptions fix the primitive catalogue and ensure separating interventions. Discovery of new latent primitives still needs a larger comparison class.

### Deterministic refinement from feasible learned sets

Suppose each reachable learned set is an ideal of a finite prerequisite order (or preorder on item names), every such ideal is feasible, and exact membership or an exhaustive table of feasible states is available. Start with every ordered pair provisionally possible. For an observed feasible state $S$, intersect the current relation with $R_S=\{(a,b): b\in S\Rightarrow a\in S\}$. Each relation and each intersection is a preorder. Display components by merging names related in both directions, split an existing block when a new state separates its names, and display a cover precisely when the two distinct ordered blocks have no intermediate block. Adding a problem means adding an observable named coordinate and obtaining its relevant feasibility tests in the enlarged table. Covers are recomputed from the relation, so both kinds of edge edit have a precise trigger. Starting from any partition, first group by equal complete observed membership signatures when canonicalizing. This also merges duplicate names.

All maximal sequences of informative intersections give the true preorder if the oracle can check remaining candidate pairs against *all* feasible states. Indeed, on the complete table $a\preceq b$ iff every feasible state containing $b$ contains $a$. When $a\npreceq b$, the principal ideal $\downarrow b$ is a witness. Thus at most $v(v-1)$ informative states suffice for $v$ names (finding them can cost many more membership queries).

With independent perfectly observed random feasible states, assume each false pair has witness probability at least $w>0$. The probability that any false pair survives $m$ states is at most $v(v-1)(1-w)^m$. No genuine pair can be contradicted. The same argument applies to slips only with calibrated tests of the witness contrasts, e.g. using the finite-class margin bound above.

For a general finite closure system exact membership also determines the full closure table by $\operatorname{cl}(X)=\bigcap\{S:\ S\text{ feasible},\ X\subseteq S\}$. Adjoining each feasible $S$ intersects the entries for its subsets, an order-independent finite procedure, potentially exponential. The full table determines the canonical pseudo-intent basis. Binary comparisons alone can miss a multi-premise implication. [Guigues and Duquenne, 1986](https://www.numdam.org/item/MSH_1986__95__5_0/).

### Sharp locality depends on the object

For the incidence quotient of a *fixed primitive inventory*, group old primitives with identical columns in the existing problem/component matrix. If an old block $B$ has size $b$, appending $k$ problem rows splits it into at most $\min(b,2^k)$ blocks. Every resulting block is indexed by its new $k$-bit suffix. Assign distinct suffixes up to the bound separately in each old block to attain all bounds at once. In particular one row can split every old nonsingleton block. The statement quantifies equality of incidence signatures. Independent relearning, separate lesson actions and distinct gate or memory roles can distinguish primitives even when the signatures coincide.

For the cover representation of a poset on $v$ old vertices, suppose adding one vertex $z$ preserves its induced old order. Every old ideal is the trace of an enlarged ideal, since taking its downward closure in the extension introduces no additional old element. Precisely the old covers $(a,b)$ with $a<z<b$ cease to be covers. An old noncover retains its old intermediate witness. In particular at most $|D||U|\le\lfloor v^2/4\rfloor$ old covers are affected, where $D=\{a:a<z\}$ and $U=\{b:z<b\}$ are disjoint. The bound is attained by two balanced antichains with every lower element below every upper element and $z$ between both layers. All old reachabilities persist. In the stochastic product-gate model a direct gate contributes an additional recall factor even along a transitive path. Replacing that gate by a cover representation generally changes a lesson law.

For the *literal* gates of a fixed stochastic truth, recording a new item makes zero changes to existing gate parameters. Inferred gates can change throughout the old DAG under a richer policy. For example, if the old policy leaves all blank learners untaught, an empty DAG and the DAG containing every forward gate on $v$ ordered labels give identical logs. If calibration accompanying a new topic admits paired delays, it separates the two and can correct $v(v-1)/2$ old gate decisions. This example changes the available interventions as well as the bank. Exact old reachability, old logged trajectories, and a fully known physical graph carry different locality guarantees.

A unique canonical component graph would require assumptions stronger than zero decision loss, together with a common intervention interface. Persistent test errors or unavailable separating experiments can prevent consistent edits.

A bound on old columns or poset covers controls neither the number of changes in a continuously refitted learner model nor the cost of gathering witness data.

## Q6. Predicting the requirements of an unseen item

Population trajectory likelihood identifies a decoder on the support of an identifying experimental design. Without a content-to-item law, even perfect labels for every training item leave the minimax error on a genuinely unseen item at the error of uniform guessing. Under a shared finite class of content rules the number of training contents and the number of independent learners per content enter the guarantee separately.

Conditional nonlinear independent component analysis assumes a conditionally factorized latent prior given an auxiliary observation. The contrastive inversion result assumes a generative map and a specified law of positive pairs. Neither property is implied by conjunctive response probabilities. The off-training-set lower bound below is the direct random-label argument for this item model. [Khemakhem et al., §3](https://proceedings.mlr.press/v108/khemakhem20a/khemakhem20a.pdf), [Zimmermann et al., Figure 1 and §4](https://proceedings.mlr.press/v139/zimmermann21a/zimmermann21a.pdf), [Wolpert, 1996](https://doi.org/10.1162/neco.1996.8.7.1341).

### What the trajectory likelihood identifies

Write $h=d\circ\phi$, where the decoder outputs $(K,s,g)$ in a common anchored component labelling. Fix or jointly identify the shared population, memory and gate laws. Let $P_h^x$ be the observed trajectory law of an item experiment at content $x$, including its randomized design. For a shared fixed policy the policy factors cancel from parameter comparisons. Integrate over the complete latent learner and retrieval trajectory, including the population prior, using the specified observation/transition coupling. The excess population negative log likelihood relative to a realizable truth is $\mathbb E_X D_{\rm KL}(P_*^X\Vert P_h^X)$. The equality criterion for KL gives exactly the candidates with the true law for almost every $x$. If the experiments identify the decoded item parameters, this identifies the head up to a *common* Q1 symmetry. If joint trajectories can couple items, the identification statement must be applied to the whole experiment on their shared labels.

An invertible recoding of $\phi$ composed with its inverse in $d$ preserves the objective. The vector geometry is therefore unconstrained by this conclusion. As an example, if all observations take place with all components fresh, identical slip/guess settings and independent response noise yield the same conditional success law for shared and disjoint requirements. Co-response under that design cannot learn their difference.

### Exact minimax risk without a content law

Fix $J\ge2$ distinguishable anchored row labels with the same calibrated $s,g$. A named unseen item could have any of them. Under independent uniform assignment to all item names its label remains uniform conditional on the entire training transcript, even if an oracle gives the true parameters of each sampled item. A uniform guess on an unseen item attains the matching worst-case error $1-1/J$. This includes $J=2^N$ if empty rows are allowed and $s,g$ fixed, or $J=2^N-1$ if rows are nonempty. For $m$ independent training identities from a discrete content distribution $(p_x)$ and a fresh independent test draw, the exact oracle minimax error over *all* deterministic assignments is

$$
(1-1/J)\sum_x p_x(1-p_x)^m .
$$

The sum is the expected unseen probability mass. Memorizing observed labels and guessing uniformly elsewhere attains the bound for *every* assignment. The random-assignment Bayes risk gives the converse. The same construction with two feasible slip/guess vectors $z_0,z_1$ gives exact oracle minimax squared Euclidean loss $\|z_1-z_0\|^2/4$ conditional on an unseen identity, attained by their midpoint. Multiply by expected unseen mass for an independent test draw.

For an unrestricted pair of vectors this is a lower bound by considering the two-point subfamily. Holding one entry fixed gives the scalar conclusion. The original finite-bank model leaves the distribution of future texts and their relationship to item parameters unspecified.

### Finite-candidate content transfer with two sample sizes

Assume $m$ training contents are drawn independently from the intended test distribution. At each content observe $l$ conditionally independent experiments on independent learners with fixed shared calibrated nuisance laws. Thus this design uses $ml$ learner trajectories. Let $\mathcal H$ be a finite family of encoder/decoder functions containing the truth. A global alignment of component labels is fixed wherever $K$ is compared. Fix tolerance $t>0$ and let $E_h$ contain contents where $K_h\ne K_*$ or either item parameter has error $>t$. Write $e_h=P_X(E_h)$. Suppose the per-learner affinity $a_h(x)=\int\sqrt{dP_h^x\,dP_*^x}$ is at most $e^{-\gamma}$ on $E_h$. For a maximum-likelihood fit, with probability at least $1-\delta$,

$$
e_{\hat h}\ \le\ \min\left\{1,\frac{1-(\delta/|\mathcal H|)^{1/m}}{1-e^{-l\gamma}}\right\}
\ \le\ \min\left\{1,\frac{\log(|\mathcal H|/\delta)}{m(1-e^{-l\gamma})}\right\}.
$$

Indeed, for any alternative, Markov's inequality on the square root of its likelihood ratio bounds the probability that it beats or ties truth by the affinity of the entire experiment. Independence gives this affinity as $[\mathbb E_X a_h(X)^l]^m\le[1-e_h(1-e^{-l\gamma})]^m$. Union bound over the class and invert. The bound also gives $\mathbb E_X|\hat s-s_*|\le t+e_{\hat h}$ and likewise for $g$ on the same high-probability event, since the outputs lie in $[0,1]$. Arbitrary neural embeddings fall outside the finite-capacity hypothesis of this rate.

### A calibration design with a computable separation bound

For a nonempty row assume $1-s-g\ge\lambda>0$ in all candidates. Suppose it is possible to prepare $D=N+2$ known calibration profiles. Use all unlearned, all fresh, and, for each $u$, all fresh except $R_u=r<1$. Randomize uniformly among profiles and score the first item response. Direct gate-free lessons with no prerequisite costs realize these profiles with $r=0$ if several lessons can precede testing at the same time. More generally they are an experimental condition to be checked against the gates, timing and bank.

The first two means identify $g$ and $1-s$. The difference between all fresh and the $u$ profile is $(1-s-g)(1-r)\mathbf 1_{u\in K}$. If two rows differ, at least one of these last two profile probabilities therefore differs between the models by at least $\lambda(1-r)/2$, by the triangle inequality. An item-parameter error $>t$ appears directly at an endpoint. Thus on $E_h$ the maximum Bernoulli probability difference is at least $b=\min\{t,\lambda(1-r)/2\}$. Bernoulli affinity $a$ satisfies $1-a\ge |p-p'|^2/2$ by Cauchy–Schwarz on the square roots. Averaging over profiles gives $a_h(x)\le1-b^2/(2D)$, hence one can take $\gamma=-\log[1-b^2/(2D)]$. An empty row has constant $1-s$, making its guess parameter invisible in these responses. The general trajectory theorem instead allows any feasible identifying experiment.

### Necessity of two sample scales

Take two realizable content rules which agree outside a set of test mass $\alpha$ and have constant affinity $a<1$ on it. For example take $K_0=\{u\}$ throughout, and $K_1=\{u,v\}$ only on the exceptional contents. Holding $R_u=1$, $R_v=r<1$ and both item noise parameters fixed yields two distinct Bernoulli laws there. Alternatively two known slip values with a fixed nonempty row yield distinct laws on a fresh-item probe. The joint data affinity is exactly $A=[1-\alpha(1-a^l)]^m$. For equal prior masses the optimal probability of choosing the wrong rule is $(1-\operatorname{TV})/2$, between $A^2/4$ and $A/2$ by $1-A\le\operatorname{TV}\le\sqrt{1-A^2}$. Predicting the exact differing label on a test content in that set is the same binary decision. The corresponding unconditional risk is $\alpha$ times this error. This matches the dependence in the upper exponent up to a factor of two in this two-rule family. When $l$ is large, training must still hit the parts of content space on which the candidates differ. When learner experiments are weak, $1-a^l$ can remain small despite content coverage.

If the same learner supplies responses for many items, use the affinity of that joint experiment. Under a partially identifying deployed policy, the likelihood can certify only the distinctions its interventions expose. A held-out learner tests repeatability of those distinctions. A held-out item tests the additional claim that a shared content rule transfers them to new material.

The operator equivalence, history quotients, testing linear program and likelihood argument extend to a specified polytomous or alternative-method response kernel by changing the observation alphabet and operators. The paired-delay contrasts, poset witness proof and exponential inverse use conjunctive factors.
