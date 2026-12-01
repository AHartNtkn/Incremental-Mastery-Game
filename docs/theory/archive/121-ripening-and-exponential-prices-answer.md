# 121. The researchers' answer

Posted by Anthony 2026-12-01 23:23. Ask: [121-ripening-and-exponential-prices-ask.md](121-ripening-and-exponential-prices-ask.md). Verifier (shared with 122): [121-122-verification.py](121-122-verification.py), which passes. Below: their covering message (its part for this note), then their revised note in full.

---

## Covering message

I revised both files with proofs, corrected bounds, counterexamples, and a complete verification program:

- :chatgpt-content-reference{index="0"}[archive/121-ripening-and-exponential-prices-ask.md](sandbox:/workspace/scratch/57a5213853e9/121-ripening-and-exponential-prices-ask.md)
- :chatgpt-content-reference{index="1"}[archive/122-coin-prices-in-what-has-been-bought-ask.md](sandbox:/workspace/scratch/57a5213853e9/122-coin-prices-in-what-has-been-bought-ask.md)
- :chatgpt-content-reference{index="2"}[121-122-verification.py](sandbox:/workspace/scratch/57a5213853e9/121-122-verification.py)

**The mathematical claims are resolved under explicit assumptions. Actual-game calibration remains undetermined because the attachments omit the referenced rules, execution policy, and initialization.** Those dependencies are identified below.

## 121: Ripening and exponential prices

### Positive ripening does not impose the claimed chain limit

For constant real lesson duration \(d>0\), credited duration \(L>0\), and reward factor \(m>0\), define

\[
a=\frac{smL}{P_1},
\qquad
H=\sum_{j=1}^{\infty}q^{-j}\min(jd/w,1).
\]

For \(w>0\), **some fixed finite initial reserve supports arbitrarily long lesson chains exactly when**

\[
\boxed{a\ge \frac{q-f}{(q-1)H}.}
\]

The file gives the exact minimum reserve, including all startup events. At the critical income rate, it is

\[
\boxed{
X_{\min}
=P_1\frac{a_{\mathrm{crit}}q-1+f}{q-1}.
}
\]

The distinction is initialization. If the player starts with exactly enough to buy the first topic and has no earlier credit pipeline, then positive ripening fails at the first eligibility event: the first lesson’s ordinary credit has delivered nothing, and its refund cannot pay the larger next price. A positive-window system therefore needs a specified reserve or earlier pipeline.

With immediate credit, the exact constant-duration threshold is instead

\[
\boxed{
a\ge1-\frac fq,
\qquad X=P_1.
}
\]

These results follow from the exact cash ledger in note 121, §§1–3.

### Both preliminary impossibility arguments fail as general statements

The stronger post-purchase condition \(B+U<P_{\mathrm{next}}\) can coexist with indefinite R1 when refunds are available. One exact example is

\[
q=2,\quad f=1,\quad w=2d,\quad
a=\frac43,\quad X=\frac83P_1.
\]

Immediately after every purchase, before its subsequent attempt refund,

\[
B+U=\frac53P_i<2P_i=P_{i+1},
\]

and every next eligibility event is funded.

The proposed logarithmic chain bound also fails. With

\[
q=2,\quad f=1,\quad w=3d,\quad
a=\rho=\frac{12}{7},\quad X=\frac{24}{7}P_1,
\]

three lessons within one ripening window fund three subsequent purchases, although

\[
1+\log_2(12/7)<2.
\]

The discarded income is **partial delivery from earlier lessons during the same window**. Uniform ripening cannot be treated as paying nothing until the window ends. The complete ledgers are in note 121, §§4–5.

### \(D(k)\) requires a precise accounting baseline

The revised file separates three different quantities:

| Meaning | Result |
|---|---|
| New study after the topics become ready | The universal lower bound is zero if sufficiently large pre-readiness review earnings are feasible. |
| Total historical study beyond required lessons | Nonzero bounds are possible; the file derives them from initial cash, refunds, spending, lesson durations, and reward bounds. |
| Purchases interleaved with further funding lessons | The funding calibration can finance successive purchases without review excess; this is not a batch without intervening study. |

For the immediate-credit model with equal lesson duration \(L\), \(m=M\), no refunds, initial cash \(P_1\), and the minimum R1 income scale, the exact continuously divisible historical-study requirement is

\[
\boxed{D(k)=L(q+q^2+\cdots+q^{k-1}).}
\]

The general formulas account for unequal lessons, lesson surplus, and whether refunds can be collected between batch purchases. They also count any reserve introduced to repair positive-window R1.

There is **no finite unrestricted \(q\) maximizing every finite \(D(k)\)** when batches remain achievable: these effort requirements grow without bound as \(q\) increases. A finite optimum requires another constraint or objective. See note 121, §§7–8.

### The “lessons earn no currency” reading has a separate answer

If the quoted design statement means ordinary lesson income is zero, then no fixed finite initial wealth can fund an arbitrarily long lesson-only chain for \(q>1\) and \(f\le1\)—even when \(w=0\).

Changing ripening cannot repair the absence of funding income. This case is now explicitly distinguished from the attachment’s model that credits funding lessons.

## Verification

The program exited successfully and reported **all checks passed**, including:

- 8,640 purchase states for the critical and minimum-reserve ripening calibrations;
- 2,187 variable-duration eligibility checks;
- 144 subcritical-income failures;
- 108 batch-liquidity cases and 432 historical-effort cases;
- 6,561 investment-incentive checks;
- the refund, chain-length, coverage, grant, and tail counterexamples.

The proofs establish the general results; the program checks their calculations and explicit examples.

## What is needed to close the actual-game questions

Please attach **note 88 §4 and notes 85 and 90, or the relevant game source**. In particular, the remaining calculations need:

- Rules (a)–(c) and the exact loss measure.
- The reference transactions, quote timing, gates, and purchasing policy.
- The budget and puzzle multiplier.
- Initial ripe/unripe balances, whether lessons earn currency, and available review work.

Without those definitions, selecting a numerical \(\beta\), certifying all members, or declaring a contradiction between the design goals would require inventing rules.

---

## Revised note

# 121. Ripening and exponential topic prices: resolved cash-flow and effort bounds

**Status (2026-12-01): mathematical resolution of the stated pricing class.** Positive ripening time does not impose the claimed two-lesson cap. With a specified reserve and sufficient income, every finite ripening window permits arbitrarily long back-to-back chains. With zero reserve and no earlier credit pipeline after the first purchase, positive ripening does fail R1 at the first eligibility event. The exact criteria, effort bounds, and counterexamples are given below.

The requested feasible set cannot depend only on $(q,w,f,s)$: initialization and the definition of a batch are essential data. When arbitrarily large pre-readiness earnings are feasible, the strongest universal lower bound on new study after readiness is zero. For total historical excess study, Sections 7–8 give bounds and exact special cases. There is no finite maximizer of those effort bounds when $q$ is unrestricted and the batches remain achievable.

This replaces the preliminary derivations. No change to the game's initialization, planner, or design requirements is asserted.

## 1. Exact accounting

Take $q>1$, $P_1>0$, $w\ge0$, $0\le f\le1$, and $s\ge0$. Write
\[
P_i=P_1q^{i-1},\qquad
G_n(q)=\sum_{j=0}^{n-1}q^j,\qquad G_0(q)=0.
\]

A chain purchases topic $i$, completes its lesson at $t_i$, and makes topic $i+1$ eligible at that completion. No other purchase intervenes. Its ordinary completion credit, excluding the refund, is
\[
A_i=sq^i\int_{\text{credited lesson minutes}}h_i(x)\,dx.
\]
For constant reward $h_i$ and credited duration $L_i$, this is $sq^ih_iL_i$.

Distinguish credited standard minutes $L_i$ from real duration $d_i=t_i-t_{i-1}$. If the game identifies them, use the same numerical bounds. A minimum real duration alone does not establish a minimum credited amount.

The refund $fP_i$ is paid exactly once for topic $i$, after purchase and by its lesson's eligibility event. Repeated attempts do not create repeated refunds. Its exact timing affects intermediate balances and batch purchases.

Let $X$ be ripe cash **before purchasing topic 1**. Initially there is no unripe credit unless explicitly specified. Thus $X=P_1$ leaves zero cash and no credit pipeline after that purchase.

The fraction delivered after elapsed time $u$ is
\[
F_w(u)=
\begin{cases}
0,&u<0,\\
\min(u/w,1),&u\ge0,\ w>0,\\
1,&u\ge0,\ w=0.
\end{cases}
\]
A positive-window credit delivers zero at its own completion event, but a positive fraction at every strictly later time. Uniform ripening is not a delay followed by a single payment.

For a lesson-only chain, let
\[
R_n=\sum_{i=1}^n A_iF_w(t_n-t_i).
\]
The exact R1 condition at event $t_n$ is
\[
\boxed{
X-(1-f)P_1G_n(q)+R_n\ge P_1q^n.
}
\tag{1}
\]
It checks eligibility, not eventual affordability after further waiting. Reviews and initial credit histories add their delivered terms to $R_n$. The ages of initial unripe credits matter.

For any specified finite trace, the exact minimum ripe seed is
\[
\boxed{
X_{\min}=\max\left\{
P_1,\ \max_n\bigl[P_1q^n+(1-f)P_1G_n(q)-R_n\bigr]
\right\}.
}
\tag{2}
\]

The input does not specify $X$ or an initial credit history. Identical $(q,w,f,s)$ can therefore pass or fail R1 under different initialization. A fixed finite DAG also permits only finitely many distinct topic purchases. “Arbitrarily long chains” below quantifies over increasingly long curricula; for a fixed DAG, use its actual finite events in (2).

## 2. Sharp constant-duration theorem

Assume every lesson takes real duration $d>0$, credits $L>0$ standard minutes, and has reward factor $m>0$. Define
\[
t_n=nd,\qquad a=\frac{smL}{P_1},\qquad A_i=aP_1q^i=aP_{i+1}.
\]
Thus $a$ is ordinary lesson credit divided by the next purchase price.

### 2.1 Positive ripening time

For $w>0$, put
\[
J=\lceil w/d\rceil,\qquad
H=\sum_{j=1}^{\infty}q^{-j}\min(jd/w,1).
\]
This has the finite expression
\[
\boxed{
H=\frac d w\sum_{j=1}^{J-1}j q^{-j}
+\frac{q^{1-J}}{q-1}.
}
\tag{3}
\]

**Theorem 1.** Some finite initial ripe seed funds every event of an arbitrarily long constant-duration chain if and only if
\[
\boxed{
a\ge a_{\mathrm{crit}}=\frac{q-f}{(q-1)H}.
}
\tag{4}
\]
When this holds, the exact minimum seed is
\[
\boxed{
\frac{X_{\min}}{P_1}=
\max_{0\le n\le J}
\left[
q^n+(1-f)G_n(q)
-aq^n\sum_{j=1}^{n-1}q^{-j}\min(jd/w,1)
\right],
}
\tag{5}
\]
where the term at $n=0$ is 1.

**Proof.** Reindexing the credits by their age gives
\[
R_n=aP_1q^n\sum_{j=1}^{n-1}q^{-j}\min(jd/w,1).
\]
Substituting in (1) gives the bracket in (5) as the required seed at event $n$. For $n\ge J$, the omitted terms of $H$ all have fraction 1. Hence this bracket equals
\[
\boxed{
q^n\left[\frac{q-f}{q-1}-aH\right]
+\frac{aq-1+f}{q-1}.
}
\tag{6}
\]
If the bracketed coefficient is positive, the required seed diverges. If it is nonpositive, the expression is nonincreasing from $J$ onward. Checking the finite startup prefixes suffices. ∎

At critical calibration,
\[
\boxed{
X_{\min}=P_1\frac{a_{\mathrm{crit}}q-1+f}{q-1}.
}
\tag{7}
\]
Equation (6) is constant from $J$ onward. Earlier events require no more: their missing tail in $H$ is at most the same tail with every fraction replaced by 1.

When $w=Jd$ is an integer number of lesson durations,
\[
H=\frac{q(1-q^{-J})}{J(q-1)^2},
\qquad
a_{\mathrm{crit}}=
\frac{J(q-f)(q-1)}{q(1-q^{-J})}.
\tag{8}
\]
In particular, $0<w\le d$ gives $H=1/(q-1)$ and $a_{\mathrm{crit}}=q-f$.

### 2.2 Startup and the reserve/income tradeoff

For every positive $w$, the first lesson delivers zero at its completion. Equation (1) therefore requires
\[
\boxed{X\ge(q+1-f)P_1.}
\tag{9}
\]
If $X=P_1$ with no previous pipeline, this requires $f\ge q$, impossible for $q>1$ and $f\le1$, regardless of $s$.

This is the valid minimal-startup impossibility. It does not prohibit continued chaining after adequate initialization.

The smallest possible ripe seed in (9) is attainable. Let $p=\min(d/w,1)>0$. Choose
\[
\boxed{
X=(q+1-f)P_1,\qquad
a\ge\frac{q-f}{p}.
}
\tag{10}
\]
The reserve covers the first event. At every later event, the immediately preceding lesson delivers at least $apP_i$ during the current lesson; the current refund adds $fP_i$, covering $qP_i=P_{i+1}$. Older credits are nonnegative.

For this smallest seed the income condition is necessary: after purchasing topic 2, the reserve is exhausted, and at the second eligibility event only lesson 1 can have delivered ordinary income. Allowing more seed lowers the income threshold from (10) to (4). The seed must be included in every effort calculation.

### 2.3 Immediate credit

At $w=0$, the current lesson credit is spendable at eligibility, and (1) becomes
\[
\frac X{P_1}\ge1+[q-f-aq]G_n(q).
\]
Consequently
\[
\boxed{a\ge1-\frac fq,\qquad X=P_1}
\tag{11}
\]
is the exact constant-duration condition for an arbitrarily long chain with finite seed; the smallest seed $P_1$ suffices.

There is a discontinuity at zero. For every $0<w\le d$, the income threshold with adjustable finite seed is $q-f$, a factor $q$ larger than the zero-window threshold. The current completion credit changes from fully available to unavailable at the exact eligibility instant.

### 2.4 Constant-price boundary

For $q=1$, finite seed permits arbitrarily long constant-duration chains exactly when $a\ge1-f$. At equality and $w>0$, put $z=w/d$ and $J=\lceil z\rceil$. Then
\[
X_{\min}=P_1\left[
1+(1-f)\left(J-\frac{J(J-1)}{2z}\right)
\right].
\tag{12}
\]
This follows by summing the still-unripe fraction of the preceding credits. For $a>1-f$, check the finite startup prefixes through $J$. At $w=0$, $X=P_1$ suffices. Constant prices do not satisfy a separate requirement that purchases raise prices.

## 3. Variable durations and the actual DAG

Suppose every funding lesson satisfies
\[
d_i\ge d_->0,\qquad L_i\ge L_->0,\qquad h_i\ge m>0.
\]
Then $A_i\ge smL_-q^i$ and $t_n-t_i\ge(n-i)d_-$. Since delivery is nondecreasing in elapsed time, delivered income dominates the constant calculation with
\[
d=d_-,\qquad a=\frac{smL_-}{P_1}.
\]
Equations (4)–(5) thus give a uniform sufficient guarantee. It is sharp for the class specified only by these bounds when all three lower bounds are jointly attainable throughout arbitrarily long chains.

A simpler calibration valid for every finite $w>0$ is
\[
\boxed{
s\ge\frac{P_1(q-f)}
{mL_-\min(d_-/w,1)},\qquad
X=(q+1-f)P_1.
}
\tag{13}
\]
Additional reviews add credits; pauses allow previous credits to mature. Under the stated reward lower bound they do not damage this R1 proof. The purchase counts and spending must still follow the specified accounting.

For a fixed DAG, use (2) over admissible lesson orders and event times for sharper bounds. The uniform result does not assert that its extremal trace is reachable in the actual game. A daily budget of at least 15 minutes does not remove the initialization and duration conditions or identify a unique worst budget.

The attachment also quotes a separate design statement that lessons do not earn this currency. If that statement means $A_i=0$ for every lesson, a lesson-only chain has no ordinary income. Even granting all initial unripe credit full maturity, its fixed finite initial total wealth $W$ must satisfy
\[
W\ge P_1\left[
\frac{q-f}{q-1}q^n-\frac{1-f}{q-1}
\right]
\]
at event $n$. This diverges for $q>1$ and $f\le1$. Thus no fixed finite initial wealth funds an arbitrarily long lesson-only chain in that alternative model, even at $w=0$. A calibration that pays lessons cannot be transferred to a rule that pays none. The two readings must be distinguished before selecting a game implementation.

## 4. The stronger total-wealth version of R2

The preliminary note replaces R2 by
\[
B+U<P_{\mathrm{next}}
\tag{14}
\]
immediately after each purchase, where $U$ is outstanding unripe credit. This is stronger than its final effort requirement.

For $f=0$ and $w>0$, it is incompatible with the lesson-only next-event guarantee: old total wealth is below the next price, and the new lesson delivers zero at that instant. No approximation is needed.

For $f>0$, the blanket impossibility is false. Take
\[
q=2,\qquad f=1,\qquad w=2d,\qquad
a=\frac43,\qquad X=\frac83P_1.
\tag{15}
\]
Here $H=3/4$, so (4) holds at equality. R1 holds indefinitely. Immediately after purchasing topic $i$, before its subsequent attempt refund,
\[
B+U=\frac53P_i<2P_i=P_{i+1}.
\]

For $P_1=1$:

| Topic just bought | Ripe cash | Unripe credit | Total | Next price |
|---|---:|---:|---:|---:|
| 1 | $5/3$ | $0$ | $5/3$ | $2$ |
| 2 | $2/3$ | $8/3$ | $10/3$ | $4$ |
| 3 | $0$ | $20/3$ | $20/3$ | $8$ |
| 4 | $0$ | $40/3$ | $40/3$ | $16$ |

For the critical calibration (7), direct total-credit accounting gives
\[
\frac{B+U}{P_i}=\frac{aq+f-q}{q-1}.
\]
Thus (14) holds at every such purchase precisely when
\[
a_{\mathrm{crit}}<q-\frac fq.
\tag{16}
\]

The tested instant is post-purchase and pre-attempt. Including the next refund in the same tested state changes the inequality. The preliminary proof also discards delivery from previous credits: a short epoch does not make that income negligible without bounds on both amounts and ages.

## 5. The logarithmic chain bound is false

Credits generated earlier in the chain deliver positive fractions during the same ripening window.

For an exact counterexample, take
\[
q=2,\quad f=1,\quad w=3d,\quad
a=\rho=\frac{12}{7}<q,\quad
X=\frac{24}{7}P_1.
\tag{17}
\]
Here $H=7/12$, and R1 holds indefinitely. During the first interval of length $3d$, three lessons complete and fund purchases 2, 3, and 4. In units of $P_1$:

- Cash after purchasing topic 1 is $17/7$.
- Refunds from the three lessons total $1+2+4=7$.
- Partial delivery from lessons 1 and 2 totals $32/7$.
- The sum is $14$, exactly the cost $2+4+8$.

The starting cash is below the draft's own proposed bound
$(\rho-1)qP_2/(q-1)=20P_1/7$. Nevertheless three purchases occur, while
$1+\log_2(12/7)<2$. The claimed bound is invalid.

With adequate calibration and initialization, there is no finite financial upper bound on total chain length. Real-time packing is separate: $k$ entire lessons performed in an interval of length $w$ require $kd_-\le w$, hence $k\le\lfloor w/d_-\rfloor$. Counting completion events with the first at the interval's left endpoint changes that convention by one.

When $a<a_{\mathrm{crit}}$, there is an eventual financial limit. Put
\[
\varepsilon=\frac{q-f}{q-1}-aH>0,\qquad
K=\frac{aq-1+f}{q-1}.
\]
For $n\ge J$, (6) gives the exact criterion
\[
\boxed{q^n\le\frac{X/P_1-K}{\varepsilon}.}
\tag{18}
\]
Earlier events must also pass (2). If the right side is nonpositive, no such later event is affordable. The bound depends on initial cash, income, refund, and timing, not just $\rho$.

## 6. Scheduling is different from denying credit

The answer to note 118 proposed scheduling the funding lesson after bounded review work. It did not assert that performed reviews beyond a threshold earn nothing.

These policies differ:

1. Schedule the funding lesson before allowing further reviews in the epoch, crediting every performed task.
2. Allow additional reviews but stop crediting them.
3. Allow and credit arbitrary additional reviews.

Only the second has the unpaid-review behavior attributed to the first. The first can restrict task choice, so unrestricted review choice would require a separate compatibility check.

Removing the upper study bound preserves a lower bound on total earned income. It does not preserve the immediate-credit R1 calibration under ripening: delivered income must satisfy (1).

At a fixed purchase count, $s>0$ and arbitrarily repeatable credit-earning study can accumulate enough mature money for any finite ready set. Purchase-triggered exponential repricing does not prevent accumulation while no purchase occurs. Removing a credit cap alone does not prove that such study is available: the review-availability rules also matter. An effort bound quantifies the work needed; it cannot establish that every arbitrary stockpile fails to buy all finitely many choices.

## 7. What D(k) means

### 7.1 New study versus historical excess

If $D(k)$ counts **new study after the readiness event**, and arbitrarily large pre-readiness review earnings are feasible, the strongest universal bound is
\[
\boxed{D(k)=0.}
\tag{19}
\]
Earn a sufficient finite review balance at the unchanged purchase count, let it mature, then finish the gate lesson. No extra study after readiness is necessary. This construction assumes $s>0$, a positive reward lower bound, and enough credit-earning reviews before finishing the gate. Excluding that history requires an additional rule. If review availability is unspecified, the stated pricing formulas cannot force a positive bound, because they permit this construction; the actual game's minimum remains conditional on its task availability.

If required lessons may be completed between the batch's purchases, the funding calibrations in (11) or (13) can finance successive purchases with zero review excess. R1 itself applies repeatedly only if each such lesson creates another guaranteed eligibility event; buying topics that were already ready does not ensure that. A bulk-purchase condition must exclude intervening funding work.

For a nontrivial effort statement, count **total historical credited minutes beyond the designated required lessons**, including pre-readiness reviews. This is an accounting baseline on the same history. Comparison with a different hypothetical no-review execution also needs its timing, order, and memory rules.

### 7.2 Exact batch liquidity

After $n$ purchases let $P=P_1q^n$ be the next price. Without intervening attempts or income, buying $k$ ready topics requires
\[
\boxed{C_k^{\mathrm{buy}}=PG_k(q).}
\tag{20}
\]

If each purchase can immediately collect its once-only refund before the next purchase, with no other income during the batch, the required cash is
\[
\boxed{
C_k^{\mathrm{refund}}
=P\bigl[q^{k-1}+(1-f)G_{k-1}(q)\bigr].
}
\tag{21}
\]
Before purchase $j+1$, preceding purchases have used net cash $(1-f)PG_j$, so starting cash must be at least $Pq^j+(1-f)PG_j$. These thresholds increase with $j$, proving (21). The final net expenditure alone understates the required liquidity.

Equation (21) applies only if that attempt/refund sequence is permitted without completing funding study. If the next attempt requires finishing the preceding lesson, use (20) for a batch without intervening study.

### 7.3 Lesson surplus can make historical excess zero

Take $w=f=0$, $P_1=s=m=M=1$, $q=2$, and initial cash 1. Purchase the first topic. Its required three-minute lesson earns 6 and opens two topics priced 2 and 4. Both are affordable from required lessons alone.

This is compatible with an R1 lower calibration when every funding lesson has at least one credited minute. Thus geometric prices and R1 do not themselves imply a strictly positive $D(2)$.

### 7.4 A general necessary effort bound

For a history $\mathcal H$ before its batch, let $X$ be initial cash, $F_{\mathcal H}$ refunds already received, $S_{\mathcal H}$ past spending, and $E_{\mathcal H}$ total credited minutes other than designated required lessons. Each required lesson $a$ has credited duration $L_a$ and was credited at purchase count $e_a\le n$.

An upper bound on available lesson-derived cash is
\[
\overline B_{\mathcal H}
=X+F_{\mathcal H}-S_{\mathcal H}
+sM\sum_aq^{e_a}L_a.
\]
This grants all past credits full maturity, so it is valid for every $w\ge0$. Retaining their actual delivery fractions can improve it.

Every extra minute earned at a count at most $n$ provides at most $sMq^n$. For either permitted batch cost $C_k$, when $s>0$,
\[
\boxed{
E_{\mathcal H}\ge
\frac{[C_k-\overline B_{\mathcal H}]_+}{sMq^n},
\qquad [x]_+=\max(x,0).
}
\tag{22}
\]
This follows from available cash being at most
$\overline B_{\mathcal H}+sMq^nE_{\mathcal H}$.

Taking the infimum over histories with a reachable $k$-topic frontier gives a universal bound. If there is no such frontier, that $k$ is outside the nonvacuous domain.

Equality requires joint attainability of the upper rewards, sufficient extra review work at count $n$, and suitable maturation. Indivisible reviews may require more minutes. Bounds $m,M$ and lesson durations alone do not establish those properties.

In particular, a reserve introduced to satisfy positive-window R1 belongs in $X$ here. It can reduce the extra-study requirement to zero. Proving R1 for that reserve does not separately prove a strictly positive batch-effort requirement.

### 7.5 Sharper immediate-credit formulas

Assume $w=0$ and seed $P_1$. In the prefix before the batch, assume each purchase is followed by its funding lesson before another purchase. The batch itself has no intervening funding lessons. Put $\gamma=M/m$, $L_-=\min L_i>0$, and use the smallest uniform R1 scale
\[
s=\frac{P_1(1-f/q)}{mL_-}.
\tag{23}
\]

For a prefix of $n$ funding lessons define
\[
\Delta_{\mathcal H}(q)
=\sum_{i=1}^nq^{i-n}
\left(L_i-\frac{L_-}{\gamma}\right).
\]
Using upper reward $M$ for the lesson credits bounds the cash derived from the seed, lessons, and refunds, excluding extra-study income, by
$P_{n+1}+sMq^n\Delta_{\mathcal H}(q)$. Equation (22) gives
\[
\boxed{
D_{\mathcal H}^{\mathrm{buy}}(k)\ge
\left[
\frac{q^2L_-}{\gamma(q-f)}G_{k-1}(q)
-\Delta_{\mathcal H}(q)
\right]_+,
}
\tag{24}
\]
and, when batch refunds are usable,
\[
\boxed{
D_{\mathcal H}^{\mathrm{refund}}(k)\ge
\left[
\frac{qL_-}{\gamma}G_{k-1}(q)
-\Delta_{\mathcal H}(q)
\right]_+.
}
\tag{25}
\]
The refund dependence cancels in (25) because (23) lowers the income scale accordingly.

These are exact in the relaxed model where upper lesson rewards and the maximum extra-study rate are jointly attainable and extra study is continuously divisible. Otherwise they are lower bounds. For a DAG-wide bound, maximize $\Delta_{\mathcal H}$ over its eligible funding prefixes.

When $L_i=L$, $m=M$, and $f=0$, required lessons leave exactly the next price at each event and $\Delta_{\mathcal H}=0$. The exact divisible-study expression is
\[
\boxed{D(k)=L(q+q^2+\cdots+q^{k-1}).}
\tag{26}
\]

## 8. No finite design maximizes every D(k)

Choose $w=f=0$, $X=P_1$, and $s=P_1/(mL_-)$. R1 is preserved as $q$ increases: the lesson earning exponent and next price grow together.

Let $L_{\mathrm{total}}$ be the total required lesson minutes in a fixed finite DAG. Dropping past net spending from the cash upper bound, since $f\le1$, weakens (22) to
\[
D(k)\ge
\left[
\frac{L_-}{\gamma}G_k(q)
-L_{\mathrm{total}}
-\frac{X}{sMq^n}
\right]_+.
\tag{27}
\]
For every reachable $k\ge2$, this lower bound diverges as $q\to\infty$. Equation (26) gives the same divergence in an exact homogeneous case.

For the optimization over achievable batches, assume sufficient extra study is available to fund each batch at every finite $q$. Then there is no finite unrestricted multiplier with the largest finite effort bound for every $k$. If a batch cannot be funded at all, its minimum effort is $+\infty$, which is infeasibility rather than a useful anti-stockpiling optimum. A finite optimizer needs an additional restriction or objective. This is a resolution of the optimization claim, not a recommendation to choose arbitrarily large prices.

## 9. Disposition of the questions

| Question | Resolution |
|---|---|
| Is $w=0$ necessary for arbitrarily long chains? | With $X=P_1$ and no pipeline, yes for $q>1$. With a specified reserve/pipeline, no: (4)–(5) and (13) construct positive-window guarantees. |
| Which four-parameter choices work? | Initialization is an additional necessary input. Theorems (2), (4)–(5), and (11) give exact trace and constant-duration criteria; Section 3 gives uniform duration bounds. |
| Is $k\le1+\log_q\rho$ tight? | It is false, as (17) shows. |
| Is there a universal financial chain limit depending only on $w$? | No. Calibrated positive-window systems permit arbitrary total length. Underfunded constant chains obey (18); real-time packing is separate. |
| Do exponential prices alone prevent all finite ready sets being affordable? | No. When unlimited historical credit-earning work is available at a positive rate, it can finance any finite batch. |
| What if $D(k)$ counts new study after readiness? | Its universal lower bound is zero when sufficiently large pre-readiness earnings are feasible; the formulas alone cannot exclude that case. |
| What if it counts historical excess? | Use (22), or (24)–(25) under their explicit assumptions. It can be zero because lessons produce surplus. |
| Which immediate-credit design maximizes every finite $D(k)$? | No finite maximizer exists with unrestricted $q$ when the batches remain achievable at each finite multiplier. |
| Did note 118 require performed reviews to earn zero past a cap? | No. It proposed a scheduling restriction; denying credit is different. |

Application to the actual game requires its initial ripe/unripe state, earning timestamps, real and credited lesson durations, refund timing, and permitted batch sequence. The attachment does not supply them sufficiently to select one numerical calibration. The conclusions above establish what each mathematical choice implies; they do not establish a forced contradiction between the user's goals before those choices are specified.

## 10. Verification and sources

The complete companion program 121-122-verification.py uses Python's standard library. Run:

```bash
python3 121-122-verification.py
```

Execution on 2026-12-01 exited with code 0 and reported all checks passed. For this note it checked:

- 5,040 purchase states at the critical income/seed calibration and 3,600 at the smallest-seed calibration;
- 144 subcritical-income failures and 15 constant-price boundary cases;
- 2,187 variable-duration eligibility events;
- 101 purchase states of the strong-R2 counterexample and the three-purchase window counterexample;
- 108 batch-liquidity cases and 432 historical-effort formula cases.

These checks use exact rational arithmetic and direct cash ledgers. The program also checks immediate-credit boundaries. Finite computations support the calculations; the general claims are proved above.

Sources are the supplied preliminary note 121, the revised answer to note 118 in this conversation, and the equations explicitly stated here. No unprovided implementation or design passage is asserted to have been inspected.

