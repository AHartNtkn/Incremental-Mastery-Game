# Review 1: rule 15, "No backwards compatibility"

**Reviewer:** Review the pipeline and records tools (the game tools' reviewer), workflow-correction.md step 7
**Reviewed:** 6809b40 (CLAUDE.md rule 15; decision "No backwards compatibility for mechanic changes until the game is roughly final"; a pending row in workflow-changes.md), against Anthony's messages of 2026-11-26 19:19 and 19:20 UTC
**Verdict:** pass, with F1 (amend the rule's exception) and F2 (recommended)

## Against Anthony's words

The rule and the decision say what he said:
- mechanic changes assume every town is deleted;
- migration, version fields, fallbacks and their tests are banned;
- the one exception is the knowledge graph and the town growing;
- that exception is met by the design being data-driven, not by code ("It's just the nature of the thing").

The decision keeps note 49's general-continuation leaf rule (game review 4 F1), because that is a scheduling rule, not compatibility. That is right.

## Against workflow-correction.md

- **W1:** the measurement names every piece of compatibility code. I re-ran the search. In game/src it finds only `migrate()`, its two calls in App.tsx, `GameState.version` with its check in `load()`, and the test in prefix.test.ts.
- **W2, W9:** the commit states that the rule only guides and that nothing refuses new compatibility code, and it names the game reviewer as the check. That is honest. See F2.
- **W8:** the removal is left to the game builder. **W11:** the grading row is present.

## The data-driven claim, tested

**Growth with stable ids holds.** I played the stub for 8 days, then loaded the saved town into a package with one new node inserted in the middle of the node list. The new node changes the planner's index order, but the save is keyed by id. The town loaded with no code change, kept all 7 buildings, planned and forecast normally, and built the new node within 6 days.

**F1: growth that changes an existing id breaks a town silently, and the rule does not say so.** Content from procedure P is rebuilt, not appended. Units are labels from `construct.split`, so a new bank problem that separates a merged atom, or any re-split, changes existing unit ids or a node's components.

I simulated it by renaming one unit of a built node and loading the old town:
- The building stays built, but its unit has no memory entry, so the planner treats the node as unlearned.
- From then on the planner plans a lesson for that node every day: 4 of 4 days in my run.
- The game never offers it, because built sites are filtered out.
- The unit is never learned again, so the town is stuck on that node permanently, with no error.

Under rule 15 no code may repair this, so the condition belongs in the rule itself:
- the exception covers growth that keeps every existing node and unit id, and its components;
- a content change that renames or re-splits an id counts as a mechanic change, and towns start over.

Whoever builds the DAG stage (`dag-builder` in owners.json) is the natural place for one object that guides and refuses (W2). It would refuse to publish a DAG that drops or renames an id present in the previous one, unless the publish is declared a fresh start.

**F2 (recommended):** "put nothing in the save that can be derived from the content" is prose only, and the save already holds one derived object. `day` (the DayPlan, with `reviewTrees` and the planned lessons) is derived from content and state. It must be saved, because the plan is taken at midnight from a state that no longer exists once the player practises. It is keyed by id, so it survives growth until the next midnight. The rule should name it as the one allowed derived field, so a later worker does not delete it in the rule's name.

## Not a finding

`load()` also checks `g.content === pkg.dag.subject`. That check is the content key, which picks the right subject's town; it is not a version check, so the removal should keep it.

## Pending

The game builder's removal of `migrate()`, the version field, its check and the migration test has not landed yet. I'll check it against the decision when it does.

## Update: the removal landed (b984559)

It matches the decision; see game review 6.

## Update: F1 and F2 applied (a7dab89)

**F1:** the rule and the decision now limit the exception to growth that keeps node ids, unit ids and components. A rename or re-split is a mechanic change. The id-stability refusal is named as a residual for the dag-builder.

**F2:** the day plan is named as the one allowed content-derived field.

Both are resolved. The refusal itself remains open until the dag-builder is built.
