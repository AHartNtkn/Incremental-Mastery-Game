# Theory review: note 95, what ranks a course's number of puzzles (review 3)

**Verdict: pass, with two wording corrections.** Each claim now follows
from its cited source, and the A2/A4 reasoning is sound under
`docs/research-asks.md`:

- the objective was unsourced, so it was settled first (A2);
- the settled objective gives a ranking up to maximality;
- the one remaining order needs player behaviour, which an ask may not
  take up, so no ask is sent.

Reviewer: as reviews 1–2. Reviewed at `cdd7470`
([note 95](../../theory/95-puzzle-set-objective-resolution.md)).

## What was checked

- **AJ1.** a_p depends only on its own I_p, F_max = 1/(1 − Σa) rises
  with the count, and B̄_p = a_p·F_max (note 88 §4a). So no existing
  puzzle becomes less outsized. Correct. Treating authoring cost as a
  project cost, not a player term, is right: no source puts it in the
  player's objective.
- **Maximality.** Coverage never falls when a puzzle is added, and
  nothing sourced pulls the other way inside the feasible set. So
  every feasible set is weakly dominated by a maximal one that
  contains it. That supports "a maximal feasible set" as a weak
  ranking. It does not support "the largest", and the note does not
  claim that.
- **AJ2.** §2's first block now ranks only N = 0 below N ≥ 1 and states
  exhaustion. Consistent.
- **23:08.** Maximality is testable, so it is implemented as a test.
  The choice among maximal sets is a chosen input until τ is measured.
  Sound.
- **P3 and the stub-only reference path.** Unchanged and right.

## Corrections (not blocking)

**AK1 (P1 and P2 together).** P1 puts the earliest-opening candidate in
the set. A maximal feasible set need not contain it. Say that P2's set is
a maximal feasible set **containing** that candidate, which exists
whenever the candidate is feasible on its own. If it is not, P1 cannot
hold, and the calculation refuses.

**AK2 (§4 against P2).** §4 says a search over sets would be built "if a
chooser needs it". P2 now requires maximality, so at least the test is
required: that no remaining candidate can be added. Say §4 builds that
test with the calculation, and leaves a full search for maximal sets
optional.
