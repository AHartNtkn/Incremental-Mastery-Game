# Tool review 5: reference-path (monuments)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 67edc3e8 and 1afbb74b: `game/tools/reference_path.ts` (`openingOn`, monuments on the envelope),
`game/tools/subjects.ts` (`module`), `reference_path.test.ts`, `game/pipeline.json` reference-path inputs
**Governing:** decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned"; note 90
§3; note 88 §4c; `game/src/core/coin-schedule.ts`'s reading of Rule M
**Verdict:** pass

- **The opening matches coin-schedule.ts.** `openingOn` gives 1 + the latest return at which a needed node is
  built on that start, or 0 when none is needed. `coinSchedule` treats a monument as open at return j when
  `opens <= j`. So the monument is open from the first return after its last unit is learned, which is
  coin-schedule.ts's "first return after its puzzle's units are learned". The envelope takes the latest
  opening over the starts (note 90 §3).
- **Measured.** I declared three probe monuments on the stub and ran the tool:
  - The opens came out as m1 1, m2 6, m3 8. I recomputed them from `starts[].order`/`at`: m1 opens at
    return 1 on every start; m2 at 4, 5 or 6 by start, maximum 6; m3 at 8.
  - Each puzzle is listed under its monument.
  - `coin_schedule.ts` then refuses m3: "the reference would buy monument m3 after completion". This
    matches the decision's measurement.
- **Nothing is typed per monument.** The needs come from `monumentNeeds` on the subject's `CATALOG`. A
  town with monuments and no item module refuses, and so does a DAG that declares puzzles.
- **The timeout fix** (1afbb74b) gives the monument test 60 s. Alone, it took 6.08 s here.

## Also (not counted)

- **The stage's module input is `/interfaces/src/*/index.ts` only.** A subject's catalog is built from the
  files `index.ts` imports. A change to a move's unit in one of those files would not mark the stage stale.
  No `interfaces/src/<subject>/index.ts` exists yet, so this is latent.
- **Stale at main.** `verify.py` reports `game/reference-path: stale (4 input(s) changed, e.g.
  game/src/content/package.ts, stub.ts …)`. 6cb1ddbb changed inputs of the stage without rerunning it.
