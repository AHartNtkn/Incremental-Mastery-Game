# Theory review: note 88 §4c, one puzzle per monument (review 6)

**Verdict: fail, one finding and three corrections.** §4c's reading of
Anthony's 00:42 words is right, and so is the step from it: a monument
now matters only through when its puzzle opens, o_p. Withdrawing φ and
D_j follows. The claim that the rules are indifferent within one
return's income does not hold as stated. It holds for o_p, but not for
the budget, because a monument's price is spent on the reference path
and so moves d and every level time (AB1). The d ≤ δ₋ argument holds
for d < δ₋, misses by a return at the boundary, and the d > δ₋ case
that §4b reports is left out (AB3).

Reviewer: the thread that wrote reviews 1 to 5 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `7cbd01f`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.
Under note 87, each finding cites the note's own definitions. No planted
input is used.

## What was checked against what

- §4c against Anthony's 00:42–00:43 words
  (`docs/vision/anthony-in-his-own-words.md` §6), note 76 §4 item 6,
  §4a's a_p, §4b's definition of d and its finding that purchases fall
  on returns, and Rule M as the 2026-11-26 decision states it (with its
  2026-11-27 amendment).
- The indifference claim and the d ≤ δ₋ claim, by hand from those
  definitions.

## What holds

- **The reading.** One puzzle per monument, and the monument is that
  puzzle's place. So a monument's purchase is its puzzle's opening, and
  the number of monuments is the number of puzzles. Right.
- **Why the price should be low.** a_p = (h − δ₋)/(I_p + h) rises as
  o_p moves later, so F_max rises too. Prop. 1 (least budget) therefore
  pushes against any price that delays o_p. Right.
- **o_p is fixed within one return's coins.** The reference buys only at
  returns (§4b). Rule M keeps "the reference path saves for each open
  monument until bought". So at the first return after the monument
  opens, the monument comes before levels. Any price up to the coins on
  hand there gives the same o_p. Right. That priority rule is what makes
  the step work, and §4c should cite it (AB2).
- **φ and D_j withdrawn.** They existed to make monuments saving goals.
  Anthony's clarification removes that role, so nothing is left for
  them to measure. Right.
- **ZZ1 becomes a content fact.** A monument opens when its puzzle's
  units are learned. The feasibility refusal of §4a still covers a
  puzzle that opens at the end. Right.

## Finding

**AB1 (the budget is not indifferent within the interval). Must fix.**
§4c: "every price up to one return of reference income … gives the same
o_p, the same I_p and the same budget. … The rules therefore fix the
price to that interval, and inside it they are indifferent." The same
o_p, yes. The same I_p, no.

- I_p = ∫ from o_p to t_c of X dt, divided by X_c. X depends on when
  each level is bought.
- §4b defines d as the largest spacing at which the reference buys
  everything by t_c + δ₋. "Everything" includes the monuments, since
  Rule S's times "are computed with them bought".
- So a larger p_j means more total spending by the same deadline, and
  so a smaller d. Equivalently, the coins paid for the monument at
  o_p come out of that return's level purchases, which move later.
- Either way, the level times change, then X(t), then every I_p, and
  so F_max and k.

The effect is small, roughly the monuments' share of spending. But the
note claims it is zero. If it is not zero, Prop. 1 chooses among the
prices in the interval, and M′'s d·Y_ref(t_j) is a tie-break, not a
computed value. Rule 12 does not allow a chosen value there unless the
choice is stated as one. The fix is one of these:

- compute p_j by Prop. 1 over the interval (least F_max), with the
  calculation's usual checks;
- show that F_max does not depend on the price within the interval;
- state M′ as a sourced convention, "one price rule for every coin
  purchase", with the dependence named and reported by the calculation.

The third is the smallest change. "It costs the budget nothing" should
go whichever way is chosen.

## Corrections

**AB2 (cite the priority that makes the interval exist).** §4c's
interval depends on the monument coming before levels at its first
return. §4b's reference buys "a level whenever one is affordable". If
levels came first, the leftover at a return would be below the next
level's price, which is about p_j under M′. The monument could then wait
for many returns. Rule M's "saves for each open monument until bought"
settles this. §4c should say that it depends on that rule, because
M′ says it "replaces note 85 Rule M's sizes" and a reader could take
that to mean all of Rule M.

**AB3 (the boundary and the d > δ₋ case).**

- *The boundary.* What the reference can pay at the first return is the
  leftover plus its income since the last return. The monument's units
  come from a lesson, and passing that lesson adds a building, so Y_ref
  steps up at t_j. The income over the last return is then below
  δ₋·Y_ref(t_j). At d = δ₋, p_j = δ₋·Y_ref(t_j) can therefore exceed the
  coins on hand and wait a return. Define the interval by the coins on
  hand, not by δ₋·Y_ref(t_j). Then say that d < δ₋ is inside it, or
  have the calculation check p_j against the coins at that return.
- *d > δ₋.* §4b says d can come out above δ₋, and the calculation
  reports it. Under M′ every monument then costs more than a return's
  coins, so it waits and o_p moves later. §4c's "wherever O1 holds"
  leaves this case unsaid. State that M′ then delays puzzles and raises
  the budget, and that the report covers it.

**AB4 (one live version).** The text still treats the monument share as
open in several places:

- §4c withdraws φ and D_j, but the status block ("The monument share
  stays open (§2)"; "Governs: … monument sizes D_j") still names them;
- the end of §4 ("The monument share φ … stays open (§2)") does too;
- so does §5 ("D_j stays undetermined (§2, statement 3)");
- outside the note, `docs/decisions.md` 2026-11-27 "Still open. The
  monument share φ and sizes D_j", the 2026-11-26 entry's "(k, D_j)",
  and CLAUDE.md's economy row ("open: the monument sizes D_j").

Banner or strike each with a pointer to §4c when it is adopted, and mark
§2's statement 3 as withdrawn rather than open.

## Common-sense look

- **A strong puzzler.** It learns a puzzle's last unit and finds its
  monument already affordable, so it builds it at once and plays.
  Good.
- **What the player sees.** The puzzle's place costs about what a
  building's flourish costs at the time. Anthony describes a monument as
  only a place for its puzzle, so a low price fits. A monument that cost
  days of saving would hold back the puzzle, which is the thing that
  pays.
- **A player poorer than the reference.** It pays the same coins with
  less income, so its monument may wait a return or two. It sees that
  wait as coins short, not as a gate it does not understand. Acceptable,
  and it is the trade the table in §4 already states.
- **The numbers.** Monuments add about one level's price per puzzle, a
  small share. After AB1 the note should say that this share moves d
  slightly, instead of calling it free.

## What a passing version needs

A correct statement of what the interval fixes, and M′ either computed
or stated as a convention, with its effect on d reported (AB1). Rule M's
saving priority cited (AB2). The interval defined by the coins on hand,
and the d > δ₋ case stated (AB3). The withdrawn φ and D_j struck
wherever they are still open (AB4).
