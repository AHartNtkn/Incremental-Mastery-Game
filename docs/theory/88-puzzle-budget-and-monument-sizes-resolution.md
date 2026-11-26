# 88. The puzzle budget, the level factor and monument sizes, from the objectives

**Status:** research (Claude, 2026-11-26); in progress. §1 is a result:
the puzzle budget is computed from k, which replaces note 85's κ and
equal-step split. §2 is open: k and the monument sizes D_j. Until §2
settles them, nothing types a value for either (Anthony, 2026-11-26
23:08: a number that comes from a calculation is implemented as the
calculation; trial and error is not a calculation). Governs: Rule B's
budget and split, the level factor k, monument sizes D_j (note 85).

**The question.** Note 85 left two "stated choices": the puzzle budget
F_max = κ and the monument sizes D_j. It derived k* from the budget. Can
the objectives fix all three, so that every one is computed from the
reference path?

**Inputs.** Note 85 (Props. 1–8, Rules S, B, M, k*); note 11 §1.4 (the
measured quantities β, α, γ) and note 12; note 76 (D1–D5, Prop. 6);
Anthony's requirements as note 85 quotes them.

## 1. The budget is the least that keeps every puzzle the best upgrade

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
single level at every moment it is open. So the budget is the least that
meets that aim. ∎

**Rule B′ (replaces note 85's κ and equal split).** With c(t) =
(k − 1)·s_max(t) on the reference path, B̄ is the least vector with

  B̄_p ≥ c(t) · (1 + Σ_{q ≠ p, open at t} B̄_q)  for every t and every p open at t.

It is the least fixed point of a monotone map, computed by iterating from
B̄ = 0. A finite one exists iff c(t)·(P(t) − 1) < 1 at every t, with P(t)
the puzzles open at t. Otherwise the construction refuses k. So k has a
computed ceiling, 1 + min_t 1/(s_max(t)·(P(t) − 1)). B_p(g) keeps note
85's log gap form with this B̄_p. Monument puzzles count from their
purchase on the reference path, as in Rule M. Every puzzle now ties the
best level at its tightest moment and beats it everywhere else, which is
note 85's k* condition read the other way: k* was the k that made a
chosen budget tight, and B̄ is now the budget that makes a given k tight.

## 2. Open: k and the monument sizes

**What moves them.** Every measured quantity prefers a smaller k: growth
γ rises with k, the budget of §1 rises with k (and with it puzzlers' β
and α), and so does note 76 Prop. 6's compounding. The stated aim that
pushes k up is "always some incentive to build up" (note 85 adopted it in
place of θ): a frontier level shortens the wait to an open monument iff
k − 1 > n·δ₋/D, with D the monument's distance in days of income. Read at
each monument's opening on the reference path, that gives the lower bound

  k ≥ 1 + max_j n(t_j)·δ₋ / D_j.

Larger monuments lower that bound and cover more of the richer members'
full ceilings (note 85 Prop. 8). They cost levels per building (ℓ_max
falls with the share of the reference's income that monuments take, and
Anthony asked to buy "several" of a new building's levels at once), and
they delay the monument puzzles for the reference by D_j.

**What is not yet found.** Note 85 does not require levels to pay toward
late monuments (it accepts late levels as producing flourishes), so the
lower bound binds only where that requirement is made. None of note 11's
measures, note 76's D1–D5 or Anthony's words gives the exchange between
levels per building, monument puzzle delay and the richer members'
ceilings. The next step is to find whether the sources fix that exchange.
If they do, k and D_j follow and are computed. If the remaining input is
mathematical rather than an objective, it becomes an ask built with
`procedure/ask.py`. An ask cannot be built while the objective itself is
open (`docs/research-asks.md`, A2).

## 3. What this changes now

- Note 85's κ ≈ 3.3 and r ≈ 6% are withdrawn as inputs. The budget is
  Rule B′'s output.
- No value of k or D_j is typed, as a stand-in or otherwise. The
  constants tool computes Rule S, Rule B′ and Rule M from the reference
  path and refuses while k or D_j has no derivation.
