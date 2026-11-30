# Tool review 16: game-ui (monuments drawn)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 6cb1ddbb: `game/src/ui/{Town,App}.tsx`, `Town.test.tsx`, `game/src/style.css`. Rendered as in game
review 22.
**Governing:** decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned";
decision 2026-11-23 "Fixed, authored town layout"; decision "Reviews of what a player handles look at it rendered"
**Verdict:** pass

## What I saw

![The stub town with one open monument drawn as a dashed obelisk at its town-file place, and its note](img/game-ui-review-16-monument.png)

- The open monument stands at its town-file place, (-150, -40). It is drawn as a dashed obelisk on a dirt
  patch, in the wonder's style.
- The frame includes it. The two monuments that are not open are not drawn, which matches the plots.
- A tap opens a note card. It says the puzzle is ready and that buying is not in this version.
- No console errors.

## Would I be proud of it?

Yes. It reads as a place to come back to, and nothing about it misleads. The "0 buildings" wording for a
base-only puzzle is noted in game review 22.

## Findings

None.
