# Tool review 23: game (monuments open on the path's return)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 7abd74ab: `game/src/content/monuments.ts` (`builtDays`, `monumentOpen`), `monuments.test.ts`,
`stub.ts` / `stub-package.ts`. Rendered with `npx vite`, the stub, and a scratch town file with two monuments: one
whose puzzle uses `add`, one whose puzzle uses `multf`. The save has add's lesson passed yesterday and multf's
today.
**Governing:** decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned";
decision 2026-11-30 "The game's path stages declare their tools' whole import closure"; game review 22 note 2
**Verdict:** pass

## What I saw

![The stub town on the day multf was built: add's monument stands, multf's is not drawn](img/game-review-23-day-after.png)

The monument for add, whose building stood yesterday, is drawn. The monument for multf, whose building
stood today, is not. That is the path's rule: open from the first return after the last needed building.
There are no console errors.

## Would I be proud of it?

Yes. The screen and the coin schedule now agree on the day a monument opens, so prices set at the
opening will match what the player sees.

## The screen opens each monument on the path's return

- **The day a building stood.** A site becomes `built` in `finishLesson` on a passed lesson. The same call
  appends a `lesson` event with `ok`. `builtDays` takes the first such event per node. It maps the event to
  its lattice day by `latticeDay(t·DAY_MS)`, the function `nowLattice` uses. The event log is not capped.
- **The rule matches the path.** `monumentOpen` requires every needed node's day to be before today, so
  the monument is open from the day after. That is `openingOn`'s 1 + build return, since a return is a
  lattice day on the reference run. The new test checks `monumentOpen` against `openingOn` return by
  return.
- **Tests.** 104 game tests pass.
