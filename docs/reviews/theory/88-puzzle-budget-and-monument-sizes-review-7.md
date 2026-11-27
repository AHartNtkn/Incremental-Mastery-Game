# Theory review: note 88 §4c, one puzzle per monument (review 7)

**Verdict: pass, with two corrections that change no rule.** AB1 to AB4
are resolved, and AB4 leaves one small piece. Prop. 5 states the right
reason for a zero price:

- p_j = 0 gives the earliest o_j, so it gives the least a_j;
- it spends nothing, so d, X(t) and every I_q are those of the path
  without monument spending;
- the one effect whose sign the note does not prove is checked on each
  path, not assumed.

The corrections are:

- name the prices the check compares against;
- mark §2's statement 3 as withdrawn.

Reviewer: the thread that wrote reviews 1 to 6 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `2134027`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §4c against review 6.
- Note 85 §3 (the free first opening) and Rule M as amended in
  `docs/decisions.md`.
- Note 76 §4 item 6 and Anthony's 19:29 words as note 76 records them,
  plus his 00:42 words.
- The leftover mentions in the note, `docs/decisions.md`, CLAUDE.md and
  the theory index.

## Review 6's findings

| Finding | Status | Where |
|---|---|---|
| AB1 the budget is not indifferent within the interval | Resolved | §4c now says the price moves d, X(t), every I_q, F_max and k, so Prop. 1 must set it. Prop. 5 sets it at 0 and checks the remaining sign on the path (AC1 is about which prices) |
| AB2 Rule M's saving priority | Resolved | Rule M's other clauses are kept and listed, and only D_j changes |
| AB3 the boundary and d > δ₋ | Moot | At p_j = 0 the monument opens at the first return after its units are learned, whatever d is |
| AB4 leftover mentions | Resolved except §2 item 3 | Status, §§4 to 5, decisions.md and CLAUDE.md are updated. §2's statement 3 is still worded as open (AC2) |

## What holds

- **Delay is monotone.** a_j = (h − δ₋)/(I_j + h) rises as o_j moves
  later. At p_j = 0, o_j is the first return after the units are
  learned, and no price can make it earlier. So that part of the effect
  has a proven sign.
- **The diversion is honest.** Coins taken from levels lower d. That
  moves every level time, and the effect on each I_q is not signed by
  hand. The note says so, checks it on each path and refuses on a
  counterexample. That is the right treatment under Anthony's 23:08
  rule: the claim is computed, not asserted.
- **Precedent.** Note 85 §3 already makes every building's first level
  free, because its price is δ₋·Y(t₁) with Y(t₁) = 0. A monument opening
  free under the same least-cost logic is consistent with that.
- **"Bought with the second currency".** Note 76 records Anthony's 19:29
  rule as monuments bought "only with the second currency". The contrast
  in that rule is between currencies: learning pays for new buildings,
  and coins pay for monuments. A free monument meets that, since no
  learning resource pays for it and no learning waits on it. The note
  also says what follows if "bought" must mean a positive price: Prop. 1
  then has no least positive price, so any positive price is a
  convention, reported as its difference from zero. Right.
- **ZZ1 as content.** A monument whose puzzle uses the last units opens
  at the end, and §4a's feasibility refusal covers it.

## Corrections

**AC1 (name the comparison set).** Prop. 5: "the calculation compares
the budget at p_j = 0 with the budget at the prices it would otherwise
use". With M′ at zero there is no other rule, so "the prices it would
otherwise use" names no set, and the check has nothing defined to run
on. Name the set, for example:

- one level's price, d·Y_ref(t_j), the former M′;
- the coins on hand at the first return, the top of review 6's
  interval.

Say also that a finite comparison checks those prices only. Without a
signed derivative in p_j, it does not show that zero is least over all
prices. The ∎ should sit on the monotone part, with the checked part
labelled as checked.

**AC2 (§2's statement 3).** §2 still lists "What a monument's price is
for … With it, D_j follow on the reference path" as a missing statement.
Item 4 beside it is marked "Settled 2026-11-27". Mark item 3 the same
way, "Withdrawn 2026-11-27 (§4c)", so that §2 does not keep an open
question alive. The status block's "Governs: … monument sizes D_j" and
the index row can stay, since §4c is what governs them now.

## Common-sense look

- **A player learns a puzzle's last unit.** Its monument appears and
  costs nothing, so the puzzle is playable at once. That is the moment
  the player is most curious about it. Good.
- **Is a free monument dull?** It is a place, not a reward. The reward
  is the puzzle's bonus, and the town still shows a new landmark when
  the skills arrive. Anthony described monuments only as the puzzle's
  diegetic place, and nothing he said asks the player to save for one.
- **The numbers.** No monument input remains, and nothing is typed. The
  only cost of the rule is the check in AC1, which the calculation runs.

## The rule

§4c can be carried into `docs/decisions.md` (Rule M amended: one puzzle
per monument, price 0 by Prop. 5, the other clauses kept), with AC1 and
AC2 written in. Still open: the tail's length if content makes the
rules infeasible (§4a).
