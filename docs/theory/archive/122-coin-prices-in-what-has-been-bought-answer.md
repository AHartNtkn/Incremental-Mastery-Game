# 122. The researchers' answer

Posted by Anthony 2026-12-01 23:23. Ask: [122-coin-prices-in-what-has-been-bought-ask.md](122-coin-prices-in-what-has-been-bought-ask.md). Verifier (shared with 121): [121-122-verification.py](121-122-verification.py), which passes. Below: their covering message (its part for this note), then their revised note in full.

---

## Covering message

I revised both files with proofs, corrected bounds, counterexamples, and a complete verification program:

- :chatgpt-content-reference{index="0"}[archive/121-ripening-and-exponential-prices-ask.md](sandbox:/workspace/scratch/57a5213853e9/121-ripening-and-exponential-prices-ask.md)
- :chatgpt-content-reference{index="1"}[archive/122-coin-prices-in-what-has-been-bought-ask.md](sandbox:/workspace/scratch/57a5213853e9/122-coin-prices-in-what-has-been-bought-ask.md)
- :chatgpt-content-reference{index="2"}[121-122-verification.py](sandbox:/workspace/scratch/57a5213853e9/121-122-verification.py)

**The mathematical claims are resolved under explicit assumptions. Actual-game calibration remains undetermined because the attachments omit the referenced rules, execution policy, and initialization.** Those dependencies are identified below.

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

---

## Revised note

# 122. Coin prices indexed by bought production: resolved conditions and counterexamples

**Status (2026-12-01): the proposed family does not inherit the asserted guarantees.** Excluding free base production makes the current price index independent of openings and memory, but it also breaks the general claim that every $\beta<1$ preserves investment incentives. A level-specific reference denominator need not preserve a reference sequence containing several purchases at that level. Even when chosen reference transactions retain their prices, counterfactual and off-reference guarantees do not automatically follow.

The formula alone does not determine a universally valid exponent, a greatest covered-member set, or note 88's unspecified loss measure. The precise tests, counterexamples, and a tail comparison theorem are supplied below. This is not a proof that the user's pricing goals conflict: it rejects the claimed implications for this particular family.

## 1. Defined quantities

Let $u>0$, $k>1$, $I_0>0$, and building levels $\ell_i\ge1$. Define
\[
a_i=uk^{\ell_i-1},\qquad
Q=\sum_i(a_i-u),\qquad
I=I_0+Q,\qquad
Y=\sum_i a_i m_i.
\tag{1}
\]
Here $m_i$ is the current memory factor. Waiting-time formulas below require $Y>0$. Any additional multiplier must be included in actual income; formulas using $\Delta Y=m_j\Delta I$ assume the upgrade leaves that multiplier and memory fixed.

For target upgrade $a$, let
\[
b_a=\delta_-Y_{\rm ref}(t_{\ell(a)})>0,\qquad
J_a=I_{\rm ref}(t_{\ell(a)})>0.
\]
The family is
\[
\boxed{p_a(\beta,I)=b_a(I/J_a)^\beta,\qquad0\le\beta<1.}
\tag{2}
\]
A target upgrade is identified separately from its level: multiple buildings can offer upgrades with the same level label. Unless an alternative convention is explicitly specified, $I$ is the index immediately before the purchase, and $J_a$ must use the matching reference instant.

The exact source rules called (a)–(c), their loss measure, the puzzle multiplier, reference policy, and gate schedule were not supplied or located. They are not reconstructed from their names.

## 2. What the new index does prove

Opening a level-one building adds zero to $Q$. Updating memory leaves $I$ unchanged. Upgrading building $j$ by one level adds
\[
d=(k-1)a_j>0
\]
to $I$. Every unchanged target receives the same multiplier:
\[
\boxed{
\frac{p_a(\beta,I+d)}{p_a(\beta,I)}
=\left(1+\frac dI\right)^\beta.
}
\tag{3}
\]

Thus the index implements a town-wide price increase after a coin purchase when $\beta>0$, and neither openings nor memory directly change existing quoted prices. If an opening adds positive income and leaves other quantities fixed, it reduces each existing target's price/income ratio.

The formula is nondecreasing along play only if levels and included buildings never decrease. If removals, resets, or downgrades are permitted, an actual historical maximum or cumulative-purchase rule is needed. Calling the current sum a high-water mark does not make it one.

Direct price neutrality is one part of a learning-dominance argument. It does not by itself prove D2 for complete executions. Studying can use time, change memory and gates, add available upgrades, and induce earlier purchases that subsequently raise the index. A full dominance claim needs the policy and resource assumptions under which one execution can reproduce another's actions.

## 3. The correct investment threshold

### 3.1 A fixed-target, zero-balance comparison

With memory fixed, an upgrade changes income to
\[
Y'=Y+m_jd.
\]
For an unchanged target initially priced at $p$, compare the zero-balance waiting proxies $W=p/Y$ and
\[
W'=\frac{p(1+d/I)^\beta}{Y+m_jd}.
\]
Their exact ratio is
\[
\boxed{
\frac{W'}W=
\frac{(1+d/I)^\beta}{1+m_jd/Y}.
}
\tag{4}
\]
It decreases precisely when
\[
\boxed{
\beta<
\eta_j(I,Y,d):=
\frac{\log(1+m_jd/Y)}{\log(1+d/I)}.
}
\tag{5}
\]
There is no general reason for $\eta_j$ to be at least 1.

**Counterexample.** Take ten level-one buildings, $u=1$, $I_0=1$, $k=2$, and $m_i=1$. Initially $I=1$ and $Y=10$. One upgrade gives $I'=2$, $Y'=11$. At $\beta=1/2$,
\[
\frac{W'}W=\frac{10\sqrt2}{11}>1.
\]
The wait increases despite $\beta<1$. The true threshold is
$\log(11/10)/\log2$, approximately $0.1375035$.

With common memory $m$ and $n$ currently included buildings, the distinction is explicit:
\[
Y=m(I+nu-I_0).
\]
Opening more buildings increases $Y$ without increasing $I$. Subsequent coin purchases can therefore change $I$ proportionally more than they change $Y$. Excluding base production solves direct opening-induced inflation but changes the investment inequality.

If the number of level-one buildings is unbounded, no fixed positive exponent satisfies this comparison in every state. With the same $u=I_0=1$, $k=2$, and memory 1, choose an integer $n>1/(2^\beta-1)$. Then one upgrade gives $W'/W=n2^\beta/(n+1)>1$. A fixed finite course requires its own bound.

### 3.2 A useful sufficient bound for a finite course

Suppose there are at most $N$ buildings, so $n\le N$, and
\[
0<m_-\le m_i\le m_+<\infty.
\]
Then
\[
\frac{m_jI}{Y}
\ge
\frac{m_-}{m_+}\min\left\{1,\frac{I_0}{Nu}\right\}.
\]
For $0\le\beta\le1$, concavity gives $(1+x)^\beta\le1+\beta x$. Therefore
\[
\boxed{
\beta\le
\frac{m_-}{m_+}\min\left\{1,\frac{I_0}{Nu}\right\}
}
\tag{6}
\]
ensures $(1+d/I)^\beta\le1+m_jd/Y$. It is a sufficient uniform bound for this particular zero-balance, fixed-memory wait comparison.

**Proof of the factor bound.** Let $Q\ge0$ be as in (1). Then
$Y\le m_+(Nu+Q)$ and $I=I_0+Q$. The ratio
$(I_0+Q)/(Nu+Q)$ is at least $\min\{1,I_0/(Nu)\}$. Multiplying by $m_-/m_+$ proves the claim. ∎

This does not prove O1, completion, or the unspecified rules (a)–(c). Their constraints are different.

### 3.3 Actual investment expenditure

The zero-balance ratio omits the coins spent on the investment. Suppose current coins are $c_0$, the upgrade costs $c\le c_0$, and the unchanged target price is $p>c_0$. Put $r=(1+d/I)^\beta$ and $\Delta Y=m_jd$. Under constant income,
\[
W_{\rm direct}=\frac{p-c_0}{Y},\qquad
W_{\rm after}=\frac{rp-c_0+c}{Y+\Delta Y}.
\]
The investment shortens that target's wait exactly when
\[
\boxed{
\Delta Y(p-c_0)>Y\,[p(r-1)+c].
}
\tag{7}
\]
Even $\beta=0$ need not shorten every selected future wait: the investment cost must be recovered.

If memory changes, use cumulative earnings. Let $E_0(t)$ and $E_1(t)$ be baseline and upgraded earnings from the common starting time. At the baseline target's affordability time $T_0$, define its surplus
\[
\sigma=c_0+E_0(T_0)-p\ge0.
\]
Assuming an unchanged open target, no further purchases, and nonnegative earnings, the upgraded path can afford it by that same permitted purchase time exactly when
\[
E_1(T_0)-E_0(T_0)\ge p(r-1)+c-\sigma.
\]
With continuous accrual and unrestricted purchase times, the first affordability event has $\sigma=0$. Return-only purchases or lump credits can give $\sigma>0$. Instantaneous $p/Y$ alone is not a calendar-time theorem.

## 4. Per-level penalties can be reversed

At one fixed town index, adjacent target levels have ratio
\[
\boxed{
\frac{p_{\ell+1}}{p_\ell}
=\frac{b_{\ell+1}}{b_\ell}
\left(\frac{J_\ell}{J_{\ell+1}}\right)^\beta.
}
\tag{8}
\]
The current index cancels. Growing Rule S bases $b_\ell$ therefore do not automatically give growing prices in the new family.

If $J_{\ell+1}>J_\ell$, nondecreasing prices require
\[
\boxed{
\beta\le
\frac{\log(b_{\ell+1}/b_\ell)}
{\log(J_{\ell+1}/J_\ell)}.
}
\tag{9}
\]
For $b_\ell=10$, $b_{\ell+1}=11$, $J_\ell=1$, $J_{\ell+1}=2$, and $\beta=1/2$, the ratio is $1.1/\sqrt2<1$.

For each fixed exponent, $I^\beta$ is indeed a common town-wide factor. Changing the exponent also changes the level-specific coefficient $b_\ell J_\ell^{-\beta}$. It is not a uniform rescaling across levels.

## 5. Reference-path calibration does not transfer automatically

For $\beta>0$, a reference transaction retains its Rule S price exactly when
\[
\boxed{
p_a(\beta,I_{\rm ref}^{\rm quote}(a))=b_a
\iff I_{\rm ref}^{\rm quote}(a)=J_a.
}
\tag{10}
\]
The quote and denominator must use the same pre- or post-transaction convention.

### 5.1 Repeated purchases at the same level

Suppose two reference transactions have the same target-level label, with a positive index increase between them. Their pre-purchase indices differ. One denominator $J_\ell$ cannot satisfy (10) for both.

For example, two level-one buildings with $u=1$, $k=2$, and $I_0=1$ have sequential quote indices 1 and 2 when each buys its first upgrade. A single positive $J_\ell$ cannot make both $(1/J_\ell)^\beta$ and $(2/J_\ell)^\beta$ equal 1 for $\beta>0$.

Reference preservation then requires a finer reference normalizer, an explicit batch using a frozen index, or a proof that transactions assigned the same denominator really have the same quote index. None follows merely from writing $I=I_{\rm ref}$.

At $\beta=0$, the family equals Rule S at every state and transaction. That identity is unconditional; the positive-exponent reference claim is not.

### 5.2 Prescribed trace versus an endogenous policy

If a prescribed action/time trace preserves every transaction price, its cash and income can be preserved inductively. But a buyer whose actions depend on prices may select a different upgrade earlier. A future target with a large denominator can be discounted before its planned reference purchase.

Equality at the chosen transactions does not establish equality of alternative prices, alternative affordability times, or the policy's choices. The reference execution must be recomputed unless its actions are fixed independently of prices.

### 5.3 Counterfactual guarantees

A leave-one-out execution is a different trace. If it has fewer upgrades, its discounted prices can reverse an exclusion inequality. For example,
\[
9<10,\qquad 9>10(1/2)^{1/2}.
\]
Thus a budget insufficient under a Rule S price of 10 can become sufficient when the counterfactual index ratio is $1/2$.

This does not attribute a particular inequality to note 88. It proves that equality on the full reference trace cannot establish preservation of every counterfactual condition. Rules (a)–(c) must be stated and checked separately.

## 6. Exact O1 criterion

At a specified return instant, let $C$ be spendable coins, $I$ the quote index, and $A$ the set of open unpurchased items. O1 is
\[
\boxed{
A\ne\varnothing,\qquad
C\ge\min_{a\in A}b_a(I/J_a)^\beta.
}
\tag{11}
\]

If O1 literally applies even when $A$ is empty, it is impossible for every exponent. A conditional guarantee must specify that it applies to nonterminal returns with an open item. Its test instant must also distinguish the balance before purchases from the balance after purchases at the same return.

Passing every task, having a daily budget of at least 15 minutes, and returning between $\delta_-$ and $\delta_+$ do not themselves specify $C$. Prior income, spending, gates, and the puzzle multiplier are required.

A decisive exponent-independent obstruction is
\[
I=J_a,\qquad C<b_a
\]
at a return with that single open item. Every exponent quotes the same price $b_a$, so none repairs the deficit.

For zero carry, one open item, and constant income $Y$ over an interval $\delta$, (11) is exactly
\[
\boxed{
\frac{\delta}{\delta_-}
\frac{Y}{Y_{\rm ref}(t_\ell)}
\ge (I/J_\ell)^\beta.
}
\tag{12}
\]
This exposes the missing link between earned income and the bought-production index.

For example, an algebraic model with reference income $10u$, one member's income $u$, equal indices $I=J$, and interval $\delta_-$ fails O1 for every exponent if that member starts the interval with zero carry and the item is open. The production formula permits different counts of level-one buildings without changing $I$. A gate or balance rule could exclude that state, but such a rule is additional information, not a consequence of (2).

Conversely, states with $I=J$ and $C\ge b_a$ pass that O1 check for every exponent. The supplied formula therefore does not identify a universal exponent even for O1 alone. No conclusion about all three additional note-88 rules can be obtained without their definitions.

## 7. There need not be a greatest covered-member set

### 7.1 Fixed return states

For one open target, let $r=I/J$ and $C>0$. Its affordability condition is
\[
\boxed{\beta\log r\le\log(C/b).}
\tag{13}
\]
Thus $r>1$ gives an upper bound on $\beta$, $r<1$ gives a lower bound, and $r=1$ makes affordability independent of $\beta$.

Consider two members at their critical returns:
\[
(r_H,C_H/b)=(4,3/2),\qquad
(r_L,C_L/b)=(1/4,1/2).
\]
The first requires
\[
\beta\le\frac{\log(3/2)}{\log4}<\frac12,
\]
and the second requires $\beta\ge1/2$. No exponent covers both. A low exponent covers one member and a high exponent covers the other, so the covered sets have no greatest element under inclusion.

Several open targets give a union of affordability intervals. Several returns intersect those unions. Such a set need not be one interval.

Even nested coverage sets can lack a maximizing exponent because $\beta<1$ is an open endpoint. For members indexed by $t\in[0,1)$, let $r=1/2$ and $C/b=(1/2)^t$. Member $t$ is covered exactly when $\beta\ge t$. Every permitted exponent can be increased to cover additional members.

Consequently “maximizes the set” is not generally a defined optimization with a solution. A scalar population objective would be a new choice; no weighting or measure is supplied.

### 7.2 Fixed action traces

Under a prescribed action/time trace, let transaction $j$ have fixed quote ratio $r_j$, and let $E_j$ be cumulative income through its time. Define
\[
S_j(\beta)=\sum_{a\le j}b_a r_a^\beta.
\]
The trace's purchases are feasible exactly when
\[
\boxed{S_j(\beta)\le C_0+E_j\quad\text{for every }j.}
\tag{14}
\]
This includes the effect of changing past expenditure on later balances.

Each $S_j$ is convex because
\[
S_j''(\beta)=\sum_{a\le j}b_a r_a^\beta(\log r_a)^2\ge0.
\]
Hence affordability of one prescribed purchase trace gives an interval of exponents, possibly empty and not necessarily downward closed.

At a return before the next purchase, O1 instead requires
\[
\boxed{
S_r(\beta)+\min_{a\in A_r}b_a r_{r,a}^{\beta}
\le C_0+E_r.
}
\tag{15}
\]
The minimum over alternative targets removes the preceding convexity argument.

When the actual policy reacts to prices, the action order, income, index, gates, and memory may all change with $\beta$. A frozen-state or frozen-trace test cannot be presented as a theorem about that endogenous policy. An existence-of-policy guarantee takes a union over feasible traces; a prescribed-policy guarantee requires analyzing that policy.

## 8. Exact loss quantities that are defined by this model

The input does not state note 88's loss measure. It would be incorrect to give a different quantity its name. The following monetary quantities do have exact definitions. Initially take a finite prescribed trace and finitely many return checks, each with a nonempty open-item set.

For a fixed trace, the shortfall at return $r$ is
\[
d_r(\beta)=
\left[
S_r(\beta)+\min_{a\in A_r}b_a r_{r,a}^{\beta}
-C_0-E_r
\right]_+.
\tag{16}
\]

The least extra initial coin grant making all prescribed purchases feasible is
\[
\boxed{
G_{\rm purchases}(\beta)=
\max_j[S_j(\beta)-C_0-E_j]_+.
}
\tag{17}
\]
The least grant also repairing all the specified O1 checks is
\[
\boxed{
G_{\rm purchases+O1}(\beta)
=\max\left\{G_{\rm purchases}(\beta),\ \max_r d_r(\beta)\right\}.
}
\tag{18}
\]
An initial grant shifts every balance by the same amount on an unchanged trace, proving both necessity and sufficiency. A price-responsive policy must be re-evaluated if the grant changes its decisions.

For infinitely many prescribed transactions or checks, replace the maxima by suprema, allowing $+\infty$. If a required return has no open item, no coin grant repairs literal O1.

Waiting time requires future earnings and gates. With a fixed target/index and future cumulative income $E_{\rm future}(t)$, recovering a deficit $d$ requires
\[
\inf\{t\ge0:E_{\rm future}(t)\ge d\}.
\]
The value can be infinite. A coin deficit alone does not determine a calendar delay.

These formulas give complete defined monetary losses. They are not claimed to answer an absent completion, balance, or leave-one-out loss definition.

## 9. Completion tails and the meaning of “richer”

Coin balance, bought-production index, current income, and target-specific ratios $I/J_\ell$ are distinct. None can be substituted for another in this comparison.

### 9.1 Same state and one target

Let $r=I/J_\ell$, $y=Y/Y_{\rm ref}(t_\ell)$, and suppose the target is open with zero balance and fixed income. Then
\[
W_\beta=\delta_-\,\frac{r^\beta}{y},
\qquad
\boxed{\frac{W_\beta}{W_0}=r^\beta.}
\tag{19}
\]
A positive exponent lengthens this wait for $r>1$, shortens it for $r<1$, and leaves it unchanged for $r=1$.

Even if $y=r>1$, giving $W_\beta=\delta_-r^{\beta-1}<\delta_-$ for $\beta<1$, Rule S is faster for that same member:
$W_0=\delta_-/r<W_\beta$. Being faster than the reference is not the requested comparison with Rule S.

### 9.2 Whole-trace dominance

**Theorem 2.** Start both economies from the same state after content completion. Consider a feasible positive-$\beta$ completion trace on which every purchased target satisfies $I/J_a\ge1$. Assume prices affect feasibility but do not independently change gates or rewards for identical actions at identical times. Rule S can replay that trace with the same completion time.

If this price-dominance condition holds along every feasible positive-$\beta$ completion trace, then the infimum achievable completion times satisfy
\[
\boxed{T^*_{\rm Rule\,S}\le T^*_\beta.}
\tag{20}
\]
It suffices instead that the condition hold along a positive-$\beta$ optimal trace, if one exists, or along a sequence of feasible traces whose completion times approach its infimum.

**Proof.** Replay the same purchases, reviews, and waiting times under Rule S. The same actions give the same levels, memory, index, gates, and income. At each transaction Rule S pays
$b_a\le b_a(I/J_a)^\beta$. Inductively its balance is at least that of the positive-exponent execution, so every purchase remains feasible. The Rule S infimum is no later than this replay. Taking the infimum over dominated traces proves (20) under the stated additional quantifier. ∎

This argument allows heterogeneous memory and endogenous purchase histories: it compares feasible full traces, rather than only an instantaneous rate. It also applies from an earlier common state if price dominance holds throughout.

The theorem does not follow from being above the reference index at one date. Later targets may have larger $J_a$. Nor does it follow from having more coins than the reference.

### 9.3 A mandatory heuristic can behave differently

The optimal-time theorem does not compare arbitrary fixed heuristics. Prices can change the order chosen by a heuristic.

For an explicit example, use $u=1$, $k=2$, $I_0=1$ and building states
\[
(\ell_A,m_A)=(1,1/10),\quad
(\ell_B,m_B)=(2,7/20),\quad
(\ell_C,m_C)=(3,1/20).
\]
Then $I=5$, $Y=1$. Only A's next upgrade and B's next upgrade remain; all relevant gates are open and memory is fixed. Let
\[
b_2=1,\ J_2=3,\qquad b_3=101/100,\ J_3=4.
\]
For this abstract example, allow purchases at their continuous affordability times. Starting from zero coins, a cheapest-open-upgrade policy under Rule S buys A first and finishes in
\[
1+\frac{1.01}{1.1}\approx1.91818.
\]
At $\beta=0.1$, B is initially cheaper:
\[
p_B=1.01(5/4)^{0.1}<(5/3)^{0.1}=p_A.
\]
Buying B first gives $I=7$, $Y=1.7$, and completion time
\[
1.01(5/4)^{0.1}+\frac{(7/3)^{0.1}}{1.7}
\approx1.67304.
\]
All these positive-exponent prices exceed their Rule S prices, yet the heuristic finishes sooner because its order improves. Rule S can itself choose B first and finish in
\[
1.01+\frac1{1.7}\approx1.59824,
\]
consistent with Theorem 2.

The order effect also occurs with purchases restricted to common returns at times $1.04$, $1.68$, and $2.32$. Rule S's cheapest-first policy buys A at the first return, has only $0.744$ coins at the second, and finishes at the third. The positive-exponent policy buys B at the first return and can afford A at the second. Rule S can also finish at the second return if it chooses B first. This is a permitted return model whenever the interval bounds admit the gaps $1.04$ and $0.64$.

This is an example of the supplied price formula, not a claim that the unavailable Rule R or reference calibration uses these constants.

## 10. Answers to the three questions

| Asked question | Mathematical resolution |
|---|---|
| Which exponents guarantee O1 and rules (a)–(c) for every member? | No such set follows from the attachment. O1 requires (11), and equal-index income deficits cannot be repaired by any exponent. The additional rules are undefined here. The claimed preservation of reference calibration is itself conditional on (10). |
| If none is universal, which exponent maximizes coverage? | A greatest covered-member set need not exist; Section 7 supplies explicit incompatible members and a separate nonattainment example. A numerical optimum needs a specified population objective and complete execution rules. |
| What is each member's least loss as a function of the exponent? | Equations (16)–(18) give exact coin losses for prescribed traces. Note 88's loss cannot be identified without its definition; calendar delay additionally needs earnings and gates. |
| Can a positive exponent shorten an index-rich member's tail relative to Rule S? | Not in optimal achievable time from a common state when all target ratios are at least one along every feasible positive-exponent completion trace, or along traces approaching its optimum: Theorem 2. Higher coin balance alone, ratios that later cross below one, or a fixed heuristic do not establish that premise. |

The direct price-invariance result in Section 2 is valid. The broader transfers asserted in the preliminary note are not. In particular, “only $\beta=0$ works, therefore the user's uniform multiplier conflicts with A8” does not follow. Failure of this chosen index or normalization is not a contradiction among the goals.

For an actual game exponent, the missing inputs are note 88's exact rules and loss measure; the reference transactions and quote phases; the return/gate/purchase policy; the budget and puzzle multiplier; and the reachable memory/initial-balance states. The supplied summaries do not determine those values or quantifiers.

## 11. Verification and sources

The complete companion program 121-122-verification.py uses Python's standard library. Run:

```bash
python3 121-122-verification.py
```

Execution on 2026-12-01 exited with code 0 and reported all checks passed. For this note it checked 6,561 incentive-upgrade instances, the index and opening identities, the investment and level-order counterexamples, the reference-normalization obstruction, incompatible coverage examples, two exact grant scenarios, and both continuous-time and return-only tail comparisons.

The ledger and grant calculations use exact rational arithmetic. Noninteger powers in the numerical incentive and tail examples use floating-point arithmetic. General results are proved above. The program does not simulate unavailable game rules or certify an actual-game exponent.

Sources are the supplied preliminary note 122 and its explicitly stated formulas. The unavailable notes 82, 85, 88, and 90 are dependencies, not sources whose omitted contents have been assumed.

