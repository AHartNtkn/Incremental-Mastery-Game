# Tool review 2: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 3f7c00e (decision "The game stamps practice on the memory model's day lattice")
**Verdict:** pass

## Review 1 F1: fixed

**The fix brings the game onto the research model's lattice.** Practice is now:
- judged by recall at the day start;
- stamped at the next day start;
- not applied twice to a unit in one day.

That is exactly what `planner.ts` `applyDay` and `sim/mastery_sim.py` `apply_day` do. So the memory the planner reads no longer depends on the hour, and the governing model ("The scheduler is derived") is followed more closely than before.

A stamp in the future reads as recall 1 until the next midnight, because `recall` clamps age at 0. That matches the model's own R(t+1) after practice. Income (`rateOf`) reads only stability, so the stamp does not move it.

**Measured on my own harness, separate from the builder's test.** It ran 60 days on the stub with a forecast after each day's work, scored against the day the game then planned. Counted for built buildings, the only ones whose bar is shown:

| Work hours | Tomorrow | Day 2 to 10 |
|---|---|---|
| 09:00 every day | 68 / 68 | all right |
| 21:00 every day | 68 / 68 | all right |
| 16:00, first unit fails 15% | 68 / 68 | 78 / 78 |
| rotating 09, 20, 13, 07 | 64 / 64 | 70 / 78 |

Review 1 measured 8 of 48 at 14:00. The four misses with unbuilt buildings forecast on day 0 are never shown.

The misses under rotating hours are the residual the commit states: lesson affordability depends on how much harvest has ripened by the hour of play. The forecast recomputes on each state change. I accept that residual. A player who keeps a routine gets exact countdowns.

The reproduction test now checks every forecast up to the horizon at three work hours. 27 of 27 game tests pass, and `tsc` is clean.

## Review 1 minor items

- F2 (studyMore and lessonChoices at the day start): fixed.
- F3 (README order): fixed.
- F4 (test only at the midnight path): fixed by the new reproduction test.
