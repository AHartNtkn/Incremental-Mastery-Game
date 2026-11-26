# Theory review: note 82, keeping coin investments worth making in every state (review 2)

**Verdict: fail, one finding and two corrections.** KK1 to KK4 and LL1
to LL3 are resolved. R2's corrected condition, its monotonicity
argument, M̃* and η all check out, and so does the example.

The one finding was already in the first version, and review 1 missed
it. R3 caps the puzzle rate at the curated best gap g_best. So a player
who finds a better solution than the curation did earns nothing for it.
That breaks note 76 Prop. 8's strictness condition (MM2).

The corrections: case (c) is described as "mostly covered", but by
construction it covers at least the last half of every goal (MM1). §5a
should say its waits are at current income (MM3).

Reviewer: the thread that wrote review 1, not note 82 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `c7724f1`
([note 82](../../theory/82-side-currency-incentives-resolution.md)). No
tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§1–5a against note 76 (D2; Prop. 8 with its three conditions on H:
  monotone, strict for every new non-dominated solution, bounded by the
  ideal point), principle 13, and `docs/research-asks.md` A2.
- Prop. 2's two branches and R2's derivation, by hand, with the example
  (β = 0.5, k = 2, θ = 0.9, b_c = 0.1·b_G) recomputed.
- `docs/ask-drafts/coin-incentive-strength.json`, and the CLAUDE.md
  economy row.
- The Pecorella citations, against what review 1 read at the source.

## Review 1's findings

| Finding | Status | Where |
|---|---|---|
| KK1 R2 used the affordable formula at M̃ = 0 | Resolved | Prop. 2 has both branches, and they agree at M̃ = b_c. R2: on M̃ < b_c the ratio (A − M̃)/(b_G − M̃) falls when A < b_G, so its maximum is at M̃ = 0, which gives b_c/b_G ≤ θ − k^(β−1). On M̃ ≥ b_c the first branch rises, because k^β·b_G + b_c > b_G. The condition also implies the ratio is at most θ at M̃ = b_c: with x = b_c/b_G and q = k^(β−1), x + q ≤ θ gives q ≤ θ(1 − x). So the two stretches join |
| KK2 I fails near affordability | Resolved in form | Case (c), with η = 1 − M̃*/b_G. M̃* = 0.357·b_G and η = 0.643 in the example, which checks. The description of (c) is MM1 |
| KK3 absolute waits | Resolved | R4 and §3 state the scaling (b_G − M̃)·Î^(β−1)/m̄. h is set at the start with full memory, and neglect costs a factor 1/m̄ |
| KK4 g₀ | Resolved | g₀ = 1, the reference point, fixed per puzzle |
| LL1 the log is a choice | Resolved | R3 declares "each halving pays the same" with its reason |
| LL2 sources | Resolved | 1.15 dropped. Part I's seesaw, AdVenture Capitalist's 1.07 and the prestige definition are quoted correctly |
| LL3 the ask's trail and owner | Resolved | The draft holds A1, with three options and a status quo. The A2 refusal is recorded in §4. The CLAUDE.md economy row now names β and the threshold spacing as playtest stopgaps beside note 14's question |

## Finding

**MM2 (the g_best cap breaks note 76 Prop. 8's strictness). Must fix.**
Note 76 Prop. 8 needs the rate to be "strict for every new
non-dominated solution ... Otherwise a real improvement can earn
nothing". It is bounded by the ideal point, not by a known solution.
R3's rate is min(log(1/g), log(1/g_best)), with g_best "the best known
gap ... from the curation". Puzzles are open-ended, and the curated best
is only what the curation found. A player who beats it earns nothing
for that or for any later improvement. That is exactly the case Prop. 8
excludes, and it is the depth principle 4 describes, where a player
"cut a run to a tenth of its first time". This was in the first version
too, and review 1 did not catch it.

The cause is that exact scale invariance and boundedness conflict at
g → 0, since log(1/g) is unbounded at the ideal point. A form that keeps
all three conditions, and is scale-free wherever g is well above a
small ε:

  rate = a · Î · m̄ · log((1 + ε)/(g + ε)).

It is zero at g = 1, strictly decreasing in g, bounded by log((1 + ε)/ε)
at the ideal point, and pays nearly the same per halving while g ≫ ε.
Setting ε at or below g_best keeps the curated range scale-free and
still pays for beating it. Note 76's hint, the real solutions, keeps
telling the player where the known best is. The incentive then ends
only at the ideal point, which is note 76's bound.

## Corrections

**MM1 (what case (c) covers).** (c) is introduced as "the short end of
one already mostly covered". But η is derived from the ladder, and it
has a floor: as b_c → 0, η → (k^β − 1)/(θk − 1), which is 0.518 at
β = 0.5, k = 2, θ = 0.9. So (c) always covers at least the last ~52% of
every goal's price at these parameters. In the note's example it covers
64%. Between M̃* and (k − k^β − b_c/b_G)/(k − 1)·b_G (0.486·b_G in the
example), an investment still shortens the wait, just by less than θ.
Past that point it lengthens it. State this plainly. (b) carries the
property's content up to M̃*, and a larger k or a smaller β pushes M̃* up
and η down. It plays fine: a player halfway to a goal waits, as in any
idle game. But the text should not call it "mostly covered".

**MM3 (§5a).** W and W' depend on income, and income moves with the
memory multipliers between now and the goal. Say the button shows both
waits at the current income, so the shown numbers are a function of the
present state. That is what principle 13 asks for: what happens if
nothing else changes.

## Common-sense look

The review 1 look carries over. With §5a, the price jump on upgrade now
comes with the shorter wait it buys, and a ceiling now says what reopens
it. Those were the two parts that would have felt bad. With MM2 fixed, a
player who chases a puzzle past the curated best is paid for it, which
is the hook principle 4 asks for. Without the fix, beating the designers
earns nothing, and a player would notice.

## What a passing version needs

Replace the g_best cap with a rate that stays strict and bounded, such
as the ε-form above (MM2). Describe case (c) with its floor (MM1).
Qualify §5a's waits as at current income (MM3).
