# Theory review 10 of note 114: keeping a unit's result while what it used is unchanged (round 5, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 10: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 9). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `bb777c67` (the
  latest commit touching it), with what that commit changed in `procedure/resume.py`.
- **Checked against:** my review 8 (round 4), the §10 closure table, and note 114 §3 and §4 as they
  stand.
- **Method.**
  - [`114-unit-reuse-by-trace-review-10-check.py`](114-unit-reuse-by-trace-review-10-check.py) is
    review 8's probe script with one probe added. The tool now puts an empty directory `first/`
    ahead of its own on `sys.path`. It writes nothing in the repo. Python 3.13.18.
  - I also ran one unit through `resume.compute` on this interpreter and read its trace.

## Question

Are round 4's findings closed? Does the `_find_spec` wrapper record every name resolution a unit
makes, as §3 states?

## Verdict

**Fail.** One blocking finding. Both of round 4's findings are closed, and every earlier probe is
sound.

```
control, B1 .. B4b, R2-1 .. R3-2, R4-1                            all sound
R5-1: a module newly shadows one importlib.util.find_spec resolved  KEPT -> KEPT  STALE (kept 't', fresh 'first')
```

## Round 4 findings

| Finding (review 8) | Status at `bb777c67` |
|---|---|
| H1 a loader's `get_source` | Closed. A read is the import machinery's only for `exec_module` → `get_code` → `get_data` of that `get_code`'s own source or bytecode. Probe R4-1 recomputes. |
| H2 `sitecustomize.py` in the library directory | Closed. The standard-library carve-out is gone. A unit's trace here has 60 files by content, `/usr/local/lib/python3.13/sitecustomize.py` among them, and `startup.binary` hashes `/usr/local/bin/python3.13` and `libpython3.13.so.1.0`. |

## Blocking finding

**I1. §3 (line 167) says resolutions are recorded for "`importlib.import_module` or
`importlib.util.find_spec`, since all of them pass through importlib's `_find_spec`". The wrapper
replaces `_frozen_importlib._find_spec`. But `importlib/util.py` binds the name at import, with
`from ._bootstrap import _find_spec` (line 6), and calls that binding at lines 55 and 100.
`_unit_main` imports `importlib.util` before the watch starts. So `importlib.util.find_spec`
calls the original function, and its resolution is never recorded.**

- **Probe R5-1.** The unit returns the directory of `importlib.util.find_spec("mod").origin`, which
  is `t` while only `t/mod.py` exists. Adding `first/mod.py`, earlier on the path, keeps the unit
  with `t`, while a fresh run gives `first`.
- **Why no listing catches it.** `finder_listing` keeps a `FileFinder` cache fill as a listing
  only when it does not come from the wrapped `_find_spec`. But the cache for `first/` was filled
  earlier in the same process, when `import lib` searched it, and that fill was excluded. When
  `find_spec("mod")` runs, the directory's mtime is unchanged, so no listing happens, and nothing
  of the resolution reaches the trace.
- **What it breaks.** Theorem 1's step "The import system's choice of file is a read in T". A
  unit that checks for an optional module, or reads a spec's origin, through
  `importlib.util.find_spec` is kept stale when a module comes to shadow it. The other caller of
  the same binding, `_find_spec_from_path` (line 55), has the same gap.
- **What closes it.** Record resolutions below every binding of the name: wrap `PathFinder.find_spec`,
  or the meta-path finders. Or also replace `importlib.util._find_spec` when the watch starts.
  Then add the probe as a test, and correct §3's sentence to name the recorded entry points.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run. The in-process hash
cache (`SETTLED_NS`) was read but not probed. Its argument (a write moves the ctime, and a write in
the clock tick of the hash is not cached) holds for the stat fields it keys on.
