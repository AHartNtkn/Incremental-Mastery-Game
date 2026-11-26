# Tool review 1: game

**Reviewer:** Review the pipeline and records tools (W8; a different thread from the builder, "Fix game interface timers and walkthroughs")
**Reviewed:** game/src/core at 8454b73 (changes d407ecf and 025f2bd)
**Governing:** docs/workflow-correction.md; the scheduler row of CLAUDE.md (notes 10, 41, 46, 48, 49; decision "The scheduler is derived"); game/README.md choices 6 and 13; principle 13
**Verdict:** fail (F1)

## What holds

**Planning each day as of its midnight (choice 13) is consistent with the scheduler research.** The research model is a daily decision process:
- `sim/mastery_sim.py` `apply_day` and the game's own `planner.ts` `applyDay` evaluate recall once, at the integer day start `st.t`, and stamp each practice at `t + 1`.
- Note 46 ranks daily decisions on that lattice.

Before this change the game evaluated recall at the moment the player first opened the day, a fractional time the model never uses. Evaluating at the day's midnight puts the game's decision on the model's own lattice.

One difference remains, and it predates this change: the game stamps practice at its real time, while the model stamps it at the next day start. That difference is where F1 comes from.

Other checks:
- The plan's seed is a function of the day, so the replay is deterministic.
- The assumed budget reads standard minutes, which the replay records the same way.
- 25 of 25 game tests pass, and `tsc --noEmit` is clean.

**Tomorrow's countdown is exact.** I measured it on my own harness, separate from forecast.test.ts: 60 simulated days on the stub, with a forecast every day. At three times of day for the player's work (00:00, 01:00 and 14:00), the next-day answer was right 132/132, 132/132 and 112/112 times.

## F1 (blocking): beyond tomorrow, the countdown is wrong for a player who plays in the afternoon, and it shows seconds

The forecast replays each future day with its work done at that day's midnight. The real player works later in the day.

Same harness, forecasts that name day 2 to 10:

| Player's work done at | Forecasts right | Errors |
|---|---|---|
| 00:00 (the declared path) | 28 / 28 | none |
| 01:00 | 28 / 28 | none |
| 14:00 | 8 / 48 | the research came 1, 2, 3, 4 or 5 days later than forecast (8 each) |

The error is always late. A review done at 14:00 has 0.42 days elapsed at the next midnight. The replay's midnight review has a full day elapsed. So the replay sees lower recall and schedules research sooner.

The commit's W9 residual says work later in the day "shifts recall slightly and can change a later plan". The measurement says it changes most later plans, by up to five days.

The screen then shows these forecasts as ticking countdowns to the second ("🔬 3d 14:59:49"). Principle 13 (the player can predict what happens next) is not met by an indicator that is precise to the second and wrong by days.

Ways to close it (the builder's choice):
- replay each future day's work at the time of day the player actually works (today's work time, or the recent mean);
- stamp practice on the model's day lattice, as `applyDay` does, so the time of day stops mattering;
- show only what is exact (tomorrow), and a coarser "in about N days" beyond it.

Whichever is chosen, the measurement above should become the reproduction test, at a non-midnight work time.

## Minor

- F2: `studyMore` still plans at `nowDays(g)`, not at the day start. So a study-more round is not a function of the state and the day, which choice 13 promises. The forecast path excludes study-more, so the countdown is not affected today.
- F3: README choice 13 sits before 11 and 12 in the list.
- F4: forecast.test.ts checks only the next-day answer, on the midnight path. It is a reproduction of the construction only at the operating point the construction assumes.
