# Theory review: note 85, coin parameters from the balance objective (review 3)

**Verdict: fail, two findings and three corrections.** PP2's k*, QQ1 and
QQ2 are resolved, and so is QQ3 with one detail. The puzzle scale is now
outsized: a puzzle at the curated best is worth about tens of levels.

Two things fail:

- **RR1, incentive at the ceiling.** Anthony's "always some incentive …
  regardless of what state" is not honoured at the slowest member's
  ceiling, which covers about half its returns. It is deferred to
  monument pricing, which the note leaves to another note without stating
  what that pricing must deliver. The note's own O1 also fails there, and
  the cost is attributed to note 11 Prop. 1, which is not what forces it.
- **RR2, the puzzle budget.** F_max = κ rests on review 2's argument that
  the budget leaves note 11's sup unmoved. That argument was mine, and it
  is wrong on the joint class of pace and puzzle skill. The cost the note
  says is "sized in §2" is not sized there.

Reviewer: the thread that wrote reviews 1 and 2, not note 85 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `b086c49`
([note 85](../../theory/85-coin-parameters-from-the-balance-objective-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- The revision against review 2, note 11 (§1.1, §1.4, §2 Prop. 1 and
  Corollary 1), note 76 (D3, D4, Props. 2, 6 and 9, §3, §5), and note 82
  (§1 property I and its reading of Anthony's 21:42 words, quoted
  there).
- Prop. 3's exact form, the budget, rule B's split and k*, by hand.
- Review 2's toy model of Rule S (reference at λ = 1, N = 200, k = 2,
  prices of one day of the reference's income, gates
  L_ref(t_ℓ − 7)). It was run again with the slowest member's income
  multiplied by the budget κ = 3.3, to size the corner that pairs the
  slowest pace with a strong puzzler.

## Review 2's findings

| Finding | Status | Where |
|---|---|---|
| PP1 the least scale had lost its reason | Resolved in form | §1: a budget F_max = κ split in equal relative steps, r = κ^(1/P) − 1, about 6% at P = 20. The reason for the budget is RR2 |
| PP2 k's trade | Resolved | §2: k* is the largest k at which every puzzle at the curated best still beats the best single level, and compounding is named as the one input that could cap it lower. The derivation is conditional on the split (SS1) |
| PP3 the slowest member's ceiling | Stated, not resolved | Prop. 5 now gives the table and the 1/√κ estimate. The attribution and the incentive at the ceiling are RR1 |
| QQ1 rule B's gloss and comparator | Resolved | Prop. 3 leaves p's own bonus out of the sum. The existence question is replaced by k*, which absorbs early large shares (SS1) |
| QQ2 ℓ_max | Resolved | About 5 to 10 for the fastest reference |
| QQ3 the reference check | Resolved | Pointwise lower envelope, so nothing is refused. Which L the gates use is SS3 |

## What holds

- **Prop. 3's exact form.** Raising p from 0 to B̄_p, with the others
  at their bonuses, beats a level iff B̄_p/(1 + Σ_{q≠p} B_q) > (k − 1)·s_i.
  Right.
- **Rule B's split.** B̄_p = r(1 + Σ_{earlier} B̄_q) makes each opening
  multiply F by 1 + r, so the full set gives (1 + r)^P = κ. At P = 20,
  r = 3.3^(1/20) − 1 = 6.1%. Right. The bound at the ideal point,
  1 + 1.41(κ − 1) ≈ 4.2, is right.
- **k*.** If B̄ is fixed independently of k, the best-upgrade condition is
  k − 1 < [B̄_p/(1 + Σ_{q≠p})]/s_max at every open moment. So the largest
  admissible k is the formula given. The example (the first puzzle alone,
  with B̄ = 0.06 and s_max = 0.15) gives 1.4. Right.
- **The envelope reference.** By construction it is at or below every
  member's income and coins at each content state, so Prop. 5's O1
  argument for coin waits holds. The toy's 2% coin waits agree.

## Findings

**RR1 (at the ceiling, incentive is deferred to monuments, and O1 fails
there). Must fix.** The coordinator asked whether Anthony's requirement
is honoured or deferred. It is deferred.

*What the requirement says, and how it has been read.* Anthony (21:42,
as note 82 quotes him): the rewards for coin upgrades and puzzle
solutions must give "always some incentive to build them up … regardless
of what state they might be in". Note 82, which review 3 passed, read
that as part 1 of property I everywhere below the ceiling, plus a ceiling
"reached as rarely as the design can arrange". Note 85's property I keeps
that structure.

*What happens at the ceiling.* With every level bought, the remaining
incentives are two:

- A lesson reopens the coin side (D3).
- An open puzzle below its ideal point raises income (Prop. 2).

But Prop. 2's reward is a shorter wait for a goal. At the ceiling, the
only coin goals left are monuments. If no monument is open and
unaffordable for that member, a puzzle improvement shortens no wait at
all. Prop. 2's "every positive wait becomes W/f" is vacuous when there is
no wait. So the incentive to build up puzzles at the ceiling exists
exactly when a monument is in reach, and the note says only that
monuments "are the place to absorb this surplus, and are left to the
note that prices them". That defers the requirement for about half the
slowest member's course. It does not meet it.

*O1 fails there by the note's own definition.* O1 is "some open coin item
is affordable". At a ceiling no open item is unbought, so O1 is false.
Prop. 5 says "O1 holds: coin waits stay rare" and files the ceiling
under O2. Under the note's definitions, the slowest member fails O1 on
about 53% of returns (14% gate ceiling plus 39% everything bought), not
on 2%.

*The cause is not note 11 Prop. 1.* Prop. 1 and its Corollary 1 are about
money: a slower player is richer per lesson, so avoiding abundance needs
prices that outgrow κ. Here money is not what binds. The toy's coin waits
are 2%, and more income (RR2) mostly converts purchase days into ceiling
days. What runs out is items: lines end at the reference's ℓ_max, and
gates follow the reference's L. The forcing argument the note needs is a
different one, and I think it holds:

- L at the same content differs across the class by about κ, because L
  counts node-days.
- Any schedule of gates on L therefore over-opens for the slowest member
  or blocks the fastest.
- D4 rules out gating on content alone (note 76 §3).

The note should state that argument, or a better one, and drop the
Prop. 1 attribution.

*What a passing version needs here.* Either show that "rarely as the
design can arrange" is met, by the forcing argument above together with
the cost of the alternatives (gates on a slower member's L, or lines
past ℓ_max, both against O1 for the fastest or O3), or carry the
requirement into the rule. Property I part 2 would then read: at every
ceiling state of every class member, some monument is open and not yet
affordable, so a puzzle improvement and saving both shorten a real wait.
That is a requirement the monument pricing must meet. Note 85 should
state it as such, with D3's gates, and not leave it as "the place to
absorb surplus". Until one of these is done, I does not hold for the
slowest members in the stretch the note itself measures.

**RR2 (the budget's justification fails on the joint class, and its cost
is unsized). Must fix.** In review 2 I argued that a puzzle budget up to
κ leaves note 11's sup over the class unmoved, because the slowest member
is already κ times richer per lesson. That holds on the pace axis alone.
But the class is the product of pace and puzzle skill (§2 puts puzzle
skill "from none to the curated best" in it), so it contains the slowest
member with every puzzle at the curated best, at about κ² per lesson. The
sup moves. The note names this corner and says it is "sized in §2 with
the slow member's ceilings", but §2 sizes only the non-puzzler. In the
toy:

| Member | A purchase | Gate ceiling | Everything bought | Coin wait |
|---|---|---|---|---|
| Fastest, F = 1 or 3.3 | 100% | 0 | 0 | 0 |
| Slowest, F = 1 | 45% | 14% | 39% | 2% |
| Slowest, F = κ = 3.3 | 30% | 23% | 46% | 0 |

So the budget raises the slowest puzzler's days with nothing to buy from
53% to 69%. F_max = κ is then a choice. It is a defensible one: it
answers "outsized", and the cost saturates because items, not money, run
out. But it is not the free point that the "sup does not move" argument
claimed. Withdraw that argument, state the budget's cost with this
estimate, and give the reason the budget stops at κ rather than at some
other value. If no stated aim fixes the stopping point, say so plainly.

## Corrections

**SS1 (k* is derived given the equal-step split, and it is set by the
first puzzle).** With F_max fixed, the split decides k*. Equal relative
steps is a declared premise carried over by analogy with R3 ("late
puzzles do not fade"), with a reason given, which is acceptable as
note 82 review 1's LL1 accepted R3's own premise. But k* is then the
largest k given that split. A split that gives the earliest puzzles
larger steps, where shares are large, would raise k*. Say that k* is
conditional on the premise.

Also say that the binding moment is the earliest opening. A puzzle that
opens with one or two buildings (s_max near 1 or 2/3) gives
k* ≈ 1 + r/s_max, about 1.06 to 1.09. That would make levels nearly
worthless for the whole course. The 1.4 depends on the first puzzle
opening at about ten buildings, which the DAG decides. State the
dependence, and what the construction does if the first opening is that
early.

**SS2 (what k* means for the late game).** At k* ≈ 1.4 a late level pays
toward a monument only more than about 2.5·n days off, about 500 days at
n = 200. So late in the course levels are not investments at all, and
coin build-up there consists of puzzles, which pay only toward monuments
(RR1). The note says this for levels. Say it for the coin side as a
whole, because it makes RR1's monument requirement carry the late
game.

**SS3 (which L the envelope's gates use).** The reference is now a
pointwise envelope of income and coins over the class. τ(ℓ) needs an L
path and a time t_ℓ. Say which: the fastest member's, which has the
least L at each content state, or the envelope of L. The 1/√κ estimate
assumes the fastest member's.

## Common-sense look

- **The fastest player.** A level a day, a new building nearly bought out
  after each lesson, and the last level as the content ends. Good.
- **A puzzler.** Now good. A puzzle at the curated best adds about 6% to
  income for the rest of the course, which is worth tens of levels. A
  record solution feels like a record.
- **A slow learner (15 minutes a day).** Unchanged from review 2, and it
  is the part I would not ship as stated. Each lesson's new building is a
  pleasant burst. Then, on most days until the next one, there is
  nothing to buy. If they also like puzzles, that rises to about seven
  days in ten, and improving a puzzle then earns coins with nothing to
  spend them on unless a monument is waiting. That is the player with
  the least time, finding the game idle most days. Whether it feels alive
  depends wholly on monuments, and the note leaves monuments unspecified.
- **Neglected.** Outside O1, as §5 says. A review restores income and
  moves no price.
- **Late, at k* ≈ 1.4.** Levels read as flourishes with a small
  production bonus. That is fine to look at, and puzzles are now the
  real investment.

## What a passing version needs

Settle the ceiling: either the forcing argument with the alternatives'
costs, or a stated requirement that a monument is always in reach at
every ceiling state. In either case, correct O1's claim and the Prop. 1
attribution (RR1). Withdraw the "sup does not move" justification, size
the slow-puzzler corner, and give the budget's stopping reason or say
that it is chosen (RR2). Qualify k* by the split and the first opening
(SS1), extend SS2's reading to the coin side, and name the gates' L path
(SS3).
