# 165. Coin prices under the revised monument rule

**Status: feasibility established for the first course and six additional parameter cases; universal synthesis and global optimality remain unresolved.**

This report uses the user's replacement for rule (d), received on 2026-12-08. The source ask has been updated with that replacement. Results based on the former requirement that a monument cost more than one ordinary lesson payment are superseded.

The report supplies complete schedules, executable exact verifiers, a simultaneous-opening theorem, and a reduction of optimization at a fixed purchase history to linear programming. It does not label a verified feasible schedule as a global optimum.

## 1. Exact monetary states and the revised requirement

Let (U_n^-) be the number of upgrades bought before lesson (n), (s_n^-) the number of puzzles already solved, and

\[
F_n^-=1+\beta s_n^-,\qquad
I_n=cF_n^-(n+dU_n^-),\qquad
B_n=c\sum_{k=1}^n(k+dU_k^-).
\]

Here (I_n) is the ordinary payment actually received for lesson (n), including its new building and excluding its newly purchased upgrades. A puzzle bought during that lesson pays exactly (\beta B_n). An upgrade bought during the lesson changes future ordinary payments, not (B_n).

At any decision state with (s) solved puzzles, cumulative expenditure (E), and cumulative base income (B_n), spendable coins are

\[
W=(1+\beta s)B_n-E.
\]

Thus the factor applies to gross base income, not to the unspent wallet.

For a monument opening at lesson (n), write (W_n^-) for the carried wallet, and (M) for its opening price. The revised bounds are

\[
W_n^-<M\le W_n^-+I_n,
\]

and (M) must exceed every open upgrade price. The monument is bought during that opening lesson.

### No ordinary opening payment spent on upgrades

The general verifier imposes the following explicit spending condition on every lesson with monument purchases:

\[
\text{total upgrade expenditure in that lesson}
\le
\text{total puzzle rebates paid in that lesson}.
\tag{1}
\]

Monuments are bought before upgrades. Consequently all upgrade expenditure can be paid from the rebates; any unused ordinary payment remains in the wallet.

A stronger sufficient construction sets, for an isolated opening,

\[
M=W_n^-+I_n.
\tag{2}
\]

This leaves exactly zero coins before the puzzle rebate. Both constructions are supplied: one with a smaller price range satisfying (1), and one satisfying the stronger condition (2).

All delivered certificates enforce the wallet caps using the actual ordinary payment (I_n). This also suffices if “one lesson's payment then” is interpreted as a larger payment calculated after additional upgrades or puzzle bonuses.

## 2. A verified first-course schedule with price ratio 4,780.27834

Use

\[
N=285,\quad L=12,\quad P=5,\quad w=\frac15,\quad
(o_1,\ldots,o_5)=(57,114,171,228,285).
\]

Normalize (c=1). The exact terminating decimals are:

\[
g=1.000681,
\qquad
\gamma=(0,0,6,6,6,6,6,6,6,6,6,6).
\]

| Level \(\ell\) | \(b(\ell)\) |
|---:|---:|
| 0 | 1 |
| 1 | 2.4903530220826808 |
| 2 | 3.2963455436177065 |
| 3 | 6.6205354589069954 |
| 4 | 21.827067107778547 |
| 5 | 22.427422388656996 |
| 6 | 145.74653274545437 |
| 7 | 145.86053561236892 |
| 8 | 146.26105041618627 |
| 9 | 147.77270184968165 |
| 10 | 149.36215872911302 |
| 11 | 151.77093655306743 |

The monument base coefficients are

\[
\begin{aligned}
m_1&=266.94738415001092,\\
m_2&=644.95299305060144,\\
m_3&=971.13927108238192,\\
m_4&=911.03692327369254,\\
m_5&=403.54892762956035.
\end{aligned}
\]

For any other coin unit (c>0), multiply every (b(\ell)) and (m_p) by (c). Keep (g) and the gates unchanged. This multiplies every wallet, payment, and purchase price by (c), preserving all decisions and ratios.

### Exact certificate

The supplied `verify_fixed_prices.py` checks every purchase decision and every required inequality with integers. Decimal conversions occur only when reporting results. The parameters above are complete; there are no unspecified coefficients.

| Requirement | Certified result |
|---|---:|
| Upgrades completed by lesson 285 | 3,420 |
| Monuments completed by lesson 285 | 5 |
| Minimum purchases in any lesson | 1 |
| Maximum prefinal wallet / ordinary payment | 0.9998917444852189 |
| Final wallet | 8,210.32155135375 |
| Final ordinary payment | 8,252.083333333334 |
| Largest actual purchase price | 4,780.278340971168 |
| First actual purchase price | 1 |
| Largest / first price | 4,780.278340971168 |

Every monument is purchased on its opening lesson. Each price exceeds the carried wallet, exceeds every gate-open tier price, and is at most the carried wallet plus the ordinary payment. Checking every gate-open tier is stronger than checking only tiers for which an existing building currently offers an upgrade. Condition (1) is checked separately for every opening lesson.

The gate prevents an actual next purchase. At the end of buying in lesson 5,

\[
W_5\approx3.3193409945976913
>
3.3188625740882136
\approx g^{J_5}b(2).
\]

The level-2 upgrade remains closed until lesson 6. All open buying has already stopped at this state.

The largest price belongs to monument 4 at lesson 228. This certificate establishes feasibility and a price-range upper bound. It does not establish optimality.

Run:

```bash
python3 verify_fixed_prices.py schedule-smaller-range.json checked-smaller-range
```

The command writes a verification report and a complete lesson trace.

## 3. A simpler ladder that spends the entire opening budget

For the same course, another exactly certified choice is

\[
\begin{aligned}
b={}&(1,2.4,3.7,6.3,21.9,22.4,\\
&145.7,146,146.2,147.8,149.3,151.5),\\
g={}&1.000681,\\
\gamma={}&(0,0,6,6,6,6,6,6,6,6,6,6).
\end{aligned}
\]

Determine each monument coefficient in a preparatory simulation by

\[
m_p=\frac{W_{o_p}^-+I_{o_p}}{g^{J_p}},
\tag{3}
\]

where (J_p) is the number of earlier purchases in that simulation. After calculating all coefficients, freeze them and replay the course using those fixed prices. Equation (3) is an offline construction of the course schedule, not a rule that changes prices in response to an actual player's wallet.

The completed fixed rational coefficients are in `schedule-fixed.json`. The executable construction is in `verify_schedule.py`. The displayed prices below are rounded descriptions of exact rational values.

| Monument | Opening | Carried wallet | Ordinary payment | Price, exactly their sum |
|---:|---:|---:|---:|---:|
| 1 | 57 | 135.327082025 | 199.916666667 | 335.243748691 |
| 2 | 114 | 203.011580355 | 943 | 1,146.011580355 |
| 3 | 171 | 356.784222855 | 2,496.75 | 2,853.534222855 |
| 4 | 228 | 47.138917652 | 4,965.333333333 | 5,012.472250986 |
| 5 | 285 | 49.178966628 | 8,252.083333333 | 8,301.262299962 |

This schedule also completes all 3,425 purchases and makes a purchase every lesson. Its maximum prefinal wallet/payment ratio is approximately (0.98917444855). Its final wallet is approximately (4075.90523245<8252.08333334). A gate stops an otherwise affordable next purchase after lesson 5.

Its largest/first price ratio is approximately (8301.26230). It demonstrates that the full opening budget can be assigned to the monument; it is not the best price range found.

Run either calibration followed by replay, or replay of the already fixed schedule:

```bash
python3 verify_schedule.py schedule-input.json checked-calibration
python3 verify_schedule.py schedule-fixed.json checked-fixed
```

The distinction matters computationally: rounding a coefficient from (3) upward can make an equality-budget monument unaffordable. The supplied file stores the exact numerator and denominator.

## 4. Simultaneous openings: necessary and sufficient local condition

This result covers equal opening lessons without assuming that an unspecified monument ordering happens to work.

Suppose (K\ge1) monuments open at one lesson. Let

\[
W=\text{carried wallet},\quad I=\text{ordinary payment},\quad
S=W+I,\quad Q=\beta B_n.
\]

Every newly solved puzzle pays the same rebate (Q), since (B_n) does not change during buying. Let (A) be the maximum upgrade price at the opening snapshot, or zero if no upgrade is offered, and define

\[
T=\max(W,A),\qquad
G_k=\sum_{j=0}^{k-1}g^j,
\qquad
C=\min_{1\le k\le K}\frac{S+(k-1)Q}{G_k}.
\]

### Theorem

There are opening prices that exceed (W) and (A), satisfy the opening-budget upper bound, permit all (K) purchases that lesson, and spend at least (S) on monuments, if and only if

\[
\boxed{T<C.}
\tag{4}
\]

A construction is to give every monument in the group the same opening quote

\[
\boxed{
M=\max\left(\frac{S}{G_K},\frac{T+C}{2}\right).
}
\tag{5}
\]

If (J) purchases precede the group, store the common base coefficient (M/g^J). The successive actual prices are (M,gM,\ldots,g^{K-1}M). Equal base coefficients make every monument ordering produce the same costs and rebates.

**Necessity.** Every opening quote exceeds (T). Therefore whichever order is used, the first (k) purchases cost strictly more than (TG_k). Before paying for the (k)-th purchase, only (S+(k-1)Q) has become available. This proves (T<C).

**Sufficiency.** For every (k\le K),

\[
\frac{S}{G_K}\le\frac{S+(k-1)Q}{G_k},
\]

so (S/G_K\le C). Equation (5) consequently gives (T<M\le C\le S). Each prefix is affordable because

\[
MG_k\le CG_k\le S+(k-1)Q.
\]

Finally (MG_K\ge S). All carried and ordinary coins can therefore be spent on the monuments before any upgrade, leaving only puzzle rebates available for upgrades.

If the upper bound must hold for every actual inflated purchase price rather than its opening quote, replace (C) by

\[
C'=\min\left(C,\frac{S}{g^{K-1}}\right).
\]

The same necessity and sufficiency proof applies. The last purchase alone supplies the additional necessary bound.

The complete exact implementation is `coopening_prices.py`.

This is a local theorem at a specified state. It does not prove that one can choose a single ladder and inflation factor that make (4) hold at every opening of every permitted course.

## 5. Exact examples at the requested course sizes

The supplement includes the following six additional exact certificates. Their ladders are (b(\ell)=\rho^\ell), their monuments use (3), and their gates open early. No final-tier gate is used.

| \(N\) | \(P\) | \(\rho\) | Max prefinal wallet/payment | Final wallet/payment | Largest/first price |
|---:|---:|---:|---:|---:|---:|
| 50 | 1 | 1.05 | 0.503058956 | 0.499943711 | 59.272610 |
| 50 | 5 | 1.30 | 0.583832238 | 0.499144081 | 1,645.733459 |
| 285 | 1 | 1.20 | 0.988412234 | 0.330042621 | 420.616925 |
| 285 | 5 | 1.65 | 0.662238944 | 0.085009929 | 9,026.949776 |
| 5,000 | 1 | 1.70 | 0.842647180 | 0.209209498 | 9,325.129045 |
| 5,000 | 5 | 2.30 | 0.947585416 | 0.443302994 | 242,456.986724 |

Every row completes (12N+P) purchases, makes a purchase every lesson, satisfies the wallet caps, and has an affordable closed upgrade. Each monument exceeds every actually available upgrade at its opening. These checks use exact rational parameters and fixed-price replay.

These six cases are evidence of feasibility across the requested size range, not a proof for every intermediate (N), every (P), or every opening sequence.

### Bounded search procedure

`search_schedule.py` is a complete executable search for distinct openings. It tries a finite list of geometric ladders, proposes inflation values numerically, inserts a gate, and accepts a result only after exact calibration and replay. It reports failure as “no certificate found in this search,” not as mathematical infeasibility.

```bash
python3 search_schedule.py --lessons 285 --puzzles 5 \
  --openings 57,114,171,228,285 --output-prefix candidate
```

The numerical proposal step is a heuristic. In particular, no monotonicity theorem for its inflation bisection is assumed. Exact verification protects accepted answers; it does not turn failure to find an answer into a proof.

## 6. A general price-range lower bound

Let (q_0) be the first actual paid price and (R) the largest/first ratio. The first ordinary payment is (c), and the revised monument bound also limits any first-lesson first purchase to (c). Thus (q_0\le c).

Let

\[
r_n=\#\{p:o_p<n\}.
\]

There have been at least (n-1) purchases before lesson (n), of which exactly (r_n) were monuments. Therefore

\[
U_n^-\ge\max(0,n-1-r_n),
\]

and

\[
B_N/c\ge B_{\min}:=
\sum_{n=1}^N\left[n+d\max(0,n-1-r_n)\right].
\]

Even a payment evaluated after every final upgrade and puzzle is at most (cF_{\max}^2N). Conservation of coins, together with the strict terminal wallet cap, gives

\[
\boxed{
R>\frac{F_{\max}B_{\min}-F_{\max}^2N}{LN+P}.
}
\tag{6}
\]

For the first course, (B_{\min}=57380), so

\[
R>\frac{66804}{685}\approx97.5240875912.
\]

If the final cap specifically uses the actual incoming ordinary payment, it is at most (8525c), and the sharper bound is (R>335755/3425\approx98.0306569343).

Neither bound is close to the verified upper bound (4780.278340971168). They do not establish the optimum.

## 7. Optimization at a fixed history is a linear program

Fix rational (g>1), the integer gates, a purchase transcript, and a gate-binding witness. A transcript records the lesson and upgrade level or monument index of every purchase. It must satisfy the combinatorial requirements: building introduction, upgrade prerequisites, cheapest-upgrade selection, monument priority, opening-lesson purchases, at least one purchase per lesson, and completion.

Normalize by the first paid price:

\[
u_\ell=b_\ell/q_0,\qquad v_p=m_p/q_0,\qquad t=c/q_0.
\]

Set the relevant first-purchase coefficient equal to one. This does not assume (b(0)=c).

The transcript fixes every (U_n^-), puzzle factor, and base-income sum. Define

\[
\bar B_n=\sum_{k=1}^n(k+dU_k^-).
\]

For purchase (j), its normalized price is (q_j=g^jz_j), where (z_j) is the appropriate (u_\ell) or (v_p). At a decision state in lesson (n),

\[
W_{n,j}=F_{n,j}\bar B_nt-\sum_{h<j}q_h.
\]

This is linear in (u,v,t). The full fixed-history program imposes:

1. Positivity, strict ladder order, and normalization.
2. Affordability of each recorded purchase.
3. Strict unaffordability of the next eligible upgrade whenever buying stops with an eligible upgrade remaining.
4. Every wallet cap and the strict terminal cap.
5. The revised monument lower and upper bounds and upgrade-price comparisons.
6. Condition (1) on every opening lesson.
7. Affordability of the chosen closed upgrade at the binding witness.
8. (q_j\le R) for every actual purchase, minimizing (R).

All constraints are linear, with a finite number of strict inequalities. The supplement's `fixed-history-optimization.md` gives their full formulas.

### Conditional infimum and attainment

Write the feasible set as

\[
P=\{x:Ax\le b,\ Cx<d,\ Ex=f\}.
\]

If one strict feasible point (x_0\in P) exists, the closure of (P) is exactly

\[
Q=\{x:Ax\le b,\ Cx\le d,\ Ex=f\}.
\]

Indeed, for (x\in Q) and (0<\lambda\le1), the point ((1-\lambda)x+\lambda x_0) satisfies every strict inequality and converges to (x). Thus an exact rational LP on (Q) computes the infimum for that history.

To determine whether it is attained, fix the objective at that infimum and maximize a common margin (0\le\delta\le1), replacing (Cx<d) by (Cx\le d-\delta\mathbf1). A positive optimum gives attainment; zero means that history's infimum is unattained. Convex combinations with (x_0) give feasible approximations when necessary.

The smaller-range certificate in section 2 was proposed by a numerical LP and then verified exactly. No exact LP optimality certificate, even for that one history, is claimed.

### What this does not solve

Global optimization must also vary the purchase history, gates, and (g). There are finitely many gate vectors and finite purchase transcripts. For each transcript the constraints are polynomial when (g) is also a variable. Real quantifier elimination therefore supplies a terminating theoretical decision and optimization method after timing and monument-order conventions are fixed.

For an established algorithm for quantifier elimination over real closed fields, see Daniel Perrucci and Marie-Françoise Roy, *Elementary recursive quantifier elimination based on Thom encoding and sign determination*, https://arxiv.org/abs/1609.02879.

Finite enumeration and quantifier elimination do not establish a practical synthesis runtime for (N=5000). The supplied search and certificates are not presented as such a global solver.

## 8. Parameters and tradeoffs

| Choice | Effect |
|---|---|
| Coin unit (c>0) | Scales every monetary amount; does not change the reference player's purchase decisions or the largest/first ratio. |
| Isolated monument price in its feasible interval | A larger price leaves fewer ordinary coins in the wallet. Choosing (W+I) spends the entire opening budget but can increase the largest/first ratio. |
| Equal group quote in section 4 | Trades monument expenditure against remaining rebate funds; equation (5) fixes one valid quote without a free choice. |
| Geometric ratio in the bounded search | Changes the relative cost of later tiers. It is searched, not proved optimal. |
| Inflation (g) and gates | Change both purchase timing and future income. The provided values are certified choices; no general optimum has been derived. |
| Interior mixing parameter in fixed-history optimization | Moves a proposed boundary solution toward a known feasible point, trading objective value for slack in strict inequalities. Exact replay is still required after writing finite decimal coefficients. |

## 9. Remaining requirements of the ask

The following requested conclusions have **not** been proved:

1. A construction guaranteed to succeed for every (50\le N\le5000), every (1\le P\le5), and every permitted opening sequence.
2. A global minimizer of rule (g), or a proof identifying precisely which inputs have only an unattained infimum.
3. For an infeasible whole-course input under the revised rule, a complete infeasibility certificate and a globally least sufficient relaxation.

The first-course existence question is resolved positively. The simultaneous-opening price problem at a fixed state is resolved by (4)–(5). The complete universal and optimal schedule requested in the note remains open in this work.
