# 142. The number of puzzles from the leave-one-out wall

**Status:** rule (Claude, 2026-12-06). Replaces note 95 P2, which the project lead rejected on 12-06 23:11. The count is the most puzzles for which a player missing any one still waits at least a month past its own end, at the budget F_max that allows the most. Grade 4: 22 puzzles at F_max = 10. Governs: the number of puzzles a course has (Q-PUZZLESET); F_max. Numbers: `puzzle_count` in [`138-coins-on-the-memory-clock.py`](138-coins-on-the-memory-clock.py).

**The question.** The project lead, 12-06 23:09: "The number of puzzles should be set by the total number of skills. Like that's already determined from past constraints. If I'm mistaken about that, what's the actual free parameter?" Then, 23:11, of note 95's rule (as many as can be made distinct and good, fewer than skills): "that's not a good rule." What his constraints fix about the count, and how.

## 1. His constraints on the count

- **Leave one out.** "if you have a really good score on all but one of the puzzles, you should not be able to afford everything in a reasonable amount of time ... Some of this should end up being a function of how many upgrades exist" (11-27 00:20). The wall is an unreasonable wait, and a month is his example of one: "Waiting 1 month is exactly ... the sort of wall that we're looking for" (12-03 01:59).
- **Bonuses add.** "the multipliers from all of the different problems add together" (11-26 22:10). So with P puzzles and budget F_max, missing one removes at most a share δ_p = (F_max − 1)/(P·F_max) < 1/P of income.
- **Balance.** Levels and puzzles weigh equally in the limit (11-27 00:20): k^(ℓ_max − 1) = F_max.
- **Play time doesn't matter** (locked economy philosophy; 11-24 16:51): the rules hold for a player who studies 15 minutes a day.
- **Many fewer puzzles than skills**, about 1 to 10, "not a goal" (11-26 19:32).

## 2. The count follows from the wall

Missing one puzzle costs a share δ_p of income, which shrinks as P grows. So the wall shrinks as P grows, and leave-one-out caps the count. The cap depends on how much the course earns after its last lesson against how much its length adds (note 138 §4 and §5b: W ≈ δ_p·D − T/2). D, the course's earnings in days of final income, is set by the memory model and the upgrades: it is the "function of how many upgrades exist". T, the course length, is set by the skills' lesson minutes.

With his 15-minute example, grade 4's lessons (2,845 standard minutes on the 273-skill DAG) take T = 190 days. The wall a player missing one puzzle meets past its own end, in days, computed exactly (note 138's model, returns daily):

| F_max | P = 18 | 20 | 21 | 22 | 23 | 24 | 26 | 28 |
|---|---|---|---|---|---|---|---|---|
| 2 | 10 | 0 | −4 | −8 | −11 | −15 | −20 | −25 |
| 3 | 37 | 24 | 19 | 14 | 9 | 5 | −2 | −8 |
| 5 | 54 | 39 | 33 | 27 | 22 | 17 | 9 | 2 |
| 7 | 58 | 42 | 36 | 30 | 25 | 20 | 11 | 4 |
| 10 | 58 | 43 | 37 | 31 | 25 | 21 | 12 | 5 |
| 15 | 56 | 41 | 35 | 29 | 24 | 19 | 11 | 3 |
| 30 | 50 | 35 | 29 | 24 | 19 | 14 | 6 | −1 |

A larger F_max makes each puzzle a larger share of income, but it also makes the levels steeper (k¹¹ = F_max), which brings the course's earnings later and shortens D. The two balance near F_max = 10.

## 3. Which count

The cap is the most puzzles the coins allow. Within it, more puzzles never take anything away: each one is something to think about between lessons (the purpose, 11-26 18:58), and adding one makes no other less outsized (note 95 §2). Nothing in his words favours fewer. So the count is the cap.

**Rule.** A course has P* puzzles: the largest P for which some F_max gives every player missing one puzzle, whose lessons take as long as 15 minutes a day allows, a wall of at least a month past its own end. F_max is the budget that reaches P* with the longest wall.

**Grade 4.** P* = 22 puzzles at F_max = 10 (wall 31 days), for 273 skills: about one puzzle per 12 skills. With only a wall of a week the cap would be 27. A month is his example, so 22.

## 4. What this changes, and what stays open

- **Supply.** The puzzles stage keeps making designs until it has P* good, distinct ones (locked puzzle philosophy). Grade 4 has 10. M5 keeps one per set of skills, and the current design space performs 19 sets, so it cannot reach 22. The design space must grow, for example designs that combine more of the kit's operations or families, until 22 distinct sets have passing puzzles.
- **The DAG is changing.** The count is recomputed from the course whenever its lesson minutes or skills change (`puzzle_count`). The 305-skill DAG on main has no lesson minutes yet.
- **Still open (ask 126).** Players who return every 3 to 7 days (note 138 §5), and the split of the total across purchases (§6). Neither changes the count above for players who return daily.
