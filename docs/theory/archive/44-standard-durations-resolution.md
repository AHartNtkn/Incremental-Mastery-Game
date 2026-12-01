# Standard task durations from the worked solution

Give each task the time of its longest **payable** execution at the declared upper time costs. This fixed award minimizes the worst spread in pay per real minute on every ready menu and across the course. For the daily budget, count time on every attempt, including failures that earn nothing.

The guarantee is relative to a declared range of minutes per action. Content determines how many actions the interface calls for. It cannot determine how long a human takes to perform one. The results below concern harvest *funded* at a common positive income rate. The town's rate, ripening, and review load are separate determinants of total money per node. [Problem 44](44-open-problem-standard-durations.md) · [Harvest decisions](../../decisions.md#2026-11-24-income-is-a-capped-harvest-funded-by-study)

## What the builder computes

1. Expand the published task protocol into its possible executions. Include the worked example, the item and method choices, the actual compact or expanded calls, the feedback shown, and the success, failure and continuation branches of the stopping rule. A compact call contributes its own interface work once. An expanded call contributes the work the player actually does. A worked-example screen can take reading time even when it asks for no commit. [Worked-solution rules](../40-worked-solution-rules-review.md) · [Lesson and review protocol required by note 42](42-open-problem-pass-rules.md)
2. On each transition count a nonnegative vector of features. Use one count per kind of commit, the sum of the extra options at decision commits (a choice among four contributes three), and the number of sentence presentations to be read. Include other timed interface actions only through declared features. Use the actual displays, including repeats prescribed by the protocol. The units a step exercises can identify its kind. Counting every unit again as an extra action would charge the same work twice.
3. Declare a box of per-feature costs in minutes, $0\le a^-\le a\le a^+<\infty$, and a common player time multiplier $0<\sigma_-\le\sigma\le\sigma_+<\infty$. For a terminal execution $h$ with total feature vector $x(h)$ the declared time is $D(h)=\sigma\,a\cdot x(h)$. Any cost vector and speed in these intervals can be paired with any legal bounded execution. If the protocol branches on a memory state, include paths from every allowed starting state before publishing the one task award. It permits arbitrary dependence among response branches. For a distributional guarantee one can declare a smaller family of joint response laws. Neither class uses a player's measured speed.
4. Let $P_i$ contain all passing executions of lesson $i$, or all completed executions of review $i$. Let $A_i$ contain every execution the scheduler starts and charges for that task, including failed attempts. Publish the following three quantities. Only $\tau_i$ is credited to the harvest, once, on a payable completion.

$$
 L_i=\sigma_-\min_{h\in P_i} a^-\cdot x(h),\qquad
 \boxed{\tau_i=U_i=\sigma_+\max_{h\in P_i} a^+\cdot x(h)},\qquad
 H_i=\sigma_+\max_{h\in A_i}a^+\cdot x(h).
$$

For a finite task tree compute each extremum backwards. At an eligible terminal the remaining cost is zero. At a branch, take the smallest or largest of the edge cost plus the child's remaining cost, considering only children that can reach the designated terminals. A capped repetition can use the remaining item count as part of the state. This calculation needs no probabilities and makes the same award to everyone who passes the task. The stopping rule is part of the task specification. The same item trace can be administered once or five times, so its trace alone cannot determine how much work both protocols require.

The finite guarantee requires $P_i$ nonempty, $0<L_i\le U_i<\infty$, and finite $H_i$ for a hard day limit. A zero-time payable route and a positive award have no finite upper pay rate. An arbitrarily long payable route drives the lower rate to zero. A lesson that cannot pass has no payable rate to compare. Unrestricted pauses, retries within an item, or unbounded reading times cannot support a hard wall-clock guarantee. An item cap alone does not bound those times. One must declare what time the model covers, including any bounds on those actions. Scaling every minute cost by ten leaves the stored content identical and multiplies all times by ten. Thus no absolute real-minute guarantee, numerical coefficient box, or probability of a response follows from the trace alone.

## Q1. The exact pay spread

For any nonempty menu $S$, let $L_i$ and $U_i$ be the infimum and supremum of positive payable times under the declared class. The result holds for any positive finite envelopes, including correlated cost models. At rate one the question's spread, with the model allowed to differ between the maximum and minimum, is

$$
 F_S(\tau)=\frac{\max_{i\in S}\tau_i/L_i}{\min_{j\in S}\tau_j/U_j},
 \qquad \min_{\tau>0}F_S(\tau)=R_S:=\max_{i\in S}U_i/L_i .
$$

**Proof.** The fastest and slowest allowed executions of the *same* task give a ratio $U_i/L_i$ for every positive award. With $\tau_i=U_i$, the smallest pay rate on each task is one and its largest is $U_i/L_i$. Taking the largest of these reaches the lower bound. Limits suffice when extrema are approached. This choice works on every ready set at once, even overlapping sets. The worst day has value $\max_{S\text{ ready}}R_S$ and the all-task value includes every payable lesson and review. Even a singleton menu can have spread above one under this cross-model definition.

**Scale and alternatives.** For a given menu the full set of minimizers consists of the awards satisfying $cU_i\le\tau_i\le cR_S L_i$ for every $i$, for some common $c>0$. These inequalities put every pay rate in $[c,cR_S]$. Conversely take $c=\min_i\tau_i/U_i$ at an optimum. Both $L_i$ and $\sqrt{L_iU_i}$ also minimize spread simultaneously on all menus. The geometric mean minimizes the largest of the two multiplicative errors $\tau_i/L_i$ and $U_i/\tau_i$, by equalizing them. Choosing $U_i$ fixes the otherwise free scale in minutes and already reserves enough time for every paid execution. More conservative budgeting has a measurable cost below.

**Linearity depends on the class.** For a single fixed feature vector per task and the declared box, both endpoints are linear in the counts. A minimax linear rule therefore exists even when the geometric mean is nonlinear. Alternative routes and random stopping take maxima of different feature sums. Correlated coefficient sets can also make the upper envelope nonlinear. Indeed, even among fixed traces with linear time models, a linear minimizer need not exist for a general class.

To see the last claim, use four features arranged in a $2\times2$ array. Each of four tasks counts the two entries in one row or in one column, once each. The table gives the two row totals and two column totals for four positive linear cost models.

| Model | Row 1 | Row 2 | Column 1 | Column 2 |
|---|---:|---:|---:|---:|
| 1 | 2 | 3 | 2 | 3 |
| 2 | 3 | 2 | 2 | 3 |
| 3 | 4 | 4 | 2 | 6 |
| 4 | 3 | 4 | 4 | 3 |

Each row of the table is realized by feature costs $a_{jk}=r_j c_k/(r_1+r_2)$ for its listed margins $r,c$. All four tasks have $U_i=2L_i$. The minimizing inequalities force $\tau$ proportional to $L=(2,2,2,3)$. A linear tariff must pay the same total for both row tasks together as for both column tasks together, since the two aggregate feature vectors coincide. Here the totals would be four and five. The all-task optimum of two is attainable only by allowing a nonlinear tariff on these features.

### What one player can gain by switching tasks

A player's common speed cancels when comparing two choices under the *same* model. For example, if all times are $\sigma d_i$ and the awards are $d_i$, that player's spread is one on every menu. The cross-model spread is $\sigma_+/\sigma_-$. The latter measures a genuine difference in money per real minute across players even though both earn the same amount on the same pass.

There is also an exact solution if the intended objective is the worst *within-model* spread. Include an ordered pair $(i,j)$ whenever the two tasks can be chosen together. For the all-task objective include every pair. Write $w_{ij}=\sup_m\log(T_{mj}/T_{mi})$, using only time pairs jointly allowed in the same situation. Here $T$ is the positive time statistic being compared, with the same convention for both choices. Put $y_i=\log\tau_i$. The optimal log spread is the smallest $d\ge0$ satisfying

$$
 y_i-y_j+w_{ij}\le d \quad\text{for every comparison }(i,j).
$$

**Proof and computation.** Exponentiation gives exactly the pairwise pay-rate constraint for every common model. Summing it around any directed cycle gives $d$ at least the mean of the $w$'s on that cycle. Conversely set $d$ to the largest cycle mean (zero for a menu with no distinct choices). On edge $j\to i$ put length $d-w_{ij}$. All cycle lengths are nonnegative, so shortest distances from a source joined to every vertex by zero-length edges exist and satisfy the inequalities. Exponentiating the distances gives one minimizing award table. For a shared coefficient box and two fixed traces, evaluate the time ratio at box vertices with positive denominators. Holding other coordinates fixed, a ratio of affine functions is monotone or constant in the remaining coordinate, so an endpoint always suffices. Indistinguishable task inputs must share an award. If a model distinguishes them, use one variable per distinct observable input in these inequalities. The same construction with $w_{ij}=\log(U_j/L_i)$ handles that restriction for cross-model comparisons. In the published class the protocol and features already determine the endpoints.

Equal money per node and equal money per real minute are different requirements. At a fixed income rate, exact equality per passed node requires equal awards. Two deterministic lessons of durations one and two then differ twofold in pay per minute. Proportional awards equalize pay per minute and give the second pass twice the money. Exact equality of both requires equal times in that comparison. Differences in rates, additional reviews, and calendar-dependent learning also affect earnings at a milestone. A duration rule alone cannot equalize earnings across daily playtimes. [Harvest at learning milestones](13-performance-currencies-harvest.md)

## Q2. What a random-length lesson should earn

**Pay once on passing, at the figure computed before release.** The expected duration under a published response convention is itself a fixed per-node figure. It has the same direct incentives as the upper-envelope figure. Their fairness guarantees differ. Giving all nodes one flat amount likewise prevents extra pay for extending a particular lesson, but has spread $\max_i U_i/\min_i L_i$ on a menu. Even deterministic tasks can make this spread arbitrarily large.

Three time comparisons answer different questions about a sequential pass rule. Write $D$ for the time of an entire attempt, $I$ for its payable indicator, $p=\Pr(I=1)$, and $\mu=\mathbb E D$. For reviews $I=1$ even on an unsuccessful retrieval. Compute all of these under the *declared* branch law, including practice updates. If a terminal path has probability $q_h$ (the product of the successive conditional branch probabilities), then $p=\sum_{P_i}q_h$, $\mu=\sum_{A_i}q_hD(h)$, and $\mathbb E[D\mid I=1]=\sum_{P_i}q_hD(h)/p$ for $p>0$.

| Desired comparison at rate one | Time to use for pricing | What a fixed award buys |
|---|---|---|
| Each individual paid completion | All payable path times | The published $U_i$ achieves the Q1 pathwise spread. |
| Total pay divided by total time **on paid attempts** | $\mathbb E[D\mid I=1]$ | Setting the award equal to this time equalizes that ratio of expectations under one convention. |
| Total pay divided by **all study time**, including failures | $\mu/p$ for $p>0$ | Setting the award equal to this time gives expected pay $p\tau=\mu$ under one convention. |

**Proof.** One attempt funds $I\tau$ and uses $D$ minutes. The three denominators for the rates are respectively the realized paid time, $\mathbb E[ID]$ against $p\tau$, and $\mu$ against $p\tau$. For independent identically distributed retakes, the last ratio is also the long-run rate, and the expected time to first pass solves $E=\mu+(1-p)E$. The ratio of expected totals differs from the expectation of the per-attempt ratio $\mathbb E[I\tau/D]$. If failed attempts change the retry state, compute expected total time and probability of eventual pass on the complete retry process instead. For example, with sure absorption and finite mean, its expected time from state $s$ satisfies $E(s)=\mu(s)+\mathbb E_s[\mathbf1_{\rm fail}E(s')]$. Day planning still pays the time of each attempt as it occurs.

For a family of response conventions, take the lower and upper envelopes of the **chosen** time statistic and apply Q1 to those envelopes. In particular, compute $\sup_m \mu_m/p_m$ jointly under one model for the all-study objective. Using $\sup_m\mu_m/\inf_m p_m$ can overprice a task when the extrema require different models. For a finite list of laws the builder sums over paths for each law and takes the extrema. Under a single convention the unconditional expected attempt length $\mu$ pays only $p$ units per study minute if used as the pass award. If $p$ can approach zero while $\mu$ stays bounded below, no positive finite tariff gives a finite all-study spread against a positive-rate alternative. If failed *realizations* enter the minimum pay rate, one positive-time failure alongside a paid completion already makes the realized spread infinite. The published pathwise rule protects paid completions under arbitrary supported response laws. It supplies no positive lower earnings bound for failed attempts.

**Example.** Count one sentence for the worked example and one commit per practice item. The first successful item passes. A second miss ends the lesson with one sentence of feedback. For this arithmetic example, set both feature costs to one minute, speed to one, and the conditional success probability of each offered item to one half. The two passing paths take two and three minutes. The failing path takes four. Their probabilities are $1/2,1/4,1/4$, respectively. The published award is three minutes, its sharp paid spread is $3/2$, and the scheduler needs four minutes for a sure fit. Under the stated response law the mean time on a pass is $7/3$, the mean per attempt is $11/4$, and the mean time spent per pass including failures is $11/3$. A three-minute day containing one such attempt overruns with probability $1/4$. These numbers illustrate how to run the rule on a trace and a stopping policy.

**Stalling and intentional errors.** Compare the direct funding of the same task at the same income rate. Under any fixed pass award, an immediate pass gives the full amount. Delaying it, taking more items and then passing, or failing and later passing the same node once can yield at most that amount. Waiting consumes more wall time and a failed attempt consumes scheduler budget. For stochastic strategies the expected credit on one attempt is exactly $p\tau$. An extra error cannot improve it if that change weakly lowers the probability of passing. A stopping or remediation rule that *raises* pass probability after a deliberate error can give an incentive through $p$ even with constant pay. Similarly, waiting for a change in the town rate or manipulating future offers concerns the rate or scheduler. None of these effects can be ruled out by a tariff proof alone.

Crediting each item immediately would fund failed lessons, contrary to the harvest decision. Banking $b>0$ per item and releasing the sum only on a pass still pays for padding a successful attempt. With the rule “first successful item passes, at most two items,” a player able to pass on demand earns $b$ for passing now and $2b$ for an intentional miss followed by a pass. Even pay per real minute rises if the worked example costs $h>0$ and each item costs $t>0$, since $2b/(h+2t)>b/(h+t)$. For a risky extension compare $b\mathbb E[NI]$, where $N$ is the number of items, across the two strategies. Extra risk can outweigh the larger award. Mere waiting with the item count fixed earns nothing under either item scheme. If every successful path pays the same total, banking installments until pass implements the fixed award.

## Q3. Keeping a day inside its real-minute budget

Treat a failed lesson as a full scheduled attempt with zero harvest credit. For a day with task counts $n_i$, planned standard minutes $t=\sum_i n_i\tau_i$, and actual time $S=\sum D$, the hard certificate is $\sum_i n_i H_i\le B$. Each summand bounds its corresponding execution, so the proof also holds on every branch of an adaptive day. In the declared box the same upper coefficients and speed can serve every task. For a fixed list whose longest routes are jointly possible, the certificate is necessary too.

**Keep the scheduler's single tariff.** Let $k=\max_i H_i/\tau_i$ over schedulable tasks. Give it a standard-minute budget $B/k$ and require each next task to fit. Then $S\le kt\le B$ on every path. For the published $\tau_i=U_i$, $k=1$ whenever each task's longest execution can earn credit. To use the full standard budget for every real budget, $\tau_i\ge H_i$ for each task suffices. It is necessary if each task can be offered alone with $B=\tau_i$, since a longer execution then overruns. The same singleton argument with a standard allowance of $\tau_i$ proves $H_i/\tau_i$ is the least uniform conversion factor for that task. Checking the sum of the particular tasks' upper times can admit more work.

**Exact probability test.** Fix an allowed overrun probability $0\le\delta<1$. For a declared joint law $m$ and a day plan $\pi$, including its decisions after observing outcomes, let $Q_{m,\pi}(1-\delta)=\inf\{s:\Pr_{m,\pi}(S\le s)\ge1-\delta\}$. The requirement for that plan is exactly $\sup_m Q_{m,\pi}(1-\delta)\le B$. For a scalar standard-minute allowance $b$, require

$$
 \sup_{\pi:\,\sum n_i\tau_i\le b\ \text{on every path}}\;
 \sup_m Q_{m,\pi}(1-\delta)\ \le\ B ,
$$

where $\pi$ ranges only over legal day policies the scheduler or player may select. The equivalence follows by applying the quantile definition to each plan and model. On a finite tree, accumulate terminal probabilities at their total day times, sort, and take the first cumulative mass at least $1-\delta$. Test allowances at the distinct attainable standard totals, or test the actual scheduler alone when its policy is fixed. Per-task means and marginal quantiles do not specify this day distribution. With one-minute tasks that each take two minutes with probability $0.1$ and one minute otherwise, two tasks exceed a two-minute budget with probability $0.1$ under perfectly coincident overruns and $0.2$ under disjoint overruns. If the class permits point mass on every legal day path, every $\delta<1$ requires the hard certificate on actual path totals.

A sufficient scaling needs only conditional per-task tails. Choose upper times $u_i$ and allowances $\epsilon_i$ such that at **every history where $i$ is selected**, every model has $\Pr(D_i>u_i\mid\text{history},i)\le\epsilon_i$. Require $\sum n_i\epsilon_i\le\delta$ on every admitted path. Use $k_\delta=\max_i u_i/\tau_i$ and admit $t\le B/k_\delta$. On the event that no individual upper time is exceeded, $S\le B$. The probability of at least one excess is at most the expected sum of the excess indicators, which by conditioning at each selection is at most $\mathbb E\sum n_i\epsilon_i\le\delta$. This works with dependent times, adaptive choices, and early stopping. For example, an at-most-$N$-attempt day can use conditional $(1-\delta/N)$ quantiles. The joint day test can be tighter.

**Cost in lost study.** If the scheduler reserves $s_i$ real minutes per task ($s_i=k\tau_i$ under uniform scaling), the identity

$$
 B-S=\underbrace{B-\sum n_i s_i}_{\text{unpacked minutes}}
      +\underbrace{\sum_{\rm attempts}(s_i-D_i)}_{\text{overestimate on work actually assigned}}
$$

separates spare room due to whole-task scheduling from spare room due to conservative times. It holds pathwise and in expectation, including when the day's tasks depend on earlier outcomes. With hard upper reservations and $s_i\le\rho D_i$ on every charged execution, a day with $g$ unpacked minutes delivers at least $(B-g)/\rho$ study minutes. A fully packed day therefore loses at most $1-1/\rho$ of its budget, attained when every reservation is $\rho$ times actual time. For the published tariff with $H_i=U_i$ and payable paths only, one can take $\rho=\max_i U_i/L_i$. Include the shortest *failed* paths when bounding loss on all attempts. Without a bound on overestimation or on packing slack, the idle share can reach one, for example if no whole reservation fits. For chance reservations $B-S$ is signed. Expected idle minutes are $\mathbb E[(B-S)_+]=B-\mathbb E S+\mathbb E[(S-B)_+]$.

## Q4. When a player's record can change an award

A record-dependent award can be free of a direct incentive to play slowly or badly. The exact test at a fixed opportunity is monotonicity. Let $h\leadsto h'$ mean the player can turn record $h$ into $h'$ by adding delays or intentional errors while retaining the same future paid task and pass. A tariff has no gross reward for any such manipulation precisely when

$$
 \tau_i(h')\le\tau_i(h)\quad\text{for every feasible }h\leadsto h' .
$$

**Proof.** Multiply the inequality by the common positive rate. If it fails, a player able to secure the same pass at either record can earn more by worsening the record. With enough budget and negligible cost of the extra error this is a profitable deviation. If it holds, each such change weakly reduces the credit for the same pass. For a lottery over records compare expected funded credit, including the pass indicator. A higher reward for *needing* more commits, time or retries fails the test whenever that evidence can be manufactured cheaply. A rule that reduces the last task's award after an extra error satisfies it and can be nonconstant. With a budget large enough for either award and no subsequent tasks, it creates no financial benefit from making the error.

Speed neutrality imposes equality along delay-only changes, and equal credit for the same completed work across players imposes equality across their records. Moreover, a lower individual award can admit an extra task if the scheduler also charges that lower amount. For example, with two standard minutes left, a task priced at two fills the day. If a past error changes its price to one, a further task priced at one can fit. If the further task pays at a higher income rate, total funding can rise. A game-wide incentive claim must compare expected **total** pay and time under reachable continuations, including pass probabilities and changed offers. Record-dependent discounts need not pass that test. Publishing one content-only award enforces equality for the same pass and gives the player no way to change that task's price by altering their record.
