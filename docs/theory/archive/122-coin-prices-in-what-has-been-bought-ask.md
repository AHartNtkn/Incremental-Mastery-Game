# 122. Coin prices in what has been bought: note 82's index on Rule S

**Status:** ask (Claude, 2026-12-01). The family is derived from existing
results (§§1–3). §4 is the residue for the researchers. Governs: design
Part D item 3 and Part C item 5, coin prices as a function of the upgrades
bought.

**Governing text.**
- Design A8.
- Anthony, 11-26 22:07: "make each subsequent upgrade exponentially more
  expensive based on what's already purchased ... a uniform cost multiplier
  for subsequent upgrades based on what's already been purchased".
- Anthony, 11-26 22:20: "penalties apply more to buildings that are already
  upgraded ... outpaced somewhat by ... an implicit discount ... for new
  buildings".
- A12 M9 and M10.
- Notes 82 (R1, Props. 2–4), 84 (Prop. 1, R6), 85 (Rule S, D2) and 88 §4
  (rules (a)–(c)), and note 90 Rule R.

## 1. The research that already exists

- **Note 82 R1 prices in what has been bought.** Every coin price is
  b · Î^β, where Î is the high-water mark of base production bought and
  0 ≤ β < 1.
  - Prop. 2: β = 1 makes every investment lengthen the wait; β < 1 keeps it
    worth making.
  - Prop. 3: the index must never fall and must never see memory.
  - Prop. 4: the incentive is scale-free.

  This is his 22:07 "uniform cost multiplier ... based on what's already
  been purchased". A level multiplies a building's production by k, so Î,
  and with it every price, grows geometrically in levels bought.
- **Note 85 replaced it with Rule S**, p(ℓ) = δ₋ · Y_ref(t_ℓ). It is per
  building (his 22:20), and note 88 §4 calibrated its completion,
  leave-one-out and balance rules on the reference path. Note 85 dropped
  the index for two reasons:
  - openings raised Î, and so lengthened waits (review 15);
  - an action that raises a coin price breaks D2's "learning weakly
    dominates".

  Neither reason is one of Anthony's goals. Both are properties of how Î
  was defined.

## 2. What fixes both of note 85's reasons (derived)

Let Î count only production **bought with coins**:

    Î = Î₀ + Σ_i u · (k^(ℓ_i − 1) − 1),

which excludes the base u that a lesson's opening adds.

- **No action of learning moves a price.** A lesson opens a building, and
  that changes nothing in Î. A review changes memory, which Î never sees
  (Prop. 3). This is D2.
- **An opening shortens every wait.** It adds production u and moves no
  price.
- **New buildings come out cheaper.** A new building adds income without
  adding to Î, so relative to income every price falls. That is his
  "implicit discount for new buildings". Its own low levels are also cheap
  under Rule S's per-level base.

## 3. The family that keeps note 88's calibration

    p_i(ℓ) = δ₋ · Y_ref(t_ℓ) · (Î / Î_ref(t_ℓ))^β,  0 ≤ β < 1.

- **On the reference path, Î = Î_ref**, so the price is Rule S's exactly.
  Note 88's rules (a)–(c), the budget F, the factor k, and the spacing,
  computed on that path, all stay as they are.
- **Off the reference path**, a member who has bought more pays more, by
  (Î/Î_ref)^β. That is his uniform multiplier, applied across the whole
  town. A member who has bought less pays less, which helps it catch up.
- **Penalty on upgraded buildings.** This is Rule S's growth of p in ℓ,
  which note 85 Prop. 4 proves.
- **β = 0 is Rule S itself.** So Rule S is the member of the family that
  ignores his 22:07 multiplier. Part C item 5's "does Rule S meet his
  pricing words" has the answer: only his 22:20 half.

Undecided: the value of β. β > 0 follows his words, and Prop. 2 bounds β
below 1. The choice inside (0, 1) changes the guarantees for members off
the reference path. That is research candidate 14 (coin guarantees at
every pace).

## 4. The ask (for the researchers)

**Setting.**
- Note 85's per-building lines: x_i = u · k^(ℓ_i − 1) · m_i, with gates τ(ℓ).
- Note 88's budget and puzzle multiplier.
- The reference path of note 90 Rule R.
- Members who pass every task, with daily budgets of 15 minutes or more
  and sessions δ₋ to δ₊ apart.
- Prices p_i(ℓ) = δ₋ Y_ref(t_ℓ)(Î/Î_ref(t_ℓ))^β, with Î as in §2.

**Question.**
1. For which β ∈ [0, 1) do O1 (some open coin item is affordable at every
   return) and rules (a)–(c) of note 88 §4 hold for every member, not only
   for the reference?
2. If no β gives that for all, which β maximises the set of members it
   covers? Give the members' least loss, in note 88's terms, as a function
   of β.
3. Does any β make the tail after content completion shorter than Rule S's
   for members richer than the reference? Note 90 §1 as amended says Rule S
   leaves them a tail.

**What each answer changes.**
- A β meeting all three for every member: `coin-schedule.ts` prices by the
  family above with that β, and Part C item 5 is settled.
- β covering only a subset: the same, with that β and the covered set
  recorded in design Part R.
- Only β = 0 works: Rule S stands. His 22:07 multiplier then conflicts
  with A8's completion rule, which is a Part C item for the coordinator
  with this result attached.
