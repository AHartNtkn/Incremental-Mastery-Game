# Tool review 6: reference-path (inputs cover the import closure)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 7abd74ab: `game/pipeline.json` reference-path inputs, `game/tools/stage_inputs.test.ts`, `stub.ts`
no longer importing the schedule
**Governing:** decision 2026-11-30 "The game's path stages declare their tools' whole import closure"; game
review 22 / reference-path review 5 note on the module input
**Verdict:** pass

## Does the closure test cover what both stages load?

- **Static imports: yes.** It bundles `reference_path.ts` with every subject module that `subjects()`
  gives, because the tool imports those by path at run time and esbuild could not follow them. It also
  bundles `coin_schedule.ts`. It compares the metafile's non-`node_modules` inputs with `verify.expand` of
  the stage's declared inputs, which is the same function the pipeline uses. JSON imports, such as the
  stub's `dag.json` and `town.json` in `stub.ts`, are in the metafile too.
- **Files read with `readFileSync`: not by this test.** These are a subject's `dag.json`, `town.json`
  and `reference.json`. They are declared by hand as globs (`/content/*/dag.json`, `content/*/town.json`,
  `content/*/reference.json`). I checked that each tool's `readFileSync` and `existsSync` paths fall
  under those globs. A future runtime read would not be caught.
- The test runs in the game Vitest suite, so the push gate runs it. It passes at main.
- `stub.ts` no longer imports `coin-schedule.json`, so reference-path does not read coin-schedule's
  output.

## Is the interfaces/src over-approximation acceptable?

Yes, by measurement. 63 of the last 200 commits on main touched `interfaces/src`, and 59 of those changed
non-test `.ts`/`.tsx` files. Each of them will mark reference-path stale. A rerun takes 2.6 s
(`npx tsx tools/reference_path.ts`), and the outputs are unchanged unless a catalog changed. A tighter glob
would have to be kept in step with the closure the test computes. The wide glob cannot miss a file, and
the stale marks cost only a short rerun.

## Findings

None. Not counted: `verify.py` will often show reference-path stale after interfaces work. Rerun it then,
as `pipeline.py status game` says.
