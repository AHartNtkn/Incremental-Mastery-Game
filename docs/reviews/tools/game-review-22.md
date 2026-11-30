# Tool review 22: game (F1 fix; monuments in the town file)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 18419e85, 67edc3e8, 6cb1ddbb, files at 16d3e9ed or later: `game/src/content/{town,monuments,package,schema}.ts`,
their tests. Rendered with `npx vite`, the stub, and a scratch town file declaring three monuments
(moves `answer.add`; `answer.add`, `answer.sub`, `answer.multf`; `resize.area_perim`), with a save in which
add, multf and area are built.
**Governing:** game review 21 F1; decision 2026-11-30 "A monument opens when the units its puzzle's moves use
are learned"; note 76 §4 items 5–6; note 88 §§4a, 4c; note 90 §3; decision "Reviews of what a player handles
look at it rendered"
**Verdict:** pass

## Review 21 F1 is resolved

`townOf` now counts the authored wonder and monuments in the reach. I reran review 21's probe, keeping the
first k of the stub's plots and its wonder. The nearest stopgap building to the wonder is now 119 px for
k = 0 to 2, 319 px for k = 3 to 5, and 498 px for k = 6. It was 1 px for k = 1 to 4. The closest pair of
buildings is never under 98 px, which is the authored stub's own closest pair. `town.test.ts` covers the case.

## What I saw

![The stub town with add, multf and area built: one monument outline open at the left, its note open below](img/game-ui-review-16-monument.png)

Only the monument whose puzzle uses `add` is drawn. Its building stands. The other two are hidden: one needs
sub, which is not built, and the other needs area_perim. Tapping the monument says "Its puzzle is ready: the
building it needs stands. Buying it with coins isn't in this version yet." No console errors.

## Would I be proud of it?

Yes. The monument appears when what its puzzle uses is learned, and its note says plainly that buying is
not here yet. Nothing about it is typed per monument.

## The monument contract

- **Nothing per monument is typed.** The town file gives a place and the puzzle's move kinds.
  `puzzleUnits` reads each move's owning unit from the catalog. `monumentNeeds` maps each unit to the
  node that introduces it, a base unit to none, and refuses an unknown move or unit. `assemble` runs it
  at load, so a bad monument refuses before the town is drawn.
- **The game's open test** (`monumentOpen`) is "every needed building stands". That is note 88 §4a's
  reading of a learned unit.
- **Tests.** 101 game tests and the typecheck pass.

## Also (not counted)

- **On screen, a monument shows in the session its last building is built.** The reference path opens it
  at the next return. That does not matter while there is no purchase. Once buying lands, the shop should
  use the same opening as the schedule's `opens`.
- **A monument whose puzzle uses only base units** would read "the 0 buildings it needs stand". The stub
  has no base units, so I could not show it.
