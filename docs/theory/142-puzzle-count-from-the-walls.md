# 142. The number of puzzles from the leave-one-out wall

**Status:** research (Claude, 2026-12-06; rewritten 2026-12-07, and 2026-12-08 for expected-player targets and real-time coin income). Replaces note 95 P2, which the project lead rejected on 12-06 23:11. The count is the most puzzles for which the expected player missing any one still meets the wall of [note 148 §6](148-unreasonable-wait.md) past its own end; [note 161 §6](161-coin-prices-without-a-reference-player.md) gives the bound, which grows with the course's study time. Governs: the number of puzzles a course has (Q-PUZZLESET).

**The question.** The project lead, 12-06 23:09: "The number of puzzles should be set by the total number of skills. Like that's already determined from past constraints. If I'm mistaken about that, what's the actual free parameter?" Then, 23:11, of note 95's rule (as many as can be made distinct and good, fewer than skills): "that's not a good rule." What his constraints fix about the count, and how.

## 1. His constraints on the count

- **Leave one out.** "if you have a really good score on all but one of the puzzles, you should not be able to afford everything in a reasonable amount of time ... Some of this should end up being a function of how many upgrades exist" (11-27 00:20). The wall is an unreasonable wait, and a month is his example of one: "Waiting 1 month is exactly ... the sort of wall that we're looking for" (12-03 01:59).
- **Bonuses add.** "the multipliers from all of the different problems add together" (11-26 22:10). So missing puzzle p removes a share β_p/F_max of income from when p would have been solved.
- **The end.** The content ends when every skill is mastered and every puzzle has a decent score (11-26 22:20).
- **Play time doesn't matter** (Q-PLAYTIME; 11-24 16:51): the rules hold, in expectation, for a player who studies 15 minutes a day as for one who studies an hour or more.
- **Many fewer puzzles than skills**, about 1 to 10, "not a goal" (11-26 19:32).

## 2. The count follows from the wall

Note 161 §6: with puzzle p's least bonus β_p = F_max·W_p/(D_p + W_p), the expected player missing p waits at least
its wall, and the bonuses add up to a finite F_max exactly when

  Σ_p ω_p / (d_p + ω_p) < 1,

ω_p = (1 + w_t)·M_p/M_course the wall as a share of the course's study minutes (note 148 §6), and d_p the share of
the course's income still to come after p's decent score. Bonuses are not equal: a later puzzle, with less income
left to act on, gets a larger one. The bound depends on the course only through these shares, so the most puzzles
a course carries grows about in proportion to its study minutes over a puzzle's solving minutes, up to a
logarithm, and a course with many more skills carries many more puzzles.

## 3. The rule

**Rule.** A course has the most puzzles for which the bound of §2 holds. Within it, more puzzles never take
anything away: each one is something to think about between lessons (the purpose, 11-26 18:58), and adding one
makes no other less outsized (note 95 §2). So the count is the bound.

**Grade 4.** The count is reached by note 148 §8's stopping rule as puzzles are made, since it needs each puzzle's solving minutes M_p and the course's study minutes. Grade 4's skills have no components yet, so neither exists. Its 10 stored puzzles use skills the graph no longer has and are not playable.

## 4. What this changes, and what stays open

- **Supply.** The puzzles stage keeps making designs until it has as many good, distinct designs as the count, no two so alike that keeping both makes the set worse (locked puzzle philosophy, 12-07). The stage now stands in for distinctness with one puzzle per set of skills (note 116, M5), which can both keep two near-identical designs on different sets and refuse two different designs on one set; it is replaced by a measure of how alike two designs are once the count is known. The current design space performs 19 sets of skills.
- **The DAG is changing.** The count is recomputed from the course whenever its lesson minutes or skills change. The DAG on main has no lesson minutes yet; the numbers above use the 273-skill DAG's 2,845 minutes.
