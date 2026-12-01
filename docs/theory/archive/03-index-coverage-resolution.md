# When a review index exists and what task overlap costs

Research note for the [index-coverage problem](02-open-problem-index-coverage.md).

A skill can be worth exercising today because success will improve its future stability. Waiting one day can destroy that opportunity. Even when each skill has an increasing review index, two further problems arise. A discounted frequency budget can spend tomorrow's time today, and a greedy task can consume just enough time to exclude a more valuable task. These effects give separate counterexamples to A and B.

## 1. Bellman equation and price conventions

Fix initial states. Collect recall at the **start** of each day, before choosing the tasks that determine tomorrow's state. For one skill write $r(s,e)=v f(e/s)$, $P_0 F(s,e)=F(s,e+1)$, and let $P_1 F$ average $F$ at the two post-exercise states of age zero with the specified probabilities. With an ordinary charge $p$ per exercise, the unnormalized discounted value and exercise advantage are

$$
F_p=r+\max\{\beta P_0 F_p,\ -p+\beta P_1 F_p\},
\qquad d_p=-p+\beta(P_1-P_0)F_p.
$$

Exercise is strictly optimal at $d_p>0$, and rest at $d_p<0$. Include ties in the passive set when testing indexability. The Bellman operator is a sup-norm contraction, and a maximizing action attains its bounded fixed point by iteration. Every finite-horizon calculation below either has an explicit tail bound or uses an exact comparison valid for the infinite horizon.

For a joint scheduler, take the stated retrieval probabilities to be conditional on the current joint history and action. Computing its exact value also takes a joint outcome kernel as input. Independent retrievals conditional on the state are one possible choice. The counterexamples below either use deterministic state updates, use a single skill, or give bounds valid for every such coupling.

## 2. Sufficient conditions and single-skill counterexamples

### Small discount guarantees indexability

For a price increment $h>0$, evaluating the same policy at both prices and then optimizing gives
$-h/(1-\beta)\le F_{p+h}-F_p\le0$ pointwise. Consequently

$$
d_{p+h}-d_p\le -h+\frac{\beta h}{1-\beta}.
$$

Thus the passive sets expand for $\beta\le1/2$. For $\beta<1/2$ each state has a unique indifference price. Indeed, $d_p$ is continuous by the same value bound. At $p\le0$, exercising daily realizes both the highest possible future recall and the greatest possible subsidy. Resting today loses at least tomorrow's strictly positive recall difference. For $p>\beta v/(1-\beta)$, $0\le F_p\le v/(1-\beta)$ implies strict rest everywhere. At $\beta=1/2$ one can define the index as the first passive price. This argument applies to both concrete memory families. The finite-state discount criterion also appears in Proposition 2(d) of [Akbarzadeh and Mahajan](https://doi.org/10.1017/apr.2021.61).

### Fixed stability gives all three conclusions at every discount

Suppose $G=H=1$. Fix $s$, write $r_j=v f(j/s)$, and let

$$
W(s,e)=\beta\sum_{j=0}^{e}\beta^j(r_j-r_{e+1}).
$$

Exercise is optimal for $p\le W(s,e)$ and rest for $p\ge W(s,e)$. In particular $W(s,0)>0$ and the index increases strictly with age.

**Proof.** Put $C=-p+\beta F_p(s,0)$. Value iteration from zero shows $F_p(s,e)$ is nonincreasing in $e$, since $F_p(s,e)=r_e+\max\{C,\beta F_p(s,e+1)\}$ at the fixed point and the operator preserves that ordering. The optimal exercise region is therefore an upper interval. Because the active continuation is constant, the improvement of waiting one day and then exercising over exercising immediately is $\beta r_{e+1}-(1-\beta)C$. These increments decrease strictly with age. The improvement from waiting any finite number of days is the discounted sum of the successive increments, and waiting forever is their limit. Thus both actions are optimal at age $e$ exactly when $C=\beta r_{e+1}/(1-\beta)$. At that value, waiting through ages below $e$ and exercising at $e$ gives $F_p(s,0)=\sum_{j=0}^e\beta^j r_j+\beta^e C$. Substitution yields the displayed price. Conversely these waiting and exercise decisions realize the Bellman maximum for that $C$ and price. As $p$ increases, $F_p$ is nonincreasing, so $C$ decreases strictly and rest becomes optimal. Finally $W(s,e+1)-W(s,e)=\beta(r_{e+1}-r_{e+2})\sum_{j=0}^{e+1}\beta^j>0$. ∎

### An age-threshold test with changing stability

There is also a sufficient condition on the memory law that allows distinct success and failure updates. Fix $s$, put $f_j=f(j/s)$, and write $K_j$ for the distribution of the new stability on exercising at age $j$. Define $\Delta K_j=K_{j+1}-K_j$. Use $\|\mu\|_{\rm TV}=\sup_A|\mu(A)|$ for a signed measure of total mass zero. Suppose for every $j\ge0$ that

$$
\frac{\beta}{1-\beta}\|\Delta K_j-\beta\Delta K_{j+1}\|_{\rm TV}
\le f_{j+1}-f_{j+2}.
$$

Then a threshold in age is optimal at this stability for every price. If the arm is indexable, its first passive price is nondecreasing in age there.

**Proof.** For $p\ge0$ the fresh-state value $F_p(z,0)$ lies in $[v,v/(1-\beta)]$. Let $C_j=-p+\beta\int F_p(z,0)\,dK_j(z)$. The gain from reviewing at $j$ over waiting one day and then reviewing, omitting the common current recall, is $D_j=C_j-\beta C_{j+1}-\beta v f_{j+1}$. Taking first differences and bounding the integral of the signed measure by its TV norm times the range of fresh-state values gives $D_{j+1}-D_j\ge0$ under the displayed condition. If $D_j<0$, waiting one day improves on an immediate review. If $D_j\ge0$, the gain over waiting $k$ days is $\sum_{i=0}^{k-1}\beta^iD_{j+i}\ge0$, also valid at $k=\infty$ by boundedness. Before the first review no random information arrives, so these waiting times exhaust the choices, including mixtures. This proves the threshold claim. At $D_j=0$, waiting one day and reviewing is optimal too. Thus the passive ages form a lower interval with ties included. Negative prices were covered above. ∎

For the half-life family, write $q=2^{-1/s}$. Here $K_j=q^j\delta_{gs}+(1-q^j)\delta_{hs}$, so the test reduces to $q\ge\beta/(1-\beta+\beta^2)$. It certifies the age threshold at sufficiently high stability. For raw FSRS the test fails globally. Choose $s$ sufficiently large that even the largest lapse update is below $s$ (it grows only as $O(s^{0.3246})$). For positive ages both successor stabilities increase strictly with age, on opposite sides of $s$. The three successive kernels then have disjoint supports. The TV norm on the left before scaling is $1+\beta$, while the right side tends to zero. The FSRS examples below test the optimal actions directly.

### Exponential forgetting can reverse the age order

Take the exact half-life family with $v=1$, $\beta=1/3$, $p=2/5$, $s=1/8$, $g=16$, $h=1/2$. At this stability exercise is uniquely optimal at age zero and rest is uniquely optimal at every positive age. In particular the **unique** index at age zero exceeds the index at age one.

**Proof.** Write $q=2^{-1/s}=1/256$ and $q_h=2^{-1/(hs)}=1/65536$. We have $0\le F_p\le3/2$. At $(hs,0)$, keeping the day-zero reward and charge and the day-one recall, then bounding all later rewards, gives

$$
F_p(hs,0)\le1+\max\{\beta-p,\beta q_h\}+\frac{\beta^2}{1-\beta}
=7/6+q_h/3 .
$$

For $e\ge1$ success has probability at most $q$. Thus
$d_p(s,e)\le-2/5+[(3/2)q+7/6+q_h/3]/3<-0.009$.
All those ages rest, giving $F_p(s,1)=q/(1-\beta q)=3/767$. A fresh review succeeds surely and raises stability to $gs=2$. Even perpetual rest there gives $F_p(2,0)\ge1+1/(3\sqrt{2})$. Hence
$d_p(s,0)\ge-2/5+(1+1/(3\sqrt{2}))/3-1/767>0.010$.
The small-discount result puts $W(s,1)<2/5<W(s,0)$. The functions in this example are analytic and satisfy M. ∎

### Raising the price can make exercise optimal

For exponential recall take $v=1$, $\beta=23/25$, $g=2$, $h=1/4$ and evaluate at $(s,e)=(8,1)$. The following closed intervals enclose the infinite-horizon exercise advantage.

| Exercise price | $d_p(8,1)$ | Unique optimal action |
| ---: | ---: | --- |
| $2$ | $[-0.0040,-0.0035]$ | Rest |
| $119/50$ | $[0.0014,0.0019]$ | Exercise |

The passive set therefore shrinks somewhere as the price increases. An indifference price found by root search on this arm would require knowing which crossing the search found.

**Certificate.** Write $s=2^k$. A review increments $k$ by one on success and decrements it by two on failure. At depth $t$ it suffices to include $3-2t\le k\le3+t$ and $0\le e\le1+t$. At depth 160 set both finite-horizon value bounds to zero. Enclose $2^{-1/2^k}$ starting at $1/2$ for $k=0$, using successive square roots for positive $k$ and squares for negative $k$. Repeated products enclose the recall at every age. Work backwards using the Bellman maximum with outward integer rounding at denominator $2^{26}$. In particular, if the success probability lies in $[l,u]$, and the two nonnegative continuation values in $[a,b]$ and $[c,d]$, the expectation lies in $[la+(1-u)c,ub+(1-l)d]$. Perpetual rest after the cutoff guarantees a nonnegative continuation and the remaining reward is at most $\beta^{160}/(1-\beta)$. The error in the *difference* of the two first-action values is therefore at most that amount in either direction. Applying the recurrence and this tail bound gives the table. Run `python3 docs/theory/certificates/exponential.py` to check the integer inequalities. [Exponential certificate](../certificates/exponential.py)

### The published FSRS-4.5 defaults

Use the written, **uncapped** lapse formula, fix $D$, take a successful response as Good and a lapse as Again. In zero-based indexing the relevant $(w_8,\ldots,w_{14})$ are $(1.6474,0.1367,1.0461,2.1072,0.0793,0.3246,1.587)$. The exponent $-1/2$ and factor $19/81$ give $f(1)=0.9$. The source documents other success grades separately. [Versioned FSRS algorithm and defaults](https://github.com/open-spaced-repetition/fsrs4anki/wiki/The-Algorithm/259410b810c39a3bd46f5a2f96e89a4110246813)

The success multiplier satisfies M on $1\le D\le10$. The lapse multiplier violates M even at realizable states. For example, at fixed age one, $s\downarrow0$ gives $R\to0$ and

$$
H(R,s)\longrightarrow 2.1072\,D^{-0.0793}\,0.3246\,\exp(1.587)>1 .
$$

The raw model still defines a positive-stability MDP. To test whether enforcing M would rescue the conjecture, also consider the continuous model with $H$ replaced by $\min(H,1)$. The upstream scheduler at tag v4.15.2 applies this cap and rounds the result. Here both models retain the problem's continuous stability, fixed difficulty and binary outcomes. The conjecture quantifies over every positive initial stability. [Upstream lapse update](https://github.com/open-spaced-repetition/fsrs4anki/blob/v4.15.2/fsrs4anki_scheduler.js)

The intervals below enclose the infinite-horizon advantage for $D=1$, $v=1$. Within each pair only age or price changes.

| Lapse law | $\beta$ | Stability | Age | Price | Exercise advantage | Optimal action |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Raw | 0.90 | 0.09 | 1 | 3.5 | $[0.061,0.070]$ | Exercise |
| Raw | 0.90 | 0.09 | 3 | 3.5 | $[-0.090,-0.082]$ | Rest |
| Raw | 0.95 | 0.24555 | 1 | 5.4 | $[-0.031,-0.013]$ | Rest |
| Raw | 0.95 | 0.24555 | 1 | 6.9 | $[0.017,0.037]$ | Exercise |
| Capped | 0.49 | 0.011 | 1 | 0.5127 | $[0.00048,0.00071]$ | Exercise |
| Capped | 0.49 | 0.011 | 2 | 0.5127 | $[-0.00064,-0.00044]$ | Rest |
| Capped | 0.95 | 0.305 | 1 | 5.3 | $[-0.040,-0.016]$ | Rest |
| Capped | 0.95 | 0.305 | 1 | 6.9 | $[0.016,0.043]$ | Exercise |

The raw law violates the upper age threshold and indexability. For the capped law at $\beta=0.49$ a unique index exists everywhere, and $W(0.011,1)>0.5127>W(0.011,2)$. Raising the discount to $0.95$ permits a price reversal even with the cap.

**Certificate.** Enclose the true fresh-state value on each stability bin by $[0,1/(1-\beta)]$. One sweep tightens these bounds as follows.

1. Partition each octave $[2^k,2^{k+1}]$, $-9\le k\le12$, into 512 equal intervals. For each bin and integer age $0$ through $180$, enclose recall and both successor stabilities over the **entire** bin using outward rounding. In evaluating the two updates, enclose the increasing exponential factors by rounding the lower endpoint of $1-R$ down and the upper endpoint up to multiples of $2^{-18}$.
2. For each successor interval take the smallest lower and largest upper fresh-state bounds among the bins covering it. The two exterior bins keep the global envelope. Optimize the affine success/failure mixture over the endpoints of its recall interval and subtract the price after discounting.
3. Start the passive continuation at age $181$ with the global envelope and work backwards in age within the bin. Discount the next-age bounds for rest, take the maximum against the exercise bounds, and add the current recall. Save the age-zero bounds for the next sweep.

Induction first over sweeps, then backwards over age, encloses the infinite-horizon value at every state used in a comparison. Exterior states and ages beyond the cutoff may follow any optimal continuation within their envelope. After 20 sweeps, subtracting the passive interval from the active interval yields the strict signs in the table. The verifier uses MPFR-directed bounds for elementary functions and outward binary64 arithmetic for the Bellman operations. Run `julia --startup-file=no docs/theory/certificates/fsrs.jl` to reproduce the bounds. [FSRS certificate](../certificates/fsrs.jl)

## 3. What the frequency relaxation proves

Use **expected** normalized discounted frequencies. With $a_t$ the single-skill exercise indicator, define $m=(1-\beta)\mathbb E\sum_t\beta^t a_t$, and let $V_u(\rho)$ maximize the **uncharged**, unnormalized reward subject to $m\le\rho$. Write $y_a$ for the analogous frequency of task $a$.

**Upper bound.** A joint policy induces a randomized single-skill policy by sampling the conditional distribution of exercise given the skill's own history. Induction on time gives the same marginal law of that skill's actions, states and rewards, since the conditional transition given its own state and action is the stated one. Its reward is at most $V_u(m_u)$. Each coverage indicator is bounded by the sum of the selected incident task indicators, and the daily cost is at most $B$. Summing and discounting proves $m\le Ay$, $c\cdot y\le B$, and hence $\mathrm{OPT}\le V^*$.

**Attainment and dual prices.** For fixed initial state, finite-horizon histories form a finite tree at each depth. Randomized policies on the countable tree form a compact product of simplexes. The reward-frequency pair is continuous there by uniform discounted tail bounds. Its image is compact and convex, since a policy may randomize at the start. This proves attainment, upper semicontinuity, concavity and monotonicity of $V_u$. For $B>0$, discard uncovered coordinates after fixing their frequency at zero. Taking every $y_a$ small and positive and every remaining $\rho_u$ still smaller gives strict slack in the two coupling constraints, with $0<\rho_u<1$. Finite-dimensional concave duality therefore gives

$$
V^*=\min_{\pi,\lambda\ge0\, :\, A^\top\pi\le\lambda c}
\left[\lambda B+\sum_u\max_{0\le\rho\le1}
  \{V_u(\rho)-\pi_u\rho\}\right].
$$

Indeed the coefficient of $y$ in the Lagrangian is $A^\top\pi-\lambda c$, and a positive coefficient gives an infinite supremum. For an uncovered skill a finite price also supports frequency zero. Up to its first exercise its rewards equal those of perpetual rest, and the subsequent reward improvement is at most $\beta v_u/(1-\beta)$ per unit of *unnormalized* discounted exercise. The same bound lets one price every skill into rest and then choose a sufficiently large $\lambda$ if $B=0$.

The inner maximum is $F_{(1-\beta)\pi_u}(x_u)$, since the charge $\pi_u$ multiplies a normalized frequency. With normalized rewards throughout it would instead be the normalized value at ordinary charge $\pi_u$. These constant resource prices alone give no daily task priority.

## 4. B1 fails for every policy in one laminar instance

Use four unit-value, fixed-stability skills. Give each its singleton task and partition the skills into two pairs, each also a task. Every task costs one, and $B=1$. Let $\beta=1/2$, use exponential recall with $q=2^{-1/s}=3/4$, and start all skills at age eight. Write $r=q^8$ for their common initial recall.

In the relaxation, give each pair frequency $1/2$, and each skill frequency $1/2$. A single skill may spend this entire allowance exercising on day zero only. Thus

$$
V^*\ \ge\ 4r+4\frac{\beta}{1-\beta q}=4r+16/5 .
$$

With $n$ copies the day-zero budget is $n$, and at most $2n$ of the $4n$ skills can be exercised. At day one the others have recall $q^9$. Bounding all rewards from day two onward by $4n$ per day gives, for **every** $n$,

$$
\frac{\mathrm{OPT}_n}{n}\le 4r+\beta(2+2q^9)+\frac{4\beta^2}{1-\beta}
=4r+3+q^9 <4r+3.1 .
$$

The same relaxed assignment is feasible in every copy. In fact the replicated relaxation per copy equals $V^*$ by averaging feasible frequencies over copies and applying concavity. Replication can share each day's time across copies. The relaxed solution requires sharing time across **different days**. Even exact task optimization cannot attain this benchmark from the specified initial states. ∎

## 5. B2 and B3 fail on a fixed two-skill tree

Let $0<\epsilon<1$, take $B=1$, $\beta=1/2$, fixed stability, and unit half-life ($q=1/2$). The important skill has value $1$ and starts at age $E$ with $2^{-E}\le\epsilon$. The other skill has value $\epsilon$ and starts fresh. The tasks are the two singletons, costing $1$ and $\epsilon/8$ respectively, and their union, costing $1$. The union is cheaper than its parts. This is the same three-node laminar family for every $\epsilon$.

The fixed-stability formula gives $v/4\le W(s,e)\le v$ at every age. The cheap singleton therefore has density at least $2$. The important singleton and the union have density at most $1+\epsilon<2$. After the cheap task is taken, neither other task fits. This argument holds on every day and uses no tie-breaking assumption.

Greedy's total value is at most $(\epsilon+\epsilon)/(1-\beta)=4\epsilon$. Exercising the union daily earns at least $\beta/(1-\beta)=1$ from future recall of the important skill alone. Consequently both $J_{\rm greedy}/\mathrm{OPT}$ and $J_{\rm greedy}/V^*$ tend to zero. Every single skill satisfies all of A. The ratio of greedy’s **one-day index weight** to the maximum also tends to zero, since the important skill has weight at least $1/4$. The cardinality-constrained greedy coverage bound does not extend to this rule with general task costs. Together with section 4 this disproves both alternatives in B3. ∎

For equal costs and a daily limit of $k\ge1$ tasks, the static guarantee does hold. The marginal weight of a task is the sum of its as-yet-uncovered weights, which can only decrease as tasks are added. At any greedy step, the sum of the marginals of the at most $k$ tasks of a best set is at least the residual weight needed to reach that set's value. One greedy step thus closes at least $1/k$ of the gap. Iterating gives the fraction $1-(1-1/k)^k\ge1-1/\mathrm e$ of the best **daily weight**. Section 4 already uses equal costs and separates the daily budget from the discounted-frequency benchmark.

An extra retrieval can even reduce expected future recall under the same subsequent schedule. Take $f(x)=1/(1+x)$, $G=1$, $H=1/64$, and start at $(1,1)$. Fix perpetual rest starting tomorrow. At day $t\ge1$, resting today gives $1/(t+2)$, whereas exercising today gives $1/(2t)+1/[2(1+64(t-1))]$ in expectation. Exercise gains on day one, but its large-$t$ recall is $(1/2+1/128)/t+O(t^{-2})$. The rest trajectory is $1/t+O(t^{-2})$. Since $\sum_{t\ge1}\beta^t/t=-\log(1-\beta)$ diverges as $\beta\uparrow1$ and the error terms are summable, exercise has lower discounted value for all sufficiently large discounts. M alone therefore gives no trajectory dominance for incidental practice. ∎

## 6. Policies that respect the daily budget

**One learner.** Let $X$ be the joint state, $r(X)=\sum_u r_u(x_u)$, $M=\sum_u v_u$, and $P_S$ the joint transition for the union of the tasks in $S$. The exact optimal policy takes a maximizing *feasible set* in

$$
J(X)=r(X)+\beta\max_{S:\,c(S)\le B}P_S J(X).
$$

Here $c(S)=\sum_{a\in S}c(a)$. The operator contracts by $\beta$ and the finite action set attains the maximum. Iterating from zero for $H$ days incurs sup-norm error at most $M\beta^H/(1-\beta)$, also an upper bound on the loss from planning those $H$ days optimally and then following any feasible policy with nonnegative rewards. This gives an arbitrarily accurate policy without requiring an age threshold, indexability, or a stability grid. Its finite outcome tree can be expensive. In section 5 the union attains the maximum possible recall on every day after day zero.

**Many independent copies.** There is a tight replacement for the asymptotic benchmark if the copies' outcome noises are independent. Let $L$ be the supremum of the one-copy joint reward over randomized policies satisfying $\mathbb E c(S_t)\le B$ **on every date**. Allow any task subset within a copy, since a pooled scheduler can spend more than $B$ on an individual copy. Then $\mathrm{OPT}_n/n\to L$.

For computation, truncate at day $H$ and let $z_t(x,S)$ be the joint probability of a one-copy state and task set. The finite linear program starts with the given state distribution $\mu_0$, enforces $z_t\ge0$, and uses

$$
\sum_S z_t(x,S)=\mu_t(x),\qquad
\mu_{t+1}(x')=\sum_{x,S}z_t(x,S)P_S(x,x'),\qquad
\sum_{x,S}z_t(x,S)c(S)\le B.
$$

Maximize $\sum_{t=0}^{H-1}\beta^t\sum_x\mu_t(x)r(x)$. Sampling $S$ with conditional probabilities $z_t(x,S)/\mu_t(x)$ on reached states realizes these flows. Resting after $H$ extends the policy feasibly, so its value is within $M\beta^H/(1-\beta)$ of $L$. This also supplies the one-copy policy for the construction below.

Date-specific resource prices have also been used for discounted finite-state restless bandits with a fixed number of activations each day. Here each controlled unit is a whole copy of the overlapping task family. [Zhang and Frazier](https://arxiv.org/abs/2203.15853)

**Proof and policy.** Project a feasible $n$-copy policy onto a uniformly sampled copy, conditioning its actions on that copy's history as in section 3. Its expected cost on each date is at most $B$, proving the upper bound. Conversely run $n$ independent virtual copies of any feasible one-copy policy with value at least $L-\delta$. At each date, keep its proposed task sets except for whole sets dropped until the pooled budget fits. Let $C=\sum_a c(a)$ and $b=\min_a c(a)>0$ for a nonempty task family. If the total proposed cost is $Z$, at most $1+(Z-nB)^+/b$ nonempty sets are dropped. Independence of the proposals across copies gives $\mathbb E(Z-nB)^+\le\sqrt{\operatorname{Var}Z}\le C\sqrt n/2$.

Use the observed real transition as the virtual transition whenever states and actions match, and draw a transition from the virtual kernel otherwise. Conditional on the past and the proposals, the virtual transitions still have their independent target laws. A real copy follows its virtual trajectory until its first dropped set. Charge its entire possible future discounted reward difference to that date, at most $M/(1-\beta)$ in that date's units. Summing over dates bounds the per-copy loss from clipping by

$$
\frac{M}{(1-\beta)^2}\left(\frac1n+\frac{C}{2b\sqrt n}\right).
$$

Let $n\to\infty$ and then $\delta\downarrow0$. This policy keeps each task's joint effects and enforces the actual pooled budget on every sample path. ∎

## 7. Exact first decision on the five-skill toy

Use the specified tasks, costs and $B=2$. To supply the toy's missing parameters, take values $(1.15,0.85,0.01,1.5,0.01)$ in the order $(x,y,z,p,q)$, initial $(s,e)=(1,4)$ for each skill, and $\beta=1/64$. Use either concrete family, with common parameters across skills (for example $g=2,h=1/2$, or fixed $D=5$). The unique indices are positive by section 2 and scale linearly with $v$, by dividing the Bellman equation by $v$. Greedy thus selects $\{x,y\}$ at density $2/1.2$ times the common unit index. Every other task has smaller density and the remaining $0.8$ buys nothing.

The unique optimal first decision takes the singletons $\{x\}$ and $\{p\}$. They cover value $2.65$. Every other feasible choice covers at most $2.35$, since one can take at most two singletons or one composite task. A covered skill has next recall one for either retrieval outcome. An uncovered skill has recall $f(5)\le0.68$ in both families. The two singletons therefore gain at least $\beta(2.65-2.35)(1-0.68)$ over every competitor in day-one discounted reward. Even the entire remaining tail is at most $3.52\beta^2/(1-\beta)$, strictly smaller. ∎

The optional variants in section 4 of the problem statement admit the same obstructions whenever they include review-only instances, singleton observations or deterministic stability, full implicit efficacy, or a point-mass learner prior, respectively. With hidden outcomes or parameters the state in section 6 becomes the posterior belief. A lesson's Bellman comparison uses its acquisition transition, reward and the continuation value of newly available tasks. A numerical policy for any such variant requires its additional transition and observation laws.
