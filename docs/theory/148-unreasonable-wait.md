# 148. How long a wait is unreasonable: the leave-one-out wall from a defined method

**Status:** research (Claude, 2026-12-07); in progress. Governs: the leave-one-out wall's length, and through it the puzzle count (Q-PUZZLESET) and when coin buying ends. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** A player with every puzzle at its best but one "should not be able to afford everything in a reasonable amount of time" (11-27 00:20). We had read his example, a month (12-03 01:59), as the wall. He corrected that on 12-07 00:06: "a month was my example of a long time. I feel like the actual point of diminishing returns may have a more objective answer, like the elbow of a curve or something. This issue MUST have come up in the past, of using an exponential curve to characterize an imagined wall past which it's unreasonable to go. We should use well defined methods, not rely on an example from my gut." What well-defined method gives the length of a wait past which it is unreasonable, and what does it give here?

## 1. What the wall is made of

Note 138 §2: a player missing one of P puzzles earns (1 − δ_p) of the full player's income, δ_p = (F_max − 1)/(P·F_max) < 1/P. It finishes buying W = (δ_p·D + 7)/(1 − δ_p) days after its own end, where D is what the full player earned before the end, counted in days of its income after the end. For large F_max, W ≈ D/(P − 1). Read without formulas: missing one puzzle makes every purchase about 1/(P − 1) slower, so the wall is the buying span divided by P − 1, whatever the production or price formula (note 138 §3).

So the wall's length decides the count. Given a criterion "a wait of W* is unreasonable", the count is the largest P with D/(P − 1) ≥ W*, and D is set by how long buying lasts. With buying ending a week after the last lesson and income growing with the town (the project lead, 12-06 23:57: reviews raise a building's rate permanently), D is at most the player's own course length plus a week.

## 2. What a defined method has to say

Whether the wall is a fixed time or scales with the player's own time is exactly what the method decides. It matters, because players' courses differ about twelvefold between 15 minutes and three hours a day (Q-PLAYTIME):
- **A fixed wall** (W* days whoever the player is). Then the fastest player sets the count, P ≤ 1 + D_fast/W*. A faster player gets fewer puzzles' worth of wall, and the count depends on the fastest playtime the game serves.
- **A wall relative to what the player has invested** (W* = x times the time it has already played). Then P ≤ 1 + r/x, with r = D/(T + 7) the course's earnings over its length in days of final income, a property of the income's shape and not of the player's pace. The count no longer depends on playtime, as ruling 5 asks of the coin rules.

## 3. Candidate methods and what is known of each

- **The elbow of the progress curve** (for example Kneedle, Satopää et al. 2011: the point of greatest distance from the chord of a curve normalized to the unit square). Prices that grow by one factor per purchase against income that grows slowly give a progress curve close to a logarithm, which has no elbow of its own: Kneedle's point moves with the range plotted. The elbow criterion's dependence on scaling is the main objection to it in clustering (Schubert 2023, "Stop using the elbow criterion for k-means", arXiv 2212.12189). So an elbow is well defined only once the curve's range is fixed by something else, and it does not by itself settle the wall.
- **Delay discounting.** The value of a reward delayed by d falls as 1/(1 + k·d) (Mazur's hyperbolic model), so the delay that halves its value is 1/k. This is a defined method with data behind it, and it gives a fixed wall. But k varies by orders of magnitude with the amount, the person and the population, so using it means taking a published number to the project lead case by case (CLAUDE.md ruling 9), and it does not say which reward a coin purchase is.
- **Relative judgement of durations.** Durations are judged in proportion to a reference duration (scalar timing, Gibbon 1977; Weber's law for time). A wait is then long or short relative to what the player has already put in, which gives §2's relative wall. Its fraction x still needs a source.
- **The idle-game genre's own practice.** Incremental games set costs growing exponentially against production growing more slowly, so the time to the next purchase grows until the player resets or the content ends ("The Math of Idle Games", Pecorella, Kongregate, 2016; "Quest for Progress", GDC Europe 2016). Whether the genre defines the point where that wait becomes unreasonable, and how, is the next thing to read.

## 4. Next

1. Read the genre's treatment of walls (Pecorella's articles and talk; Gamasutra/Game Developer postmortems) for a defined criterion, and the timing and discounting literature for whether "unreasonable" has a relative or an absolute form.
2. If one method follows from the project lead's goals, apply it and compute the count. If the choice between a fixed and a relative wall is left open, that choice is a goal and goes to him. If a well-defined problem remains (for example the wall that maximizes a stated objective under a stated model of when players give up), write it as an ask.

## 5. A second length: what a "session" is (Z3)

Z3 asks that a monument cost "more than a basic upgrade" and that "the player should be able to get one per gameplay session, if they desire. But it should be a meaningful cost" (11-27 01:09). No constraint says what a session is.

**His words.** He does not measure play in minutes: "My understanding is that there was a way to set it up so the session length doesn't matter" (11-27 01:26, re-sent 11-30 00:25); "I have no clue how you would relate a play time in minutes to the metrics that actually matter" (12-02 00:56, I12). What he does describe is returning: a cap "encourages players to return" (11-24 17:35), and "7 days is kind of pessimistic about how often a player will return, assuming they're actually consistently playing the game" (11-27 00:12, C9). So a session, in his usage, is one return to the game, whatever its length in minutes.

**The literature.** Game analytics count a session as one continuous stretch of play between opening the game and leaving it, and report sessions per day and their length (GameAnalytics' and Unity's standard metrics). That matches "one return". Idle games are built around several short returns a day, but this game's schedule is in whole days: FSRS-6 schedules reviews by day, and what a return can do changes at most once a day.

**Reading.** A session is one return to the game. The most often a consistent player needs to return is once a day, when that day's reviews fall due. So "one monument per session, if they desire" means: **a monument costs more than any upgrade open when it opens, and no more than the coins one day of income brings at that time**, for the typical player (note 166). A player who earns more than typical can buy it sooner, which is fine. A player who returns less often can buy several when it returns. This reading takes no minutes and no reference player.

**Status of the day.** The project lead picked this reading on a card (12-07 02:49) and then said "'a days income' was a gut estimate, not a constraint" (02:49). So a session is one return, and the day is an example: the monument's price, like the wall's length (§1 to §4), comes from a defined method, still to be found.

**What it changes.** The monument's price is fixed by the income at its opening, which the course and the memory model give (note 138 §0). If he meant a session as something else, for example a weekly visit, monuments would cost up to seven times as much.

## 6. A method: the wait that makes skipping never pay (Claude, 2026-12-08)

The wall exists so that a player "who skips even one can't buy everything without a wait like that"
("Everything pays, and it all lands together"): skipping a puzzle must never be the better plan. A player
who has skipped puzzle p has two ways to finish: wait out the wall, or go back and solve p. Waiting is
unreasonable exactly when solving is clearly quicker. So the wall is at least the time solving p to a decent
score takes this player, with a margin the player can tell apart: durations are judged in proportion
(scalar timing, §3), so "clearly longer" is longer by the Weber fraction w_t of duration judgement.

  **W_p ≥ (1 + w_t) · (the player's time to solve p to a decent score).**

Both sides are in the player's own time. Counted as a share of the player's course, it is
ω_p = (1 + w_t)·M_p / M_course, M_p the minutes p takes and M_course the course's study minutes. Study minutes
a day cancel, so the wall needs no playtime as an input (the project lead, 12-02 00:56). The target is the
typical player's (note 166): M_p is the puzzle's par and M_course the course's, so a player who solves faster
than par meets a shorter wall, which is fine. M_course is about the same at every pace (note 161 §4's mastery days:
549 × 15 = 8,235 minutes at 15 minutes a day, 59 × 180 = 10,620 at three hours), so the wall is relative, as §2 found "Play time doesn't matter" requires. M_p comes from the puzzle's own par once
puzzles exist; w_t is taken from the duration-discrimination literature when this is applied.
