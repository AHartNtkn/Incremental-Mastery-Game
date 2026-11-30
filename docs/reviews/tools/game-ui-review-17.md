# Tool review 17: game-ui (monument opening day)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 7abd74ab: `game/src/ui/App.tsx` (passes `builtDays(g.events)` and today's lattice day to
`monumentOpen`), `Town.test.tsx`. Rendered as in game review 23.
**Governing:** decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned"; decision
"Reviews of what a player handles look at it rendered"
**Verdict:** pass

## What I saw

![The stub town: the monument for add, built yesterday, stands; the one for multf, built today, is not yet drawn](img/game-review-23-day-after.png)

The monument whose building stood yesterday is drawn. The one whose building stood today is not, and it
appears on the next day. Each building with an affordable workshop carries its coin marker. There are no
console errors.

## Would I be proud of it?

Yes. A monument now appears on the same day the coin schedule opens it. The change is one line in
`App.tsx`.

## Findings

None.
