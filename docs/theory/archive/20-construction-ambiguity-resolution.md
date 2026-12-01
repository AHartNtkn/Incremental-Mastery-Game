# What the data determine when building a skill graph

Research note answering the seven questions in [note 19](19-open-problem-construction-ambiguity.md). The objects being compared are finite banks of problems. A trace records the steps in a solution. An incidence column records which problems require one learner atom. A transfer entry measures the effect of practising one problem on log calibrated success on a second problem at a fixed delay.

| Question | Result |
|---|---|
| [R1. Certifying identity](#r1-what-transfer-experiments-can-certify) | For $n$ pure contexts at fixed gain and confidence, testing whether one atom stays intact costs order $n$. Recovering its arbitrary partition costs order $n^2\log n$. Some composite banks admit indistinguishable graphs. Others yield cheaper tests than pure probes. |
| [R2. Sharing stages](#r2-shared-stages-and-personal-topics) | Under independent atom attempts, singleton stages with type-specific topics have sharp uniform price $1+(a+I)/c_0$. When type is hidden, a hard lesson pass target can also force a review overhead. |
| [R3. Alternative methods](#r3-several-methods-for-one-problem) | Pooled transfer can conceal different method profiles even with pure anchors. Profile-selective diagnostics recover the mixture. An item accepting any successful method can test that ability directly, but its transfer also depends on what practice exercises. |
| [R4. Choosing the base](#r4-changing-and-choosing-the-base-repertoire) | One base error can change quadratically many inclusion covers. With individually scored probes and a fixed placement margin, simultaneous placement of $d$ steps costs order $d\log(d/\delta)$ at error $\delta$. A common base minimizes population loss once the costs of a mistaken placement are specified. |
| [R5. Repairing accessibility](#r5-repairing-accessibility) | Reachability decides feasibility. Minimizing the number of new states is NP-hard even when the allowed sets are explicitly listed, accessible and closed under union. A directed Steiner tree gives the exact repair or minimum total teaching leap. |
| [R6. Proving inseparability](#r6-certifying-that-no-problem-separates-two-steps) | One pair of grammar productions can be checked in linear time, with a certificate in either direction. Unbounded counter tests can make existence undecidable. Sampling instead bounds the probability of a separating exercise under the generator. |
| [R7. Locating an edit](#r7-from-a-rejected-graph-to-a-particular-repair) | Two distinct single edits can fit the same rejected matrix exactly. With a promised single missing atom and a known witness, rejection can take constant cost at fixed gain and confidence while localization costs order $n\log n$. |

The statistical costs count independent practice–probe observations or independent placement scores, as specified in each section. An exact transfer matrix is a different input. Throughout, $\log$ is the natural logarithm and $\delta$ bounds the probability of an incorrect report.

## R1. What transfer experiments can certify

**An intact atom and its full partition have different prices.** With one pure-context problem per context and arbitrary splits of one atom, the minimax costs on $n\ge2$ contexts are

$$
\begin{array}{ll}
\text{intact versus any split} & \Theta(n g_*^{-2}\log(1/\delta)),\\
\text{identify the entire partition} & \Theta(n^2 g_*^{-2}\log(n/\delta)).
\end{array}
$$

These bounds hold jointly in $n$, $0<\delta\le1/4$, and sufficiently small $g_*>0$, for independent bounded-interior experiments specified below. With composite contexts even exact transfer can admit distinct edited incidences. On an identifiable finite bank the optimal adaptive allocation depends on the rival incidences **and their possible gains**.

### Experiment and identification

Use reduced columns, identified by their nonempty row supports. Columns with exactly the same support contribute only their summed gain. Transfer alone cannot reveal their multiplicity. Write $G_S=1_S1_S^\top$. For a support family $F$, its possible transfers are the translated polyhedral cone

$$
C_F=\left\{\sum_{S\in F} x_S G_S : x_S\ge g_*\right\}.
$$

A merge takes the union of the two supports. For a menu $E$ of observable entries project these cones onto $E$. A given exact observation $t$ identifies a support precisely when exactly one projected cone contains it. Uniform identification from exact entries requires disjoint projections for differently reported families. For a yes/no report, cones of alternatives can overlap one another. Two supports can share some kernels and have other kernels that distinguish them. The equality test is linear feasibility in two sets of gains. Additional restrictions on feasible gains or baseline probabilities must be imposed if they are part of the experiment.

On rows $1,2,3$, the three pair supports and the four supports consisting of the triple and three singletons give identical transfers when all gains equal $g_*$. Each diagonal counts two atoms and each off-diagonal counts one. Split 12 into 1 and 2, merge 1 with 23 to form the triple, and split 13 into 1 and 3. This realizes the second incidence using reduced intermediate supports. These can even be identical raw experimental laws. In both worlds give each atom idle recall $e^{-g_*}$ and exercised recall one. Each probe has the same number of idle and exercised factors in the two worlds. Any adaptive transcript then has the same law by induction, so uniform error below $1/2$ is impossible.

For quantitative results fix known item calibration and reference strata with known weights. A menu action buys independent fresh-learner data, e.g. a randomized practice/control assignment followed by one probe at a specified stratum, with assignment recorded. A common control can be reused statistically when its law is shared. Take a finite menu and finite recorded outcomes. For the concentration bounds assume finitely many fixed strata and $p-g_q\ge b>0$ in both arms. The derivative of $\log((p-g_q)/(1-s_q-g_q))$ is $1/(p-g_q)$. Clipping before transforming arm proportions and averaging **conditional log differences** therefore estimates an entry to error $e$ at failure probability $u$ in $O_b(e^{-2}\log(1/u))$ observations for fixed strata and balanced arms. Constants include stratum design. In the lower-bound examples one stratum, zero guessing, fixed slip $1/4$, idle recall $e^{-g_*}$ and exercised recall one suffice. Nearby Bernoulli laws in a fixed interior interval whose probabilities differ by $O(g_*)$ have KL divergence $O(g_*^2)$.

A concentration upper bound by itself does not specify the information available in an observation.

In particular, deterministic entry queries would have different costs. A fixed log gain alone cannot guarantee finite minimax cost. For two contexts with one shared atom versus two private atoms, take idle recall $u$, exercised recall $u e^{g_*}$, and $g_q=1/4$, $1-s_q-g_q=1/2$. Only a cross-practice treatment changes, by $u(e^{g_*}-1)/2$ in raw probability. Its Bernoulli KL tends to zero as $u\downarrow0$ although the transfer gap stays $g_*$. The two-point bound below makes the supremum of expected cost infinite, even with this single alternative and all raw probabilities bounded away from zero and one.

### Matching adaptive costs with unknown gains

Let $K_h$ be the set of feasible vectors of action laws for report $h$. For instance, range over **all** arm probabilities satisfying the calibration/stratum equations with transfer in $C_F$, then take the union over $F$ with that report. Additional known learner restrictions can narrow these sets. Use the following theorem for finitely many disjoint compact report sets and a fixed common finite outcome support per action on which probabilities are uniformly positive. These conditions apply to closed bounded-interior arm ranges and closed cone constraints. Work with observable laws, so redundant parameterizations cause no difficulty. Overlapping report sets give the impossibility above. Distinct sets with arbitrarily close laws under uniform interiority give infinite worst-case expected cost by the two-point bound below.

For true action-law vector $p\in K_h$, define

$$
I(p)=\max_{w\in\Delta(E)}\ \min_{z\in\bigcup_{j\ne h}K_j}
                 \sum_{e\in E}w_e D(p_e\Vert z_e).
$$

Here $D(p_e\Vert z_e)$ is the Kullback–Leibler divergence per observation. Its binary version is written $\operatorname{kl}$. The set $E$ indexes the actual observation protocols, including arm/stratum information. For unequal known action costs use frequencies satisfying $\sum_e c_e w_e=1$. A single possible report costs zero. Otherwise, as $\delta\downarrow0$, the optimum expected observation count is $(1+o(1))\log(1/\delta)/I(p)$, simultaneously and uniformly in $p$ for the fixed menu and compact sets. Thus the minimax coefficient is $\sup_p 1/I(p)$. Under a complete joint prior $\Pi$ on worlds, retaining a uniform error guarantee and averaging cost gives coefficient $\int 1/I(p)\,d\Pi(p)$. These are leading constants at high confidence. The finite-$n$ results below also track bank size.

**Proof and design.** For each different-report $z$, the stopped transcript KL equals $\sum_e\mathbb E_p N_e D(p_e\Vert z_e)$, by conditional likelihood multiplication (truncate first if needed). The event of reporting $h$ gives the lower bound $\operatorname{kl}(1-\delta,\delta)$ on that sum. Normalize the counts by their total to obtain the lower bound. This change-of-measure argument and its simple-world controlled-testing counterpart appear in [Kaufmann, Cappé and Garivier](https://arxiv.org/abs/1407.4443) and [Nitinawarat, Atia and Veeravalli](https://arxiv.org/abs/1205.0858).

Here is a construction that permits continuous unknown gains and nuisance baselines. Put $L=\log(2/\delta)$. In each fresh round, take $\lceil L^{2/3}\rceil$ samples per action, project empirical frequencies onto the union of the feasible sets in maximum norm, and call the result $v$. Compute an optimizer $w(v)$. Take a fresh batch with

$$
n_e=\left\lceil (1+L^{-1/8})L w_e(v)/I(v)\right\rceil
$$

samples of action $e$. Accept the report of $v$ if the batch log likelihood of $v$ exceeds that of **every** different-report law by at least $L$. Otherwise restart. Uniform allocation distinguishes the disjoint compact sets, hence $\inf I>0$. Within each report, $I$ is uniformly continuous by compact maximization and minimization. With probability $1-o(1)$ uniformly, $v$ is within $O(L^{-1/4})$ of $p$, by Hoeffding and the projection inequality, and has the correct report.

On this event the expected batch log likelihood ratio against each rival is at least $L+L^{7/8}-O(L^{3/4}+1)$. Indeed the log ratios are bounded, and replacing $v$ by $p$ in the averaging law changes the sum by $O(L\|p-v\|_\infty)$. Deviations are $O_{\mathbb P}(\sqrt L)$ uniformly over the rival continuum. Bound the supremum by a constant times the sum of absolute centered outcome counts over the fixed action/outcome cells. Hence a round succeeds with probability $1-o(1)$ uniformly.

Conditional on any wrong-report pilot, the likelihood ratio against the true law has expectation one, so the chance of wrong acceptance per round is at most $e^{-L}$. Independent restarts cost a factor $1+o(1)$, at most two for sufficiently small $\delta$. The expected first-round cost is $(1+o(1))L/I(p)$ uniformly, since all batches cost $O(L)$. This proves all three claims, including integration against a prior. For other confidence levels the simultaneous entry test or a uniformly accurate fixed pilot/verification batch gives a finite rule. ∎

There is also an exact variational answer for fixed confidence if computation is unconstrained. At horizon $H$, enumerate deterministic finite decision trees with action, outcome and terminal-report branches. For each tree $t$, its error $a_t(p)$ and expected cost $b_t(p)$ are computed down the tree. Optimize mixing probabilities over trees, constraining $\sum_t x_t a_t(p)\le\delta$ for every $p$, minimizing either $\sup_p\sum_t x_t b_t(p)$ or the corresponding prior average. This is a semi-infinite linear program with an epigraph for the supremum. Its limit as $H\to\infty$ equals the unrestricted optimum.

Indeed truncate a near-optimal rule at $H$ and run an independent finite fallback of uniform error $\eta$ if still active. Uniform sampling and separation give such a fallback. The extra error is at most $\eta$, and the added objective cost tends to zero for fixed $\eta$ by Markov's inequality under the worst-case or prior cost being bounded. Mix with a fixed uniform $\delta/2$-error tree with probability $\eta/(\delta/2+\eta)$ to restore the constraint, then let $\eta\downarrow0$. The reverse bound follows since finite trees are allowed sequential rules. For a *Bayes-error* constraint, integrate the error constraints too. These two risk specifications can have quite different answers.

Pairwise sameness probabilities do not specify $\Pi$. On three contexts, mix the all-together partition with probability $1/3$ and the all-separate partition with probability $2/3$, or choose uniformly from the three pair-plus-singleton partitions. Every pair has probability $1/3$ in both laws. Under the second prior the intact-versus-split Bayes report needs no data, while under the first a zero-data report has error at least $1/3$.

Even under a uniform error guarantee over all five partitions the prior-average optima can differ. Give every block the same known gain in the pure-context experiment. Let $D_+$ and $D_-$ be the one-cross-cell KL divergences for shared versus private transfer in the two directions. At the intact partition a pair-plus-singleton rival changes two of the three cross-cells, and the all-separate rival changes all three. Uniformly allocating to the three maximizes the least changed mass, giving $I=2D_+/3$. At each split only the intact report is a rival, so one changed cell gives $I=D_-$. The two prior coefficients are therefore $1/(2D_+)+2/(3D_-)$ and $1/D_-$, which differ for small gains since $D_-/D_+\to1$ by Taylor expansion at the common interior probability.

Gains and cross-atom merges also require a joint law to average their costs. Arbitrarily independent pair indicators can violate transitivity. The pattern $12=23=1,13=0$ has positive probability for three independent nondegenerate indicators. A prior on partitions, or independent choices on disjoint binary ambiguities, defines a coherent problem.

When only the **prior-averaged probability of error** is constrained and the complete joint prior has finite support with positive masses $\pi_j$, discard worlds outside that support and form $I$ on the remaining reports. A Bayes error at most $\delta$ implies conditional error at world $j$ at most $\delta/\pi_j$. Consequently the two-world lower bounds have the same leading $\log(1/\delta)$ coefficient for fixed positive masses, and the uniform rule on that support supplies the matching average cost. This conclusion needs distinct observable laws for different reports on the support. If identical laws have different labels, even observing the entire action-law vector leaves irreducible Bayes error. At each distinct vector retain its most probable label and sum the masses of all the other labels. No sampling policy can beat that error, and sampling every action identifies the finite set of distinct vectors with arbitrarily small additional error.

### Proof of the two pure-context rates

For intact-versus-split fix a reference row $i$. The contrasts $T_{ii}-T_{ij}$ are zero for its own block and at least $g_*$ for every other block. Find an approximately largest contrast by a knockout tournament. At round $l\ge0$, estimate the two scores in each match to $t_l=g_*(3/4)^l/32$ with failure at most $\delta/2^{l+2}$ per match, advancing the larger score and giving byes as needed. Follow the contestant starting at a maximum and then its successive winners. With probability at least $1-\delta/2$ the cumulative loss along this path is at most $2\sum_l t_l=g_*/4$. A fresh estimate to $g_*/8$ confirms the winner against threshold $g_*/2$. Round $l$ has $O(n/2^l)$ matches, hence total cost $O(n g_*^{-2}\log(1/\delta))$ by the convergent series with ratio $8/9$ times a linear factor in $l$.

For the lower bound give the null one shared atom, and split off each possible singleton $j\ne i$ in turn with unchanged gain $g_*$. Each trial changes law for at most two such alternatives, only if exactly one endpoint is the split-off context. Sum the stopped KL inequalities under the null. The same proof for disjoint pure candidate atoms with splits only uses one reference per nontrivial candidate and one tournament over all their contrasts. The tight testing cost scales with $\sum_a(n_a-1)$.

For full recovery estimate every off-diagonal to $g_*/3$ with total error $\delta$, then join pairs above $g_*/2$. The connected components are the blocks.

To see why even the confidence logarithm is necessary, use all partitions consisting of $k=\lfloor n/4\rfloor$ disjoint pairs and singleton remainders. Each such matching $h$ has $d=\binom{n-2k}{2}$ upper neighbors $h+e$ obtained by forming one further pair. Only the unordered cell $e$ changes law. Each upper matching has $k+1$ lower neighbors. Their distinct exact-output events under that upper matching share total probability at most $\delta$. On a uniformly chosen directed neighbor edge, the mean probability under $h+e$ of reporting $h$ is therefore at most $\delta/(k+1)$. Under $h$ that event has probability at least $1-\delta$. Data processing, joint convexity of binary KL, and summation over the $d$ edges per lower matching give

$$
C g_*^2\,\mathbb E_h\mathbb E_{p_h} N
\ \ge\ d\,\operatorname{kl}\bigl(1-\delta,\delta/(k+1)\bigr),
$$

where the outer expectation is uniform on lower matchings. Each queried unordered pair paid for at most one outgoing edge. This is $\Omega(n^2 g_*^{-2}\log(n/\delta))$. Bounded small $n$ follow from two hypotheses. The example uses equal gains throughout, so allowing unknown block gains cannot lower the minimax cost. ∎

For several disjoint pure candidate atoms with splits only, let $M=\sum_a\binom{n_a}{2}$. Full recovery has minimax cost $\Theta(Mg_*^{-2}\log((M+1)/\delta))$ for $M\ge1$ under the same experiment. Thresholding all $M$ entries gives the upper bound. For a joint lower bound restrict each bank of size $s\ge2$ to disjoint pairs and singleton remainders, all of equal gain. Draw its matching $h_a$ with probability proportional to $s^{-|h_a|}$, independently across banks. Write $P(h)$ for the product probability. From a lower world $h$ consider every edge $e$ between two currently unmatched vertices in one bank and the rival $h+e$. The total weight of these comparisons, giving each weight $P(h)$, is $W\ge M/4$. Indeed, removing the edge incident on a fixed vertex shows that the total weight with it matched is at most $(s-1)/s$ times the weight with it free. Conditional on one vertex being free the same bound holds on the remaining vertices. Thus each pair is free with probability at least $1/4$.

For each upper world the output events reporting its distinct lower neighbors are disjoint and have total probability at most $\delta$. Because $P(h)=sP(h+e)$, the weighted **mean** probability of those errors on the comparisons is at most $s_{\max}\delta/W$, where $s_{\max}$ is the largest bank. In the lower worlds the corresponding correct-output probability is at least $1-\delta$. Each observation distinguishes at most one outgoing addition from a given lower world. Summing the transcript inequalities and applying joint convexity as above therefore costs at least $W\operatorname{kl}(1-\delta,s_{\max}\delta/W)/(Cg_*^2)$ when the second KL argument is below $1-\delta$. Since $s_{\max}=O(\sqrt M)$, this is the asserted order for large $M$. Bounded $M$ follows from a single binary rival. This lower bound averages a uniformly reliable rule over matchings to bound its worst case. It requires no Bayesian assumption about the proposer.

### When a composite probe wins

Consider $k$ left atoms and $k$ right atoms, a singleton item for each and one all-left and one all-right composite. Test the proposed disjoint banks against a single merge of left $i$ with right $j$. Practising all-left and probing all-right sees transfer zero or at least $g_*$, so $\Theta(g_*^{-2}\log(1/\delta))$ suffices and is necessary on the equal-gain subfamily.

If **the probe** must be a singleton, any practice can distinguish at most $k$ of the $k^2$ possible merges from the null. Indeed only cross-bank pairs can change transfer and the probe fixes one endpoint. In the equal-gain model baselines stay fixed across worlds, since each item lies wholly on one side. Sum the $k^2$ null KL inequalities to obtain $\Omega(k g_*^{-2}\log(1/\delta))$. Testing the $k$ singleton probes on the right after all-left practice by the tournament attains this bound. For arbitrarily large $k$, take $0<g_*\le 1/k$ so even the composite's idle recall $e^{-k g_*}$ is bounded below. This compares experiments with the same calibrations and interior constants. Conversely the partial-matching lower bound shows how expensive recovery gets when every available problem addresses just one context. Anchors establish interpretability. Which probes save observations is an allocation question about the specified bank.

## R2. Shared stages and personal topics

Under the product-attempt law of [note 18, Q7(c)](18-skill-atoms-and-granularity.md#q7c-stage-retries-lesson-passage-and-a-common-catalog), the sharp uniform price for $n$ atoms is

$$
F_n(c_0,a+I),\qquad F_k(c,d)=\frac{k(c+d)}{kc+d}.
$$

Assume a fixed order, admissible singleton stages and topics, permission to retain an oracle's topic cuts after stage refinement, $c_i\ge c_0>0$, and feasibility for every served type. The benchmark minimizes over stages and topics for that type. The price is the minimum over common stage partitions of the largest ratio after each type optimizes its own topics. In particular the sharp bound independent of $n$ is $1+(a+I)/c_0$. Remediation, setup, deadlines and review contribute no term.

For clarity, the cost for type $x$ of a topic $T$ partitioned into stages $B$ and its one-sitting pass probability are

$$
C_x(T)=E+\sum_{B}\left[I+\frac{a+\sum_{i\in B}c_i}{s_x(B)}
+D\big(u_x(B)^{-1}-1\big)\right]
+w\frac{H+\sum_{i\in T}b_i}{\min_{i\in T}h_{xi}},
\qquad P_x(T)=\prod_B u_x(B).
$$

Here $I$ is the stage introduction, $a$ the fixed cost per attempt, $D$ the remediation after exhausting the $L$ attempts, $E$ the topic setup, and $w$ the time weight on steady-state review. The review cost per meeting is $H+\sum b_i$ and $h_{xi}>0$ is atom $i$'s review deadline. Costs are nonnegative and $P_x(T)\ge\tau$ is required for $0<\tau<1$.

**Proof.** Write $p_i=s_x(\{i\})$, $s=\prod_{i\in B}p_i$, $u_i=1-(1-p_i)^L$ and $u_B=1-(1-s)^L$. Couple the $L$ attempts in an independent atom-by-attempt array. A successful row implies a success somewhere in every column. Independence of columns gives $u_B\le\prod_i u_i$. Thus refining any oracle stage to singletons preserves the topic pass constraint, and

$$
u_B^{-1}-1\ \ge\ \prod_i[1+(u_i^{-1}-1)]-1\ \ge\ \sum_i(u_i^{-1}-1).
$$

The total expected remediation after refinement is at most its old value. For the other stage costs multiply numerator and denominator by $s$, put $k=|B|$, $C=\sum_i c_i$, and use $s/p_i\le1$. Their ratio is at most $(C+k(a+Is))/(C+a+Is)\le F_k(c_0,a+I)\le F_n(c_0,a+I)$. The topic boundaries preserve setup and review costs exactly. The same singleton-stage catalog serves every type.

For sharpness let the slow type have $u_i=\tau$ for every atom. Every stage containing two or more atoms has within-cap success below $\tau$, and no feasible catalog for this type can contain one. Give the fast type $p_i=1$, set $c_i=c_0$ and $E=w=0$. Its personal optimum is one stage. Its costs with forced singleton stages and with its optimum are $n(c_0+a+I)$ and $nc_0+a+I$. This proves equality, including for two types and equal deadlines. With arbitrary allowed cuts the exact finite instance price comes from enumerating shared stage partitions and running the note 18 topic shortest path for each type on each partition.

### Measured joint stage success

The coupling is a substantive assumption. With arbitrary measured $s_x(B)$ the same optimization remains exact. Even coherent positively dependent successes can restore the full $n$-fold price. Keep the slow product type above, and give the second type one common Bernoulli bit per attempt for all atoms, with within-cap success $\tau$. Every nonempty joint stage has within-cap success $\tau$. For the second type one joint stage is feasible, yet no two of the forced singleton stages fit in one topic. Take equal deadlines, $E=0$, and make $wH/h$ dominate all atom and teaching costs. The ratio approaches $n$.

This is sharp whenever joint success is bounded above by each constituent singleton success and singleton cuts are allowed. Every singleton from a feasible topic is then feasible by itself, costs at most the original topic in teaching, setup and review, and there are at most $n$ such singletons per topic. With $b_i\ge b_0>0$, the overhead-dependent singleton bound $\max\{1+[a+\max(I+E,D)]/c_0,1+H/b_0\}$ from note 18 also follows under this marginal dominance (its proof of the overhead estimate uses only $s_x(B)\le p_i$). If even marginal dominance is absent, one type can pass only a two-atom joint stage and another only the singleton stages, so a shared feasible partition need not exist.

### Assigning topics before the type is known

Suppose each topic must meet the target for the learner's actual type with probability one over histories, and an administered topic has one grouping for both lesson and review. Choose the next whole topic at its start, adapting future groups at boundaries. Price the review for a chosen group by note 18's type-specific formula. At every positive-probability history the chosen topic must be feasible for every type still having positive likelihood there. Thus an arbitrarily small posterior probability can constrain the next cut. With all singleton cuts allowed, $b_i\ge b_0>0$ and product attempts, the sharp uniform worst-case online price is

$$
\max\{F_n(c_0,a+I+E),\ F_n(b_0,H)\}.
$$

To prove the upper bound use singleton topics and stages. In an oracle topic with $k$ atoms, assign a fraction $j/k$ of its setup $E$ to each old stage of length $j$. After multiplying by the stage success $s$, the ratio for acquisition, including this setup allocation and excluding remediation, is at most

$$
\frac{C+ja+j(I+E)s}{C+a+(I+jE/k)s},\qquad C=\sum_{i\in B}c_i.
$$

This linear-fractional function is maximized at $s=0$ or $1$ on the closed interval. The former gives at most $F_j(c_0,a)$. At the latter, divide by $j$ and use $C/j\ge c_0$ and $(a+I)/j+E/k\ge(a+I+E)/k$ to get at most $F_k(c_0,a+I+E)$. Remediation is dominated as above. Writing $b=\sum_{i\in T}b_i$, the review ratio is at most $(kH+b)/(H+b)\le F_k(b_0,H)$ since all singleton deadlines are at least the topic minimum. Add the nonnegative costs.

The slow product type above allows only singleton topics and stages. Every finite history of the certain fast type on those topics also has positive probability for the slow type. Induction forces singleton topics forever along the fast path, even for randomized policies, while the fast oracle uses a single topic and stage. With $c_i=c_0$, $b_i=b_0$, common deadlines $h$ and positive review weight, sending $h$ to infinity or zero makes the fast ratio approach the acquisition or review expression respectively. The two endpoints prove sharpness as a supremum over this class. For measured joint successes satisfying only marginal dominance, the earlier singleton-topic upper bound and the coherent two-type lower example also apply online, giving sharp worst-case dependence $n$ with unrestricted overheads.

With zero review weight only the acquisition expression applies. With unrestricted overhead ratios the online price can approach $n$. Even relative to the *type-aware singleton-stage* benchmark the online review loss can approach $n$. If revision also controls an unknown type-specific review interval, hard deadlines require scheduling for surviving types. Without deadline comparability that different problem can already have unbounded price on one atom with identical response laws.

For a specified finite family the online price also has an exact policy recursion. For a fixed common stage partition, let $j$ be the next stage boundary, $b$ a type posterior, $A$ a next topic ending at $j'$, and $K_x(o\mid j,A)$ the likelihood of its recorded pass/fail history. Use the actual recorded history, including retries only when observed. Completed checkpoint stages are retained. Set $V(\mathrm{end},b)=0$ and minimize

$$
\sum_x b_x C_x(A)+\sum_o\Big[\sum_x b_x K_x(o\mid j,A)\Big]V(j',b^o),\qquad b_x^o\propto b_x K_x(o\mid j,A),
$$

over cuts feasible throughout $\operatorname{supp} b$. Conditioning gives the Bayes minimum.

For the worst individual ratio propagate attainable **vectors** instead, with coordinate $C_x(A)+\sum_o K_x(o\mid j,A)v_x^o$ for one shared continuation vector per observed $o$. Keep coordinates for surviving types and convexify at a decision node if randomized policies are allowed. Minimize $\max_x v_x/C_x^*$ at the root and minimize over common stage partitions.

If revision can regroup already completed stages, track their prior setup charges and the currently valid review groups in the state. Under the same hard pass constraint on each revised group, the singleton policy still attains the upper bound and the indistinguishable slow type still forces singletons on the fast history. Independent review-only regrouping or a setup charge for each revision requires its own cost rule. Observable deterministic type markers can give the offline price from the first cut. A policy allowed a positive chance of infeasible topics needs the allowed risk and loss specified before this recursion prices the decision.

## R3. Several methods for one problem

The trace unit is identifiable on **problem–method pairs**. The success event of an item has a second canonical description by its minimal sufficient methods, given named atoms and all deterministic competence preparations. Pooled transfer generally identifies neither the distribution of committed method choices nor the exposure delivered by a disjunctive item.

### Committed methods

Fix the note 19 estimand, the reference mean of conditional changes in log calibrated success. A hidden profile $\pi$ selects one method per item in both arms, including the effective exposure delivered on failed practice. Let $z_{\pi u}$ be the Boolean column of items using atom $u$ under that profile. Conditional on state and profile, assume positive probe recalls, independent atom retrievals and independent local updates as in note 18 Q9. Conditional log gain on each common atom adds. Averaging first over states within the profile gives

$$
T=\sum_{\pi,u}w_\pi\gamma_{\pi u}z_{\pi u}z_{\pi u}^\top,\quad \gamma_{\pi u}=\mathbb E[\log(R_u^1/R_u^0)\mid\pi].
$$

Here $R_u^1,R_u^0$ are the conditional mean exercised and idle recalls at the probe delay. A common diagonal $\Gamma$ is valid when those mean log gains agree across profiles. Conditioning on profile can change the distribution of memory states even with common update rules. Taking a logarithm of pooled arm probabilities produces a different estimand. With unresolved hidden strata, one binary response per participant in each randomized arm generally identifies only those marginal arm means.

**Exact inverse problem.** Given a finite method menu on named atoms, enumerate the admissible profiles. For known gains put $K_\pi=\sum_u\gamma_{\pi u}z_{\pi u}z_{\pi u}^\top$. The weight fiber is the simplex slice $\{w\ge0:\sum w=1,\ \sum w_\pi K_\pi=T\}$. A singleton slice is necessary and sufficient for point identification. Affine independence of the matrices is necessary and sufficient for uniqueness at *every* weight vector, by taking the positive and negative parts of an affine dependence. A linear program for each coordinate's minimum and maximum tests the observed fiber and returns the weights when identified.

For unknown common gains replace $w_\pi\gamma_u$ by entries of a nonnegative matrix $Y=w\gamma^\top$ in the displayed linear moment equations. Rank at most one, equivalently all $2\times2$ minors zero, together with the simplex normalization and any stipulated positivity conditions gives the exact fiber (use explicit $w,\gamma$ if all gains can vanish). With profile-specific free positive gains only the products $w_\pi\gamma_{\pi u}$ enter. Weights of active profiles can be rescaled and their gains compensated.

For a finite menu of candidate incidences take the union of these fibers, identifying equivalent relabelings. Linear feasibility for fixed gains, or real polynomial feasibility for unknown common gains and rational/algebraic data, gives an exact finite decision algorithm. Unknown unlabeled columns require a declared finite candidate class or further structure. With unrestricted incidences and nonnegative gains the observable class is precisely the ordinary Boolean Gram cone: each summand belongs and a single profile realizes every Gram representation.

Even **known equal positive gains and ordinary pure anchors** leave profile interactions invisible. Three items each use either $a$ or $b$. Add two labelled pure probes that use $a$ and $b$ respectively in every profile. Mix uniformly over the four even-parity choices of the three binary routes, or over the four odd-parity choices. Each route bit is fair and every pair is independent in either mixture. A diagonal entry for an ambiguous item equals the common gain, a pair of distinct ambiguous items shares a unit with probability $1/2$, and the anchor entries likewise see only single-bit marginals. All entries agree, yet the two named profile supports are disjoint.

**One sufficient anchor design from pooled transfer.** Suppose a diagnostic bank supplies a known marker row $d_{\pi u}$ for each active labelled pair $(\pi,u)$ which, across all profiles, carries just that one pair. Other profiles use a base-only diagnostic method there. Grouping of markers by profile is given by the diagnostic design. Rows outside the markers may have arbitrary incidences. Then $T_{dd}=w_\pi\gamma_{\pi u}$ and $T_{dq}/T_{dd}=z_{\pi u}(q)$, recovering every column by row division. If every profile has one marker for a shared calibration atom with a common positive gain, normalize its marker diagonals across profiles to recover all $w_\pi$. Dividing the other diagonals by these weights recovers the gains. A known positive calibrating gain per profile works as well. Equivalently, directly observed representative profile labels permit frequencies and separate note 18 anchor decompositions within strata, with cross-stratum atom correspondences requiring named markers or trace information. A diagnostic that is merely pure *within every profile* lacks the profile selectivity in the pooled construction.

### Success by any recalled method

For recalled subset $S$, let $f_q(S)=\mathbf1\{\exists\mu:A_\mu(q)\subseteq S\}$. Let $L^r_h,L^0_h$ be the post-practice and idle probe-time laws of $S$ conditional on the same reference preparation $h$, with all unobserved routing included in these laws. Exactly

$$
T_{rq}=\mathbb E_h\log\frac{\sum_S L^r_h(S)f_q(S)}{\sum_S L^0_h(S)f_q(S)}.
$$

Require positive calibrated probabilities wherever logs are taken. For independent Bernoulli recalls with vector $v$, the success polynomial over the inclusion-minimal *distinct* methods $\mathcal M_q$ is

$$
U_q(v)=\sum_{\varnothing\ne J\subseteq\mathcal M_q}(-1)^{|J|+1}\prod_{u\in\bigcup_{A\in J} A}v_u.
$$

This follows by inclusion–exclusion on the method success events, which may overlap. If practice selects route $\mu$ exogenously with probability $\kappa_r(\mu\mid h)$ and leaves independent probe recalls $v^{r\mu}$ conditional on it, the numerator is $\sum_\mu\kappa_r(\mu\mid h)U_q(v^{r\mu})$ and the independent-control denominator is $U_q(v^0)$. Selection using actual retrieval outcomes can induce dependence, in which case use the subset-law formula. These equations characterize the possible kernels by ranging over the allowed state laws, exposures and transitions. The disjunctive response law alone specifies none of the practice routing probabilities.

For example, take $r$ requiring $a$, $q$ accepting either $a$ or $b$, and independent idle recalls $1/2$. One exposure raises its atom's probe recall to $3/4$. Then $T_{rq}=\log(7/6)$. If feedback on $q$ practises $b$ whatever the submitted solution, $T_{qr}=0$. Giving $a$ feedback instead yields $T_{qr}=\log(3/2)$ with the identical static success law. Even with nonnegative local effects a symmetric Gram matrix is generally impossible. Probe success as a function of accessible preparations identifies precisely the class of method antichains giving those success values. With all deterministic named preparations, query every $S$, record successes and retain the inclusion-minimal successful sets. They are exactly $\mathcal M_q$, since the successful sets form their upward closure.

The same control cannot distinguish two traced methods of identical atom set or a strict superset of an available route. On a restricted preparation family such as prerequisite ideals, intersect each proposed upward closure with that family and retain all proposals giving the observed restriction. Arbitrarily small positive continuous recalls can replace binary states by taking limits only when the corresponding preparations and success surface are available.

### Building routes and certifying mastery

Use all verified $(q,\mu)$ as rows, keeping the same cross-context step-typing rule, base and declared target vocabulary. Partition target nonbase steps by identical columns on **all** admitted method rows, including separating practice rows outside the target. Each row is a union of classes, and any partition with this property refines the equal-column partition. This proves uniqueness of the coarsest trace units under exhaustive traces or a complete separator certificate. Teach a method-specific decision as a traced step when the route requires it. Keep genuine supersets in the exposure catalog because practice on them can train extra units even when their presence adds no static success event. Behavioral identification needs the learner bridge above.

If the teacher can enforce or observe the intended route and use the appropriate continuation, there is a one-atom nested chain from the base to each required method set exactly when each is reachable from $\varnothing$ in the graph of realised method sets with edges $F\to F\cup\{u\}$. Reachability of *every* member is equivalent to accessibility for a finite family containing the empty set. Filling a prescribed interval $F\subset G$ needs such a path in that interval.

In the cumulative-teaching interpretation, a controlled practice row $A$ is a one-new-atom introduction from mastered $S$ when $|A\setminus S|=1$. Update $S$ to $S\cup A$. Repeatedly take such a row until none adds a new atom. Its final set contains the outcome of every one-new-atom sequence: induction along that sequence shows that any next row with a missing atom would also have been enabled at the final set. The greedy sequence witnesses attainability. This criterion allows introductions from previously visited branches.

For a fixed committed profile restrict usable rows to its routes. With hidden uncontrolled routes, existential chains are insufficient. For a finite deterministic attainment target, the exact robust test is backward reachability on mastered sets (or sets of possible states if routes are unobserved). Admit an item only when every allowed outcome adds at most one atom and every successor already has a winning continuation, starting from target states. Induction on the number of remaining steps proves the bounded-step test and its least fixed point. A possible self-loop prevents guaranteed bounded progress and can still permit almost-sure progress under a specified stochastic routing law.

In the deterministic model taught set $S$ guarantees an item under disjunction exactly when some route lies in $S$. A committed type needs its selected route contained in $S$. Apply this to each target item or each positive-mass type for the corresponding domain guarantee. With independent atom recalls at least $r$ on $S$ and no positive floor outside it, the sharp disjunctive calibrated lower bound is $U_q(r\,\mathbf1_S)$ by monotonicity, attained at that vector. It is at least $r^{|A|}$ for every contained route $A$. The committed bound is the corresponding product for its selected route (zero if it uses an unconstrained atom). Convert either bound $w_q$ to correctness by $g_q+(1-s_q-g_q)w_q$, assuming positive calibration slope.

A noiseless direct disjunctive gate observes $f_q(S)$ in **one** trial on a fixed deterministic state. A passing committed attempt proves existence too, but a failure on a fixed route can give exactly the same transcript when another route is mastered as when none is. If the bank can only force and test individual methods, a positive certificate is one success. On a negative state $m$ independent possible routes represented by distinct singleton atoms force $m$ tests in the worst case: each untested route could be the only one mastered. Testing all attains this bound. For overlapping routes and atom tests, the available questions and feasible competence states define a finite decision tree. A leaf certifies the gate exactly when $f_q$ is constant on its remaining states.

For independent repeated probes of a fixed preparation, testing whether the *actual item success probability* lies below or above two thresholds separated by $\Delta$ costs $O(\Delta^{-2}\log(1/\delta))$ direct probes at error $\delta$. Threshold the sample mean at the midpoint. The two Bernoulli boundary laws give the matching interior lower bound by KL change of measure. If $\Delta$ is given on the calibrated scale, multiply it by the observation slope $1-s_q-g_q$ first. This test prices disjunctive item performance, which can exceed the reliability of every individual route.

For the separate target $\max_\mu p_\mu$ with only method-specific stationary Bernoulli probes and the same gap, the matching worst-case cost is $\Theta(m\Delta^{-2}\log(1/\delta))$ at interior thresholds and $0<\delta\le1/4$. Use median elimination to select a $\Delta/4$-optimal route at error $\delta/2$, then estimate its mean to accuracy $\Delta/8$ with a fresh batch and compare with the midpoint. For the lower bound compare the all-low configuration to one alternative per route raising just that mean to the upper threshold. Expected pulls of each changed route under the null times its Bernoulli KL must exceed $\operatorname{kl}(1-\delta,\delta)$. Add the $m$ bounds. An unrestricted committed bank with no method-forcing operation cannot identify an unused alternative. Repeated practice on a changing memory state needs a specified retention/preparation protocol for these gate costs. [Even-Dar, Mannor and Mansour, median elimination](https://jmlr.csail.mit.edu/papers/v7/evendar06a.html)

## R4. Changing and choosing the base repertoire

**One-step sensitivity.** Fix the domain, target, traces and type matching rule. Move one step *out* of the base. A nontarget step changes no target atom. A target step with the same domain-wide occurrence column as an existing atom joins that atom, changing its membership but no problem's atom incidence after identifying the enlarged class with its old name. Otherwise it creates exactly one new coordinate $b$. Returning a step to the base reverses the operation, projecting a coordinate only when its class loses its last target step.

For the new-coordinate case write $F_0,F_1$ for the families of *old* sets on problems respectively omitting and using the step. Previously the family was $F_0\cup F_1$. It becomes

$$
F'=\{X^0=X:X\in F_0\}\ \cup\ \{X^1=X\cup\{b\}:X\in F_1\}.
$$

Exactly the marked problems acquire a new requirement. The number of distinct realized stages (the equal-incidence problem groups of note 15) increases by $|F_0\cap F_1|$. Each such group splits in two, the $|F_1\setminus F_0|$ marked-only groups change labels, and the remaining groups are untouched. Even unmarked problems in a split group get different stage-mates. The bound of $\min(|F_0|,|F_1|)$ splits is attained by realizing both versions of each set.

*Anchors.* Fix an old total order and extend it by inserting $b$. Each nonempty problem witnesses exactly its latest atom in that order. Only a marked problem can change witness label, and it switches to $b$ exactly when $b$ is latest (including a previously empty row). Thus at most the number of marked problems change, sharp by inserting $b$ last. Counting anchored *atoms* instead of witness problems simply counts the distinct resulting labels. If the question is whether a joint anchor order exists, dependence is global. Introduce any atom that is the sole unintroduced atom of a row, and repeat. Every move preserves all previously available introductions except for the atom just introduced, and the process reaches every atom of any feasible ordering, by induction on that order. The bank with rows $\varnothing,\{a_1\},\{a_i,a_{i+1}\}$ for $1\le i<k$, $k\ge2$, permits all $k$ introductions. Mark just the singleton. There is now no first introduction, including for the atoms witnessed by unmarked rows later in the old order. The new column is distinct even for $k=2$.

*Minimal pairs and gaps.* Work with distinct realized stages, or enumerate problem pairs afterward with their multiplicities. Exactly $X^i\subseteq Y^j$ when $X\subseteq Y$ and $i\le j$. Within a layer its covers are the covers of $F_i$ alone. For a cross-layer pair $X^0,Y^1$ with $X\subseteq Y$ it is a cover exactly when no $Z\in F_0$ satisfies $X\subsetneq Z\subseteq Y$ and no $Z\in F_1$ satisfies $X\subseteq Z\subsetneq Y$. This includes vertical covers at $X=Y$. These tests exhaust the possibilities for a strict intermediate. For a pair comparable before and after, its difference gains at most $b$. Its *cover status* can change even between two unmarked problems. Let $Z=\{a_1,\ldots,a_t\}$, $t\ge2$. Take all singleton $\{a_i\}$, the single marked row $Z$, and the unmarked rows $Z\cup\{d_j\}$ for $1\le j\le t$, with distinct fresh $d_j$. Originally $Z$ lies between every lower and upper row. After lifting it, all $t^2$ lower–upper pairs become covers with distinct gaps $(Z\setminus\{a_i\})\cup\{d_j\}$, each of size $t$. Thus the quadratic bound in the number of bank problems on the number of altered minimal pairs, and even on altered distinct gap labels, is sharp in order. Projection reverses this example.

*Accessibility.* An unmarked nonempty $X^0$ is a violation precisely when $X\setminus\{i\}\notin F_0$ for every $i\in X$. A marked $X^1$ is a violation precisely when $X\notin F_0$ and $X\setminus\{i\}\notin F_1$ for every $i\in X$. These are all possible one-coordinate deletions. Thus an unmarked set changes status only if an immediate predecessor belonged to $F_1\setminus F_0$. Globally, projection of an accessible family is accessible, since projecting a unit chain and dropping repeated states gives a unit chain. The converse can fail at linearly many states after one changed problem. Take $\varnothing$, the marked singleton $\{a\}$ and unmarked $\{a,i\}$ for $1\le i\le t$, with $i$ distinct from $a,b$. Initially accessible, the lift has $t+1$ violations, all its nonempty rows. This attains the order of the trivial one-per-state upper bound.

*Optimized checkpoint stages.* Repackaging can change every old stage even when every old nonempty problem keeps its requirements. As a concrete note 18 instance, take an externally fixed order of $2h+1$ old atoms and insert $b$ first, using a distinct singleton practice problem for each atom. All atom attempts are independent with $p=3/4$, $L=1$, $\tau=1/2$, $a=10$, all $c_i=1$ except the last old atom's $c_i=2$, and all other costs zero. A feasible stage has size one or two because $p^3<\tau\le p^2$. Any sequence of such stages is feasible using one topic per stage. If $j$ stages are singletons, the teaching cost is a partition-independent constant plus

$$
j\left[\frac a p-\frac a{2p^2}+\frac1p-\frac1{p^2}\right]
+\mathbf1_{\{\mathrm{last\ atom\ singleton}\}}\left[\frac1p-\frac1{p^2}\right].
$$

This follows by summing $(a+\sum c_i)/p^{|B|}$ per stage. The coefficients are $4$ and $-4/9$. Before insertion the unique optimum pairs from the front and places the singleton last. After insertion the unique optimum uses all pairs, shifting every boundary between the old pairs. Only $b$'s singleton problem was marked. Thus structural group counts and the sensitivity of an optimized stage partition answer different questions.

### Identifying the base from placement scores

Specify the population, preparation and delay, and let $p_i$ be step $i$'s mean recall at that placement. Suppose one experiment gives an independent Bernoulli observation for one chosen step on a fresh learner. A calibrated anchor isolating the unknown step supplies this experiment if its other requirements are controlled. With $d$ candidates, any fixed interior $0<r_0<1$, margin $|p_i-r_0|\ge\Delta>0$ small enough that $r_0\pm\Delta$ stay in a fixed interior interval, and $0<\delta\le1/4$, the minimax expected number for a **simultaneously correct** repertoire is

$$
\Theta_{r_0}\!\left(d\Delta^{-2}\log(d/\delta)\right).
$$

For an upper bound threshold the empirical means after $\lceil\log(2d/\delta)/(2\Delta^2)\rceil$ observations per step. Hoeffding's inequality and a union bound give the guarantee. For the adaptive lower bound take all $2^d$ vectors $\theta$ with entries $r_0\pm\Delta$. Write $\theta^i$ for its $i$th neighbor and $z_{\theta i}=P_\theta(\widehat\theta=\theta^i)$. Then $\sum_i z_{\theta i}\le\delta$. Under $\theta^i$ the same event has probability at least $1-\delta$. By the transcript likelihood chain rule, only observations of step $i$ distinguish these laws: its expected count under $\theta^i$ times the one-sample KL divergence is their transcript KL (truncate a stopping time and pass to the limit, or sum stopped log likelihood increments). Data processing to this event gives

$$
C_{r_0}\Delta^2 E_{\theta^i}N_i\ \ge\ (1-\delta)\log(1/z_{\theta i})-\log 2.
$$

Here Bernoulli KL is bounded by the squared difference divided by the comparison variance, uniformly on the specified interval. Sum over $i$, average over $\theta$, and relabel $\theta^i$ on the left. Jensen's inequality on the right gives $d[(1-\delta)\log(d/\delta)-\log2]$. Some instance therefore requires the displayed order, including against adaptive designs.

The proof also gives a sharp heterogeneous-margin bound. For specified $\Delta_i$ in the same interior regime, let $w_i=\Delta_i^{-2}$ and $W=\sum_i w_i$. The minimax cost is $\Theta_{r_0}(\sum_i w_i\log[W/(\delta w_i)])$. Allocate upper-bound error $\delta w_i/W$ to step $i$. In the lower bound multiply each neighbor inequality by $w_i$ to cancel $\Delta_i^2$ on the left. For each truth the minimum of $\sum_i w_i\log(1/z_i)$ under $\sum_i z_i\le\delta$ is attained at $z_i=\delta w_i/W$, giving the same order.

For marginal error $\delta$ per step the logarithm is $\log(1/\delta)$, by individual tests and the binary change-of-law bound summed under a fixed truth. Without a margin the worst-case cost is unbounded even for one step. At equality, uniform correctness on both sides with almost-sure finite stopping there is impossible: any high-probability, finite-time decision in favor of equality or above persists under sufficiently close means below the threshold by continuity of finite transcripts.

A known response calibration $g+\beta p_i$ changes the observable margin to $\beta\Delta$ for $\beta>0$, with the matching interior lower bound when the calibrated means stay away from zero and one. Merely having an earlier-atom anchor does not control its other requirements. If only a composite success with mean $p_1p_2$ is observed, swapping a high and low recall preserves the observation law and reverses the placement labels. Additional probes, a calibrated joint law or separate step scoring are then essential. The cost above counts single-step observations. A learner supplying a full scored vector has a different per-experiment cost. Mean recall also differs from the fraction of learners whose *individual* recall exceeds a cutoff. A single Bernoulli probe per fresh learner identifies only the former.

For a general placement bank, group the admissible vectors of observable probe laws by the threshold label $B=\{i:p_i\ge r_0\}$. Two different labels with identical observable laws cannot be separated by any adaptive placement policy. In the separated compact finite-outcome model of R1, use these groups as its report sets. The same pilot and verification design is optimal to first order, with cost $\log(1/\delta)/I(p)$ at a world with probe laws $p$. This prices both composite probes and probes scoring several steps at once. As a simple instance of the latter, suppose one fresh learner yields an entire scored step vector. With the common margin and independent learners, $O(\Delta^{-2}\log(d/\delta))$ learners suffice even with correlated scores within a learner. Independent score coordinates give a matching worst-case lower bound. The neighbor proof above now uses the full trial count for each changed coordinate, since only that coordinate changes its one-trial law. The distinction between learners and scored step observations can thus cost a factor of $d$.

### A common base for a heterogeneous population

Let $K_i(x)$ indicate that learner $x$ knows step $i$ under the specified individual criterion. Write $t_i(x)\ge0$ for the excess cost of teaching a known step and $o_i(x)\ge0$ for the excess cost of omitting an unknown step, relative to that learner's own correct placement. Under additive losses, with any joint population law, put $T_i=E[t_iK_i]$, $O_i=E[o_i(1-K_i)]$. A step belongs to an optimal common $B$ exactly when $O_i<T_i$, with ties free. The exact excess population cost is $\sum_i\min(T_i,O_i)$, by minimizing the two possible expected charges independently for each step. For constant positive charges and known fraction $\pi_i$, include the step when $\pi_i\ge o_i/(t_i+o_i)$, choosing inclusion on ties. If the personalized baseline is $C_*>0$ in expectation, the exact total-cost ratio is $1+\sum_i\min(T_i,O_i)/C_*$. It is unbounded: one balanced known/unknown step with both mistake costs $M$ and a unit baseline gives $1+M/2$. With a zero baseline only the additive price is meaningful. If graph construction, accessibility repair or retries couple steps, use the actual total loss $C(B,x)$ and minimize $E C(B,x)$ over allowed common repertoires. The corresponding oracle cost is $E\min_B C(B,x)$. Neither the common optimizer nor its price follows from placement frequencies alone without these losses and the population objective.

## R5. Repairing accessibility

Take finite, explicitly listed families, counting each distinct set once. Write $r=\varnothing$, and suppose the bank has at least one required state. An accessible completion must contain $r$. If $r\notin\mathcal R$, no rooted curriculum exists, even with leaps, unless a free external starting state is explicitly supplied. Under that convention adjoin a virtual $r$ as a zero-cost starting vertex, allow its outgoing arcs under the chosen unit or leap rule, and charge no authored problem for it. If $r\in\mathcal R\setminus\mathcal F$, include it and charge its one compulsory addition. Below put it among the terminals and add that fixed charge to the computed optimum. An empty bank needs no repair.

**Feasibility and cost.** Make the directed graph on $\mathcal R$ with arcs $X\to Y$ when $X\subset Y$ and $|Y\setminus X|=1$. A repair exists exactly when every terminal in $\mathcal F$ is reachable from $r$. Necessity follows by reversing the finite deletion chains. For sufficiency take the union of one path to each terminal. The reachable vertices are themselves the largest accessible subfamily of $\mathcal R$. Enumerating the immediate subsets of each state and looking them up in a dictionary constructs the graph with $O(\sum_{Y\in\mathcal R}|Y|)$ set lookups. Marking reachable vertices also supplies either the supporting paths or a closed reachable region excluding an unreachable terminal.

A smallest repair is a rooted directed Steiner arborescence minimizing the number of optional vertices. Entering a terminal costs zero and entering any other vertex costs one. A feasible family yields an arborescence by choosing a single parent for every nonroot vertex. Conversely, the vertices of any tree reaching all terminals form a repair. For a polynomial approximation, take a shortest path from $r$ to each terminal with these entry costs, and output their union. Each path costs at most the optimal total repair. This is a $t$-approximation with $t$ the number of terminals that need a positive-cost path. If $t=0$ it is exact. Free terminal paths can still be included. Overlaps are charged only once. The same edge-cost reduction also permits an $O(k^\epsilon)$ approximation in polynomial time for every fixed $\epsilon>0$, where $k$ is the number of nonroot terminals, by the [directed Steiner algorithm of Charikar et al.](https://chekuri.cs.illinois.edu/papers/dir-steiner-talg.pdf)

### Hardness for union-closed families

The decision problem is NP-complete even when the allowed family is explicitly listed, accessible and union-closed. Reduce from deciding whether a simple graph's edges partition into triangles, NP-complete by [Holyer's edge-partition theorem](https://epubs.siam.org/doi/10.1137/0210054). Use vertex set $[n]$, padding with isolated vertices to $n\ge5$. Write $[j]=\{1,\ldots,j\}$ and allow all sets of the form $[j]\setminus C$ with $0\le j\le n$ and $|C|\le4$. This gives $O(n^5)$ listed states. A union misses at most four elements of the longer prefix, so it is allowed. Deleting the largest present element gives another allowed state, by truncating the prefix. Require every allowed state of size at most $n-4$, along with $[n]\setminus\{i,j\}$ for every graph edge $ij$. The required bottom ranks are already accessible.

The immediate predecessors of an edge terminal have complements of size three. All such states are optional, and each has a required predecessor of size $n-4$. A triple can support precisely those edge terminals whose two endpoints belong to it. Thus the optimum equals the minimum number of vertex triples that together cover all graph edges. Each triple covers at most three edges. A budget of $\lfloor|E|/3\rfloor$ succeeds exactly when the edges partition into triangles, including when divisibility fails. All required and allowed lists have polynomial size and a proposed repair is verified by immediate predecessor tests. This proves the claim. Union closure can guarantee the availability of many paths, while the choice of which paths to share still encodes a hard optimization.

### Minimum total leap

Specify which transitions are paid for. For the accessibility objective, charge a selected teaching transition once even if several later states reuse it. On the same vertex set allow every arc $X\to Y$ with $X\subsetneq Y$, giving it cost $c(X,Y)=0$ for one addition and $|Y\setminus X|$ for a larger addition. Prescribed nonnegative step costs may replace this function. Then the minimum total leap size is exactly the minimum rooted directed Steiner tree cost on this acyclic graph. Indeed any teaching network contains an arborescence reaching all its vertices by choosing a parent for each, at no larger cost. Each such arborescence is a valid teaching network. A zero optimum for the displayed costs is precisely the unit-reachability test above. Optional state costs can be added on entry, or used as a secondary tie-break. Charging separately per learner trajectory instead requires trajectory frequencies. For independent terminal paths with separately charged traversals, sum their individually shortest-path costs with the supplied weights.

Here is an exact algorithm for both tree objectives. Number the nonroot required terminals $1,\ldots,k$. Let $D(v,S)$ be the minimum cost of a tree rooted at $v$ reaching at least the terminals in $S$. Take $D(v,\varnothing)=0$ and $D(v,\{v\})=0$ when $v$ is a terminal (identify its name with its index). Otherwise use the minimum of

$$
\min_{\varnothing\ne A\subsetneq S}\{D(v,A)+D(v,S\setminus A)\},\qquad
\min_{v\to u}\{c(v,u)+D(u,S)\}.
$$

Use $+\infty$ for a missing choice, process smaller subsets first and vertices in reverse inclusion order for each subset. At the root of a pruned optimal tree there is either a required root terminal which can be split off at zero cost, one outgoing arc carrying all remaining terminals, or at least two child branches dividing the required terminals.

These cases give a candidate costing at most the optimum. Conversely a union of two witnesses, or an arc and one witness, gives a feasible network of at most their stated cost. Thus the recurrence is exact. It uses $O(3^k|\mathcal R|+2^k|E_{\rm arc}|)$ arithmetic operations and $O(2^k|\mathcal R|)$ space. Stored choices recover the teaching transitions.

### When every interval matters

Accessibility asks for *some* path into each state. In the example $\varnothing,a,ab,c,abc$ every state already has such a unit path. Its accessibility repair and total leap cost above are both zero. If teaching must support progression from $c$ to $abc$, that interval costs a two-atom leap until $ac$ or $bc$ is available. For a fixed finite family the all-interval condition is exactly that every inclusion cover has difference one. Necessity is immediate, and any saturated chain proves sufficiency. For a union-closed accessible family, take a unit chain from the root to $Y$, union every member with $X\subseteq Y$, and discard repetitions to get a unit chain from $X$ to $Y$. A minimum accessible subfamily need not inherit union closure.

If the objective charges *every* nonunit cover of the completed family, its exact optimum is obtained by enumerating $\mathcal F\subseteq H\subseteq\mathcal R$ containing the root, constructing each inclusion cover relation, and minimizing the sum of the specified cover costs. Every admissible completion occurs in this enumeration. If only prescribed endpoint intervals require paths, enforce those paths instead. These objectives charge different transitions even on the five-state example.

## R6. Certifying that no problem separates two steps

A logical certificate quantifies over every admissible problem and its chosen trace. A sampling certificate quantifies over the distribution of the generator. They answer different questions when practice exercises are allowed outside the target distribution.

### Production-use witnesses in a context-free grammar

Treat productions as named alternatives, even when two right-hand sides print identically. A problem here is a finite complete derivation tree from the start symbol, or an input paired with that tree. To seek a tree using production $a$ but avoiding $b$, suppress $b$ and perform two passes.

1. Compute the productive nonterminals by least fixed point. A rule makes its left side productive as soon as every nonterminal occurrence on its right side is productive. Terminal-only and empty productions start the computation.
2. Keep only rules whose right-side nonterminals are productive. From a productive start, traverse these rules to find the reachable left sides. A witness exists exactly when $a$ survives and its left side is reachable. Repeat with $a,b$ exchanged for ordinary symmetric separability.

**Proof and certificates.** Induction on derivation height proves the first pass exact. A complete tree containing $a$ gives a reachable spine to it through productive rules. Conversely, attach the rule $a$ at the end of such a spine and fill every remaining subtree with a productivity witness. Record the first rule justifying each productive mark, its rank, and reachability predecessor pointers. These give a compressed positive certificate whose expansion is an actual worked example. A doubling grammar can require an exponentially long terminal string, so linear time refers to the decision and compressed certificate.

For a negative certificate give a set of productive marks closed under the first propagation and a set of reachable marks closed under the second, including the start whenever it lies in the proposed productive set, with $a$ unusable by the resulting tests. Such closed supersets contain the true least sets (for productivity, then reachability), which proves absence. One needs both directions to certify inseparability.

Occurrence counters and reverse lists process each grammar symbol occurrence a constant number of times. Thus the test for one pair takes $O(|G|)$ time and space in explicit grammar length, including long productions. Running one exclusion pass per production yields all directed absence implications in $O(|\mathrm{Prod}|\,|G|)$ time.

Under logspace reductions even one-pair separability is P-complete. For a monotone Boolean circuit, use one nonterminal per gate. A true input has a terminal production, a false input has none. An AND gate expands to its two inputs together, and an OR gate has a choice of the two inputs. The output nonterminal is productive exactly for a true circuit. Give the start the alternatives $A B$ and $A O$ for output $O$. Give fresh $A,B$ one terminal production apiece, marked $a,b$ respectively. Both marks always occur on the first alternative. Only a productive output permits $a$ alone, so separating the marks decides circuit value even for marks present in the target vocabulary. Membership in P follows from the two passes. This construction also explains the dependence on *derivations*. An ambiguous grammar with an external evaluator that selects a single parse per string needs that evaluator's restrictions included before declaring a separator.

### Value-dependent traces

For any effectively specified trace language, intersect with the finite-state test “$a$ occurs and $b$ never occurs,” then decide emptiness, and check the reverse direction. Conversely, in a formalism admitting a fresh start choice and marked leaves, nonemptiness reduces to separability by the same two-branch construction. One branch always emits both marks, and the other emits just the first mark when the original instance has a successful derivation. This gives an exact boundary for classes closed effectively under such marking and finite-state restriction. The phrase “attribute grammar” by itself imposes no common decision complexity. Here are explicit cases, including tests on digits and signs.

| Allowed information | Decision cost for existence of a separator |
|---|---|
| Finite summaries with explicitly listed locally consistent parent/child tuples | Linear in the expanded table, P-complete in general |
| Polynomial-bit finite summaries with succinct circuit guards and bounded rule arity | EXPTIME-complete |
| Context-free traces with one final existential Presburger condition on occurrence counts | NP-complete with binary constants |
| Unbounded integer attributes passed between steps with two counters, unit updates and zero tests | Undecidable, even for solvers that halt on every finite fuel input |

For the first row, label each nonterminal copy by its full interface valuation, including any inherited and synthesized fields. For each locally allowed tuple make a production on these copies. Root restrictions select the start valuations. Internal edges must agree on the entire interface, so compatible labelled trees project to exactly the legal traces. Keep the original production identity on all copies and exclude or mark the whole group at once. The base CFG lower bound already applies to singleton domains. A sign or digit abstraction is valid when transitions, observations and compatibility are exact on its classes. For example, checking a lexical regular condition using a given $s$-state automaton on the yield of a binary grammar uses entry/exit state pairs and at most $O(|G|s^3)$ productions. An overapproximation can prove absence if even it has no witness. Its apparent witnesses require concretization.

For succinct summaries, enumerating the polynomial-bit tuples incurs at most single exponential time for bounded arity.

For hardness use a summary encoding one configuration of an alternating polynomial-space machine. An existential production selects one legal successor. A binary universal production requires both successors to have accepting subtrees. Only accepting configurations may terminate. Local circuits check each transition, and the root valuation fixes the input. Finite productive trees are exactly finite accepting computation trees. Use the two-branch marking construction at the root. This realizes the alternating-polynomial-space characterization of exponential time. [Chandra, Kozen and Stockmeyer, *Alternation*](https://doi.org/10.1145/322234.322243)

For the arithmetic row, output an extra terminal tag each time a production is used. Project to tag counts and conjoin the guard with count of $a$ positive and count of $b$ zero. The Parikh image of a CFG has a polynomial-size existential Presburger description computable in polynomial time. Satisfiability of the combined formula is in NP.

For hardness let each variable production choose whether to emit a tag of count zero or one, and let the final guard require a given CNF formula of these bits (each clause is a linear inequality). Permit an unconditional fallback emitting both marks, and require the formula on the branch emitting only the first mark. Separability then decides SAT. These are global tests on a completed trace. Local arithmetic tests with unbounded intermediate values can have much greater power. [Verma, Seidl and Schwentick, *On the Complexity of Equational Horn Clauses*](https://www2.in.tum.de/bib/files/Verma05Complexity.pdf)

For undecidability take input $1^n$, initialize a fixed two-counter machine and simulate at most $n$ instructions, emitting $a$ in every trace and also $b$ unless the machine halts in that budget. Add a fallback input that emits both marks. Processing every finite input terminates, while some input separates $a,b$ exactly when the machine ever halts. For computably enumerable finite inputs and computably checked finite witnesses, existence is semidecidable by dovetailing. The reduction gives recursively enumerable completeness of existence and the corresponding co-recursively enumerable completeness of universal inseparability. Even simple sign tests on counters that can grow without bound can implement the zero branch. [Dudenhefner, *Certified Decision Procedures for Two-Counter Machines*](https://doi.org/10.4230/LIPIcs.FSCD.2022.16)

### What zero sightings certify

Fix a generator law $P$, independent draws and correctly recorded step occurrences. For each of $J$ prespecified pairs let $p_j=P(\text{exactly one occurs})$. All $J$ may be examined on the same $N$ traces. For $0<\varepsilon,\delta<1$,

$$
P\{\exists j:p_j>\varepsilon\text{ and pair }j\text{ has no witness}\}
 \le J(1-\varepsilon)^N.
$$

Thus $N\ge\lceil\log(J/\delta)/[-\log(1-\varepsilon)]\rceil$ suffices. Equivalently a zero count gives the simultaneous upper bound $1-(\delta/J)^{1/N}$. The proof takes the exact no-hit probability for each pair and a union bound. Simultaneity permits choosing which of these pairs to discuss after examining the sample. Countably many prespecified pairs can use budgets $\delta_j>0$ summing to $\delta$ and pair-specific bounds. A growing, unpenalized family selected from the data has no such guarantee in general.

The finite-class order is sharp for the rule certifying all unseen pairs. Use $J$ designated pairs, with each pair’s separator bit an independent Bernoulli with probability $p>\varepsilon$ on each draw. Finite traces encode these bits, for instance by including a common member of each pair and omitting its partner when its bit fires. The chance of at least one erroneous certificate is exactly $1-[1-(1-p)^N]^J$. Let $p$ decrease to $\varepsilon$. Requiring this error at most $\delta$ forces $N\ge \log(1/[1-(1-\delta)^{1/J}])/[-\log(1-\varepsilon)]$, matching the upper order for $\delta\le1/2$. With $s$ candidate steps and all pairs considered, $\lfloor s/2\rfloor$ independent pairs already give the same logarithmic order as $J={s\choose2}$. One can always abstain instead of issuing a certificate.

A sampling policy can also be adaptive if, *conditional on every preceding history*, each target pair of mass above $\varepsilon$ has witness probability at least $q>0$ on each new draw. Iterating the conditional no-hit bound gives $J(1-q)^N$. For example, an exploration component of weight $\lambda$ drawing from $P$ ensures $q\ge\lambda\varepsilon$. Reusing one dependent trace $N$ times need not improve confidence at all. If every possible separator has generator mass at least $p_{\min}>0$, substituting that floor yields a high-confidence decision about existence. Without such a promise, an arbitrarily rare exercise defeats any fixed sample budget for exact equality. A generator omitting off-domain exercises can never certify their absence from $\mathcal Q$.

## R7. From a rejected graph to a particular repair

**Smallest repair is a model-selection criterion.** A transfer matrix identifies the minimum-edit repaired incidence exactly when its fibre at the first feasible edit distance has one member. A unique incidence can have several shortest edit scripts. Statistically, the cost of recovery depends on separation from *other repairs* as well as separation from the rejected graph. Even with a single missing, uniquely identifiable atom, one informative cell can reject the proposal while localizing the atom requires order $n\log(n/\delta)$ measurements at fixed gain.

### Exact edits and ambiguity

Use the following unit edit costs. An addition enlarges an existing column support by any nonempty set of previously absent rows, or introduces a new nonempty column when the atom itself is missing. A removal contracts an existing support by any nonempty subset, dropping an empty column. A split replaces one support by the blocks of a nontrivial partition. A merge replaces two supports by their union. Represent each resulting incidence by its distinct nonempty supports with free aggregate gains at least $g_*$, as in R1. Edits concern the incidence on the measured bank. A missing production name or an edit to individual text spans needs external labels. Charging per changed occurrence gives a different distance and uses the same search with the specified costs.

Let $d(F)$ be directed shortest-path distance from the proposal in this edit graph. Enumerate by breadth-first search on the finite state space of families of nonempty subsets of rows, canonicalizing repeated states. For each reached $F$, test $T\in C_F$ by the gain-feasibility LP in R1 (also check symmetry for full directed data). Return **all** feasible families of the first feasible distance. Exhaustion certifies incompatibility with this model. This procedure can be exponential or worse in bank size. It searches over structures, while each individual feasibility test is linear programming. Its correctness follows from breadth-first layering and exact equivalence between feasible weights and the observed entries. A single feasible support on that layer is necessary and sufficient for a unique repaired incidence.

A unique *script* additionally requires only one shortest labeled path to that support, counting different edit operations even when their endpoints agree. Predecessor lists in the search decide this too. Independent edits can occur in either order. Even a unique one-edit target may be explained by moving occurrences of an old unit or by a named pedagogical story beyond the measured supports.

Nonuniqueness can occur at edit distance one after strict rejection. On rows $1,2,3$, propose the supports $13,23,1,2,3$, where $13$ denotes $\{1,3\}$. Give each weight $2g_*$ and add $12$ of weight $g_*$. The resulting $T$ has $T_{12}=g_*$ where the proposal always gives zero. Another one-edit fit adds $123$ with weight $g_*$, gives $13,23$ each $g_*$, and gives the three singletons each $3g_*$. The equality is the entrywise identity

$$
G_{12}+G_{13}+G_{23}=G_{123}+G_1+G_2+G_3.
$$

No additional measurement of this transfer bank distinguishes these two fits. Under the R1 recall construction with atom-specific idle recall $e^{-x_S}$ and exercised recall one, identical $T$ also gives identical raw probabilities because the log idle product is $-T_{qq}$.

**Anchored diagnostics.** If the true reduced support is hierarchically anchored, the blind peeling theorem of note 18 identifies it among all positive reduced supports. The exact edit search then measures its distance and identifies all shortest scripts.

For a known atom $a$ with an unchanged pure anchor $i$, $T_{iq}$ is $\gamma_a$ precisely on its support and zero elsewhere. This recovers all omitted memberships of that known unit with one row of transfers.

For an *entirely missing* column, suppose instead that each old atom retains a known pure anchor $i_a$ untouched by the missing atom and all old incidences stay fixed. Set $\gamma_a=T_{i_ai_a}$ and subtract their known Gram contribution. Under the one-new-column promise, the residual must equal $\gamma 1_S1_S^\top$ for nonempty $S$ and $\gamma\ge g_*$. Its positive diagonals give $S$, one of them gives $\gamma$, and all entries check the promise. These are necessary and sufficient residual tests under the stated restrictions. If the one-new-column premise is guaranteed and a simultaneous error bound is $\varepsilon$, estimating the old gains from the anchor diagonals and forming the residual diagonals gives error at most $(1+\max_q |A_{\rm old}(q)|)\varepsilon$. Threshold at $g_*/2$ when this bound is smaller. The diagonals suffice for localization under the promise. Testing the premise against unrestricted alternatives can require the other cells.

### Sampling and adaptive localization

Suppose exact $T$ has a unique minimum repair $F_*$ of distance $d_*$. Define a gap in the measured entries by

$$
\Delta_{\rm edit}(T)=
\min_{\substack{F\ne F_*\\d(F)\le d_*}}\operatorname{dist}_\infty(T,C_F),
$$

where the empty minimum is infinity and cones are projected onto the bank menu when needed. Each cone is closed polyhedral, so the finite minimum is positive. With $\|\widehat T-T\|_\infty\le e$ and $2e<\Delta_{\rm edit}(T)$, search the first layer containing fits at distance at most $e$ from $\widehat T$. It returns just $F_*$, since that fit is within $e$ and every competitor at its own or a lower layer is farther than $e$. The distance is an LP with one absolute-error bound per entry.

For a supplied lower bound $\Delta$ on the gap, the R1 calibrated experiment costs $O_b(|E|\Delta^{-2}\log(|E|/\delta))$ for the simultaneous box at fixed strata. Rejection alone uses distance to the proposal and has the corresponding bound with that gap. Costs for optimizing the measured cells can differ much more than these whole-bank bounds suggest.

For uniform *sequential* localization, specify the admissible worlds (e.g. an edit budget, gain/calibration bounds and a separation promise). Label each world by its minimum-repair report, or by the entire tied set if ties are to be reported. Apply R1's stopped KL lower bound and maximizing allocation to these labels. In a pilot estimate feasible arm laws. A verification batch measures the actions with the specified weights and compares likelihood against every law with a different repair report. Its first-order cost is $\log(1/\delta)/I_{\rm repair}(p)$ on the separated compact model in R1. The finite-horizon tree program there gives the exact fixed-confidence variational optimum. Under the same model a coarser rejection report removes constraints from the inner minimum, so $I_{\rm reject}(p)\ge I_{\rm repair}(p)$ for an alternative when both tasks include the proposal. After independent rejection, localization can instead use a family conditioned on the trusted alternative promise.

Local uniqueness of the smallest edit at one exact $T$ is not itself a uniformly valid sequential stopping rule. Other admissible worlds can have different reports arbitrarily close, including worlds with more expensive minimum repairs. In that case a finite uniform worst-case cost is impossible by the two-point inequality. The fixed precision guarantee above states exactly where the cheaper-layer gap suffices.

### A sharp rejection–localization separation

Start with an empty incidence and rows $0,1,\ldots,n$. The alternatives add one atom of gain $g_*$ whose support contains row $0$ and an arbitrary subset of the other $n$ rows. The supported rows have pure anchors, and the support is uniquely determined by its diagonals. A positive representation of this rank-one $T$ can only have columns parallel to $1_S$, since its range is the span of its positive-weight columns. Thus each alternative truly has a unique minimum repaired incidence. In the R1 bounded-interior experiment at small $g_*$ the minimax costs are

$$
\Theta\bigl(g_*^{-2}\log(1/\delta)\bigr)\quad\text{for rejection},\qquad
\Theta\bigl(n g_*^{-2}\log(n/\delta)\bigr)\quad\text{for localization}
$$

for $n\ge1$, $0<\delta\le1/4$. Rejection measures cell $(0,0)$, and a two-world stopped KL test gives its lower bound. For localization, query $(0,j)$ for each $j$ and threshold at $g_*/2$, with error $\delta/n$ per bit. If rejection is included, allocate a constant fraction of $\delta$ to checking $(0,0)$.

For the lower bound give the atom idle recall $e^{-g_*}$ and exercised recall one, with zero guessing and slip $1/4$. Write $h\in\{0,1\}^n$ for membership and $h^j$ for the neighbor that flips bit $j$. The law of a practice/probe pair can depend only on the two membership bits at its endpoints. A control needs only the probe. Each action has KL at most $C g_*^2$ under a single flip. For uniformly chosen $(h,j)$ the mean under $h^j$ of $\Pr_{h^j}(\widehat h=h)$ is at most $\delta/n$, since for a fixed neighbor world its $n$ distinct wrong-output events share total error $\delta$. Under $h$ the corresponding correct-output event has probability at least $1-\delta$. Sum the stopped KL inequalities over $j$ and average over $h$. Joint convexity of binary KL yields

$$
2C g_*^2\,\mathbb E_h\mathbb E_{p_h} N
 \ \ge\ n\,\operatorname{kl}(1-\delta,\delta/n).
$$

This proves the matching lower bound even for adaptive experiment choice and a promised prior rejection. With only one possible repair, the rejection decision already supplies the repair under that promise. Both extremes are compatible with the same edit vocabulary.
