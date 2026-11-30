# Tool review 21: game (the town file and per-subject packages)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** c1d50966, files at 89003a7d: `game/src/content/{town,package,load,schema,stub}.ts`,
`town.test.ts`, `game/content/stub/{dag,town}.json`. The game was rendered by `npx vite` with the stub and
a save in which all seven buildings are built at level 3, once with the committed town file and once with a
town file that authors the hall, the wonder and two of the seven plots.
**Governing:** decision 2026-11-30 "The town is a content file per subject, and the coin stages run for every
subject with a DAG"; decisions 2026-11-23 "Fixed, authored town layout", 2026-11-24 "Prototype scope",
2026-11-26 "No backwards compatibility"; game/README.md choice 1; decision "Reviews of what a player handles
look at it rendered"
**Verdict:** fail

## What holds

- **Every position, look and flourish spot comes from `townOf`.** `Town.tsx` no longer has a spiral, a hash
  or a spot table. It draws the hall, the plots, the wonder, each house's shape and hue, and the flourish
  spots from the `Town` it is given. `townOf` takes them from the file, and the README choice 1 stopgap
  only fills what the file leaves out. The one fallback left in the UI is `lookOf`'s "✿" for a flourish index
  past the file's list. The schedule's ℓ_max is that list's length, so the fallback is not reached.
- **The stub looks as it did.** I recomputed the old layout from c1d50966^'s formulas. All 7 plots are
  within 0.48 px of the town file's (rounding), the looks are identical, the wonder is at (83.5, 191.6)
  against the file's (83, 192), and the 12 flourishes equal the old DAG file's.
- **A new subject plays with no code change.** In a scratch clone I added `content/probe/dag.json` (the
  stub's DAG with subject "probe"). `loadContent` with `?content=probe` finds it, takes the coin schedule the
  stage wrote, and notes "No town is authored for probe … every building is on the stopgap spiral".
- **Refusals.** `townOf` refuses another schema and a plot for a node the DAG lacks. `assemble` takes a town
  or schedule only when its `subject` is the DAG's.
- **Tests.** 90 game tests, the typecheck and 6 tools tests pass at 89003a7d.

## What I saw

![The stub town with two plots authored: the wonder's dashed outline drawn over a built house at the bottom](img/game-review-21-wonder.png)

With the committed town file the town looks as it did (game-ui review 15). With a partly authored file, the bottom house stands inside the wonder's outline. Its workshop, flourishes and research countdown show through the wonder, and the "7 of 7" label overlaps its countdown. A player would tap that house and open the wonder instead.

## Would I be proud of it?

No. A partly authored town is the case the decision promises will play, and in it a building can sit under the wonder and be hard to reach. The fully authored stub is fine.

## F1. A stopgap building can stand under an authored wonder

The stopgap spiral starts outside every authored plot, but not outside the authored hall or wonder. Over the
stub, keeping the file's first k plots and its wonder:

| plots authored | buildings on the stopgap | nearest stopgap building to the wonder |
|---|---|---|
| 0 | 7 | 91 px |
| 1 to 4 | 6 to 3 | **1 px** |
| 5, 6 | 2, 1 | 316, 260 px |

Rendered with two plots authored and all buildings built, a house stands inside the wonder's outline (see What I saw).

The wonder is drawn after the plots, so it takes the taps there. `document.elementFromPoint` just above
that plot's centre returns the wonder, for that plot alone. A bubble is the only way into a task (Town.tsx
header), so a building in that spot can lose its way in. This is the partly authored town the decision
promises will play ("a DAG drops in and plays before its town is authored"). Before c1d50966 the wonder was
always past the last building.

**To pass:** place the stopgap outside the authored wonder (and hall) as well as the authored plots, for
example by counting them in `reach`, and add the case to `town.test.ts`.

## Also (not counted)

- With the committed file, one house is drawn under the top-left stats card. The stopgap layout put it
  there before this change too, and the file now lets an author move it.
