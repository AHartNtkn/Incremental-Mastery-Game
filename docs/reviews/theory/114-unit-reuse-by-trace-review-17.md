# Theory review 17 of note 114: keeping a unit's result while what it used is unchanged (round 9, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 17: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 18). I did not look for it before recording
  this. Pipeline review 36, which round 9 answers, was read for K1.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `cba4b48e` (the
  round 9 commit, whole note, with the diff from `e9859291`) and its index row, and
  `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** pipeline review 36 K1 (= review 16 K1); every item `trace` writes, matched
  against §3's table "When each item is recorded"; CLAUDE.md rules 2 and 12.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-17-check.py`](114-unit-reuse-by-trace-review-17-check.py) (same
  directory). It reruns my probes from reviews 1 to 15 against `cba4b48e` and adds one.
  `test_pipeline.py`: 58 pass.

## Question

Is K1 closed? Is §3's timing table complete: is every item of the trace taken at the read, bracketed
back to the unit's start by a ctime, or truly fixed by the request?

## Verdict

**Not accepted.** One finding.

- **K1 is closed.**
  - `os.scandir` now yields entries that record each kind answer when the unit asks it: own kinds as
    an `lstat` of the entry's path, followed kinds as a `stat`.
  - The listing itself now holds only names and own kinds, which the folder's ctime brackets.
  - My three listing probes from review 15 still recompute after their changes and keep when nothing
    changed.
- **The table, item by item.**
  - *Taken at the read:* `stats`, `lstats` and `links` (first value kept, a different later value makes
    the unit untraced), the finder candidates, `env` (now the value at the first read), `paths`, and
    `startup`, now taken before the watch starts. All hold.
  - *Taken after the run and bracketed by a ctime:* `files` (each one, those folded into `read_dirs`
    included), `code` (the code files), `read_dirs`, `dirs` (the folder), the parents of missing files,
    and the links on the way to each. All hold.
  - *Recomputed after the run:* `imports`. It only adds a condition, as §3 says: the candidates taken
    at the search already decide.
  - *Fixed by the request:* `unit`, the working directory and `python`. All hold.
- **B1** is blocking: the helper's code (`format`) is listed as fixed by the request, but it is hashed
  from `resume.py` as the file stands when the trace is written, and no ctime brackets it.

## Blocking finding

**B1. `format` is taken after the run, unbracketed.**

- **What the note says.** §3's table: "*fixed by the request*: the unit's module, function, arguments
  and working directory, the Python version and the helper's code." "No item may describe the state
  after the unit read it." §5: "a trace written by another version of it is never held."
- **What the implementation does.** The unit's interpreter loads `resume.py` once at start, and that
  code is what watches the run. But `trace` writes `"format": _format()`, and `_format()` reads and
  parses `resume.py` from disk at that moment, after the run. `resume.py` is skipped by the code
  events, and it is in neither `files` nor the ctime loop. So an edit to the helper during the run is
  recorded as if the edited helper had written the trace. The unit is not made untraced unless the
  stage happens to declare `resume.py` as an input. Grade 4's certify and rank stages do, so note 93
  R1's check catches it there, but R2 does not require it.
- **Probe** (`test_new_helper_changed_during_the_run`, fails at `cba4b48e`). The toy stage does not
  declare `resume.py`. The unit appends `PROBE = 1` to the scratch repository's `resume.py`, standing in
  for another thread's edit. The trace is written, and its `format` equals the edited helper's
  `_format()`. The edited helper would therefore hold a trace the old one wrote.
- **What would fix it.** Hash the helper when its interpreter starts, from the source it actually
  loaded, as `startup` now is. Or bracket `resume.py` by its ctime like the code files. Then the table
  is true as stated.

## Earlier rounds' findings

| Finding | Status at `cba4b48e` |
|---|---|
| Pipeline review 36 K1 = review 16 K1 (a listed link's target kind postdating the read) | Closed (entries record kind answers at the ask; the listing holds names and own kinds). |
| Reviews 1 to 15 (my probes) | Still closed. |

## Live instances

None. No trace is stored yet, and grade 4's stages declare `resume.py`.
