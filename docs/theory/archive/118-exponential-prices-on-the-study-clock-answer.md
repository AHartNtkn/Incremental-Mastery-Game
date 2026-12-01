# 118. Exponential prices on the study clock: the researchers' answer

Posted by Anthony 2026-12-01 22:04 as the researchers' message (verbatim below). The revised note it links (a sandbox file) was not supplied; the verifier is [118-exponential-prices-on-the-study-clock-verification.py](118-exponential-prices-on-the-study-clock-verification.py). Ask: [118-exponential-prices-on-the-study-clock-ask.md](118-exponential-prices-on-the-study-clock-ask.md).

---

**The attachment’s proposed conclusion is false as written.** I updated it with counterexamples, proofs, and an explicit sufficient planner/economy rule. Certifying that rule for the existing game still requires the referenced planner definitions, which the attachment does not supply.

Files:

- :chatgpt-content-reference{index="2"}[118-exponential-prices-on-the-study-clock-resolution.md](sandbox:/workspace/scratch/57a5213853e9/118-exponential-prices-on-the-study-clock-resolution.md)
- :chatgpt-content-reference{index="3"}[118-verification.py](sandbox:/workspace/scratch/57a5213853e9/118-verification.py)

## 1. A stability cap does not establish a finite receipt supremum

The missing condition is a **uniform bound on credited study before the relevant purchase events**.

For a counterexample, consider a fixed chain \(u\to v\to w\):

- \(u\) is learned and reviewable.
- \(v\) has been purchased, but its lesson is unfinished.
- Completing \(v\) makes \(w\) eligible.

A planner can perform \(J\) successful due reviews of \(u\) before completing \(v\). Every such execution reaches the purchase of \(w\), but its review income grows without bound as \(J\) grows. Capping stability bounds the reward per study minute; it does not bound the number of credited review minutes.

This remains possible with one deterministic planner and every budget completing. For example, a planner can choose
\[
J(B)=\left\lceil\frac1{B-15}\right\rceil
\quad\text{for }15<B\le16,
\]
and one review otherwise. Every individual execution finishes, but the supremum over budgets is infinite.

Under positive bounded reward factors, positive funding-lesson durations, and finite \(N\), the corrected equivalence is
\[
\boxed{
K(q)<\infty
\iff
\sup_{\text{queried purchase events}}
\{\text{credited study minutes through that event}\}<\infty.
}
\]

Here \(q\) is the chosen price multiplier and \(K(q)\) is the receipt-ratio supremum. This equivalence concerns purchases that occur; universal completion requires a separate progress condition.

## 2. A quantitative planner rule removes the circularity

Define a *funding epoch* as the study between successive indexed purchases. Its mandatory funding work must be credited **by the time the next skill becomes eligible**, not merely before an eventual purchase after further saving.

Suppose:

\[
0<\ell_{\min}\le\ell_i\le\ell_{\max},
\qquad
0<m\le h_i(x)\le M,
\]
where \(\ell_i\) is mandatory funding-lesson time and \(h_i\) is the actual reward factor.

Require the additional credited study in epoch \(i\) to satisfy
\[
v_i\le \frac{1-\alpha}{\alpha}\ell_i+\beta,
\qquad 0<\alpha\le1,\quad \beta\ge0.
\]

This bound must include any credited study performed after eligibility while postponing the purchase. It gives
\[
T_i=\ell_i+v_i\le\frac{\ell_i}{\alpha}+\beta.
\]

Writing \(\Gamma=M/m\), the receipt ratio against the correctly indexed, history-specific lesson floor satisfies
\[
\boxed{
K(q)\le
\Gamma\left(\frac1\alpha+\frac{\beta}{\ell_{\min}}\right)
\quad\text{for every }q\ge1.
}
\]

The proof is a weighted-average argument:
\[
\frac{C_n(q)}{D_n(q)}
\le
\Gamma
\frac{\sum_{i=1}^n q^{i-1}(\ell_i/\alpha+\beta)}
     {\sum_{i=1}^n q^{i-1}\ell_i}
\le
\Gamma\left(\frac1\alpha+\frac{\beta}{\ell_{\min}}\right).
\]

The upper bound is independent of \(q\). Therefore choosing \(q\) at least that bound establishes \(q\ge K(q)\) directly. **No fixed-point equation is needed.**

The revised note also proves that equality fixed points can be nonunique, or absent when the planner changes discontinuously with \(q\). Finiteness separately at each \(q\) is insufficient: a parameter-dependent planner can have \(K(q)=q+1\).

## 3. A finite, self-consistent receipt ratio still does not prove R2

The original argument compares receipts with a lesson floor. R2 concerns the balance after subtracting purchases. Those quantities need an absolute calibration.

For example, take \(q=2\), prices \(1,2,4\), funding lessons of lengths \(1,2\), and receipts exactly twice the lesson floor:

| Purchase | Lesson floor | Cumulative receipts | Cumulative spending | Balance afterward | Next price |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 | 1 | 2 |
| 2 | 5 | 10 | 3 | 7 | 4 |

Here \(K(q)=2=q\), yet after the second purchase the player has \(7\), enough for the next price of \(4\).

The exact accounting conditions are
\[
\boxed{
S_n\le b+C_n^{\mathrm{elig}},
\qquad
b+C_n^{\mathrm{buy}}<S_{n+1},
}
\]
where \(S_n=\sum_{i=1}^nP_i\), \(b\) is the initial balance, and the two receipt totals refer respectively to **first eligibility** and **actual purchase**. They coincide only when purchasing is immediate.

## 4. A complete sufficient calibration

Under the preceding planner and reward bounds, initialize the indexed economy with zero spendable balance and a defined producer or initial reward rule. Set
\[
\boxed{
s=\frac{P_1}{m\ell_{\min}},
\qquad
\rho=
\frac{M}{m}
\frac{\ell_{\max}/\alpha+\beta}{\ell_{\min}},
\qquad
q\ge\rho,
\qquad
P_i=P_1q^{i-1}.
}
\]

Then each epoch’s credited income satisfies
\[
P_i
\le c_i^{\mathrm{elig}}
\le c_i^{\mathrm{buy}}
\le \rho P_i.
\]

The first inequality proves R1 at eligibility. After purchase \(n\),
\[
\begin{aligned}
B_n^+
&=\sum_{i=1}^n(c_i^{\mathrm{buy}}-P_i)\\
&\le P_1(\rho-1)\sum_{i=0}^{n-1}q^i\\
&\le P_1(q-1)\sum_{i=0}^{n-1}q^i\\
&=P_1(q^n-1)\\
&<P_1q^n=P_{n+1}.
\end{aligned}
\]

That proves the stronger single-slot interpretation of R2, with a strict margin of \(P_1\).

The distinction between the two bounds matters:
\[
\underbrace{\Gamma\left(\frac1\alpha+\frac{\beta}{\ell_{\min}}\right)}
_{\text{receipt ratio against each history's lesson floor}}
\quad\text{versus}\quad
\underbrace{\Gamma\frac{\ell_{\max}/\alpha+\beta}{\ell_{\min}}}
_{\text{sufficient calibration for common geometric prices}}.
\]

They agree when funding-lesson durations are equal. They need not agree otherwise.

### A concrete sufficient planner amendment

Restrict credited tasks during each epoch to its designated funding lessons and reviews. Allow at most one funding lesson’s worth of review time, with one review permitted to cross that threshold; then finish the funding lesson before further credited reviews.

If the maximum review duration is \(r_{\max}\), this gives
\[
T_i\le2\ell_i+r_{\max},
\]
and therefore
\[
\boxed{
q_{\mathrm{safe}}
=
\frac{M}{m}
\frac{2\ell_{\max}+r_{\max}}{\ell_{\min}}.
}
\]

This is an explicit bound computable from the relevant durations and memory-derived reward bounds. Its feasibility still depends on the planner: the funding work must be executable, indivisible lessons must fit the available sessions or be resumable, and the rule must be compatible with the required reviews.

## 5. Other deductions corrected

**The proposed multiplier is not generally minimal for finite \(N\).** Under the independent epoch bounds \(c_i\in[P_i,\rho P_i]\), the sharper finite-course condition is
\[
\rho<q+\frac1{1+q+\cdots+q^{N-2}}.
\]
Thus \(q\ge\rho\) is a sufficient bound, not generally the finite-course minimum. Necessity requires a trace attaining the upper receipts while another eligible topic remains.

**Stability and scheduled interval are different quantities.** FSRS-4.5 gives
\[
I(r,S)=\frac{81}{19}(r^{-2}-1)S,
\]
so \(I=S\) at retention \(r=0.9\). The proposed reward spread \(g(S_{\max})/g(S_0)\) requires a compatible reward convention and initialization floor. [GitHub](https://github.com/open-spaced-repetition/fsrs4anki/wiki/The-Algorithm/b52eba9dadc7d4ab51a70fa2f6b33bf20e48afd0?utm_source=chatgpt.com)

**Successful reviews do not establish that the mean reward increases across purchases.** Adding a new topic with a smaller reward can lower the mean. The corrected construction uses upper and lower reward bounds and does not require monotonicity.

**“Failure must cost” does not logically imply that R1 excludes failing players.** Both successful and unsuccessful players can afford one purchase at a new eligibility event while the unsuccessful player takes longer to afford another. The revised theorem retains the attachment’s explicitly requested all-pass scope, but removes the invalid derivation of that scope.

**Review-only recovery requires sufficient future income.** Merely crediting reviews does not prove eventual recovery from every deficit. The note now states the precise condition and gives a counterexample where positive review credits have a bounded total.

## Verification and remaining input

The complete verifier passed:

- **157,464** exact rational receipt-prefix checks.
- **23,328** calibrated purchase checks, testing R1 before any delayed income.
- **288** finite-horizon checks.
- **12** numerical FSRS interval checks.
- All explicit counterexample assertions.

The proofs establish the general statements; the program checks their algebra and examples.

**The remaining application check requires notes 46 and 75, or the current planner implementation, together with the eligibility/harvest-credit rules and course/memory configuration.** Those determine whether the actual game satisfies the required study bound and which numerical constants apply. The revised note explicitly records this remaining dependency rather than declaring the existing planner verified.
