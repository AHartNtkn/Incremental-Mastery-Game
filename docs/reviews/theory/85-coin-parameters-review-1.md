# Theory review: note 85, coin parameters from the balance objective (review 1)

**Verdict: fail, three findings and three corrections.** The parts that
replace the town-wide index hold up. Prop. 1 (the puzzle factor stays out
of every price), Prop. 2 (with F outside prices, a puzzle improvement
always pays), the per-building line, the free first opening that Rule S
derives, the reading of review 15's two failures and D1, D2, D4 and D5
all check out.

But three things fail:

- the product of puzzle factors makes the class's income spread
  exponential in the number of puzzles. Rule S's gate lead δ₊·ρ then
  outruns the course, so gates vanish and D3 fails. Prop. 3's case
  against Anthony's sum uses the wrong comparator, and the sum survives
  it (NN1);
- the end-of-content times are inverted, and "the penalty and discount
  cancel at completion" is vacuous (NN2);
- k is not presentation-only. It sets the puzzle scale and with it ρ, the
  gate lead and whether D3 holds (NN3).

Reviewer: the thread that reviewed notes 79 to 82, not note 85 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `6a8d88f`
([note 85](../../theory/85-coin-parameters-from-the-balance-objective-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§1–5 against note 76 (D1–D5; Prop. 7; Prop. 8's three conditions;
  Prop. 9; §3, the index L), note 11 §1.1 (the class and its calibration,
  δ₋ = 1 day, δ₊ = 7 days, κ = λ₊/λ₋ ≈ 3) and §1.4 with §2 Prop. 1
  (blocking and abundance), note 82 (R1–R4, I(θ, η), the ε-form), note 84
  Prop. 1, and `docs/reviews/tools/game-review-15.md`.
- Anthony's words as the note quotes them (22:10, 22:20, and 2026-11-24
  15:59 in `docs/vision/anthony-in-his-own-words.md`).
- Every formula by hand, and ρ and the gate lead for product against sum
  by a short script (below).

## What holds

- **Prop. 1.** W' < W iff f^β·G − M < f(G − M), so iff
  M < G(f − f^β)/(f − 1). Every goal passes through larger stocks, so a
  puzzle factor in a price lengthens some wait. Right.
- **Prop. 2.** No coins spent and no price moved, so every positive wait
  becomes W/f. It needs X > 0, which the free opening gives. Right.
- **Prop. 3's algebra.** Under the sum, W'/W = (1 + Σ)/(1 + Σ + ΔB), and a
  puzzle of full bonus B̄ beats a factor f while 1 + Σ < B̄/(f − 1). The
  step from "a puzzle's effect does not depend on the other puzzles" to
  F = Π φ_p is right: log F is then additively separable. What is wrong
  is the premise and the comparator (NN1).
- **The factor.** φ_p(g) = ((1 + ε)/(g + ε))^(a_p) is 1 at g = 1, strict,
  bounded by ((1 + ε)/ε)^(a_p) and nearly scale-free above ε. Note 76
  Prop. 8's conditions hold for it, as review 3 of note 82 found for the
  rate.
- **§3.** Y(t₁) = 0 makes every opening free under Rule S, and with no
  index an opening adds production and moves no price, so review 15's
  finding 2 is removed. A price that depends only on the level bought
  means no learning action changes a price, which is D2 directly.
- **ℓ_max.** With dℓ/dt = 1/(nδ₋) and n ≈ λt, ℓ ≈ ln(t/t₁)/(λδ₋), about
  a dozen at λ = 0.5 a day over 400 days. Right.
- **The discount sum.** Levels 1…j at ratio g cost about p(j)·g/(g − 1).
  Right.
- **The monument threshold.** A level of share s pays toward a monument
  iff p < (k − 1)·s·(G − M). With p = δ₋·Y and s = 1/n on the reference
  path, that is (G − M)/Y > n·δ₋/(k − 1). Right.
- **Prop. 6.** Every flourish is a level, so a flourish never stands open
  without an investment beside it. Only monuments are pure goals, and
  note 84 Prop. 1 makes the investment ceiling D3's job. This answers
  review 15's finding 1.

## Findings

**NN1 (the product breaks Rule S's gates, and the sum is not refuted).
Must fix.** This is the claim the coordinator asked to scrutinise, and it
fails on three counts.

*The product makes ρ exponential in the number of puzzles.* §2 puts
puzzle skill "from none to the curated best" in the class. At the same
knowledge, the best puzzler's income is the non-puzzler's times
Π φ_p(g_best) ≥ k^P, with P the puzzles open. So ρ ≥ k^P times the pace
spread. Rule S opens every gate δ₊·ρ ahead of the reference frontier.
With the note's own pace spread of 3 and k = 2:

| Open puzzles P | Product: ρ | gate lead | Sum (B̄ = k − 1): ρ | gate lead |
|---|---|---|---|---|
| 3 | 24 | 168 days | 12 | 84 days |
| 6 | 192 | 1,344 days | 21 | 147 days |
| 10 | 3,072 | 21,504 days | 33 | 231 days |
| 20 | about 3 million | far past any course | 63 | 441 days |

Under the product, the lead passes the ~400-day course at P = 6. Then
τ(ℓ) = L_ref(t_ℓ − δ₊·ρ) evaluates L_ref before the start, which is 0,
so every level is ungated. D3 fails ("side progress below any L is
finite" no longer holds), and a puzzler buys the whole town early, with
nothing that learning can reopen. Rule S chose the smallest a_p to keep
the spread small. That does not help, because the spread is in the
exponent.

*"ρ near 3" is not note 11's number.* Note 11's κ ≈ 3 is a ratio of
lesson paces, λ₊/λ₋. ρ is a ratio of incomes at the same knowledge. Those
differ by memory (m̄) and by puzzles, not by lesson pace. Nothing in the
note or note 11 measures ρ. It must come from the simulator, as Rule S
says for everything else, and the note should not quote it as a few
weeks.

*Prop. 3's case against the sum uses the wrong comparator.* It compares a
puzzle with f = k, "one building in a one-building town". In a town of n
buildings, a level raises income by 1 + (k − 1)/n, not k (OO2). Against
that, a puzzle under the sum beats a level while
B̄/(1 + Σ) > (k − 1)/n. With B̄ = k − 1 and s puzzles solved, so
Σ = s(k − 1), that holds for k = 2 while s < n − 1: while fewer puzzles
are solved than there are buildings, less one. Puzzles and buildings
both open by learning, so whether that holds through the course is a
question about the DAG, not a refutation. B̄ can also be sized against n.

*The independence premise is the note's, not Anthony's.* Anthony asked
that bonuses "add together and then multiply the coin income" and that
puzzles be "the best upgrades possible". The note turns that into "a
puzzle's effect on every wait does not depend on the other puzzles'
state", which is stronger than both. He did say "we don't necessarily
need them to all multiply together". That permits the product, but the
note adopts it on a derivation from its own premise, and that premise
produces the table above.

So the sum keeps ρ linear in P and Rule S's gates inside the course, and
it meets "best upgrade" in the comparison Anthony's words support
(against a coin level, while the town is wider than the puzzles solved).
The product keeps "best upgrade" in every state and loses D3. A passing
version needs either the sum with B̄ derived against the level's real
share, or a form whose spread is bounded independently of P (a cap on F,
say), with ρ measured, and in either case the gate lead checked against
the course length.

**NN2 (the end-of-content times are inverted, and the cancellation is
vacuous). Must fix.** ℓ_max is "the frontier at t_c" of the reference
town, which is the class's lower envelope. So the reference member buys
ℓ_max at t_c by construction and has nothing left: its remaining time is
0, not δ₊·ρ. A richer member at the same knowledge can afford the last
levels once their gate opens, at L_ref(t_c − δ₊·ρ), so it finishes about
δ₊·ρ before t_c. It then sits at a full side ceiling (every level bought)
that learning cannot reopen, because there are no levels past ℓ_max. That
is the opposite of the note's "δ₊·ρ for the poorest, δ₊ for the
richest", and it is the "busy work … when the game is essentially over"
in reverse: a stretch with nothing to buy before the content ends. It also
contradicts Prop. 6's "reaches that ceiling only after a week without
learning" for the end of the course.

"The penalty and the discount cancel at completion, by construction"
says p(ℓ + 1)/p(ℓ) falls to k once n and Ψ stop growing at t_c. But no
level is priced at or after t_c: ℓ_max is the last one, priced at
Y(t_c). The last ratio is k times the growth of n·Ψ between t_{ℓmax − 1}
and t_c, which exceeds k unless growth stopped before t_c. So the
cancellation is never observed in any price. State what O3 asks in terms
of the time each class member has left at t_c, and fix ℓ_max and the
gates so that this time is what O2 and O3 want for every member.

**NN3 (k is not presentation-only). Must fix.** §1 sets
a_p = log k / log((1 + ε)/(g_best + ε)), so Π φ_p(g_best) = k^P. k
therefore sets the puzzle spread, ρ, the gate lead δ₊·ρ and, by NN1,
whether D3 holds at all. It also sets the monument threshold
n·δ₋/(k − 1), which the note mentions and then sets aside. "Every
requirement above holds for every k > 1" is false. Whether k matters
under the sum depends on how B̄ is derived, which NN1's fix decides.
State k's role after that fix.

## Corrections

**OO1 (O1 and O2 against note 11).** Note 11 §1.4 states blocking and
abundance as long-run fractions over the class. Its §2 Prop. 1 shows that
requiring zero of both robustly forces steep price growth. O1 and O2 are
pointwise ("at every return gap, for every player"), which is note 11's
zero case. O2 is also weaker than note 11's abundance ("not every item"
against more than the slots plus one). The note should either show how
Rule S escapes Prop. 1 (its prices are tied to a single reference income,
which may be the escape) or state where O1 and O2 depart from note 11
and why. "Made precise as note 11 did" is not yet shown.

**OO2 (Prop. 4: a building's output is not the town's income).** "The
wait for its next level changes by the factor (p(ℓ + 1)/p(ℓ))/k" treats
the level's factor k as a factor on the whole income. A level multiplies
one building's output, a share s of X, so town income rises by
1 + (k − 1)s. The line saturates in Anthony's sense well before the price
ratio passes k. The penalty is stronger than stated, and the discount
argument is unaffected. Restate Prop. 4 with s.

**OO3 (two references).** Rule S's reference is the least income in the
class, so it has no puzzle skill and F = 1. O3's t_c has "every puzzle at
the curated best", and Prop. 5's ratio uses Ψ = m̄·F growing on the
reference path. With F = 1 on that path, Ψ is m̄ alone. Name one
reference, or say which is used where.

## Common-sense look

I played the economy through as five players.

- **Early.** Openings are free, so the first taps produce at once. A
  level costs a day of the reference income, and a new building's early
  levels are cheaper still, so a new player has about one purchase a day
  and a cheap burst after each lesson. That is a good opening, and it is
  what Anthony asked for at 22:20.
- **A puzzler, under the product.** After a handful of puzzles near the
  curated best, income is many times anyone's at the same knowledge, the
  gates are behind them (NN1), and every level of every building is
  bought within days. The town is finished and the coin side is dead for
  the rest of the course. The players most engaged with the puzzles get
  the worst coin game. I would not be proud of that, and it is the first
  thing a playtester who likes puzzles would notice.
- **Neglected.** Income sags by m̄, prices hold, and a level costs more
  than a day. A review restores it without touching a price. That feels
  slower, not punished, as with note 82. But a neglected player is below
  the lower envelope that O1 binds for, so "one purchase a day" no longer
  holds for them. The note should say they are outside the guarantee.
- **The end.** Under NN2, the richest players run out of levels about
  δ₊·ρ before the content ends, and only monuments remain. That is the
  dead stretch Anthony wanted removed, moved earlier.
- **Late.** At k = 2 and a dozen levels, a building's output reaches
  about 4,096 times its first. Those numbers read fine, and each level is
  a visible flourish, which is a better sink than note 82's single
  ladder.

The structure is right: per-building lines, free openings, prices that
depend only on the level, puzzles outside prices. The parts that would
feel bad all come from the spread between players, which the product
makes exponential and the end of the schedule does not absorb.

## What a passing version needs

Replace the product, or bound its spread, so that ρ is measured and the
gate lead stays inside the course; restate Prop. 3 against a level's real
share (NN1). Fix the end so that each class member's time left at t_c is
what O2 and O3 ask, and drop the vacuous cancellation (NN2). State k's
role after NN1's fix (NN3). Relate O1 and O2 to note 11 (OO1), restate
Prop. 4 with the building's share (OO2), and name one reference (OO3).
