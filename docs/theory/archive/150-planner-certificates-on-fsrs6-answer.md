# 150. Planner certificates on FSRS-6: the researchers' answer

Posted by Anthony 2026-12-07 00:57 UTC (verbatim below). Ask: [150-planner-certificates-on-fsrs6-ask.md](../150-planner-certificates-on-fsrs6-ask.md). Verifier: [150-planner-certificates-on-fsrs6-verification.py](150-planner-certificates-on-fsrs6-verification.py) (run 2026-12-07: PASS).

---

# Resolution of note 150: the planner's certificates on FSRS-6

## Result

**The requested positive conclusions in Q1–Q3 are false for the model stated in the note. The failure persists uniformly under Q4's difficulty updates.**

The counterexample for Q1 and Q3 has one node and one unit, initialized by an ordinary successful lesson. No admissible policy has finite expected time to a fresh cap from this state. Every policy has infinite expected total deficit relative to the specified ceiling.

For Q2 the conclusion is stronger: every fixed finite rotation has **long-run expected gain exactly zero**. No strictly positive stability floor is maintained.

These conclusions concern the precise equations and clock in §1. They do not assume a positive lower clamp on stability, a separate relearning action for an already learned unit, or repeated same-day stability growth after initial acquisition. None of those actions is supplied by that model.

| Question | Resolution |
|---|---|
| Q1: finite continuation and computable finite upper bound | Impossible. The one-unit lesson state is a counterexample to every policy. |
| Q1: lower bound | The lower bound permitted in the note remains available. It cannot give a finite scoring interval because the upper endpoint is infinite. |
| Q1: H1 and H2 day-log bounds | Total expected deficit is \(+\infty\) for both courses from empty; its base-two logarithm is \(+\infty\). |
| Q1: prefix constants | No finite mean frame count or finite initial expected-completion potential exists from a lesson or a positive floor below the cap. |
| Q2: rotation | Gain is exactly \(0\) for every finite \(P\). Sharp state-independent interval-deficit suprema are given below, including \(j=2,\ldots,6\). |
| Q3: finite expected time and total deficit | Impossible from every fresh learned \(0<S<C\), and from empty. The already fresh cap is the trivial exception. |
| Q4: uniformity over difficulty | Every negative result holds uniformly for any adapted sequence \(D\in[1,10]\). |

The accompanying program, **verify_fsrs6.py**, checks the numerical claims using outward-rounded interval arithmetic. The conclusions \(+\infty\) and \(0\) are proved analytically below; they are not simulation estimates.

## 1. The three properties responsible for the failure

Write

\[
c=\frac{771}{5000}=0.1542,\qquad
h=0.5425\cdot0.0912=0.049476,\qquad
\lambda=e^{-h},\qquad z=\lambda^c.
\]

The model has the following properties.

1. **Every lapse strictly contracts stability:**
   \[
   S_{\rm lapse}\le \lambda S,\qquad 0<\lambda<1.
   \tag{1}
   \]
   This follows from the first argument of the minimum in the lapse formula. The other argument can only strengthen the inequality.

2. **An age-zero retrieval cannot increase stability.** Its success probability is \(R(S,0)=1\). In the success formula,
   \[
   e^{0.796(1-R)}-1=0,
   \]
   so \(S_{\rm success}=S\) for \(S\le C\).

3. **After a reset, any positive retrieval age is at least one day.** A day's update becomes effective the next morning at age zero. Reviewing on that morning is an age-zero retrieval. To obtain positive age, the scheduler must let at least one whole day pass.

Thus daily age-zero reviews can preserve a stability, but they cannot repair a low stability. Any opportunity to increase stability requires a positive-age retrieval, which has a positive lapse probability.

For rotation, two calendar days between reviews correspond to retrieval age one under the delayed-update clock. All arguments below use the lower bound “age at least one”; they do not confuse the calendar review gap with retrieval age.

As usual for the given stochastic state model, its stated success probability is the conditional probability given the history and chosen action. No independence between different units is needed.

## 2. A positive probability of no further positive-age success

### Lemma 1

Start a unit at fresh stability \(s\), where \(0<s\le C\). For every admissible policy, including an adaptive or randomized policy,

\[
\Pr(\text{every future positive-age retrieval lapses})\ge q(s)>0,
\tag{2}
\]

where

\[
r_m(s)=R(s\lambda^m,1),\qquad
q(s)=\prod_{m=0}^{\infty}(1-r_m(s)).
\tag{3}
\]

“Every future positive-age retrieval lapses” permits finitely many such retrievals, including none. A policy that stops making them does not invalidate the event.

### Proof

After \(m\) positive-age lapses and no positive-age success, (1) and the age-zero no-growth property give

\[
S\le s\lambda^m.
\]

Recall increases with stability and decreases with age. Therefore the success probability at the next positive-age retrieval, if it is made, is at most \(r_m(s)\).

For every \(m\),

\[
0<r_m(s)<1
\]

and

\[
\begin{aligned}
r_m(s)
&=\left(1+\frac{F}{s\lambda^m}\right)^{-c}\\
&\le \left(\frac{s}{F}\right)^c\lambda^{cm}.
\end{aligned}
\tag{4}
\]

Consequently,

\[
\sum_{m=0}^{\infty}r_m(s)
\le \frac{(s/F)^c}{1-z}<\infty.
\tag{5}
\]

To see explicitly that the infinite product is positive, choose \(M\) so that \(r_m(s)\le1/2\) for \(m\ge M\). Since

\[
\log(1-x)\ge-2x\qquad(0\le x\le1/2),
\]

the logarithm of the product's tail is bounded below by a finite number. Its finite initial product is strictly positive.

The conditional probability of surviving each next positive-age retrieval without a success is at least \(1-r_m(s)\). Multiplication over finite numbers of attempts, followed by the decreasing-event limit, proves (2). If a next attempt is never made, survival without success has probability one on that branch. This also handles policies that stop and policies whose decisions depend on the other units. \(\square\)

### A finite formula with a rigorous tail error

Let

\[
A(s)=(s/F)^c,\qquad
v_M=A(s)z^M<1,
\]

and define

\[
Q_M(s)=\sum_{m=0}^{M-1}\log(1-r_m(s)).
\]

For \(m=M+k\), (4) gives \(r_m(s)\le v_Mz^k\le v_M\). Using

\[
-\log(1-x)\le\frac{x}{1-v_M}\qquad(0\le x\le v_M)
\]

yields the two-sided enclosure

\[
\boxed{
Q_M(s)-\frac{v_M}{(1-v_M)(1-z)}
\ \le\ \log q(s)\ \le\ Q_M(s).
}
\tag{6}
\]

This is a finite computation for every \(s>0\); it includes the omitted infinite tail. Increasing \(M\) reduces that tail bound to zero.

The product \(q(s)\) is a **comparison lower bound** on the policy's probability in (2). It is not asserted to equal that probability. In particular, the long-term argument of the lapse minimum can make actual stabilities fall faster than \(s\lambda^m\).

## 3. Numerical certificates

All model decimals are treated as exact decimal inputs. The initialization is evaluated from \(0.212\) and the two specified same-day Good multipliers, rather than substituting the rounded number \(0.28421\).

The following intervals are rounded outward:

| Quantity | Certified interval |
|---|---|
| \(F\) | \([0.980346494413480,\ 0.980346494413481]\) |
| \(\lambda\) | \([0.951727999334350,\ 0.951727999334351]\) |
| \(1-z\) | \([0.007600170728024,\ 0.007600170728025]\) |
| \(S_0\) | \([0.284206359275894,\ 0.284206359275895]\) |
| \(G_1(C)\) | \([0.999979293998542,\ 0.999979293998543]\) |
| \(G_1(S_0)\) | \([0.868737096476888,\ 0.868737096476889]\) |
| \(G_1(C)-G_1(S_0)\) | \([0.131242197521654,\ 0.131242197521655]\) |
| \(\log_2 q(S_0)\) | \([-211.343450944057,\ -211.343450944052]\) |
| \(\log_2 q(C)\) | \([-1734.641387211280,\ -1734.641387211261]\) |

Here

\[
G_1(s)=\int_0^1 R(s,t)\,dt
=\frac{s}{F(1-c)}
\left[\left(1+\frac{F}{s}\right)^{1-c}-1\right].
\tag{7}
\]

The comparison-product intervals use \(M=4096\) in (6). Both interval arithmetic error and the omitted tail are included in the displayed bounds.

Convenient consequences are

\[
\boxed{q(S_0)>2^{-212}},\qquad
\boxed{q(C)>2^{-1735}},\qquad
\boxed{G_1(C)-G_1(S_0)>0.13}.
\tag{8}
\]

These small probabilities are sufficient for statements about infinite expected total deficit. They do not estimate a practical failure rate over a finite study period.

## 4. Q1: finite regime-H continuation is impossible

### The smallest counterexample

Use one node \(v\), one unit \(u\), \(K(v)=\{u\}\), and budget \(B=8.5\). Then

\[
B_{\rm hold}=2,\qquad B_{\rm lesson}=8.5,
\]

so this is regime H. Begin immediately after a successful lesson: the unit has \(S=S_0<C\) and age zero.

Let \(E\) be the event in Lemma 1. On \(E\), stability never exceeds \(S_0\). Every complete day earns at most \(G_1(S_0)\), because the morning age is nonnegative and there is no within-day reset. Thus, for every positive integer \(T\) and every policy,

\[
\begin{aligned}
\mathbb E\!\left[
\sum_{d=0}^{T-1}
(\text{ceiling}-\text{day \(d\)'s earnings})
\right]
&\ge q(S_0)\,[G_1(C)-G_1(S_0)]T\\
&>0.13\,2^{-212}T.
\end{aligned}
\tag{9}
\]

Taking \(T\to\infty\), using nonnegativity of daily deficits, gives

\[
\boxed{\mathbb E[\text{total deficit}]=+\infty.}
\tag{10}
\]

The statement quantifies over **every** policy, rather than only the training policy in the note. Additional budget cannot remove it.

The same inequality gives

\[
g\le G_1(C)-q(S_0)[G_1(C)-G_1(S_0)]<G_1(C).
\tag{11}
\]

Thus the obstruction is also a strict gap in expected long-run gain. It is not merely an infinite expected transient before an otherwise attainable ceiling.

### From empty

Let \(\tau\) be the first successful lesson. If \(\Pr(\tau=\infty)>0\), the node earns nothing forever on that event, already implying (10). Otherwise \(\tau<\infty\) almost surely, and the state after the lesson is the fresh \(S_0\) state above. Conditional on the history at \(\tau\), Lemma 1 applies with the same positive lower bound.

More generally, if both alternatives have positive probability, either gives a positive probability of infinite realized deficit. Hence the total expected deficit from empty is infinite under every policy.

### Exact classification of regime-H states

For the capped state space \(0<S_u\le C\), let

\[
\mathcal A=\{x:\text{every node is learned, and every unit has }S_u=C,\ a_u=0\}.
\]

Then the infimum over policies of expected total deficit relative to \(H\) is exactly

\[
\boxed{
V_H(x)=
\begin{cases}
0,&x\in\mathcal A,\\
+\infty,&x\notin\mathcal A.
\end{cases}}
\tag{12}
\]

Moreover, outside \(\mathcal A\), every policy has infinite expected total deficit.

For \(x\in\mathcal A\), daily reviews of all maximal nodes fit regime H. Every retrieval has age zero, succeeds surely, and leaves stability \(C\). Each day's earnings equal \(H\).

For other states, there are three cases.

**A learned unit has \(s<C\).** For any node \(v\) whose unit set includes it, define

\[
\delta_v(s)
=G_v-\int_0^1 R(s,t)R(C,t)^{|K(v)|-1}\,dt>0.
\tag{13}
\]

The strict inequality holds pointwise for \(t>0\). On the no-positive-age-success event, every day that \(v\) is learned loses at least \(\delta_v(s)\). In particular, the node that introduced the already learned unit is learned.

**A learned unit has \(S=C\), but positive age.** If the policy never retrieves it again, its recall tends to zero. Otherwise its first positive-age retrieval has a positive lapse probability. Conditional on that lapse, its stability is at most \(\lambda C<C\), and Lemma 1 supplies a positive probability of never increasing it again. In either case there is a positive probability of infinite deficit.

**Some node is unlearned.** It either stays unlearned forever with positive probability or is eventually introduced at \(S_0<C\). Apply the preceding acquisition argument to its new unit and the strict gap (13) for its introducing node.

**Fractional initial ages.** If an initial age \(a\) lies in \((0,1)\), an immediate first-morning retrieval has lapse probability \(1-R(S,a)>0\). After this lapse the new state is fresh, so the lemma applies. If that first morning is skipped, the next positive retrieval age exceeds one. Therefore the fractional-age allowance in Q1 does not remove any of these counterexamples.

Equation (12) resolves the requested finite-bound existence question completely. No computational running-time allowance can produce the requested finite \(U(x)\) at a state whose expected deficit is infinite under every policy.

### The supplied lower bound

The lower bound explicitly permitted in Q1 is

\[
L(x)=\sum_v G_v\,d_v/\rho.
\tag{14}
\]

It remains a lower bound; it is not an upper estimate or an equality for the deficit. In particular, a finite value of (14) is compatible with (10). The proposed midpoint score of \([L,U]\) is unavailable when \(U=+\infty\).

### H1 and H2

Both courses have an initial unit introduced below the cap. The preceding argument applies to that unit regardless of other lessons, reviews, budget slack, or player choices.

| Course | \(H\), outward-rounded | Supplied \(L(\varnothing)\), outward-rounded | Every policy's total expected deficit from empty | Requested base-two day-log |
|---|---|---|---|---|
| H1 | \([6.999689416837,\ 6.999689416838]\) | \([14.443708250113,\ 14.443708250114]\) | \(+\infty\) | \(+\infty\) |
| H2 | \([19.995652499864,\ 19.995652499865]\) | \([233.267317287046,\ 233.267317287047]\) | \(+\infty\) | \(+\infty\) |

The finite entries use the exact antiderivative

\[
G_k=\frac{C}{F(1-ck)}
\left[\left(1+\frac FC\right)^{1-ck}-1\right],
\tag{15}
\]

with the usual logarithmic expression if \(ck=1\). No integer closure size in these courses has \(ck=1\).

### The prefix continuation

The missing step cannot be repaired by a different finite constant.

| Requested constant | Status under the stated model |
|---|---|
| Per-frame deficit | A two-day frame has the elementary bound \(2H\). This local bound says nothing about finite completion. |
| Mean frames to extend a prefix to the cap | Infinite from a fresh lesson stability, or from any fresh \(s<C\), because completion has probability less than one. |
| Initial expected-completion potential from a positive floor below \(C\) | No finite upper bound is possible. Such a floor is not invariant, and the hitting time has infinite expectation. |
| Initial expected-completion potential from a lesson | No finite upper bound is possible, by (9)–(10) and the hitting-time result below. |

The old restart argument required a failed block to leave a state with the same positive floor and hence the same positive lower bound on success in each subsequent block. In this model failures can lower stability without bound. Their successive success probabilities are summable, and an infinite sequence of failures has positive probability. Maintaining a prefix already at the fresh cap does not make extending that prefix certain.

## 5. Q2: the exact long-run gain of rotation is zero

### Lemma 2: finitely many positive-age successes

Because \(s\le C\) and \(R\) increases with stability, \(q(s)\ge q(C)\). Therefore, after any positive-age success, the conditional probability of no further positive-age success is at least

\[
\varepsilon=q(C)>2^{-1735}.
\tag{16}
\]

Let \(N\) count positive-age successes after a fresh starting state. The conditional bound at each successive success gives

\[
\Pr(N\ge m)\le(1-\varepsilon)^m,\qquad m=0,1,\ldots.
\tag{17}
\]

If the starting state permits a single fractional-age retrieval, discard that one initial retrieval; the same bound then applies. In particular,

\[
N<\infty\quad\text{almost surely}.
\tag{18}
\]

The statement concerns positive-age successes; a policy may perform infinitely many age-zero successes, which do not increase stability.

### Apply the lemma to rotation

A fixed rotation retrieves each unit indefinitely, with positive ages and bounded calendar review gaps. By (18), almost surely each unit has no further positive-age successes after some finite time. Every later retrieval lapses, so after \(m\) later reviews,

\[
S\le C\lambda^m\longrightarrow0.
\tag{19}
\]

For a stability \(s\) held from an effective reset morning to the next one, a calendar interval of \(j\) days earns exactly

\[
I_j(s)=\int_0^j R(s,t)\,dt
=\frac{s}{F(1-c)}
\left[\left(1+\frac{Fj}{s}\right)^{1-c}-1\right].
\tag{20}
\]

For every finite \(j\), \(I_j(s)\to0\) as \(s\downarrow0\). For example, a useful explicit upper bound is

\[
I_j(s)\le
\left(\frac{s}{F}\right)^c\frac{j^{1-c}}{1-c},
\tag{21}
\]

obtained by integrating \(R(s,t)\le(s/(Ft))^c\) for \(t>0\). Integrability at zero uses \(c<1\).

Once (19) holds, the integrated recall over each subsequent day tends to zero. A node's score is at most the recall of any chosen unit in its unit set. There are finitely many units and nodes, so daily course earnings tend to zero almost surely. They are bounded by \(n\). Bounded convergence, followed by averaging over days, gives

\[
\boxed{g_{\rm rotation}=0}
\tag{22}
\]

for every nonempty finite course and every fixed finite rotation with gaps at least two calendar days. This includes every \(P\ge2\) in the question.

The bound in (16) is very conservative, so (22) supplies no claim about how quickly an implementation exhibits this behavior. It is an exact statement about the infinite-horizon objective in the note.

### No positive floor

At \(S=f>0\), a positive-age lapse has positive probability and gives

\[
S_{\rm new}\le\lambda f<f.
\]

Thus no \(f>0\) is invariant under the lapse rule. From any larger stability, a sufficiently long finite sequence of lapses crosses \(f\), and that finite sequence has positive probability.

The preserved statement is only

\[
S>0\text{ at every finite time}.
\]

The infimum of possible stabilities is zero, not an attained positive-time state. Under rotation each unit's stability converges to zero almost surely. A daily age-zero policy can instead preserve a positive stability indefinitely.

### Sharp per-interval deficit bounds

For an interval with post-update stability \(s>0\), the deficit relative to perfect recall is exactly

\[
j-I_j(s).
\tag{23}
\]

Its supremum over \(s>0\) is \(j\). This supremum is approached as \(s\downarrow0\) and is not attained at a finite positive stability.

If deficit is instead centered on the single-unit daily ceiling from the note, it is exactly

\[
jG_1(C)-I_j(s),
\tag{24}
\]

whose supremum is \(jG_1(C)\).

| Calendar interval \(j\) | Sharp uniform upper bound relative to perfect recall | Outward enclosure of sharp upper bound relative to the daily cap ceiling |
|---:|---:|---|
| 2 | 2 exactly | \([1.999958587997,\ 1.999958587998]\) |
| 3 | 3 exactly | \([2.999937881995,\ 2.999937881996]\) |
| 4 | 4 exactly | \([3.999917175994,\ 3.999917175995]\) |
| 5 | 5 exactly | \([4.999896469992,\ 4.999896469993]\) |
| 6 | 6 exactly | \([5.999875763991,\ 5.999875763992]\) |

The right endpoint is a certified numerical upper bound. The second column has zero numerical error. These formulas apply to every finite \(P\), so there is no largest finite \(P\) for these sharp bounds. What fails for every such \(P\) is a certificate implying strictly positive long-run gain.

Along rotation, expected interval deficits approach these suprema. Consequently a finite transient allowance cannot convert them into a positive long-run gain bound.

The claimed fallback inequality \(R(1/20,P)\ge1/(1+3P)\) only applies if stability is at least \(1/20\). This model does not preserve that premise, and (22) rules out the proposed positive fallback gain as well.

### Smallest regime-L counterexample under the written axioms

The note explicitly imposes

\[
w\text{ predecessor of }v\ \Longrightarrow\ K(w)\subseteq K(v).
\]

It does not impose the converse implication or require every non-new unit in \(K(v)\) to come from a graph ancestor. Under precisely these written axioms, the smallest regime-L example has four nodes.

Take an edgeless DAG on \(v_1,\ldots,v_4\), with distinct new units \(u_1,\ldots,u_4\), and

\[
K(v_i)=\{u_1,\ldots,u_i\}.
\]

An all-learned state is reachable by successful singleton offers in the order \(v_1,v_2,v_3,v_4\); this finite sequence has positive probability, and each lesson retrieves only already learned units. All four nodes are graph-maximal. Their review costs are \(2,2.5,3,3.5\), so

\[
B_{\rm lesson}=10,\quad B=10,\quad B_{\rm hold}=11.
\]

Greedy packing in that order gives baskets \(\{v_1,v_2,v_3\}\) and \(\{v_4\}\), of costs \(7.5\) and \(3.5\). Thus \(P=4\).

The proposed old guarantee would be

\[
4-\frac{1+2+3+4}{100}=3.9.
\]

Actual rotation gain is zero.

Minimality follows without any additional graph assumption: for \(n\le3\) and \(k\le n\),

\[
B_{\rm hold}\le n(1.5+0.5k)<8+0.5k=B_{\rm lesson}.
\]

Therefore regime L is empty for \(n\le3\).

### If containment is intended to require graph ancestry

If the intended extra requirement is that \(K(v)\) consists of the units introduced by \(v\) and its ancestors, the smallest example instead has **five independent singleton nodes**. Take \(B=8.5\), so

\[
B_{\rm lesson}=8.5,\quad B_{\rm hold}=10.
\]

The baskets have four nodes and one node; \(P=4\). The proposed guarantee is \(4.95\), whereas actual gain is zero.

To prove minimality for this stronger interpretation, let \(m\) be the number of maximal nodes. A maximal node cannot have another maximal node as an ancestor, so its unit set has size at most \(n-m+1\). Hence

\[
B_{\rm hold}\le m\left(2+\frac{n-m}{2}\right)\le8
\quad(n\le4),
\]

while \(B_{\rm lesson}\ge8.5\).

For an ancestry-respecting example with \(P=6\) exactly, use nine independent singleton nodes and \(B=8.5\). Greedy baskets have sizes \(4,4,1\). The old guarantee is \(8.91\), whereas actual gain is zero.

Both readings of containment therefore have a minimal counterexample; the model ambiguity changes only the minimum node count, not the negative answer.

## 6. Q3: no replacement review rule can have the requested finite expectation

Start one learned unit fresh at \(s<C\). On the event in Lemma 1, its stability never exceeds \(s\). If \(\tau_C\) is the first fresh-cap morning, with \(\tau_C=\infty\) when the cap is never reached, then

\[
\Pr(\tau_C=\infty)\ge q(s)>0.
\]

Therefore

\[
\boxed{\mathbb E_s[\tau_C]=+\infty.}
\tag{25}
\]

This holds for every admissible review rule. The proof already allows arbitrary adaptive waiting and arbitrary numbers of age-zero reviews.

The one-unit total expected deficit is also infinite, by the same argument as (9), with \(S_0\) replaced by \(s\). From empty, successful acquisition produces \(S_0<C\), so the requested expectation and deficit are infinite there as well.

At the already fresh cap, \(\tau_C=0\), and daily review gives zero deficit. A capped unit of positive age is not this exception: a positive-age retrieval has a positive lapse probability, and otherwise never retrieving it leaves it stale indefinitely.

### Why the suggested logarithmic drift does not repair the result

Set \(\alpha=0.1666\) and

\[
K_D=e^{1.8722}(11-D)(e^{0.796}-1).
\]

A successful retrieval multiplies stability by at most \(1+K_DS^{-\alpha}\), while a lapse has logarithmic increment at most \(-h\). For any retrieval age \(a\ge1\),

\[
\begin{aligned}
\mathbb E[\Delta\log S\mid S,D,a]
&\le R(S,1)\log(1+K_DS^{-\alpha})\\
&\quad-[1-R(S,1)]h.
\end{aligned}
\tag{26}
\]

The replacement of \(R(S,a)\) by \(R(S,1)\) is valid because the right-hand expression increases with the success probability.

By (4),

\[
R(S,1)=O(S^c)
\]

as \(S\downarrow0\), whereas \(\log(1+K_DS^{-\alpha})=O(\log(1/S))\). The elementary limit \(S^c\log(1/S)\to0\) follows by substituting \(S=e^{-y}\) and letting \(y\to\infty\). Thus the upper bound in (26) tends to

\[
-h=-0.049476<0.
\tag{27}
\]

There is a low-stability region with negative logarithmic drift. A positive drift calculation at \(10^{-3}\) cannot establish a positive drift theorem on the entire interval \((0,C]\).

Uniformly for \(D\in[1,10]\), use

\[
K_{\max}=10e^{1.8722}(e^{0.796}-1).
\]

At \(S=10^{-20}\), the corresponding upper expression in (26) has the outward enclosure

\[
[-0.039479488069,\ -0.039479488068].
\tag{28}
\]

This is an enclosure of an upper-bound expression, not a claim that the actual drift equals it. Equation (27) supplies the analytic conclusion for sufficiently small stability.

## 7. Q4: variable difficulty does not change these conclusions

The proofs use:

- the recall curve, which does not depend on difficulty in the stated model;
- the lapse inequality \(S_{\rm lapse}\le\lambda S\), with the same \(\lambda\);
- the cap \(S\le C\);
- the age-zero success multiplier \(1\);
- the daily clock.

Each property holds for every \(D\in[1,10]\), regardless of how difficulty was selected. Therefore the proof applies to every adapted difficulty sequence in that range, including the specific clamped update in Q4.

The comparison products \(q(s)\), the certificates \(2^{-212}\) and \(2^{-1735}\), the interval-deficit table, and the negative conclusions are unchanged. For the drift estimate, \(K_{\max}\) gives the uniform upper bound just used.

There are no positive Q1–Q3 guarantees available to preserve by adding variable difficulty.

## 8. Meaning of “bias loss” and the resulting planner decisions

The note defines the quantity being bounded as

\[
\mathbb E\sum_d(H-\text{day \(d\)'s earnings}).
\]

All infinite-deficit conclusions refer to this specified quantity. Equation (11) shows that \(H\) is not an attainable gain from the lesson state under this model. These results do not assert that a different bias definition centered on a lower optimal achievable gain is also infinite.

Likewise, the zero-gain result applies to rotation, not to every policy. For example, daily age-zero reviews of a fresh single unit at \(S_0\) preserve \(S_0\) and earn \(G_1(S_0)>0\) per day. They simply cannot attain the advertised cap ceiling.

The consequences for §6 of the note are therefore:

| Planner feature | Certified conclusion |
|---|---|
| Regime-H midpoint of \([L,U]\) | No finite upper endpoint except at the already learned, fresh-cap state, where the deficit is zero. |
| Day log for H1/H2 from empty | Report the infinite \(H\)-centered total expected deficit; no finite base-two bound exists. |
| Rotation gain certificate | The exact infinite-horizon gain is \(0\); equivalently, average deficit relative to \(H\) is \(H\). |
| One-skill finite-cap rule | No rule with the requested finite expectation exists in this action model. |
| Difficulty replacement | Variable difficulty does not alter any of these negative results. |

The note explicitly permits a negative answer with a smallest-course counterexample. The preceding proofs supply that answer for each requested regime.

## 9. Verifier, error guarantees, and scope

Run the accompanying program with Python 3.10 or later:

    python3 verify_fsrs6.py

It uses only the standard library. It performs no stochastic simulation and has no fitted parameters.

The interval implementation uses:

1. Exact Decimal construction from the model's decimal strings and integers.
2. Separate 90-digit contexts with downward and upward rounding for arithmetic.
3. The documented correctly rounded Decimal exponential and logarithm. Their immediately adjacent representable values give outward endpoint enclosures.
4. Real powers evaluated as \(\exp(y\log x)\) using those interval operations.
5. Formula (6) for the entire omitted infinite-product tail.
6. Exact rational checks for the counterexample budgets and minimality inequalities.

Python documents the rounding guarantees used for Decimal exponential and logarithm in its [standard-library documentation](https://docs.python.org/3.14/library/decimal.html).

The program verifies every numerical interval printed in this report, checks the strict inequalities in (8) and (28), computes the H1/H2 entries, and checks the stated budgets. A successful run ends with:

    PASS: all outward-rounded numerical and exact rational assertions

The mathematical proofs establish the universal policy claims, almost-sure statements, exact zero gain, and infinite expectations. Numerical interval arithmetic certifies their finite constants; it is not being used as a substitute for those proofs.

**Scope of the model.** The published FSRS-6 description includes a separate same-day stability formula. The note uses that formula to initialize \(S_0\), but explicitly specifies the long-term success formula for subsequent retrievals. Accordingly, this resolution applies that stipulated formula, including at age zero. Applying the separate same-day formula to later reviews, or imposing a positive lower clamp, would change the mathematical model and invalidate the specific no-growth or contraction premises used here. See the primary [FSRS algorithm documentation, FSRS-6 section](https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm#fsrs-6). No claim about an implementation with those additional rules follows from this report.

**Completion status:** all requested existence questions are resolved negatively on the stated model, with proofs, minimal counterexamples under both readings of containment, the exact H1/H2 outcomes, sharp interval bounds for all finite \(P\), a uniform difficulty result, and a runnable outward-rounded verifier.
