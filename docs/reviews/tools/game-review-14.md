# Tool review 14: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 9c7e8b60, files at 9c7e8b60: `game/src/core/blame.ts`, `game/src/core/blame.test.ts`; the game as rendered by `npm run dev` in `game/` (stub content, fresh town)
**Governing:** decision 2026-11-26 "Column digits are committed at their chart cell; acts after a wrong commit are graded on their actual inputs" (note 79 §2.2); decision "Reviews of what a player handles look at it rendered"; CLAUDE.md rules 5 and 6
**Verdict:** fail

## The change

`outcomeOf` drops entries with `unscored` before attributing blame. Acts after a wrong commit that are in bounds keep the mark the session gives them, as the decision says ("blame.ts skips unscored entries").

- If every observed failure was unscored, the node's own unit takes the blame, as before. That is the existing "no unit took the blame" rule.
- `blame.test.ts` reproduces the decision's two cases.
- `tsc` is clean, 37 of 37 tests pass, and verify reports 0 errors.
- The cast on `LogEntry` is a stated stopgap until the session declares the field.
- Residual (the session's, not this tool's): until the session sets `unscored` and grades on actual inputs, acts after a wrong commit are still marked against the expected trace. Blame can over-attribute there.

The code change passes on its own. The verdict is a fail because of the look below.

## What I saw

![The town at the start of a fresh stub game](img/game-review-14-town.png)

A fresh town: the hall in the middle and two staked plots, each with a bubble "🔨 91 ✨ → ⏳ +217 ✨". The counter top left reads "174 ✨", the bar is full, "Full. Building makes room.", "New day in 2:53:45" and "Build 1 of these 2 today." Everything says what it costs, what it pays, and that the pay comes in over time. I would ship this screen.

![The first build task opened from a plot](img/game-review-14-task.png)

Tapping a plot paid 91 ✨ (the counter now reads 83 ✨) and opened "Adding three-digit numbers". It says "Follow the guide. This one doesn't count.", then "Work out 720 + 150.", then, in green, "Enter 870.". Below is "720 + 150 = ?" with an empty text box, an Enter button, undo, and Next. This is the game's placeholder for a DAG item with no module (game/README.md, Content contract: "its worked example as one fixed typed-answer problem").

## Would I be proud of it?

No. The town screen is good. But the task the player actually handles is a textbook answer field whose guide prints the answer. That is exactly what CLAUDE.md rules 5 and 6 forbid ("not textbook exercises with an answer field"; "an answer-only step … cannot be stored"), and nothing on the card is hands-on. It is a declared placeholder, and it predates this commit. Still, a careful teacher would not accept it as teaching three-digit addition, and the look asks about what the player handles now.

## Findings

**F1 (fail; existing, not from 9c7e8b6).** The placeholder task card is an answer-only typed field that shows its answer, so the game fails the look of decision "Reviews of what a player handles look at it rendered". Every look review of the game tool will fail on this until it changes. The options are the builder's: (a) render placeholder items as a worked example the player steps through, with no typed answer (rule 8: the player commits every step), or replace them with modules from the interfaces stage; or (b) if the placeholder is meant to stay until a P-built DAG exists, the scope of the look for the game tool needs a decision, since the decision has no exemption for declared stubs.

**F2 (pass).** The blame change is correct as described above.
