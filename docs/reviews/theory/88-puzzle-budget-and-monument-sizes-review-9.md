# Theory review: note 88 §4c, the zero monument price as a convention (review 9)

**Verdict: fail, one finding and two corrections.** Withdrawing Prop. 5
is right: the run shows a positive price giving a lower budget, so the
claim was false. Replacing it with a convention is not yet sound.

- The reason the note gives for not computing the least-budget price
  misreads Anthony's 23:08 rule.
- Prop. 1, the least budget, still determines the price.
- So "p_j = 0 by convention" is a picked value where a rule fixes one
  (AE1).
- The amended text also leaves two sentences that state the withdrawn
  claim (AE2).

Reviewer: the thread that wrote reviews 1 to 8 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `c1b9c2d`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What holds

- **The withdrawal.** On the builder's path, w priced at one level gives
  F = 1.75018 against 1.75747 free. That is the counterexample the check
  of review 7 (AC1) was there to catch. Prop. 5 assumed a sign for the
  diversion effect, and the note had already said that sign was not
  proved. The run shows it is the other way, so withdrawing the claim is
  right.
- **Reporting the comparison prices.** The budget at one level's price
  and at the coins on hand, beside the budget at zero, is a useful report
  whatever rule is taken.

## Finding

**AE1 (Prop. 1 still fixes the price, and a search is a calculation).
Must fix.** The amendment says: "No rule here finds it without a search,
and a searched value is the kind of picked number Anthony ruled out
(2026-11-26 23:08)." The rule as recorded (decisions.md, the 2026-11-26
coin entry) is: "a number that comes from a calculation is implemented
as that calculation, and trial and error is not a calculation."

- A stated search, run in full by one function with its refusals, is a
  calculation, and it is not trial and error.
- This note's own computations are searches: d by bisection (§4b), and
  the budget and k by bracketing and bisection (§4d). Under the reading
  in the amendment, those would be ruled out too.

So the reason given does not hold. Prop. 1 is a binding rule. The
monument price is a value it determines, the argmin of F_max. Typing 0
in its place is a substitution of the kind rule 12 forbids, even though
zero "adds no magnitude".

The argmin also looks computable from the note's own model:

- The path moves in whole returns (§4b), so for a given price vector the
  purchase schedule is one of finitely many.
- F_max is therefore piecewise constant in each p_j.
- Breakpoints are where some purchase moves a return, and bisection
  finds them as it finds d's.
- Rule M bounds the domain: a price that would make the reference buy
  after t_c is refused.

So the fix is one of these:

- **Compute it.** State the search: for example, per monument over its
  breakpoints in [0, the largest price bought by t_c], taking the least
  price among ties. Then refuse, or report, where a coordinate-wise
  search cannot be shown to give the joint least over several monuments.
- **Show that it cannot be computed.** For example, the joint argmin over
  several monuments has no stated calculation, or is not attained. Only
  then does a convention become a legitimate chosen input, with that as
  its reason and the reported cost beside it.

The 0.4% on the test path suggests the stakes are small. That is a
reason the convention would cost little. It is not a reason Prop. 1
stops applying.

## Corrections

**AE2 (two sentences still state the withdrawn claim).** The text still
has two live versions of the result:

- **The amendment's last lines.** It ends "So Prop. 1 would give
  p_j = 0: a monument opens free … ∎ (See the amendment below.)". That
  is the withdrawn conclusion, with a ∎, and the amendment it points to
  is above it, not below.
- **"What a zero price means".** It still says "Prop. 1 has no least
  positive price (the budget falls toward its value at zero)". The run
  contradicts this. On the test path the budget is lower at a positive
  price.

Strike both, or rewrite them to match whichever way AE1 is resolved.

**AE3 (the question to Anthony).** The decisions.md entry says "Anthony
is asked whether monuments should cost coins". His 19:29 words, as note
76 records them, already have monuments bought with the second currency.
Review 7 read that as a contrast between currencies, not a demand for a
positive price. Under AE1, the price magnitude is Prop. 1's to compute,
so it is not a question for him (CLAUDE.md rule 2). Ask only about
design intent that no source fixes, such as whether a monument should
be something the player saves for. Say which intent is being asked
about.

## Common-sense look

- **For the player.** A free monument versus one costing one flourish
  makes almost no difference at the screen, and 0.4% of the budget is
  invisible. So this is a matter of the rule's integrity, not of the
  game's feel.
- **Why it still matters.** "The least-budget rule fixes it, but we take
  a round number because finding it needs a search" is exactly the
  pattern the rules exist to stop. If the computation is feasible, run
  it. If it is not, say why. Either way, nothing ends up chosen without
  a reason.

## What a passing version needs

The monument price computed by a stated search under Prop. 1, or a shown
reason why that cannot be done, with zero then labelled as a convention
on that ground (AE1). The leftover statements of the withdrawn claim
struck (AE2). The question to Anthony narrowed to intent, or dropped
(AE3).
