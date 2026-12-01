# Theory review 9 of note 114: keeping a unit's result while what it used is unchanged (round 5, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 9: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 10). It landed on main while I worked; I did
  not open it.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `bb777c67` (the
  round 5 commit, whole note, with the diff from `1414d6f6`) and its index row, and
  `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** review 7 (mine) and §10's table; the interpreter these units run on
  (`/usr/local/lib/python3.13`, its `importlib`); CLAUDE.md rules 2 and 12;
  `docs/workflow-correction.md` W9.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-9-check.py`](114-unit-reuse-by-trace-review-9-check.py) (same
  directory). It reruns my probes from reviews 1, 3, 5 and 7 against `bb777c67` and adds one.
  `test_pipeline.py`: 50 pass.

## Question

Does round 5 close round 4's findings? Round 5 says every resolution is now recorded "by an import
statement, `importlib.import_module` or `importlib.util.find_spec`, since all of them pass through
importlib's `_find_spec`". Is that true of the wrapper that records it?

## Verdict

**Not accepted.** One blocking finding.

- **Round 4 is closed.**
  - Review 7 B1: `sitecustomize.py` is now in `files` by content. Every module the process holds is
    swept from `sys.modules`, the standard library included. My probe `test_r4_b1` passes.
  - Review 7 E1: §9 is corrected.
  - My earlier probes (reviews 1, 3, 5) still pass.
- **B1** is blocking: `importlib.util.find_spec` does not pass through the wrapper. `importlib.util`
  holds its own reference to the original `_find_spec`, so those resolutions go unrecorded. The new
  probe keeps a stale record.

## Blocking finding

**B1. `importlib.util.find_spec` calls the original `_find_spec`, not the wrapper.**

- **What the note says.** §3, *imports*: "Every resolution is recorded, by an import statement,
  `importlib.import_module` or `importlib.util.find_spec`, since all of them pass through importlib's
  `_find_spec`." §4: "a wrapper of importlib's `_find_spec` reports every resolution with its search
  path".
- **What the implementation does.** `Watch.start` replaces the attribute `_frozen_importlib._find_spec`.
  The import statement and `import_module` look `_find_spec` up as a global of `_bootstrap` at each
  call, so they reach the wrapper. But `importlib/util.py` line 6 is
  `from ._bootstrap import _find_spec`, which binds the original function into `importlib.util`'s
  namespace. `_unit_main` imports `importlib.util` before `w.start()`, so `util.find_spec` (line 55 and
  line 100) always calls the original, which the wrapper never sees.
- **What else could catch it.** The finder's directory listings are dropped only when made inside a
  resolution the wrapper records (`finder_listing`). But a `FileFinder` fills its cache once per
  directory and process. A directory already filled by an earlier, recorded import is not listed again
  by `util.find_spec`, so neither its listing nor the resolution reaches the trace.
- **Probe** (`test_new_find_spec_through_importlib_util`, fails at `bb777c67`). `sys.path` starts with
  `first/`, which is empty, then `tools/`. The unit imports `lib`, which fills `first/`'s cache inside a
  recorded resolution. It then returns the directory of `importlib.util.find_spec('other').origin`,
  which is `tools`. After `first/other.py` is created, the unit is kept with `tools`, while a fresh run
  gives `first`.
- **What would fix it.** Rebind `importlib.util._find_spec` to the wrapper too, along with any other
  module that imported the name before the watch: search `sys.modules` for references to the original
  function. Or wrap at a point every route reaches, such as each finder on `sys.meta_path`. A test with
  `util.find_spec` should go with the existing `import_module` one.
- **Scope.** No grade 4 tool calls `find_spec` (`teacher.py` and `record.py` use
  `spec_from_file_location`, a path the trace reads as code). No trace is stored yet
  (`content/grade4/procedure/traces/` is absent on main at `23005395`).

## Earlier rounds' findings

| Finding | Status at `bb777c67` |
|---|---|
| Review 7 B1 (`sitecustomize` by path only) | Closed (probe `test_r4_b1` passes; `sys.modules` swept by content). |
| Review 7 E1 (§9) | Closed. |
| Reviews 1, 3 and 5 (my probes) | Still closed. |

## Live instances

None.
