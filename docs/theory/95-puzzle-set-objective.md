# 95. What ranks a course's number of puzzles

**Status:** rule (Claude, 2026-11-30; P2 replaced by note 142 on 2026-12-06), decision 2026-11-30 "A course's puzzles are a maximal feasible set (note 95)", approved by the project lead. This settles the A2 exit of the ask draft `puzzle-set-standard` (withdrawn by note 105 §7 on 2026-11-30, since this note is its record; kept in history at commit 02ff2f3d). The sources rank N = 0 below N ≥ 1, and say the first puzzle should open early. Above one puzzle, coverage favours more puzzles and nothing sourced favours fewer (review 2), so the set is a maximal feasible one (P2). Which maximal set, when several exist, needs player behaviour (τ) that an ask may not take up, so it is a chosen content input. No ask is sent. Governs: the puzzle set-level standard (decision 2026-11-26 on the second currency); docs/ask-drafts/puzzle-set-standard.json.

2026-11-30. Claude's research. Asked by the coordinator to build the
research ask for the set-level puzzle standard. The ask's A1 is stored.
At A2 the objective that ranks puzzle counts has no source (the
non-learning-interactions thread, 2026-11-30 01:31, lists what exists).
By research-asks.md A2, an unsourced objective is a pending decision,
settled first. This note settles it.

## 1. What the sources say puzzles are for

- **Purpose.** Note 76 opens from the project lead's request (2026-11-26):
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

**The purpose ranks N = 0 below N ≥ 1.** With no puzzle, the stretches
between lessons have nothing to think about, which is what note 76 was
opened to fix. With a puzzle open, there is something to think about
until the player exhausts it. Covering a stretch beats covering none.
The earlier a puzzle opens, the earlier coverage begins, and a puzzle
opens when its units are learned (Prop. 8 condition 1).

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

**No sourced term favours fewer puzzles (review 2, AJ1).**
- Adding a puzzle makes no existing puzzle less outsized. Under rule (b)
  each puzzle's share a_p = (h − δ₋)/(I_p + h) depends only on that
  puzzle's own opening (note 88 §4a). The budget F_max = 1/(1 − Σ a_p)
  rises as puzzles are added, and so does each bonus B̄_p = a_p·F_max.
  So "outsized" (note 85 §1) does not pull against the count.
- What limits the count is the feasible set: fewer than skills, Prop. 8
  for each puzzle, and rule (b) and Rule M″ on the real path. More
  puzzles bring the course closer to refusal under the last two.
- The cost of curating more puzzles is a project cost. It is not a term
  of the player's objective, and no source puts it there.

**The result: a ranking, not a tie.**
- Coverage never falls as puzzles are added. Nothing sourced pulls the
  other way inside the feasible set.
- So the purpose weakly favours a **maximal** feasible set: one to which
  no further candidate from the pool can be added without leaving the
  feasible set.
- Among maximal sets, coverage favours spread openings. Ordering them
  exactly needs τ, which is player behaviour, so no ask can supply it.

## 3. Rule

**P1.** A course with puzzle content has at least one puzzle, and the
set includes the earliest-opening candidate in the pool.

**P2.** The count is note 142's: the most puzzles for which a player missing any one still meets the leave-one-out wall past its own end (the project lead rejected "as many as can be made distinct and good, fewer than skills" on 2026-12-06 23:11). §2's argument that more puzzles never reduce coverage is why the count is that cap and not less.

**P3.** None of this can be applied yet. Puzzles are chosen after the
subject's DAG and interfaces are complete. The only reference path that
exists is the built-in stub's (the reference-path stage is current only
for `content/stub-dag.json`). So the feasible set is computed when a DAG
produced by procedure P exists.

## 4. The ask

The ask draft stops: the count is decided by P2's maximality, and the
remaining choice among maximal sets needs τ, which is player behaviour. No ask is sent. Note 88's calculation passes
or refuses a given set; it does not search for the largest admissible
one (review 1, AI3). P2's maximality test (no remaining candidate can be
added) is built with the calculation when a real reference path exists.
A full search over maximal sets is optional, built if a chooser needs it. ~~The draft is
kept with its A1, so that an objective which later gains a source can
restart it at A2.~~ The draft was withdrawn on 2026-11-30 by note 105 §7
(R7's withdrawal route); it is in history at commit 02ff2f3d. No restart is
needed: the choice among maximal sets is a chosen content input, so no
objective is left for a source to fill.

## 5. Residual

- If the project lead states what more puzzles should achieve, that statement
  is the objective's source, and the ask restarts at A2.
- If a source later gives a term that favours fewer puzzles (for
  example, a stated limit on monuments), P2's maximality is revisited.
- τ and the worth of variety are unmeasured until a playtest.
