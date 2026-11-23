# Approximating the gain from review and lessons

Research note for the [one-learner approximability problem](04-open-problem-approximability.md).

**Q1.** For unrestricted memory updates satisfying M, the best uniform polynomial-time constant is zero, assuming P ≠ NP for deterministic policies and NP ≠ RP for randomized policies. Even with $N$ singleton tasks, no guarantee $N^{-1+\varepsilon}$ is possible for any fixed $\varepsilon>0$. Repeating one efficiently chosen task guarantees $1/N$. The proposed per-date LP has worst-case gap of order $N$ on singleton instances. For either named forgetting curve, a fixed discount gives a positive guarantee even when reviews change stability (section 4). Under fixed stability and equal task costs the sharp constant is $1-1/\mathrm e$ uniformly over horizons.

**Q2.** Allowing lessons preserves the worst-case obstruction. With unrestricted lesson values, even an inverse-polynomial approximation is hard for a monotone deterministic prerequisite test. The joint state must track which prerequisites can be present together.

**Q3.** With the published FSRS-4.5 parameters, continuous stability, capped lapses and fixed difficulty, an age threshold and an index both exist above an explicit finite stability for **every** discount. For $0<\beta\le1/2$, one day of stability suffices. The single-skill result concerns the original infinite-horizon process, including trajectories that leave this region.

## 1. Encoding and the two-date test

For Q1 and Q2 use $T$ reward dates $0,\ldots,T-1$, given in unary. An action on date $t$ affects recall starting on date $t+1$. Count the binary lengths of costs, values, discount, initial states, and memory tables in the input. For the main hardness, upper bounds and LP algorithms we use polynomially many explicitly listed local states with rational transitions and rewards. Assumption M requires $G\ge1$, $0<H\le1$, and $G$ nonincreasing in both recall and stability. Ages in the tables need only cover those reachable by date $T-1$. This is within both input options of the question. The hardness uses independent outcomes and one common memory law, with the discount included in the input. We count both preprocessing and online decisions in the policy’s running time. The hardness proof runs such a policy on a specified polynomial-length outcome history. Infeasible individual tasks can be discarded before forming any relaxation.

Write $J_0$ for perpetual-rest value. As a first check, $T=1$ gives zero gain for every action. At $T=2$ the gain of a feasible initial set $S$ is **exactly**

$$
\beta\sum_{u\in\cup_{a\in S}K(a)}v_u[1-f((e_u+1)/s_u)].
$$

Every covered skill has age zero at the second reward. This embeds maximum $k$-coverage at unit costs and common initial state, for example $s=1,e=0,f(x)=1/(1+x)$. Thus $1-1/\mathrm e+\varepsilon$ is already hard in two dates. The budgeted maximum coverage algorithm achieves $1-1/\mathrm e$ for this two-date problem with arbitrary costs. [Feige, Theorem 5.3](https://courses.cs.duke.edu/spring07/cps296.2/papers/p634-feige.pdf) and [Khuller, Moss and Naor](https://doi.org/10.1016/S0020-0190(99)00031-9).

## 2. Why even singleton reviews are hard

Let $G$ be an undirected simple graph on $n=N\ge1$ vertices with $m$ edges and independence number $a(G)$. Make one unit-value skill and one unit-cost singleton task per vertex, with budget one. Number the edges and give edge $j$ the date $2j$ ($1\le j\le m$). Vertex $i$ has a list of required dates consisting of its incident edge dates in order, then its private date $2(m+i)$. Put

$$
P=2(m+n)+2,\quad T=2P,\quad \beta=1-1/(2T),\quad
\delta=1/[100(n+1)(T+1)^2].
$$

Then $\beta^t\ge1/2$ throughout. Use $f(x)=1/(1+x)$ and initial age one. A skill that follows its list may earn a high stability $S=T/\delta$. The following transitions implement the list with the prescribed retrieval probabilities and age reset.

* Give each vertex one ordinary stability per required date, all distinct across the instance, strictly descending along its list and between $\delta/2$ and $3\delta/4$. Equally spaced rationals in that interval suffice. Start it at the first stability.
* At the stage requiring date $d$, the prescribed elapsed age is $1+d$ for the first stage and $d-d'-1$ thereafter, where $d'$ is the preceding required date. All prescribed ages are positive. A failure at that age moves to the next stage, or to $k=\delta/8$ after the last stage. A failure at any other age moves to the absorbing set of small stabilities $\{\delta/4,\delta\}$. Every success at an ordinary stage moves to $\delta$.
* At $k$, a success moves to $S$ and a failure preserves $k$. Thus exercise immediately after the private date promotes the skill with certainty. At the two other small stabilities failures preserve stability and successes move to $\delta$. At $S$ both outcomes preserve stability.

One common success multiplier implements these rules. Use $G(R,s)=\max(1,\delta/s)$ at $s\ge\delta/4$, the constant $S/k$ at $s\le k$, and decreasing linear interpolation between them. It is nonincreasing in both arguments and at least one. The failure multipliers are the specified next stabilities divided by $s$, all in $(0,1]$. Distinct stage stabilities and strictly decreasing $f$ identify a table entry from $(R,s)$. The law can be specified on other states by $H=1$. The rational grid, all reachable age rows, and their bit lengths are polynomial in the graph size.

**Feasibility.** To reach $k$ a vertex must have exercised at every listed date. Induction along the list fixes each next review date, because any extra or mistimed exercise at an ordinary stage sends the skill to the small absorbing set. In particular a review at age zero cannot restart its clock. Two adjacent vertices would both need their common edge date. Hence the vertices reaching $k$ form an independent set on *every outcome path*. Conversely an independent set $I$ can use all its edge dates without conflict, complete each private date, and use the following day for promotion. Private dates are spaced by two and come after all edge dates.

**Value of an independent set.** At a positive prescribed age an ordinary skill has recall at most $\delta$. The chance of any unintended success along the prescribed schedule is at most $T\delta$. Otherwise all skills in $I$ have reached $S$ by reward date $P$ and maintain recall at least $1-\delta$ for the rest of the horizon. Initial perpetual rest has value at most $nT\delta$. Keeping only those last $T/2$ rewards gives

$$
\mathrm{OPT}\ge (1-T\delta)(T/2)(1/2)(1-\delta)a(G)-nT\delta
\ge T a(G)/8 .
$$

**Extracting a witness from a policy.** Run the policy with successes at high stability or age zero, and failures at other states. This simulated run takes polynomial time even for a deterministic policy. At each step the stipulated outcome has conditional probability at least $1-\delta$ in the true process. Couple the two runs using the same policy randomness. They agree except on an event of probability at most $T\delta$, costing at most $nT^2\delta$ in expected reward. On the simulated path let $I$ consist of the vertices that reach $k$. On any date at most one skill is fresh, and every nonfresh skill outside $I$ has recall at most $\delta$. Return the larger of $I$ and a single vertex as $I_{\rm out}$. Since the baseline is nonnegative,

$$
\Gamma(\pi)\le T\big(1+\mathbb E|I_{\rm out}|+n\delta\big)+nT^2\delta
\le 4T\,\mathbb E|I_{\rm out}|.
$$

An approximation ratio $\alpha_n$ would therefore return an independent set of expected size at least $\alpha_n a(G)/32$. Complementing the graph transfers Zuckerman's $n^{1-\varepsilon}$ hardness for Maximum Clique. For $\alpha_n=n^{-1+\varepsilon}$ absorb 32 by using exponent $\varepsilon/2$ and handling bounded $n$ directly. Deterministic policies give a deterministic reduction. For randomized policies, if its expected size is at least $b=\alpha_n a(G)/32$, a witness of size at least $b/2$ occurs with probability at least $b/(2n)$, since the output size is bounded by $n$. Polynomial repetition and verification of the size distinguish the promise gap with one-sided error. Thus a constant, or even $n^{-1+\varepsilon}$, implies P = NP or NP = RP, respectively. [Zuckerman, 2007](https://theoryofcomputing.org/articles/v003a006/)

Maximum task size, component degree, and budget are all one in this construction. It rules out any positive factor depending only on those overlap parameters, also on laminar families. The mathematical freedom responsible here is that a lapse may take a different transition at each elapsed age and stability, while the success multiplier can reward reaching a designated stability. This is a worst-case statement for M. The specific FSRS transitions in Q3 impose much more structure.

## 3. What the per-date relaxation loses

Let $\mathrm{LP}$ denote the proposed maximum of expected reward **minus the same** $J_0$. For any policy, condition the exercise decisions of a skill on its own history. The resulting randomized local policy has the same state/action occupations by the given conditional transitions. Its daily exercise probability is at most the sum of the daily selection probabilities of its incident tasks. Expected daily cost is at most $B$. This proves $\mathrm{OPT}\le\mathrm{LP}$, with a polynomial-size occupation-flow formulation for the explicit local tables above. One may impose $y_{a,t}\le1$: clipping a larger entry to one still permits every incident skill its maximum exercise probability of one. A succinct update rule and a unary horizon alone need not give polynomially many distinct stabilities.

Use the construction of section 2 on the complete graph. For each skill independently in the **local LP**, mix rest forever with probability $1/2$ and its own full prescribed training schedule with probability $1/2$. On every edge date only its two endpoints request service with positive probability, each at most $1/2$. Each private date and promotion date is used by at most one skill. Set each singleton task variable equal to the corresponding exercise marginal. These vectors even belong to the convex hull of the actual feasible actions on each date. The lower-bound calculation for one skill gives local gain at least $T/8$ before mixing (subtract only that skill's baseline). Hence $\mathrm{LP}\ge nT/16$. Pathwise, at most one skill reaches $k$ and at most one is fresh, so $\mathrm{OPT}\le T(2+n\delta)$. The ratio tends to zero. Pairwise conflicts across dates prevent the local training schedules from being jointly realized.

## 4. Positive guarantees and their parameters

**A guarantee for every memory law.** Let

$$
D_u=\sum_{t=1}^{T-1}\beta^t v_u[1-f((e_u+t)/s_u)].
$$

A skill that is never exercised follows the baseline. The gain of a skill ever exercised is at most $D_u$ on each path, since recall is at most one. Repeating any fixed feasible set daily achieves exactly the sum of $D_u$ on its union. Every individually reachable skill belongs to a task of weight at least its own $D_u$. The best feasible task therefore attains at least $\mathrm{OPT}/N$ when repeated daily. The same bound holds relative to the proposed LP, which cannot improve unreachable skills or exceed these component ceilings. This matches the exponent of the hardness and the order of the complete-graph LP gap.

Let $C$ be the best one-day feasible union weight with weights $D_u$. The union of all touched skills on a path through the first $T-1$ actions has weight at most $(T-1)C$. A budgeted maximum coverage approximation repeated daily thus attains $(1-1/\mathrm e)/(T-1)$ for $T\ge2$. The two-date result is sharp and the long-horizon family in section 2 shows why a positive uniform constant cannot persist over every horizon.

**Dependence on the discount.** Suppose the recall deficit $h=1-f$ is concave with $h(0)=0$, as in both named forgetting curves. A skill first touched on day $d$ can gain at most the tail of $D_u$ after $d$. Among the weights $\beta^j j$ on positive integers, reweighting by $h((e_u+j)/s_u)/j$ shifts mass toward smaller $j$. Concavity makes the factor decreasing, so its average on a tail is at most its average overall. Truncation at $T-1$ only decreases the tail probability further. Thus that tail of $D_u$, divided by $D_u$, is at most $\sum_{j>d}j\beta^j/\sum_{j\ge1}j\beta^j=\beta^d[1+d(1-\beta)]$. The skills first touched that day have total $D_u$ at most $C$. Summing the geometric series gives $\mathrm{OPT}\le C(1+\beta)/(1-\beta)$. Repeating the approximate cover therefore achieves $(1-1/\mathrm e)(1-\beta)/(1+\beta)$ at every horizon, irrespective of the updates. The hardness example already has concave deficit and lets $\beta$ approach one. A uniform positive lower bound independent of $\beta$ for this class is impossible. The repeated-cover policy needs only the unpractised recall curve. If its weights are evaluated numerically to relative error $\epsilon<1$, its guaranteed ratio is multiplied by at least $(1-\epsilon)/(1+\epsilon)$.

**Fixed stability.** Suppose $G=H=1$. Later reviews replace earlier ones, so for each skill and reward date the gain is the maximum of the individual gains attributable to the prior selected task/date pairs that exercise it. For a review on day $d<t$ this individual contribution is

$$
b_{u,t,d}=\beta^t v_u\left[f((t-d-1)/s_u)-f((e_u+t)/s_u)\right]\ge0 .
$$

Start with zero if there is no review. Turn each distinct positive level of $b_{u,t,d}$ into a weighted coverage element, of weight its increment over the preceding level. A task/date pair covers the levels it attains. The total gain of a schedule is exactly its covered weight, with $O(NT^2)$ levels. Random outcomes leave the stability trajectory unchanged for a specified schedule, so the best deterministic schedule attains OPT.

Use a variable $y_{a,d}\in[0,1]$ for each task/date and one $z_i\in[0,1]$ per level. Maximize $\sum_i w_i z_i$ subject to $z_i\le\sum_{(a,d)\text{ covering }i}y_{a,d}$ and one cost budget per date. By the union bound, a level’s probability on a local trajectory is at most the sum of incident exercise marginals over dates that attain it. Thus this LP dominates the single-skill occupation LP with the same cost constraints.

For independent Bernoulli choices with probabilities $y$, the expected covered weight is

$$
F(y)=\sum_i w_i\left[1-\prod_{j\text{ covering }i}(1-y_j)\right]\ge (1-1/\mathrm e)\sum_i w_i z_i.
$$

Indeed $1-\exp(-x)\ge(1-1/\mathrm e)\min(1,x)$. Within one date move two fractional probabilities in opposite directions, preserving their total cost, until one reaches zero or one. The nonpositive mixed coefficient of each term involving both variables makes $F$ convex along this segment of opposite directions. Take the endpoint with the larger $F$ and repeat. There is at most one fractional task per date. Each step eliminates a fractional variable. Within a merged group the surviving fraction is determined by the original total rational cost minus the costs of the integral choices, so the bit length stays polynomial.

For equal costs use the integer daily cardinality bound $\lfloor B/c\rfloor$ in the LP. With this bound any last fractional entry can be rounded up, giving a deterministic $1-1/\mathrm e$ approximation to OPT. The two-date hardness matches it. For unequal costs, put all tasks rounded to one in the first schedule and each date’s still-fractional task, if any, in the second. Both fit. Their coverage weights sum to at least the weight of their union and hence at least the final $F$. The better schedule earns at least $(1-1/\mathrm e)/2$ times the LP with the original cost budgets. This last bound also applies to the original per-date component LP for equal costs when its capacity was left fractional.

**What “retrieval never hurts” would require.** With no price or resource constraint on an isolated skill, the optimal continuation exercises daily. Exercise now, followed by that continuation, dominates rest now by the discounted difference in next-day recall. Thus that reading of the optional condition holds even in the hardness example. Requiring an extra exercise to improve value under *every fixed subsequent schedule* is stronger. Fixed stability has this property. The timing-dependent lapse tables in section 2 use its failure.

## 5. Lessons and the joint frontier

Review-only instances embed directly. Lessons also give an independent obstruction with fixed stability, deterministic acquisition and a frontier that requires **all** parents to be learned. Reduce from Set Cover with $m$ sets and a limit $1\le k\le m$. Start all skills unlearned, use unit-cost singleton tasks with $B=1$, and use $s=1$, $f(x)=1/(1+x)$, $G=H=1$. Each set gets a value-one skill and an unconditional lesson. A new skill has age zero on the next reward date.

Make every set skill a parent of a final skill of value $M=2^L$, with $L$ the Set Cover input length. Its lesson succeeds exactly when all parents are learned and the sets of parents with recall at least $1/k$ cover the universe. This is a polynomial-size monotone predicate of current recalls on a two-level DAG. A qualifying parent has age at most $k-1$, so its most recent acquisition or review occurred on one of the previous $k$ dates. At most $k$ distinct parents qualify. Set $T=m+2$ and $\beta=1-1/(2T)$.

In a YES instance, teach all $m$ parents with a cover among the last $k$ lessons. Teach the final skill on day $m$ and collect its recall on day $m+1$, earning at least $M/2$. In a NO instance every attainable reward comes from the set skills, whose total value over the horizon is at most $mT$. The all-unlearned rest baseline is zero. A policy promising an inverse-polynomial ratio $\alpha$ must acquire the final skill with probability at least $(\alpha M/2-mT)/(MT)$ on YES instances. This is inverse-polynomial for sufficiently large $L$, since the constructed input has polynomial length in $L$. Acquisition exhibits a verifiable cover. Deterministic policies would therefore imply P = NP, and polynomial repetition of randomized policies would imply NP = RP. In particular the universal $1/N$ review guarantee fails for lessons.

The inverse-polynomial obstruction also holds with **explicit tables of at most two parents**, allowing nonmonotone success predicates. Take a graph bandwidth instance on a tree with at least two vertices and bound $b$. Give every vertex an unconditional lesson. For each edge, a lesson with its two endpoints as parents requires their ages to differ by at most $b$. These ages are recoverable from their strictly decreasing recalls. Join all edge skills by a binary tree of lessons which require both parents to be learned, with the final skill at the root (a single edge can itself be the root). Take $T$ equal to the total number of skills plus one. To collect the root reward, every skill must be taught exactly once, since all are its ancestors or the root itself and only $T-1$ actions affect rewards. Therefore the age difference at any edge check equals the difference of the two vertex acquisition dates. Removing the nonvertex dates from a successful schedule only shortens these distances, giving a vertex ordering of bandwidth at most $b$. Conversely, teach the vertices first in such an ordering and then the edge lessons and binary-tree lessons in prerequisite order. Every check succeeds. The tables over the two parent ages have $O(T^2)$ rows. With the same large root value, discount and unit values elsewhere, the preceding gap argument applies. Bandwidth is NP-complete even on trees of maximum degree three. [Garey, Graham, Johnson and Knuth](https://doi.org/10.1137/0134037)

The exact benchmark is the joint reachable-state occupation LP. A state records learned status and the memory states of the learned skills. For each date let $z_t(x,S)$ be the probability of joint state $x$ and feasible review/lesson set $S$. Flow from $x$ to $x'$ is $z_t(x,S)P_S(x,x')$, using the specified lesson and review laws. Summing these flows gives the next state distribution. Condition on $x$ to realize any feasible flow as a randomized policy. Maximizing discounted reward on these flows and subtracting $J_0$ gives OPT. The joint state space can be exponential. Unspecified details such as initial stability on acquisition must be supplied to evaluate a particular lesson model.

Marginal prerequisite probabilities alone can be arbitrarily misleading. With two unit-cost prerequisite lessons, $B=1$ and three reward dates, no policy can teach both prerequisites on day zero and introduce their dependent skill on day one. A half-half mixture has each prerequisite learned with probability $1/2$. A bound allowing the dependent lesson success up to the smaller of the two marginals admits probability $1/2$, while the reachable joint probability is zero. An unbounded dependent value makes the error unbounded. Maintaining joint prerequisite feasibility matters even with deterministic learning.

## 6. A recall threshold from one day of stability

**Theorem.** For the continuous, capped FSRS-4.5 law with Good/Again outcomes and any fixed difficulty $1\le D\le10$, take $s_0=1$ day. At every $s\ge s_0$ and every exercise price, an optimal action is to exercise above a threshold in integer age, equivalently below a threshold in recall, whenever $0<\beta\le1/2$. The passive sets, including ties, expand with price, and the first passive price is nondecreasing in age. For every $0<\beta<1$ the final price comparison gives an explicit finite sufficient stability for both conclusions. All continuation values use the full state space, including lapses below $s_0$.

Normalize the skill value to one by dividing rewards and the exercise charge $p$ by the skill value. Write $c=19/81$, $R=(1+ce/s)^{-1/2}$, $u=1-R$, and use the constants from the [FSRS-4.5 model](02-open-problem-index-coverage.md#5-concrete-instances-to-test-on). The successor stabilities are

$$
 z_+=s[1+a(e^{ku}-1)],\qquad z_-=\min\{s,b[(1+s)^q-1]e^{\ell u}\},
$$

where $a=A s^{-\gamma}$, $A=e^{1.6474}(11-D)$, $b=2.1072D^{-0.0793}$, $\gamma=0.1367$, $k=1.0461$, $q=0.3246$, and $\ell=1.587$. Denote the priced value by $V(s,e)$ and its fresh value by $U(s)=V(s,0)$. For $p\le0$, daily exercise attains both maximal future recall and maximal exercise subsidy. Rest today gives strictly smaller recall tomorrow. Assume $p\ge0$ in the estimates below.

**Order and sensitivity of the transitions.** At fixed age, $\partial_{\log s}R=R(1-R^2)/2\le m=1/(3\sqrt3)$. Both successor stabilities are increasing and 1-Lipschitz as maps from $\log s$ to $\log z$. For the uncapped lapse branch, the logarithmic derivative of $(1+s)^q-1$ is between $q$ and 1. The lower bound follows from $s(1+s)^{q-1}\ge (1+s)^q-1$, and the upper bound from concavity and vanishing at zero. Including the exponential leaves the log derivative between $q-\ell m>0$ and 1. Taking the minimum with $s$ preserves both properties.

For success, the log derivative is at most 1 since both $a$ and $u$ decrease with $s$. To check the lower bound, the ordinary derivative of $z_+$ is $1-aE$, where for $u>0$

$$
 E=ke^{ku}u\left[(1-u)(1-u/2)-(1-\gamma)\frac{1-e^{-ku}}{ku}\right].
$$

Using $(1-e^{-x})/x\ge1-x/2$, the bracket is at most $\gamma-[1.5-(1-\gamma)k/2]u+u^2/2\le .1367-.548u$. A positive bracket therefore requires $u<1/4$, where it is at most $.1367-.923u$. Thus $E\le k e^{k/4}(.1367)^2/(4\cdot .923)<.008$ when positive, using $e^x\le1/(1-x)$ for $0\le x<1$. For positive integer age, $u<1/4$ implies $s\ge c/[(3/4)^{-2}-1]>.3$. Hence $a<80\sqrt2<114$ by $e^2<8$ and $\gamma<1/4$. This gives $1-aE>0$. At age zero the success map is the identity. As $z_+\ge s\ge z_-$, increasing $s$ also shifts probability toward the larger successor. Bellman iteration from zero thus proves $V(s,e)$ is nondecreasing in $s$ at each age.

**Two bounds on the slope of fresh value.** All Lipschitz constants below use $\log s$ as the argument. The oscillation of $U$ is at most $Q=\beta/(1-\beta)$, since $1\le U\le1/(1-\beta)$. These bounds also hold for finite-horizon fresh values with at least one reward date, and at horizon zero the oscillation is zero. If all age slices have Lipschitz constant at most $L_n$ at horizon $n$, the next Bellman iterate has constant at most $m+\beta(L_n+mQ)$. The first $m$ bounds current recall, the two successor maps transmit at most $L_n$, and the change in mixing probability costs at most $mQ$. At age zero both the current recall and the success probability are constant, so the fresh iterate has constant at most $\beta L_n$. Contraction and iteration from zero give the uniform bounds

$$
 L=\frac{m(1+\beta Q)}{1-\beta},\qquad F=\beta L
$$

for all age slices and for $U$, respectively.

There is a sharper fresh bound on $s\ge Z>0$. At age $e$, both the recall derivative in $\log s$ and the failure probability are at most $ce/(2Z)$. The first bound follows by differentiating recall and the second from $1-(1+x)^{-1/2}\le x/2$. Write $L_{n,Z,e}$ for the Lipschitz constant of the horizon-$n$ value on this interval. In the exercise branch a success stays above $Z$, and the failure branch has derivative bounded by the global fresh constant $F$. In the rest branch stability is unchanged. Adding the current-reward and probability derivatives gives

$$
 L_{n+1,Z,e}\le\frac{ce}{2Z}[1+\beta(Q+F)]
       +\beta\max\{L_{n,Z,e+1},L_{n,Z,0}\}.
$$

For example, the failure branch contributes at most $\beta[ce/(2Z)]F$ because its continuation is weighted by failure probability. These derivative estimates apply to locally Lipschitz functions by taking difference quotients of each composition and mixture. A maximum of the two action values preserves their common bound. The increasing sequence in $e$ given by

$$
 T_e=\frac{c}{2Z}[1+\beta(Q+F)]
       \left[\frac{e}{1-\beta}+\frac{\beta}{(1-\beta)^2}\right]
$$

satisfies the displayed recurrence with equality when substituted on both sides. Induction and passage to the discounted limit give

$$
 \operatorname{Lip}_{[Z,\infty)} U\le\min(F,C/Z),\qquad
 C=\frac{c\beta[1+\beta(Q+F)]}{2(1-\beta)^2}.
$$

**Comparison of consecutive review ages.** Fix $s\ge S\ge1$. All successors are at least

$$
 h=h(S)=\min\{S,\ 2.1072\,10^{-0.0793}[(1+S)^q-1]\}.
$$

Perpetual rest from a fresh stability $z\ge h$ gives a lower bound on $U(z)$. Against the universal upper bound $1/(1-\beta)$, its deficit is at most $\sum_{t\ge1}\beta^t[1-(1+ct/h)^{-1/2}]$. The bracket is concave in $t$, and the normalized weights have mean $1/(1-\beta)$. Thus the oscillation of $U$ on possible successors is at most

$$
 \Omega=Q\left[1-\left(1+\frac{c}{h(1-\beta)}\right)^{-1/2}\right]
 \le\frac{c\beta}{2h(1-\beta)^2}.
$$

Let $R_j=(1+cj/s)^{-1/2}$, $\delta_j=R_j-R_{j+1}$ and $K_j=R_j U(z_+)+(1-R_j)U(z_-)$, evaluated at age $j$. As age increases, both successors increase at fixed $s$. Monotonicity of $U$ implies $K_{j+1}-K_j\ge-\Omega\delta_j$, since only the change in success probability can lower the mixture. For the upper bound on $K_{j+2}-K_{j+1}$ the probability change has nonpositive sign. It suffices to bound the increase of each branch per unit increase of $u$ for $u\ge u_1=1-R_1$.

The log lapse has slope at most $\ell$ in $u$, giving the bound $\ell F$. For success, apply the local fresh bound $C/z_+$ at the current successor. Equivalently, apply $C/Z$ on a small interval and take its lower endpoint to $z_+$. This gives

$$
 \frac{C}{s}\frac{ake^{ku}}{[1+a(e^{ku}-1)]^2}
 \le\frac{Ck}{4s(1-e^{-ku})}
 \le\frac C4\left[\frac{1+c/S+\sqrt{1+c/S}}{c}+\frac{k}{S}\right].
$$

The first inequality uses $a/(1+ax)^2\le1/(4x)$. The second uses $(1-e^{-x})^{-1}\le1+1/x$ and $1/(s u_1)=(1+c/s+\sqrt{1+c/s})/c$. Let $M$ be the larger of this final bound and $\ell F$. Integration gives $K_{j+2}-K_{j+1}\le M\delta_{j+1}$. Comparing the positive derivatives of $1-R_j$ a day apart and integrating over a day gives $\delta_j/\delta_{j+1}\le(1+c/S)^{3/2}$.

Put $B_j=-p+\beta K_j$. Omitting today's common reward, the gain from reviewing now over waiting one day and then reviewing is $D_j=B_j-\beta B_{j+1}-\beta R_{j+1}$. Therefore

$$
 D_{j+1}-D_j\ \ge\ \beta\delta_{j+1}
     [1-\Omega(1+c/S)^{3/2}-\beta M].
$$

At $S=1$ the bracket is positive throughout $0<\beta\le1/2$. Each subtracted bound is increasing in $\beta$. At $\beta=1/2$, $F=1/(2\sqrt3)<.289$ and $C=c[1+(1+F)/2]<.386$. We have $h(1)>.42$ by $q\log2>.223$, $e^x-1\ge x+x^2/2$, and $10^{-.0793}>1-.08\cdot2.31$. Hence $\Omega<.314$. Also $(1+c+\sqrt{1+c})/c=10$, so $M<1.07$. Consequently the subtracted sum is at most $.314(10/9)^3+.5(1.07)<.967$.

Strict increase of $D_j$ implies the threshold. If $D_j<0$, waiting a day and then exercising beats immediate exercise. If $D_j\ge0$, the advantage over waiting $k$ days before exercising is $\sum_{i=0}^{k-1}\beta^iD_{j+i}\ge0$, including its limit for perpetual rest. Before the first exercise there are no observations, so this comparison exhausts all first-review times. At $D_j=0$ both actions attain the optimum. This also covers thresholds prescribing the same action at every age.

**Price monotonicity.** For a charge increase $d>0$, comparing each policy at both prices bounds $V_{p+d}-V_p$ pointwise between $-d/(1-\beta)$ and zero. Thus the immediate exercise advantage $-p+\beta(P_1-P_0)V_p$, where $P_1,P_0$ are the exercise and rest kernels, increases by at most $-d+\beta d/(1-\beta)$. This is nonpositive for $\beta\le1/2$ at *every* stability. For $p>\beta/(1-\beta)$ resting is strictly optimal everywhere by the global value bounds, while at $p\le0$ exercising is strictly optimal everywhere. Continuity in price yields a first passive price, unique as an indifference price for $\beta<1/2$. Since the passive ages form a lower interval at each price for $s\ge1$, the first passive price there is nondecreasing in age.

**Larger discounts.** For an explicit all-discount age-threshold bound, put $A_{\max}=10e^{1.6474}$ and $b_{\min}=2.1072\,10^{-.0793}$. At every recall the success log slope in $u$ is $ka e^{ku}/[1+a(e^{ku}-1)]\le k\max(1,a)$. Thus one may instead use

$$
 M_* =\max\{C k\max(1,A_{\max}S^{-\gamma})/S,\ C\ell/h(S)\}.
$$

In particular let

$$
 H=1+(1+c)^{3/2}\frac{c\beta}{2(1-\beta)^2}
       +\beta C\max(k A_{\max},\ell),\qquad
 S_{\rm age}(\beta)=\max\{1,H,(1+H/b_{\min})^{1/q}-1\}.
$$

Then $h(S_{\rm age})\ge H$, so $\Omega(1+c/S_{\rm age})^{3/2}+\beta M_*\le (H-1)/H<1$. The same threshold proof applies. For example, using $M_*$ directly suffices at $S=10^{12}$ for $\beta=.95$ and $S=10^{21}$ for $\beta=.99$. In these cases $C<3800$ and $C<2.3\cdot10^6$, respectively, by substitution. The corresponding $h$ exceed $8000$ and $8\cdot10^6$ since $b_{\min}>1.7$, $12q>3.75$, $21q>6.75$, and $10^{.75}>5$. With $kA_{\max}<84$, the subtracted sums from the direct bounds are below $.74$ and $.46$, respectively. These two numerical bounds certify the age comparison. Price monotonicity requires control of the optimal number of future exercises as well.

### Indexability at every fixed discount for sufficiently large stability

Use the notation of the age-threshold proof, with $v=1$, $\kappa=c/2$, $q=.3246$ and $b_{\min}=2.1072\,10^{-.0793}$. Write $S_{\rm age}(\beta)$ for its all-discount sufficient stability. The argument below supplies an explicit $S_{\rm ind}(\beta)$ such that the passive region at every $s\ge S_{\rm ind}(\beta)$ expands with price for **every** $0<\beta<1$. The local comparison uses continuations on the full state space.

**Fresh trajectories at large stability.** A deterministic action tree $\mu$ specifies its actions from the binary outcome history, including the dates of reviews. Hold its action at each possible history fixed when replaying it at a different initial stability, even if the tree was first chosen to be optimal at one particular stability. Write $A_\mu=\sum_t\beta^t a_t$ and $E_\mu=\sum_t\beta^t e_t$ for its discounted exercise count and sum of ages on the path where all reviews succeed, starting fresh. Both are independent of the starting stability. Denote its expected priced value by $V_\mu(z,p)$ and its expected discounted exercise count by $C_\mu(z)$. Define

$$
 c_0=\min(1,b_{\min}/2),\quad C_0=10 e^{1.6474} k e^k,\quad
 K(B)=(10+3C_0+5/c_0)(1+B),\quad L_B=120K(B)/(1-\beta)^6,
 \quad C_*=2\kappa/(1-\beta)^3.
$$

For $z\ge 2^{1/q}$ and $0\le pz\le B$, uniformly in $\mu$,

$$
 \left|V_\mu(z,p)-\left[\frac1{1-\beta}-pA_\mu-\frac{\kappa E_\mu}{z}\right]\right|
 \le L_B z^{-1-q},\qquad
 \left|\partial_{\log z} V_\mu(z,p)-\frac{\kappa E_\mu}{z}\right|
 \le L_B z^{-1-q},\qquad
 |C_\mu(z)-A_\mu|\le C_*/z.
$$

The derivative holds almost everywhere at fixed price, and the value is locally absolutely continuous in $\log z$.

Here are bounds proving the expansion. At date $t$ put $n=t+1$. On the all-success path the current stability $w$ satisfies $w\ge z$. Each update on this path adds at most $C_0\kappa n z^{-1-\gamma}$ to $\log w$, because $1-R\le\kappa n/z$ and $e^{ku}-1\le ke^k u$. Each update has log derivative within $2 C_0\kappa n z^{-1-\gamma}$ of one. Indeed this deviation is $(G-1)/G$ times $\gamma+[R(1+R)/2]x/(1-e^{-x})$ with $x=k(1-R)$. The bracket is less than $2$ since $x/(1-e^{-x})\le1.05/(1-e^{-1.05})<1.75$. At age zero the update is the identity. The transition log maps have Lipschitz constant one by the age-threshold proof. Thus $\log(w/z)\le C_0\kappa n^2 z^{-1-\gamma}$ and $|1-\partial_{\log z}\log w|\le 2 C_0\kappa n^2 z^{-1-\gamma}$ by telescoping products.

The probability $P$ of that path up to date $t$ satisfies $1-P\le\kappa n^2/z$ and $|\partial_{\log z}P|\le\kappa n^2/z$. Each success log probability has log-stability derivative $(1-R^2)/2\le1-R$. Write $d=1-R+p a_t$ for the day's loss from reward one. The all-success term $P d$ differs from $p a_t+\kappa e_t/z$ in value, and from its fixed-price log derivative in derivative, by at most

$$
 [5\kappa^2+3C_0\kappa^2+\kappa B] n^3/z^2.
$$

For these inequalities one uses $|1-(1+2\kappa y)^{-1/2}-\kappa y|\le 3\kappa^2 y^2/2$ and $|\kappa y(1+2\kappa y)^{-3/2}-\kappa y|\le3\kappa^2 y^2$ for $y=e_t/w$, together with $1-z/w\le\log(w/z)$.

On its first lapse, the stability is at least $c_0z^q$, since $(1+w)^q-1\ge z^q/2$ and $w\ge z$. The probability of at least two failures by $t$ is at most $(\kappa n^2/z)(\kappa n^2/(c_0z^q))$ by conditioning at the first lapse. With just one failure before $t$ we have $d\le p+\kappa n/(c_0z^q)$, and $d\le1+p$ always. For each path of positive probability $P_h$, $|\partial_{\log z}P_h|\le tP_h$, since each transition log probability has absolute log-stability derivative at most one. For a lapse this is $R(1+R)/2$, and impossible age-zero lapses stay impossible as $z$ varies. Also $|\partial_{\log z}d|\le1-R\le d$. Hence the aggregate contribution of the paths with a failure, in both value and absolute derivative, is at most

$$
 [\kappa B+(2+B)\kappa^2/c_0] n^5 z^{-1-q}.
$$

Adding the estimates and using $\sum\beta^t(t+1)^5\le120/(1-\beta)^6$ proves the two value bounds. The finite path terms are locally Lipschitz even at lapse-cap switches. Their date-$t$ expected loss has global Lipschitz constant at most $t(1+p)+1$ by the same path derivative bounds, so the discounted derivative series yields the increment by integration. Finally date-$t$ exercise can differ from its prescribed all-success action only if a failure has occurred, with probability at most $\kappa n^2/z$. Summing proves the count bound.

**Comparing optimal review counts.** Let $z_1<z_2$ be any two healthy successor stabilities from the same $s$ at consecutive ages, and let $\mu_i$ be *any* optimal tree at $z_i$ for the same price. Such trees exist by the Bellman maximum. Optimizing over deterministic contingent trees suffices. Suppose $s\ge2^{1/q}$, $p z_2\le B$, and put $\epsilon=L_B s^{-q}$. Over the interval $[z_1,z_2]$ the increment of $V_\mu$ is between $(\kappa E_\mu\pm\epsilon)(1/z_1-1/z_2)$ by integration. Optimality of $\mu_1$ at the left endpoint and $\mu_2$ at the right makes the increment of $\mu_2$ at least the increment of $\mu_1$. Thus $\kappa(E_{\mu_1}-E_{\mu_2})\le2\epsilon$. Comparing their expanded values at $z_2$ now gives $p z_2(A_{\mu_2}-A_{\mu_1})\le4\epsilon$. Consequently

$$
 C_{\mu_2}(z_2)-C_{\mu_1}(z_1)\le 4\epsilon/(p z_2)+2 C_*/s.
$$

In capped FSRS these healthy successors are strictly ordered even at the first pair of ages, since $k>0$ and recall strictly decreases.

**Every price tie crosses toward rest.** Fix $s\ge S_{\rm age}(\beta)$, write ${\cal K}_j$ for the distribution of fresh stability after a review at age $j$, and $D_j(p)$ for the difference between immediate review and waiting one day and then reviewing, as above. Since $D_j$ increases strictly in age, its sign agrees with the optimal action, including ties. At a zero, resting today attains the maximum. Exercise today followed by daily reviews and the upper bound on a policy that rests today give

$$
 p\ge\beta(1-\beta)(1-R_{j+1}).
$$

Indeed, after discarding the common current recall, the former earns $\beta/(1-\beta)-p/(1-\beta)$ and the latter earns at most $\beta R_{j+1}+\beta^2/(1-\beta)$. In particular $p s\ge d_0:=\beta(1-\beta)\kappa/(1+2\kappa)^{3/2}$ for $s\ge1$, by bounding $1-R_1$ from below using its derivative in $1/s$.

The priced fresh value as a function of $p$ is a convex maximum of affine functions with slopes $-C_\mu(z)$. Its two one-sided derivatives are realized by optimal trees (take the extreme counts among them). To see this, deterministic action trees form a compact countable product of finite sets. Reward and count vary continuously with the tree by uniform discounted tails. Difference quotients at optimizing trees for prices tending to $p$ therefore yield optimal limiting trees at $p$. Either one-sided slope of $D_j$ equals

$$
 -(1-\beta)-\beta {\cal K}_j C+\beta^2 {\cal K}_{j+1} C,
$$

where each count belongs to an optimal tree at its corresponding fresh state and the common price. We show the slope is at most $-(1-\beta)/2$ at every zero.

Set $D_0=\kappa\beta/(1-\beta)^2$ and $B_0=\max(1,4\beta^2D_0/(1-\beta))$. If $p s\ge B_0$, a fresh optimal tree at any $z$ satisfies $p C\le D_0/z$ by comparing its priced value to perpetual rest and bounding its unpriced reward by $1/(1-\beta)$. Every good successor has $z\ge s$ and every lapse successor has $z\ge c_0s^q$. Therefore at a tie

$$
 {\cal K}_{j+1} C\le D_0\left[1/B_0+1/(\beta(1-\beta)c_0 s^q)\right].
$$

This gives the claimed slope when $s^q\ge 4\beta D_0/[(1-\beta)^2c_0]$.

For $p s\le B_0$, healthy successors are at most $(1+C_0)s$ when $s\ge1$. Use $B=(1+C_0)B_0$ in the count comparison. Both lapse probabilities are at most $1-R_{j+1}\le B_0/[\beta(1-\beta)s]$ at a tie. Every count lies between zero and $1/(1-\beta)$. Thus, for all choices of the optimal continuation trees,

$$
 {\cal K}_{j+1} C-{\cal K}_j C
 \le 4L_B s^{-q}/d_0+M_0/s,
 \qquad M_0=2C_*+2 B_0/[\beta(1-\beta)^2].
$$

The negative contribution $-\beta(1-\beta){\cal K}_j C$ in the slope may be discarded. A sufficient bound covering both cases is

$$
 S_{\rm ind}(\beta)=\max\left\{ S_{\rm age}(\beta),\ 2^{1/q},
 \left(\frac{4\beta D_0}{(1-\beta)^2c_0}\right)^{1/q},
 \left(\frac{16\beta^2 L_B}{(1-\beta)d_0}\right)^{1/q},
 \frac{4\beta^2M_0}{1-\beta}\right\}.
$$

Both one-sided derivatives are strictly negative at each zero. Continuity in price implies a positive sign just to the left and a negative sign just to the right of every zero. Two such zeros cannot coexist, since returning from a negative value to zero would require a first zero with a nonpositive sign on its left. At $p=0$ daily review strictly dominates waiting today. Sufficiently large prices give strict rest, so a unique indifference price exists at every age. The age ordering already proved makes these prices nondecreasing in age. Together with the sharper $S=1$ bound for $\beta\le1/2$, this resolves existence over all discounts. For scale, the formula for $S_{\rm ind}$ gives approximately $1.66\times10^{71}$ days at $\beta=.95$ and $1.34\times10^{95}$ days at $\beta=.99$. These are conservative sufficient bounds. The near-one-day numerical cutoffs at those discounts have only the grid evidence reported in the question. Determining the *least* qualifying stability would be a stronger question than existence of an explicit cutoff.

## 7. Exact finite-horizon planning is PSPACE-complete

For unary $T$ and explicit rational local tables, deciding whether the optimum gain reaches a given rational threshold is PSPACE-complete. For membership, enumerate feasible actions and outcome vectors in a depth-first Bellman recursion. Let $D$ be the product of all input denominators. A deterministic maximizing policy exists at every finite-horizon Bellman node. Each path term for such a policy has denominator dividing $D^{(N+3)T+3}$, including the transition products and discount. This common denominator also suffices for partial sums and maximizing values. Recursion depth, counters and accumulator bit lengths are polynomial.

For hardness take a prenex quantified Boolean formula on $n$ variables with a CNF matrix. Converting a Boolean matrix to CNF uses existential gate variables appended after the original quantifiers. Write $u$ for the number of universal variables. Make one skill per clause and one witness skill per universal variable, for $k$ skills altogether. One unit-cost task reviews all $k$. A second unit-cost task reviews $k$ dummy skills. The budget is one. All skills have unit value and start at age zero. [Stockmeyer and Meyer](https://people.csail.mit.edu/meyer/meyer-stockmeyer-word-probs.pdf)

First analyze an auxiliary process. Ordinary nonfresh skills have recall $1/2$, and fresh or promoted skills have recall one. Each variable has three successive reviews of the first task.

1. A coin review at age one advances each skill on a failure. At a universal variable, its own witness can advance on either outcome and records that fair bit.
2. The next review announces a bit through its elapsed age, one for zero and two for one. Each skill must fail to advance. Clause skills record whether a literal has now satisfied their clause. A witness for this variable advances only if the announced bit matches its recorded outcome.
3. A further failure commits the bit. It must occur at age two for bit zero and one for bit one. At the last commitment each surviving witness and each surviving satisfied clause qualify for promotion.

Other ordinary positive-age outcomes enter closed states of low recall, except that the current witness's first success can record bit one at any positive age. A fresh review at an ordinary stage leaves its state and resets age. Qualification followed by a fresh review promotes with certainty. An on-time variable takes seven days from its predecessor's commitment, since age $e$ requires $e+1$ days from the previous review. Any stutter or late advancing coin delays qualification. Taking day $-1$ as the initial review, the earliest last commitment is $7n-1$. Promotion is then on day $7n$. Set $T=7n+3$ and $\beta=1-1/(2T)$. Reviewing dummies after promotion collects its first extra reward on the final date, $T-1$.

Without promoted skills the total reward is at most

$$
B_0=2k+(3k/2)\sum_{t=1}^{T-1}\beta^t .
$$

Selecting either task every day attains this ordinary baseline. An on-time promotion can add at most $\beta^{T-1}/2$ per skill. Preassign independent fair outcomes to each skill’s positive-age substages. Each is used at most once. Dead skills and dummy reviews use independent draws. Write $Q_i$ for the event that skill $i$ has failures at every required substage, excluding its own universal coin if it is a witness. On-time contribution requires $Q_i$. Set $q=\sum_i\Pr(Q_i)=(k-u)2^{-3n}+u2^{1-3n}$.

A true formula attains $B_0+\beta^{T-1}q/2$. Announce every live witness's bit, choose either bit if it is already inactive, and play the winning existential strategy. Fill all waiting days with dummy reviews. Every clause skill whose required failures occur records satisfaction, and every witness with its required failures qualifies. For a false formula, condition on all $Q_i$. Their joint probability is $2^{-3nk+u}$. The $u$ universal coin bits remain independent and fair. With probability at least $2^{-u}$ they follow a falsifying universal strategy against earlier announcements. On this event either timing precludes on-time completion, a witness rejects a dishonest announcement, or a clause remains unsatisfied. This reasoning also holds conditional on auxiliary policy randomness. At least one skill with all its required failures loses its bonus. The upper bound in the false case is $B_0+\beta^{T-1}(q-2^{-3nk})/2$.

To implement the substages, take $\delta=2^{-3nk-12}/(kT)^2$, $S=T/\delta$, and $f(x)=1/2+1/[2(1+x)]$. Assign distinct rational ordinary stabilities in $(\delta/3,5\delta/12)$ to the skill, stage and flag combinations, decreasing by substage. The flags store clause satisfaction, a pending announced bit for the required commit age, or a witness's coin. Represent each witness’s exceptional bit-one state by twice its own coin-stage stability. For $s\ge\delta/4$ let the success multiplier equal one at $R=1$ and $\max(1,\min(2,\delta/s))$ at $R<1$. A nonfresh success from an ordinary substage in the displayed interval doubles its stability. Only the designated doubled keys are live, and further nonfresh successes there reach $\delta$. Give the promotion key $h=\delta/8$ the multiplier $S/h$ at all recalls, continue it constantly for smaller stabilities and interpolate decreasingly to the two prescribed multipliers at $\delta/4$. These multipliers satisfy M. Dummies start at $\delta$. Record each prescribed failure as a move to the next lower ordinary key or to $h$. Other failures enter $\delta/4$ whenever the current stability is above that value, except that $\delta$, $S$, and $h$ retain their stability on a failure. At $\delta/4$ set $H=1$. Both outcomes keep the skill within the inactive states once it enters them. This gives polynomially many keys and reachable age entries, all rational with polynomial bit lengths.

The auxiliary process uses these same state transitions at each age and only changes reward and outcome probabilities. On the entire horizon ordinary nonfresh recall differs from $1/2$ by at most $\delta$ and promoted recall differs from one by at most $\delta$. Couple the $k$ or fewer independent exercised outcomes each day. The probability of any mismatch is at most $kT\delta$, the maximum total reward is $2kT$, and on matching trajectories the sum of reward discrepancies is at most $2kT\delta$. Thus every policy's objective differs by at most $4k^2T^2\delta$. Twice this error is less than the auxiliary gap since $\beta^{T-1}\ge1/2$. Take its rational midpoint as the threshold and subtract the explicitly computable true rest value when measuring gain. This proves the reduction.
