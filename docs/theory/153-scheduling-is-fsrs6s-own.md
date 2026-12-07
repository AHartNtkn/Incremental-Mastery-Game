# 153. What overrode FSRS-6's own schedule

**Status:** Claude's research, 2026-12-07; audit done, removals in progress. Governs: every rule of ours that overrides or reinterprets FSRS-6's schedule at its default desired retention.

## 1. The rule now

The project lead agreed to FSRS-6's published defaults on 12-06 23:28, and its default desired retention is 0.9. On 12-07 (02:26, 02:30, 02:32) he made explicit what that means for the schedule. A unit's review comes due when its recall at the end of a day would fall below 0.9, and that is all. The player decides how many due reviews to do, and nothing depends on their minutes (the constraints file (removed 2026-12-07; see git history) K3, I12). Under this retention, a unit's interval is its stability.

We had put a second goal of our own on top of this: note 46's objective (maximise long-run recall, then bias), stated to him as K3 on 12-06. Without a budget, that goal reads as "review every skill every day". That conclusion was an artifact of scoring by time-averaged recall in a model with no cost for over-frequent review. It is not a fact about memory: the spacing effect says over-frequent review hurts durable retention. Our claim is retracted (note 152 §2).

## 2. What rested on our objective or the budget

Each item below either overrides FSRS-6's schedule, or rests on note 46's objective or on a daily budget. Each one names what happens to it.

| # | Rule | Where | Effect today | What happens |
|---|---|---|---|---|
| 1 | The rollout planner: candidate days (Math Academy targets 0.8 / 0.9 / 0.95, lessons-first, LP rounding of note 08, prep bundle) scored by note 46's objective over a horizon | `planner.ts` planDay, `lp.ts` | Picks which reviews happen; may review early or late against FSRS | **Removed.** The day's reviews cover every unit due at 0.9 |
| 2 | Daily budget (the mean of recent study minutes, at least 15) | `game.ts` assumedBudget, `TUNING.standardDayMin`, `RECENT_DAYS` | Drops due reviews that don't fit | **Removed** (12-07 02:26) |
| 3 | Hold / rotation / outside regimes, the hold rule, baskets with rest days | `course-schedule.ts` | Replaces FSRS's intervals with fixed cycles | **Removed** |
| 4 | Note 75's relative value, note 150's certificates, the discounted note 41 leaf | `relative-value.ts`, `value.ts`, day log | Scores the planner's candidates | **Removed** with item 1 |
| 5 | How many items a review poses: note 42 Q3's value of information for the next maintenance policy, priced by note 41's minute price λ from the budget | `review.ts` | Reviews pose more than one scored item | **Removed.** A review is one FSRS rating, so it poses one scored item, graded by its time (L1) |
| 6 | Remediation scored by the planner's objective | `game.ts` remediation | Holds a failed lesson for a prerequisite review | **Removed.** A failure blamed on a prerequisite is a failed retrieval of it: its FSRS lapse brings its review due, and on a later day it takes the prerequisite's mastery away, which closes the lesson until a review restores it (mastery section, approved 12-07 00:30) |
| 7 | "Study more": replan with one more standard day's minutes | `game.ts` studyMore | Adds reviews that FSRS has not made due | **Removed.** Every ready lesson is always offered; no review is added before FSRS makes it due |
| 8 | Lesson offer order by note 41 §5 scores (long-run value under note 46, a budget fit) | `value.ts` lessonScores | Orders the offered lessons only | **For his review.** Without note 46 there is no derived order. Options: (a) by readiness, the chance of passing given the prerequisites' recall; (b) by how many later skills a lesson opens; (c) content order. Each changes only the order shown, never what is offered |
| 9 | The lesson pass threshold and the guess bound, to be derived from K3 (design Part D item 7, constraint K4) | `lesson.ts`, `MAX_GUESS`, p* = 0.9 | Decides when a lesson passes and how many problems a posing groups | **For his review.** K4 says these come from the scheduler's objective, and the scheduler has no objective now. They need another derivation, or he sets the goal they serve |
| 10 | The harvest's knowledge rate h = mean ln(1 + S) | `economy.ts` | Income | **Kept.** At retention 0.9 the interval is S, so this is the mean log interval as A3 intends; design Part D item 8's mismatch disappears |
| 12 | The stability cap C = 3,650 days, ours (note 09), where the published FSRS caps at 36,500 | `memory.ts` S_MAX | Caps any interval at ten years | **For his review.** It existed for the planner's proofs, which are gone with item 1; keeping FSRS's own cap is the default unless he wants intervals shorter |
| 11 | The reference path and coin schedule, computed by the planner at 15 minutes a day | `tools/reference_path.ts`, `coin-schedule.ts` | Coin prices (already stale) | **Rebuilt** on the due rule once items 1–7 are out; still under ask 126 |

## 3. What is not affected

- The memory model itself: FSRS-6 weights, the floor, the cap and the end-of-day clock.
- Mastery: Good or Easy on a later day.
- The pool size of 16, computed from "unlikely to remember its answer" on FSRS-6's curve.
- Skill prices.
