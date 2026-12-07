# 142. The number of puzzles from the leave-one-out wall

**Status:** research (Claude, 2026-12-06; rewritten 2026-12-07 for "mastered means passed"). Replaces note 95 P2, which the project lead rejected on 12-06 23:11. The count is the most puzzles for which a player missing any one still waits at least a month past its own end. With the content ending at the last lesson, how many that is depends on which of his goals gives way in [note 138 §5](138-coins-on-the-memory-clock.md#5-three-ways-out-each-giving-up-one-goal), Reviews are to raise a building's rate permanently (12-06 23:57), which rules out case (i) below, and the month was only his example of a long wait (12-07 00:06): the count waits on the wall's length from [note 148](148-unreasonable-wait.md). Governs: the number of puzzles a course has (Q-PUZZLESET). Numbers: `max_puzzles_flat`, `fall_needed`, `tail_needed` and `puzzle_count` in [`138-coins-on-the-memory-clock.py`](138-coins-on-the-memory-clock.py).

**The question.** The project lead, 12-06 23:09: "The number of puzzles should be set by the total number of skills. Like that's already determined from past constraints. If I'm mistaken about that, what's the actual free parameter?" Then, 23:11, of note 95's rule (as many as can be made distinct and good, fewer than skills): "that's not a good rule." What his constraints fix about the count, and how.

## 1. His constraints on the count

- **Leave one out.** "if you have a really good score on all but one of the puzzles, you should not be able to afford everything in a reasonable amount of time ... Some of this should end up being a function of how many upgrades exist" (11-27 00:20). The wall is an unreasonable wait, and a month is his example of one: "Waiting 1 month is exactly ... the sort of wall that we're looking for" (12-03 01:59).
- **Bonuses add.** "the multipliers from all of the different problems add together" (11-26 22:10). So with P puzzles and budget F_max, missing one removes a share δ_p = (F_max − 1)/(P·F_max) < 1/P of income.
- **The end.** The content ends when every skill is mastered and every puzzle has a decent score (11-26 22:20); a skill is mastered at its first review rated medium or easy, so the end is about a day after the last lesson (decision 2026-12-07 "When a skill is learned and mastered").
- **Play time doesn't matter** (Q-PLAYTIME; 11-24 16:51): the rules hold for a player who studies 15 minutes a day as for one who studies an hour or more.
- **Many fewer puzzles than skills**, about 1 to 10, "not a goal" (11-26 19:32).

## 2. The count follows from the wall

Missing one puzzle costs a share δ_p of income, which shrinks as P grows, so the wall shrinks as P grows and leave-one-out caps the count. Note 138 §3 shows the cap for any production, gate and price rule: a town must earn, in the 23 days from a week to a month after its last lesson, less than about 1/(P − 1) of everything it earned before. How that cap binds depends on how the town's income behaves after the last lesson, and that is the choice in note 138 §5:

- **(i) Income falls when the lessons end.** No cap from the wall: any P is reachable by making a building's income fall further after its lesson, by about 23·(P − 1)/(T + 7) for a player whose lessons take T days. The count then needs a further goal that says how far income may fall.
- **(ii) Income keeps growing with the town.** P < (T_fast + 30)/23, with T_fast the course of the fastest player the game serves: 3 puzzles at an hour a day, 1 at three hours.
- **(iii) Coin buying runs on past the last lesson.** P < (T + L + 30)/23 for a coin end L days after the last lesson, so the count and the tail's length fix each other.

## 3. The rule

**Rule.** A course has the most puzzles for which every player missing one, whatever it studies a day, meets the leave-one-out wall past its own end. The wall's length comes from a defined method, not from the month he gave as an example (12-07 00:06; [note 148](148-unreasonable-wait.md)), and income does not fall when the lessons end, since reviews raise a building's rate permanently (12-06 23:57). Within that cap, more puzzles never take anything away: each one is something to think about between lessons (the purpose, 11-26 18:58), and adding one makes no other less outsized (note 95 §2). So the count is the cap.

**Grade 4.** No count until note 148 gives the wall's length. Under the current production (income growing with stability) the walls allow 1 puzzle (note 138 §4). Grade 4 has 10 puzzles built (note 116 §5).

## 4. What this changes, and what stays open

- **Supply.** The puzzles stage keeps making designs until it has as many good, distinct designs as the count, no two so alike that keeping both makes the set worse (locked puzzle philosophy, 12-07). The stage now stands in for distinctness with one puzzle per set of skills (note 116, M5), which can both keep two near-identical designs on different sets and refuse two different designs on one set; it is replaced by a measure of how alike two designs are once the count is known. The current design space performs 19 sets of skills.
- **The DAG is changing.** The count is recomputed from the course whenever its lesson minutes or skills change. The DAG on main has no lesson minutes yet; the numbers above use the 273-skill DAG's 2,845 minutes.
