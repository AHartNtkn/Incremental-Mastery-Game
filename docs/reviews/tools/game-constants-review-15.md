# Tool review 15: game-constants (coin-schedule per subject)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** c1d50966, files at 89003a7d: `game/tools/coin_schedule.ts`, `game/pipeline.json` coin-schedule
**Governing:** decision 2026-11-30 "The town is a content file per subject, and the coin stages run for every
subject with a DAG"; note 85 Rules S and B; note 88 §4b
**Verdict:** pass

- **The stub schedule is unchanged.** `git diff -M` from `game/src/content/coin-schedule.generated.json`
  to `game/content/stub/coin-schedule.json` changes only `about`, from "the DAG file's flourishes" to "the
  town file's". `pipeline.py run game coin-schedule` in a clean clone rewrites it byte for byte.
- **ℓ_max is the town file's `flourishes` length**, and a subject with no town file gets `levels`
  undefined, so `coinSchedule` offers only the openings. The decision states this.
- **New subjects.** With a probe `content/probe/dag.json`, the stage wrote
  `game/content/probe/coin-schedule.json` with `subject: "probe"`, which `assemble` accepts.
- **Inputs.** `/content/*/dag.json`, `content/*/reference.json` and `content/*/town.json` are declared, so
  `pipeline.py status game` marked the stage stale when the probe DAG appeared.

Not counted: the first run for a new subject ends with "inputs changed during the run, so it is stale:
['game/content/probe/']". The run writes into the directory it watches. A second run records it current with
0 changes.
