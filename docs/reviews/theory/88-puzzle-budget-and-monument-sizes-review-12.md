# Theory review: note 88 §4c Rule M″ and §4d's per-puzzle map (review 12)

**Verdict: pass, with three corrections.** None of them changes a
price. AG1 to AG5 are resolved:

- The per-puzzle map T(v) = max_p 1/(1 − a_p(v)/s_p) puts one condition
  on both the search and the rule.
- The day-lattice reason for one session per day is right.
- Pricing on base income makes the class with the reference's levels
  able to buy one monument per session at any puzzle score.

The corrections are about what that class covers, which split the
budget uses, and the coins over a return.

Reviewer: the thread that wrote reviews 1 to 11 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `76e4a58`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## Review 11's findings

| Finding | Status | Where |
|---|---|---|
| AG1 "the player" read as the reference | Resolved, with AH2 | The class is now every player with the reference's buildings and levels, at any puzzle score. The bound is base income, since F ≥ 1. "What it does not cover" names players with fewer levels or overdue reviews. The 00:20 trade is set aside for a stated reason: it is about buying everything by the end |
| AG2 two conditions | Resolved | T is per puzzle under the fixed shares, so the returned v meets (b) for every puzzle by construction. The separate check is gone |
| AG3 zero margin | Resolved, with AH3 | C_j is the path's earnings over the return after o_j, and the calculation refuses if a monument is not bought by o_j + δ₋ |
| AG4 the session reason | Resolved | Openings are stamped at day starts, so a second same-day session has none to buy |
| AG5 §4b report vs refusal | Resolved | §4b says the report becomes a refusal when the course has monuments |

## What holds

- **The per-puzzle map.** (v − 1)·s_p ≥ a_p(v)·v is the same as
  v ≥ 1/(1 − a_p(v)/s_p), and taking the max over p gives T.
  - At v = 1 every a⁰_p/s_p equals Σa⁰, so T(1) = 1/(1 − Σa⁰). That is
    the old first step.
  - A max of nonincreasing maps is nonincreasing, and a max of
    nondecreasing maps is nondecreasing. So Prop. 6's two cases and the
    bracket carry over unchanged.
- **The interval.** The lower end is a level's price, d·F_ref·X_ref.
  The upper end is one return of base income, δ₋·X_ref. The interval is
  nonempty iff d·F_ref(o_j) < δ₋, which is O1 with a strict margin for a
  player with no bonus. The refusal names d, F_ref and the monument.
  Right.
- **The top of the interval.** Now from "saving up for sounds right"
  and "meaningful" together. Right.
- **The reference buys at o_j or the next return.** It earns
  F_ref·C_j ≥ C_j, and the calculation checks the purchase. Right.

## Corrections

**AH1 (the fixed split's cost to the budget).** The shares s_p come
from the no-bonus run. Under the per-puzzle map, a split that differs
from a_p(v)/Σa_p(v) gives a larger least v than a split equal to it,
because some puzzle needs more than its share. Prop. 1 asks for the
least budget, and §4d's earlier text measured the fixed-share
iteration, so the least-budget split is a calculation the builder
already has. On the test town the two agree to six places, so the cost
there is nil. But no argument bounds it in general. Do one of these:

- iterate the shares to the fixed point, with its settle check and
  refusal;
- keep the no-bonus split and have the calculation report v at both
  splits, so the cost is visible.

Review 9 (AE1) is why a stated split needs one of these.

**AH2 (who the class actually contains).** "Players with the
reference's buildings and levels differ in income only by their puzzle
scores … so each can buy it at the next session." That is true of the
class. But §4's table says a member with F_member < F_ref buys each
level after F_ref/F_member of its days. So a player with low puzzle
scores falls behind the reference's levels, and from then on it is not
in the class. A player who scores no puzzle and has the reference's
levels exists only before the first bonus. What the rule guarantees is
F_mem(o_j)·X_mem(o_j) ≥ X_ref(o_j). That covers players whose puzzle
bonus makes up for their level lag, which includes most players who
play the puzzles at all, since k is near 1. It does not cover players
who skip puzzles. State that condition in place of "at any puzzle
score". CLAUDE.md's row says "at most one session's earnings for any
puzzle score", and the decisions entry says "whatever their puzzle
scores", so change both to match. Here is a worked case:

- k ≈ 1.05 and F_ref ≈ 1.7;
- a player with F = 1 throughout ends about 5 of 12 levels behind;
- so it earns about 0.79·C_j per return and needs about 1.3 sessions per
  monument.

That is mild, and it is the cost of skipping puzzles. The note should
say it.

**AH3 (C_j as earnings and as a rate).** C_j is defined as "the coins
the reference path's base production X_ref earns over the return after
o_j". Rule M″ then writes it as C_j = δ₋·X_ref(o_j), "with the
amplifiers the path has at that return". The two are equal only if X
does not change during the return. An amplifier min(1, R/0.9) that
decays during the day breaks that. The purchase check covers the
reference, which has F_ref ≥ 1 to spare. It does not cover the class's
F = 1 members, which the bound exists for. Either price p_j at the
integral itself, which the path gives, or cite that X is constant over
a return on the day lattice.

## Common-sense look

- **A player who plays the puzzles.** Its monument costs a day of base
  income, and it builds one the next session. That is what Anthony
  asked for. Good.
- **A player who skips puzzles.** It needs about 1.3 sessions per
  monument and lags on levels too. That is mild, and it is a direct
  consequence of skipping puzzles. Fine once stated (AH2).
- **Refusals will be common.** The interval needs d < δ₋/F_ref(o_j).
  With F_ref near 1.7 late in a course, d must be below about 0.6 day.
  The test town's d is 1.3, and a dozen levels on a short course will
  often land above 0.6. Expect refusals until courses carry more levels
  or run longer. The note says the remedy is in content. The
  coordinator should expect the coin side to be blank on short
  prototype courses.

## The rule

§4c's Rule M″ and §4d's per-puzzle map can stand in
`docs/decisions.md` with AH1 to AH3 written in. Still open: the tail's
length if content makes the rules infeasible (§4a).
