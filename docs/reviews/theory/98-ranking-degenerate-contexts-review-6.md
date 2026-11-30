# Theory review 6 of note 98: ranking where every in-range response is correct (round 3, second reader)

**Reviewer:** "Review note 98 ranking rule (reviewer B)", one of the two
independent readers of round 3. I read no review of note 98 numbered 5
or later before recording this one. It is numbered 6 so that it does not
take the first reader's number.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md) at `bf91164d` (diff from
`ac38222a`: §4 options 2 and 2′, §5's condition), against note 78 §7.2 and
rule 4, [note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md) §2 and rule 1, note 69 §4 rule 2,
and grade 4's `productions.py` and `tools/catalog.py` (family
`other_rectangle`).
**Declared question:** is L1 answered, and do the rule and its grade 4
instance follow?
**Verdict:** fail, one finding (M1), one nit (M2).

## Round 2

- **L1, answered.** §5 now triggers on one required context at which every
  value of R_T is accepted, which is where every template's least ranking
  e is 0 and knowing R_T is knowing an accepted answer. Option 2′ (§7.2's
  consequence without its reason) is separated from 2 by an argument I
  accept: its extra cases are templates zeroed by their own out-of-range
  foils, which is rule 4's verdict.
- **L2, answered.** The attribution is gone.

## Findings

**M1. "Accepted" is read off the production's check, but note 91 §2
(adopted) makes it the item's verdict, and on that verdict
`fac.pick_side`, the note's only grade 4 instance, does not meet the
rule's condition.** §2 says "the check accepts every whole number 2 to 9
at every input", and §4 distinguishes note 91 by "the field rejects 0, 1
and every value above 9". Note 91 §2: "Freeness is a property of the item
as compiled, not of the production's check"; a response is a correct act
only if it is an enabled step of an alive method (note 69 §4 rule 2) and
some stored method goes on from it; "A production that accepts every
place does not make a commit free. Where later steps read a point's
place, the stored route goes on only from the trace's point."

`fac.pick_side` has exactly that shape:

- Its result K is read by the next steps (`test.divides [A, K]`, the
  division of A by K; `catalog.py` around line 1927).
- `OtherRectangle.solve_all` stores the dividing route with one side per
  instance, `dk = (big or valid)[0]` (`catalog.py` lines 1971–1979). No
  stored method goes on from any other value.

So at a `fac.pick_side` context the item's correct response is dk alone.
Then either the item grades by its stored routes, one value of
R_T = {2, 3, 4} is accepted, and the number field's ranking e is
1 − 1/3 > 0 (no zero to rescue), or item and production disagree. Note 91
§2 calls that second case an obstruction under note 69 §5 (ineligible)
for the point taken anywhere. In neither case is "every value of R_T
accepted" at any context, so §1's table, §2's second bullet, §3's
"`fac.pick_side` is another" and §6's "lifts `fac.pick_side`'s number
field to 0.999999" do not follow. The record's 0 comes from
`translate.py`'s `_accepted`, which counts the production's check, the
same reading.

What the note needs: say that "accepted" in §5 is the item's verdict
(note 91 §2), and redo §1–§2 and §6 for `fac.pick_side` on that verdict.
If no grade 4 type then has a context where every value of R_T is
accepted, the rule may still stand as the general reading of §7.2 (it
changes nothing beyond |R_T| = 1 on grade 4), but the note should say so.
Whether `fac.pick_side` is an obstruction is the grade 4 thread's
measurement, not this note's.

**M2 (nit).** The status line still reads "round 2 of its theory review";
this revision is round 3.

## Holds

- Options 3 and 4 and the note 91 distinction in principle (free means
  every legal response is correct).
- §5 uses one law for the whole type, so no minimum mixes laws.
- The card types: card-drop's 0 is rule 4's verdict; e* stays 0 through
  them, and §7 rightly leaves that to rule 11's order.
