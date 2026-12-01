# Average reward under monotone memory and lesson laws

Research note for the [realistic-laws questions](06-open-problem-realistic-laws.md). Rewards are collected before the day's action. A review today produces age zero tomorrow. A skill which has never been learned contributes zero. A feasible review task resets the age of each learned skill it covers, even after an unsuccessful retrieval.

**Results.** On the explicit positive stability grids of 04, reviews alone admit a constant-factor policy with polynomial time per decision and unrestricted startup. Approximating its numerical benchmark offline is NP-hard, and the local stationary occupation LP has unbounded gap even under a fixed law with $s/2\le z_-\le s=z_+$. A bounded lifetime stability range gives a separate policy that starts reviewing immediately. For lessons, allowing a smooth prerequisite gate to vanish at positive recalls destroys every constant-factor guarantee unless NP = RP. Strictly positive gates give a tractable boundary. For capped FSRS at difficulty one, **25,000 days of stability still admit a strictly optimal review at a younger age and a strictly optimal rest at an older age at the same price**. At least one fixed state remains strictly active at arbitrarily high prices. This rules out a finite Whittle index with a due-age threshold throughout any region starting at a few days. At difficulty ten a strict price reversal occurs at some positive age and some stability in $[115000,162000]$. This also disproves weak nesting of passive sets for vanishing-discount action selection. [Proof and gain certificates](#strict-price-reversal-at-large-stability)

## Lessons can impose a deadline even with fixed stability

**Theorem.** Under R1–R4, a polynomial-time policy guaranteeing any fixed positive fraction of optimal average reward would imply NP = RP. This holds with unit values, budget one, a common fixed stability law, and coordinatewise nondecreasing prerequisite functions that are 1-Lipschitz even in the sup norm. It holds with continuously differentiable, indeed smooth, functions as well.

**Construction.** Start with a Set Cover decision instance on a nonempty universe, with sets indexed by $i=1,\dots,m$ and $1\le k\le m$. Elements in no set can be rejected directly. Give each set a learned skill with initial age $4s$ and stability $s=4k$. Give $k+2$ additional learned skills initial age zero and stability $k$. These serve as clocks. Each learned skill has a unit-cost singleton review. Use $f(x)=1/(1+x)$ and $z_+=z_-=s$ throughout. There are no tasks containing more than one set or clock skill.

Give a new skill a unit-cost lesson with all set and clock skills as parents. Write $r_i$ and $b_j$ for their recalls. Let $q=f((k+1)/k)$, and $[x]_+=\max(0,x)$. Its success probability is

$$
\phi=\min\left\{\min_i r_i,\ [\min_j b_j-q]_+,\
   \min_{a\in\text{universe}}[\max_{i:\,a\in S_i} r_i-1/2]_+\right\}.
$$

Each operation preserves monotonicity and the sup-norm Lipschitz bound one. The first term enforces the unlearned-parent condition for *every* set skill, including redundant sets. A clock at zero makes the second term zero.

On any date $t\ge k+1$, positive clock margin would require all $k+2$ clocks to have been reviewed in the previous $k+1$ dates. Each action can cover at most one. On dates $0\le t\le k$, every set skill with recall above $1/2$ must have been reviewed. At most $k$ distinct such sets are available. Thus **any attempt with positive probability identifies a valid cover from the preceding actions**. Conversely, given a cover of size at most $k$, review its sets in the first $k$ dates and leave the clocks alone. At date $k$, reviewed sets have recall at least $4/5$, and even untouched sets have recall at least $4/21$. The clock margin is
$$
\delta=1/2-k/(2k+1)=1/(4k+2).
$$
The lesson succeeds with probability at least $\delta$.

Attach $M$ unit-value children to the new skill, each with a unit-cost lesson of success probability equal to its parent's recall. Include an affordable review of the parent, and one affordable task covering all children. After acquiring the parent, review it immediately before each child attempt. Every such attempt succeeds at recall one. Once all children are learned, repeat the common review forever. On a yes instance the gain is therefore at least $M\delta$. Without parent acquisition the gain is at most $n_0=m+k+2$, the number of initially learned skills. No child's review can introduce an unlearned skill.

Fix a proposed ratio $\alpha>0$ and choose the polynomial integer $M\ge 4(n_0+1)/(\alpha\delta)$. If $P$ is the chance of acquiring the parent, the policy's gain is at most $n_0+(M+1)P$. Its guarantee on a yes instance forces $P\ge \alpha\delta/4$. Simulate through date $k$, and accept only on verifying an actual cover from the reviewed sets. On no instances acceptance is impossible. On yes instances a polynomial number of independent trials suffice. Only polynomial-length prefixes are used, including outcome simulation. Set Cover is NP-complete. [Karp, *Reducibility Among Combinatorial Problems*](https://www2.seas.gwu.edu/~simhaweb/champalg/tsp/papers/KarpOriginal.pdf)

All probabilities in the displayed construction are rational with polynomial bit length, so finite-precision sampling with polynomially small total error preserves the one-sided test (acceptance always checks a cover). No computation deferred to later dates can affect this conclusion.

**Smooth version.** Choose a fixed computable nondecreasing smooth step $H$, zero on $(-\infty,0]$ and one on $[1,\infty)$, with bounded derivative. For example normalize the integral of the standard smooth bump on $(0,1)$. For a set recall use the bit $H(4(r_i-1/2))$; for each clock use $H((b_j-q)/\delta)$. For an element use $H$ of the sum of its incident set bits. These element and clock bits all equal one along the cover schedule. If the gate is impossible, at least one is zero. Supply one more bit $H(8r_i)$ for each set skill, ensuring that an unlearned parent closes the gate. Combine all bits $a$ by $H(1-\sum_a(1-a))$. This is a smooth monotone function. The triangle and chain rules bound its sup-norm Lipschitz constant by a polynomial in the number of incidences, $m$, $k$, and $1/\delta$. Divide by an explicit polynomial upper bound on that constant (and at least one). The value on the cover schedule is still inverse polynomial. Scale $M$ accordingly. The reduction only simulates until a cover is seen: before then every lesson attempt on the gated skill necessarily fails, so evaluating a smooth real-valued gate to make a random decision is unnecessary.

**Marginal relaxation.** Initialize two learned skills at age one, give them stability one and separate singleton reviews, and give their child the gate $[\min(r_1,r_2)-1/2]_+$. Budget one makes positive success impossible at every date. Alternating the two reviews with a random choice of phase gives each parent recall one with probability $1/2$ on each date after startup. A relaxation retaining only the individual trajectories permits the two fresh events to coincide with probability $1/2$, giving apparent success probability $1/4$ per attempted date. To include a separate lesson day in the exact daily budget, use blocks of three dates: on the first choose one of the two parents uniformly for review, on the second attempt the lesson, and on the third rest. Use a uniformly random block phase for stationary marginals. On attempt dates the same incompatible coupling gives $1/4$. These optimistic trials can be repeated until the child is admitted, then its $M$ descendants can be acquired and reviewed together as above. The true reward is at most two. This is an unbounded multiplicative and additive **total reward** error at fixed Lipschitz constant and value ratio. The absolute error of any *single probability* is of course at most one. A relaxation that tests joint attainability of the prerequisites can detect this obstruction.

## A tractable lesson boundary at fixed stability

Suppose every affordable lesson has positive conditional probability whenever all its parents have positive recall, all reachable prerequisite skills have affordable reviews, and lessons introduce skills with specified fixed stabilities. Starting from the initially learned skills, take the DAG closure under affordable lessons. One can acquire this entire closure almost surely in finite time. In topological order, prepare each target by reviewing each distinct parent once in a fixed feasible sequence, then attempt the lesson. Parent ages at the attempt are uniformly bounded by the length of that sequence. Monotonicity and strict positivity give a fixed positive conditional success bound for every retry. There are finitely many targets. Finite random acquisition time does not affect the expected Cesàro reward, by bounded convergence. Giving the whole closure at time zero upper-bounds the true gain since fixed-stability reviews depend only on age and initial-age differences vanish in the average. Thus any fixed-stability review approximation on the closure transfers with its full factor. The preceding Set Cover reduction shows that permitting monotone Lipschitz gates with zeros at strictly positive recall vectors restores policy inapproximability, even on this fixed-stability class.

## A review policy with a bounded lifetime range

Suppose the fitted law or its invariant region certifies $b_u\le s_u\le Kb_u$ on all trajectories, with known positive $b_u$ and a common constant $K$. Per-review bounded growth alone does not give this bound. The following policy handles arbitrary task costs. It uses polynomial preprocessing and immediately starts drawing feasible daily actions. It gives a fraction $(1-1/\mathrm e)/(8\lceil K\rceil)$ of optimal average reward. The constants below allow a coarse finite LP; the exact frequency relaxation gives $(1-1/\mathrm e)/(2\lceil K\rceil)$. The result also supplies the review algorithm for the preceding fixed-stability lesson boundary.

For any fixed sequence of daily actions, compare a skill's cumulative recall with stability fixed respectively at $Kb_u$ and $b_u$. In a run of $d$ reward dates following a review, the sums are $\sum_{j<d}f(j/(Kb_u))$ and $\sum_{j<d}f(j/b_u)$. Grouping consecutive terms in blocks of $\lceil K\rceil$ bounds the former by $\lceil K\rceil$ times the latter. The same bound applies to an unfinished run. Before the first review the cumulative contribution is $o(T)$ uniformly in the action sequence, since $f(t/(Kb_u))\to0$. Actual recall lies below the higher comparison and above the lower one. This is pathwise, including for schedules chosen adaptively.

Discard individually unaffordable tasks and skills outside their union. Let $m$ be the number of remaining tasks, $W$ the total remaining value; the empty case gives zero. Repeating the heaviest single task earns at least $W/m$. Put
$$
 d_{u,l}=f((l-1)/b_u)-f(l/b_u),\quad
 x_u=\sum_{a\ni u} y_a,\quad
 L(y)=\sum_u v_u\sum_{l\ge1} d_{u,l}\min(1,lx_u).
$$
Here $a\ni u$ means the task exercises $u$. For fixed lower stabilities, recall after the initial transient equals the weighted sum, with weights $d_{u,l}$, of indicators that the preceding $l$ dates contain a hit. This follows by telescoping from $l=e+1$ onward, where $e$ is current age. On a finite horizon the union bound for a window in the time average gives at most $\min(1,lx_u)$ for the empirical mean task rates $y$ (ignore prehistory, whose average reward tends to zero). It also holds for expected counts by concavity. Therefore $\max L(y)$ over $0\le y_a\le1$, $c\cdot y\le B$, upper-bounds actual OPT divided by $\lceil K\rceil$.

For one feasible $y$, round within a day by moving any two fractional coordinates in opposite directions on their constant-cost line until one becomes integral. Draw a random endpoint with mean equal to the current point. For every skill, its avoidance product $\prod_{a\ni u}(1-y_a)$ is affine or concave on that line, so its expectation never increases. At most one coordinate remains fractional. Flip a fair coin: on one outcome take the integral selected tasks, on the other take the fractional singleton with probability its coordinate (take nothing when absent). The result is feasible on every outcome. Its hit probability is at least half of one minus the final avoidance product, in expectation at least $(1-e^{-x_u})/2$. Draw independently each day. By convexity of $t\mapsto t^l$, the probability of a hit in $l$ dates is at least $(1-e^{-lx_u})/2\ge (1-1/\mathrm e)\min(1,lx_u)/2$. The window identity therefore guarantees the asserted exact-relaxation fraction.

For a concrete polynomial LP, choose a dyadic cutoff $M$ with $W\max_u f(M/b_u)\le W/(4m)$. All powers and exponentials in the question have such a cutoff of polynomial **bit length** for binary rational $b_u$ and a fixed curve. In $1\le l\le M$, group by the largest power of two $h\le l$ and replace $l$ by $h$. This loses at most half the retained objective; each group's coefficient is a difference of two endpoint recalls. Introduce one variable bounded above by $1$ and $hx_u$ per group and skill. The optimum of the full relaxation is at least $W/m$, so the truncated, grouped LP obtains at least $3/8$ of it. For efficiently evaluable fixed curves, round the nonnegative coefficients down with total weighted error at most $W/(8m)$, using polynomially many bits. Maximizing that rational LP retains at least $1/4$ of the full objective. Combining the inequalities gives the stated factor. Rational endpoint rounding can use random bits in expected polynomial time; if a worst-case bit bound is desired, approximate each binary choice to total variation error $o(1/(mM))$ per date, and apply the window bound only through $M$, absorbing the arbitrarily small loss into the constant.

## A fixed law with irreversible losses

Both review constructions use the same fixed power curve $f(x)=(1+x)^{-2}$ and the same law. Set $A_0=2$, $A_{j+1}=A_j^8$. At integer age $e$, let $h(e)$ be the largest $A_i\le e$, or one if no such $A_i$ exists. Between consecutive integer ages interpolate linearly. Define

$$
z_+(s,e)=s,\qquad z_-(s,e)=\min\{s,\max\{s/2,h(e)\}\}.
$$

Both maps are nondecreasing in age and stability. At fixed age, the lapse map in log stability is the minimum or maximum of three maps of slope zero or one, hence is 1-Lipschitz. The multipliers satisfy $G=1$ and $1/2\le H\le1$. These formulas also satisfy M. Integer-day evaluations use rational arithmetic. The list of $A_i$ through the first one exceeding $e$ can be computed by repeated eighth powers in time polynomial in the bit length of $1+e$. The law has a fixed finite description. From initial stability $L=A_j$ only the finite grid of powers of two from one through $L$ is reachable. Stabilities can equivalently be tabulated with the lapse transitions constant in age from $L$ onward and the stated rational formula for recall at any age.

Start every component at stability and age $L=A_j$, for $j\ge1$, and write $b=A_{j-1}=L^{1/8}$. Call a review premature if its age is in $\{1,\ldots,L-1\}$. While stability exceeds $b$, each premature lapse strictly decreases it, at least to the next lower grid point. Each premature review has conditional lapse probability at least $1-f(1/L)>0$. Thus, almost surely, each component that stays above $b$ undergoes only finitely many premature reviews. Indeed the conditional probability of $k$ consecutive successes at successive such opportunities is at most $f(1/L)^k$, and only finitely many strictly decreasing steps are possible. With finitely many components there is almost surely a finite date after which every component still above $b$ and every component already at or below $b$ stays in its respective group, and no member of the former group has a premature review. This is a pathwise statement for arbitrary adaptive policies.

Take any subsequent window of $L$ action dates. The hits to any component in the upper group form a single contiguous run, possibly empty. Two runs would be separated by a review at positive age below $L$. Let $D$ be the set of distinct task labels used in the window, omitting days spent idle. A component hit by exactly one member of $D$ is uniquely covered by $D$. A hit component in the upper group incident to at least two members must appear in two consecutive, distinct tasks during its run. If $U$ bounds the weight uniquely covered by any label set, and $P$ bounds the weight in the intersection of any two distinct tasks, the weight of upper-group components hit in a window is at most $U+LP$.

If $C$ bounds the weight of one task, the long-run average reward is at most

$$
 (U+LP)\sum_{j\ge0}(1+j)^{-2}+C(1+b). \tag{1}
$$

To see this, partition past action dates backward from yesterday into blocks of $L$. A component last hit in block $j$, counting the newest as zero, has age at least $jL$ and stability at most $L$, so contributes at most $f(j)$ times its weight. Use the window bound on blocks entirely after the random transient. For the lower group, the cohort last hit $a$ days before yesterday has weight at most $C$ and contributes at most $C f(a/b)$. The sum over $a\ge0$ is at most $C(1+b)$ by the integral test. For each fixed instance, components whose last hit predates the counted blocks, including any never reviewed, have total reward tending to zero as the number of complete post-transient blocks tends to infinity. Thus (1) bounds the pathwise limsup of per-date rewards and their Cesàro averages. Those averages are bounded by total component weight. Reverse Fatou gives the same bound on the limsup of their expectations, hence on R3.

## The stationary LP has no constant gap

Use $L$ unit-cost tasks with budget one. For each dyadic $d\in\{1,2,4,\ldots,\sqrt L\}$, include a component for every $d$-subset of the task labels. That subset lists the tasks that exercise the component. Each layer has total value one, distributed equally. There are $J=1+\log_2(\sqrt L)$ layers. These are finite explicitly listable inputs with rational values, and $J$ grows without bound.

The LP can choose a uniform task each day, with exact local exercise marginals $d/L$. One local recurrent schedule reviews every $L+1$ days, when age is $L$, and another reviews daily. Both are safe at stability $L$ and attainable from the stated initial state. Mix their occupation measures to obtain rate $d/L\in[1/(L+1),1]$. Each reward is at least $f(1)=1/4$, so the stationary LP is at least $J/4$. The average couplings hold even if the task marginals must arise from a distribution over feasible daily actions and component exercise rates must equal their induced union probabilities.

For the pathwise upper bound, one task has weight $C=\sum_d d/L\le2/\sqrt L$. A distinct pair has intersection weight $P=\sum_d d(d-1)/(L(L-1))\le 4/[3(L-1)]$. For a selection of $m$ distinct labels, the uniquely covered fraction of layer $d$ is $m\binom{L-m}{d-1}/\binom{L}{d}$. For $m,d\ge2$ this is at most

$$
 x\exp[-(m-1)(d-1)/(L-1)]\le x e^{-x/4},\qquad x=md/L,
$$

by sampling without replacement conditional on one distinguished label being hit. Terms with $x\le1$ sum to at most two since $x$ doubles between layers. For $x>1$ there is at most one term in each interval $[2^i,2^{i+1})$, $i\ge0$. Their sum is at most $\sum_{i\ge0}2^{i+1}\exp(-2^i/4)<\infty$. The layer $d=1$ contributes at most one. For $m=0$ the total is zero and for $m=1$ it is $C$. This supplies an absolute $U$. In (1), $LP$ and $C(1+b)$ are also bounded independently of $L$. Thus the optimal reward stays bounded while the LP diverges, with one common law even as the instances grow.

For any other fixed strictly decreasing recall curve with limit zero, the same LP gap follows without summability. For integer $k\ge1$ the upper-group weight seen in the last $kL$ days is at most $k(U+LP)$, and the remaining upper-group reward is at most $J f(k)$. The lower-group weight seen in the last $\lceil kb\rceil$ days is at most $\lceil kb\rceil C$, and the rest earns at most $J f(k)$. Divide by $J$, let $L\to\infty$ along the displayed sequence, then let $k\to\infty$. The LP still earns at least $J f(1)$. In particular the gap also holds for the power exponent $1/2$ used in FSRS, with the lapse law above.

## The numerical optimal reward is hard to approximate

In Unique Coverage, choose any subcollection of $m$ base sets to maximize the number $M$ of base elements covered exactly once. Write $n$ for the number of base elements. Equivalently, select labels from $[m]$ so that as many of the $n$ interest lists as possible contain exactly one selected label. Assume $n,m\ge1$ and $M\ge1$, as inputs with no incidences are immediate.

Choose $L$ as the first $A_j\ge(8mn)^4$. Then $L\le(8mn)^{32}$. Put $x=\lfloor L/(2m)\rfloor$, and choose a prime $x<r<2x$ by Bertrand's postulate and a polynomial-time search. In particular $L/(4m)<r\le L/m$ and $r>m$. Label base sets by distinct field elements $i\in\mathbb F_r$. For each base set make $r$ task labels $(i,c)$, $c\in\mathbb F_r$. For each base element $u$ make $r^2$ components $(u,a,b')$ indexed by $(a,b')\in\mathbb F_r^2$, with value $1/r^2$ each. When $u$ is in base set $i$, precisely one of its task labels hits $(u,a,b')$, namely $(i,ai+b')$. There are polynomially many tasks, components and explicit incidences. All values are equal and may be scaled to one. Use unit task costs, budget one, and the fixed law and initial state above.

**Lower bound.** Given any base selection, list all $r$ clones of each selected set once and pad with idle days to a cycle of length $L+1$, possible because $mr\le L$. Every component of a uniquely covered element is hit exactly once per cycle, initially at age at least $L$ and thereafter at age $L$. At stability $L$ both outcomes preserve $L$ at these ages. Its eventual recall is always at least $1/4$. Hence $\mathrm{OPT}\ge M/4$.

**Upper bound.** For any clone selection, put $p_i=\#\{\text{selected clones of }i\}/r$. For a fixed base element let $\mu$ be the sum of $p_i$ over its incident base sets. Under uniform $(a,b')$ the indicators of hits from its base sets are pairwise independent, since any two different affine evaluations $ai+b',aj+b'$ are jointly uniform. Their sum $X$ has expectation $\mu$ and variance at most $\mu$. Thus $\Pr(X=1)\le\min(\mu,1)$ always, and $\Pr(X=1)\le4/\mu$ for $\mu\ge2$ by Chebyshev.

Select a common random $t$ uniformly in $[0,1]$, then independently choose base sets with probabilities $tp_i$. For $t\mu\le1/2$, summing over the choice of a unique covering set and applying the union bound to other selected sets gives probability at least $t\mu(1-t\mu)\ge t\mu/2$ of unique coverage. Integrating to $\min(1,1/(2\mu))$ gives a lower bound of $\mu/4$ for $0<\mu\le1/2$ and $1/(16\mu)$ for $\mu\ge1/2$. The case $\mu=0$ contributes zero. Comparing on $(0,1/2]$, $[1/2,2]$, and $[2,\infty)$ shows $\Pr(X=1)$ is at most 64 times the base rounding probability. Sum over elements. Every base selection uniquely covers at most $M$, so the clone selection uniquely covers weight at most $U=64M$.

Distinct task labels from the same base set are disjoint. For distinct base sets, a given pair of labels hits at most one field pair per base element. Thus $P\le n/r^2$, and also $C\le n/r$ because a single affine evaluation hits $r$ field pairs. The choice of $L,r$ gives $LP\le16m^2n/L\le1$ and $C(1+L^{1/8})\le 8mn/L^{7/8}\le1$. From (1), using $\sum_{j\ge0}(1+j)^{-2}<2$, we conclude

$$
 M/4\ \le\ \mathrm{OPT}\ \le\ 2(64M+1)+1\ \le\ 131M.
$$

Guruswami and Lee prove a deterministic polynomial gap reduction for 1-in-$k$ Hitting Set, the interest-list formulation above with lists of size at most $k$. For arbitrarily large constant $k$, its soundness/completeness ratio is $O(1/\log k)$. Given any proposed uniform constant factor for computing the **numerical optimum**, choose a sufficiently large constant $k$ to absorb that factor and the transfer constant $4\cdot131$. The separated YES and NO values then distinguish the NP-hard promise. Thus no deterministic polynomial-time constant-factor approximation of the optimal average value exists unless P = NP. A bounded-error randomized value approximation would imply NP $\subseteq$ BPP. [Guruswami and Lee, Theorem 1.1 and §3.1](https://eccc.weizmann.ac.il/report/2015/155/download/)

This value reduction also rules out polynomially computed policies with polynomially evaluable constant-factor performance guarantees that distinguish the promise. A policy represented only by a polynomial-time next-action rule can have an unbounded transient before its average emerges. In this reduction it can enumerate base selections one per idle day, then use the maximizing cycle. The finite search costs zero average reward and yields a constant-factor policy on these inputs. A hardness conclusion for that broader policy representation needs a separate argument.

## A finite-grid average policy with unrestricted startup time

**Theorem.** Assume the positive stability grid is finite, listed and closed under both updates at every integer age. Use the review model of 04, including observed conditionally independent outcomes, a finite list of tasks, a rest action, `z₊ ≥ s ≥ z₋`, R1, and a fixed nonincreasing, strictly positive forgetting curve with `f(0)=1`, `f(x)<1` for `x>0` and `f(x)→0`. The fixed power and exponential curves qualify. Values and initial grid states are given. The successor grid labels at finite ages are computable, and values and recall probabilities are uniformly computable to arbitrary precision. All claims below allow shared tasks and arbitrary feasible daily task sets. Skills with no feasible incident task contribute zero long-run reward and can be ignored.

For every fixed `0<ε<1` there is a randomized policy earning at least `(1−ε) OPT/2`. If the maximum success successor of each grid point over integer ages is effectively supplied, the guarantee improves to `(1−ε) OPT`. For example, an explicit final constant age range for the successor labels supplies those maxima. Every daily decision can be made in polynomial time **in the input length and the binary date length**. The policy may wait an arbitrarily large, instance-dependent finite time before starting useful work and may use storage accumulated over prior dates. This is an asymptotic R3 guarantee. There is no polynomial bound on its warm-up, its controller size, or the time to return a numerical value estimate. The computational model matters to these claims.

### The cutoff in success growth

Write `b` for the minimum grid level, `g(s)=max_e z₊(s,e)` and `q` for the eventual constant of the iteration `b,g(b),g²(b),…`. These maxima exist on a finite grid. For fixed age the multiplier `z₊(s,e)/s` is nonincreasing in `s`, by R1. Since `g(q)=q` and `z₊≥s`, every success at or above `q` preserves stability. No transition from below `q` passes above `q`, by monotonicity. Thus every skill stays below or at `M_i=max(q,s_i(0))`, and once a skill above `q` decreases it cannot return to its former level. For each grid point below `q` some integer age strictly increases it on success (a lower fixed point would trap the monotone iteration from `b`). A single sufficiently large finite spacing therefore suffices for success to advance every grid point below `q`, by age monotonicity. These statements do not require an algorithm computing `q`. With separate given laws/grids one uses the corresponding cutoff on each coordinate.

### Upper bound when the cutoff is available

Compactify integer ages by one point `∞`, represent rest there by `∞`, recall there by zero, and choose the eventual successor labels there. They exist because the labels are age-monotone on a finite grid. The resulting state space is compact, metrizable and countable (finitely many coordinates), and the finite-action Markov kernels are weakly continuous. This also follows by testing a convergent sequence of states: finite age coordinates become constant, and unbounded age coordinates converge to `∞`, where a review succeeds with limiting probability zero. Empirical expected state/action occupations have weakly convergent subsequences; telescoping the expected one-step flow equations gives stationary limit occupations. Expected average rewards converge to their integrals along these subsequences because the reward is continuous and bounded. In particular, the supremum `U` over all joint invariant occupations with skill caps `M_i` is an upper bound on OPT. This is a *joint*, exponentially large construction.

Here is an effective upper sequence without computing age thresholds for lapses. Cap ages at `A`. Use the genuine joint kernel for exercises below `A`; at a capped exercise allow arbitrary grid successors up to the skill cap. Require the joint marginal of all exercised, uncapped successor coordinates to equal the prescribed product kernel. Rest retains stability and increments capped age; any exercise gives next age zero. These are finite linear constraints on joint transition flows. Use recall `f(A/s)` at the cap. Projection of a true invariant occupation is feasible even when previously distinct ages project to one state. Thus each maximum `U_A ≥ U`. Conversely view the finite nearly maximizing stationary transition flows as measures on compactified state, action and next state. Every subsequential limit is a genuine stationary flow. Indeed at stationarity the probability of exercising a specified arm at age at least `B` is at most `1/(B+1)` for `A≥B`: two such exercises of that arm must be separated by at least `B+1` dates. The same bound holds in the limit (the age tail is clopen). Hence no arm at `∞` is exercised with positive limiting probability. On a set where every exercised age is at most `B`, all exercise kernels are exact for `A>B`; capped rest tends to the true increment, also at `∞`. Let `B→∞` to obtain the flow equations. Reward integrals converge. This proves `U_A→U`, without a claimed rate.

For rational data these upper bounds can be computed by rational LP when the recall values are rational. For computable reals, enclose the finite joint transition coefficients and rewards in rational intervals, and use the enclosing inequalities and reward upper bounds. For each fixed `A` the resulting optima decrease to `U_A` as intervals shrink, by compactness of the flow simplex. Dovetail the computations over `A` and precision and retain the least upper bound encountered. This avoids assuming an effective LP error condition number.

### Finite policies giving matching lower bounds

Disintegrate any stationary joint occupation into a stationary randomized policy and its invariant state distribution. On a countable space the latter is a mixture of closed positive recurrent classes (zero-mass states can be ignored). A class with mean at least the target minus any chosen tolerance suffices. An arm at `∞` in a class stays there: a finite age cannot return to `∞` in finite time, and stationarity assigns zero mass to exercises at `∞`. Ignore these arms. Every remaining arm is reviewed recurrently. In its class an arm above `q` has a fixed level `ℓ_i>q`. Every positive-age review used on that arm must be safe at `ℓ_i`, meaning `z₋(ℓ_i,e)=ℓ_i`; otherwise its strictly positive lapse probability would leave the class permanently. If there is any such review in the class, protect that arm at `ℓ_i`. Its safe positive ages include an upper tail by R1. The starting stability is at least `ℓ_i` by the definition of `M_i`. An above-cutoff arm with no positive-age review in the class is reviewed daily: a rest would give positive age, and recurrence would require a subsequent positive-age review. Its reward is one, and in the class simulation one may replace its stability by `q` without affecting any observations or rewards. All other finite-age arms have stability at most `q`. Call the latter arms and daily replacements ordinary.

Fix a class reference state `x` of positive stationary mass, with the daily replacements just described. There is a finite word of feasible actions that touches every active arm and ends at the age vector of `x`, with all protected reviews safe after their first touch. To see this, choose a positive-probability preceding history in the stationary class of length greater than every finite age in `x`. Keep its actions. Different active arms can share all or part of the word.

The following preparation succeeds in bounded expected time, uniformly from any actual state with the protected stabilities at least `ℓ_i`. First wait at least the largest positive protected safety threshold, then use a sweep of feasible tasks covering all active arms, separating task days by at least that many idle days. The sweep preserves protected lower bounds and leaves all active ages bounded, regardless of starting ages or outcomes. Next use sufficiently spaced covering sweeps to advance every ordinary arm to at least `q` on the all-success event, using the common advancing spacing proved above. Insert another sufficiently long wait and replay the reference word. On all successes the ordinary stabilities finish at least as large as the virtual ones, and every active age matches `x`. Protected arms stay at or above `ℓ_i` even on *unsuccessful* attempts: the first replay touch follows a long wait, subsequent positive-age touches are safe in the word, and `z₋` is nondecreasing in stability. Fresh reviews succeed certainly. A deterministic upper bound `R` on the attempt length and a strictly positive lower bound `p` on the probability of all required successes follow from the finite word, the strictly positive grid minimum and bounded post-sweep ages. Initial sweep outcomes are unrestricted. Attempts can be repeated from any failure.

From a dominating state operate a virtual finite-horizon **Bellman policy** at `x`, feeding it the actual outcomes. Keep a protected virtual level fixed and allow an action on it only when fresh or safe at that level. Treat daily replacements as ordinary arms. On the ordinary coordinates update the virtual stability using the chosen model at the virtual state and the *observed* branch. Actual active stabilities dominate the virtual ones after either observed branch by monotonicity of both successors; for protected arms safety preserves the bound. Ages match. The optimal virtual finite-horizon value, at fixed ages and fixed protected levels, is nondecreasing in each ordinary stability. To prove this, induct on the horizon. The feasible actions depend only on protected ages. For a fixed action both successors increase with input stability, success has at least the lapse successor, increasing input stability increases the success probability, and component outcomes are conditionally independent. Rest and the immediate reward also preserve monotonicity. Thus taking a maximum preserves the order. Now condition on the actual state and the full controller history. At a selected action the observed ordinary success indicators have product law with probabilities at least the virtual ones. The next *virtual* Bellman value is increasing in each reported ordinary success indicator; protected indicators do not affect the protected target state. Its conditional expectation is therefore at least the expectation used by virtual Bellman. Induction proves a block reward at least the virtual optimum when exact maximizing actions are chosen. This argument only reads outcomes. In particular there is no need to calculate a lapse update or a thinning probability at the possibly enormous age of a first reset-sweep review. The optimal virtual block achieves at least the expected class reward over `h` dates from the reference: one may simulate any omitted class coordinates internally to reproduce its decisions. The Cesàro mean from a reference state in a positive recurrent class tends to its stationary mean for bounded rewards.

For computable kernels calculate all finite-horizon Bellman values and action values on the finitely many grid states, ages and horizons needed in the block to any certified precision. Select uniformly `δ`-optimal actions at these nodes, incurring at most `hδ` by the preceding induction against the *exact*, monotone Bellman values. Use a rational lower bound on the virtual optimal block reward minus this allowance. This gives a finite deterministic action table and avoids exact comparisons of computable reals. Arbitrary action trees with their nominal expected reward would not justify feeding in more frequent successes; the Bellman construction is essential here.

A certificate consists of the active and protected arms and target levels, reset sweep and preparation word, integer `J`, target state, and the precision used for the compiled Bellman block. Its conditions can be verified by finite evaluation of labels along successful preparations and of the protected safety of every review along attempts, including failures. In particular it suffices to verify that the reset sweep covers every active arm and begins after a wait known safe at the protected levels, that all post-reset ages have the asserted finite values, that the subsequent prescribed actions are protected-safe at those levels, and that on successes the ordinary arms started at the grid minimum after the reset reach the indicated lower bounds. The latter check uses monotonicity; for a sweep with different possible post-sweep stabilities, start the check conservatively at the minimum on ordinary coordinates. Enumerate word lengths, virtual states, block lengths and numerical precisions. The class construction provides such certificates, whether or not its stationary policy is computable.

Use at most `J` attempts, start the virtual block at the first success, and pad the remaining dates with rest to make a segment of exactly `JR+h` dates. If all attempts fail, rest for the balance. If `V_h` is the certified expected block reward, this segment earns at least `[1−(1−p)^J] V_h/(JR+h)` per day in expectation, uniformly over its allowed starting states. Its completion preserves the protected lower bounds. For the class above, first choose `J` large, then `h` much larger than `JR`, and take numerical errors small. These certificates' rates approach the class mean. Thus the supremum of feasible lower rates equals `U` and OPT. A nonempty feasible review task has positive daily repeat reward. Dovetail upper and lower computations until a positive certified rate is at least `(1−ε)` times a certified upper bound. This stops in finite time. Waiting meanwhile preserves all initial stabilities. Repeat the chosen segment indefinitely. Uniform conditional expected segment rewards and a bounded final incomplete segment give the asserted R3 guarantee.

### Constant guarantee without effective success tails

Define `E` as the optimum in the artificial model `z₊(s,e)=s` from the original initial state, retaining the real `z₋` and recall. This model has known cutoff `b`, so the preceding procedure returns a repeatable segment with rate at least `(1−ε)E`. Its certificate executes under the actual law with the same lower bound. In the Bellman block, actual successes give at least the artificial successor and actual lapses use the same ordered lapse map. The ordinary nondecreasing Bellman value gives the same lower bound. Protected-safe actions continue to preserve their lower bounds in the actual law.

Let `C` be the supremum of certified segment rates under the actual law using **no protected arms**, and preparations that work starting from the grid minimum on every active coordinate. Then `OPT≤E+C`, even if the true cutoff cannot be effectively found. In the compact stationary upper argument the mathematical cutoff still exists. In any positive recurrent class, partition the finite-age arms into those frozen strictly above it and the rest. The first group's stationary mean can be obtained arbitrarily closely in the artificial model: keep only these arms in the certificate construction, protect the ones reviewed at positive age, and replace each daily-only arm by the artificial minimum. Their remaining class dynamics and rewards agree, and the finite block may internally simulate the omitted coordinates. Hence this contribution is at most `E`. The second group's mean can be approached by actual-law certificates with empty protected set: train all ordinary active arms to `q` by spaced successes, replay their reference ages, and use finite virtual blocks. Their contribution is at most `C`. Summing, mixing classes, and applying the stationary upper bound proves the inequality. This argument does not need to decide which group a skill belongs to in order to run either policy.

An online policy of lower limiting expected rate `C` needs no stopping criterion for the enumeration of unprotected certificates. Enumerate them indefinitely, computing increasingly accurate certified rational rates, in the background. From a finite default segment, run the best verified candidate in a sequence of complete deterministic-length segments. One precise switch rule is to switch for the `j`th time only to a candidate of strictly higher recorded rate, only at a segment boundary at date `t`, and only when its segment length is at most `2^(−j)t`. At each boundary choose the largest certified rate from the discovered candidates satisfying this test and the implementation size test below. Each fixed candidate eventually qualifies if there are finitely many switches. If switches continue, a length threshold `2^(−j)t` need not tend to infinity by itself; enforce additionally `t≥2^(2j)` before switch `j`. Then at switches the length threshold tends to infinity. Every fixed higher rate is eventually either selected or exceeded, including if switches cease. Each complete segment has conditional expected reward at least its certified rate times its length. After finitely many switches the partial-segment fraction tends to zero; with infinitely many it is at most `2^(−j)` while using the segment first adopted at switch `j`. Consequently the lower limiting expected average is at least `C`. To apply this summation directly without optional-stopping complications, run the enumeration, eligibility tests and switch schedule deterministically, independently of outcomes; each segment's length and implementation are fixed ahead of its start. Preparation success only determines the actions *within* the segment. An always-feasible simple default is the one-day rest segment with rate zero.

At the start choose these two policies with probabilities one half each. Linearity of expectation and the two lower limiting guarantees yield at least `((1−ε)E+C)/2 ≥ (1−ε)OPT/2`.

### Daily computation convention

All searching, checking, and compiling needed for a particular finite controller take finite computable work, potentially enormous. In the known-cutoff branch simulate the search one elementary step per idle day. A segment controller has finitely many internal states, finite tables and a finite worst-case action lookup cost; its reset sweep ignores initial outcomes and its other computations only use observed actions/outcomes and bounded-age, grid-valued virtual states. Its waiting and terminal padding can be compiled into finite states. Delay activation until the binary date length exceeds an effective bound on its table/lookup cost, including initialization. Then the daily execution time is polynomial in the stated input and date length even using ordinary tape lookup. In the unprotected branch similarly generate candidates by one elementary computation step per day while performing the incumbent controller. Implement the rate selection in the background on snapshots of the enumeration, taking one elementary step per day and revisiting every finite prefix, rather than scanning an unbounded candidate list at a single boundary. For example nominate the largest rate eligible at a snapshot for the next switch, process successively longer prefixes and retain a pending nomination until an implementation-compatible boundary. Dates and eligibility thresholds can use the current switch counter; eligibility only becomes easier as time grows while a switch is pending. After a switch start a new scan, using a prefix length at least the number of scans started so far, so every fixed candidate is eventually included. Before installing a nominee also require the binary date length to exceed bounds on its table size, installation time, its data's tape address/retrieval cost, and the integer/rational metadata for the switch. These conditions are eventual for each fixed candidate. To implement with separate tapes, a scan can copy a nominated controller to a separate pending tape in the background, then swap the incumbent and pending tape roles in constant time at a boundary. Counters for elapsed dates use polynomially many steps in the binary date length. If the operation cost is defined to be polynomial in the instance length *independently* of the date, or total time to generate a usable plan is bounded polynomially in the instance, this delay argument does not establish that stronger efficiency claim.

## A finite-grid dichotomy for combined scheduling

Fix the explicit finite-grid review model above, affordable singleton reviews for every skill, unit-duration dates, an explicitly listed finite DAG, and known initial stability for each newly introduced skill. A lesson is a separate action introducing its target; before acquisition, reviews of that target do nothing. Let the gates be monotone and use the R3 average. There is a single sufficient restriction on the gates: **strict positivity whenever every parent recall is positive** (including unconditional roots). Under this restriction a per-decision polynomial policy achieves at least $(1-\varepsilon)$ of optimum with explicit success tails. Allowing zeros at positive parent recalls gives the policy inapproximability proved in the first section, even with fixed stability, the same task access and sup-norm Lipschitz constant one.

To prove the positive direction, first treat all reachable skills as available. Use their specified initial stability to bound the caps in the joint stationary upper bound. This still bounds any lesson policy: acquisition changes a skill's availability only once, so the acquisition flows have vanishing time average. Formally compactify the age of an unlearned skill separately as an unavailable state. In a stationary limit, mass cannot flow out of unavailability, as no transition returns there. In each recurrent class ignore unavailable coordinates and treat nonintroducing lesson dates as rest. Its available coordinates give a feasible occupation in the upper relaxation (apply the upper LP to the available subset only). Take the maximum upper bound over subsets: applying the finite certificate construction on the full task list to each projected subset shows each can actually be approached while the remaining skills are present. The computable upper bounds and matching certificates are as in the review theorem. Closure excludes skills with no affordable lesson and no initial acquisition, and descendants whose prerequisites can never all be acquired.

During the initial search rest. Once a certificate is chosen, acquire the closure in topological order while protecting each required lower level $\ell_i$ from its date of introduction onward. Before any parent-preparation review, wait at least the largest positive protected safety threshold, then review each parent by singleton, spacing those reviews by that same wait. At the attempt the parental ages have a fixed finite upper bound, all learned stabilities have a fixed positive lower bound, and monotonicity and strict positivity give a common conditional success bound for this particular lesson. Retry until success. No other skill is exercised by a lesson, so every protected skill still has the required stability. The finite mean acquisition time leaves the R3 guarantee unchanged. Start the chosen review certificate, which works from arbitrary ages with those protected lower bounds. There is a matching bound $(1-\varepsilon)/2$ when success tails are only computable pointwise: carry out the protected acquisition for the artificial nonincreasing-law branch after its finite search; in the unprotected branch acquire all reachable skills before starting the certificate enumeration. The decomposition by frozen and trainable skills applies to the class of any stationary lesson occupation.

The time qualification is material. The finite-grid algorithm can spend arbitrarily many actual dates locating the protected levels and the policy table. The bounded-lifetime-range algorithm above gives an alternative with polynomial preprocessing and immediate review decisions. At fixed stability it yields the strictly-positive-gate dichotomy even under that stronger planning requirement; the stochastic acquisition time itself need not be polynomial.

## FSRS under average reward

Use the continuous capped FSRS-4.5 law of 05 §6, fixed difficulty in
$[1,10]$, pre-action recall and next-day age zero after review. Normalize
component value to one. In the notation below $c=19/81$, $A=e^{1.6474}(11-D)$, $k=1.0461$, $\gamma=0.1367$, $b=2.1072D^{-0.0793}$, $q=0.3246$, and $\ell=1.587$. The uncapped success successor is $s+A s^{1-\gamma}(e^{ku}-1)$ and the capped lapse successor is $\min(s,b[(1+s)^q-1]e^{\ell u})$. Write $u(s,e)=1-R(s,e)$ and charge $p$ per
review. Three distinctions matter for the proposed cutoff.

* Maximizing the long-run gain after a prescribed first action gives the
  same value for either action, at every price and every finite state.
* For the differential Bellman equation, a fresh state with stability
  $10^{30}$ days has an entire interval of indifference prices. This holds
  for the pointwise vanishing-discount differential value itself.
* With ties included in the passive set, the fresh states have
  price-monotone passive decisions at every stability. The interval of
  indifference gives no reversal of those passive sets. A threshold
  covering **every age** above a cutoff of order days fails by the high-price result below.

### Reachability and gain

From any finite initial state there is a stability floor $d>0$ along all
subsequent trajectories almost surely. For age one, the uncapped lapse
stability divided by $s$ tends to $bq e^\ell>1$ as $s\downarrow0$,
uniformly over the stated difficulties. Choose $d$ below the initial
stability with $z_-(d,1)=d$. Monotonicity of the lapse map in both
arguments protects the floor at all positive review ages. At age zero a
review succeeds surely. Rest preserves stability.

Any initial state can reach a fresh state of stability at least any finite
$S$ in finite mean time. Review once to reset age, then review at age one
until crossing $S$. On $[d,S]$ each success increases stability by a
uniformly positive amount and has probability at least $R(d,1)>0$.
A fixed-length block of consecutive successes therefore suffices, with a
uniformly positive conditional probability per block. Waiting then matches
any desired target age. An arm starting at the larger stability can imitate
a virtual arm at the smaller one, using common uniforms for review outcomes.
Monotonicity of both successor maps and $z_-\le s\le z_+$ preserve the
ordering, and recall is larger on each date. This coupling can be implemented
with private randomization by sampling the common uniform conditional on the
observed real outcome.

The finite training prefix has no effect on a limiting expected average of
bounded rewards. Thus the optimal gain supremum $g(p)$ is state-independent.
This argument works after either prescribed first action, including the two
possible successors of a review. It identifies equal **suprema**, without
assuming an average-optimal stationary policy exists. For $p\le0$,
daily review gives $g(p)=1-p$. In this range $h(s,e)=-u(s,e)$ solves
the differential Bellman equation and the review advantage equals
$u(s,e+1)-p>0$. Equal gain suprema give no evidence of Bellman
indifference.

### A uniform gain estimate for small prices

Let $X(s)=s^{1+\gamma}$, $P_T$ count passive dates before $T$, and
$D_T=\sum_{t<T}u(s_t,e_t)$. For every policy there is a constant
$C_x$, depending only on the initial state and the fixed parameters,
such that
$$
             \mathbb E P_T\le 10^{27}\,\mathbb E D_T+C_x.                 \tag{1}
$$
The constants below serve to certify a sign. They are deliberately loose.

Here is the one-review drift bound, with $u=u(s,e)$:
$$
    \mathbb E[X(s')-X(s)\mid s,e,\mathrm{review}]
       \le u(7\cdot10^{26}-300s).                                      \tag{2}
$$
Indeed $A<60$, $e^k-1<2.1$, $1/8<\gamma<0.14$,
$q<1/3$ and $b e^\ell 2^q<30$. Convexity of the exponential gives
$z_+-s\le126u s^{1-\gamma}$. For $s\ge10^{24}$, we have
$s^\gamma\ge10^3$, $z_+\le2s$ and
$z_-\le30s^q\le s/2$. By the mean-value theorem a success increases
$X$ by at most $200us$, while a lapse decreases it by at least
$X(s)/2$. The expected increment is at most $-300us$. For
$s\le10^{24}$, use $z_+\le127\max(1,s)$ to bound the success
increment by $400\max(1,s)u$; the lapse cannot increase $X$. This
proves (2) also in the smaller range.

In a completed interval ending at review age $e$, the number of passive
dates with recall above $1/2$ is at most
$$
       \min(e,1+3s/c)\le140(1+s)u(s,e).
$$
For $e\le s$, concavity gives $u(s,e)\ge0.1e/s$, using
$u(s,s)=0.1$. For $e\ge s$, use $u(s,e)\ge0.1$ and $3/c<13$.
These bounds also cover an initial interval starting at positive age. The
final unfinished interval contains at most $1+3s_T/c\le C+X(s_T)$
such dates for a finite numerical constant $C$. All passive dates of
recall at most $1/2$ number at most $2D_T$. Sum (2) over the
deterministic horizon, observing that $X$ is unchanged at rest. This
pays for both $140\sum_{\rm review} s_tu_t$ and the final $X(s_T)$.
The remaining coefficient on $\mathbb ED_T$ is at most
$2+140+7\cdot10^{26}<10^{27}$, proving (1).

The total priced reward is exactly $T(1-p)+pP_T-D_T$. With
$\delta=10^{-27}$, (1) and daily review imply
$$
  g(p)=1-p\quad(0\le p\le\delta),\qquad
  g(p)\le1-\min(p,\delta)<1\quad(p>0).
$$
No bounded differential value can satisfy the average Bellman equation at
a positive price. Its passive inequality iterated for $n$ days from
$(n^2,0)$ would give
$n(1+c/n)^{-1/2}\le ng(p)+\sup h-\inf h$, a contradiction as
$n\to\infty$. At the other extreme $g(p)>0$ for every finite
positive price. Reviewing once every $L$ days gives normalized net reward
at least $\sum_{j=0}^{L-1}(1+cj/d)^{-1/2}-p>0$ per cycle for
sufficiently large $L$. This last observation concerns a price making
perpetual rest optimal everywhere. It does not rule out pointwise exhaustion
of passive sets as the charge tends to infinity.

### A canonical differential value and a large-stability certificate

Write $I_t$ for the passive indicator. Next-day deficit is
$u_{t+1}=I_t u(s_t,e_t+1)$. Set $w_t= pI_t-u_{t+1}$.
For $0<p<\delta$ the one-day reward minus $g(p)$ is
$w_t+u_{t+1}-u_t$. Define
$$
 F_n(x)=\sup_\pi\mathbb E_x\sum_{t<n} w_t,\qquad F(x)=\lim_n F_n(x).
$$
Appending a review adds zero, so the sequence increases. It is nonnegative
and bounded at each state by (1), since $\sum_{t<n}u_{t+1}$ and
$D_n$ differ by at most one. Passing through the two finite action and
outcome sets yields
$$
 F(s,e)=\max\{\mathbb E F(z,0),\ p-u(s,e+1)+F(s,e+1)\}.
$$
Consequently $h=F-u$ is a finite differential value solving
$$
 g(p)+h(s,e)=R(s,e)+
   \max\{-p+\mathbb E h(z,0),\ h(s,e+1)\}.                           \tag{3}
$$

This specific $h$ is the full pointwise limit of
$V_\beta-(1-p)/(1-\beta)$ as $\beta\uparrow1$. To verify it, set
$N_\beta=\mathbb E\sum\beta^t I_t$,
$U_\beta=\mathbb E\sum\beta^t u_{t+1}$. The excess discounted value
plus $u(x)$ is the supremum of $pN_\beta-\beta U_\beta$.
Abel averaging (1) gives $N_\beta\le10^{27}U_\beta+C'_x$.
On an optimizing policy the excess plus $u(x)$ is nonnegative,
since reviewing every day realizes zero transformed reward. Therefore
$U_\beta\le pC'_x/(\beta-10^{27}p)$ when $\beta$ is close enough
to one. Each expected finite prefix of transformed reward is at most $F(x)$.
Abel averaging again gives $pN_\beta-U_\beta\le F(x)$, proving the
upper limit. A nearly maximizing finite experiment followed by permanent
daily review proves the lower limit.

At fresh age a review surely returns to the same state. At any finite horizon
delete the initial self-loops of a policy up to its first rest, or choose
permanent review. The resulting supremum identity is
$$
 F(s,0)=\max\{0,\ p-u(s,1)+F(s,1)\}.
$$
Equivalently it follows by induction from
$F_n(s,0)=\max\{F_{n-1}(s,0),p-u(s,1)+F_{n-1}(s,1)\}$ and monotonicity
in $n$. If $u(s,1)<p<\delta$, resting is a maximizing action,
and the review self-loop is also maximizing in (3) because $g(p)=1-p$.
For $s=10^{30}$, $u(s,1)\le c/(2s)<10^{-29}$, so every price
in $[10^{-29},10^{-28}]$ is an indifference price. The certificate
also applies at any larger stability.

Every stationary selector maximizing this particular equation actually
attains the average gain. Indeed (1) gives $0\le F(s,e)\le C_p(1+X(s))$
uniformly in age. At large $s$, a success increases $s^2$ by at most
$C_2 u s^{2-\gamma}$, whereas a lapse decreases $s^2$ by at least
$s^2/2$. The expected review drift of $s^2$ is therefore nonpositive
at sufficiently large $s$ and bounded above elsewhere. Every policy
satisfies $\mathbb E s_T^2\le s_0^2+C_3 T$. Jensen's inequality implies
$\mathbb E X(s_T)=O(T^{(1+\gamma)/2})=o(T)$, so telescoping (3)
for a maximizing selector proves its gain is $g(p)$.

This proves failure of a unique Bellman indifference price and of a
condition requiring *every choice of a maximizing action* to be nested
across charges. One can select passive at the lower charge and active at
the higher charge at the displayed state. Gast, Gaujal and Khun use an
all-Bellman-optimal-policies convention in their Definition 1 for finite
arms. The present calculation concerns Bellman maximizers in a continuous
arm. Under 03 §1 and 05 §6 both charges instead put the state **inside**
the passive set. The certificate therefore does not disprove the
repository's nesting condition. [Gast, Gaujal & Khun, §2.2](https://arxiv.org/pdf/2203.05207)

### The average Bellman equation itself gives different passive sets

There is a second, explicit differential value for the **same** prices and gain. At every fresh state its only maximizing action is review. At $s=10^{30}$ and $10^{-29}\le p\le10^{-28}$ the preceding vanishing-discount value admits rest at the very same state. Both differential values are monotone in stability, can be normalized to zero at the same reference, and verify the optimal average gain for their maximizing policies. Thus even membership in the ties-passive set is ambiguous if one only specifies R3 and the average Bellman equation.

**Proof.** Take $0<p<10^{-27}$, $g=1-p$, $X(s)=s^{1+\gamma}$ and $B(s)=(140p/300)X(s)$. In a cycle starting fresh and ending with a review at age $m$, let $D_m=\sum_{j=0}^{m}u(s,j)$. Its centered reward is $pm-D_m$. The completed-cycle count above gives $m\le 2D_m+140(1+s)u(s,m)$. Combining it with the one-review drift (2) gives
$$
 pm-D_m+\mathbb E B(z)-B(s)
 \le -[1-p(142+140\cdot7\cdot10^{26}/300)]D_m
 \le -(1-10^{27}p)D_m.
$$
For $m=0$ there is equality at zero. For every $m\ge1$ there is a uniform strict loss of at least $(1-10^{27}p)u(s,1)$ at this fixed stability.

At any age define
$$
 \widetilde h(s,e)=\sup_{m\ge e}\left\{
       \sum_{j=e}^{m}(R(s,j)-g)-p+\mathbb E B(z(s,m))\right\}.
$$
For fixed $s$, successors stay in a compact stability interval, and the sum tends to minus infinity as $m\to\infty$. The supremum is a finite maximum. The cycle inequality gives $\widetilde h(s,0)=B(s)$, with $m=0$ the sole maximizer. Splitting off the first date yields the two-action Bellman equation (3) at every age. Monotonicity in stability follows from the ordering of the successor distributions and the monotonicity of $B$. Adding a common constant to every state of a solution leaves all action comparisons invariant, so reference normalization cannot reconcile the two passive sets.

To verify transversality, both solutions are bounded in absolute value by $C_p(1+X(s))$ uniformly in age. For the first solution this follows from (1) with the terminal-cycle estimate in its proof; its state-dependent constant is at most $C+X(s)$. For the second, choosing an immediate review bounds the value below by $-g-p$. The positive part of the sum of $R-g$ before any review is bounded by $C_g(1+s)$ by integration, and $\max_z B(z)\le C_p(1+X(s))$ by the success formula. At sufficiently large $s$, the expected review drift of $s^2$ is nonpositive at every age: the increase on success is at most $C u s^{2-\gamma}$, and a lapse loses at least $s^2/2$ with probability $u$. On bounded $s$ the drift is bounded above. Hence $\mathbb E s_T^2\le s_0^2+C T$ under every policy. Jensen's inequality gives $\mathbb E X(s_T)=o(T)$ since $(1+\gamma)/2<1$. Telescoping either differential equation along any maximizing selector now proves its long-run priced gain is $g$. In particular a strict choice in the second solution is compatible with genuine gain optimality.

For R3 alone this is a certified failure of a uniquely specified average-Bellman passive set at arbitrarily large stability. For the more specific rule that first takes the vanishing-discount value at each price, only the first solution is relevant. A reversal of that particular passive-set convention would require a state passive in the selected limit at the lower price and strictly active in the selected limit at the higher price.

### All-price cutoff on the fresh slice

There is an exact first-passive limiting-discount charge at every fresh
state. Let
$$
 \theta(s)=\inf_{T,\pi:\,\mathbb E P_T>0}
   \frac{\mathbb E_{s,0}\sum_{t<T} I_t u(s_t,e_t+1)}
        {\mathbb E_{s,0} P_T}.
$$
One rest gives $\theta(s)\le u(s,1)$. It is strictly positive for each
fixed $s$. Condition on the first rest occurring in the finite
experiment. All preceding reviews are fresh self-loops, so conditional on
its time the remaining experiment starts at the same $(s,0)$ and
incurs at least $u(s,1)>0$ total next-day deficit. Apply (1) to that
experiment with the shifted deficit sum, which costs at most a constant
$C'_{s,0}$. Multiplying back by the probability of any rest and
absorbing that constant into $C'_{s,0}/u(s,1)$ times the expected
deficit proves a positive lower bound on the ratio.

For $0\le p<\theta(s)$, every finite prefix from this state has expected
next-day deficits at least $\theta(s)$ times its expected passive count.
Abel averaging gives the same comparison for discounted counts. If forced
to rest immediately, the discounted excess relative to daily review is at
most $p-\beta\theta(s)<0$ for all sufficiently large $\beta$. Daily
review therefore strictly wins and the gap stays positive in the limit.
Negative prices strictly favor review by the earlier direct argument.
For $p>\theta(s)$, some finite experiment has positive undiscounted
transformed reward. Follow it by permanent daily review. At discounts
sufficiently close to one it beats permanent daily review strictly. At a
fresh state choosing review in the discounted Bellman equation would give
$V_\beta(s,0)=(1-p)/(1-\beta)$, the permanent-review value. Rest is
therefore strictly optimal for all sufficiently large discounts. These
statements prove a switch on the fresh slice and, for any pointwise
vanishing-discount differential limit, prove strict review below the
charge and membership in the ties-passive set above it. Either action
classification at the endpoint is consistent with nesting. The argument
does not extend the fresh self-loop to positive review ages.

**Existence of differential subsequential limits at arbitrary prices.**
The following argument supplies the last assertion with a limit at every
price. Let the reward range be shifted into $[0,M]$, fix a fresh
reference state $x_*$, and let $v_n(x_*)$ be the optimal total reward
for $n$ dates. Simulate an optimal $n$-date policy on a virtual arm
started exactly at $x_*$. Next train the virtual arm until it dominates
$x_*$ at fresh age, then reset only the virtual state to $x_*$. A
real arm can imitate this process throughout by the ordering coupling. The
mean extra training time is at most a constant $C_*$ independent of
$n$, by the invariant floor and the uniform training bound. Independent
virtual blocks are regenerative, so the renewal-reward theorem gives
$g_*\ge v_n(x_*)/(n+C_*)$ for the shifted optimal gain. Conversely
$g_*\le\liminf_n v_n(x_*)/n$ by finite-horizon optimality. Thus
$v_n(x_*)/n\to g_*$. Abel summation bounds the normalized discounted
optimum from above by the Abel average of these finite-horizon values.
Applying the Abel-Cesàro lower bound to each fixed near-gain-optimal
policy shows $(1-\beta)V_\beta(x_*)\to g_*$.

From any $x$, the mean time $m_{xy}$ to dominate a prescribed
$y$ at its age is finite. Hence
$V_\beta(x)\ge V_\beta(y)-M m_{xy}$, using
$1-\beta^\tau\le(1-\beta)\tau$ and nonnegative shifted rewards. The
reverse comparison also holds with its own constant. The reference-centered
discounted values are consequently bounded pointwise uniformly in
$\beta$ and are monotone in stability at each age by the coupling.
Helly selection on compact stability intervals followed by
diagonalization over the integer ages gives a limit along a common
subsequence at every point (include the countably many discontinuities
of each monotone limit in the diagonalization). Passing through the finite
Bellman maximum and the two possible successors gives (3), with the
original gain after undoing the reward shift. This gives a differential equation solution for every price. The following proof applies to every such vanishing-discount selection.

**Attainment under the literal R3 objective.** The equality of the two first-action gain suprema above is also an equality of attainable averages. From any given initial state, use the invariant floor and choose a fixed fresh reference. In stage $j$ spend up to $j$ dates training to dominate the reference at fresh age. Begin with a review to reset arbitrary age. Each fixed-length run of age-one successes has a uniform positive chance to suffice. Once the reference is dominated, pad the remaining preparation dates by fresh reviews, which preserve stability exactly. Next simulate an optimal $j^2$-date block from the reference by the ordered coupling. If the preparation failed, use any feasible policy for that block. Preparation failure has probability tending to zero uniformly over stages. By the finite-horizon limit just proved, the expected mean reward of each stage tends to the optimal gain from below. A final unfinished stage has length at most $j+j^2$, negligible relative to the preceding total of order $j^3$. Bounded rewards therefore give the optimal expected limiting average. The construction can follow either prescribed first action. Consequently the gain-only passive set is the entire state space at every price. It is trivially nested, and supplies no finite state-dependent due prices.

### A strict failure of the age threshold at 25,000 days

For the published coefficients at $D=1$, fix any $0<s\le25{,}000$ days. For every sufficiently large price, at this same stability there is a **strictly optimal review at some age bounded independently of price**, followed at a larger age by a **strictly optimal rest**. The conclusion holds for every reference-centered vanishing-discount differential value. It refutes an upper review threshold in age and the condition that each state eventually becomes passive. The latter follows by the pigeonhole principle applied to the finite set of early ages. Nesting of the ties-included passive sets *alone*, which is how 02 states its price question, does not require exhaustion. These conclusions do not by themselves exhibit two prices with strictly reversed actions at one fixed age.

Write $g=g(p)$ for the optimal priced gain, $u=1-R$, and $c=19/81$. We first show $g(p)=\Theta(1/p)$ at large prices. For the upper bound the one-review successors obey

$$
 s u + 2\,\mathbb E[z-s]\le C u
$$

for a finite constant $C$ independent of $s,e,p$. Indeed $z_+-s\le K u s^{1-\gamma}$ by convexity of the exponential on $[0,k]$, and $z_-\le B(1+s)^q$, so the left side is at most $u[-s+2K s^{1-\gamma}+2B(1+s)^q]$, whose bracket is bounded above. Let $0<\rho<1$, put $A(x)=2(\sqrt{1+cx}-1)/c$, and take $H=1/(c\rho)$. We have $A(x)-\rho x\le H[1-f(x)]$. Dividing by $1-f(x)$ at $x>0$ gives $[2y-\rho y(y+1)]/c$ with $y=\sqrt{1+cx}$, at most $(2-\rho)^2/(4c\rho)\le H$.

Over a fresh cycle ending with a review at age $e$, the sum of recalls less $\rho(e+1)$ and the price is at most $1-\rho-p+Hsu(s,e)$. This follows from the upper integral bound $\sum_{i=0}^e R(s,i)\le1+sA(e/s)$. Adding the expected increment of the potential $2Hs$ makes the result at most $1-\rho-p+CH$. For $p$ sufficiently large, choose $\rho=\max(C,1)/(c(p-1))<1$. Every completed cycle then has nonpositive expected excess including its potential increment. This also holds when cutting off at a fixed horizon: the indicator that a review ends a cycle before the horizon is known before its outcome, so the conditional drift inequalities can be summed. An unfinished cycle has excess at most $1+Hs$, absorbed by the remaining potential. Starting at fresh finite stability thus gives $g(p)\le\rho=O(1/p)$. State independence transfers the result. The renewal policy below gives the matching lower bound and the constant needed for the age comparison.

**A lower bound on $c p g(p)$.** At $D=1$ start each virtual experiment fresh at stability one. Make eight training reviews, each at age $\lceil10s\rceil$ of its current virtual state. All stabilities remain at least one: $z_-(1,10)=1$ and the lapse map is nondecreasing in both arguments. To check the cap, $u(1,10)>0.45$, $q\log2>0.223$, and the uncapped value is bounded below by $2.1072(0.223+0.223^2/2)(1+0.71+0.71^2/2)>1$. Every training review has recall at least $13/25$ since $\lceil10s\rceil/s\le11$, and its failure probability is at least $0.45$ since the same ratio is at least ten. Along successes the next stability is at least $s+29s^{6/7}$. Here $1-\gamma>6/7$, $10e^{1.6474}>50$ and $e^{1.0461\cdot0.45}-1>0.58$, the last two bounds following by finite exponential series. Lower bounds on the eight consecutive-success stabilities are

$$
 30,\quad552,\quad7019,\quad64439,\quad448602,\quad2475586,
 \quad11239386,\quad43294072.
$$

Each entry is certified from its predecessor $a$ (starting at 1) by $a+29\lfloor a^{6/7}\rfloor$; the floor can be checked with integer seventh powers. The final training stability $Z$ therefore has finite mean $m\ge43294072(13/25)^8$, and $m/9>25{,}700$.

Wait until age $\lceil d Zp^2\rceil$, then take the ninth, harvesting review, where $d=c\,9^2/m^2$. For large $p$ this age exceeds ten on all of the finitely many branches, so the new fresh stability is again at least one on both outcomes. Reset only the virtual state to one for the next experiment. A real arm at or above the virtual stability, with the same age, can implement the virtual actions with the ordered coupling. It earns at least the virtual recall and pays the same charges. Virtual blocks are independent renewals. Their mean duration is $d m p^2+O(1)$, since the eight training reviews have fixed finite support. Their mean net reward is $p[2m\sqrt{d/c}-9]+O(1)$ by the upper and lower integrals of the fixed power curve over the harvesting interval. Consequently

$$
 \liminf_{p\to\infty} c p g(p)\ \ge\ m/9\ >25{,}700. \tag{4}
$$

**Uniform bias bounds.** Fix a finite $s>0$. For any $p>0$ and any reference-centered vanishing-discount solution $h_p$, its fresh values are nondecreasing in stability. The span over the possible fresh successors of $(s,e)$, as $e$ ranges over all ages, including $s$ itself, is at most $C_s(p+1)$ for a finite $C_s$ independent of $p$ and of the chosen subsequential limit. All these stabilities lie in a fixed interval $[d_s,S_s]\subset(0,\infty)$ by the published formulas. From $(d_s,0)$ the earlier training argument dominates $(S_s,0)$ in finite mean time independent of price. The discounted hitting comparison with shifted reward range $1+p$ gives the bound uniformly in discount, hence also at the limit.

At any fixed price the renewal form of the Bellman equation is valid. From a given age, choose the finite age of the first review to maximize the centered recall sum up to that review, minus $p$, plus the expected fresh bias. To verify attainment and exclude an infinite initial rest, at ages $e$ sufficiently large $R(s,e)<g/2$. Relative discounted values at those ages are uniformly bounded above for discounts near one: center at a fresh reference and put $g_\beta=(1-\beta)V_\beta(\mathrm{ref})\to g>0$. Before first review each centered day has nonpositive reward at these ages; after it the centered fresh value is bounded above by the finite hitting comparison, uniformly over the compact set of successors. Perpetual initial rest also earns nonpositive centered discounted reward there. Taking the subsequential limit yields the same upper bound for $h_p(s,e)$ uniformly over these ages. Iterating the differential Bellman equation, the residual term following $n$ initial rests tends to $-\infty$, since each sufficiently late rest has excess at most $-g/2$. This proves the claimed maximum over first-review ages.

**An early strict review.** Fix $s\le25{,}000$, and choose $\eta>0$ with $s/25{,}700<1-3\eta$. For all sufficiently large $p$, (4) gives $s/(cgp)\le1-3\eta$. From a fresh state, the difference between a first review at age $e$ (with optimal continuation) and the optimal fresh bias is at most

$$
 1+\frac{s}{cg}-p+R(s,e) C_s(p+1). \tag{5}
$$

Indeed the pre-review excess recall is at most $1+s\sup_x[A(x)-gx]\le1+s/(cg)$, a lapse leads to fresh stability at most $s$, and only a success can improve on the initial fresh bias. Choose finite $K_s$ so that $C_s R(s,K_s)\le\eta$. Expression (5) is strictly negative at every $e\ge K_s$, uniformly at sufficiently high prices. If rest were Bellman-optimal at all ages $0,\ldots,K_s-1$, one could rest through them and then take the maximizing finite first review from age $K_s$. This would attain the fresh optimum with a prohibited age. Thus some age below $K_s$ is **strictly active**.

**A later strict rest.** At age $e=\lceil p\rceil$, compare immediate review against resting until $k=\lfloor s/(cg^2)\rfloor$ and then reviewing. For large $p$, $k>e$ since $g=\Theta(1/p)$. The change in expected fresh continuation is bounded below by $-R(s,e)C_s(p+1)$. Indeed both successor maps are nondecreasing in age, and changing success probability from $R(s,e)$ to $R(s,k)$ loses at most the difference in probabilities times the span. The price cancels. The added centered recall is

$$
 \sum_{i=e+1}^k[R(s,i)-g]\ \ge\ \frac{s}{cg}-O_s(1+\sqrt p).
$$

For example integrate the decreasing recall from $e+1$ to $k+1$. The upper endpoint contributes at least $2s/(cg)$ since $k+1\ge s/(cg^2)$; the lower endpoint costs $O_s(1+\sqrt p)$ and $g(k-e)\le s/(cg)$. Also $R(s,e)C_s(p+1)=O_s(\sqrt p)$. Because $1/g=\Omega(p)$, the comparison is strictly positive for all large prices. This age is eventually larger than $K_s$. Both strict action comparisons are therefore for the same state of stability and price and hold for every indicated choice of differential value.

### Numerical candidate for a strict passive-set reversal

At $D=10,s=200,e=645$, renewal-equation policy iteration suggests that
raising the price from 5,000 to 100,000 changes the optimal action from rest
to review. For a fresh state and a next review at age $k$, write
$$
 C_p(s,k)=p+\sum_{j=0}^k u(s,j)
          +\mathbb E h_{\rm loss}(z,0)-(1-g)(k+1),
$$
where $h_{\rm loss}$ is the differential value for minimizing recall
deficit plus exercise charges. The exercise advantage at the diagnostic
state is $\inf_{k\ge646} C_p(s,k)-C_p(s,645)$. The finite grid
approximates this infimum, the successor values and the tail of the
recall sum. For the two prices in increasing order, the observed gaps were

| Stability interpolation | Nodes | Approximate upper stability and age | Gap at 5,000 | Gap at 100,000 |
|---|---:|---|---:|---:|
| Linear in log stability | 1,100 | $10^{10},10^{13}$ | −0.560 | +0.936 |
| Cubic in log stability | 650 | $10^{11},10^{13}$ | −0.253 | +2.548 |
| Cubic in log stability | 900 | $10^{10},10^{12}$ | −0.239 | +2.607 |

Both cubic refinements select age 652 after forced rest at the lower
price and age 646 at the higher price. The calculation supports a specific
test of the repository's ties-passive convention. The next result excludes the infinite delay tail analytically. Certification still requires bounds on continuous successor-value differences and the admissible delays within the cutoffs. The computed signs
alone give no theorem for that convention.

[Reproduce the numerical comparison](../fsrs_average_diagnostic.py).

### Certified delay cutoffs for the two-price comparison

At the specific state $D=10,s=200,e=645$, the maximization over later review ages can be restricted to $646\le k<K$ with the following bounds, for **every** vanishing-discount differential value.

| Price $p$ | Lower bound on $g(p)$ | First excluded age $K$ |
|---:|---:|---:|
| 5,000 | $3/500$ | $3{,}000{,}000{,}000$ |
| 100,000 | $3/10{,}000$ | $300{,}000{,}000{,}000$ |

**Gain.** Start fresh at stability eight and review every $L=\lceil cp^2/8\rceil$ dates. At $(8,L-1)$ the deficit exceeds $.99$ for both prices. Here $b>1.74$, $9^q>2.03$, and $\exp(.99\ell)>4.8$, so the capped lapse preserves the floor eight. Monotonicity preserves this floor on every cycle. Integrating the decreasing recall gives at least $(16/c)(\sqrt{1+cL/8}-1)\ge2p-16/c$ reward per cycle before its price. Thus $g(p)\ge(p-16/c)/L\ge30/p$ for the two displayed prices.

**Fresh continuation span.** All successors at ages $k\ge645$ lie in $[10,1200]$. Indeed $u(200,645)>.24$, $201^q>5.45$ and $e^{.24\ell}>1.45$, yielding a lapse successor above ten. The success successor is at most $200+5.2\cdot101\cdot1.85<1200$, using $200^{.87}<101$. By monotonicity it suffices to bound $h_p(1200,0)-h_p(10,0)$.

Starting at ten, run a virtual training process from one, reviewing at age $\lceil20s\rceil$ while virtual stability is below 1200. After a lapse restart the virtual process at one. The real state can dominate it under the ordered coupling: at these ages $u>.58$ and $z_-(1,20)=1$, as $1.74(2^q-1)e^{.58\ell}>1$. Each review has conditional success probability at least $2/5$ because $\lceil20s\rceil/s\le21$. On success stability becomes at least $s+4s^{6/7}$. From one, six consecutive successes reach at least $5,17,61,193,557,1457$ successively. Each step is the previous integer $a$ plus $4\lfloor a^{6/7}\rfloor$, verifiable by seventh powers. Couple the success indicators to independent coins of probability $2/5$ from below. The expected number $N$ of reviews to dominate 1200 is at most the mean waiting time for six consecutive coin successes, $\sum_{j=1}^{6}(5/2)^j=25935/64<406$ (solve the first-step equations for the current run length). The elapsed time $\tau$ is at most $24001N$. Discounted training followed by the continuation at 1200 gives
$$
 V_\beta(1200,0)-V_\beta(10,0)\le\mathbb E[\tau+pN].
$$
This uses $0\le V_\beta\le1/(1-\beta)$, $1-\beta^\tau\le(1-\beta)\tau$, and nonnegative recall during training. Passing to the centered limit bounds the fresh continuation span by $406(24001+p)$.

**Exclusion.** Against a review now, the advantage of waiting to $k$ and then reviewing is at most
$$
 2\sqrt{200k/c}-(k-645)30/p+406(24001+p).
$$
The first term upper-bounds the extra recall by integrating $\sqrt{200/(cj)}$. The span bounds the difference of the two expectations of fresh bias. For each row the displayed expression is negative at $K$ and strictly decreasing thereafter. Both signs can be checked by rational squaring: $[(K-645)30/p-406(24001+p)]>2\sqrt{200K/c}$ and $K(30/p)^2>200/c$. This proves the finite cutoffs without a stability grid. The signs of the two action advantages still depend on the comparisons at admissible finite ages.

### Stability interpolation for the undiscounted continuation

For either diagnostic price and $D=10$, every fresh vanishing-discount bias is locally Lipschitz in $\log s$. The bound below is uniform in discount near one and in the choice of subsequence. This gives a modulus for the **true** bias between stability nodes. It does not determine the bias values at the nodes.

Choose a positive invariant floor $d$ below the stabilities of interest, as in the reachability proof. Write $U_\beta(s)=V_\beta(s,0)-V_\beta(d,0)$ and $g_\beta=(1-\beta)V_\beta(d,0)$. Fix $0<g_0<30/p$ and take discounts sufficiently near one that $g_\beta\ge g_0$. All constants below may depend on the law, $d$ and $p$.

First, $0\le U_\beta(s)\le C(1+s)$ on $s\ge d$. For the upper bound, choose $S$ so large that the expected review drift in stability at $s\ge S$ is at most $-su/2$. This follows from $z_+-s\le A(e^k-1)s^{1-\gamma}u$ and $z_-\le b(1+s)^q e^\ell$. Put $H=1/(cg_0)$. By the integral inequality preceding (4), a complete cycle at $s\ge S$ has expected reward in excess of $g_0$ times its length at most $Hsu$, since $p\ge1$. Adding the expected increment in $2Hs$ gives a nonpositive result. Stop on the first fresh drop below $S$ or at a fixed date $T$. The single unfinished rest interval has excess at most $1+Hs$ at its starting stability. Summing the cycle inequalities shows that the expected stopped excess is at most $1+2Hs_{\rm initial}$. Abel summation gives the same upper bound on the discounted prefix, also upon replacing $g_0$ by $g_\beta$. At exit the centered continuation is at most $U_\beta(S)$ by order. This last quantity is uniformly bounded by training from $d$ to dominate $S$ as in the hitting comparison. This proves the linear bound, including below $S$. In what follows enlarge $S$ when needed.

For an optimal fresh first-review age $m$, including $m=\infty$ for perpetual rest, there is a constant $C_1$ such that
$$
                \sum_{j=0}^m\beta^j\le C_1s.                         \tag{6}
$$
Choose $J=\lceil C_2s\rceil$ so that $R(s,J)\le g_0/2$; $J\le(C_2+1/d)s$. The centered reward before $J$ is at most $J$. Any finite review has centered continuation at most $C'(1+s)$ by the linear bound and $z_+\le C_d s$ for $s\ge d$. Every date from $J$ on before or at review contributes at most $-g_0/2$ before discount. Since $U_\beta(s)\ge0$, this bounds the remaining discounted length and gives (6). On $d\le s\le S$ it also bounds the *integer* optimal ages by one finite $M$ for all sufficiently large discounts: choose $M>C_1 S+1$ and then $\beta$ so close to one that $\sum_{j=0}^M\beta^j>C_1 S$. In particular $R(s,m)\ge R(d,M)>0$ there.

Here are the derivative estimates. Let $D_\pm=\partial_{\log s}\log z_\pm$ at fixed integer age and use the order bounds $0\le D_\pm\le1$ of 05 §6. At almost every $s$, for $m<\infty$ write $R=R(s,m)$, $u=1-R$. Then
$$
 0\le\partial_{\log s}R(s,j)
   =R(s,j)(1-R(s,j)^2)/2\le u\qquad(0\le j\le m).
$$
When differentiating the discounted renewal payoff at fixed $m$, (6) bounds the derivative of its recall sum by $C_1su$. The derivative of its mixing probability, times the span of its two successor values, is also at most $C_3su$, by the linear bound and $s\ge d$. All derivative terms other than transmission of $U_\beta'$ therefore total at most $C_4su$. For $m=\infty$ there is no transmission and the direct derivative is at most $C_1s$, using (6).

There is a weight $w(s)=s+b_0$, with $b_0>0$ independent of $\beta$, such that for every *finite maximizing* $m$,
$$
        w(s)-\mathbb E[w(z)D_{\pm}]\ge su/2.                         \tag{7}
$$
In fact the left side is $s(1-\mathbb E[\partial_s z])+b_0(1-\mathbb E D_\pm)$, with branch probabilities taken at the original state. Since $\partial_s z_+\le z_+/s\le1+C s^{-\gamma}u$ and $\partial_s z_-\le z_-/s$, the first term is at least $su/2$ for sufficiently large $S$ and all $s\ge S$. On $[d,S]$ it is bounded below by $-C_5u$. On that compact interval the explicit success formula gives
$$
 1-D_+\ \ge\ \frac{\gamma A s^{-\gamma}(e^{ku}-1)}
                              {1+A s^{-\gamma}(e^{ku}-1)}
           \ \ge\ c_1 u
$$
for some $c_1>0$. The other term in differentiating $u$ has favorable sign. Since $1-\mathbb E D_\pm\ge R(d,M)c_1 u$, a sufficiently large $b_0$ proves (7) there as well.

For fixed $\beta$, 05 §6 gives a finite global Lipschitz constant for $V_\beta$ in log stability. Put $L_\beta=\operatorname{ess\,sup}_{s\ge d}|\partial_{\log s} U_\beta(s)|/w(s)$. Differentiate at an almost-everywhere point of differentiability for the value and every fixed-age action. This is legitimate since the finite-age successor maps are locally piecewise smooth with strictly positive derivatives on their smooth branches (05 §6), and there are only countably many integer ages. A maximizing branch touches the differentiable value from below, so their derivatives agree there. Such a branch exists, since at fixed $\beta,s$ first-review rewards converge to the perpetual-rest reward as $m\to\infty$. For finite $m$, the derivative is at most
$$
 C_4su+\beta^{m+1} L_\beta\,\mathbb E[w(z)D_\pm].
$$
Take $C_6\ge\max(2C_4,C_1)$. By (7) the last display is at most $[C_6+\beta(L_\beta-C_6)_+]w(s)$. The same bound holds at an infinite maximizing age by (6). Taking the essential supremum gives $L_\beta\le C_6$, independent of discount near one. Integration and passage to a centered limit now give, for $d\le a\le b$,
$$
        0\le h_p(b,0)-h_p(a,0)
          \le C_6\bigl[(b-a)+b_0\log(b/a)\bigr].                 \tag{8}
$$

A certificate based on a stability mesh can use (8) to enclose continuation values between verified mesh bounds. To establish a strict reversal it must still bound the **centered Bellman values at the mesh nodes** sufficiently tightly to separate the competing actions. In particular, the stability regularity does not turn the diagnostic's floating-point node values into enclosures.

### A comparison of disjoint sets of first-review ages

One can prove a price reversal without determining the exact age at which it occurs. For fixed stability $s$, let $C_p(s,k)$ be the renewal **cost** above, including optimal fresh continuation. At a positive gain its minimum is attained at finite age, and the costs tend to infinity with $k$ at fixed $s,p$. Choose a positive integer $b$ and put
$$
        D_p(b)=\min_{0\le k<b}C_p(s,k)-\min_{k\ge b}C_p(s,k).
$$
If $D_{p_1}(b)>0>D_{p_2}(b)$ for $p_1<p_2$, the ties-passive sets fail to nest. Indeed at $p_2$ let $j$ be the **last** minimizing age. It is below $b$. At age $j$ every delayed review has strictly greater cost, after subtracting the common prefix. At $p_1$ a minimizer at or beyond $b$ strictly beats reviewing at $j$. Thus rest and review are respectively strictly optimal at the same $(s,j)$. This criterion compares the best complete review plans on either side of the proposed age, which can separate them more clearly than comparing neighboring dates.

At $D=10$, $s=150{,}000$, $b=57{,}500$, the observed values of $D_p(b)$ were:

| Interpolation | Nodes | $p=5{,}000$ | $p=100{,}000$ |
|---|---:|---:|---:|
| Cubic | 650 | +439.13 | −746.91 |
| Cubic | 900 | +429.70 | −911.56 |
| Linear | 1,100 | +355.87 | −3,719.75 |

The diagnostic includes ages $b-1$ and $b$ explicitly. Run it with `--split-first-review`; for the second cubic row add `--nodes 900 --upper-log-stability 10 --upper-log-age 12 --age-step .009 --integer-ages 800`, and for the linear row add `--linear --nodes 1100 --upper-log-stability 10 --age-step .01 --integer-ages 800`. The magnitudes vary across grids. These are candidates for strict inequalities in the criterion.

**Certified bounds for this test.** For the two prices the continuous model has $g(5000)\ge1/5$ and $g(100000)\ge1/250$. At the split-test stability, all successors are in $[1,500{,}000]$: at the upper end $z_+\le150000+5.2\,(150000)^{.87}\,(1.85)<500000$; the lapse is bounded below even at age zero. The fresh span on this interval is at most $30{,}000{,}000+16{,}000p$. Consequently no fresh first review at or beyond $10^9$ days at the lower price, or $10^{12}$ at the higher price, can beat review at zero. Substitute these span and gain bounds into $2\sqrt{sk/c}-gk+\mathrm{span}$; the expression is strictly negative and decreasing on each respective tail. This excludes the tail from consideration when deciding **which side contains a global minimizer**. At the earlier $s=200,e=645$ candidate the stronger gains likewise sharpen the respective delay cutoffs to $10^8$ and $1.5\cdot10^{10}$.

**Proof of the certified bounds.** Build a finite virtual controller with grid $2^i(1+j/512)$, $0\le i\le23$, $0\le j<512$, and upper endpoint $2^{24}$. Its deterministic review ages are specified by the verifier. Round both successors down to grid levels, clip at the upper endpoint and round the virtual success probability down. All lapse successors in use are at least one. The ordered coupling realizes at least this controller's reward in the continuous arm. For each grid state $i$ with chosen age $m_i$, integrate the decreasing recall on $[0,m_i+1]$ to obtain a lower bound $a_i$ for total recall. With the certified virtual transition matrix $P$, test the inequality
$$
             a_i-p+(PH)_i-H_i\ \ge\ G(m_i+1)
$$
at **every** state. The floating-point solve only chooses the potential $H$; the verifier checks the inequality with directed rounding. It proves it for $G=1/5$ and $G=1/250$, respectively. Sum the inequalities over completed cycles up to any deterministic date; a cycle's duration is known before its outcome. The potential on the finite grid and the single unfinished cycle are bounded, so division by elapsed time gives the stated gain lower bound. State independence transfers it to all starts.

For the span computation the verifier uses a second virtual controller from one with 128 subdivisions per octave. It reviews at $\max(20,\lceil s\rceil)$, rounds down after a success, and restarts at one after a failure. Each step certifies that the real lapse successor protects that floor. If reaching the current level takes expected duration $t$ and $n$ reviews, the next level takes $(t+m+1)/r$ days and $(n+1)/r$ reviews: reaching the next level requires a geometrically distributed number of independent attempts from one. Upward rounding gives at most $24{,}942{,}321$ expected days and $14{,}120$ expected reviews to dominate $500{,}000$. Apply the discounted hitting comparison and take a centered limit. [Executable gain and span certificate](../certificates/fsrs_average_gain.jl)

These bounds are one-sided certificates for the actual continuous model. Certifying the particular pair of prices and split in this diagnostic would require enclosures of the two renewal cost differences. The gain comparison below establishes a reversal independently.

### Two-sided gain certificates at the diagnostic prices

For difficulty ten the optimal **continuous-state average gain** satisfies
$$
   0.2049 < g(5000) < 0.233,\qquad
   0.004245 < g(100000) < 0.0045 .
$$
The lower endpoints follow from the directed minima in the finite-controller certificate above. The two upper bounds hold for all policies, including ones that wait indefinitely. They narrow the gain term in $C_p(s,k)$ at both prices; they do not fix the differences of fresh continuation values.

**Renewal inequality.** Write $v=1-\gamma$, $u=1-r$, and $x=(r^{-2}-1)/c$ so the review age is $m=sx$. Seek an increasing piecewise-linear function $H$ and a proposed gain ceiling $G$. During the cycle ending with this review the sum of pre-action recalls is at most $1+(2s/c)(1/r-1)$ by integration. Thus a sufficient condition is
$$
 \Phi(s,r)=1-p-G+s a(r)+rH(z_+)+(1-r)H(z_-)-H(s)\le0,\qquad
 a(r)=\frac{(1/r-1)(2-G-G/r)}{c}.
$$
It bounds the expected excess of the actual cycle reward over $G(m+1)$ plus its potential increment. A zero-age review satisfies it directly. The certificate uses $H$ linear between the 32 dyadic subdivisions of every octave starting at $d=2^{-6}$; the upper endpoint is $S=2^{28}$ at the lower price and $2^{26}$ at the higher. Beyond $S$ the slope is a positive constant $K$. The supplied integer ordinates are witnesses; the proof only uses the checked inequalities. They were found by numerical policy iteration on fresh states using linear interpolation, then scaling the relative values by $0.99$ and rounding. The verifier checks the invariant floor $z_-(d,1)=d$, so a start at $d$ suffices by gain state independence.

**Compact region.** Partition $[d,16S]\times[0,1]$ into rectangles, initially aligned with the knots of $H$. Discard rectangles whose age range contains no positive integer. Both successors increase with $s$ at fixed $r$ and decrease with $r$ at fixed $s$. On a rectangle this bounds $H(z_+)$ and $H(z_-)$ at the highest stability and lowest recall; the larger possible success probability then bounds their mixture. The maximum of $a(r)$ is at $r=G$ clipped to the rectangle. If this direct upper bound for $\Phi$ is positive, check its midpoint plus a bound on its variation. At smooth points the derivatives are
$$
 \begin{aligned}
 \Phi_s &= a+rH'_+\partial_s z_+ +(1-r)H'_-\partial_s z_- -H'(s),\\
 \Phi_r &= s\frac{2(G-r)}{cr^3}+H(z_+)-H(z_-)
             +rH'_+\partial_r z_++(1-r)H'_-\partial_r z_- .
 \end{aligned}
$$
Here $H'_\pm$ ranges over all slopes on the successor interval. Use both derivatives at a change of lapse branch and all crossed linear pieces; continuity gives the same variation bound along each coordinate segment. The verifier applies this test only away from $r=0$. It bisects unresolved rectangles and requires every final upper bound to be nonpositive. MPFR encloses the elementary functions, and basic binary64 interval operations round outward. The runs cover 72,516 rectangles at price 5,000 and 65,912 at price 100,000, counting internal rectangles as well.

**Exterior and finite horizons.** Let $T=16S$, $B=\max_{t\ge d}(H(t)-Kt)$, and $J=\max(0,B-H(T)+KT)$. The maximum defining $B$ is reached at a grid knot since the extension has slope $K$. For $s\ge T$, $z_+\ge s$, and $z_-\le b e^\ell s^q$ by concavity of the power. Consequently $(\Phi-1+p+G)/(s u)$ at $u>0$ is at most
$$
 \frac{(2-G)/r-G/r^2}{c}-K+
 K\left[A T^{-\gamma}\min\{r(e^k-1),e^{k-1}\}+b e^\ell T^{q-1}\right]+J/T .
$$
For the first branch of the minimum use convexity of the exponential. For the second, $r(e^{ku}-1)/u\le kr e^{k(1-r)}\le e^{k-1}$ since $k=1.0461>1$. The verifier checks the displayed bound on 8,192 recall intervals by maximizing its rational term at $2G/(2-G)$ clipped to the interval. Its right-hand side is nonpositive. Finally $K\ge (2-G)^2/(4cG)$, so the integral bound used before (4) shows that any unfinished rest interval has excess reward at most $H(s)+C$ for a fixed constant $C$. Summing the complete-cycle inequalities through a deterministic horizon leaves this potential available to pay for the unfinished cycle. Division by the horizon and passage to the limit give $g(p)\le G$. [Executable upper-bound certificate](../certificates/fsrs_average_gain_upper.jl) and [the 5,000](../certificates/fsrs_gain_upper_5000.txt) and [100,000 potential witnesses](../certificates/fsrs_gain_upper_100000.txt).

### Bounding continuation differences without choosing a reference value

The diagnostic sign test admits a sufficient condition involving only derivatives of fresh values. In particular it need not compare the absolute bias of two separately approximated policies. Here is the condition for the continuous FSRS arm.

Fix a positive invariant floor $d$ and work on $s\ge d$. Write $J_m=\sum_{j=0}^m\beta^j$, $b_m=1/J_m$, $L=m+1$, and $B_m=\sum_{j=0}^m\beta^jR(s,j)-\beta^m p$. Include $m=\infty$ with $b_\infty=1-\beta$, zero review charge and zero successor coefficient. If $K_mH$ is the expected fresh continuation on review at $m$, define
$$
 T_\beta H(s)=\max_m\{(1-b_m)H(s)+b_m[B_m+\beta^L K_mH]\}.
$$
The continuation coefficients sum to $\beta$ for every age. At the discounted fresh value every original renewal inequality holds, with at least one equality. Multiplying each by $b_m>0$ gives exactly the fixed point of $T_\beta$. Conversely the same argument reverses. This normalization lets the iterations compare the *shape* of the fresh value: adding a constant to $H$ adds $\beta$ times that constant to every branch.

Write $w(s)=\partial_{\log s}H(s)$, and use integration measure $dt/t$. After subtracting the common $\beta H(s)$, the score of $m$ is $b_m B_m+\int\omega_m(t)w(t)\,dt/t$, where
$$
 \omega_m(t)= b_m\beta^L\left(r\,\mathbf1_{s<t\le z_+}-(1-r)\,\mathbf1_{z_-<t\le s}\right).
$$
Thus, given proposed pointwise slope bounds $l\le w\le v$, an age can be excluded as a maximizer when it loses to some competitor even after integrating $v$ on the positive part of their kernel difference and $l$ on the negative part. At age zero the kernel vanishes. For positive finite ages define the positive linear operator
$$
 A_m w=rD_+ w(z_+)+(1-r)D_- w(z_-)
             +\frac{r(1-r^2)}{2}\int_{z_-}^{z_+} w(t)\,dt/t ,
$$
where $D_\pm=\partial_{\log s}\log z_\pm$ at **fixed review age**. This is the log-stability derivative of $K_mH$, by differentiation of the branch probabilities as well as their destinations. For $m=0$ take $A_0w=w(s)$ directly.

**Invariant bounds criterion.** Suppose $0\le l\le v$ are locally bounded measurable functions, $v$ is polynomially bounded at infinity, and for almost every $s$ each age still eligible to maximize satisfies
$$
 l(s)\le B_m'(s)+\beta^L A_m l(s),\qquad
 B_m'(s)+\beta^L A_m v(s)\le v(s).
$$
The prime denotes the log-stability derivative. The infinite-age inequalities omit the successor term. Then the *true discounted fresh value* satisfies $l\le\partial_{\log s}V_\beta(s,0)\le v$ almost everywhere. If the same bounds satisfy the conditions for a sequence of discounts tending to one, they bound all fresh differences of the corresponding pointwise centered limits by integration.

**Proof.** Start with a primitive of $l$ in log stability. At every iteration the branch derivatives are $(1-b_m)w+b_m[B_m'+\beta^L A_mw]$. Positivity of $A_m$ and the two inequalities preserve the proposed bounds at every maximizing branch. For fixed discount the branches share a local Lipschitz bound: their destinations remain compact for $s$ in a compact interval, the probability derivative is bounded, and the discounted recall derivatives sum to at most $1/(1-\beta)$. The infinite-age branch is the limit as $m\to\infty$, so a maximizing branch exists. Almost everywhere the maximum and all finite branches are differentiable, and their derivatives agree at a maximizing branch. Composition with the successors preserves the required almost-everywhere statements by the strictly positive derivatives from 05 §6. This proves invariance. To justify passage from iteration to the discounted value even for an unbounded primitive, after $n$ steps every possible stability satisfies $(s')^\gamma\le s^\gamma+n\gamma A(e^k-1)$ by concavity. The terminal discrepancy is at most $\beta^n$ times a polynomial in $n$ at fixed initial stability; the discounted value itself is bounded. Pointwise convergence and integration of the uniform derivative bounds finish the proof.

For the first-review comparison at average gain, the unnormalized $K_mH$ has the same signed integral kernel with multiplier one in place of $b_m\beta^L$. Once valid slope bounds are available, differences of competing continuation values can therefore be checked by a single signed integral, with no reference-state constant. The criterion above remains to be verified with bounds narrow enough for the two FSRS prices. The numerical slopes of a fitted potential alone do not meet its hypothesis.

### Finite secant conditions at 50,000 days

At $D=10,s=50{,}000$, put $b=29{,}300$ and let $P_p$ be the supplied upper-gain potential at price $p$ multiplied by $100/99$. Write $\Delta F(x,y)=F(y)-F(x)$ and let $h$ denote the true fresh bias. The following sufficient conditions use only differences between specified successors. For an earlier and a later review age, write $r_e,r_l$ for their recalls, $L_e,L_l$ for their lapse successors and $Z_e,Z_l$ for their success successors. In each row compare the fixed age against every integer in the given range.

| Price | Fixed age | Competing ages |
|---:|---:|---:|
| 5,000 | 35,600 | $0$ through $29{,}299$ |
| 100,000 | 27,100 | $29{,}300$ through $10^{12}-1$ |

Suppose for both rows $|\Delta h-\Delta P_p|\le\epsilon\Delta P_p$ on $(L_e,L_l)$ with $\epsilon=1/10$, and on $(L_l,Z_e)$ and $(Z_e,Z_l)$ with $\epsilon=1/1000$. Then the ties-passive sets of these two biases fail to nest at some age below $29{,}300$ at this stability.

**Proof.** The difference of the two expected continuations, later minus earlier, is exactly
$$
 (1-r_e)\Delta h(L_e,L_l)-(r_e-r_l)\Delta h(L_l,Z_e)+r_l\Delta h(Z_e,Z_l).
$$
The three differences have ordered endpoints by monotonicity in review age. For $i<j$, the sum of recalls on dates $i+1$ through $j$ lies between the integrals on $[i+1,j+1]$ and $[i,j]$. Use the lower integral and $g<0.233$ for the later fixed age at the lower price, and the upper integral and $g>0.004245$ for the earlier fixed age at the higher price. Directed interval arithmetic gives a net advantage above 5 in the first row and above 50 in the second, including the stated secant errors. The verifier covers the integer ranges in 477 and 1,190 subintervals respectively. For $m\ge10^{12}$ in the second row, the added centered recall plus the continuation change from delaying the fixed review is at most $2\sqrt{50000m/c}-.004245(m-27100)+30{,}000{,}000+16{,}000p$. This is negative at $10^{12}$ and strictly decreasing thereafter. The span bound applies since all successors are in $[1,500000]$. Thus the disjoint-ages criterion gives the claim. The sign check establishes the implication; the secant inequalities for the actual bias are open. [Executable comparison](../certificates/fsrs_average_secants.jl)

### Large-stability expansion and the limiting review date

For capped FSRS at fixed difficulty and fixed price $p>1$, let $g=g(p)$ and $h(s)=h_p(s,0)$ be any reference-centered vanishing-discount fresh value. Write $v=1-\gamma=0.8633$, $A=e^{1.6474}(11-D)$ and $k=1.0461$. Define
$$
 y_* = \max\{1,(2-g)/(2g)\},\quad r_*=1/y_*,\quad
 K=\frac{2y_*-g y_*(y_*+1)}{c},\quad
 B=KA r_*\frac{e^{k(1-r_*)}-1}{1-r_*},
$$
using $k$ for the last quotient at $r_*=1$. Then
$$
                    h(s)=K s+B s^v+o(s^v).
$$
In particular the leading coefficient is determined by the gain and the forgetting curve. The first correction also depends on success growth. For any positive $a$, if the current integer age satisfies $e/s\to a$ as $s\to\infty$, every optimal first-review age $m\ge e$ satisfies
$$
                m/s\ \longrightarrow\ \max\{a,(y_*^2-1)/c\}.
$$
This locates the review to $o(s)$ days. It allows different integer decisions within that error.

**Proof of the expansion.** Normalize $h(d)=0$ at an invariant floor. We have $0<g<1$ by the gain bounds above and $0\le h(s)\le C(1+s)$ by the stopped-cycle linear bound preceding (6). That proof applies at every fixed $p>1$ and difficulty: choose $0<g_0<g$ for the discounted centering and use the negative large-stability drift. The fresh renewal maximum is attained, and age zero cannot maximize since it pays $1-p<g$ and returns to the same state.

For a finite positive review age $m$ write $r=R(s,m)$, $u=1-r$, $y=1/r$, $x=m/s$, and $a_g(r)=[2y-gy(y+1)]/c$. The integral of centered recall on $[0,m]$ is $su a_g(r)$. The sum on the integer dates $0,\ldots,m$, less $g(m+1)+p$, lies between this integral minus $g+p$ and this integral plus $1-g-p$. The strictly concave quadratic in $y\ge1$ has its unique maximum $K$ at $y_*$.

Use comparison functions $H_b(s)=Ks+b s^v$. With $z$ the random fresh successor, the following estimates are uniform over all positive ages as $s\to\infty$:
$$
 \begin{aligned}
 \mathbb E(z-s)&=-su+r A s^v(e^{ku}-1)+u\,O(s^q),\\
 \mathbb E(z^v-s^v)&=-u s^v+u\,O(s^{v-\gamma}+s^{qv}).
 \end{aligned}
$$
Indeed the lapse successor is $O(s^q)$ with $q=0.3246<v$, and concavity bounds the success increment of the power by $v s^{v-1}(z_+-s)$. Consequently the centered cycle reward plus the expected change of $H_b$ is at most
$$
 1-g-p+u\left\{s[a_g(r)-K]+s^v
  \left[KA r\frac{e^{ku}-1}{u}-b+o(1)\right]\right\}.                 \tag{9}
$$
The corresponding lower bound has constant $-g-p$ and the same uniform error order. For $b>B$, the second bracket is strictly negative in a neighborhood of $r_*$. Outside it $a_g(r)-K$ is bounded strictly below zero, including near $r=0$, where it tends to minus infinity. Thus $H_b$ satisfies every upper renewal inequality at all sufficiently large $s$.

For $b<B$ and $r_*<1$, choose $m$ nearest to $s(y_*^2-1)/c$. Then $r-r_*=O(1/s)$, $u$ stays bounded below and $s[a_g(r)-K]=O(1/s)$ by the quadratic maximum. The positive $s^v$ term dominates the constant cost in the lower bound. For $r_*=1$ choose $m=\lceil\sqrt{s}\rceil$. Then $u$ is of order $s^{-1/2}$, $s[a_g(r)-K]=O(\sqrt{s})$, and $(g+p)/u=O(\sqrt{s})$. Since $v>1/2$, the same lower inequality holds. In each case one feasible review age makes the centered cycle reward plus the expected change of $H_b$ nonnegative.

To compare these inequalities with $h$, stop at the first fresh stability below a fixed sufficiently large $S$, or after $n$ reviews. For the upper comparison choose an $h$-maximizing age at each step, and for the lower one use the displayed feasible age. In both cases the ages are positive. For large $s$ the conditional stability drift is at most $-su/2$, and the drift of $s^2$ is nonpositive: a success increases $s^2$ by $O(u s^{1+v})$ while a lapse loses $s^2-O(s^{2q})$. Since $s u(s,1)$ tends to $c/2>0$, the first bound gives finite mean exit time in review steps. The second gives a uniform second-moment bound on the stopped stability. The functions $h$ and $H_b$ grow at most linearly, so their expected contribution on survival through $n$ tends to zero by Cauchy–Schwarz. Iterating the renewal inequalities for $h-H_b$ and letting $n$ grow now gives $h\le H_b+C_S$ for $b>B$ and $h\ge H_b-C_S$ for $b<B$, using boundedness on $[d,S]$. Squeezing $b$ to $B$ proves the expansion.

**Proof of the date limit.** Adding back the common centered recall prefix, the optimal first review from age $e$ maximizes the fresh renewal score over $m\ge e$. Dividing by $s$ gives, uniformly on compact intervals of $x=m/s$,
$$
 F(x)=2(\sqrt{1+cx}-1)/c-gx+K(1+cx)^{-1/2}
$$
up to $o(1)$, by the integral bounds, $z_+=s+O(s^v)$ and $z_-=O(s^q)$. The maximizing ratios stay bounded: the recall integral grows as $O(\sqrt{x})$, the continuation divided by $s$ is bounded uniformly over all ages, and the term $-gx$ tends to minus infinity. Now $F(x)-K=(1-r)(a_g(r)-K)$. When $y_*>1$ this is $-(1-r)g(1/r-y_*)^2/c$, strictly decreasing for $x>(y_*^2-1)/c$ and strictly negative for $0<x<(y_*^2-1)/c$. When $y_*=1$, $K-a_g(r)$ is strictly increasing in $x>0$, so $F$ is strictly decreasing there. In either case the maximizer on $x\ge a>0$ is unique. Uniform convergence, boundedness of maximizing ratios and approximation of that maximizer by admissible integer ages yield the asserted limit.

**An all-ages consequence for two fixed prices.** Write $x_p=(y_*^2-1)/c$. When $g(p)<2/3$, there is a constant $C_p$ such that, for every sufficiently large stability $s$, all integer ages below $x_p s-C_p s^v$ are strictly passive and all above $x_p s+C_p s^v$ are strictly active. When $g(p)\ge2/3$, all ages above $\epsilon s$ are strictly active at sufficiently large $s$, for each fixed $\epsilon>0$. In particular, fix $1<p_1<p_2$ with $g(p_2)<2/3$. At every sufficiently large stability the entire ties-passive set at $p_1$ is contained in that at $p_2$. The stability bound here depends on the two prices; it supplies no uniform cutoff for all pairs of prices.

To prove this, let $S_s(m)$ be the fresh renewal score (centered cycle reward plus expected fresh continuation). The regularity estimate (8) gives a uniform Lipschitz constant for $h$ in ordinary stability on $[d,\infty)$. The proof there uses only $p>1$, a positive lower bound on the gain, and the fixed-difficulty transition estimates, so it applies at the prices considered here. We claim, uniformly in the integer $m\ge0$,
$$
 S_s(m+1)-S_s(m)=r-g-\tfrac c2 K r^3+O(s^{-\gamma})
                  =F'(m/s)+O(s^{-\gamma}).                            \tag{10}
$$
Indeed the recall change in one day is $-cr^3/(2s)+O(1/s^2)$ by the second derivative bound. The difference between the success and lapse fresh values is $Ks+O(s^v)$ uniformly, by the expansion and the successor bounds. The displacements of the two destinations over the same day are $O(s^{v-1})$ and $O(s^{q-1})$: differentiate their uncapped formulas in recall, use the one-day recall change, and use that taking the minimum with $s$ is nonexpansive. The Lipschitz bound controls the effect of both displacements. Adding the extra centered date proves (10).

For $g<2/3$, $x_p>0$, and $F'(0)=1-g-cK/2<0$ since the interior maximum $K$ strictly exceeds $a_g(1)=2(1-g)/c$. Hence $S_s(m)$ is strictly decreasing throughout a fixed neighborhood of $m/s=0$ at large $s$. None of these ages can maximize the fresh score: $S_s(0)=h(s)+1-p-g<h(s)$. All fresh maximizers must therefore have $m/s\to x_p$, by the same compactness and uniform convergence used for the date limit. At $x_p$ the maximum is nondegenerate, as follows from the square formula for $F-K$ and $r_*<1$. By (10), in a fixed neighborhood of $x_p$ every forward increment is strictly positive below $x_p-C s^{-\gamma}$ and strictly negative above $x_p+C s^{-\gamma}$ in scaled age, with $C$ sufficiently large. Beyond that neighborhood $F'<0$ is bounded away from zero, since $F'$ tends to $-g$. Thus every fresh maximizer lies in the stated window (enlarge $C_p$ for integer rounding). From any age below it, some later age beats review now. Above it the score strictly decreases at every subsequent date. For $g\ge2/3$, $F'$ is strictly negative on $[\epsilon,\infty)$ by the quadratic formula for $a_g$ and is again bounded away from zero. Equation (10) proves the strict active conclusion there.

Finally $g$ is convex as the pointwise limit of normalized discounted optima, each a supremum of affine functions of price. It is nonincreasing, positive at every finite price, and tends to zero by the $O(1/p)$ drift estimate preceding (4), whose upper-bound argument uses only fixed finite FSRS coefficients. It follows that $g(p_1)>g(p_2)$ and hence $x_{p_1}<x_{p_2}$ when $g(p_2)<2/3$. Choose a positive constant strictly between these two scaled dates. At large stability, ages below their separating date are strictly passive at $p_2$ and ages above it are strictly active at $p_1$. This proves containment even in the two windows where individual integer decisions have not been located. It covers the two diagnostic prices since both certified gains are below $2/3$.

### The exact high-price limit is a reward per review

Fix the difficulty, an invariant floor $d>0$ as above, and $c=19/81$. Consider the following process on fresh stabilities $s\ge d$, counting time in **reviews**. A training review chooses an integer $m\ge1$, pays zero reward and has the original successor distribution $K_m(s,\cdot)$. A harvesting review pays $s$ and moves deterministically to $L_\infty(s)=\min\{s,b[(1+s)^q-1]e^\ell\}$. Define $\Lambda$ as the supremum of $\int s\,\mathbf1_{\rm harvest}\,d\mu$ over invariant state-action probability measures with finite second stability moment. Then
$$
                            \lim_{p\to\infty} c p g(p)=\Lambda.        \tag{11}
$$
It is also the supremum of achievable long-run expected harvest per review from the floor. At $D=10$ the continuous arm has $97.07<\Lambda\le101.5$. The limit identifies both the gain and the time scale relevant to a two-price comparison with a high upper price.

**Moments and review counts.** For each integer $j\ge2$, at all sufficiently large $s$ the expected increment of $s^j$ at a review is at most $-u s^j/2$. Indeed the success increment is $O(u s^{j-\gamma})$, while a lapse loses $s^j-O(s^{qj})$. This includes harvest with $u=1$. At bounded stability the increment is bounded above. Since $m\ge1$, $s u(s,1)$ is bounded below for $s\ge d$. Thus on the entire interval the drift is at most $C_j-\eta_j s^{j-1}$ for constants $C_j,\eta_j>0$. Measured at completed reviews, empirical measures consequently have uniformly bounded third moment if $j=4$ and the initial state is fixed. This also holds with a deterministic **calendar** deadline, upon dividing by the expected number of completed reviews whenever this number is at least one. Whether a review completes by the deadline is decided before its outcome; summing conditional drifts therefore bounds the expected sum of $s^{j-1}$ by $(C_j\mathbb E N+s_{\rm initial}^j)/\eta_j$.

**Upper bound.** Fix $0<\lambda<\limsup cpg(p)$ and choose a sequence of prices tending to infinity whose gains exceed $\rho=\lambda/(cp)$. At each such price use a maximizing renewal selector from the original arm. All its ages are positive since $1-p<g$. It attains the gain: the age-dependent bias is bounded below by immediate review and above by $C_p(1+s)$ using its renewal representation, the fresh linear bound, and the integral bound on total positive centered recall. The second-moment drift gives $\mathbb E s_T^2\le s_{\rm initial}^2+C T$, so the terminal bias divided by $T$ vanishes in the telescoped Bellman equation. Choose a sufficiently distant deterministic deadline at each price. The final unfinished interval contributes at most $1+s_T/(c\rho)$ recall in excess of $\rho$ times its length, hence $o(T)$ in expectation at fixed price. The expected number of completed reviews tends to infinity since each successive review has finite delay. We may therefore choose deadlines with expected review counts tending to infinity and with
$$
 \int W_{p,\lambda}(s,m)\,d\mu_p\ \ge 1,\qquad
 W_{p,\lambda}=\frac{\sum_{j=0}^m R(s,j)-\rho(m+1)}{p},
$$
where $\mu_p$ is the expected counting measure of completed reviews divided by its total mass. This inequality charges one unit per review.

Give the positive integers their one-point compactification, with harvest at the added point. For each bounded continuous test function of stability the expected successor test is continuous in $(s,m)$, also at harvest since $r\to0$ and the lapse destination tends to $L_\infty(s)$ locally uniformly. The moment bound gives a weakly convergent subsequence. The flow imbalance tested against any bounded continuous function is at most twice its supremum norm divided by the expected review count, by telescoping. The limit is therefore invariant with finite second moment. On $m\le M$, $W_{p,\lambda}\le(M+1)/p$. Globally $W_{p,\lambda}\le1/p+s/\lambda$ by integrating the recall curve and maximizing the centered integral. The set $m>M$ including harvest is both closed and open. Uniform integrability of $s$ allows passage to the limit on this set, and then $M\to\infty$ gives $1\le \int s\mathbf1_{\rm harvest}\,d\mu/\lambda$. This proves the upper bound in (11). The same occupation argument at deterministic review counts bounds the proxy process's achievable average by $\Lambda$.

**Lower bound.** Let an admissible invariant measure have mean harvest $v_0>\lambda>0$, and use its conditional action distribution to realize a stationary process. Choose $S$ so large that $\sqrt{\Pr(s_0>S)\,\mathbb E s_0^2}<(v_0-\lambda)/3$. Cauchy–Schwarz and stationarity show that discarding paths **by their initial state** $s_0>S$ loses at most this amount of expected harvest per review on every date of a block. For each block length $n$ there is therefore an initial state $x\le S$ and a deterministic contingent policy tree of depth $n$ with expected total harvest at least $n(\lambda+\delta)$ for some fixed $\delta>0$. This follows by averaging over the initial state and the policy's randomization, allowing an arbitrarily small slack. The tree is finite because a review has at most two outcomes.

From the floor, prepare to dominate $S$ by age-one reviews. The number $J$ of these reviews and their elapsed time have finite means independent of $n,p$. In the original arm simulate the tree from $x$ with its specified training ages. At a harvesting node with current simulated stability $z$, wait to age $\lfloor c z p^2/\lambda^2\rfloor$ and review; use the harvest continuation subtree on either outcome. For each fixed tree, as $p\to\infty$ its expected centered reward divided by $p$, counting charges, converges to expected proxy harvest divided by $\lambda$ minus $n$. At a training node the limit contribution is $-1$. At a harvesting node the integral bounds give $z/\lambda-1$, the success probability tends to zero and the lapse successor tends to $L_\infty(z)$. Induction down the finite tree proves convergence, including when stabilities vary with $p$ along a branch. All such stabilities lie in a fixed compact interval at fixed depth. The preparation costs at most $\mathbb E J+o(1)$ in normalized expected excess. Choose $n\delta/\lambda>\mathbb E J+1$. Repeat independent virtual preparation-and-tree blocks, starting preparation at the floor each time. The ordered coupling implements their actions in the real arm. For large $p$ the mean excess over $\rho$ times elapsed duration is positive per block, so the renewal-reward theorem gives $g(p)\ge\rho$. The same block construction performed directly in the proxy yields mean harvest per review exceeding $\lambda$ with $n$ sufficiently large. Taking the supremum proves the lower bounds. Finiteness and positivity follow also from the large-price drift upper bound and constant-floor harvesting.

**Numerical enclosure at difficulty ten.** The lower certificate rounds both training successors and the success probability down on a finite grid, as in the finite-price gain proof. It uses training age $\lceil20+22s^{2/3}\rceil$ and harvests at $s\ge165000$. On harvest it rounds the deterministic lapse successor down and credits the grid stability. The ordered coupling dominates both transitions and the payout. An outward-rounded Poisson inequality at every grid state proves mean payout above $97.0738$.

For the upper bound the supplied increasing piecewise-linear potential $H$ satisfies $K_mH-H\le101.5$ at every training age and $s+H(L_\infty)-H\le101.5$. The compact verification uses the successor and slope enclosures of the earlier upper-gain certificate, with zero immediate training reward and immediate harvest reward $s$. It covers $[2^{-6},2^{25}]$ in 53,648 rectangles counting internal subdivisions. For the exterior let $T=2^{25}$, $a$ be the final slope and $J=\max_{y\ge d}(H(y)-ay)-(H(T)-aT)\ge0$. The training increment divided by $s u$ is at most $a[A e^{k-1}T^{-\gamma}+b e^\ell T^{q-1}-1]+J/T$. The harvest excess divided by $s$ is at most $1-a+a b e^\ell T^{q-1}+J/T$. Both are verified nonpositive. Integrate the two potential inequalities against any invariant measure; linear growth and the moment bound justify cancellation. [Verifier](../certificates/fsrs_high_price.jl) and [potential ordinates](../certificates/fsrs_high_price_potential.txt).

### Limiting high-price decisions at a fixed finite stability

At $D=10$, let $h_p(s)$ denote any vanishing-discount fresh bias normalized at $d=2^{-6}$. From any sequence $p\to\infty$ one can extract a subsequence on which $\Lambda h_p/p$ converges locally uniformly to a nondecreasing function $H$ of at most linear growth. Every such limit satisfies the review-count Bellman equation
$$
 \Lambda+H(s)=\max\left\{\sup_{m\ge1}K_mH(s),\ s+H(L_\infty(s))\right\}.       \tag{12}
$$
Fix $s$. Every bounded subsequence of optimal fresh first-review ages has a constant subsubsequence attaining the training maximum in (12) for its corresponding value limit. For **every** divergent sequence of such ages the original calendar units satisfy
$$
                            m_p/p^2\longrightarrow c s/\Lambda^2 .
$$
Thus arbitrary intermediate divergent delays are excluded. If one can certify only training maximizers below a given split at $s$ in every limiting equation selected this way, with harvesting strictly suboptimal, then all sufficiently high prices have their fresh maximizing ages below that split. This supplies an alternative to computing the finite high-price continuation.

**Uniform size and continuity.** All constants in the remainder of this proof are independent of large $p$ and of the selected bias. First, $0\le h_p(s)\le Cp(1+s)$. On a fixed compact interval the upper bound follows from training to its upper endpoint in finite mean time. Outside a sufficiently large fixed $S$, use $2s/(cg)$ as an upper comparison function in the fresh renewal equation: the cycle excess is at most $1-p-g+su/(cg)$, and the expected stability drift is at most $-su/2$. Stop an optimal selector when it first falls below $S$. The stopping and second-moment argument following (9) applies at each fixed price, using the previously proved linear bound with its price-dependent constant to pass to the limit. This gives the claimed uniform bound since $1/g=O(p)$ by (11). Consequently any optimal delay satisfies $m\le C p^2 s$. Indeed $h_p(s)\ge0$, all successor fresh values are at most $Cps$ for $s\ge d$, and the recall sum is at most $1+2\sqrt{sm/c}$. The renewal equality and $g\ge c_0/p$ yield the bound by solving the quadratic in $\sqrt m$.

At almost every stability, differentiate at a maximizing finite age as in (7). Write $D_\pm=\partial_{\log s}\log z_\pm$ at fixed age, and define $Qf=rD_+ f(z_+)+uD_- f(z_-)$ for the selected maximizing age. This is a positive kernel of mass at most one. For $W_p=\partial_{\log s} h_p\ge0$, we have
$$
                         W_p\le Cpsu+QW_p.
$$
The probability derivative is at most $u$ and the successor span is at most $Cps$. When $r\ge1/2$, $m\le 3s/c$ and each recall derivative is at most $u$. When $r<1/2$, each derivative is at most the corresponding recall, whose sum is at most $1+2\sqrt{sm/c}\le Cps$, and $u>1/2$. This bounds the immediate derivative in both cases.

There is a single $b_0>0$ for which $w(s)=s+b_0$ satisfies $w-Qw\ge su/2$ for all these prices. The proof of (7) already gives this for all large $s$ independently of price. On $[d,70]$ the optimal ages are bounded independently of price by (5): $s/(cpg)\le 70/(97-o(1))$ and the span constant can be chosen uniformly by training across the compact interval containing all successors. Thus $r$ is bounded below, and the success contraction $1-D_+\ge c_1u$ used in (7) controls this part of the compact interval. On $[70,S]$ the lapse branch is uncapped even at infinite age since $L_\infty(s)\le b e^\ell s^q<9s^{1/3}<s$. Its log derivative is bounded above by $q/[1-(1+s)^{-q}]<0.6$. Hence $1-Q1\ge0.4u$ on this part. The estimate for $s-Q(s)$ on compact intervals in (7) and a sufficiently large $b_0$ now prove the uniform drift for $w$.

To iterate the derivative inequality, at fixed $p$ we know $W_p\le C_p w$ by (8). The drift for $w$ gives $\sum_{i<n} Q^i(su)\le2w$ and $\sum_{i\ge0}Q^i1<\infty$ pointwise, since $s u(s,1)$ is bounded below on $s\ge d$. Also $Qw^2\le w^2+C$: the ordinary second and first moments have nonpositive drift at large stability and bounded positive drift elsewhere, and $0\le D_\pm\le1$. Iteration shows $Q^nw^2\le w^2+C\sum_i Q^i1$. By Cauchy–Schwarz $Q^nw\le(Q^n1\,Q^nw^2)^{1/2}\to0$. Iterating the bound for $W_p$ thus gives $W_p\le2Cp w$. These differentiations and iterations hold outside a null set: take the preimages of the exceptional sets along all finite strings of branches and integer ages, using the strictly positive destination derivatives as in (8). Integration proves the required equicontinuity of $h_p/p$ on every compact stability interval.

**Passage to the equation.** Local compactness and diagonal selection now give a locally uniform limit. For each finite candidate age, pass to the limit in its renewal inequality divided by $p$. For the harvest candidate take $m$ nearest $cs p^2/\Lambda^2$. In general, for $m\to\infty$ with $m/p^2\to t<\infty$, the centered recall sum divided by $p$ converges to $2\sqrt{st/c}-(\Lambda/c)t$. The expected normalized continuation converges to its value at $L_\infty(s)$, by equicontinuity and vanishing success probability. The displayed function of $t\ge0$ has unique maximum $s/\Lambda$ at $t=cs/\Lambda^2$. For a sequence of optimizing ages use the uniform $O(p^2s)$ bound and extract either a constant subsequence or a divergent one with a limiting ratio. Equality in the renewal equation and the harvest candidate inequality force the maximizing ratio in the divergent case. Multiplying by $\Lambda$, including the charge of one per normalized review, yields (12) and the stated age alternatives. The argument does not assume uniqueness of the limiting relative value.

**A strict decision at 50,000 days.** At $D=10,s=50000$, in every limit (12), the best training score exceeds the harvesting score by more than 358 in units of proxy reward. To see this, compare harvesting immediately against training first at age $28000$. After a success harvest at the new stability $Z$; the successor of that harvest dominates $L_\infty(s)$. After a lapse the new stability is at least one. From one, train until dominating 280, which exceeds $L_\infty(s)$. This takes less than 25 reviews in expectation: the verifier rounds the age-$\max(20,\lceil6s\rceil)$ policy down on a finite grid, and checks a nonnegative upper solution of its hitting-time equations with boundary value zero. Iteration bounds the expected hitting time and ensures almost sure arrival. The virtual training can be coupled from any higher actual state. Iterating (12) along the repair policy bounds its cost by $\Lambda$ per review. One may also telescope directly on the finite virtual chain using monotonicity of $H$ to justify rounding each successor down. Thus the improvement over immediate harvest is at least
$$
 rZ-s-r\Lambda-(1-r)\Lambda\,\mathbb E J_{280}>358,
$$
where $r$ is the success probability of the first review. Directed rounding gives a lower bound of $358.0296$ using $\Lambda\le101.5$. This comparison concerns a feasible continuation after the first training choice, so it bounds the optimal training score from below.

At the other end of the stability range, every limiting function $H$ gives harvest as the unique optimal action at all sufficiently large $s$. Indeed $H$ is globally Lipschitz on $[d,\infty)$ by the uniform derivative estimate after division by $s$, and $H(s)\ge s-\Lambda$ by harvesting. A finite age has $K_mH-H(s)\le u[C s^v+C(1+s^q)-s+\Lambda]$, using the Lipschitz bound on the success increment and the linear bound on the lapse value. This is negative for large $s$ while an optimal action must earn increment $\Lambda>0$. In that region (12) therefore gives $H(s)=s-\Lambda+H(L_\infty(s))$ exactly.

### A certified high-price cutoff at two finite stabilities

At difficulty ten, every sufficiently high finite price has **all** its optimal fresh first-review ages strictly below 44,000 days at $s=50000$, and strictly below 78,000 days at $s=150000$. In particular the higher-price half of the disjoint-ages reversal criterion holds at the split $s=150000,b=78000$. Only a lower price with an optimal first review strictly preferred on the other side of that split would be needed there.

**Proof.** Work first with any limiting bias $H$ from (12). At $s=50000$ the one-training comparison above strictly beats harvesting. At $150000$ use exactly the same policy with first age $45000$ and repair target 420. The finite upper solution for its hitting time from one gives fewer than 31 reviews in expectation. Since $L_\infty(150000)<420$, this gives a strict improvement exceeding $39.60$ over immediate harvesting.

For training, fix a recall interval $[a,b]$. Let $Z,L$ upper-bound the success and lapse destinations at recall $a$. At every competing recall in the interval the training continuation is at most $bH(Z)+(1-b)H(L)$, since both destinations decrease with recall and $H$ is nondecreasing. We construct a policy whose terminal stability dominates this binary distribution and whose accumulated harvests pay more than the cost of its additional reviews.

Train first at a positive integer age, with success probability $r_1$. After a success train once more, choosing the age so that its success destination $Z_2$ reaches $Z$. Use downward-rounded virtual probabilities and destinations throughout, and write $r_2$ for the second success probability. The verifier checks $q=r_1r_2\ge b$. Of the mass $q$ of double successes, keep mass $b$ at $Z_2$ and harvest on the surplus $q-b$. That harvest pays $Z_2$ and leaves a state at least $L$. The split can be implemented by randomizing conditional on double success. After a lapse on either training review repair to a stability at least $L$. For each possible lapse state the verifier bounds the mean repair count by $T_1$ or $T_2$. If necessary, try a review whose success reaches $L$, then use the finite hitting-time controller from one on failure. The full hitting-time bound is also available immediately. All starts for that controller dominate one, and its target dominates $L$.

After paying for the first review common to both alternatives, the improvement is at least
$$
 (q-b)Z_2-G\left[r_1+(q-b)+(1-r_1)T_1+r_1(1-r_2)T_2\right],\qquad G=101.5.   \tag{13}
$$
Indeed (12) bounds the cost of each additional review by $\Lambda\le G$. Monotonicity justifies each virtual downward rounding. Iteration through a repair is valid since the virtual chain is finite and its nonnegative time witness bounds the expected stopping time. No bias values are estimated in (13).

The verifier covers $[0,R(s,b_0)]$ with $b_0$ the claimed age cutoff. It chooses trial integer ages separately on each interval and verifies every destination, probability and strict payoff comparison with directed rounding. The 164 final intervals at $50000$ all give a margin above $0.0011$, and the 352 intervals at $150000$ all give a margin above $0.0338$. The zero recall endpoint covers arbitrarily long finite delays. Thus no training age $m\ge b_0$ maximizes (12), and harvesting is strictly suboptimal. If the claimed finite-price conclusion failed along prices tending to infinity, an unbounded subsequence of maximizing ages would yield an optimal harvest and a bounded subsequence would yield an optimal finite training age $m\ge b_0$, by the high-price limit proof. This excludes both alternatives. [Executable cutoff certificate](../certificates/fsrs_stopped_comparison.jl)

### A sufficient local shape estimate at 150,000 days

At $s=150000,p=5000$, set $k=80000$. Denote the fresh success and lapse destinations at age $m$ by $Z_m,L_m$. Write $\sigma(x,y)=[h(y)-h(x)]/(y-x)$ for a secant slope of the actual fresh bias. It suffices that for each integer $1\le m<78000$ the following two local inequalities hold:
$$
 \sigma(s,Z_m)\le25.2,\qquad
 \sigma(Z_m,Z_k)\ge\sigma(s,Z_m)-\tfrac12(0.000028)(Z_k-s).          \tag{14}
$$
Both estimates concern only the interval $[s,Z_k]$. Neither estimate on the true bias has been proved.

To check sufficiency, put $u_m=1-r_m$, $d_m=r_m/u_m$ and $B_m=\sum_{j=0}^m R(s,j)-5000-g(m+1)$. The fresh Bellman inequalities are equivalently
$$
 h(s)\ge B_m/u_m+h(L_m)+d_m[h(Z_m)-h(s)],\qquad m\ge1 .
$$
Equality holds exactly at maximizing ages. Age zero cannot maximize since $1-p<g$. After this division by the lapse probability the comparison of $k$ to $m$ contains only a nonnegative lapse difference and two adjacent success increments. Put $x=Z_m-s$, $y=Z_k-Z_m$. Applying (14), monotonicity and $u_m>0$, the right side at $k$ exceeds the right side at $m$ by at least
$$
 \frac{B_k}{u_k}-\frac{B_m}{u_m}
 +\min\{0,d_k(x+y)-d_m x\}\,25.2
 -\tfrac12 d_k y(x+y)\,(0.000028).
$$
The same verifier checks positivity at all 77,999 ages. It lower-bounds the recall sum at $k$ by the integral on $[0,k+1]$, upper-bounds the sum at $m$ by one plus the integral on $[0,m]$, and uses the certified gain interval on the **difference** of the duration coefficients. Thus (14) would exclude each $m<78000$ from the lower-price fresh maximizers. The certified high-price cutoff then gives opposite strict decisions at one finite positive age by the disjoint-ages criterion. This implication identifies the remaining low-price estimate independently of the high-price bias.

### A cutoff on a stability interval and a gain comparison at one price

At difficulty ten, fix any real stability $s$ in $I=[115000,175000]$.
For every sufficiently high finite price, all optimal fresh review ages obey
$m<202\sqrt{s}$. The price from which this holds may depend on $s$.

**Proof of the cutoff.** Use the limiting equation (12) and the comparison
(13). Write $u=1-r$, $v=0.8633$, $k=1.0461$,
$\xi=A s^{v-1}$, and $T(w)=e^{kw}-1$.
The proposed long review reaches $Z=s(1+\xi T(u))$ on success.
For the first alternative review choose the least integer age attaining a
deficit at least $\alpha u$, where $\alpha$ is the binary64 number nearest
$0.48$. The derivative of deficit with respect to age is at most
$c/(2s)$. Thus its actual deficit $v_1$ lies between $\alpha u$ and
$\alpha u+c/(2s)$. After success the new stability is $s_1=s(1+\xi T(v_1))$.
The second review targets deficit
$$
 w=\frac1k\log\!\left(1+
   \frac{T(u)-T(v_1)}{(1+\xi T(v_1))^v}\right).
$$
Rounding its age up gives $v_2\in[w,w+c/(2s_1)]$. Substitution in the
success update gives a terminal stability at least $Z$. The checker
encloses both deficits below one and verifies a positive surplus
$u-v_1-v_2+v_1v_2$. Harvesting on this surplus leaves a stability at least
the original lapse destination $L$.

Both training lapse states dominate one, and $L\le435$. The hitting-time
certificate bounds the expected number of reviews to reach 435 by 25 from
one, by 16 from 64 and by 14 from 84. For a lapse at $x$, the controller may instead try
one more review aimed at $L$. Its required real deficit is
$\log(1+(L-x)_+/(Ax^v))/k$. When the rounded deficit bound $d_x<1$,
a success reaches $L$, and the next lapse still dominates one.
This gives the repair bound $\min(25,1+25d_x)$, with immediate fallback
whenever the second term exceeds 25. If $x\ge L$ the repair can stop.
Substitution into (13) gives a strict improvement over every training age
with $m\ge202\sqrt{s}$. The interval calculation covers all of $I$ in
cells of width at most 96 and covers the competing deficits up to one.
All 272,289 terminal rectangles have improvement greater than 0.000022.

To exclude immediate harvesting, train once at the integer nearest
0.30 times the stability cell midpoint below a left endpoint of 162,000,
and 0.32 times the midpoint above or at that endpoint. After a success
harvest. After a lapse the state dominates 64 or 84, respectively, from
which the controller can reach 435.
This dominates the destination of immediate harvest throughout $I$.
The improvement $rZ-s-101.5[r+t(1-r)]$ exceeds 0.18 on every cell
with $t=16$ or $14$, respectively.
The finite-price conclusion now follows for each fixed $s$ by (12).
[Interval and hitting-time certificate](../certificates/fsrs_stability_band.jl)

**Reduction to one price.** At price 5,000 restrict fresh review choices
to $m<202\sqrt{s}$ whenever $s\in I$. Use the same initial fresh state
for the restricted and unrestricted calendar gains. If the restricted
supremum is strictly smaller, weak nesting fails at a positive age and a
stability in $I$.

Indeed, if the selected unrestricted bias had an allowed maximizing age at
every stability, choosing the least such age would give a measurable
renewal selector. The fresh scores are continuous and the age set is
countable. This selector attains the unrestricted gain by the terminal
bias estimate in the proof of (11). A strict gain gap therefore gives an
$s\in I$ where every maximizing age at price 5,000 is at least
$202\sqrt{s}$. At this fixed $s$, choose a sufficiently high finite price
and let $j$ be its last maximizing age. Then $1\le j<202\sqrt{s}$.
At age $j$, reviewing is strictly optimal at the higher price and
waiting is strictly optimal at price 5,000 by the suffix comparison.
The same argument applies with the cutoff imposed on any subinterval of $I$. We use $J=[115000,162000]$ in the gain certificate below.

### A continuous-state lower bound at price 5,000

At difficulty ten, $g(5000)>0.22406991$. The witness describes a controller
on virtual fresh stabilities $1\le s\le S=2^{34}$. It uses positive integer
review ages and caps a success destination at $S$. The checker verifies that
each selected lapse remains at least one. Starting at one, the ordered coupling
implements the virtual decisions on the full arm with at least the same recall.

**Summing recall at integer ages.** Put $r=(1+cm/s)^{-1/2}$ and let
$B=2m/(1+1/r)+(1+r)/2$. The recall sum from age zero through $m$ obeys
$$
 B+\max(0,E_2-E_4)\ \le\ \sum_{j=0}^{m}R(s,j)\ \le\ B+E_2,\qquad
 E_2=\frac{c(1-r^3)}{24s},\quad E_4=\frac{c^3(1-r^7)}{384s^3}.
$$
Indeed $R(s,t)$ is a probability mixture of $e^{-at}$, by the gamma integral
with shape $1/2$ and scale $c/s$. For one exponential the difference between
its exact sum and its integral plus the half-endpoints is
$(1-e^{-am})K(a)$ with $K(a)=\tfrac12\coth(a/2)-1/a$.
Convexity gives $K(a)\ge0$. Also $a/12-a^3/720\le K(a)\le a/12$.
For the upper inequality multiply the difference by $12a(e^a-1)$.
Its degree-$n$ coefficient times $n!$ equals $(n-3)(n-4)$ for $n\ge3$,
and the earlier coefficients vanish. For the lower inequality multiply
the difference by $720a(e^a-1)$. The coefficients through degree four
vanish, and the higher coefficients times $n!$ are
$(n-3)(n-5)(n-6)(n+8)$. Integration against the mixing law gives the two
corrections through the first and third derivatives of recall at the endpoints.

**Certifying the controller.** Use the supplied nondecreasing potential $H$,
linear on 1,024 equal subdivisions of each dyadic octave and constant above
$S$. On each resulting source interval the verifier seeks one integer age
with nonnegative lower bound for
$$
 \sum_{j=0}^{m}R(s,j)-5000-G(m+1)
     +rH(z_+)+(1-r)H(z_-)-H(s).
$$
It tries ages from the witness and subdivides the source interval as needed.
At fixed $m$ it bounds the expression with $B$ in place of the sum using
its midpoint value and an enclosure of its derivative over the full interval.
In particular $r'=r(1-r^2)/(2s)$ and the derivative of the integral term
$2m/(1+1/r)$ is $(1-r)^2/(cr)$. The update derivatives use the chain rule,
all potential slopes crossed by each successor, and both branches of the
capped lapse at a crossing. The verifier then adds the uniform lower
correction $\max(0,E_2-E_4)$. The resulting inequalities hold on the
entire virtual state space.

Every chosen age is bounded, since the certificate uses a finite collection
of intervals. Summing the inequalities through the last completed review at
a deterministic horizon leaves a bounded potential difference and a bounded
unfinished cycle. After division by the horizon the lower bound is $G$.
The exact binary value used for $G$ exceeds the stated rational bound.
[Verifier](../certificates/fsrs_gain_comparison.jl) and
[controller and potential ordinates](../certificates/fsrs_gain_lower_control.txt.gz).

### Strict price reversal at large stability

**Theorem.** At difficulty ten, for every choice of a vanishing-discount
bias at price $p_1=5000$, there is a stability $s\in[115000,162000]$
such that for each sufficiently high finite price $p_2$ and each of its
vanishing-discount biases, a positive integer age $j<202\sqrt{s}$ has
strictly optimal waiting at $p_1$ and strictly optimal reviewing at $p_2$.
The age may depend on the higher price and bias. In particular the passive
sets under the ties-passive convention fail to nest as the price rises.

**Proof.** Start both arms fresh at stability one. Let $g_J$ be the
supremal gain at price 5,000 when a fresh first-review age must satisfy
$m<202\sqrt{s}$ on $J=[115000,162000]$. The two executable bounds give
$$
                 g_J < 0.224069905 < 0.22406991 < g(5000).
$$
The right inequality is the explicit controller bound above. For the left
inequality the upper potential uses the same dyadic knots, has nonnegative
slopes, and extends with slope 18 past $2^{34}$. For every allowed cycle
the sum of its centered reward and expected potential increment is
nonpositive. On the compact region the checker uses the smaller of the
integral upper bound and the quadrature upper bound $B+E_2$. On a
rectangle $[s_l,s_h]\times[r_l,r_h]$ it can omit all its ages when
$[s_l,s_h]\subseteq J$ and
$s_l(r_h^{-2}-1)/c\ge202\sqrt{s_h}$. All other rectangles must pass
the renewal inequality, contain no positive integer age, or subdivide.
Age zero has excess $1-5000-G<0$. The checker handles the unbounded
stability exterior and the unfinished interval by the linear-potential
estimate in the two-sided gain proof. This bounds all restricted
policies, including indefinite waiting.

The upper certificate verifies 5,570,894 rectangles counting subdivisions,
and the lower certificate verifies 153,172 source intervals on the virtual
arm. Both compare their exact binary gain parameters with the rational
endpoints displayed above. The single-price reduction on $J$ now yields
the asserted $s$ and $j$. The lower-price decision is strict for the chosen
bias and the higher-price cutoff holds for every choice of bias. This
proves the reversal for any selection rule covered by the theorem. ∎
[Executable comparison](../certificates/fsrs_gain_comparison.jl),
[upper potential](../certificates/fsrs_gain_cap_upper.txt.gz), and
[lower potential and review ages](../certificates/fsrs_gain_lower_control.txt.gz).
