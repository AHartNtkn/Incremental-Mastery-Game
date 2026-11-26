# Tool review 5: game-ui (same change as game review 6)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** b984559, which removes save compatibility under CLAUDE.md rule 15 and decision 2026-11-26 "No backwards compatibility for mechanic changes until the game is roughly final"
**Verdict:** pass (game and game-ui)

## Against the decision

Everything the decision lists is gone. A search of game/src finds no `migrate`, no `version` field or check, and no migration test:
- `migrate()` and its calls on load and on Import;
- `GameState.version` and its load check;
- the migration test;
- the README sentence.

The subject check in `load()` stays. It is the content key, not a version check (rule-15 review 1).

Fields that were optional only because older saves lacked them are now required, with their fallbacks removed: `Purse.ripe` (which `newGame` sets to 0), `DayPlan.reviewTrees` and `DayPlan.lessons`. The remaining `g.day?.… ?? []` guards are for "no day has started yet", which is a real state of a new town, not an old save shape.

Note 49's general-continuation leaf rule is unchanged.

29 of 29 tests pass, `tsc` is clean, and `verify.py` reports 0 errors.

## Nits

- `game/src/ui/App.tsx:213` still reads `g.day?.reviewTrees?.[card.id]`. The second `?.` guards a field that is now required, so it is a leftover of the old optional shape. Drop it the next time the file changes.
- `normalize` in game/src/content/schema.ts accepts two spellings of two content-package fields (`newUnit`/`new_unit`, `minutes`/`est_minutes`). That is the content format, not the save, so rule 15 does not cover it. It is the same kind of legacy alias, though, and could go once the DAG stage writes a single spelling.
