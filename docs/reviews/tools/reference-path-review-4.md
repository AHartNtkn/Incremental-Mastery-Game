# Tool review 4: reference-path (per subject)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** c1d50966, files at 89003a7d: `game/tools/reference_path.ts`, `game/tools/subjects.ts`,
`reference_path.test.ts`, `game/pipeline.json` reference-path
**Governing:** decision 2026-11-30 "The town is a content file per subject, and the coin stages run for every
subject with a DAG"; note 90 Rule R
**Verdict:** pass

- **Rule R is unchanged.** The diff touches only the entry point: it loops over `subjects()` and writes
  `game/content/<subject>/reference.json` instead of stdout. A refusal still exits 1 and names the subject.
- **`subjects()`** lists every `content/<s>/dag.json` except a folder named stub, sorted, then the stub's
  `game/content/stub/dag.json`. It names no real subject.
- **New subjects.** With a probe `content/probe/dag.json`, `pipeline.py status game` marked the stage stale.
  `pipeline.py run game reference-path` wrote `game/content/probe/reference.json`, and the stub's file was
  unchanged. After coin-schedule both stages were current, and `verify.py` reported 0 errors.
- **Tests.** `reference_path.test.ts` passes (6).
