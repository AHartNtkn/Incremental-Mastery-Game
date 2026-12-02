# Consolidated resolution of notes 123 and 124

**Status: resolved as mathematical questions, with the quantifiers and calibration choices stated explicitly.**

The two questions do not select a unique numerical multiplier or a nondegenerate minimax price rule. There are also substantive errors in both proposed derivations. The conclusions below do not require the older notes.

## Results

| Question | Resolution |
|---|---|
| 123.1: Do the goals select a finite topic multiplier? | No unique multiplier follows from the qualitative goals. Moreover, the supplied chain theorem does not establish G1 for arbitrary permitted batches. Under the minimum calibration, a four-topic fork gives an all-pass failure of global G1; an explicit necessary upper bound follows in one parameter range. |
| 123.2: Is the infinite-multiplier token limit consistent with every goal? | The asserted one-token-per-lesson limit is false for the positive-ripening calibration. At fresh chain-readiness events, free retries cause zero monetary shortages. Under an explicit batch policy, shortage probability instead tends to one while mean shortage duration tends to zero. |
| 123.3: Which measurements decide the multiplier? | A specified two-topic liquidity ratio directly determines it. Quantitative waiting and pace constraints give additional inequalities. The event being counted, transaction protocol, policy, tolerance, and selection objective must be specified. |
| 124.1: What rule minimizes worst waiting and completion losses? | Every rule has infinite worst completion loss under unrestricted purchase policies. With positive history-based prices and arbitrarily small permitted memory income, unfinished affordability stalls are also unbounded in a non-prefunded economy. Thus the requested minimax criterion cannot select a useful rule. |
| 124.2: Does transaction indexing with a level correction solve it? | No. The proposed transaction price need not equal Rule S's transaction price, and its level correction cancels at the chosen reference transaction. Repairing that mismatch still leaves an obstruction to strict inflation with exact reference-price preservation. |
| 124.3: How do completion tails compare? | There is no unique minimax-selected rule to compare. An explicit alternative below preserves the finite reference outcomes and charges no more than Rule S at every purchase. It cannot worsen optimal completion, or completion under an eager fixed purchase order. Arbitrary price-responsive policies have no such general ordering. |

A constructive result accompanies the negative minimax result: **strict geometric purchase inflation, Rule S's level ordering, learning neutrality, and the reference's finite outcome guarantees can coexist.** Exact preservation of every reference price is unnecessary.

Sources are the supplied [note 123](sandbox:/workspace/scratch/57a5213853e9/upload/123-topic-price-multiplier-ask.md) and [note 124](sandbox:/workspace/scratch/57a5213853e9/upload/124-coin-prices-by-purchases-ask.md). All further claims are derived below. The final appendix gives the complete executable verification program.

# Part I. Topic prices: note 123

## 1. Fix the calibration before varying q

Write
\[
p=\min(d_-/w,1),\qquad \gamma=M/m,
\]
with \(m>0\), \(L_->0\), and \(d_->0\). The minimum scale and the stated initial reserve are
\[
s_{\min}(q)=\frac{P_1(q-f)}{mL_-p},
\qquad
X(q)=(q+1-f)P_1.
\tag{I.1}
\]

The attachment permits any larger \(s\). A comparison between multipliers is not a comparison between fully specified economies until a choice of \(s(q)\) is made. Unless stated otherwise, this part uses equality in (I.1). This is a declared calibration choice, not a consequence of an inequality \(s\ge s_{\min}\).

After \(n\) purchases, let \(P=P_1q^n\) be the next price. At reward factor \(h\), one credited minute has eventual value \(s(q)q^nh\), so
\[
\boxed{
\frac{P}{s(q)q^nh}
=\frac{mL_-p}{h(q-f)}.
}
\tag{I.2}
\]

The purchase-count exponent \(n\) cancels. **The parameter \(q\) does not cancel**, because the prescribed income calibration itself depends on \(q\).

The next price's fully matured study equivalent tends to zero as \(q\) grows. The second sequential price, earned for at the unchanged purchase count, has equivalent
\[
\frac{qP}{s(q)q^nh}
=\frac{mL_-p}{h}\frac q{q-f}
\longrightarrow\frac{mL_-p}{h}.
\tag{I.3}
\]

These are nominal earned-credit equivalents. They are not elapsed waiting times: delivery depends on task completion times and credit ages.

## 2. Exact meanings of G2

Define
\[
G_k(q)=1+q+\cdots+q^{k-1}.
\]

### 2.1 Purchase-only batches

Without intervening attempts, refunds, or income, buying \(k\) ready topics requires cash
\[
C_k^{\rm buy}=PG_k(q).
\tag{I.4}
\]

A pile of **exactly \(kP\)** cannot buy all \(k\ge2\) topics for every \(q>1\), because \(G_k(q)>k\). This establishes the attachment's narrow exact-pile statement.

It does not establish that every pile large enough to cover the old displayed prices becomes insufficient. A pile exceeding \(PG_k(q)\) still buys everything.

### 2.2 Refunds usable during a batch

If the player may collect each once-only attempt refund before the next purchase, without completing funding study, the exact starting liquidity is
\[
\begin{aligned}
C_k^{\rm refund}
&=P\left[q^{k-1}+(1-f)G_{k-1}(q)\right]\\
&=\boxed{P\left[1+(q-f)G_{k-1}(q)\right]}.
\end{aligned}
\tag{I.5}
\]

Before purchase \(j+1\), earlier purchases have used net cash \((1-f)PG_j\). The required starting amounts \(Pq^j+(1-f)PG_j\) increase with \(j\), so the last one gives (I.5).

The exact-\(kP\) version of G2 is now
\[
1+(q-f)G_{k-1}(q)>k.
\tag{I.6}
\]

If two-topic batches are included, this holds for every \(k\ge2\) **if and only if**
\[
\boxed{q>1+f.}
\tag{I.7}
\]
Necessity follows at \(k=2\). For sufficiency, \(q-f>1\) and \(G_{k-1}\ge k-1\).

Thus “every \(q>1\) meets G2” depends on the purchase/refund protocol. If attempts cannot be interleaved with batch purchases, use (I.4).

### 2.3 Arbitrarily large historical stockpiles

A stronger requirement that *every* historical stockpile fail to buy a finite ready set is incompatible with arbitrarily much available, positively rewarded review work at an unchanged purchase count. Earn enough, let the credits mature, and the finite cost (I.4) or (I.5) is covered.

Absence of a credit cap does not itself prove that unlimited review work is available. If the scheduler limits available work, its limits enter this statement. Exponential purchase prices alone do not limit earnings during a period with no purchase.

Consequently the narrow exact-pile G2 and the universal-stockpile G2 have different answers. Taking \(q\) large does not turn the former into the latter.

## 3. The old immediate-credit effort formula does not transfer

The benchmark \(D(k)=L(q+\cdots+q^{k-1})\) uses zero ripening and a different income calibration. Its growth cannot be asserted along (I.1).

Even before deducting seed money and required-lesson earnings, the gross purchase-only batch equivalent at reward \(M\) is
\[
W_k(q)=\frac{L_-p}{\gamma}\frac{G_k(q)}{q-f}.
\tag{I.8}
\]
For \(k=2\), this tends to \(L_-p/\gamma\), not infinity. In fact \((1+q)/(q-f)\) decreases with \(q\).

There is a stronger, exact counterexample. Let a required root lesson have credited length \(L=L_-\), take real time \(d=d_-\), and open \(k\) independent topics. Set \(h=m=M\). After that lesson passes:

- ripe cash is \(qP_1\);
- its ordinary credit is \(P_1q(q-f)/p\).

Let that credit mature before purchasing the batch. No extra credited study is needed for maturation. The cash and the extra-study earning rate at this purchase count are
\[
B=qP_1\left[1+\frac{q-f}{p}\right],
\qquad
R=\frac{P_1q(q-f)}{Lp}.
\]

In the relaxation with continuously divisible extra review work, the exact additional work is
\[
\boxed{
E_{\rm buy}(k)
=
\left[
L\left(\frac{pq}{q-f}G_{k-1}(q)-1\right)
\right]_+.
}
\tag{I.9}
\]
This is simply \([C_k^{\rm buy}-B]_+/R\).

With usable within-batch refunds, it is
\[
\boxed{
E_{\rm refund}(k)
=
\left[L\left(pG_{k-1}(q)-1\right)\right]_+.
}
\tag{I.10}
\]

For two purchases,
\[
E_{\rm buy}(2)
=\left[L\left(\frac{pq}{q-f}-1\right)\right]_+
\longrightarrow0,
\qquad
E_{\rm refund}(2)=0.
\]

In particular, \(f=0\) gives \(E_{\rm buy}(2)=0\) for every \(q>1\) and every \(p\le1\). The zero-work cases require no divisible-review assumption. They use only the required lesson and maturation.

This disproves the claimed general divergence of \(D(2)\) under the new positive-window calibration. It does not contradict the correctly scoped zero-window benchmark.

## 4. Chain G1 and unrestricted-batch G1 are different guarantees

### 4.1 What the supplied theorem establishes

The supplied theorem protects a sequence in which each purchase is followed by its funding lesson, with no other purchase intervening. Longer gaps and extra credited work can help that sequence.

It does not establish G1 after an arbitrary permitted sequence of purchases from a branching DAG.

### 4.2 A four-topic counterexample

Let the root open \(A\) and \(B\), and let passing \(A\) open \(C\). Use equal credited lengths \(L=L_-\), real duration \(d=d_-\), reward \(m\), and \(f=0\). Use (I.1).

After the root passes, the player has ripe cash \(qP_1\) and fresh credit \(q^2P_1/p\). Wait \(pw\). Exactly \(q^2P_1\) matures. Buy \(A\) and \(B\) for
\[
qP_1+q^2P_1,
\]
leaving zero ripe cash.

Now complete \(A\). During that lesson the old root credit delivers at most \(q^2P_1\). The newly completed lesson's ordinary credit delivers zero at the completion instant. But \(C\) is now ready and costs
\[
P_4=q^3P_1>q^2P_1.
\]

**G1 fails for every \(q>1\), although every task passes.** The history has no purchase during an ongoing lesson attempt. The fork can be part of a larger course.

This is a counterexample to the asserted implication from the chain theorem to global G1. It is not a claim that every actual course has these exact lesson lengths and this fork.

### 4.3 A necessary upper bound under the minimum calibration

The same calculation gives a course-dependent diagnostic rather than only an example.

Write \(a=smL/P_1\). After the root passes, its ordinary credit is \(aqP_1\). If \(a\ge q\), wait \(wq/a\), then buy \(A,B\), again leaving zero cash. At \(A\)'s completion, cash is
\[
qP_1\left[f+\min(ap,a-q)\right].
\]

Therefore this legal history violates G1 exactly when
\[
\boxed{
a\ge q,\qquad f+\min(ap,a-q)<q^2.
}
\tag{I.11}
\]

For the minimum calibration \(a=(q-f)/p\), the history exists when \(p\le1-f/q\), and its final cash is at most \(q^2P_1<q^3P_1\).

For \(p<1\), global G1 on this fork thus requires
\[
\boxed{q<\frac f{1-p}}
\tag{I.12}
\]
as a **necessary**, not sufficient, condition. If \(f\le1-p\), no \(q>1\) passes this test. For \(f=0\), the counterexample also covers \(p=1\).

This answers one reading of “can a goal bound \(q\) above?”: yes, a universal-over-purchase-histories G1 can impose an upper bound under the specified minimum calibration. It can instead make the feasible set empty.

The bound is not a universal formula selecting the game's multiplier. It depends on the fork, the relevant durations, the transaction protocol, and choosing \(s=s_{\min}\). With an arbitrary larger \(s\), the relevant test is (I.11). Increasing \(s\) changes both liquidity and the anti-stockpiling behavior.

A valid implementation must either prove global G1 for its allowed purchase histories or state a purchase/reserve policy under which the chain theorem applies. The proof cannot silently impose that policy.

## 5. Failures and the rate of monetary waiting

### 5.1 Free retries do not break the calibrated chain theorem

Assume the one-purchase/one-funding-lesson sequence, no other spending, and the stated reward floor \(m\) after failures.

A failed attempt creates no new readiness event, requires no second purchase, gives no second refund, removes no previously earned credit, and adds elapsed time. Each eventual successful lesson still earns its normal credit.

Index the successful completions. Their gaps are at least \(d_-\), and their credits are at least \(sq^imL_-\). In the exact cash ledger,
\[
B_n=X-(1-f)P_1G_n(q)
+\sum_{i=1}^{n}A_iF_w(t_n-t_i),
\]
where \(F_w(x)=\min(\max(x,0)/w,1)\). Longer gaps only increase the delivered terms. The chain lower bound therefore remains valid after any finite sequence of free failed attempts.

Hence
\[
\boxed{
\Pr(\text{money shortage at a fresh chain-readiness event})=0
}
\tag{I.13}
\]
for every \(q>1\) and \(\pi<1\), provided attempts continue. Failures still cost unsuccessful study, learning delay, and any retry cooldown.

If \(\pi\) is the independent failure probability **per attempt**, the number \(K_i\) of failures before success satisfies
\[
\Pr(K_i=k)=(1-\pi)\pi^k,\qquad
\mathbb E K_i=\frac{\pi}{1-\pi}.
\]
For \(N\) topics, expected failed attempts and failed-attempt study are
\[
\frac{N\pi}{1-\pi},
\qquad
\frac{\pi}{1-\pi}\sum_iL_i,
\tag{I.14}
\]
if each retry consumes \(L_i\) minutes. These are not monetary-wait rates. If \(\pi\) describes only first attempts, it does not specify later retry counts.

### 5.2 An explicit policy gives a different, exact answer

Use the \(f=0\) fork in Section 4, take \(d=pw\le w\), and buy \(A,B\) after the root credit has aged \(d\). Suppose \(A\)'s attempts each take \(d\), a failure adds cooldown \(c\ge0\), and no other credited tasks occur in this local episode.

Define
\[
T=\frac1p-1,\qquad
\alpha=1+\frac cd,\qquad
K\sim\Pr(K=k)=(1-\pi)\pi^k.
\]

At the successful completion of \(A\), old-root credit has delivered cash
\[
B_K=q^2P_1v_K,\qquad
v_K=\min(1+\alpha K,T).
\]
The new credit has delivered nothing, and \(C\) costs \(q^3P_1\). Thus
\[
\boxed{
\Pr(\text{shortage at }C)=
\begin{cases}
1,&q>T,\\
1-\pi^{\lceil(q-1)/\alpha\rceil},&q\le T.
\end{cases}
}
\tag{I.15}
\]

The equality case \(q=T\) belongs to the second branch: exact coverage is affordable. At \(\pi=1\), \(A\) never succeeds, so this readiness event does not occur.

This is a probability per specified eligibility event. It is not a rate per day, attempt, or whole course. Session breaks or additional reviews change the timing and therefore change the formula.

The new \(A\) credit is \(q^4P_1/p\). Accounting for it and any remaining root credit, the exact subsequent wait without reviews is
\[
\boxed{
\tau_K
=wp\max\left\{
0,\frac{q-v_K}{q^2+1},\frac{q-T}{q^2}
\right\}
\le\frac{wp}{q}.
}
\tag{I.16}
\]

To verify the formula, put \(z=\tau/(wp)\). The required liquidity inequality is
\[
q^2z+\min(z,T-v_K)\ge q-v_K.
\]
It is equivalent to the two linear lower bounds and nonnegativity in (I.16). The solution occurs before the new credit fully matures.

Let
\[
k_{\rm sat}=\max\left(0,\left\lceil\frac{T-1}{\alpha}\right\rceil\right),
\qquad
\tau_{\rm tail}=wp\frac{[q-T]_+}{q^2}.
\]
The exact mean is the finite expression
\[
\boxed{
\mathbb E\tau
=(1-\pi)\sum_{K=0}^{k_{\rm sat}-1}\pi^K\tau_K
+\pi^{k_{\rm sat}}\tau_{\rm tail}.
}
\tag{I.17}
\]

For fixed \(p>0,\alpha,\pi<1\),
\[
\Pr(\text{shortage at }C)\longrightarrow1,
\qquad
\mathbb E\tau\sim\frac{wp}{q}\longrightarrow0.
\tag{I.18}
\]

Thus shortage incidence and shortage duration give different large-\(q\) judgments. The duration need not decrease at every intermediate \(q\): with \(p=1/5\), \(K=0\), and \(1<q\le4\),
\[
\tau_0=\frac{wp(q-1)}{q^2+1},
\]
which first increases and then decreases.

Equations (I.13) and (I.15) exhibit why \(\pi\) alone cannot determine G7. Purchase policy, the tested event, and the arriving-credit process matter even when every other parameter agrees.

### 5.3 The exact waiting equation for a specified review-only recovery

At a money-short state, let \(B<P\) be ripe cash, let old credits have amounts \(A_j\) and ages \(a_j\), and let future reviews complete at times \(u_\ell\), earning \(C_\ell=sq^nh_\ell r_\ell\). Assume these reviews and old-credit maturation are all future receipts, with no other payments or refunds during recovery. The wait is
\[
\inf\left\{t\ge0:
B+\sum_j A_j\bigl[F_w(a_j+t)-F_w(a_j)\bigr]
+\sum_{u_\ell\le t}C_\ell F_w(t-u_\ell)\ge P
\right\}.
\tag{I.19}
\]

This equation identifies exactly what a stochastic waiting calculation needs. Lesson-failure probability does not specify the initial ledger or future review process.

## 6. The remaining goals and the proposed token limit

### G3: freedom to take lessons

A money restriction is explicitly allowed by G3. Any finite \(q>1\) is compatible with that clause as a pricing parameter. A new scheduling restriction intended to repair global G1 must be checked against the promised action freedom; it is not already part of the model.

### G4: opportunity cost

A purchase multiplies the income rate on **future credited study** by \(q\), holding \(h\) fixed. It does not multiply already issued credits.

Delaying a purchase while doing \(E\) credited minutes loses
\[
(q-1)sq^nhE
\]
of nominal credit relative to purchasing first. For pure calendar idling with \(E=0\), that difference is zero. Existing credits mature on the same schedule.

Consequently a claim about costly idling must specify foregone active-study income, delayed learning, or another time-valued quantity. It cannot be inferred from the income multiplier alone.

### G5 and G6: visibility and performance

With \(h\) unchanged at purchase, a visible relative rate jump of at least \(v>0\) means \(q\ge1+v\). The model's reward ratio \(M/m\) and the loss of failed-attempt credit are concrete performance effects. A required minimum size or display visibility for those effects is an additional numerical criterion.

These goals do not by themselves select a unique \(q\). Nor does a monetary chain guarantee remove the learning-time cost of failures.

### G8: pace dependence remains under ripening

For equal lessons, constant reward \(m\), and constant real completion gap \(d\), define
\[
H(q,d,w)=\sum_{j\ge1}q^{-j}\min(jd/w,1).
\]
The long-chain ripe balance at a successful completion, before the next purchase, divided by that next price is
\[
b_\infty(q,d)=\frac{q-f}{p}H(q,d,w)-\frac{1-f}{q-1}.
\]
For fixed \(d,w,p\),
\[
\boxed{
\lim_{q\to\infty}b_\infty(q,d)=\frac{\min(d/w,1)}p.
}
\tag{I.20}
\]

Only the \(j=1\) term contributes to this limit; the higher-age terms are lower powers of \(q\). Different real completion gaps retain different normalized cash balances. For example, gaps \(d_-\) and \(4d_-\), both below \(w\), give limiting ratios one and four.

A daily study budget does not by itself specify every completion gap. Cancellation in nominal study minutes therefore does not prove a calendar-time pace guarantee.

### The token limit

For a lesson completed after \(n\) purchases,
\[
\boxed{
\frac{sq^nhL}{P_{n+2}}
=\frac{q-f}{q}\frac{hL}{mL_-p}
\longrightarrow\frac{hL}{mL_-p}.
}
\tag{I.21}
\]
If fraction \(\chi\) has matured, multiply the expression by \(\chi\).

Lesson length, performance, and credit age remain in the limiting affordability condition. Sections 3–4 give histories in which one matured required lesson and the prescribed reserve fund two subsequent purchases. For \(p<1\), that lesson's credit alone can eventually exceed both prices as \(q\) grows.

There is therefore no established equivalence with one binary funding token per lesson. Also, a positive wait tending to zero is not affordability at the exact eligibility instant. Substituting an immediate token changes that event ordering.

## 7. Measurements that actually determine q

There is no uniquely least measurement set before the meanings of the goals are fixed. One exact scalar target can select a multiplier; several acceptance inequalities can leave an interval or an empty set.

The following are complete examples.

| Operational requirement | Multiplier or constraint |
|---|---|
| Two purchase-only topics must require exactly \(A\) times the first price | \(q=A-1\). For the exact-two-price G2, choose \(A>2\). |
| Two topics with usable within-batch refunds must require exactly \(A\) times the first price | \(q=A-1+f\). The same strict G2 again requires \(A>2\). |
| A purchase must increase the future study rate by at least fraction \(v\), with \(h\) unchanged | \(q\ge1+v\). |
| Delaying a purchase must forfeit at least fraction \(\eta\in(0,1)\) of the higher active-study rate | \(q\ge1/(1-\eta)\). |
| At a specified common time, two specified traces differ by \(\Delta n>0\) purchases and their income-rate ratio must be at most \(R\) | \(q\le(Rh_S/h_F)^{1/\Delta n}\). |
| The same pace comparison must hold for every \(h_F,h_S\in[m,M]\) | \(q\le(R/\gamma)^{1/\Delta n}\). |
| Every fresh chain-readiness event must have monetary-shortage probability at most \(\varepsilon\) | Already satisfied with probability zero under the calibrated sequential policy. |
| The explicit fork event must have shortage probability at most \(\varepsilon\) | Apply (I.15). For \(\varepsilon<1\), \(0<\pi<1\), this requires \(q\le T\) and \(\lceil(q-1)/\alpha\rceil\le\log(1-\varepsilon)/\log\pi\). |
| The explicit fork's mean money wait must be at most \(D>0\) days | Use the finite exact expression (I.17); the sufficient condition \(q\ge wp/D\) follows from (I.16). |

The pace bounds treat the two traces as specified. If their purchase counts change when \(q\) changes, recompute those traces; do not freeze an endogenous \(\Delta n\).

For a global G7 statistic, the additional essentials are the purchasing/retry policy, the event and denominator defining “rare,” the state distribution at those events, and the review/reward timing process. These are not determined by \(\pi\) alone.

Finally, a feasible interval does not select one point. “Choose the smallest admissible multiplier” is an additional objective; strict constraints can have an infimum with no smallest admissible value. An exact liquidity target avoids that ambiguity.

**Answer to note 123:** there is no multiplier determined solely by the listed course quantities and qualitative goals. The asserted route to \(q=\infty\) is invalid. Under a global reading of G1, the minimum calibration can already fail for every multiplier on an admissible fork. Under the sequential reading, monetary chain waits are zero even with retries, while the remaining tradeoffs require the explicit measurements above.

# Part II. Coin prices: note 124

## 8. The stated minimax objective is degenerate

Let \(J=N(\ell_{\max}-1)=11N\) be the total number of paid upgrades. A finite completion time means all \(J\) purchases have actually occurred.

### 8.1 Infinite worst completion loss is unavoidable

The class permits **any purchase policy**. It therefore includes a player who stops buying while an upgrade remains. For that player,
\[
L_2=+\infty.
\]

For every price rule \(\mathcal P\),
\[
\boxed{\sup_{\text{allowed players}}L_2(\mathcal P)=+\infty.}
\tag{II.1}
\]

This holds even if purchases are free. It is not repaired by better calibration or more income.

Excluding permanent refusal is insufficient. If a player may postpone purchases for an arbitrary finite time \(H\) before eventually buying, then the supremum of \(L_2\) remains infinite as \(H\) grows. A finite uniform guarantee requires a bound on voluntary purchase delay or a specified purchasing-progress rule.

Thus the proposed worst-case objective cannot select a useful price rule. A lexicographic ordering, a coordinatewise ordering, or a weighted objective with a positive weight on \(L_2\) does not remove this obstruction.

### 8.2 The domain of L1 must exclude empty choice sets

If a return after completion counts, no open unpurchased item exists, so “no open coin item is affordable” is true forever. The same wording can count a gate-only wait even when coins are abundant.

To measure monetary waiting, use returns at which the game is unfinished and the set of open unpurchased items is nonempty. The rest of this section uses that restriction. Under a literal continued-return reading including terminal states, worst \(L_1\) is already infinite.

### 8.3 Affordability stalls remain unbounded without a lower earning guarantee

The range \(m_i(t)\in(0,1]\) supplies no uniform positive lower bound. For example, it permits all relevant memory factors to be the constant \(\varepsilon>0\). Then
\[
Y(t)\le
\varepsilon\,F_{\max}Nu k^{11}.
\tag{II.2}
\]

At a fully unlocked unfinished state with all buildings already open, let the cheapest positive open quote be \(p_*\), and let cash be \(C<p_*\). For prices that are functions of purchase history and fixed reference data, no purchase means no change to those quotes. Using this checkpoint also excludes a newly opened cheaper item during the tested window.

Fix any number \(R\) of daily returns. If the model permits the future low-income path above, choose
\[
0<\varepsilon<
\frac{p_*-C}{R\,F_{\max}Nu k^{11}}.
\tag{II.3}
\]
No item becomes affordable during those \(R\) returns, even under an eager policy. Since \(R\) was arbitrary,
\[
\boxed{\sup L_1=+\infty}
\tag{II.4}
\]
over such admissible unfinished states and income paths.

This is a supremum argument using constant positive income. It does not require zero income or permanent memory loss.

For zero initial coins, the same proof can be applied from the initial history through any prescribed finite post-content window, choosing \(\varepsilon\) small enough to cover the entire elapsed interval. If strictly positive clock-dependent prices were additionally allowed, take the minimum of their finitely many quotes over the tested return window.

For nonzero initial coins, the premise is an unfinished affordability gap. A game that initially funds every possible remaining purchase can avoid this particular obstruction, but it cannot also impose an ability-based leave-one-out exclusion once all upgrades are unlocked. More explicitly:

1. Under the ability reading of (b), the initial cash alone cannot fund a complete order at the fully unlocked checkpoint; otherwise the omitted-puzzle player could execute that order immediately.
2. In the hypothetical zero-earned-income ledger, spend initial cash on affordable upgrades until none is affordable. Finitely many purchases occur, and an unfinished state with a strictly positive gap remains.
3. For any finite \(R\), replace zero income by sufficiently small positive memory factors throughout the finite prefix and the next \(R\) days. The same purchase prefix remains feasible, and the accumulated extra income stays below that gap.
4. This gives \(R\) monetary-short returns in an allowed positive-income realization.

The ability-based version therefore does not need a zero initial grant.

If a particular memory law forces a positive cumulative-income lower bound for every passing player, it excludes these examples. Passing tasks and daily study budgets do not supply that theorem by themselves. The only mathematical restriction on \(m_i(t)\) in this ask is its range.

### 8.4 Least worst-case losses and attainment

Under the literal terminal-state loss definition, the worst-loss pair is
\[
(+\infty,+\infty)
\]
for every feasible rule.

Under the monetary-wait restriction and the non-prefunded low-income class above, the same pair remains the least worst-case pair. Every rule satisfying the reference constraints ties at that value. Section 10 supplies a constructive feasible family under a precise finite interpretation of those constraints.

If one adds a memory service guarantee that changes the first coordinate, (II.1) still makes the completion coordinate infinite. The optimization then remains unsuitable for selecting the desired completion behavior.

This is an obstruction in the quantified player class, not a conflict between purchase-dependent prices and the designer's reference goals.

## 9. The transaction-indexed proposal is not the asserted reference-preserving rule

Let reference transaction \(j\) occur at \(t_j\) and target level \(\ell_j\). Write
\[
b_\ell=\delta_-Y_{\rm ref}(t_\ell^{\rm first}).
\]
Rule S charges transaction \(j\) exactly \(b_{\ell_j}\).

Use a consistent income/quote convention throughout, such as income immediately before each purchase. The local numerical examples below use that convention. Switching conventions does not establish equality between income at a level's first purchase and income at all later purchases of that level.

### 9.1 Transaction-time income is not a level's Rule S price

The proposal instead uses
\[
A_j=\delta_-Y_{\rm ref}(t_j),
\qquad
p_j(\ell)=A_j\frac{c(\ell)}{c(\ell_j)}.
\]

At the intended reference purchase,
\[
\boxed{p_j(\ell_j)=A_j,}
\tag{II.5}
\]
independently of \(c\). It equals Rule S only if
\[
Y_{\rm ref}(t_j)=Y_{\rm ref}(t_{\ell_j}^{\rm first}).
\tag{II.6}
\]

Later purchases of the same level need not have the same reference income. No choice of \(c\) repairs that mismatch.

For a simple local prefix, normalize \(F_{\max}u=1\), hold memory at one, and open two buildings at day zero. Their total income is 2. The first level-two purchase at day 1 costs \(b_2=2\). Its income becomes \(1+k\). At day 2, the other building's level-two upgrade still costs 2 under Rule S, whereas the proposed transaction price is \(1+k\).

There can also be an immediate failure of the purchase schedule. Begin with one building and zero coins. At day 1, one coin buys its first upgrade, so \(b_2=1\). Open two additional buildings immediately afterward. At day 2, income and cash are \(k+2\). Rule S can buy both new level-two upgrades for one coin each. The proposed rule charges \(k+2\) for the first, leaving nothing for the second. The level correction is one at both intended purchases.

These are local algebraic counterexamples, not fabricated calibrations of all the actual course's reference requirements.

For the proposed rule, a necessary condition for reference replay is
\[
\boxed{
\sum_{i=1}^{j}A_i
\le C_0+E_{\rm ref}(t_j)
\quad\text{at every intended purchase prefix }j.
}
\tag{II.7}
\]
If it fails, \(c\) cannot help.

### 9.2 Town income does not grow by k per purchase

Holding memory and puzzle bonuses fixed, upgrading building \(j\) gives
\[
\boxed{
\frac{Y'}Y
=1+(k-1)\frac{x_j}{\sum_i x_i}.
}
\tag{II.8}
\]

For \(n\) equal buildings, the multiplier is \(1+(k-1)/n\). At \(n=300\) and \(k=1.009\), it is \(1.00003\), not \(1.009\).

Upgrading all \(n\) buildings from level 1 to level 12 multiplies total production by \(k^{11}\) after \(11n\) purchases, not by \(k^{11n}\). Between purchase times, openings and memory changes also affect reference income.

The puzzle factor also corrects the supplied investment-threshold formula. If a purchase increases the bought-production index by \(d\), then, with memory and \(F\) fixed,
\[
\Delta Y=F m_jd.
\]
When \(Y\) denotes the stated total town income, the zero-balance fixed-target wait decreases precisely when
\[
\beta<
\frac{\log(1+F m_jd/Y)}{\log(1+d/I)}.
\]
The version without \(F\) is correct if its denominator is the pre-puzzle income \(Y/F\), or if \(F=1\). This is still a price/income comparison; it does not include the coins spent on the investment.

The proposal therefore does not obtain geometric town-wide purchase inflation merely by sampling \(Y_{\rm ref}\). Its multiplier on an unchanged target is
\[
\frac{A_{j+1}/c(\ell_{j+1})}
     {A_j/c(\ell_j)},
\tag{II.9}
\]
which must itself be checked.

### 9.3 Correcting the base still obstructs exact quote preservation

Replace the erroneous \(A_j\) by the actual Rule S transaction price:
\[
p_j(\ell)=b_{\ell_j}\frac{c(\ell)}{c(\ell_j)}
=G_jc(\ell),
\qquad
G_j=\frac{b_{\ell_j}}{c(\ell_j)}.
\]

Strict uniform inflation requires \(G_{j+1}>G_j\) after every purchase. Repeated target levels give repeated values of \(G_j\), so this requirement cannot hold throughout the reference's repeated purchases of each level.

There is a related obstruction even beyond fixed per-level normalizers. Suppose the reference buys two already-open targets \(A,B\), consecutively in one return, for the same Rule S price \(b\). If buying \(A\) strictly raises \(B\)'s quote by a factor \(g>1\), and \(B\) must afterward cost \(b\), then \(B\) previously cost \(b/g<b\). A cheapest-first policy would not have selected \(A\) at price \(b\).

These arguments rule out the asserted simultaneous preservation of exact prices and the endogenous reference order in the indicated situations. They do not rule out preserving completion dates and leave-one-out exclusions while changing paid prices.

## 10. A constructive rule preserving finite reference outcomes

The following result separates the genuine minimax obstruction from the candidate's defects.

Assume Rule S's level prices have the ordering required for Q, as stipulated in the ask. Let \(U\) be the number of paid upgrades already purchased, and quote
\[
\boxed{
p(U,\ell)=\theta\,g^U b_\ell,
\qquad 0<\theta<1,\quad g>1.
}
\tag{II.10}
\]
Pay the quote using the current \(U\), then increment \(U\).

This is a different rule from the proposed transaction-income normalization.

- **P:** every unchanged target's price is multiplied by exactly \(g\) after a purchase.
- **Q's level ordering:** price ratios across target levels equal the Rule S ratios \(b_{\ell'}/b_\ell\).
- **D:** lessons, reviews, and free openings do not change \(U\), so they do not change existing prices.

The stronger reading “every player can immediately buy several upgrades of a new building” cannot follow from level ordering alone: a player may have no coins. For \(j\) immediate upgrades of a new building, with the relevant gates open, the exact required balance under (II.10) is
\[
\theta g^U\sum_{\ell=2}^{j+1}g^{\ell-2}b_\ell.
\tag{II.11}
\]
The construction below makes each of these prices no greater than Rule S's price, so it preserves that affordability property from a common state whenever Rule S has it.

### 10.1 Exact replay inequalities

Let the finite reference sequence have \(J\) transactions, and define
\[
S_j(g)=\sum_{i=1}^{j}g^{i-1}b_{\ell_i}.
\]

At reference purchase \(j\), replay requires
\[
\theta S_j(g)\le C_0+E_{\rm ref}(t_j).
\tag{II.12}
\]

At an end-of-return stop \(s\) with at least one open item, let \(U_s\) be the purchases so far and \(b_{\min,s}\) the least open base price. To preserve the stop,
\[
\theta\left[S_{U_s}(g)+g^{U_s}b_{\min,s}\right]
>C_0+E_{\rm ref}(s).
\tag{II.13}
\]

The factor on all targets at one decision state is common, so it preserves cheapest-first comparisons. Use the same deterministic tie-breaking as the reference. Conditions (II.12)–(II.13) then preserve every purchase, its time, and every stop.

No condition is needed at a stop with no open target.

### 10.2 An explicit positive margin for reference replay

Define
\[
\lambda=
\max_s
\frac{C_0+E_{\rm ref}(s)}
     {S_{U_s}(1)+b_{\min,s}},
\tag{II.14}
\]
over those finitely many reference stops, using \(\lambda=0\) if there are none.

Because Rule S really stopped with an open item,
\[
0\le\lambda<1.
\]

Choose \(\lambda<\theta<1\) and \(g>1\) sufficiently close to one that
\[
\theta g^{J-1}\le1.
\tag{II.15}
\]

Every prescribed transaction now costs no more than its Rule S price, so it remains affordable. At a reference stop,
\[
\begin{aligned}
\theta[S_{U_s}(g)+g^{U_s}b_{\min,s}]
&\ge\theta[S_{U_s}(1)+b_{\min,s}]\\
&>C_0+E_{\rm ref}(s).
\end{aligned}
\]
Thus no extra purchase occurs there.

Induction over the finite decisions proves exact replay of reference actions and purchase times. Memory, production, and income therefore also agree along that trace. Cash balances and individual prices need not agree.

This already preserves the reference's completion timing and its O1 checks. The balance relation
\[
k^{11}=F_{\max}
\tag{II.16}
\]
is independent of prices and is unchanged.

If content completion means the last building's opening, buying every building's upgrades before that opening is already impossible by availability. Any different early-completion restriction must identify the purchases or deadline being tested.

### 10.3 Preserving the leave-one-out condition

There are two distinct finite interpretations.

**Specified-policy interpretation.** If (b) tests the reference's deterministic purchase policy with each puzzle omitted in turn, compute those finite Rule S traces through the deadline. Include their end-of-return stop ratios in (II.14). The same proof preserves every one of these traces, including its failure to complete by the deadline.

**Ability interpretation.** If (b) means that no purchase order can complete by the deadline, preserve all those counterfactual exclusions.

For the latter, define the counterfactual precisely: omit one puzzle bonus, hold reference opening, gate, review, memory, and return schedules fixed, and test completion by the stated deadline, for example \(t_c+7\). Include the course prefix in the ledger, rather than freezing a bank balance generated by the old prices.

There are finitely many syntactically legal completing purchase traces by that deadline: finitely many return dates, \(J\) purchases, and finitely many building choices. Include financially infeasible traces in this finite set.

For a trace \(\mathcal T\), let \(S_{\mathcal T,j}(1)\) be its cumulative Rule S cost and \(E_{\mathcal T,j}\) its earned income through purchase prefix \(j\). Its obstruction is
\[
D_{\mathcal T}
=\max_j\left[
S_{\mathcal T,j}(1)-C_0-E_{\mathcal T,j}
\right].
\]

If the stipulated Rule S guarantee excludes every completion trace, then every \(D_{\mathcal T}>0\). Over all tested omitted puzzles and traces, put
\[
\boxed{\Gamma=\min_{\mathcal T}D_{\mathcal T}>0.}
\tag{II.17}
\]
If no syntactically legal complete trace exists, that particular exclusion needs no price margin.

Let
\[
B_{\rm total}=N\sum_{\ell=2}^{12}b_\ell.
\]
Under (II.15), each new price lies between \(\theta b_\ell\) and \(b_\ell\). Every prefix cost decreases by at most \((1-\theta)B_{\rm total}\). Therefore
\[
\boxed{\theta>1-\Gamma/B_{\rm total}}
\tag{II.18}
\]
preserves every exclusion: a formerly positive critical deficit stays positive.

A failure of just one cheapest-first counterfactual policy does not establish (II.17) over all policies. Use the specified-policy construction when that is the guarantee actually asserted.

### 10.4 Closed formulas for the parameters

Let \(\lambda\) cover the finite traces whose actions must be preserved. If ability-based exclusions are required, define
\[
L_*=\max\{0,\lambda,1-\Gamma/B_{\rm total}\};
\]
otherwise use \(L_*=\lambda\). Then \(L_*<1\), and the explicit choice
\[
\boxed{
\theta=\frac{1+L_*}{2},
\qquad
g=1+\frac{1-\theta}{2J},
\qquad
c(\ell)=b_\ell
}
\tag{II.19}
\]
works.

Indeed, for \(x=1-\theta\in(0,1)\),
\[
g^J
=\left(1+\frac{x}{2J}\right)^J
\le\sum_{h=0}^{J}\left(\frac x2\right)^h
\le\frac2{1+\theta}.
\]
Consequently
\[
\theta g^U<1\qquad(0\le U<J).
\tag{II.20}
\]

The replay inequalities hold, and, when (II.17) is used,
\[
\Gamma-(1-\theta)B_{\rm total}\ge\Gamma/2>0.
\]

This is an explicit rule satisfying strict geometric inflation, Rule S's level ordering, and learning neutrality, while preserving the stated finite reference outcomes under their specified interpretation. It attains the degenerate infinite minimax value, as every other feasible rule does. That fact is not a reason to prefer it as a game design.

The multiplier can be small. P as stated gives no numerical lower bound on the size of its geometric increase. Imposing such a bound is a separate constraint that may defeat this perturbation construction.

### 10.5 What is meant by the known reference trajectory

Reference replay needs the reference's transaction list, earnings, initial coins, and stops. The question describes the reference as fully specified, so these are well-defined data.

Leave-one-out calculations whose purchase trace changes additionally need individual reference memory paths, because changing a purchase order changes which base production is multiplied by each memory factor. This applies to both the ability-based and specified-policy interpretations, unless the required counterfactual transaction and earnings traces are already supplied. Aggregate income alone is insufficient.

For example, at reference levels \((2,1)\), the normalized total is \(km_1+m_2\). Replacing memories by
\[
(m_1-d,\ m_2+kd)
\]
preserves that total, for sufficiently small \(d\) keeping both factors in \((0,1]\). At alternative levels \((1,2)\), the normalized total changes by
\[
d(k^2-1).
\]

Thus \(\Gamma\) is determined by a full individual-state reference trajectory and the stated counterfactual test, but not by only the aggregate \(Y_{\rm ref}\), opening times, and first-level purchase times. This is an information requirement of the exact formula, not an appeal to an unavailable older note.

Likewise, a “leave-one-out” test must specify the omitted bonus. The construction above uses an omitted bonus of zero. A requirement quantified over every arbitrarily small reduction from the best score is a different constraint and need not have a positive uniform margin.

## 11. Completion comparisons with Rule S

There is no unique “answer to question 1”: the original worst-completion objective gives every feasible rule the same infinite value. Nevertheless (II.19) has a useful exact comparison.

### 11.1 Optimal completion cannot become later

By (II.20),
\[
p(U,\ell)\le b_\ell
\]
for every possible remaining purchase, not merely the reference purchases.

Start both economies from the same state and fix the same external learning, memory, puzzle, gate, and return histories. Replay any feasible Rule S purchase trace under the new rule. The same actions produce the same income, and all payments are weakly smaller. Inductively every purchase remains feasible.

Therefore
\[
\boxed{T_{\rm new}^*\le T_{\rm S}^*.}
\tag{II.21}
\]
The same inequality holds for \(L_2=[T-t_c]_+\).

For the calibrated reference, the full action/time trace is preserved, so its completion loss is exactly unchanged.

### 11.2 Eager fixed purchase orders also cannot finish later

Fix an ordered list of upgrades, and buy its next entry at the first return when it is open and affordable. Under the new rule, each purchase occurs no later than under Rule S.

For the induction, earlier purchases in that order have been made no later and cost no more. With nonnegative production and the same external memory and puzzle histories, the new execution has earned at least as much by the old purchase time. Its next target is open and costs no more, so that purchase is feasible.

For such a player:

- completion loss can decrease;
- it is unchanged if both executions finish by content completion, or if their final purchase return is unchanged;
- it cannot increase.

Strict improvement is determined by whether the changed affordability thresholds advance the final purchase return when the Rule S completion time exceeds \(t_c\).

### 11.3 Arbitrary policies do not admit that classification

A price-responsive policy can buy a different upgrade earlier, spend differently, or deliberately postpone a purchase. The class even permits a policy that purchases only when it sees Rule S's exact prices.

Consequently “richer,” higher income, or a larger purchase count cannot classify every player's tail change under arbitrary policies. The replay theorem is an achievable-time statement, not a theorem that an arbitrary policy chooses the replay.

For a specified common action/time trace, an exact sufficient comparison is cumulative:
\[
\sum_{i=1}^{j}p_i^{\rm new}
\le
\sum_{i=1}^{j}p_i^{\rm S}
\quad\text{at every prefix }j.
\tag{II.22}
\]
It guarantees that replay has at least the Rule S cash balance. Actual policy-dependent completion requires evaluating the policy under the changed prices.

**Answer to note 124:** unrestricted purchase policies force infinite worst completion loss, and the stated memory range permits unbounded affordability stalls. The transaction-indexed candidate is not justified by its derivation. Its failure does not prove that P and Q conflict with reference completion, exclusion, or balance: (II.19) is a constructive compatibility result for the finite reference tests. A finite universal optimization would require a purchasing-progress condition, an earning lower bound, and a defined tradeoff between the two losses.

# Part III. Disposition and verification

## 12. What the two resolutions authorize mathematically

The following conclusions follow without selecting additional design preferences:

1. Do not infer global G1 from the chain theorem. Equation (I.11) is an explicit test that the minimum calibration can fail.
2. Do not infer \(D(2)\to\infty\) or a one-token-per-lesson economy from the zero-window benchmark. Equations (I.9)–(I.10) give the opposing positive-window behavior.
3. Do not infer a monetary-wait rate from \(\pi\) alone. The chain and fork formulas are exact answers for distinct stated policies.
4. A target batch-liquidity ratio determines \(q\) directly. Other quantified goals then constrain or reject it.
5. Do not switch coin prices to the transaction-income proposal on the assertion that it preserves Rule S. Equations (II.5)–(II.9) identify the failures.
6. The unrestricted minimax problem has infinite worst completion loss. A selected price rule cannot remove voluntary purchase delay.
7. Strict purchase inflation can preserve finite reference outcomes. The explicit construction (II.19) shows that the candidate's failure is not a general conflict among P, Q, D, and those outcomes.

These are completed mathematical answers, including impossibility and non-identifiability results. A numerical choice that the goals do not determine has not been invented.

## 13. Executable verification

The appendix is a complete Python 3 program using only the standard library. Save its code as 123-124-verification.py and run it with Python 3.

It checks direct cash ledgers, exact batch liquidity, the positive-window effort formulas, chain histories with free failed retries, the fork's geometric shortage probabilities and repair times, town-income ratios, and a finite reference replay under the constructed coin rule.

All assertions use exact rational arithmetic. Decimal conversions are used only when printing the summary. Finite checks support the calculations; the proofs above establish the general statements. The program does not claim to simulate the actual course's unspecified memory scheduler.

Execution completed with exit code 0 and all checks passed:

| Verification | Cases |
|---|---:|
| Calibrated price/rate identities | 3,456 |
| Batch-liquidity cases | 252 |
| Old-price stockpile cases | 252 |
| Positive-window root-effort cases | 1,296 |
| All-pass fork ledgers | 164 |
| Chain eligibility events with free failed retries | 1,728 |
| Fork repair-time ledgers | 432 |
| Geometric shortage probabilities | 192 |
| Exact mean recovery times | 192 |
| Town-income upgrade ratios | 2,592 |
| Possible perturbed coin quotes | 363 |
| Complete traces in the finite exclusion example | 6 |

The reference example has three buildings and 33 paid upgrades. Every purchase's building, level, and return time is unchanged by the constructed rule. Its parameters are approximately
\[
\lambda=0.971131210541493,\qquad
\theta=0.9855656052707465,\qquad
g=1.0002187029504432.
\]
The low-income examples have 1, 7, 100, and 10,000 consecutive unaffordable returns. These are mathematical verification examples, not estimates of actual-player frequencies.

To run the embedded program directly from the directory containing this Markdown file:

```bash
python3 - <<'PY'
from pathlib import Path
document = Path("123-124-consolidated-resolution.md").read_text(encoding="utf-8")
program = document.split("\n```python\n", 1)[1].split("\n```", 1)[0]
exec(compile(program, "123-124-verification.py", "exec"), globals())
PY
```

## Appendix: complete verification program

```python
#!/usr/bin/env python3
"""Exact checks for the mathematical models in notes 123 and 124.

Run with Python 3; only its standard library is required. Fraction arithmetic
is used for every assertion. Decimal output is explanatory only.

These are finite algebra, cash-ledger, and reference-replay checks. They do
not validate the actual course, its memory scheduler, or its player traces.
Batch-effort equalities use divisible extra study at the specified rate.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import ceil
import json


def require(condition, description):
    if not condition:
        raise AssertionError(description)


def geometric(q, count):
    return sum((q ** j for j in range(count)), F(0))


def delivered_fraction(age, window=F(1)):
    if age < 0:
        return F(0)
    if window == 0:
        return F(1)
    return min(age / window, F(1))


def delivered_between(credits, start, end, window=F(1)):
    require(end >= start, "calendar time cannot run backward")
    return sum(
        (amount * (delivered_fraction(end - issued, window)
                   - delivered_fraction(start - issued, window))
         for issued, amount in credits),
        F(0),
    )


def minimum_scale(first_price, q, refund, lower_reward,
                  lower_lesson, lower_duration, window):
    require(q > 1 and 0 <= refund <= 1, "topic-price domain")
    require(lower_reward > 0 and lower_lesson > 0, "positive credit floor")
    require(lower_duration > 0 and window > 0, "positive-window calibration")
    fraction = min(lower_duration / window, F(1))
    return first_price * (q - refund) / (lower_reward * lower_lesson * fraction)


def check_price_rate_identity():
    cases = 0
    for q, refund, lesson, fraction, first_price, lower_reward, reward_factor in product(
        (F(5, 4), F(3, 2), F(2), F(3), F(8), F(101)),
        (F(0), F(1, 2), F(1)),
        (F(33, 10), F(103)),
        (F(1, 100), F(1, 4), F(1)),
        (F(1), F(7, 3)),
        (F(1, 3), F(1)),
        (F(1), F(2)),
    ):
        reward = lower_reward * reward_factor
        scale = minimum_scale(first_price, q, refund, lower_reward,
                              lesson, fraction, F(1))
        expected = lower_reward * lesson * fraction / (reward * (q - refund))
        for count in (0, 1, 7, 299):
            next_price = first_price * q ** count
            rate = scale * q ** count * reward
            require(next_price / rate == expected,
                    "minimum-calibration price/rate identity")
            cases += 1

    for refund, fraction in product((F(0), F(1, 2), F(1)),
                                   (F(1, 100), F(1, 2), F(1))):
        costs = [fraction / (q - refund) for q in (F(2), F(3), F(10), F(100))]
        require(all(a > b for a, b in zip(costs, costs[1:])),
                "cross-calibration effort decreases with q")
    return cases


def batch_liquidity(q, refund, first_price, count, use_refunds):
    require(count >= 1, "nonempty batch")
    if use_refunds:
        return first_price * (q ** (count - 1)
                              + (1 - refund) * geometric(q, count - 1))
    return first_price * geometric(q, count)


def execute_batch(balance, q, refund, first_price, count, use_refunds):
    """No study or other income occurs between these purchases."""
    for j in range(count):
        price = first_price * q ** j
        if balance < price:
            return False, balance
        balance -= price
        if use_refunds:
            balance += refund * price
    return True, balance


def check_batch_liquidity():
    cases = 0
    old_price_cases = 0
    for q, refund, count, use_refunds in product(
        (F(5, 4), F(3, 2), F(2), F(5, 2), F(3), F(8)),
        (F(0), F(1, 2), F(1)),
        range(2, 9),
        (False, True),
    ):
        price = F(7, 3)
        exact = batch_liquidity(q, refund, price, count, use_refunds)
        require(execute_batch(exact, q, refund, price, count, use_refunds)[0],
                "exact batch liquidity succeeds")
        require(not execute_batch(exact - F(1, 10000), q, refund, price,
                                  count, use_refunds)[0],
                "strictly smaller batch liquidity fails")
        # Independent prefix-debit construction of the required initial cash.
        net_spent = F(0)
        prefix_requirements = []
        for j in range(count):
            current_price = price * q ** j
            prefix_requirements.append(net_spent + current_price)
            net_spent += current_price
            if use_refunds:
                net_spent -= refund * current_price
        require(max(prefix_requirements) == exact, "prefix liquidity maximum")
        cases += 1

        old_price_pile = count * price
        affordable = execute_batch(old_price_pile, q, refund, price,
                                   count, use_refunds)[0]
        if not use_refunds:
            require(not affordable, "q>1 defeats an exact k-old-prices pile")
        elif q > 1 + refund:
            require(not affordable, "q>1+f defeats every tested refunded batch")
        if count == 2 and use_refunds:
            require(affordable == (q <= 1 + refund),
                    "two-topic refunded threshold is exact")
        old_price_cases += 1

    for refund in (F(1, 4), F(1, 2), F(1)):
        q = 1 + refund
        require(batch_liquidity(q, refund, F(1), 2, True) == 2,
                "refund-threshold equality still permits both purchases")
    return {"liquidity_cases": cases, "old_price_pile_cases": old_price_cases}


def check_root_branch_effort():
    """One passed root opens k children; its credit fully ripens first."""
    cases = 0
    zero_excess_two_child_cases = 0
    for q, refund, fraction, lesson, first_price, count, use_refunds in product(
        (F(5, 4), F(2), F(3), F(10)),
        (F(0), F(1, 2), F(1)),
        (F(1, 100), F(1, 4), F(1)),
        (F(1), F(33, 10), F(103)),
        (F(1), F(5, 2)),
        (2, 3, 5),
        (False, True),
    ):
        reward = F(1)
        scale = minimum_scale(first_price, q, refund, reward,
                              lesson, fraction, F(1))
        seed = (q + 1 - refund) * first_price
        ripe_after_root = seed - first_price + refund * first_price
        root_credit = scale * q * reward * lesson
        require(ripe_after_root == q * first_price, "root startup ledger")
        balance = ripe_after_root + root_credit
        rate = scale * q * reward
        cost = batch_liquidity(q, refund, q * first_price, count, use_refunds)
        direct = max(F(0), (cost - balance) / rate)
        multiplier = fraction if use_refunds else fraction * q / (q - refund)
        formula = max(F(0), lesson * (multiplier * geometric(q, count - 1) - 1))
        require(direct == formula, "positive-window root effort formula")
        require(execute_batch(balance + direct * rate, q, refund, q * first_price,
                              count, use_refunds)[0], "root effort suffices")
        if direct > 0:
            require(not execute_batch(balance + direct * F(99, 100) * rate,
                                      q, refund, q * first_price,
                                      count, use_refunds)[0],
                    "less than exact fluid root effort fails")
        if count == 2 and refund == 0:
            require(direct == 0, "one mature required lesson can buy two children")
            zero_excess_two_child_cases += 1
        cases += 1
    return {"effort_cases": cases,
            "zero_excess_two_child_cases": zero_excess_two_child_cases}


def fork_ledger(q, refund, fraction, credit_scale):
    """Root opens A and B; A later opens C. Every lesson here passes.

    P1=m=L=w=1, lesson duration p=fraction, a=credit_scale=s.
    After the root passes, wait q/a days, buy A and B, then attempt A.
    """
    require(credit_scale >= q, "fork batch can be funded within root window")
    seed = q + 1 - refund
    balance = seed - 1 + refund
    root_time = fraction
    credits = [(root_time, credit_scale * q)]
    batch_time = root_time + q / credit_scale
    balance += delivered_between(credits, root_time, batch_time)
    require(balance == q + q ** 2, "fork batch starts with exact liquidity")
    balance -= q
    balance -= q ** 2
    require(balance == 0, "buying both children consumes the ripe reserve")
    balance += refund * q  # A's once-only refund; B has not been attempted.
    completion = batch_time + fraction
    balance += delivered_between(credits, batch_time, completion)
    own_credit = credit_scale * q ** 3
    balance += own_credit * delivered_fraction(F(0))
    expression = q * (refund + min(credit_scale * fraction, credit_scale - q))
    require(balance == expression, "fork completion cash identity")
    require((balance < q ** 3)
            == (refund + min(credit_scale * fraction, credit_scale - q) < q ** 2),
            "fork G1 failure criterion")
    return balance, q ** 3


def check_all_pass_forks():
    cases = 0
    failures = 0
    minimum_scale_cases = 0
    for q, refund, fraction, enlargement in product(
        (F(5, 4), F(3, 2), F(2), F(3), F(5)),
        (F(0), F(1, 2), F(1)),
        (F(1, 100), F(1, 4), F(1, 2), F(1)),
        (F(1), F(2), F(10)),
    ):
        a = enlargement * (q - refund) / fraction
        if a < q:
            continue
        cash, price = fork_ledger(q, refund, fraction, a)
        cases += 1
        failures += int(cash < price)
        if enlargement == 1:
            require(cash < price, "minimum chain calibration fails this feasible fork")
            minimum_scale_cases += 1
    require(failures > 0 and minimum_scale_cases > 0, "nonvacuous fork failures")
    example_cash, example_price = fork_ledger(F(2), F(0), F(1, 2), F(4))
    require(example_cash == 4 and example_price == 8, "concrete fork shortage")
    return {"fork_cases": cases, "fork_shortages": failures,
            "minimum_scale_fork_shortages": minimum_scale_cases,
            "example_cash": str(example_cash), "example_price": str(example_price)}


def retry_chain(q, refund, duration, cooldown, failures):
    """Free failed retries add time, not purchases, refunds, or credit."""
    p = min(duration, F(1))
    scale = (q - refund) / p
    balance = q + 1 - refund
    time = F(0)
    credits = []
    successful_balances = []
    purchase_spending = F(0)
    refund_total = F(0)
    failed_attempts = 0
    for i, failure_count in enumerate(failures, 1):
        price = q ** (i - 1)
        require(balance >= price, "retry-chain purchase funded")
        balance -= price
        purchase_spending += price
        balance += refund * price
        refund_total += refund * price
        for _ in range(failure_count):
            next_time = time + duration + cooldown
            balance += delivered_between(credits, time, next_time)
            time = next_time
            failed_attempts += 1
        next_time = time + duration
        balance += delivered_between(credits, time, next_time)
        time = next_time
        # Both credited length and reward may exceed their guaranteed floor.
        lesson = F(1 + i % 3)
        reward = 1 + F(i % 2, 4)
        credits.append((time, scale * q ** i * lesson * reward))
        require(balance >= q ** i, "retry-chain R1 at eventual successful eligibility")
        successful_balances.append(balance)
    require(len(credits) == len(failures), "failed attempts issue no lesson credit")
    require(purchase_spending == geometric(q, len(failures)), "no retry purchase charge")
    require(refund_total == refund * purchase_spending, "refund is paid only once")
    require(failed_attempts == sum(failures), "all prescribed failures executed")
    return successful_balances, failed_attempts


def check_free_failed_retries():
    patterns = ((0, 0, 0, 0, 0, 0), (1, 1, 1, 1, 1, 1),
                (0, 1, 3, 2, 0, 4), (4, 0, 2, 0, 1, 3))
    runs = 0
    events = 0
    attempts = 0
    for q, refund, duration, cooldown, failures in product(
        (F(3, 2), F(2), F(3)),
        (F(0), F(1, 2), F(1)),
        (F(1, 10), F(1, 2), F(1), F(2)),
        (F(0), F(1, 3)),
        patterns,
    ):
        baseline, _ = retry_chain(q, refund, duration, cooldown, (0,) * len(failures))
        actual, failed = retry_chain(q, refund, duration, cooldown, failures)
        require(all(a >= b for a, b in zip(actual, baseline)),
                "free failed retries do not reduce corresponding eligibility cash")
        runs += 1
        events += len(actual)
        attempts += failed
    return {"chains": runs, "successful_eligibility_checks": events,
            "failed_attempts": attempts}


def check_stochastic_fork():
    """Policy-specific example, not a universal wait rate for the game."""
    state_cases = 0
    probability_cases = 0
    expected_wait_cases = 0
    for q, p, cooldown_ratio in product(
        (F(5, 4), F(2), F(3), F(5)),
        (F(1, 10), F(1, 4), F(1, 2), F(1)),
        (F(0), F(1, 2), F(2)),
    ):
        cooldown = p * cooldown_ratio
        alpha = 1 + cooldown / p
        remaining_horizon = 1 / p - 1
        threshold = ceil((q - 1) / alpha)
        for failures in range(9):
            root_credit = q ** 2 / p
            root_completion = p
            batch_time = 2 * p
            success_time = batch_time + (failures + 1) * p + failures * cooldown
            root_credits = [(root_completion, root_credit)]
            cash = delivered_between(root_credits, batch_time, success_time)
            v = min(1 + alpha * failures, remaining_horizon)
            require(cash == q ** 2 * v, "stochastic fork pre-repair cash")
            shortage = cash < q ** 3
            require(shortage == (remaining_horizon < q or failures < threshold),
                    "stochastic fork shortage event")
            new_credit = q ** 4 / p
            repair = p * max(F(0), (q - v) / (q ** 2 + 1),
                             (q - remaining_horizon) / q ** 2)
            require(0 <= repair <= p / q < 1, "repair-time bound")

            def cash_after(extra_time):
                old_delivery = delivered_between(root_credits, success_time,
                                                 success_time + extra_time)
                return cash + old_delivery + new_credit * delivered_fraction(extra_time)

            require(cash_after(repair) >= q ** 3, "repair time funds C")
            if repair > 0:
                require(cash_after(repair * F(999, 1000)) < q ** 3,
                        "smaller repair time fails")
            state_cases += 1

        for probability in (F(0), F(1, 5), F(1, 2), F(9, 10)):
            if remaining_horizon < q:
                prefix = sum(((1 - probability) * probability ** j for j in range(12)), F(0))
                exact_probability = prefix + probability ** 12
                formula = F(1)
            else:
                exact_probability = sum(
                    ((1 - probability) * probability ** j for j in range(threshold)), F(0))
                formula = 1 - probability ** threshold
            require(exact_probability == formula, "geometric shortage probability")
            probability_cases += 1

            saturation = max(0, ceil((remaining_horizon - 1) / alpha))

            def repair_from_rates(failures):
                v = min(1 + alpha * failures, remaining_horizon)
                deficit = max(F(0), q ** 3 - q ** 2 * v)
                old_remaining = q ** 2 * (remaining_horizon - v)
                new_rate = q ** 4 / p
                old_rate = q ** 2 / p
                old_duration = old_remaining / old_rate
                combined_rate = new_rate + old_rate
                first_piece = deficit / combined_rate
                if first_piece <= old_duration:
                    return first_piece
                return old_duration + (deficit - combined_rate * old_duration) / new_rate

            cutoff = saturation + 5
            direct_mean = sum(
                ((1 - probability) * probability ** j * repair_from_rates(j)
                 for j in range(cutoff)), F(0)
            ) + probability ** cutoff * repair_from_rates(cutoff)
            tail_wait = p * max(F(0), q - remaining_horizon) / q ** 2
            formula_mean = sum(
                ((1 - probability) * probability ** j
                 * p * max(F(0),
                           (q - min(1 + alpha * j, remaining_horizon)) / (q ** 2 + 1),
                           (q - remaining_horizon) / q ** 2)
                 for j in range(saturation)), F(0)
            ) + probability ** saturation * tail_wait
            require(direct_mean == formula_mean, "exact geometric mean repair time")
            expected_wait_cases += 1
    return {"repair_ledger_states": state_cases,
            "geometric_probability_cases": probability_cases,
            "exact_expected_wait_cases": expected_wait_cases}


def town_income(levels, memories, k, puzzle_factor=F(1), base=F(1)):
    return puzzle_factor * sum(
        (base * k ** (level - 1) * memory for level, memory in zip(levels, memories)), F(0))


def check_town_income_ratios():
    cases = 0
    for levels, memories, k, puzzle_factor in product(
        product((1, 4, 8), repeat=3),
        product((F(1, 10), F(1)), repeat=3),
        (F(1009, 1000), F(2)),
        (F(1), F(3, 2)),
    ):
        old_income = town_income(levels, memories, k, puzzle_factor)
        raw_total = old_income / puzzle_factor
        for building in range(3):
            updated = list(levels)
            updated[building] += 1
            new_income = town_income(updated, memories, k, puzzle_factor)
            old_building_income = k ** (levels[building] - 1) * memories[building]
            expected_ratio = 1 + (k - 1) * old_building_income / raw_total
            production_increment = k ** (levels[building] - 1) * (k - 1)
            require(new_income / old_income == expected_ratio, "town income ratio")
            require(new_income - old_income
                    == puzzle_factor * memories[building] * production_increment,
                    "puzzle factor belongs in the town-income increment")
            require(1 < expected_ratio < k,
                    "upgrading one of three positive producers does not multiply town income by k")
            cases += 1
    k = F(1009, 1000)
    require(town_income((2, 1, 1), (F(1),) * 3, k) / 3 == F(1003, 1000),
            "first upgrade town ratio is 1.003, not 1.009")
    return cases


@dataclass(frozen=True)
class Transaction:
    day: int
    building: int
    target_level: int
    prior_purchases: int
    quote: F
    base_quote: F
    income_before: F
    cumulative_spending: F


@dataclass(frozen=True)
class ReturnState:
    day: int
    purchases: int
    earned: F
    spent: F
    balance: F
    cheapest_base: object
    levels: tuple


def simulate_small_town(theta=F(1), ratio=F(1)):
    """Three buildings open initially; all gates open; returns daily.

    Each building has memory 1, F*u=1, and levels 1 through 12. Ties use
    building number. The reference base quote for target level l is
    b_l=3*k^(l-2). A perturbed quote is theta*ratio^U*b_l.
    """
    k = F(1009, 1000)
    levels = [1, 1, 1]
    balance = F(0)
    earned = F(0)
    spent = F(0)
    purchases = 0
    transactions = []
    returns = []
    for day in range(1, 1001):
        income = town_income(levels, (F(1),) * 3, k)
        balance += income
        earned += income
        while True:
            choices = []
            for building, level in enumerate(levels):
                if level < 12:
                    target = level + 1
                    base_quote = 3 * k ** (target - 2)
                    quote = theta * ratio ** purchases * base_quote
                    choices.append((quote, building, target, base_quote))
            if not choices:
                break
            quote, building, target, base_quote = min(choices)
            if balance < quote:
                break
            income_before = town_income(levels, (F(1),) * 3, k)
            balance -= quote
            spent += quote
            transactions.append(Transaction(day, building, target, purchases, quote,
                                            base_quote, income_before, spent))
            levels[building] = target
            purchases += 1
        open_bases = [3 * k ** (level - 1) for level in levels if level < 12]
        cheapest = min(open_bases) if open_bases else None
        require(balance == earned - spent, "continuous-coin cash ledger")
        returns.append(ReturnState(day, purchases, earned, spent, balance,
                                   cheapest, tuple(levels)))
        if all(level == 12 for level in levels):
            return transactions, returns
    raise AssertionError("finite small reference simulation did not terminate")


def check_reference_mismatch_and_perturbation():
    k = F(1009, 1000)
    reference, stops = simulate_small_town()
    require(len(reference) == 33, "three buildings require 33 level increments")
    require(all(item.quote == item.base_quote for item in reference), "Rule S reference quotes")
    first_by_level = {}
    for item in reference:
        first_by_level.setdefault(item.target_level, item)
    require(len(first_by_level) == 11, "every upgrade level has a first transaction")
    for level, item in first_by_level.items():
        require(item.base_quote == item.income_before == 3 * k ** (level - 2),
                "base quote equals income before the first transaction at that level")

    level_two = [item for item in reference if item.target_level == 2]
    require(len(level_two) == 3, "three same-level reference purchases")
    require([item.quote for item in level_two] == [F(3)] * 3,
            "Rule S has a common level-two price")
    require([item.income_before for item in level_two]
            == [F(3), F(3009, 1000), F(3018, 1000)],
            "transaction-time income differs for purchases of the same level")
    require(level_two[1].income_before != level_two[1].quote,
            "transaction-indexed income quote fails to reproduce Rule S")

    nonterminal_stops = [state for state in stops if state.cheapest_base is not None]
    require(nonterminal_stops, "reference has affordability stops")
    stop_ratios = []
    for state in nonterminal_stops:
        require(state.balance < state.cheapest_base, "reference really stops buying")
        stop_ratios.append(state.earned / (state.spent + state.cheapest_base))
    lam = max(stop_ratios, default=F(0))
    require(0 <= lam < 1, "strict finite-reference stopping margin")
    theta = (1 + lam) / 2
    max_purchases = 33
    ratio = 1 + (1 - theta) / (2 * max_purchases)
    require(lam < theta < 1 and ratio > 1, "nontrivial purchase-dependent perturbation")
    # For x=(1-theta)/(2M), (1+x)^M <= 1/(1-Mx)=2/(1+theta).
    # This also gives theta*ratio^M < 1; check it here with exact powers.
    require(ratio ** max_purchases <= 2 / (1 + theta), "finite binomial/geometric bound")
    require(theta * ratio ** max_purchases < 1, "uniform multiplier upper bound")

    quote_checks = 0
    for purchase_count, target in product(range(max_purchases), range(2, 13)):
        baseline = 3 * k ** (target - 2)
        changed = theta * ratio ** purchase_count * baseline
        require(theta * baseline <= changed < baseline,
                "every possible finite-course quote is below Rule S")
        if purchase_count < max_purchases - 1:
            next_quote = theta * ratio ** (purchase_count + 1) * baseline
            require(next_quote / changed == ratio,
                    "one purchase multiplies all fixed-target quotes uniformly")
        if target < 12:
            next_level = theta * ratio ** purchase_count * (3 * k ** (target - 1))
            require(next_level / changed == k, "higher target level has a higher price")
        quote_checks += 1

    perturbed, changed_stops = simulate_small_town(theta, ratio)
    require([(x.day, x.building, x.target_level) for x in perturbed]
            == [(x.day, x.building, x.target_level) for x in reference],
            "entire reference purchase order and times are replayed exactly")
    require(len(stops) == len(changed_stops), "reference completion return is preserved")
    for original, changed in zip(reference, perturbed):
        require(changed.quote < original.quote, "each replayed purchase is cheaper")
        require(changed.cumulative_spending < original.cumulative_spending,
                "replayed prefix spending is lower")
    for original, changed in zip(stops, changed_stops):
        require(original.day == changed.day and original.levels == changed.levels,
                "levels agree at every return")
        require(original.earned == changed.earned, "income trajectory is identical")
        require(changed.balance >= original.balance, "cash need not equal reference cash")
        if original.cheapest_base is not None:
            require(original.earned < theta * (original.spent + original.cheapest_base),
                    "strict stopping-margin inequality")
            current_quote = theta * ratio ** changed.purchases * original.cheapest_base
            require(changed.balance < current_quote, "perturbed policy buys no extra item")

    return {
        "transactions": len(reference),
        "completion_day": stops[-1].day,
        "nonterminal_return_stops": len(nonterminal_stops),
        "all_possible_quote_checks": quote_checks,
        "lambda_exact": str(lam),
        "theta_exact": str(theta),
        "r_exact": str(ratio),
        "lambda_decimal": float(lam),
        "theta_decimal": float(theta),
        "r_decimal": float(ratio),
        "same_level_rule_s_quotes": [str(item.quote) for item in level_two],
        "same_level_transaction_income_quotes": [str(item.income_before) for item in level_two],
    }, theta


def check_low_income_stalls(theta):
    """Abstract positive-memory samples; no claim of scheduler reachability."""
    results = []
    for length in (1, 7, 100, 10000):
        cheapest_price = 3 * theta
        memory = theta / (length + 1)
        require(0 < memory <= 1, "memory respects the stated numerical bounds")
        daily_income = town_income((1, 1, 1), (memory,) * 3, F(1009, 1000))
        require(daily_income == cheapest_price / (length + 1), "chosen low-income scale")
        balance = F(0)
        for _ in range(length):
            balance += daily_income
            require(balance < cheapest_price, "an open item remains unaffordable")
        balance += daily_income
        require(balance == cheapest_price, "first purchase becomes affordable next return")
        results.append({"consecutive_unaffordable_returns": length,
                        "first_affordable_return": length + 1,
                        "daily_income_over_price": str(F(1, length + 1))})
    return results


def check_finite_exclusion_margin():
    """Two required upgrades, two returns, and every legal completing trace.

    This is a finite counterfactual test of the general exclusion-margin
    theorem, not a full-course leave-one-out calibration.
    """
    k = F(1009, 1000)
    f_max = k ** 11
    omitted_income_factor = 1 / f_max
    traces = tuple(
        (order, days)
        for order in permutations(range(2))
        for days in combinations_with_replacement((1, 2), 2)
    )

    def prefix_deficits(order, days, income_factor, theta=F(1), ratio=F(1)):
        levels = [1, 1]
        earned = F(0)
        spent = F(0)
        current_day = 0
        deficits = []
        for count, (building, purchase_day) in enumerate(zip(order, days)):
            while current_day < purchase_day:
                earned += income_factor * sum((k ** (level - 1) for level in levels), F(0))
                current_day += 1
            spent += theta * ratio ** count * 2
            deficits.append(spent - earned)
            levels[building] += 1
        return deficits

    baseline_deficits = [
        max(prefix_deficits(order, days, omitted_income_factor))
        for order, days in traces
    ]
    gamma = min(baseline_deficits)
    require(gamma > 0, "all omitted-puzzle completion traces fail before the deadline")
    total_base_cost = F(4)
    reference_stop_ratio = F(1, 2)
    lower = max(F(0), reference_stop_ratio, 1 - gamma / total_base_cost)
    theta = (1 + lower) / 2
    ratio = 1 + (1 - theta) / 4
    require(theta * ratio < 1, "two-purchase perturbation stays below Rule S")
    require(gamma - (1 - theta) * total_base_cost >= gamma / 2,
            "positive exclusion margin is retained")
    for order, days in traces:
        changed = max(prefix_deficits(order, days, omitted_income_factor, theta, ratio))
        require(changed > 0, "every omitted-puzzle completing trace remains infeasible")
    require(max(prefix_deficits((0, 1), (1, 2), F(1), theta, ratio)) <= 0,
            "the full-score reference still buys at both returns")
    first_return_balance = 2 - 2 * theta
    require(first_return_balance < 2 * theta * ratio,
            "the full-score reference still stops after its first purchase")
    return {"complete_counterfactual_traces": len(traces),
            "baseline_exclusion_margin": str(gamma),
            "retained_margin_lower_bound": str(gamma - (1 - theta) * total_base_cost)}


def main():
    reference_result, theta = check_reference_mismatch_and_perturbation()
    result = {
        "123": {
            "calibrated_price_rate_identity_checks": check_price_rate_identity(),
            "batch_liquidity": check_batch_liquidity(),
            "positive_window_root_branch": check_root_branch_effort(),
            "all_pass_fork": check_all_pass_forks(),
            "free_failed_retry_chains": check_free_failed_retries(),
            "policy_specific_stochastic_fork": check_stochastic_fork(),
        },
        "124": {
            "town_income_ratio_checks": check_town_income_ratios(),
            "reference_replay": reference_result,
            "low_income_stall_samples": check_low_income_stalls(theta),
            "finite_exclusion_margin": check_finite_exclusion_margin(),
        },
        "status": "all checks passed",
        "scope": ("Exact finite checks of the stated mathematical models. "
                  "The actual course, memory scheduler, and player population are not validated."),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```
