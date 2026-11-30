# Tool review 15: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** c1d50966, files at 89003a7d: `game/src/ui/{Town,App,CoinShop}.tsx`. Rendered with `npx vite`,
stub content, and a save in which all seven buildings are built with the workshop and two flourishes.
**Governing:** decision 2026-11-30 "The town is a content file per subject, and the coin stages run for every
subject with a DAG"; decision 2026-11-23 "Fixed, authored town layout"; decision "Reviews of what a player
handles look at it rendered"
**Verdict:** pass

## What I saw

![The stub town: the hall in the centre, seven houses around it, each with its workshop and two flourishes, the wonder at the bottom](img/game-ui-review-15-town.png)

- The hall, seven houses, their shapes and hues, the flourishes and the wonder appear where the town file
  puts them. The layout matches the one before the change (game review 21).
- Each house's flourishes sit at the file's flourish spots.
- There are no console errors.

## Would I be proud of it?

Yes. The town looks as it did, and now an author can move it. The one house under the stats card was there before this change.

## What changed in the code

`Town.tsx` takes a `town` prop and draws `hall`, `plots`, `wonder` and `flourishSpots` from it. The spiral,
the topic hash and `FLOURISH_AT` are gone. `App.tsx` builds the town with `townOf(nodes, pkg.town)` and takes
the flourishes from it, not from the DAG. `CoinShop.tsx` changes only a comment.

## Findings

None for the UI. The overlap of a stopgap building with an authored wonder comes from `townOf` and is game
review 21's F1.
