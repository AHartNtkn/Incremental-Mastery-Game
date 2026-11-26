# Tool review 1: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** game/src/ui and game/src/style.css at 8454b73 (d407ecf, 025f2bd). The screen was run in Chromium on a new game, and on a six-day state built through the core rules.
**Governing:** Anthony's 2026-11-26 16:01 notes (docs/vision/gameplay-in-anthonys-words.md); principle 13; brainstorm 09 "Every bar counts down"; decision "The game's guide shows each direction at once" (note 25 C6)
**Verdict:** fail (F1, shared with game review 1)

## Anthony's three notes

1. **A countdown on every bar.** Met. I saw a ticking countdown on the day bar ("New day in …"), the harvest meter ("stops at … in …" / "full in …"), the granary ("done in …") and each research bar. No console errors.
2. **An indicator of what happens when a bar fills.** Met for every bar: the research icon on research bars, the harvest and coins icons on the meter, the day bar's "the day's plots and research are chosen". A built building with no research of its own coming shows "🔬 –", and on tap it says why.
3. **Walkthroughs with no unexplained delay.** Met. The game passes guide delay 0. The engine reveals at `t >= onset + 0`, so the direction shows with the goal. Any positive delay would render a "Hint in Ns" bar.

The zero delay follows from note 25 C6's objective. With no information target read in the game (Card discards guide logs; README choice 11), any positive time price makes zero optimal.

## F1 (blocking): research countdowns show seconds for forecasts that are wrong by days

On the six-day state (work done at 09:00 each day), three buildings show "🔬 3d 14:59:49". Game review 1 measured that forecasts beyond tomorrow are right 8 times in 48 when the player works at 14:00, with errors of 1 to 5 days. The commit's own residual says days after tomorrow are not exact off the declared path.

So the screen presents an inexact forecast as an exact one. That fails the principle-13 test: the player cannot predict what happens next. The fix may be in core (an exact forecast) or here (show only what is exact). It closes both reviews.

## Minor

- F2: the wonder's dashed outline carries no label or bar on the screen. What it waits for appears only on tap. Under principle 13, either show a short indicator or record why a tap is enough.
