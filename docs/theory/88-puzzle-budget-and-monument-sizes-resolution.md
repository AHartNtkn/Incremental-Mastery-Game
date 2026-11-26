# 88. The puzzle budget, the level factor and monument sizes, from the objectives

**Status:** research (Claude, 2026-11-26); awaiting independent review.
§1 computes the puzzle budget from k, replacing note 85's κ and
equal-step split. §2 computes k from the incentive to build up and the
monuments' share from the "several upgrades" requirement, each as the
Pareto limit of note 11's vector. Nothing types a value for any of them (Anthony, 2026-11-26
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

## 2. k and the monument sizes

**The objective.** Note 11 §1.4 measures an economy over its class by a
vector: blocking β and abundance α (sup over the class), growth γ, and
the rest. Read on coins (note 85), β is the share of returns where no
open item is affordable (O1 fails) and α the share where every open item
is affordable or bought (O2 fails). Note 12 shows that the front of this
vector is not one point in general. Here no scalarisation is needed: each
change below lowers some coordinates and raises none, so it is a Pareto
improvement, and it is taken until a stated requirement binds.

**Proposition 2 (k is the least value at which a level pays for itself
within its round).** Lowering k lowers the budget of §1 (Rule B′ is
monotone in k), and with it the income of members who solve puzzles. At
a fixed content that can only delay their ceilings, so their β and α fall
weakly. It lowers γ. It changes nothing for members without puzzles,
because Rule S prices levels in income. So k falls until a requirement
binds. The requirement is Anthony's "always some incentive to build them
up … regardless of what state they might be in" (2026-11-26 21:42,
note 82). A level is an incentive to build up when it returns its price
before the next level on its building falls due, one round n·δ₋ later on
the reference path. Its added income over the round is (k − 1)·x_i·n·δ₋,
and its price is δ₋·Y. So the least k is

  k = 1 + max over frontier purchases on the reference path of Y/(n·x_i) = 1 + max m̄/m_i,

since frontier buildings share a level and differ only in memory. With
equal memory that is k = 2. It is computed from the reference path, and
it does not depend on k itself. ∎

If this k breaks Rule B′'s condition (k − 1)·s_max(t)·(P(t) − 1) < 1 at
some t, "every puzzle the best upgrade" and "always an incentive to
build up" cannot both hold there with one k. The construction then
refuses and reports the moments, and that conflict is what an ask would
be built on. With s_max ≈ 1/n late in the course it can bind only while
the town is small and several puzzles are open.

**Proposition 3 (the monuments' share is the largest that leaves a new
building several levels to catch up).** Let φ be the share of the
reference's income that goes to monuments. Raising φ moves spending from
levels to monuments. For a member richer than the reference, it turns
some returns with everything bought (O1 and O2 fail) into returns with a
monument open and unaffordable (only O1 fails), so α falls. Nothing else
in the vector rises: the reference keeps an affordable level at every
return, and gates still run δ₊ ahead. Raising φ also lowers ℓ_max, which
falls about in proportion to 1 − φ. So φ rises until a requirement binds.
That requirement is Anthony's "when I buy a new building … I should be
able to immediately buy several of its upgrades" (22:20). A new
building's levels below the frontier cost about p(ℓ_max)/(g − 1) in
all, with g ≥ 2 on the reference path (note 85 Prop. 4), so all of them
are affordable at once. "Several" means more than two. So φ is the
largest value at which ℓ_max − 1 ≥ 3 on the reference path, computed by
the simulator. ∎

**The split among monuments.** To first order the split does not move
the vector. A richer member saves for monument j for about
D_j·Y_ref/Y_member, and that ratio changes slowly along the course, so
the covered time depends on the total. The rule that keeps the
reference's monument share at φ throughout, and so its level frontier
climbing evenly, is D_j = φ·(t_{j+1} − t_j), with t_{J+1} = t_c. It
also meets Rule M's refusal by construction. The simulator reports the
second-order differences.

**Costs, stated.** A larger φ delays the monument puzzles for the
reference by D_j each. k = 2 makes late levels flourishes that also
produce, as note 85 said, and not investments toward monuments. Neither
cost is a coordinate of note 11's vector, and no stated aim prices it.

## 3. What this changes now

- Note 85's κ ≈ 3.3 and r ≈ 6% are withdrawn as inputs. The budget is
  Rule B′'s output.
- k (Prop. 2), φ (Prop. 3) and D_j (the split) are computed from the
  reference path, with Rule S, Rule B′ and Rule M, by one function each
  in `game/src/core` that takes the reference path as data. None is typed.
  The figures here (k = 2 at equal memory, "more than two" levels) are
  illustrations and readings of the sources, not inputs.
