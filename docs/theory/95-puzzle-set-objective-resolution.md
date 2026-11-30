# 95. What ranks a course's number of puzzles

**Status:** research (Claude, 2026-11-30). This settles the A2 exit of the ask draft `docs/ask-drafts/puzzle-set-standard.json`. The sources rank N = 0 below N ≥ 1, and say the first puzzle should open early. Above one puzzle, coverage (more puzzles, spread openings) and outsizedness (fewer puzzles) pull opposite ways. No source weighs them, and coverage needs player behaviour, which an ask may not take up. So the count is a chosen content input inside the feasible set, and no ask is sent. Governs: the puzzle set-level standard (decision 2026-11-26 on the second currency); docs/ask-drafts/puzzle-set-standard.json.

2026-11-30. Claude's research. Asked by the coordinator to build the
research ask for the set-level puzzle standard. The ask's A1 is stored.
At A2 the objective that ranks puzzle counts has no source (the
non-learning-interactions thread, 2026-11-30 01:31, lists what exists).
By research-asks.md A2, an unsourced objective is a pending decision,
settled first. This note settles it.

## 1. What the sources say puzzles are for

- **Purpose.** Note 76 opens from Anthony's request (2026-11-26):
  lessons and reviews leave "long stretches with nothing to do". He
  asks for other interactions, "available more often", that give the
  player something to think about and to spend on. Puzzles are the
  main such activity (note 76, 19:26).
- **Admissibility.** Note 76 Prop. 8 gives the conditions that keep
  learning dominant: a derived unlock, not study, a bounded rate, and a
  persistent best result. The decision of 2026-11-26 adds "fewer than
  skills", and that puzzles are chosen after the subject's DAG and
  interfaces are complete. Rule (b), the leave-one-out rule and Rule M″
  (note 88 §§4a, 4c, 4e) refuse a course whose puzzles, against b·ℓ_max,
  push Σ a_p to 1 or d·F_ref(o_j) to δ₋.
- **Size, not count.** "Outsized … the best upgrades possible" (note 85
  §1) and the balance rule (note 88 §4) fix each puzzle's bonus and the
  level factor k against whatever budget the puzzles have. Neither ranks
  how many puzzles there are.

## 2. Derivation

**The purpose ranks N = 0 below N ≥ 1.**
- With no puzzle, the stretches between lessons have nothing to think
  about, which is what note 76 was opened to fix.
- With one open puzzle, there is always something to think about. A
  puzzle scored by the hypervolume of all solutions (Prop. 8, several
  metrics) can still be improved until its bounded rate is reached, and
  its persistent best means play is never wasted.
- So the purpose is met from the first puzzle on. It is met for more of
  the course the earlier that puzzle opens, and a puzzle opens when its
  units are learned (Prop. 8 condition 1).

**Above one puzzle, the purpose ranks sets by coverage (review 1, AI1).**
- A puzzle can be exhausted. Prop. 8 condition 3: "once they are solved
  as well as the player can, only learning opens more". So one puzzle
  does not fill the whole course.
- The purpose ranks sets by coverage: the share of the course in which
  some open puzzle is still below what the player can reach.
- Let τ be the time a player takes to exhaust a puzzle. Puzzle p covers
  about [o_p, o_p + τ]. Adding a puzzle never shrinks the union of
  these intervals, so coverage never falls as puzzles are added. It
  rises most when openings are spread over the course rather than
  bunched.
- τ is how players behave, and no source gives it. An ask may not take
  up learner data or experiments (decision 2026-11-24 "Research asks are
  about procedure only"). So coverage can be ranked in direction, but
  not computed.

**A sourced term pulls the other way.**
- Rule (b) fixes the puzzles' total bonus budget F_max (note 88 §4a). So
  the more puzzles, the smaller each one's share a_p.
- Anthony asked that puzzles have "an outsized effect … the best
  upgrades possible" (note 85 §1). That favours fewer, larger puzzles.
  Note 88 §1 found "outsized" unmeasured.
- So coverage favours more puzzles spread over the course, and
  outsizedness favours fewer. No source says how to weigh one against
  the other.

**More puzzles also cost.** They bring more monuments (note 88 §4c: one
puzzle each). They bring the course closer to refusal by rule (b) and
Rule M″. And they need more curated content.

**The result.** Every term is sourced, but the weighting is not, and
the coverage term's input τ is player behaviour. The objective does not
separate counts above one, and no ask can supply the missing pieces.

## 3. Rule

**P1.** A course with puzzle content has at least one puzzle, and the
set includes the earliest-opening candidate in the pool.

**P2.** Beyond P1, the count and the opening days are a chosen content
input (CLAUDE.md rule 12: only chosen inputs are written), like the
choice of which puzzles. They are chosen inside the feasible set:
- fewer than skills;
- every puzzle admissible under note 76 Prop. 8;
- rule (b) and Rule M″ pass, computed by `game/src/core/coin-schedule.ts`
  on the course's real reference path (note 90 Rule R).

The calculation refuses a set outside the feasible set. The choice
records its reason with the content, under two guides:
- coverage favours openings spread over the course;
- outsizedness favours fewer puzzles.

Anthony's rule of 2026-11-26 23:08 says that a number coming from a
calculation is implemented as that calculation, and trial and error is
not a calculation. It does not bind here, because no calculation
determines the count (§2). The count is a choice like the choice of
puzzles, and a playtest may change it. A playtest that measured τ would
also let coverage be computed. If that happens, the part coverage
decides becomes a calculation, and 23:08 then applies to it.

**P3.** None of this can be applied yet. Puzzles are chosen after the
subject's DAG and interfaces are complete. The only reference path that
exists is the built-in stub's (the reference-path stage is current only
for `content/stub-dag.json`). So the feasible set is computed when a DAG
produced by procedure P exists.

## 4. The ask

The ask draft stops at A2 for the count, because its objective does not
separate counts above P1. No ask is sent. Note 88's calculation passes
or refuses a given set; it does not search for the largest admissible
one (review 1, AI3). Such a search would itself be a calculation, built
when a real reference path exists, if a chooser needs it. The draft is
kept with its A1, so that an objective which later gains a source can
restart it at A2.

## 5. Residual

- If Anthony states what more puzzles should achieve, that statement
  is the objective's source, and the ask restarts at A2.
- If Anthony weighs coverage against outsizedness, that is the
  objective's source, and the ask restarts at A2.
- τ and the worth of variety are unmeasured until a playtest.
