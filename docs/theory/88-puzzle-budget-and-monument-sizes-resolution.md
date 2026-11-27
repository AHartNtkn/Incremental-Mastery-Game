# 88. The puzzle budget, the level factor and monument sizes, from the objectives

**Status:** research (Claude, 2026-11-27); §4 awaits independent review.
§4 derives the budget and k from Anthony's 2026-11-27 rules, given one
horizon h. Before that: review 1 failed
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

**What would fix them.** Four objective statements (the fourth now stated), each the kind of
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
4. *The longest absence the coin schedule must serve (δ₊).* **Settled
   2026-11-27:** Anthony stated it ("if you can guarantee at least 7
   days, that's better than I would actually ask for",
   `docs/vision/anthony-in-his-own-words.md` §6), so δ₊ = 7 days is a
   sourced objective. It sets Rule S's gate lead. δ₋ = 1 day is derived: the game plans and stamps practice on
   whole days (decision 2026-11-26 "The game stamps practice on the
   memory model's day lattice"), so a return more often than daily finds
   no new work, and one day is the shortest gap that changes anything.

Each is an objective, not an unknown about a fixed objective, so the
research-ask construction stops at A2 and none is sent. Until they exist
the coin economy has no valid k, budget or monument prices.

## 2a. What idle-game practice says about the four (2026-11-27)

Anthony asked whether these have standard answers in idle and
incremental games. The published design write-ups were read for each.

| Target | What practice does | Why, as stated | Adoptable? |
|---|---|---|---|
| 1. Size of "outsized" | Side-system and prestige multipliers vary widely: milestone ×2 stacks (AdVenture Capitalist), sub-prestige about ×5 (Egg, Inc.), ×16 at 500 generators (Realm Grinder). Prestige currency typically grows as about the square root of a run's earnings (Realm Grinder doubles at 4× earnings; AdVenture Capitalist 3–4×; Cookie Clicker 8×; Egg, Inc. 128×) | No source gives a reason for any size relative to ordinary upgrades | No: the range spans orders of magnitude, with no rule |
| 2. Payback horizon of an upgrade | No source states a payback or return-on-investment target. Cost multipliers of 1.07–1.15 per purchase are common (Clicker Heroes 1.07, Cookie Clicker 1.15) | "The common appearance of the same multipliers across different games suggests that the curves … are balanced and satisfying" (Tuts+). One designer (Guan) picks cost ×1.15 against production ×1.1 "to slow down the rate of progression", with no test data | No: the stated basis is that other games used it, which is convention by trial and error |
| 3. Monument saving time | No source gives a saving-length target for a large purchase. Timed sinks lengthen geometrically (Guan: 20 minutes, 5 hours, 2 days, matching check-ins "once an hour, then a couple times a day, and eventually once a week") | Re-engagement at the player's natural check-in rhythm | Partly: the shape (wait matched to the player's return gap) agrees with note 85's δ₋ pricing, but no length for a big goal |
| 4. Longest absence served | Offline caps range from 2 hours (Egg, Inc.) through 10–24 hours (several idle RPGs, vendor-reported) to none (Clicker Heroes) | Daily check-in retention and simulation cost | No: practice ranges from 2 hours to unlimited, and our principles forbid punishing absence (note 11 §1.4), so a cap is not the same object as δ₊ |

The one structural convention that is well supported, that costs grow
exponentially while production grows more slowly (Pecorella, Part I and
II; Tuts+), is already what Rule S gives: the price ratio exceeds the
production ratio by the town's growth (note 85 Prop. 5). Nothing found
fixes any of the four by an objective. Practice settles them by
convention and playtest, which Anthony has ruled out as a calculation
(2026-11-26 23:08). So §2's first three remain open; the fourth was then stated by Anthony.

Sources: Pecorella, "The Math of Idle Games" Parts I–III
(gamedeveloper.com, 2016) and GDC Europe 2016 "Quest for Progress";
"Numbers Getting Bigger: The Design and Math of Incremental Games"
(code.tutsplus.com); Eric Guan, "Idle Game Design Principles"
(ericguan.substack.com, 2025); "Offline progression in Clicker Heroes"
(blog.clickerheroes.com, 2025); Tideward, "Offline progression"
(vendor page, other games' caps unverified).

## 4. Anthony's three rules (2026-11-27 00:20)

Anthony then stated what sets the puzzle and level rewards
(`docs/vision/anthony-in-his-own-words.md` §6). Three rules:

- **(a) Completion.** Everything is bought at about the time the content
  is over, and not before without an exceptionally long wait. With his
  22:20 words ("finishes mastering all of the skills and has decent
  scores on all of the problems"), the player who finishes on time is one
  with decent puzzle scores.
- **(b) Leave one out.** A player with a really good score on every puzzle
  but one, and everything else unlocked, cannot afford everything in a
  reasonable time.
- **(c) Balance in the limit.** With everything bought and every puzzle
  at its best, the levels and the puzzles are of equal importance, and
  the number of upgrades enters.

**(c) has a coherent form.** With every building at ℓ_max, the levels
multiply every building's output by the same k^(ℓ_max − 1). So in the
limit they act on the whole town, as F does, and income is

  Y = u · Σ_i m_i · k^(ℓ_max − 1) · F_max.

Two factors of one product are equally important when removing either
divides income by the same amount, that is when they have equal log
shares. That is the only importance measure that does not depend on the
order in which factors are counted. So

  k^(ℓ_max − 1) = F_max,  k = F_max^(1/(ℓ_max − 1)).

The number of levels ℓ_max − 1 enters, as Anthony expected. The
per-building difference he worried about vanishes in the limit, because
every building is then at the same level. Memory m_i is not an upgrade
and stays out of the balance.

**(a) moves the reference.** Rule S's reference becomes the fastest
member following the planner with every open puzzle at the curated best
(B_p = B̄_p, "decent"), not the member with F = 1. Prices p(ℓ) =
δ₋·Y_ref(t_ℓ) then include F_ref(t). A member without puzzles faces
prices up to F_ref times its income, so it cannot buy everything at
completion. Improving its puzzles is what closes the gap, which is (a)'s
"not before, without an exceptionally long wait". This replaces note 85
Rule S's F = 1 reference and note 85 Prop. 1's role for F in prices:
prices still never move with the player's own F (Prop. 1 holds), but
they are set on a reference that has puzzles.

**(b) fixes the budget, given a horizon h.** Let the leave-one-out
member be the reference with B_p = 0. Over puzzle p's open time it earns
less by B̄_p·X(t), with X the base production, so at t_c it is short
Δ_p = B̄_p·∫_{o_p}^{t_c} X dt. After t_c it earns X_c·(F_max − B̄_p) a day.
Its wait to buy everything is w_p = B̄_p·I_p/(F_max − B̄_p), with
I_p = ∫_{o_p}^{t_c} X dt / X_c (days of final base income since p opened),
computed on the reference path and independent of the budget. (b) asks
w_p ≥ h for every p, that is B̄_p ≥ c_p·(1 + Σ_{q≠p} B̄_q) with c_p =
h/I_p. The least solution (Prop. 1 still prefers the least budget) is
closed form. With a_p = h/(I_p + h),

  B̄_p = a_p · F_max,  F_max = 1 / (1 − Σ_p a_p),

and it exists iff Σ_p h/(I_p + h) < 1. Each puzzle's share of final
income must be at least a_p, and the shares sum to less than one. So the
puzzle count enters too: many puzzles, or a puzzle that opens late (small
I_p), can make (b) infeasible at a given h. The construction computes
I_p on the reference path and refuses where the sum reaches one.

**Proposition 4 (the budget and k from (a)–(c)).** Given h, the
reference path gives I_p and ℓ_max, then F_max = 1/(1 − Σ a_p), each
B̄_p = a_p·F_max, and k = F_max^(1/(ℓ_max − 1)). Rule B′ (§1) must still
hold, so every puzzle stays the best upgrade. If it fails at some t, the
construction refuses and reports it. ∎

**What is left.** One input: h, the "reasonable amount of time" of (b)
(equivalently the "exceptionally long period" of (a)). The game's stated
time scales are δ₋ = 1 day (one return) and δ₊ = 7 days (the longest
absence it serves, which Anthony called generous). "Exceptionally long"
reads most directly as longer than the longest absence served, h = δ₊.
That reading is the candidate, and the reviewer should test it. At h =
δ₊ feasibility is a real constraint. If late in the course base
production grows about 1–2% a day, I_p is at most about 50–100 days, so
a_p is at least about 0.07–0.12, and Σ a_p < 1 allows only about 8–14
puzzles that open early. If the course has more, or late ones, (b) at a
week cannot hold for every puzzle, and the construction says so with the
numbers. The monument share φ is not touched by (a)–(c), and stays open
(§2).

## 3. What this changes now

- Note 85's κ ≈ 3.3, r ≈ 6% and k* are withdrawn as inputs. Rule B′ is
  the budget's floor, not the budget.
- k, the budget and D_j are not determined. Nothing types a value for
  any of them, as a stand-in or otherwise. The functions in
  `game/src/core` that implement Rules S, B and M take them, once
  determined, from the reference path, and refuse until then.
