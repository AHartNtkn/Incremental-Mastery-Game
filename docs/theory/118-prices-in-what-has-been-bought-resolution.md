# 118. Topic and coin prices in what has been bought

**Status:** research (Claude, 2026-12-01); in progress. Items 1 and 3 are
derived here (§3, §4). Item 2's form is narrowed here and its residue is
the ask in §2.5. Governs: design Part D items 1–3: the topic price curve,
coin prices in upgrades bought, and the leftover playtime gap. Update this
line and the index row when it becomes a rule (CLAUDE.md, "How to settle
an open question" step 4).

**Governing text.** `docs/design.md` A3, A4, A8 and A12 (M1–M11); Part C
items 2, 5 and 11; Part D items 1–3. Note 12 (archive) for the pacing
theorems; notes 85, 88 and 90 for the coin schedule and the reference path.

## 1. What the game does now (grade 4, measured)

The measurement plays the plan-following member of note 90 Rule R on grade 4
(283 topics), with the code's current flat price `priceAt` = one mean
lesson's minutes × the current rate, no storage cap, and as many lessons a
day as the plan holds. It runs one start (Q = 1), and the run takes 172 days.

| | Day 0 | Day 50 | Day 100 | Day 171 |
|---|---|---|---|---|
| Topics built | 1 | 47 | 150 | 283 |
| Inspiration rate (per minute) | 25.5 | 1 462 | 4 529 | 10 647 |
| Price (flat) | 89 | 12 823 | 39 402 | 94 996 |
| Store after the day, in prices | 1.0 | 6.6 | 1.6 | 234.5 |

- **Blocking (M7, first half, broken).** On 22 of the 172 days the member
  had a planned lesson and could not pay for any. A day's income ranged
  from 0.4 to 11 prices.
- **Abundance (M7, second half, and M8, broken).** From about day 130 the
  store runs away: 28 prices at day 140 and 234 at the end. Any ready set
  can be bought at once, and waiting costs nothing.

The rate is a sum over learned units of log(1 + I) (Part B), so it grows
about linearly in topics built: ×417 over the course, which is ×1.0215 per
topic on average.

## 2. The topic price (Part D item 2)

### 2.1 The requirements, from Part A

- **R1 (A4, M7).** A player who harvests and buys can afford at least one
  newly ready topic when it becomes ready.
- **R2 (A4, M7, M8; Anthony 12-01 20:47).** A pile saved by not buying cannot
  buy every ready topic. After the first purchase the next price jumps.
- **R3 (A4, Part C item 11).** The price rises on each purchase. It is
  exponential in what has been bought, not posted per session.
- **R4 (A3).** Study funds income, and waiting never grows it. There is no
  storage cap and no lesson cap.
- **R5 (M11).** The player sees each price before buying.

### 2.2 A price exponential in every topic ever bought fails R1 or R3

Take p_n = p₀ ρⁿ, with n the count of topics bought. Under R1 the plan
follower must pay p_n out of the income since its last purchase. That
income grows with the rate, so ρ is bounded by the rate's growth per topic.
On grade 4 that bound is about 1.02. A 2% step is not the jump R2 and M8
describe: a store of 234 prices at 2% per step still buys about 78 topics.

Note 12's single-slot pointwise threshold (archive/12, "Single-slot
pointwise threshold") is the general form. With knowledge-indexed prices,
keeping every slower player non-abundant while every faster one still
clears forces prices to grow at least geometrically at the pace ratio κ.
It also forces income to grow at the same ratio. Income summed over log(1 +
I) grows linearly, so no such schedule exists under A3.

So "exponential in what has been bought" cannot count every topic ever
bought. The exponent has to count purchases that the town's income has not
yet caught up with.

### 2.3 The form this leaves

    p = b(state) · ρ^h,

- b is the base price of one topic, set by the town's income: one lesson's
  minutes × the rate, as now, or derived.
- h ≥ 0 counts recent purchases. It rises by 1 on each purchase (R3) and
  falls by some measure of catching up.

Three choices of what makes h fall:

- **(A) Time.** h falls back over a fixed window, such as the day-long
  ripening. Waiting then cools prices, so a player who idles and then buys
  one topic a day pays base prices. That rewards waiting, against M8's
  "return beats waiting". Rejected.
- **(B) Study.** h falls by the inspiration credited since, in base prices,
  with a floor at 0. Waiting alone never cools it (M8). A steady player who
  studies about a lesson's worth per purchase stays near h = 0 (R1). A pile
  of P base prices buys about log_ρ(1 + P(ρ − 1)) topics (R2). It is
  predictable, because h and the next price are shown (M11).
- **(C) Rate.** The exponent is n − ν(rate), with ν the count of topics
  that the current rate "supports". Reviews raise the rate and so lower
  prices, which fits M2 and M5. But ν is a new function that nothing in
  Part A gives.

### 2.4 A rough check on the measured run, and why b is not settled

Replaying the logged day-by-day income of §1 is crude, because the
member's income would itself change under other prices. It gives these
results:

| Rule | ρ | Days held | Store at end (prices) |
|---|---|---|---|
| (B) | 1.5 | 16 | 101 |
| (B) | 2 | 19 | 6.6 |
| (A) | 2 | 12 | 3.1 |
| Flat | — | 14 | 222 |

At ρ = 2, (B) ends the runaway store. But no rule removes the held days,
because the base b is already above a day's income on those days. R1 is a
condition on b, not on ρ.

Note 12 (archive/12, the adaptive construction "first price Q_k") meets R1
exactly by posting the first price at the receipts since the last purchase.
But that takes the whole saved pile on the first purchase. That confiscates
savings, and it is not exponential in what has been bought (R3).

### 2.5 The ask (for the researchers)

**Objective.** Use note 12's blocking and abundance pair, read on this
game's environment:

- income is study-funded (credited at study minutes × rate, ripening over a
  window w);
- the rate is Σ log(1 + I_u) over learned units;
- there is no storage or lesson cap;
- sessions come δ₋ to δ₊ apart;
- the ready set comes from a fixed DAG.

Design class: the posted price before each purchase is p = b · ρ^h, where b
and the law of h are functions of the purchase and study history and the
memory state. Time and identity are not inputs, and every price is shown
before purchase.

**Question.** Find b and the law of h that minimise blocking (R1 fails) for
every player who follows the plan at any daily budget in [B₋, B₊]. Do it
subject to two constraints. First, a player who stops buying for any D days
and keeps reviewing cannot buy every topic then ready. Second, the money
lost by buying late compounds: the idler's total cost of the topics, plus
the income it lost, exceeds the steady player's.

If zero blocking is attainable, give the least ρ that keeps the second
constraint for every D. If it is not, give the frontier. Does (B)'s
study-cooled h attain it? If not, what does?

**What each answer changes.**

- (B) optimal with a stated ρ: the code takes it as written.
- (C) or another state: `economy.ts` gains that state in the save.
- An impossibility result: Part D item 2 goes back to Anthony as a choice
  between R1 and R2. Only that case is his to decide.

## 3. Coin prices in what has been bought (Part D item 3)

Rule S (note 85 §2) prices level ℓ at one day of the reference's income
when the reference reached ℓ. Note 85 does not cite Anthony's 11-26 22:07
words, "a uniform cost multiplier for subsequent upgrades based on what's
already been purchased ... influence upgrades for other parts of town".

Note 85 gave two reasons for dropping a town-wide purchase index (§3):

- **Openings raised every price** (review 15). Under his words this
  disappears if an opening, which a lesson buys, does not count as a coin
  purchase. Only upgrades bought with coins count.
- **A learning action that raises a coin price breaks dominance** (D2). With
  only coin purchases counted, no learning action moves a coin price.

Neither reason survives his rule.

**Unlike topics, coin income compounds.** A level multiplies a building's
production by k (note 85 §2), so coin income is exponential in levels
bought. The §2.2 obstruction does not apply.

**Derived rule (S′).** The price of the player's (U + 1)-th coin upgrade,
counted town-wide, is one day of the reference's coin income on the day the
reference bought its (U + 1)-th:

    p(U + 1) = δ₋ · Y_ref(t_{U+1}).

- For the reference this is Rule S's price at every purchase, so note 88's
  completion, leave-one-out and balance rules hold on the reference as now.
- For anyone else the price is in what they have bought. It rises with
  every upgrade anywhere in town, as his "uniform cost multiplier" says.
  Y_ref grows geometrically in U because each level multiplies by k.
- What remains open is his 22:20 per-building split: "penalties apply more
  to buildings that are already upgraded ... outpaced somewhat by ... an
  implicit discount ... for new buildings". The candidate factor is
  k_b^(ℓ_i − ℓ̄), with ℓ̄ the town's mean level. Whether that factor keeps
  rules (a)–(c) for members off the reference goes into the same ask as
  candidate 14 (`docs/research-candidates.md`), which is already about
  members off the reference.

## 4. The leftover 1.2–1.5× gap (Part D item 1)

The gap is the extra inspiration per topic that a slower daily player
earns. It comes from real extra reviews: a slower player spends more
calendar days per topic and so sits more reviews. Under A3 study sets how
long the town works, and every review is study. Paying those reviews less
for the slower player would make income depend on pace rather than study,
against A3, and against M5's "doing badly honestly costs" read the other
way.

**Derived:** nothing closes the gap. Its only effect is on pricing. R1 has
to hold for the fastest plan follower, who earns least per topic, and the
slower player's extra per topic is slack. §2's R2 keeps that slack from
turning into abundance, because an extra pile buys only log_ρ of itself.
The 11-24 proposal's "extras that raise no income" is not needed.
