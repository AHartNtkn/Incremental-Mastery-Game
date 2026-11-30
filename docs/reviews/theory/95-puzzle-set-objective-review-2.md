# Theory review: note 95, what ranks a course's number of puzzles (review 2)

**Verdict: fail, one finding and one correction.** AI2–AI4 are applied
correctly, and the coverage ranking (AI1) is the right reading of Prop.
8. But the term set against coverage misreads note 88. Under rule (b) a
puzzle's share does not shrink as puzzles are added (AJ1). Without that
term, the note's own derivation no longer ends in a tie. Also, the
withdrawn claim is still live in §2's first block (AJ2).

Reviewer: as review 1. Reviewed at `bc76688`
([note 95](../../theory/95-puzzle-set-objective-resolution.md)).

## What holds

- **Coverage.** Exhaustion (Prop. 8 condition 3), coverage as the
  share of the course with an unexhausted open puzzle, the interval
  model [o_p, o_p + τ], and "never falls as puzzles are added" all
  follow. τ is player behaviour, so it is not askable (decision
  2026-11-24). Right.
- **AI2.** The count is a chosen content input under rule 12, and the
  note says how 23:08 applies, including when a measured τ would turn
  part of it into a calculation. Sound.
- **AI3, AI4.** Applied.

## Finding

**AJ1 (rule (b) does not shrink a puzzle's share as the count grows).
Must fix.** The note says: "Rule (b) fixes the puzzles' total bonus
budget F_max (note 88 §4a). So the more puzzles, the smaller each one's
share a_p", and from this, that outsizedness favours fewer puzzles.
Note 88 says otherwise:

- a_p = (h − δ₋)/(I_p + h) depends only on that puzzle's own opening,
  through I_p. It does not depend on how many other puzzles there are.
- F_max = 1/(1 − Σ a_p) is not fixed. It rises as puzzles are added.
- B̄_p = a_p·F_max, so each puzzle's bonus grows, if anything, with the
  count. Its share of income at full score, B̄_p/F_max = a_p, is
  unchanged.

So adding a puzzle makes no existing puzzle less outsized, and the
"fewer, larger puzzles" term has no basis in the cited rules. What is
left on §2's own terms:

- coverage, which never falls as puzzles are added;
- the feasible set (fewer than skills, Prop. 8, rule (b), Rule M″),
  which caps the count;
- "more curated content", which is authoring cost. The note names no
  source that makes it a player objective.

On these terms the purpose weakly favours the largest feasible set with
openings spread over the course. That is a ranking, not a tie. Only the
order among maximal feasible sets is left, and τ decides it.

Either:
- derive what this ranking gives. For example: among feasible sets,
  prefer one that no other feasible set contains, then compare
  maximal sets by how their openings spread, which needs τ. Then say
  what of P2 remains a choice; or
- name a sourced term that favours fewer puzzles, and the
  calculation that shows it, so that the tie is real.

## Correction

**AJ2 (the withdrawn claim is still live).** §2's first block still
says "With one open puzzle, there is always something to think about"
and "So the purpose is met from the first puzzle on". The second block
withdraws both. Strike or reword the first block so it ranks only
N = 0 below N ≥ 1, and leave the rest to the coverage block (CLAUDE.md:
"never leave two live versions").

## What a passing version needs

The outsizedness term corrected or re-sourced, and the ranking that
coverage and the feasible set then give, stated (AJ1). §2's first block
consistent with exhaustion (AJ2).
