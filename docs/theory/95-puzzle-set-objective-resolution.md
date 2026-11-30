# 95. What ranks a course's number of puzzles

**Status:** research (Claude, 2026-11-30). This settles the A2 exit of the ask draft `docs/ask-drafts/puzzle-set-standard.json`. The sources rank N = 0 below N ≥ 1, and say the first puzzle should open early. Above one puzzle, no sourced objective ranks the count. That is a matter of player experience, which an ask may not take up (decision "Research asks are about procedure only"), so the count is a playtest stopgap inside the feasible set, and no ask is sent. Governs: the puzzle set-level standard (decision 2026-11-26 on the second currency); docs/ask-drafts/puzzle-set-standard.json.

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

**Above one puzzle, the purpose does not separate the counts.**
- More puzzles add variety, more ways to spend coins, and more
  monuments (note 88 §4c: one puzzle each). They also bring the course
  closer to refusal by rule (b) and Rule M″, and need more curated
  content.
- Whether that variety is worth it is how play feels to a player. No
  source measures it, and an ask may not take learner data or
  experiments (decision 2026-11-24 "Research asks are about procedure
  only"). This is the first exit of A4 applied to the objective: the
  sourced objective ties across N ≥ 1.
- The decision of 2026-11-26 already names cadence, production rates and
  costs of the second currency as "prototype stopgaps, tuned by
  playtest". The count above one is of that kind.

## 3. Rule

**P1.** A course with puzzle content has at least one puzzle. Among the
candidate puzzles, the set includes one that opens as early as its
units allow.

**P2.** Beyond P1, the count is a playtest stopgap. It must fit the
feasible set:
- fewer than skills;
- every puzzle admissible under note 76 Prop. 8;
- rule (b) and Rule M″ pass, computed by `game/src/core/coin-schedule.ts`
  on the course's real reference path (note 90 Rule R).

The calculation refuses a set outside it. The stopgap is never typed as
a derived number. It is recorded in `game/README.md`'s "choices made
here", like the other stopgaps of the second currency.

**P3.** None of this can be applied yet. Puzzles are chosen after the
subject's DAG and interfaces are complete. The only reference path that
exists is the built-in stub's (the reference-path stage is current only
for `content/stub-dag.json`). So the feasible set is computed when a DAG
produced by procedure P exists.

## 4. The ask

The ask draft stops at A2 for the count, because its objective ties
above P1. No ask is sent. One question could still become a
well-defined ask once a real reference path exists: the largest count
the feasible set admits, as a function of b, ℓ_max and the opening
days. But note 88 §4e already computes that on any given path, so it
is a calculation, not research. The draft is kept with its A1, so that
an objective which later gains a source can restart it at A2.

## 5. Residual

- If Anthony states what more puzzles should achieve, that statement
  is the objective's source, and the ask restarts at A2.
- The worth of variety is unmeasured until a playtest.
