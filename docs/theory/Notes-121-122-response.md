I revised both files with proofs, corrected bounds, counterexamples, and a complete verification program:

- :chatgpt-content-reference{index="0"}[121-ripening-and-exponential-prices-ask.md](sandbox:/workspace/scratch/57a5213853e9/121-ripening-and-exponential-prices-ask.md)
- :chatgpt-content-reference{index="1"}[122-coin-prices-in-what-has-been-bought-ask.md](sandbox:/workspace/scratch/57a5213853e9/122-coin-prices-in-what-has-been-bought-ask.md)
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

## 122: Prices indexed by bought production

### Excluding free production changes the investment threshold

The new index does leave existing quoted prices unchanged when a building opens or memory changes. It does **not** preserve the claim that every \(\beta<1\) makes investment improve subsequent waiting times.

For an upgrade increasing the index by \(d\) and income by \(m_jd\), the fixed-target, zero-balance waiting ratio is

\[
\frac{W'}W
=
\frac{(1+d/I)^\beta}{1+m_jd/Y}.
\]

It decreases exactly when

\[
\boxed{
\beta<
\frac{\log(1+m_jd/Y)}
{\log(1+d/I)}.
}
\]

For ten level-one buildings with \(u=I_0=1\), \(k=2\), and memory factors 1, one upgrade changes \(I:1\to2\) and \(Y:10\to11\). At \(\beta=\tfrac12\),

\[
\frac{W'}W=\frac{10\sqrt2}{11}>1.
\]

The actual threshold is approximately \(0.1375035\). Note 122 also gives a sufficient uniform bound for a finite course and separately accounts for the coins spent on the investment; the price/income ratio alone does not establish investment payback.

### Reference calibration and level penalties need additional checks

Two sequential reference purchases at the same target level have different purchase indices. **One level-specific denominator cannot preserve both Rule S prices for positive \(\beta\).** Reference preservation requires matching quote indices transaction by transaction, or a specified frozen-index batch convention.

Growing Rule S base prices also do not guarantee growing level prices, because

\[
\frac{p_{\ell+1}}{p_\ell}
=
\frac{b_{\ell+1}}{b_\ell}
\left(\frac{J_\ell}{J_{\ell+1}}\right)^\beta.
\]

The reference denominators can reverse the ordering. Both obstructions are proved in note 122, §§4–5.

### A universally valid exponent or greatest coverage set does not follow

At a return with open-item set \(A\), O1 requires

\[
A\ne\varnothing,
\qquad
C\ge\min_{a\in A}b_a(I/J_a)^\beta.
\]

An equal-index deficit \(I=J_a,\ C<b_a\) cannot be repaired by any exponent.

Coverage can also conflict between members. The file constructs one member requiring

\[
\beta\le\frac{\log(3/2)}{\log4}<\frac12
\]

and another requiring \(\beta\ge\tfrac12\). Neither exponent range covers both. Thus a greatest covered-member set need not exist.

The file supplies exact monetary shortfall and minimum-grant formulas for prescribed execution traces. **These cannot be identified with note 88’s requested “least loss” until that loss is defined.**

### The tail comparison depends on the policy and the meaning of “richer”

From the same starting state, Rule S can replay any positive-\(\beta\) completion trace whose purchased targets all satisfy \(I/J_a\ge1\), paying no more at each purchase.

Consequently, Rule S’s infimum completion time is no greater if that condition holds along every feasible positive-\(\beta\) trace, or along traces approaching its optimum.

A fixed purchasing heuristic can behave differently because changed prices can change its purchase order. The revised file gives explicit examples for both continuous purchasing and purchases restricted to common return times. A larger coin balance alone does not establish the index condition.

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
