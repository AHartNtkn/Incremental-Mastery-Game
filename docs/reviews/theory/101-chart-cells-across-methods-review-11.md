# Theory review 11 of note 101: chart cells across an instance's methods (round 7, reader A)

**Verdict: fail (L1; L2 is minor).** Round 7 applies review 9 correctly.
It withdraws the reading of note 80, keeps L open, and gives each verdict
under both readings. The four dominated families, the three that turn on
L, and C″ against O1 and O2′ all follow. One defect remains, which review
10's Z2 found on round 6 and round 7 (pushed before that review) does not
address. `mul_then_add` is mixed between the two methods of one instance,
not across instances. So "the family's draw over Θ" is not the input that
would settle it. Rule K's own wording also gives that family a tie, not an
open comparison.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 7 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Read:** reviews 1 to 10. Review 10 is reader B's review of round 6, a
  past round.
- **Not read:** the other reader's review of round 7. There was none on
  main when I pulled to take a number.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `1fb11b3f`. The diff from round 6 is §3's opening and closing
  paragraphs and §7's reading and keys paragraphs.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give Rule C″ with Rule K under both readings of L?
- **Method:**
  - I read the round 6 to round 7 diff and §§4 and 7 in full.
  - I reran the per-occurrence copy comparison for `mul_then_add` from
    review 8's check script, with each differing occurrence's problem and
    trace printed.

## Checked (holds)

- **Review 9's K1 is applied.** §7 says note 80 §3.1 counts responses
  only, and that a tray's drop on a cell adds nothing there. It withdraws
  round 6's reading. It names the destination term as an input for the
  durations box.
- **The verdicts under both readings.** The 4 dominated families take
  instance keys under both readings. `closest_left`, `estimate_total` and
  `rect_perimeter_units` take instance keys under copies only and are
  mixed under copies and cells (measure.py: "with locate: mixed | copies
  only: O5 dominates"). The 12 are unchanged.
- **What runs, for those families.** Trace keys stay in the three
  families that turn on L. They are undominated under the cells reading,
  and they are the status quo (A1). As note 37 Q3 asks, the choice is made
  among undominated options.
- **K2 is resolved.** §3 no longer says C″ against O5 "is not determined
  without that term's form". It points keys to §7.

## Findings on the question

**L1. `mul_then_add` is mixed between methods of one instance, so its open
input is not "the family's draw over Θ". Rule K's wording gives it a tie,
not an open comparison. (Review 10 Z2, still present.)**

- §7: "`mul_then_add`: mixed under both, since its copies go one each way.
  It keeps trace keys, because the total depends on the family's draw over
  Θ, which is not fixed."
- **Measured.** Both differing occurrences are in one problem,
  MCAS-2025-29a, one in each method:
  - trace 0, `s35`, needs a copy under instance keys only;
  - trace 1, `s11`, needs a copy under trace keys only.
  - No other `mul_then_add` occurrence differs.
- **So the draw over Θ does not decide it.** The bank's other instances
  tie. At this instance, a play follows one method. It costs one copy
  more under instance keys if the player takes method 0, and one more
  under trace keys if the player takes method 1. The weight that would
  settle the family is which method players take, not which instance is
  drawn.
  - That weight is player behaviour, so a research ask may not take it up
    (CLAUDE.md rule 9: no learner data or experiments).
  - Recording the family as waiting on an A2 input "not fixed" therefore
    names an input that no source in the project will supply.
- **Rule K's text gives another answer.** It counts copies per instance:
  "at every instance of Θ, instance keys need no more `copy` commits".
  At MCAS-2025-29a each keying needs the same number (one each), so
  copies tie there. No targeted cell differs in this family. Rule K then
  gives trace keys by "Otherwise", with nothing open.
  - `measure.py`, which §7's table follows, compares occurrence by
    occurrence and calls the family "mixed".
  - So the rule as written and the table disagree on what the family's
    status is.
- **For a pass:**
  - State Rule K's unit, per instance total or per play (instance and
    method), so that the rule and the measurement agree.
  - State `mul_then_add`'s status under that unit.
  - If it stays open, name the input that would settle it (the method
    followed). Say whether any permitted source can supply it, or whether
    the status quo is final there, as A6's no-decision row would make it.

**L2 (minor). "A family it moves to instance keys moves under both
readings" does not follow from Rule K's wording.**

- §7: "Rule K is therefore stated under the copies-and-cells reading, which
  is the stricter one. A family it moves to instance keys moves under both
  readings."
- Rule K's strict clause is "fewer at one of these somewhere", where
  "these" covers both copies and cells. A family that is equal in copies
  everywhere and fewer in cells somewhere satisfies Rule K. Under the
  copies-only reading the two keyings tie, so that reading would not move
  it.
- No bank family is like this: the 4 dominated families each save copies
  (2, 2, 2 and 1 to 0). Over Θ, though, the sentence is a claim about the
  rule, not the bank.
- **For a pass:** require a strict saving in copies (the term both
  readings price), or qualify the sentence.
