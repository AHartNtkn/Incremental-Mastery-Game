# 150. Planner certificates on FSRS-6: the researchers' answer to the restated ask

Posted by Anthony 2026-12-07 ~02:00 UTC (verbatim below). Ask: [150-planner-certificates-on-fsrs6-ask.md](../150-planner-certificates-on-fsrs6-ask.md) as restated. Verifier: [150-planner-certificates-on-fsrs6-revised-verification.py](150-planner-certificates-on-fsrs6-revised-verification.py) (run 2026-12-07: PASS). Its constants (f = 0.001, C = 3650, c = 0.1542, w17·w18, D = 5) match the game's model. Used by the planner's rotation gain report (`game/src/core/course-schedule.ts`).

## 0. Answers

This resolves the revised ask with the floor \(f=S_{\min}=0.001\) and end-of-day practice. The previous argument based on an infinite lapse sequence no longer applies.

The answers now differ:

| Question | Answer |
|---|---|
| Q1: finite total expected deficit relative to \(H\) | **Impossible**, even for one unit initially fresh at the cap. Every policy has a strictly positive expected deficit rate. |
| Q1: H1/H2 day logs | Both total expected deficits, and both requested base-two logarithms, are \(+\infty\). |
| Q1: prefix continuation | The floor restores restart bounds for first hitting, but the cap is not absorbing. A prefix cannot remain locked at the cap, and finite hitting bounds do not bound the infinite-horizon deficit. |
| Q2: rotation | **Positive.** For \(D=5\), certify an average recall deficit at most \(0.001\) per unit per day for gaps \(2,\ldots,6\), and at most \(0.01\) for gaps \(2,\ldots,43\). The latter covers the prescribed rotations with \(P\le42\). |
| Q2: larger rotations | A positive floor-based gain bound is certified for **every finite \(P\)**. |
| Q3: first fresh-cap hitting time | **Positive.** An explicit rule has expected hitting time at most 207,913 days from any fresh legal learned state, or 207,914 days from empty, at fixed \(D=5\). These are conservative upper bounds. |
| Q3: total deficit relative to \(H\) | **Impossible to make finite**, including after first reaching the cap. |
| Q4 | Q1's impossibility holds uniformly over \(D\in[1,10]\). Rotation and first-cap certificates also hold uniformly, with the constants given below. |

No independence among different units is assumed. The specified retrieval probabilities are conditional probabilities given the history and the chosen actions. The given lesson probability is used directly.

The accompanying **verify_fsrs6_revised.py** checks the numerical claims by outward-rounded interval arithmetic over the full stated stability domain. Its complete run is in **FSRS6-revised-certificate-output.txt**.

## 1. Notation, exact integrals, and the clock

Use the constants in the ask, with their decimal inputs interpreted exactly:

\[
f=0.001,\quad C=3650,\quad c=0.1542,\quad
h=0.5425\cdot0.0912=0.049476,\quad \lambda=e^{-h}.
\]

For a unit fresh at stability \(s\), define its earned recall during \(j\) days and its deficit relative to perfect recall by

\[
I_j(s)=\int_0^jR(s,t)\,dt
=\frac{s}{F(1-c)}
\left[\left(1+\frac{Fj}{s}\right)^{1-c}-1\right],
\qquad d_j(s)=j-I_j(s).
\tag{1}
\]

Write \(G(s)=I_1(s)\) and \(r=R(C,1)\). A node whose unit set has size \(k\) has ceiling

\[
G_k=\frac{C}{F(1-ck)}
\left[\left(1+\frac FC\right)^{1-ck}-1\right].
\tag{2}
\]

If \(ck=1\), replace (2) by \((C/F)\log(1+F/C)\). For the fixed value \(c=771/5000\), no positive integer \(k\) has \(ck=1\).

On the revised clock, a unit fresh on a morning and practised that day is retrieved at age one, at the day's end. A \(j\)-day interval between practices gives retrieval age exactly \(j\). Equation (1) is the earnings over that interval before the terminal update.

For legal states \(f\le S\le C\), both updates preserve this interval:

- success is at least \(S\) and at most \(C\);
- lapse is at least \(f\) and at most \(S\), since \(f\le S\) and \(\lambda S<S\).

The floor \(f\) is therefore genuinely invariant. No larger floor is invariant under all positive-age retrieval outcomes: at \(S=s>f\), the lapse output is at most \(\max(f,\lambda s)<s\).

One sentence in §3 of the revised ask needs this qualification: a lapse is not strictly below \(S\) at \(S=f\); it equals \(f\). The old single-unit rule still fails at the lesson state \(S_0>f\), so replacing that rule remains necessary.

## 2. Q1: a uniform obstruction to finite total deficit

### 2.1 The one-unit counterexample

Take one node with one unit and \(B=8.5\). Its review costs 2 minutes, its lesson costs 8.5 minutes, and it is in regime H. Start even at the fully learned fresh cap.

A daily review now has success probability

\[
r=R(C,1)<1.
\]

On a lapse, the new stability is below \(C\). Skipping a review instead makes the unit older than fresh on the next morning. The following argument gives a positive lower bound that holds for every policy.

First define a uniform upper bound on the stability after any lapse:

\[
M=
1.4835\bigl((C+1)^{0.2629}-1\bigr)e^{1.6483}.
\tag{3}
\]

For every \(D\in[1,10]\), the long-term argument of the lapse minimum is at most \(M\): use \(D^{-0.0614}\le1\), \(S\le C\), and \(1-R\le1\). The verifier establishes \(f<M<C\). Thus the outer maximum with \(f\) still gives

\[
S_{\rm lapse}\le M<C.
\tag{4}
\]

Define the positive quantities

\[
\begin{aligned}
A&=G(C)-\int_1^2R(C,t)\,dt=2G(C)-I_2(C),\\
B&=(1-r)\,[G(C)-G(M)],\\
N&=G(C)-G(S_0),\\
\delta&=\min(A,B,N)>0.
\end{aligned}
\tag{5}
\]

Condition on the full history at the start of any day and on the selected action.

**If the unit is learned and is not practised that day,** its age on the following morning is at least one. Its following day's earnings are at most \(\int_1^2R(C,t)\,dt\), so its following day's deficit is at least \(A\).

**If it is practised,** the retrieval age at day's end is at least one. The lapse probability is at least \(1-r\). On a lapse, (4) bounds the following day's earnings by \(G(M)\). Other outcomes have nonnegative deficit. Its conditional expected following-day deficit is therefore at least \(B\).

**If the node is unlearned,** the next morning it is either still unlearned or newly initialized at \(S_0\). Its following-day earnings are at most \(G(S_0)\), giving deficit at least \(N\).

Let \(D_d\) denote day \(d\)'s deficit. These cases prove

\[
\mathbb E[D_{d+1}\mid\mathcal F_d]\ge\delta
\tag{6}
\]

for every policy, including randomized and adaptive policies. Fractional initial ages cause no exception, since end-of-day retrieval age is at least one.

Consequently, for every positive integer \(T\),

\[
\mathbb E\sum_{d=0}^{T-1}D_d\ge\delta(T-1).
\tag{7}
\]

Therefore

\[
\boxed{\mathbb E[\text{total deficit}]=+\infty},
\qquad
\boxed{g\le G(C)-\delta<G(C)}.
\tag{8}
\]

This is the smallest possible nonempty course. The result applies from every legal state, including the fresh cap and empty.

### 2.2 Certified numerical coefficient

The verifier produces the following outward enclosures:

| Quantity | Certified interval |
|---|---|
| \(1-r\) | \([0.000041409863661753,\ 0.000041409863661754]\) |
| \(M\) | \([58.922156595154,\ 58.922156595155]\) |
| \(A\) | \([0.000041403447141666,\ 0.000041403447141667]\) |
| \(\delta\) from (5) | \([5.1925682323\cdot10^{-8},\ 5.1925682324\cdot10^{-8}]\) |

In particular, the exact rational number \(5.19\cdot10^{-8}\) is a valid lower coefficient in (7). This coefficient is deliberately conservative; it is not an estimate of the optimal deficit rate.

A simpler proof can use \(S_{\rm lapse}\le\lambda C<C\) instead of (3), since \(f<\lambda C\). It certifies the weaker coefficient \(4.3\cdot10^{-11}\). The verifier checks both.

### 2.3 Every nonempty course

For node \(v\), let \(k_v=|K(v)|\), and apply the one-unit argument to its own new unit. For the other units,

\[
R(C,t)^{k_v-1}\ge r^{k_v-1}\qquad(0\le t\le1).
\]

In each of the three cases above, its node deficit is at least \(r^{k_v-1}\) times the corresponding single-unit gap. Thus

\[
\sigma=\delta\sum_v r^{k_v-1}>0
\tag{9}
\]

satisfies

\[
\boxed{
\mathbb E[\text{course deficit through day }T]\ge\sigma(T-1).
}
\tag{10}
\]

This uses only pointwise bounds on the product of recalls, not independence. It holds regardless of the player choices or the budget.

Hence, for every state of every nonempty course,

\[
\boxed{
\inf_\pi\mathbb E_x^\pi[\text{total deficit relative to }H]=+\infty.
}
\tag{11}
\]

Every individual policy has infinite expected deficit. The empty course has \(H=0\) and zero deficit.

No finite \(U(x)\) of the requested kind exists, irrespective of allowed running time. The finite lower bound permitted in Q1 remains available:

\[
L(x)=\sum_vG_vd_v/\rho.
\tag{12}
\]

It cannot be paired with a finite upper bound for midpoint scoring.

### 2.4 H1 and H2

| Course | \(H\), outward-rounded | Supplied \(L(\varnothing)\), outward-rounded | Total expected deficit | Requested \(\log_2\) bound |
|---|---|---|---|---|
| H1 | \([6.999689416837,\ 6.999689416838]\) | \([14.443708250113,\ 14.443708250114]\) | \(+\infty\) | \(+\infty\) |
| H2 | \([19.995652499864,\ 19.995652499865]\) | \([233.267317287046,\ 233.267317287047]\) | \(+\infty\) | \(+\infty\) |

The coefficients \(\sigma\) in (9) have enclosures

\[
\sigma_{\rm H1}\in[3.63462574,3.63462575]\cdot10^{-7},
\]
\[
\sigma_{\rm H2}\in[0.000001038105203,\ 0.000001038105204].
\]

### 2.5 The prefix continuation

The floor repairs the old restart premise for first-cap hitting. It does **not** repair the step that treats reaching the cap as the end of future deficit.

Every subsequent daily retrieval of a capped unit is at age one. It can lapse, so a topological prefix declared locked at the cap can cease to be capped. Therefore the prefix continuation's four constants do not carry over as a certificate of finite total deficit.

| Requested type of constant | Correct status |
|---|---|
| Per-two-day-frame deficit | The elementary bound \(2H\) is valid. |
| Mean first-cap frame count | Can be finite; Q3 below supplies finite first-hitting bounds. |
| Potential from a floor used to bound total deficit | No finite upper bound is possible, by (11). |
| Potential from a lesson used to bound total deficit | No finite upper bound is possible, by (11). |

In particular, the earlier answer's infinite first-cap hitting time must not be carried over to this revision. The new failure is persistent loss after reaching the cap.

## 3. Q2: positive rotation certificates

### 3.1 Conditional loss and an amortized interval inequality

Let \(S_+(s,j,D)\) and \(S_-(s,j,D)\) be the two specified stability updates at recall \(p=R(s,j)\). Define

\[
\Delta_j(s,D)
=p\log\frac{S_+(s,j,D)}s
+(1-p)\log\frac{S_-(s,j,D)}s.
\tag{13}
\]

This is the expected change in \(\log S\) at the interval's terminal retrieval.

The verifier certifies inequalities of the form

\[
\boxed{
d_j(s)-b\,\Delta_j(s,D)\le\alpha j
\quad\text{for every }s\in[f,C].
}
\tag{14}
\]

The following are exact rational choices of \(b\) and \(\alpha\):

| Difficulty range | Certified integer gaps \(j\) | \(b\) | \(\alpha\) |
|---|---:|---:|---:|
| Fixed \(D=5\), also valid for \(1\le D\le5\) | \(2,\ldots,6\) | 3.51 | 0.001 |
| Fixed \(D=5\), also valid for \(1\le D\le5\) | \(2,\ldots,43\) | 37.2 | 0.01 |
| Every \(D\in[1,10]\) | \(2,\ldots,6\) | 5.64 | 0.016 |

For the prescribed rotation, \(P\) equals twice the number of baskets and is even. The second certificate therefore covers every such rotation with **at most 21 baskets, \(P\le42\)**. Its inequality also covers an individual gap of 43 days. No assertion of optimality of this certificate family is needed.

Set

\[
V(s)=b\log(C/s).
\tag{15}
\]

Since \(0\le V(s)\le b\log(C/f)\), (14) is equivalent to

\[
d_j(s)\le
\alpha j+V(s)-\mathbb E[V(S')\mid s,j,D].
\tag{16}
\]

Summing over complete intervals, even with different permitted gaps, telescopes:

\[
\mathbb E\sum_{i=0}^{m-1}d_{j_i}(S_i)
\le
\alpha\sum_{i=0}^{m-1}j_i+V(S_0).
\tag{17}
\]

The same coefficient \(b\) is used for every gap in a certificate family. This is essential for the telescoping argument.

The quantity \(\alpha j\) is an **amortized** bound, with the potential correction in (16). It is not a bound on the isolated interval deficit from an arbitrary initial stability.

### 3.2 Outward-rounded interval table

The table gives two different quantities explicitly:

- The sharp maximum of the isolated conditional interval deficit is \(d_j(f)\), because \(d_j(s)\) decreases with \(s\).
- The last two columns are verified upper bounds for \(d_j-b\Delta_j\), valid on all of \([f,C]\), using the indicated common potential.

All displayed decimals in the table are rounded upward.

| Gap \(j\) | Sharp conditional deficit \(d_j(f)\): numerical upper endpoint | \(D=5,\ b=3.51\): upper bound on \(d_j-b\Delta_j\) | Every \(D\in[1,10],\ b=5.64\): upper bound on \(d_j-b\Delta_j\) |
|---:|---:|---:|---:|
| 2 | 1.266252193330 | 0.001898679913 | 0.031685501457 |
| 3 | 1.965740552922 | 0.002913407571 | 0.047119861628 |
| 4 | 2.680586878603 | 0.003971708063 | 0.063549313128 |
| 5 | 3.406335809360 | 0.004926136408 | 0.079116422138 |
| 6 | 4.140471748561 | 0.005949915331 | 0.095910677079 |

The first column of bounds is an enclosure of an exact maximum. The last two columns are conservative bounds obtained from the accepted interval cells; they are not claimed to equal the exact suprema. They respectively lie below the simpler exact rational bounds \(0.001j\) and \(0.016j\).

For every gap \(j=2,\ldots,43\), the second certificate family supplies the exact rational bound

\[
d_j(s)-37.2\,\Delta_j(s,5)\le j/100.
\tag{18}
\]

For this larger range, use the common coefficient \(b=37.2\) at every interval, including those with \(j\le6\). Equation (18) specifies every gap through that certificate's endpoint.

### 3.3 Initial potentials

The following are upward-rounded bounds on (15):

| Certificate family | \(V(f)\) | \(V(S_0)\) |
|---|---:|---:|
| \(D=5,\ P\le6,\ b=3.51\) | 53.036934416711 | 33.206485340647 |
| \(D=5,\ j\le43,\ b=37.2\) | 562.100843390783 | 351.931981388047 |
| Uniform \(D\in[1,10],\ P\le6,\ b=5.64\) | 85.221740772151 | 53.357429436253 |

These are rotation potentials for (16), not potentials bounding the infinite \(H\)-centered deficit of Q1.

For an arbitrary rotation start and a horizon \(T\), the initial and terminal incomplete intervals together cost at most \(2P\). Thus each unit satisfies

\[
\mathbb E[\text{deficit relative to perfect recall through }T]
\le
\alpha T+b\log(C/f)+2P.
\tag{19}
\]

### 3.4 Gain for the complete course

Pointwise,

\[
1-\prod_{u\in K(v)}R_u
\le\sum_{u\in K(v)}(1-R_u),
\qquad
1-\prod_{u\in K(v)}R_u\le1.
\tag{20}
\]

Applying (19), dividing by time, and using finiteness of the course yields

\[
\boxed{
g\ge n-\sum_v\min(1,\alpha k_v).
}
\tag{21}
\]

In particular:

\[
\boxed{
g\ge n-\frac1{1000}\sum_v\min(1000,k_v)
\quad(D=5,\ P\le6),
}
\tag{22}
\]

\[
\boxed{
g\ge n-\frac1{100}\sum_v\min(100,k_v)
\quad(D=5,\ P\le42),
}
\tag{23}
\]

and

\[
\boxed{
g\ge n-0.016\sum_v\min(62.5,k_v)
\quad(D\in[1,10],\ P\le6).
}
\tag{24}
\]

Thus Q2's original one-percent form is recovered for fixed \(D=5\), and extended to 21 baskets. For at most three baskets the certified coefficient improves to one tenth of one percent.

A unit appearing in several baskets is retrieved once per basket day and can have a shorter next interval. Every such interval is in the certified range. The proof does not multiply marginal success probabilities or assume independent units.

### 3.5 Every finite \(P\): the fallback

After the first complete rotation, each unit has \(S\ge f\) and age at most \(P\). Hence at every time,

\[
R_u\ge r_P:=R(f,P)>0.
\]

This gives

\[
\boxed{
g\ge\sum_v r_P^{k_v}>0
\quad\text{for every finite }P.
}
\tag{25}
\]

The corresponding isolated-interval deficit bound is exactly

\[
d_j(s)\le d_j(f)
=j-\frac{f}{F(1-c)}
\left[\left(1+\frac{Fj}{f}\right)^{1-c}-1\right],
\qquad 2\le j\le P.
\tag{26}
\]

This formula covers every finite integer gap, so there is no largest finite \(P\) for which a gain certificate is available.

Examples of outward enclosures are

\[
r_6\in[0.262256921342,0.262256921343],
\]
\[
r_{10}\in[0.242394317814,0.242394317815],
\]
\[
r_{42}\in[0.194277541330,0.194277541331],
\]
\[
r_{100}\in[0.169952901157,0.169952901158].
\]

When both (21) and (25) apply, combine them node by node:

\[
\boxed{
g\ge
\sum_v\max\{r_P^{k_v},\,1-\alpha k_v\}.
}
\tag{27}
\]

### 3.6 Acquisition and arbitrary initial states

Finite acquisition is needed to turn the learned-course rotation calculation into a continuation from a partially learned course.

Choose an eligible frontier node and offer only that node until its lesson succeeds, with one attempt per day. Then choose the next node. Every lesson fits because \(B\ge B_{\rm lesson}\).

The first attempt may have arbitrarily stale prerequisite units. If it fails, it still retrieves every prerequisite unit at that day's end. They are therefore fresh and at least \(f\) for the next morning. Every subsequent attempt has conditional success probability at least

\[
p=\rho R(f,1)^{k-1}>0.
\tag{28}
\]

With \(u\) unlearned nodes, this gives the computable bound

\[
\boxed{
\mathbb E[\tau_{\rm acquisition}]
\le A_{\rm acq}:=u(1+1/p).
}
\tag{29}
\]

For \(k=1\), use the sharper \(A_{\rm acq}=u/\rho\). Singleton offers handle the adversarial player's choices. As required for the lesson formula itself to be defined, a lesson's non-new units are already learned when it is offered.

For every horizon \(T\), a complete finite-horizon node bound is

\[
\boxed{
\mathbb E[\text{node \(v\)'s perfect-recall deficit through }T]
\le
\min\!\left\{
T,\,
\alpha k_vT+A_{\rm acq}
+k_v[b\log(C/f)+2P]
\right\}.
}
\tag{30}
\]

The finite terms vanish after division by \(T\), proving the gain results from every legal initial state.

### 3.7 Why the interval verification covers the continuum

For fixed gap \(j\) and difficulty \(D\), let

\[
p(s)=R(s,j),\quad
L_+(s)=\log(S_+(s,j,D)/s),\quad
L_-(s)=\log(S_-(s,j,D)/s).
\]

On \([f,C]\), \(p\) increases, \(d_j\) decreases, and both \(L_+\) and \(L_-\) decrease, with \(L_+\ge0\ge L_-\).

For success, this follows because both \(C/s\) and the uncapped success multiplier decrease with \(s\). For lapse, the ratios \(f/s\), \(\lambda\), and

\[
1.4835D^{-0.0614}
\frac{(1+s)^{0.2629}-1}{s}
e^{1.6483(1-R(s,j))}
\]

are nonincreasing. The secant slope \(((1+s)^{0.2629}-1)/s\) decreases because its numerator is a concave function vanishing at zero. Minima and maxima preserve this monotonicity.

Therefore, throughout any closed cell \([\ell,h]\),

\[
\Delta_j(s,D)\ge
p(\ell)L_+(h)+[1-p(\ell)]L_-(h).
\tag{31}
\]

The cell upper bound used by the program is

\[
d_j(\ell)
-b\{p(\ell)L_+(h)+[1-p(\ell)]L_-(h)\}.
\tag{32}
\]

It evaluates (32) outward and accepts a cell only if the upper endpoint is at most \(\alpha j\). Otherwise it splits the cell and checks both subintervals. The accepted cells cover all of \([f,C]\).

The three families above required respectively **92, 708, and 335 accepted cells**. These are proofs over real intervals, not sampled stability values.

Both updates are nonincreasing in \(D\), so \(\Delta_j(s,D)\ge\Delta_j(s,10)\) for \(D\in[1,10]\). This proves the uniform certificate from the \(D=10\) interval checks.

## 4. Q3: a certified finite first-cap rule

### 4.1 The rule

For fixed \(D=5\), use \(\eta=1\). For uniform coverage of \(D\in[1,10]\), use \(\eta=2\).

Starting fresh at stability \(s<C\), schedule the next review after

\[
a=\lceil\eta s\rceil
\tag{33}
\]

days. Recompute the interval after each retrieval. Stop the hitting-time calculation at the first fresh cap.

For a learned state of arbitrary age, first review at the end of the current day. Either the fresh cap is reached or the unit becomes fresh in \([f,C]\), after one day.

From empty, attempt the one-unit lesson daily until it succeeds, then follow (33). Each scheduled review costs 2 minutes; each lesson attempt costs 8.5 minutes. They fit the question's budgets.

### 4.2 Lower trajectory on successive successes

Let \(D_{\max}=5\) or \(10\) according to the desired difficulty coverage, and put

\[
\alpha_s=0.1666,\qquad
r_\eta=(1+F\eta)^{-c},
\]

\[
A_\eta
=e^{1.8722}(11-D_{\max})
\left(e^{0.796(1-r_\eta)}-1\right)>0.
\tag{34}
\]

Since \(a\ge\eta s\), recall at the scheduled retrieval is at most \(r_\eta\). A success therefore satisfies

\[
S'\ge \min(C,s+A_\eta s^{1-\alpha_s}).
\tag{35}
\]

The lower update on the right increases with \(s\), because \(1-\alpha_s>0\).

Compute

\[
x_0=f,\qquad
x_{i+1}=\min(C,x_i+A_\eta x_i^{1-\alpha_s}),
\tag{36}
\]

until \(x_J=C\). Along successive successes from any fresh \(s\ge f\), the actual pre-review stability is at least \(x_i\).

Moreover,

\[
\frac{\lceil\eta s\rceil}{s}
\le\eta+\frac1s
\le\eta+\frac1{x_i}.
\]

Thus its success probability is at least

\[
p_i=\left(1+F\left(\eta+\frac1{x_i}\right)\right)^{-c}.
\tag{37}
\]

Set

\[
q=\prod_{i=0}^{J-1}p_i>0.
\tag{38}
\]

The probability of reaching the cap before the next lapse is at least \(q\).

### 4.3 A bounded-duration attempt and restart proof

Call the reviews up to the first lapse or the cap one attempt; this is a grouping for the proof and requires no extra action.

Let

\[
b_\eta=A_\eta C^{-\alpha_s},\qquad g_\eta=1+b_\eta>1.
\]

Before cap, consecutive successful stabilities grow by at least \(g_\eta\). Reading the pre-review stabilities backwards from the last one, which is below \(C\), gives

\[
\sum_{\text{reviews in one attempt}}S
<
\frac{Cg_\eta}{g_\eta-1}.
\]

There are at most \(J\) reviews. Since \(\lceil\eta S\rceil\le\eta S+1\), every attempt lasts at most

\[
T_\eta=
\left\lceil
\eta C\frac{1+b_\eta}{b_\eta}+J
\right\rceil
\tag{39}
\]

days.

After a failed attempt, the lapse floor gives another fresh state in \([f,C]\). Every subsequent attempt has conditional success probability at least \(q\). The expected number of attempts is at most \(1/q\), so

\[
\boxed{
\mathbb E[\tau_C]\le U_{\rm hit}:=T_\eta/q.
}
\tag{40}
\]

This proof uses a monotone lower update, not an unproved monotonicity claim about the exact FSRS success map.

### 4.4 Certified numbers

| Difficulty coverage | \(\eta\) | \(J\) | \(T_\eta\) | Outward enclosure of \(q\) | Outward enclosure of \(T_\eta/q\), days |
|---|---:|---:|---:|---|---|
| \(D=5\) | 1 | 12 | 8,091 | \([0.038915383538624127,\ 0.038915383538624128]\) | \([207912.636707,\ 207912.636708]\) |
| Every \(D\in[1,10]\) | 2 | 32 | 41,065 | \([0.000208049172283481,\ 0.000208049172283482]\) | \([197381222.666178,\ 197381222.666179]\) |

Consequently, valid integer upper bounds are:

| Initial condition | Fixed \(D=5\) | Every \(D\in[1,10]\) |
|---|---:|---:|
| Fresh learned \(f\le S<C\) | 207,913 days | 197,381,223 days |
| Learned \(f\le S\le C\), arbitrary nonnegative age | 207,914 days | 197,381,224 days |
| Empty | 207,914 days | 197,381,224 days |
| Already fresh at \(C\) | 0 exactly | 0 exactly |

From empty the added expectation is \(1/\rho=10/9\), not an additional full restart block. The table rounds \(T_\eta/q+10/9\) upward.

These are certified upper bounds, not estimates of the actual expected times. Their analytic slack is not claimed to be small.

### 4.5 Literal positive inputs outside the capped state interval

The model's legal learned states satisfy \(f\le S\le C\). The requested phrase “any \(S>0\)” can also be covered literally by an explicit normalization rule, without assigning a different initial stability.

**If \(0<S<f\),** review daily until entering \([f,C]\). At each such retrieval the lapse probability is at least \(1-R(f,1)\), and a lapse sets stability to \(f\). A success may also enter the legal interval. Therefore the expected normalization time is at most

\[
\frac1{1-R(f,1)}
\in[1.528279535710,\ 1.528279535711]<1.529.
\tag{41}
\]

**If \(S>C\),** apply the displayed update formulas while reviewing daily until entering \([f,C]\). A success clamps stability to \(C\). After the first review, every further review that is still above the cap has age one and success probability at least \(R(C,1)=r\). A lapse may also enter the legal interval. Thus the expected normalization time, including arbitrary initial age, is at most

\[
1+1/r<2.001.
\tag{42}
\]

Adding these normalization bounds to (40) gives a bound for every literal positive input:

\[
\mathbb E[\tau_C]\le207915\text{ days}\quad(D=5),
\]

\[
\mathbb E[\tau_C]\le197381225\text{ days}\quad(D\in[1,10]).
\tag{43}
\]

### 4.6 A simpler daily-review alternative

The verifier also checks a rule that simply reviews every day until the first cap.

With

\[
s_0=f,\quad s_{i+1}=\min(2s_i,C),
\]
\[
b_i=e^{1.8722}(11-D_{\max})s_{i+1}^{-0.1666}
\left(e^{0.796(1-R(s_{i+1},1))}-1\right),
\]
\[
j_i=\left\lceil\frac{\log(s_{i+1}/s_i)}{\log(1+b_i)}\right\rceil,
\quad M_{\rm day}=\sum_i j_i,
\quad q_{\rm day}=\prod_iR(s_i,1)^{j_i},
\tag{44}
\]

an all-success block reaches the cap. Every failed block ends fresh with the same floor \(f\), so

\[
\mathbb E[\tau_C]\le M_{\rm day}/q_{\rm day}.
\tag{45}
\]

The verified values are

| Difficulty coverage | \(M_{\rm day}\) | Outward enclosure of \(q_{\rm day}\) | \(M_{\rm day}/q_{\rm day}\), outward-rounded days |
|---|---:|---|---|
| \(D=5\) | 3,709 | \([0.000669216189027414,\ 0.000669216189027415]\) | \([5542304.655525,\ 5542304.655526]\) |
| Every \(D\in[1,10]\) | 22,150 | \([0.000001420764461413,\ 0.000001420764461414]\) | \([15590198517.464868,\ 15590198517.464869]\) |

This proves directly that the restored floor repairs the first-hitting restart argument. Rule (33) has the smaller certified bounds above.

### 4.7 Deficit before and after the cap

The expected deficit accumulated **up to first hitting** is finite and at most

\[
G(C)\,\mathbb E[\tau_C].
\tag{46}
\]

The **total** expected deficit over the infinite continuation is \(+\infty\) for every rule, by Q1's one-unit counterexample. There is no finite answer to that part of Q3.

At a fresh cap the hitting time is zero, but its infinite-horizon total deficit is still infinite. These quantities answer different parts of the question.

## 5. Q4: difficulty updates

Every proof above remains valid when each unit's difficulty changes according to the stated clamped update:

- The floor is preserved for every \(D\in[1,10]\).
- Q1 uses the worst-case lapse upper bound at \(D=1\).
- Q2 uses monotonicity in \(D\) and verifies the uniform certificate at \(D=10\).
- Q3 uses \(11-D\ge1\), equivalent to \(D_{\max}=10\), for its lower success growth.
- The success probabilities and the initialization \(S_0\) used here do not depend on \(D\).

The proofs actually cover every adapted difficulty sequence in \([1,10]\), which includes the particular formula in Q4. They do not require an assumption about the distribution of ratings.

The uniform results are therefore:

1. Infinite total deficit relative to \(H\) for every nonempty course.
2. Rotation bound (24) for \(P\le6\), and fallback (25) for every finite \(P\).
3. First-cap bounds in the right-hand column of the Q3 tables.

There is no positive Q1 total-deficit guarantee to preserve by changing difficulty.

## 6. Reproduction, computational cost, and numerical error

Run:

    python3 verify_fsrs6_revised.py

Python 3.10 or later and its standard library suffice. The program performs no simulation and uses no fitted parameters.

The verifier uses exact construction of decimal inputs, 90-digit directed arithmetic, outward exponential/logarithm endpoints, and powers computed by \(\exp(y\log x)\). The exponential and logarithm enclosures use Python Decimal's documented correctly rounded results expanded to their adjacent representable numbers; see the [Decimal documentation](https://docs.python.org/3.14/library/decimal.html).

The program checks:

- the positive deficit-rate coefficients and H1/H2 values;
- the floor and literal-input normalization bounds;
- each growth stage and each adaptive lower-success trajectory;
- the resulting probability products and hitting-time upper bounds;
- all real stability values in every rotation certificate cell;
- the exact range of integer gaps in each family;
- the displayed rotation potentials, isolated-interval bounds, and fallback recalls.

Its successful final line is:

    PASS: all outward-rounded numerical, stage, and continuum-cell certificates

### Exactness and error

- The infinite total deficits and the impossibility statements are exact analytic conclusions.
- Equations (1), (2), and (26) are exact formulas; \(d_j(f)\) is the exact conditional maximum on \([f,C]\).
- The rational coefficients \(b,\alpha\) are exact certificate choices, not empirical fits.
- The displayed interval endpoints enclose the specified formulas or conservative certificate bounds. Their numerical error is bounded by the full displayed interval width.
- A table giving only an upper endpoint explicitly rounds upward.
- The first-hitting bounds and the gain bounds are inequalities, not estimates of their respective optimal values. No approximation error relative to the unknown optimum is asserted.
- The geometric-trial arguments account for arbitrarily many failed attempts; they do not truncate the stochastic process.

The rotation checks are fixed precomputations independent of the course: 92, 708, or 335 accepted real intervals for the displayed families. The first-cap adaptive constants use 12 or 32 lower-trajectory steps; the daily alternatives use 22 doubling stages.

Once those constants are available, gain bounds are computed from the closure sizes. The floor powers \(r_P^k\) can be tabulated by successive multiplication for \(k=0,\ldots,k_{\max}\). This takes \(O(n+k_{\max})\) fixed-precision arithmetic operations after obtaining the sizes, hence \(O(\sum_v|K(v)|)\). State-dependent potentials need one logarithm per learned unit. For Q1, no finite upper bound exists; increasing the allowed computational factor cannot change that fact.

## 7. Consequences for the planner

| Feature in §6 of the ask | Certified consequence |
|---|---|
| Regime-H undiscounted midpoint score | A finite interval \([L,U]\) is unavailable for every nonempty course under this \(H\)-centered deficit. |
| H1/H2 day log | Both requested total-deficit logarithms are \(+\infty\). |
| Rotation gain report, fixed \(D=5\) | Use (22) for at most three baskets; use (23) for at most 21 baskets; combine with (25) where helpful. |
| Rotation gain report, variable difficulty | Use (24) for at most three baskets and (25) for every finite number of baskets. |
| One-unit policy | Rule (33) has the first-cap bounds in Q3. Its total infinite-horizon \(H\)-centered deficit is not finite. |
| Prefix continuation | Reaching the cap cannot be treated as entering a state of zero future deficit. |

The use of \(H\) is decisive. This answer concerns exactly the total deficit defined in the ask. It does not claim that bias centered on a lower achievable optimal gain must also be infinite.

**Completion status:** Q1 is resolved by a smallest-course impossibility proof; Q2 has continuum-verified interval and gain certificates, including all finite rotations; Q3 has a complete finite first-cap rule and an impossibility proof for its total-deficit requirement; Q4 is covered uniformly with explicit constants.
