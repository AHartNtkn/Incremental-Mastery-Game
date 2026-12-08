# 126. Causal coin income, the price conflict, and a complete corrected economy

## Result

There are three distinct conclusions.

1. **The income problem has an arbitrarily accurate causal solution.** For every chosen `eta > 0`, an explicit real-time rule below gives

   \[
   K\le E_B\le(1+\eta)K
   \]

   on every study history with finite mastery time, for every daily budget in the question. It does not estimate the budget or predict mastery. Thus the infimum achievable pacing error is zero. Exact equality on every stochastic history is impossible when a final review can either succeed or fail and income remains positive between sessions.

2. **The literal price formula conflicts with the intended omission penalty.** An upgrade-only counter cannot make a monument purchase multiply subsequent upgrade prices. Arranging all upgrades before all monuments avoids that conflict along one purchase sequence, but then the last puzzle cannot affect purchase completion. Consequently a full-player completion window `Delta(T)` and an omitted-puzzle wait `w(T)` cannot be separated when `w(T) > Delta(T)` under that workaround.

3. **A complete construction exists after one explicit price correction:** count **all purchases**, including monuments, in the inflation exponent. Sections 4–6 give every multiplier, price, gate, income phase, and waiting-time bound. Every upgrade has a multiplier strictly greater than one. The construction works for both fixed-day and proportional omission waits. Its significant gameplay property is that **all purchases occur after first mastery**. The written timing conditions permit this; a requirement to distribute purchases throughout learning would be an additional constraint.

This document does not present the corrected formula as a solution with the original definition of `U` unchanged. The original formula and the correction are distinguished throughout.

## 1. Quantifiers and necessary distinctions

Write `T` for the first day on which every skill is mastered, and

\[
E(T)=\int_0^T y(t)\,dt
\]

for total earned coins, including coins already spent. All time coordinates below are measured in days. Use the note's convention that lessons and reviews are judged at the end of a day. If skill `i` has lesson time `tau_i`, then

\[
\tau_i\le T-1.
\tag{1}
\]

This one-day gap, rather than a forecast of `T`, is the useful structural fact.

The positive results below hold for every **finite** mastery history, including histories with overdue reviews and failures. They therefore imply bounds on expected earnings whenever mastery occurs almost surely and those expectations are the intended meaning of `E_B`. They do not assume that the five reported simulation means are exact completion times or bounds on individual histories.

To make the timing statements testable, write

\[
D_+(T)\le T+\Delta(T),
\qquad
D_{-p}(T)\ge T+w(T),
\tag{2}
\]

where `D_+` and `D_-p` are purchase-completion times for the full-score and omitted-puzzle players. The two requested wait forms are

\[
w(T)=W>0
\quad\text{or}\quad
w(T)=\omega T,\quad\omega>0.
\tag{3}
\]

A meaningful separation has `Delta(T) < w(T)`. The note does not explicitly impose that inequality. If it is absent, making both players wait `w(T)` can satisfy the wording of (a) and (b) without any penalty caused by omitting a puzzle.

For “roughly equal” monument waits, use a specified factor `kappa > 1`: the largest inter-monument wait is at most `kappa` times the smallest. The construction also gives exact equal waits when no reviews are overdue.

The nontrivial puzzle case requires

\[
P\ge1,\qquad \beta_p:=\bar B_p>0\text{ for every }p,
\qquad F_{\max}=1+\sum_p\beta_p>1.
\tag{4}
\]

If some `beta_p = 0`, the full-score player and a player omitting that puzzle are identical. No score-induced separation is possible for that puzzle. `F_max` and `P` alone do not bound the smallest positive bonus: for fixed total bonus, one entry can approach zero. An explicit equal-bonus choice is

\[
\beta_p=\frac{F_{\max}-1}{P}.
\tag{5}
\]

Equation (5) is a design choice, not a consequence of the sum defining `F_max`.

## 2. Income with an arbitrarily small pacing error

### 2.1 A memory factor with the required normalization

Choose `0 < mu < 1`. For each learned skill, let `a_i(t)` be its time since practice and

\[
I_i(t)=\max(1,\operatorname{round}(S_i(t))).
\]

Define

\[
r_i(t)=\min\left(1,
\frac{R(S_i(t),a_i(t))}{R(S_i(t),I_i(t))}
\right),
\]

\[
\boxed{m(t)=\mu+(1-\mu)\prod_{i\text{ learned}}r_i(t).}
\tag{6}
\]

The empty product is one. A review becomes overdue after its due-day deadline; equality at the deadline is not lateness. The note's recall curve is positive and decreasing in age, so

\[
\mu\le m(t)\le1.
\tag{7}
\]

When no review is overdue, every ratio in (6) is at least one before truncation and `m = 1`, independently of daily study budget. Once any review is overdue, its truncated ratio is less than one and `m < 1`. Increasing an overdue age while holding the other state variables fixed decreases `m`. Thus this is an explicit answer to (M), using the given memory curve rather than raw recall relative to the constant `0.9`.

The positive floor is a free design choice permitted by (M). The rule requires a decrease when overdue; it does not require eventual zero income.

### 2.2 Continuous payment after a lesson

Choose

\[
K>0,\qquad \eta>0,\qquad 0<\delta<1,
\]

and put

\[
q=K/N,\qquad r=q/(\mu\delta).
\tag{8}
\]

For building `i`, let

\[
A_i(t)=\prod_{\ell\text{ purchased for }i}k_\ell,
\qquad 1\le A_i(t)\le F_{\max}.
\]

At its lesson time `tau_i`, initialize a **nonspendable remaining payment** `L_i = q`. This bookkeeping update does not change the coin balance. Subsequently pay coins continuously at rate

\[
-\dot L_i(t)=r\,m(t)F(t)A_i(t)
\quad\text{while }L_i(t)>0,
\tag{9}
\]

and stop that payment exactly when `L_i` reaches zero. Equivalently,

\[
L_i(t)=\left[q-r\int_{\tau_i}^{t}m(s)F(s)A_i(s)\,ds\right]_+.
\tag{10}
\]

Before the lesson, this payment rate is zero.

Give every learned building the additional base rate

\[
h_0(t)=\frac{\eta K}{N F_{\max}^2(1+t)^2}.
\tag{11}
\]

Before first mastery, use

\[
\boxed{
y(t)=m(t)F(t)\sum_{i\text{ learned}}
A_i(t)\left(r\,\mathbf1_{\{L_i(t)>0\}}+h_0(t)\right).
}
\tag{12}
\]

Values at the isolated times when a payment ends do not change the integral.

Equation (12) has the actual puzzle factor and actual building multipliers. Holding the other rate inputs fixed, an upgrade multiplies its building's production by `k_l`, and a change of puzzle factor multiplies town production by the same ratio. At fixed existing state, a new lesson adds a positive payment stream. Holding memory and upgrade and puzzle factors fixed, the lesson-driven rate is additive in the currently unpaid lesson payments. This gives a precise operational meaning to “rate grows with how fast the player is learning.” A payment can finish sooner than `delta`, so merely counting all lessons in the last `delta` days need not equal the count of active payments. The note supplies no additional ordering of entire learning histories under which a stronger monotonicity claim could be evaluated. In particular, a fixed post-mastery completion window below does not assert monotonicity in historical `1/T`.

The coin balance is an integral of an ordinary rate. It is continuous at lessons, reviews, and mastery. Rate changes at those events are permitted by (R); coin jumps are not used. The background is positive after the first lesson, including between study sessions.

### 2.3 Proof of the pacing bound

While `L_i > 0`, equations (7)–(9) give

\[
-\dot L_i\ge r\mu=q/\delta.
\]

Therefore `L_i` reaches zero no later than `tau_i + delta`. By (1) and `delta < 1`, every lesson payment has finished before mastery. Their total is exactly

\[
\sum_{i=1}^N q=K.
\tag{13}
\]

The background contribution is bounded by

\[
mF\sum_{i\text{ learned}}A_i h_0(t)
\le \frac{\eta K}{(1+t)^2},
\]

whose integral from zero to infinity is `eta K`. Hence

\[
\boxed{K\le E(T)\le(1+\eta)K.}
\tag{14}
\]

This proves (I) with `epsilon = eta` simultaneously for every finite study history, every budget in `[15,180]`, every purchase order, and every puzzle-score history. In particular,

\[
\boxed{\inf\epsilon=0.}
\tag{15}
\]

Neither the graph's longest chain nor the supplied averages determine a positive lower bound. The graph enters the actual study history; inequality (1) is sufficient for the proof.

### 2.4 Why the infimum need not be attained

Suppose a reachable review at time `t` can complete mastery on success and postpone it to a later finite time `t'` on failure. Before that outcome, both histories have the same accumulated coins. Since the review creates no coin jump, their accumulated coins at `t` remain equal.

If every mastery history had exactly the same terminal earnings `K`, the success history would force the common value at `t` to be `K`. The failure history then earns a strictly positive additional amount before `t'`, so its terminal earnings exceed `K`. Contradiction.

Thus exact equality on all finite stochastic histories is impossible under that branching and positivity assumption. This argument does **not** prove that equality of expectations across budgets is impossible. Equation (14) supplies the requested arbitrarily small bound under either reading, without making that stronger claim about expectations.

There is also a necessary limitation on persistent pre-mastery income. Consider an indefinitely unfinished history for which every finite prefix admits a finite-mastery continuation. If terminal earnings must be bounded above by a fixed `C`, no such prefix can already have earned more than `C`: its finite-mastery continuation would violate the bound. Consequently a uniform bound requires bounded cumulative earnings along this indefinitely unfinished history. A positive rate bounded below by a positive constant would be impossible there. The integrable background in (11) is deliberate.

### 2.5 What this does and does not buy economically

A puzzle or upgrade accelerates a lesson payment, but that payment's total remains `q`. Thus the main amount `K` is paid even when a puzzle is omitted. This is why the income theorem alone does not establish (b).

The construction below creates the omitted-puzzle deficit during a specified period **after** mastery, using the actual puzzle and upgrade factors. It then preserves that deficit long enough to obtain the requested wait. The rate in that period is not recalculated to reimburse the missing player's lower factor.

## 3. Why the original price counter cannot give the intended separation

The specified upgrade quote is

\[
p(U,\ell)=g^U b(\ell),
\qquad U=\text{number of upgrades purchased}.
\tag{16}
\]

A monument purchase changes neither `U` nor the already purchased level count `ell` of another building. Equation (16) therefore leaves that building's next upgrade quote unchanged. Rule (d), interpreted as a multiplier on every future price, requires the quote to change to `g p(U,ell)`. These disagree whenever the quote is positive and `g > 1`.

An unavailable upgrade does not solve the disagreement if (d) applies to every future price: its base `b(ell)` is still fixed. If (d) were intended to concern only displayed prices, that would be a weaker rule that must be stated explicitly.

Under the literal update of every future quote, any purchase sequence with a paid upgrade after a monument encounters the discrepancy just proved. One ordering workaround is to arrange every paid upgrade before every monument, so no future upgrade quote needs updating when a monument is bought. In that workaround the last paid purchase is a monument. Its puzzle was unavailable before that purchase. A player leaving that particular puzzle at zero has exactly the same income and purchasing history up to purchase completion, so

\[
D_{-p}=D_+.
\tag{17}
\]

Combining (17) with (2) gives the necessary condition

\[
\boxed{w(T)\le\Delta(T).}
\tag{18}
\]

Therefore retaining the literal update rule either produces the quote contradiction when an upgrade follows a monument, or leaves this ordering workaround unable to provide the intended separation for fixed `W > Delta`, or for `omega T > Delta(T)`. This obstruction holds even with a perfect oracle for `T` and even with zero pacing error. A weaker condition that compares only realized purchase bills, without requiring future quotes actually to update, is different: fixed tier base prices can sometimes embed a predetermined number of monument factors. No impossibility for that weaker condition is asserted here.

The statement is pathwise. If purchase order is random, some fixed puzzle is last with positive probability, because there are finitely many puzzles. On that event the same equality gives a violation of an almost-sure separated guarantee. An assertion only about expected completion times is weaker and is not refuted by this argument alone.

Zero-priced upgrades do not rescue a score-induced separation: they create no payment delay, and the allowed educational gates have the same values in the two compared study histories.

### Required correction

To retain the wording of (d), replace (16) by

\[
\boxed{p(J,\ell)=g^J b(\ell),\qquad
J=\text{number of all purchases, including monuments}.}
\tag{19}
\]

Monument prices must use the same exponent. Alternatively, keep (16) and change (d) to apply only to upgrade purchases. The remainder of this document uses (19), because it preserves the all-purchase escalation requested in (d).

## 4. All prices, multipliers, and gates after correction (19)

Assume (4). Choose a coin scale `K`, accuracy `eta`, payment duration `delta`, and memory floor `mu` as in Section 2. Set

\[
C_0=(1+\eta)K,\qquad b=2C_0.
\tag{20}
\]

Choose `theta > 0` and `g > 1`. A convenient course-size parameterization is

\[
g=\exp\left(\frac{\gamma}{12N+P}\right),\qquad\gamma>0.
\tag{21}
\]

It gives `g^(12N+P) = exp(gamma)` over the whole purchase count.

### 4.1 Upgrade multipliers and prices

Set

\[
u=F_{\max}^{1/12},\qquad
\boxed{k_\ell=u\quad(1\le\ell\le12).}
\tag{22}
\]

Every multiplier is strictly greater than one and their product is `F_max`.

If the building already has `ell` upgrades, its next price is

\[
\boxed{g^J b(\ell),\qquad b(\ell)=b(1+\theta\ell),
\quad0\le\ell\le11.}
\tag{23}
\]

Gates:

- Upgrades 1 through 11 require the building's skill to have been learned.
- Upgrade 12 additionally requires that the whole course has reached mastery at least once.
- As in the note, a building's upgrades are purchased sequentially.

The final gate remains open after a subsequent failed review. It depends on the observed history, not on a prediction.

### 4.2 Monument prices

Fix any ordering of the `P` monuments by course identifiers, and index it by `p = 1,...,P`. Keep the given learned-skill prerequisite set for each monument. Give monument `p` base price

\[
\boxed{m_p=b\left(1+10\theta+\frac{\theta p}{P+1}\right),
\qquad\operatorname{price}_p=g^Jm_p.}
\tag{24}
\]

These prices satisfy

\[
b(10)<m_1<\cdots<m_P<b(11).
\tag{25}
\]

### 4.3 Affordability and purchase order

Before mastery, (14) gives total earned coins at most `C_0 < b`. Every purchase costs at least `b`, so no purchase is affordable. This implication is not circular: (14) holds for every purchase history and therefore establishes the no-purchase claim independently.

Every monument has opened by the last lesson, which precedes `T`. At each such opening the final upgrade gate is still closed. Every ungated upgrade base price is at most `b(10)`, and its exponent is `J = 0`. Equation (25) therefore proves the required strict monument price comparison, even if future levels among upgrades 1–11 are included in that comparison.

For the ideal player, “buy as soon as it can” means: **whenever an item is affordable, buy an affordable item immediately**. It does not mean choosing a costly target and deliberately saving while cheaper items are affordable.

After mastery, all skills are learned, all monuments have opened, and the final upgrade gate has opened. Because income is continuous and tier base prices increase strictly, immediate purchasing forces this order:

1. All buildings buy upgrade 1, then all buy upgrade 2, continuing through upgrade 11.
2. Monuments are bought in the order `1,...,P`.
3. All buildings buy upgrade 12.

At each affordability threshold the least expensive available base price is reached first. Paying it leaves zero coins and increases the common exponent. Buying in any order **within** a tier remains possible and has no effect on aggregate production or total cost. The game still permits saving and other building orders; the guarantees requested for immediate purchasing use the policy just defined.

Let

\[
L=11N,\qquad M=12N+P.
\]

The individual costs in the forced purchase sequence are

\[
c_j=g^j b\left(\left\lfloor j/N\right\rfloor\right),
\quad0\le j<L,
\tag{26}
\]

\[
c_p^M=g^{L+p-1}m_p,
\quad1\le p\le P,
\tag{27}
\]

\[
c_f^H=g^{L+P+f}b(11),
\quad0\le f<N.
\tag{28}
\]

In particular, the last tier costs

\[
\boxed{C_H=b(11)g^{L+P}\frac{g^N-1}{g-1}>0.}
\tag{29}
\]

Write `C_total` for the sum of (26)–(28).

## 5. Causal income after mastery

At first mastery, `T` and `E_T := E(T)` are observed. No money has yet been spent, so the wallet also equals `E_T`. Stop the pre-mastery rule and use the rate below. This is a rate change; the coin balance is continuous.

The ideal full-score player receives a puzzle's maximal bonus when its monument is bought. This is the immediate-attainment ideal implicit in the specified full-score comparator. The note supplies no separate time cost for playing puzzles. If an arbitrarily long time to attain the best score were allowed, no fixed completion window could be guaranteed for that different comparator.

### 5.1 Memory-adjusted time and the completion window

Choose the desired positive completion window `Delta(T)`. For a nontrivial comparison choose `Delta(T) < w(T)`. For example, `Delta(T) = alpha w(T)` with `0 < alpha < 1` handles either form of `w`.

Define the observed-history clock

\[
s(t)=\int_T^t m(v)\,dv.
\tag{30}
\]

Set

\[
a=z=\frac{\mu\Delta(T)}3,
\qquad d=\frac{\mu\Delta(T)}{3P},
\qquad s_*=a+Pd+z=\mu\Delta(T).
\tag{31}
\]

Every building receives the same base rate `h(s)/N`. Its actual rate is multiplied by its actual upgrades. Thus

\[
\boxed{y(t)=m(t)h(s(t))F_{\rm actual}(t)A_{\rm actual}(t),
\qquad A_{\rm actual}=\frac1N\sum_i A_i.}
\tag{32}
\]

The schedule `h` is specified below using the fixed ideal purchase sequence. It is **not** divided by the missing player's actual puzzle or upgrade factors. For two players with the same study history, the same `h` schedule applies.

### 5.2 Upgrades 1 through 11

Split the clock interval `[0,a]` into `L` intervals of length

\[
v=a/L.
\]

After `j` purchases in this part, write `j = qN + r`, with `0 <= r < N`. Exactly `N-r` buildings have `q` upgrades and `r` have `q+1`. Their average multiplier is

\[
A_j=u^q\left(1+\frac{(u-1)r}{N}\right).
\tag{33}
\]

On interval `j`, use

\[
h(s)=
\begin{cases}
(c_0-E_T)/(v A_0),&j=0,\\
c_j/(v A_j),&1\le j<L.
\end{cases}
\tag{34}
\]

These rates are positive because `c_0=b>E_T`. No puzzle is available yet, so its factor is one. In the `s` clock, (32) earns exactly the required amount during each interval. The ideal player buys its item at the interval endpoint. Thus this part finishes at `s=a`, with a zero wallet.

### 5.3 Monuments

Let

\[
F_{p-1}=1+\sum_{i<p}\beta_i.
\]

During the interval

\[
a+(p-1)d\le s<a+pd,
\]

use

\[
\boxed{h(s)=\frac{c_p^M}{d\,u^{11}F_{p-1}}.}
\tag{35}
\]

The full player buys monument `p` at `s=a+pd`. Its previous monuments already provide `F_(p-1)`, and every building has multiplier `u^11`. The coin balance is again zero after each purchase.

### 5.4 Final upgrades

Split the remaining interval of length `z` into `N` intervals, each of length `v_H=z/N`. After `f` final upgrades, the average building multiplier is

\[
A_f^H=u^{11}\left(1+\frac{(u-1)f}{N}\right).
\tag{36}
\]

During interval `f`, use

\[
\boxed{h(s)=\frac{c_f^H}{v_H F_{\max}A_f^H}.}
\tag{37}
\]

The full player earns exactly `c_f^H` and buys that upgrade at the interval endpoint. It completes every purchase at `s=s_*`.

Denote that real time by `t_*`. From `ds/dt=m >= mu`,

\[
\boxed{t_*-T\le s_*/\mu=\Delta(T).}
\tag{38}
\]

This proves (a). Because the last monument is bought at `s=a+Pd`, it is bought after `T` and no later than `T+2 Delta(T)/3`.

For two successive monuments,

\[
\boxed{d\le t_{p+1}-t_p\le d/\mu.}
\tag{39}
\]

Consequently all these waits differ by at most a factor `1/mu`. Choose `mu >= 1/kappa` to obtain the desired factor `kappa > 1`. If no reviews are overdue, `m=1` and every wait equals `d` exactly. This proves the stated quantitative form of (c). For `P=1`, there are no inter-monument gaps to compare.

### 5.5 A strict deficit for every omitted puzzle

Compare players on the same lesson and review history, with one puzzle `p` permanently at zero and every other puzzle at its maximum when available. The study model has no dependence on coins or puzzle scores, so this comparison leaves `T`, `m(t)`, and `E_T` unchanged.

Both players face the same ranked purchase costs. At any fixed purchase count, the omitted player's puzzle factor is no larger, and the average building factor is the same. To see that it cannot get ahead, introduce the accumulated base-income clock

\[
H(s)=\int_0^s h(v)\,dv.
\]

Between purchases, buying item `j` requires an additional amount

\[
\frac{c_j}{A_jF_j}
\]

of this clock, except that the first numerator is `c_0-E_T`. Replacing a puzzle bonus by zero can only increase each of these positive clock requirements. Hence every purchase occurs at least as late in `H`, and therefore at least as late in `s`. At every time before full completion,

\[
A_{-p}\le A_+,
\qquad F_{-p}\le F_+,
\]

and total earned coins of the omitted player do not exceed those of the full player.

During the final-upgrade phase, the full puzzle factor is `F_max`, while

\[
F_{-p}\le F_{\max}-\beta_p.
\]

Set

\[
q_p=\beta_p/F_{\max},
\qquad q_{\min}=\min_p q_p>0.
\tag{40}
\]

Then throughout that phase,

\[
y_{-p}(t)\le(1-q_p)y_+(t).
\]

The full player earns exactly `C_H` during the phase. Any earlier earnings deficit is nonnegative. Since the full player has earned exactly `C_total` at `t_*`, the omitted player must still earn at least

\[
\boxed{D_p^{\rm coins}:=C_{\rm total}-E_{-p}(t_*)
\ge q_p C_H\ge q_{\min}C_H>0.}
\tag{41}
\]

This includes the puzzle attached to the last monument: a whole final tier remains to be bought after that puzzle opens.

### 5.6 Fixed-day and proportional waits

For all `s >= s_*`, set the constant base rate

\[
\boxed{h_\infty(T)=\frac{q_{\min}C_H}{F_{\max}^2 w(T)}.}
\tag{42}
\]

Use (32) with this base rate forever afterward. Since `m <= 1`, `F <= F_max`, and `A <= F_max`, the omitted player's rate is at most

\[
y_{-p}(t)\le q_{\min}C_H/w(T).
\]

Combining this upper bound with (41), it needs at least `w(T)` additional days after `t_*`:

\[
\boxed{D_{-p}\ge t_*+w(T)>T+w(T).}
\tag{43}
\]

For a fixed-day penalty, substitute `w(T)=W`. For a proportional penalty, substitute `w(T)=omega T`. The second substitution is causal because the actual first mastery time has already been observed.

Waiting also suffices to finish. The remaining costs are finite and

\[
y_{-p}(t)\ge\mu h_\infty(T)>0.
\]

For example,

\[
D_{-p}\le t_*+\frac{C_{\rm total}}{\mu h_\infty(T)}<\infty.
\tag{44}
\]

This proves both parts of (b). It also proves persistent positive income after mastery, including for a player who keeps up reviews.

Finally, every purchase increments `J` and therefore multiplies every fixed-base future quote by `g`. Equations (19), (23), and (24) prove (d) exactly.

## 6. Free parameters and their effects

This table describes the explicit corrected construction. The positive-gap version of the original upgrade-only price rule has no admissible parameter choice by Section 3.

| Parameter | Admissible values | Effect and tradeoff |
|---|---|---|
| `N` and prerequisite sets | The supplied finite course, `N >= 1` | Determine study and monument availability. They are inputs, not estimated player properties. |
| `F_max` | `> 1` for a meaningful omitted-puzzle penalty | Sets both the completed building multiplier and maximum puzzle multiplier. As it approaches one, the guaranteed bonus deficit approaches zero for equal bonuses, requiring a smaller tail rate for the same wait. |
| `P` | A positive integer | Number of puzzle and monument stages. With fixed total bonus and equal caps, increasing `P` reduces the smallest individual bonus. |
| `beta_1,...,beta_P` | Positive, with sum `F_max-1` | Set each puzzle's influence. The smallest entry controls the uniform wait guarantee. Equal caps (5) remove this degree of freedom. |
| `K` | Any positive amount | Coin denomination. Scaling it scales the constructed prices and income together, leaving the prescribed times unchanged. |
| `eta` | Any positive number | Certifies `epsilon <= eta`. Reducing it decreases the maximum total pre-mastery background income. There is no strictly positive minimum in the stated model. |
| `delta` | `0 < delta < 1` day | Maximum duration of a lesson payment. Smaller values concentrate that income and raise its maximum base rate in inverse proportion to `delta`. |
| `mu` | `0 < mu < 1`; also `mu >= 1/kappa` if a wait-ratio bound is specified | Sets the income floor during overdue reviews. Smaller values allow stronger penalties but require higher peak lesson rates and weaken the monument wait-ratio bound. |
| `Delta(T)` | Any finite positive observable function of `T`; choose `< w(T)` for separation | Full-player completion window. Reducing it raises the temporary scheduled income rates. No maximum rate is imposed in the note. |
| `W` or `omega` | `W > 0` or `omega > 0` | Required omitted-puzzle wait. Increasing it decreases the permanent post-schedule base rate according to (42). Eventual completion remains finite. |
| `theta` | Any positive number | Makes tier prices strictly increase, which determines the immediate-buying order. Larger values increase later tier prices relative to early ones; scheduled rates compensate to preserve the chosen full-player times. |
| `g` or `gamma` | `g > 1`, equivalently `gamma > 0` in (21) | Inflation per purchase or over the whole course. Larger inflation increases later prices and the rates needed to meet the same completion schedule. |
| Monument order | Any fixed ordering of the course's monument identifiers | Determines the order of bonus availability and intermediate income rates. The lower wait bound holds for every positive bonus in any such order. |

The choices `b=2(1+eta)K`, equal `k_l`, linear tier bases, and the three equal allocations in (31) are explicit selections, not unresolved optimizations. They can be used without selecting further parameters. The main goals still needing design values are the desired accuracy, completion window, omitted-puzzle wait, memory penalty, and inflation strength.

If `P=0`, the omission and monument conditions are vacuous and `F_max=1`. If any `beta_p=0`, the corresponding meaningful omission guarantee is impossible. These are separate degenerate cases, not admissible values for the construction's nontrivial puzzle guarantee.

## 7. What follows for the claims already listed in the note

### 7.1 A forecast is not necessary

The observed errors from `n(t)/t` and from a periodically rerun planner are properties of those proposed rules. They do not lower-bound the error of every causal rate. The continuous lesson payments prove (14) using a known delay between the lesson and possible mastery.

### 7.2 An oracle rate needs a qualification when factors vary

For a proposed rate `y_B(t) = (K/T_B) G_B(t)`, with `G_B` collecting memory, puzzle, and upgrade factors,

\[
E_B=K\left(\frac1{T_B}\int_0^{T_B}G_B(t)\,dt\right).
\tag{45}
\]

Knowing `T_B` normalizes the bare rate. It normalizes the full income only if the average in parentheses is the same across budgets, or is separately accounted for. Time-varying factors do not disappear from this calculation merely because `T_B` is known.

### 7.3 The `epsilon < 1/P` condition is not a general necessity

Here is the precise budget-separation calculation in a simpler setting. Suppose all full-score earnings lie in `[L,H]`, one omitted puzzle reduces the relevant full-score earnings by a fraction at least `q`, and one common total price `C` must already be payable by every full player but not by any omitted player. A sufficient separated interval exists when

\[
(1-q)H<C\le L.
\]

If `H/L = 1+epsilon`, this requires

\[
\epsilon<\frac{q}{1-q}.
\tag{46}
\]

If equal puzzle bonuses are fully effective throughout all relevant production, then

\[
q=\frac{F_{\max}-1}{P F_{\max}},
\]

which explains a scale near `1/P` under those additional assumptions. A late-opening puzzle has less exposure; if it opens only after `T`, its pre-`T` earnings effect is zero. Moreover, upgrades and purchase order can change both earnings and total costs.

The construction in Sections 4–5 obtains its guaranteed deficit after `T`, explicitly allows completion after `T`, and adjusts the scheduled first payment for the observed wallet. It therefore does not require (46). Its omission guarantee holds for every `eta > 0`. This is a counterexample to treating the note's approximate `1/P` condition as a theorem under the stated broad rules.

### 7.4 Within-course monument spacing would be a different guarantee

The corrected construction deliberately buys monuments after mastery. If the intended requirement is instead to place several monuments throughout learning and make their gaps uniformly comparable while keeping the last after `T`, stochastic delay creates an additional obstruction.

For example, suppose `P >= 3`, two monuments have already been bought at `t_1 < t_2 < T`, every inter-monument gap is at most `kappa` times every other, and the last monument must be bought no earlier than `T`. The known gap `h=t_2-t_1` implies

\[
t_P\le t_2+(P-2)\kappa h.
\tag{47}
\]

If the unfinished study history admits a finite continuation whose mastery is delayed past any prescribed bound—for example by arbitrarily long but finite strings of failed reviews with positive probability—choose a continuation with `T` greater than the right-hand side. Then (47) and `t_P >= T` conflict. A finite upper tolerance after `T` does not fix the conflict.

This conditional impossibility is about unconditional guarantees on every such study history. It does not preclude expectations, probability-qualified timing bounds, or schedules that defer monuments until `T` is known. The current note has no rule requiring purchases to occur before mastery, so Sections 4–5 satisfy its written temporal conditions after correction (19). They should not be described as a theorem giving evenly distributed rewards throughout learning.

## 8. Executable check and scope of the result

The accompanying complete Python program `126-coin-prices-check.py` evaluates the corrected purchase sequence between rate changes and affordability thresholds. Run:

```sh
python3 126-coin-prices-check.py
```

It checks 30 full-score and omitted-puzzle paths, with course sizes `1`, `3`, `7`, and `285`, positive unequal bonuses, memory factors at one and at the chosen floor, and both fixed and proportional waits. It verifies the full completion window, monument intervals, positive omission deficit, and lower wait bound. It uses no third-party packages.

An illustrative calculation uses `N=3`, bonuses `(0.4,0.6)`, `F_max=2`, `mu=0.8`, `Delta=3` days, `W=10` days, `theta=0.1`, `gamma=0.7`, and `m(t)=1` after mastery:

| Player | Purchase completion, days after mastery | Coin deficit at full-player completion |
|---|---:|---:|
| Full score | 2.400000000 | 0 |
| Omit puzzle 1 | 24.955763926 | 8.663481955 |
| Omit puzzle 2 | 24.661827455 | 7.487665189 |

These are arithmetic checks of the specified economy, not simulations of the first course or estimates of the note's reported completion times. The proofs, rather than these finite checks, establish the bounds for every finite study history.

The attachment does not provide the actual prerequisite graph, monument prerequisite sets, full lapse transition, or game source files. None is needed for the universal constructions and obstructions above. They would be needed to reproduce a specific numerical FSRS course simulation or patch the named TypeScript modules. No such reproduction or source patch is claimed.

### Sources

- **Primary problem statement:** `126-coin-prices-from-the-course-ask.md`, supplied with this request. All game rules and the one-day mastery condition used above come from that statement.
- **FSRS reference:** [The Algorithm, pinned FSRS-6-era revision](https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm/5bf70e459e45152d40988c670fa7c4625b5e8577). This documents the positive power-law recall curve and its normalization at stability. The formulas and constants stipulated in the note are the model used here; library defaults are not substituted for them.
- **Mathematical results:** proofs (6)–(47) above. The executable check is supplementary arithmetic validation, not a replacement for those proofs.

## Final disposition

**Question 1:** answered constructively, with `epsilon <= eta` for every `eta > 0`, and the pathwise nonattainment qualification proved.

**Question 2 with the original counter:** cannot provide the intended separated omission guarantee; Section 3 gives the incompatibility and its exact timing qualification. **Question 2 after explicitly changing the counter to all purchases:** answered by (19)–(44), for arbitrary positive puzzle caps and every finite study history, with all purchases after first mastery.

**Question 3:** answered in Section 6, including both forms of `W`, the individual bonus caps, and the quantitative meanings of “short” and “roughly equal.” There is no remaining estimator, optimizer, unspecified income phase, or missing price formula in the corrected construction.
