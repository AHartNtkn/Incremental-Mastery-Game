# Open problem: where is the boundary between hard and tractable scheduling?

Third research ask, 2026-11-23. Builds on
[`02`](02-open-problem-index-coverage.md) → [`03`](03-index-coverage-resolution.md)
and [`04`](04-open-problem-approximability.md) →
[`05`](05-approximability-resolution.md). The model and notation are those of
04 §1 and 05 §1, so they aren't repeated here.

## Results

The [research note](08-realistic-laws-resolution.md) proves that the stationary review LP has unbounded gap, and computing a constant-factor estimate of the optimal average reward is NP-hard. With an explicit finite stability grid, polynomial time per decision allows a positive policy guarantee through an arbitrarily long finite startup. A bounded lifetime stability range gives a polynomial-time policy that begins reviewing immediately. For lessons, a smooth monotone gate can still impose a deadline: even with fixed stability and equal skill values there is no constant-factor policy unless NP = RP. Strictly positive gates on positive parent recalls give a tractable class.

For capped FSRS at difficulty one, the note certifies a failure of an age threshold at **25,000 days of stability** and a fixed state that is strictly active at arbitrarily high prices. Thus a finite Whittle index and an upper due-age rule cannot hold throughout the proposed region. The average Bellman equation also permits different passive sets after reference normalization. With vanishing-discount selection, nesting at age zero is proved. The weaker question of nesting *without* price exhaustion at all positive ages remains open; the research note gives two numerical tests, certified finite delay cutoffs, two-sided gain bounds at both prices, and continuous-state bias regularity. At 50,000 days it gives explicit sufficient bounds on three fresh-value differences for the reversal. For any fixed pair of prices above one whose higher-price gain is below two thirds, it proves nesting at every age once stability is sufficiently large for that pair. The proof gives the first two terms of the true fresh value and bounds the band of possible switching ages. At difficulty ten the high-price limit is a separate control problem measured in reviews. Its gain lies between 97.07 and 101.5. At all sufficiently high finite prices, every optimal first review occurs before age 44,000 at 50,000 days of stability and before age 78,000 at 150,000 days of stability. This certifies the higher-price half of a reversal test at 150,000 days. The note also proves a high-price cutoff of $202\sqrt{s}$ throughout $115000\le s\le162000$. A strict decrease in the optimal gain when this cutoff is imposed at price 5,000 would prove a reversal somewhere in that interval.

## Why this ask

05 showed that, for memory laws allowed by assumption M alone, no efficient
scheduler has a constant-factor guarantee, lessons are inapproximable, and
exact planning is PSPACE-complete. Every hardness construction relies on
features that real memory models don't have:

- **(i) Arbitrary lapse transitions.** The post-lapse stability jumps to a
  different, unrelated state depending on the exact age and stability at
  which the failure happened (05 §2, §7). This is used to encode dates.
- **(ii) Unbounded one-off growth.** A single designated state has success
  multiplier S/k, astronomically large, so one exact schedule unlocks a
  huge payoff.
- **(iii) Discount tending to one.** The positive guarantee
  (1 − 1/e)(1 − β)/(1 + β) vanishes as β → 1, and the hardness uses
  β = 1 − 1/(2T).
- **(iv) Lesson gadgets.** Success predicates that test exact age
  differences or coverage thresholds, and final values of 2^L.

FSRS has none of (i), (ii), or (iv), and for long-term learning the natural
objective is the long-run average, not a discount tending to one. So the
worst case of 05 doesn't tell us whether **our** problem is hard. This ask
is for the boundary.

## 1. Restrictions

**Memory law (R1, monotone and smooth).** With successor stabilities
z₊(s, e) = s·G and z₋(s, e) = s·H:

- z₊ and z₋ are nondecreasing in s and in age e (FSRS satisfies both; see
  05 §6, "Order and sensitivity of the transitions");
- log z₊ and log z₋ are 1-Lipschitz in log s (also proved for FSRS in 05 §6);
- z₋ ≤ s (lapses never raise stability), and f is a fixed power or
  exponential curve.

**Memory law (R2, bounded growth).** G ≤ Γ for a constant Γ. (In FSRS, Γ
depends on s and D and is bounded on s ≥ s_min.)

**Objective (R3, long-run average).** Maximize the long-run average gain
lim inf (1/T) E Σ_{t<T} Σ_u v_u R_u(t). Under power or exponential
forgetting, perpetual rest has average 0, so the gain is the average
itself. This replaces discounting and removes (iii) as a free parameter.

**Lessons (R4, smooth monotone prerequisites).** A lesson on topic T
succeeds with probability φ_T(R_{p₁}, …, R_{p_k}), nondecreasing and
Lipschitz in each prerequisite's recall, with φ = 0 if any prerequisite is
unlearned. Examples are a noisy-AND φ = ρ ∏ R_p, or a Rasch-type logistic in
Σ log R_p. Values have bounded ratio max v / min v ≤ V.

## 2. Questions, most valuable first

> **Q1 (dichotomy).** Find a set of conditions, from R1–R4 or your own,
> under which a polynomial-time policy achieves a constant fraction of the
> optimal gain, with the constant independent of N (and of β, if you keep
> discounting). Show that dropping any one condition restores the hardness
> of 05.

A clean characterization is the most useful outcome, because it tells us
which properties of a fitted memory model to check before trusting a
scheduler. Partial versions also help:

> **Q1a (reviews only, R1–R3).** Is there a constant-factor approximation
> for the average-reward review problem under R1–R3? Does the
> stationary (time-invariant) occupation LP, per component and coupled by
> the daily budget, have constant gap there? If not, give the
> construction, which must then avoid (i)–(ii).

> **Q1b (fixed stability as a building block).** 05 §4 gives a sharp
> 1 − 1/e for fixed stability and equal costs. Does a constant survive when
> stability changes but only within a bounded factor per review (R2) and
> monotonically (R1)? Even a constant depending on Γ would be useful.

> **Q2 (lessons, R1–R4).** 05 §5 shows that marginal prerequisite
> probabilities can be arbitrarily misleading under gadget predicates. Under
> R4, is the error of a marginal or per-component relaxation bounded by a
> function of the Lipschitz constant of φ and V? Is there a constant-factor
> policy for the combined lesson and review problem?

> **Q3 (FSRS cutoffs).** 05 §6 proves FSRS has a threshold and is indexable
> above an explicit stability, but the bound is ~10^71 days at β = 0.95. Our
> grid computations show the property from about 1 day (β ≤ 0.95) and about
> 3 days (β = 0.99). Under R3 (average reward), is the single-component
> problem indexable for all s ≥ s₀ with s₀ of order days? A proof with a
> realistic s₀, or a certified violation at large s, settles whether
> per-component indices can be used on realistic states.

**Negative results are welcome.** If hardness survives R1–R4, the
construction tells us which realistic feature is to blame, and we'd then
plan for a heuristic planner evaluated by simulation rather than a guarantee.

## 3. What the answers would decide for us

- **Constant factor under R1–R3 (or R1–R4):** the engine is that
  algorithm, with a proof of quality on any fitted model satisfying the
  conditions. We'd check the conditions on our fitted parameters.
- **Hardness under R1–R4:** no efficient engine has a guarantee on
  realistic laws either. We build a receding-horizon planner and compare it
  empirically with Math Academy-style rules.
- **Q3 positive:** per-component review thresholds (the "due" rule) are
  provably correct on realistic states, whatever the answer to Q1.

## References

As in 02–05, plus:

- Ageev, A. & Sviridenko, M. (2004). Pipage rounding: a new method of
  constructing algorithms with proven performance guarantee. *J.
  Combinatorial Optimization*.
- Guha, S., Munagala, K. & Shi, P. (2010). Approximation algorithms for
  restless bandit problems. *J. ACM*.
