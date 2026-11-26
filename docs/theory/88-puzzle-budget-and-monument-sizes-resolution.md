# 88. The puzzle budget, the level factor and monument sizes, from the objectives

**Status:** research (Claude, 2026-11-26). Review 1 failed
(`docs/reviews/theory/88-puzzle-budget-and-monument-sizes-review-1.md`)
and its findings are applied. Result: the stated objectives do not fix
the puzzle budget, k or the monuments' share. Each is pushed toward a
limit (budget and k toward their floors, φ toward 0) that a stated aim
forbids, and no source says how far short of that limit to stop. The
missing inputs are objective statements, not mathematics, so no research
ask can be built (`docs/research-asks.md` A2 and A4's first exit) and no
value is computed until they exist. Nothing types a value for any of
them (Anthony, 2026-11-26 23:08). Governs: Rule B's budget and split, the
level factor k, monument sizes D_j (note 85).

**The question.** Note 85 left two "stated choices": the puzzle budget
F_max = κ and the monument sizes D_j. It derived k* from the budget. Can
the objectives fix all three, so that every one is computed from the
reference path?

**Inputs.** Note 85 (Props. 1–8, Rules S, B, M, k*); note 11 §1.4 (the
measured quantities β, α, γ) and note 12; note 76 (D1–D5, Prop. 6);
Anthony's requirements as note 85 quotes them.

## 1. The budget: "best" gives a floor, "outsized" is unmeasured

**What the budget does not touch.** Rule S prices levels in income, and
Rule M prices monuments on the reference path, which has F = 1. So O1
and O3, for every member, and D1–D3 and D5 hold for every budget (note
85 Prop. 5, Rule M, §4). D4's weakening for slower members is set by the
last gate τ(ℓ_max) = L_ref(t_c − δ₊), which is independent of the budget
as well.

**Proposition 1.** A larger budget moves no price and opens nothing. It
only raises the income of members who solve puzzles. At a fixed content,
more income can only bring a full ceiling earlier, so it weakly raises
those members' blocking and abundance (note 11's β and α), and it raises
growth γ. The one stated aim it serves is Prop. 3 of note 85, Anthony's
"best upgrades possible": each puzzle at the curated best beats the best
single level at every moment it is open. So the vector pushes the budget down to
the least that meets that aim. ∎

But Anthony asked for more than "best": puzzles should have "an outsized
effect" (22:10). Review 1 (VV3), as review 2 of note 85 (PP1) did, shows
that the least budget makes a late puzzle at the curated best worth about
one level on one building, (k − 1)/n of income. That is not outsized. So
"outsized" sets a floor above Rule B′'s, and no source says how large.

**Rule B′ (the floor from "best").** With c(t) =
(k − 1)·s_max(t) on the reference path, B̄ is the least vector with

  B̄_p ≥ c(t) · (1 + Σ_{q ≠ p, open at t} B̄_q)  for every t and every p open at t.

It is the least fixed point of a monotone map, computed by iterating from
B̄ = 0. A finite one exists iff c(t)·(P(t) − 1) < 1 at every t, with P(t)
the puzzles open at t. Otherwise the construction refuses k. So k has a
computed ceiling, 1 + min_t 1/(s_max(t)·(P(t) − 1)). B_p(g) keeps note
85's log gap form with this B̄_p. Monument puzzles count from their
purchase on the reference path, as in Rule M. Every puzzle then ties the
best level at its tightest moment, which is note 85's k* condition read
the other way. Any budget the outsized requirement fixes must be at least
this, at every puzzle.

## 2. k and the monuments' share are not fixed by the sources

**k (review 1, VV2).** Every coordinate of note 11's vector weakly prefers
a smaller k (§1 and Prop. 1: a smaller k lowers the floor of the budget,
puzzlers' income and growth γ, and Rule S makes non-puzzlers indifferent).
The stated aim that resists it is "always some incentive to build them up
… regardless of what state they might be in" (21:42). Every k > 1 meets
those words, since a level always adds income (note 85 §2). A stronger
reading needs a horizon within which a level must repay its price: its
round, δ₊, the course, or the next monument. No source names one, and
the payback must integrate x_i over the horizon because memory m_i grows
from about 1.55 to 5 within a round late in the course. So the
objectives push k toward 1 with no floor above it. That is A4's first
exit: the objective ties across k.

**φ (review 1, VV1).** Monuments open by units, so members richer than
the reference can buy each one as it opens, and a monument covers almost
none of their returns. Raising φ instead removes L-gated levels, which
are what those members buy ahead with. In review 1's toy the slowest
member's everything-bought share rises from 39% at φ = 0 to 58% at
φ = 0.6, and the monument-wait share stays at 0–1%. So the vector points
to φ → 0, which makes a monument nearly free. That contradicts what
monuments are for, goals bought with coins (note 76, Anthony 19:29).
No source says what a monument's price should achieve (whose saving, for
how long), so the vector gives no interior φ.

**What would fix them.** Four objective statements, each the kind of
statement Anthony's balance target already is:

1. *How large "outsized" is:* what a puzzle at the curated best should be
   worth, in a measure the game has (for example relative to a lesson's
   pace, or to a day of coins). With it, the budget is the larger of that
   and Rule B′, computed.
2. *The horizon of "an incentive to build up":* within what span a level
   must repay its price. With it, k is the least value that meets it on
   the reference path, computed from the integral of x_i.
3. *What a monument's price is for:* whom it should make save, and for
   how long, in the game's measures. With it, D_j follow on the reference
   path, under Rule M's refusal.
4. *The longest absence the coin schedule must serve (δ₊).* Note 85
   takes δ₊ = 7 days from note 11 §1.1's calibration, "a week away",
   which no source derives or states as a target. It sets Rule S's gate
   lead. δ₋ = 1 day is derived: the game plans and stamps practice on
   whole days (decision 2026-11-26 "The game stamps practice on the
   memory model's day lattice"), so a return more often than daily finds
   no new work, and one day is the shortest gap that changes anything.

Each is an objective, not an unknown about a fixed objective, so the
research-ask construction stops at A2 and none is sent. Until they exist
the coin economy has no valid k, budget or monument prices.

## 3. What this changes now

- Note 85's κ ≈ 3.3, r ≈ 6% and k* are withdrawn as inputs. Rule B′ is
  the budget's floor, not the budget.
- k, the budget and D_j are not determined. Nothing types a value for
  any of them, as a stand-in or otherwise. The functions in
  `game/src/core` that implement Rules S, B and M take them, once
  determined, from the reference path, and refuse until then.
