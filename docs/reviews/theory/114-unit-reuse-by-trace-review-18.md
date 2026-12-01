# Theory review 18 of note 114: keeping a unit's result while what it used is unchanged (round 9, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 18: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 17). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `cba4b48e` (the
  latest commit touching it): §3's new paragraph "When each item is recorded", §14, and what the
  commit changed in `procedure/resume.py` (the `scandir` wrapper, environment values taken at the
  read, the start-up environment taken before the watch, every file bracketed, links on the way
  bracketed).
- **Checked against:** my review 16 (round 8), the §14 closure table, and the trace's fields as
  `trace` and `startup` write them.
- **Method.**
  - [`114-unit-reuse-by-trace-review-16-check.py`](114-unit-reuse-by-trace-review-16-check.py) rerun
    unchanged: all 18 probes, R8-1 included.
  - [`114-unit-reuse-by-trace-review-18-check.py`](114-unit-reuse-by-trace-review-18-check.py)
    measures how long after `compute` launches a unit's interpreter `_unit_main` takes `started`.
    It writes nothing in the repo. Python 3.13.18.
  - `procedure/tests/test_pipeline.py` run: 58 pass.

## Question

Is review 16 K1 closed? Is §3's table "When each item is recorded" complete? That is, is every
item of the trace either taken at the read, or taken after the run and bracketed back to before
the read?

## Verdict

**Fail.** One blocking finding, on the table's completeness. K1 is closed, and every probe is
sound.

- **K1 is closed.** A listing now hashes only names and own kinds, which the folder's ctime
  brackets. Each answer an entry gives about a link's target is recorded when the unit asks it,
  through the `scandir` wrapper (`Entry`), as a stat or an lstat. Probe R8-1 recomputes.
  `os.walk`, `glob` and `pathlib`'s globbing call `os.scandir` through the module attribute, so
  they reach the wrapper.
- **The table against the trace's fields.** Taken at the read:
  - `stats`, `lstats`, `links` and `env` (the value now comes from the read);
  - the finder's candidates;
  - the start-up environment variables, which are fixed when the process starts.

  Taken after the run, with a ctime bracket:
  - `code`, `files` (which includes code outside the repository, extension files and modules
    loaded before the watch), `read_dirs`, the names and own kinds in `dirs`, and the parents of
    missing files;
  - the flags `docs`, `pos` and `full`, which are read from the bracketed sources.

  Fixed by the request: `unit`, `python` and `format`. `imports` is an extra condition. Every field
  is placed except L1's.

## Blocking finding

**L1. The after-the-run brackets go back to `started`, not to the unit's start. `started` is taken
on the first line of `_unit_main`, minus a 50 ms margin. That is after the interpreter has loaded
its binary and `libpython`, after it has imported every module `resume.py` imports at its top, and
after it has compiled `resume.py` itself into a fresh cache. Measured on this interpreter, launch
to `started` takes 187 to 237 ms, so these reads come 137 to 187 ms before the bracket begins. A
write in that window is recorded as the new content, with a ctime the check accepts. The table's
claim "bracketed back to the unit's start by a ctime" does not hold for them.**

- **The items.**
  - The interpreter's files in `startup.binary` are hashed when `startup()` runs, after the
    imports, and they are in no ctime check.
  - The modules that `resume.py`'s top-level imports load, which include `json`, `subprocess`,
    `tempfile`, `threading` and `sysconfig`, and what those import. `trace` adds them to `files` from
    `sys.modules`, and the unit can call them, as `json` is called in grade 4. They are hashed
    after the run, against a ctime threshold that postdates their reads.
- **Not probed end to end.** Making the write in the window would need an edit of the
  installed standard library under a timer. The window is measured, and the code path is read:
  `started = time.time_ns() - 50_000_000` is the first statement of `_unit_main`, and `trace`
  compares each ctime with it.
- **What closes it.** Take the bracket's start in the parent, before `subprocess.run` launches the
  unit, and pass it in the spec. Add the interpreter files to the ctime check. Then every read the
  process makes, from `exec` on, comes after the bracket's start. Also list the interpreter files
  and the modules loaded before the watch in §3's table under the bracket.

## Earlier rounds' findings

All closed: reviews 2, 4, 6, 8, 10, 14 and 16. Every probe in review 16's script is sound.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run.
