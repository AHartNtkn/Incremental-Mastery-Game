# Theory review: note 85, coin parameters from the balance objective (review 2)

**Verdict: fail, three findings and three corrections.** NN1 to NN3 and
OO1 to OO3 are resolved in form. The sum replaces the product, gates now
run δ₊ ahead of a single reference, so the puzzle spread no longer moves
any gate. The end is stated correctly, and Prop. 4 uses the building's
share. Rule B's existence condition is right as a condition (QQ1 is
about how the note glosses it).

But three things fail:

- rule B takes the least puzzle scale for a reason that no longer holds,
  and the least scale makes a perfect puzzle worth about one day's coins
  late in the course. That is not the "outsized effect" Anthony asked for
  (PP1);
- the trade the note names for k has almost no cost in note 11's robust
  measure. So recording k = 2 as a stopgap rests on the wrong trade, and
  a derivation the note has not tried is open (PP2);
- the slowest class member is at a ceiling on about half its daily
  returns, not "only between lessons" or "late in the course". That is
  the size of the cost the note accepts in escaping note 11 Prop. 1, and
  the note must state it (PP3).

Reviewer: the thread that wrote review 1, not note 85 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `d83322e`
([note 85](../../theory/85-coin-parameters-from-the-balance-objective-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§1–5 against review 1, note 11 (§1.1 the class and calibration,
  λ ∈ [0.3, 1] a day, N ≈ 200 topics; §1.4 the robust vector
  m(D) = (sup β, sup α, …) and its Pareto front; §2 Prop. 1 and
  Corollary 1), note 76 (D1–D5, Props. 6–9, §3), and Anthony's words as
  the note quotes them, with `docs/vision/anthony-in-his-own-words.md` and
  `docs/principles.md` (3, 13) searched for anything that weighs k.
- Rule B's existence condition, by hand.
- Rule S, by a toy simulation. The reference (λ = 1 lesson a day, N = 200,
  k = 2, u = m̄ = 1, F = 1, free openings) buys the cheapest open level
  whenever it can afford it. Each level's price is fixed, at one day of
  the reference's income, when the reference first needs it. Gates are
  τ(ℓ) = L_ref(t_ℓ − 7), with L the integral of buildings held. The same
  prices and gates are then played by slower members (λ = 0.5 and 0.3),
  counting each daily return as a purchase, a gate ceiling, a full
  ceiling (every building at ℓ_max), or a coin wait. It has no puzzles,
  reviews or monuments. It sizes effects. It does not replace the
  simulator that Rule S names.

## Review 1's findings

| Finding | Status | Where |
|---|---|---|
| NN1 the product breaks the gates | Resolved | §1 adopts Anthony's sum. Prop. 3 uses the level's real factor 1 + (k − 1)·s_i. Gates are τ(ℓ) = L_ref(t_ℓ − δ₊), so the puzzle spread no longer enters any gate, and D3 holds whatever it is. The scale is PP1 |
| NN2 end times | Resolved | The reference buys ℓ_max at t_c. Richer members' lines finish earlier, but each lesson adds a new line. The vacuous cancellation is dropped. The size of "between lessons" is PP3 |
| NN3 k's role | Resolved in form | §2 lists what k sets. The conclusion drawn from that list is PP2 |
| OO1 note 11 | Resolved in form | O2 is asked of the reference only, and abundance for richer members is accepted as note 82 Prop. 5's trade. The size is PP3 |
| OO2 Prop. 4's share | Resolved | Saturation at a price ratio above 1 + (k − 1)·s_i |
| OO3 one reference | Resolved | The fastest-paced member without puzzles, checked as the lower envelope in income and in cumulative coins. QQ3 is what happens if that check refuses |

## What holds

- **Rule B exists exactly when the note says.** Write c(t) = (k − 1)·s_max(t).
  Take any B̄ and let t_p be the time that binds p. Then B̄ = c(t_p)(1 + Σ_{S(t_p)} B̄)
  is a linear system whose row p has the sum c(t_p)·P(t_p). If every one
  of those is below 1, the spectral radius is below 1, and the least
  solution exists. If c(t)·P(t) ≥ 1 at some t, the symmetric bound at
  that t has no finite solution. So "iff c·P < 1 at every t" is right.
- **The bonus at any score.** B_p(1) = 0 and B_p(g_best) = B̄_p. It is
  strict and bounded at the ideal point by
  log(1.1/0.1)/log(1.1/0.2) = 1.41 times B̄_p, which checks.
- **Prop. 4 with the share, O3 and Prop. 6** are right as stated.
- **D3 now holds for every puzzle scale**, because the gates no longer
  depend on the spread. This was the substance of NN1.

## Findings

**PP1 (the least puzzle scale has lost its reason, and it is not
outsized). Must fix.** Rule B takes the least B̄ because "a larger B̄
would only widen the spread, which §2 must then absorb". In the first
version §2 absorbed the spread through the gate lead δ₊·ρ. Now it does
not: gates are set on the reference alone. A larger B̄ moves no gate,
no price and no O1 guarantee. It only makes a strong puzzler richer at
the same content.

The least scale is small. On the reference path, with shares near 1/n,
the binding bound gives B̄ = c/(1 − cP) and a spread of 1/(1 − cP):

| Buildings n | Open puzzles P | B̄ per puzzle (k = 2) | Spread 1 + Σ B̄ |
|---|---|---|---|
| 5 | 2 | 0.33 | 1.67 |
| 20 | 5 | 0.067 | 1.33 |
| 100 | 10 | 0.011 | 1.11 |
| 200 | 10 | 0.005 | 1.05 |

So a puzzle opened late, solved to the curated best, adds about 0.5% to
income. That is one level on one building, which under Rule S costs one
day of coins. Anthony asked that puzzles have "an outsized effect … the
best upgrades possible". The least scale meets "best" by a hair and
misses "outsized". Derive the scale from what now limits it, which is
the class's abundance (PP2), not the gates.

**PP2 (the trade named for k costs almost nothing in the stated measure;
test the derivation before recording a stopgap). Must fix.** The
coordinator asked whether any stated objective settles k. I searched
note 11, note 14, note 76, the principles and Anthony's words. None
fixes k outright. But the note's reason for leaving it open is wrong,
and the stated objectives go further than the note uses.

- *The named cost is about zero.* §2 says no objective weighs "a level's
  reward against a strong puzzler's time at a ceiling". Note 11 §1.4
  measures abundance robustly, as sup over the class. The note already
  accepts members far richer per lesson than the reference: the slowest
  member has κ ≈ 3 times the time per lesson, at about the same income
  (PP3). A strong puzzler whose coins per lesson stay below that member's
  does not raise sup α. At rule B's scale the spread is 1.05 to 1.7
  (PP1), far below κ. So, in the stated measure, k's effect on the
  puzzler is free.
- *The real trade is elsewhere.* Larger k shortens a level's payback.
  A level on a building of share 1/n pays toward a goal only if the goal
  is more than n·δ₋/(k − 1) days off. At k = 2 and 200 buildings, that is
  200 days: late in the course no level pays as an investment toward any
  monument less than about seven months away. That bears on Anthony's
  "always some incentive" and "upgrades that reward", and it pushes k up.
  Against it stand note 76 Prop. 6 (compounding is a time preference,
  stronger as levels pay more, where a ceiling binds) and rule B's
  existence bound k < 1 + 1/(s_max·P). Those push k down or cap it.
- *A derivation the note has not tried.* Under the sup criterion, the
  puzzle scale can rise at no cost until a strong puzzler's coins per
  lesson reach the slowest member's. That fixes the total puzzle scale
  from the class (and answers PP1's "outsized"). Rule B's lower bound
  must sit below that budget. That gives an upper limit on k of about
  1 + (κ − 1)/(κ·s_max·P), taken over the course. If compounding has no
  stated bound, k would be the largest value this admits, chosen for the
  payback above. If note 76's Prop. 6 residual does need a bound, that
  bound is the missing input, and an ask could name it.

Either way, "no stated objective weighs it" does not hold as written.
Carry out this route, or show where it fails, before recording k as a
stopgap. Anthony's objection to leaving numbers to playtests applies
here exactly. If the route fails, the note should say which input is
missing (for example a bound on Prop. 6's residual) and not call the
trade unweighable.

**PP3 (the slowest member's ceiling is half its course). Must fix.** In
escaping note 11 Prop. 1, the note accepts that richer members reach the
investment ceiling. It then sizes this: "only between lessons, which a
lesson reopens" (Prop. 5), and "late in the course" (§4). Note 11's own
Prop. 1 shows the slower member is richer per lesson by κ. Gates on L
also open faster for it, because L counts node-days. In the toy model,
the share of each member's daily returns, with the reference at λ = 1:

| Member λ | Days | A purchase | Gate ceiling | Every level bought | Coin wait |
|---|---|---|---|---|---|
| 1.0 (reference) | 199 | 100% | 0 | 0 | 0 |
| 0.5 | 398 | 76% | 7% | 15% | 2% |
| 0.3 (slowest) | 663 | 45% | 14% | 39% | 2% |

A rough analytic check agrees. At the same content, the slow member's L
is about κ times the reference's, so its gates pass the reference's
ℓ_max from about 1/√κ of the content onward. For κ = 3.3 that is the
last ~45% of the course.

So the slowest member has nothing to buy on more than half its returns.
On about 40% of them only a lesson reopens anything, and lessons come
about every three days for that member. Reviews reopen nothing there,
which is §4's stated D4 weakening, and it covers much of the course, not
its end. O1's coin waits stay rare (2%), which is right. The failure is
O2, "money that matters", for the player with the least time. This may
be the right trade under note 11 Prop. 1. But the note must state its
size (as a measurement the simulator will make, with this estimate), say
which members and how often, and stop describing it as between lessons
or late.

## Corrections

**QQ1 (rule B's gloss and its comparator).**

- "That holds whenever fewer puzzles are open than buildings divided by
  (k − 1)" reverses the direction. s_max ≥ 1/n always, so P < n/(k − 1)
  is necessary, not sufficient. Early on it is strict. With one building,
  s_max = 1, so at k = 2 no puzzle may be open. With two unequal
  buildings, s_max is about 2/3, so at most one puzzle may be open. The
  note should say what the construction does there, whether it refuses
  the content or delays the puzzle.
- Rule B puts p's own bonus inside its Σ. Raising p from 0 to B̄ with the
  others at their best beats a level iff B̄ ≥ c(1 + Σ_{q ≠ p} B̄_q). The
  note's form is stricter by a factor 1/(1 − c), so it is not the least
  vector for the property it states. Use the exact form, which also
  relaxes existence to c(P − 1) < 1, or say why the stricter one is
  wanted. PP1 may make this moot.
- Near the existence edge the spread 1/(1 − cP) is unbounded. Report it
  from the construction.

**QQ2 (ℓ_max for this reference).** "About a dozen" uses λ = 0.5 and a
400-day course. The reference is now the fastest member, at λ₊ = 1 over
about 200 days. The formula gives ln(200)/1 ≈ 5, and the toy, with its
discrete early rounds, gives 10. Restate it for the reference the note
uses.

**QQ3 (if the reference check refuses).** Note 11 §2 warns that when
income grows with memory, faster learners by ability can earn more at
the same content. If any member falls below the reference's income or
coins, the construction refuses. Then Rule S has no schedule at all. Say
what is done then: take the pointwise lower envelope, or refuse the
content.

## Common-sense look

- **The reference (an hour a day).** A level a day, a new building's line
  bought nearly whole after each lesson, and the last level bought as the
  content ends. This is Anthony's 22:20 picture.
- **A puzzler.** Nothing breaks any more, which is NN1's fix. But a
  record solution to a hard puzzle, late in the course, is worth about
  one day's coins, the same as tapping one building up a level. A player
  who spends an evening beating the curated best would feel cheated. I
  would not be proud of that, and PP1 shows nothing now forces it.
- **A slow learner (15 minutes a day).** Never blocked, which is good:
  every lesson brings a building whose line they can buy out at once,
  and that is a pleasant moment. Then, on most days until the next
  lesson, there is nothing to buy, and on about 40% of their days
  everything in the town is bought. Coins pile up toward monuments, and
  reviewing does not reopen anything. This is the "so much money that
  spending is meaningless" Anthony named, aimed at the player with the
  least time, who most needs the game to feel alive. It may be the
  unavoidable side of note 11 Prop. 1. Monuments are the only sink there,
  so how they are priced against this member decides how it feels, and
  the note should say so.
- **Neglected.** Outside O1's guarantee, as §5 says. A review restores
  income and moves no price. Slower, not punished.
- **The end.** Fixed: no busy work after the content, and for richer
  members the newest buildings' cheap catch-up.
- **Late, at k = 2.** A level pays for itself only over hundreds of days
  (PP2), so levels are really flourishes that happen to produce. That is
  fine to look at. But calling them investments late in the course
  overstates it.

## What a passing version needs

Derive the puzzle scale from what now limits it, the class's abundance
under note 11's sup criterion, instead of the least that beats a level
(PP1). Redo k's paragraph against the real trade: payback against
compounding and rule B's bound. Either carry the derivation through or
name the missing input (PP2). State the slowest member's ceiling share
with this estimate and the simulator measurement, and correct "between
lessons" and "late" (PP3). Fix rule B's gloss and comparator (QQ1),
ℓ_max for the fastest reference (QQ2), and the fallback if the reference
check refuses (QQ3).
