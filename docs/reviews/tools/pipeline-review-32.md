# Tool review 32: pipeline (unit reuse by trace, note 114 round 5)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** bb777c67: `procedure/resume.py` (every out-of-repository code file and the interpreter by
content, `module_read`, `finder_listing`, the `_find_spec` wrapper, the settled-file hash cache),
`procedure/tests/test_pipeline.py`; probed in scratch worktrees of bb777c67, never on main
**Governing:** note 114 §3 (Theorem 1, "the import system's choice of file is a read in T"), §4 R2,
§5; pipeline review 31 H1; workflow-correction.md W1, W8, W9
**Verdict:** fail (I1: a resolution made through `importlib.util.find_spec` is not recorded)

The tool's own tests pass: `test_pipeline.py`, 50 of 50.

## Review 31's H1 is closed

Removing the standard-library carve-out closes it. A probe unit's trace holds 81 files by content,
`/usr/local/lib/python3.13/sitecustomize.py` among them, and `startup.binary` hashes
`/usr/local/bin/python3.13` and `libpython3.13.so.1.0`.

## Probes, rerun on bb777c67

All of these are one unit, which also reads a module's source through `get_source` and imports a
module placed in the standard library's folder:

```
fork   base      kept: True    0.12 s
spawn  base      kept: False   (untraced: fork_exec)
fork   F1        kept: False   (file read at import changed)
fork   F2        kept: False   (method under `try` changed)
fork   worker    kept: False   (pool worker's file changed)
fork   G2        kept: False   (a module's own file read by get_data and get_source changed)
fork   H1        kept: False   (a module in the standard library's folder changed, V = 1 -> V = 2)
fork   pth-env   kept: False   (SETUPTOOLS_USE_DISTUTILS set)
fork   reset     kept: True
```

**One grade 4 family, end to end.** `forms_compare` run through `resume.compute` in pipeline mode
equals `certify()` run directly in one process, and is then kept in 0.28 s.

## Finding

Theory review 10 (reader B, round 5) reported this as I1. I reproduced it independently.

**I1 (blocking). `importlib.util.find_spec` resolves without passing the wrapper.**

`importlib/util.py` binds `_find_spec` when it is imported (`from ._bootstrap import _find_spec`).
`_unit_main` imports `importlib.util` before the watch starts. So `find_spec` calls the unwrapped
function, and no `i` event is written. The listing of the folder that would show the new file is
also not recorded, in either of two ways:

- `finder_listing` excludes the cache fill, because the fill was made inside a wrapped resolution
  (an earlier `import`).
- The cache is already filled, so no listing happens at all.

**Probe.** `sys.path` starts with `a/` then `b/`. The unit runs `import helper` (found in `b/`), then
returns the folder of `importlib.util.find_spec("optmod").origin`, which is `b`. Then `a/optmod.py`
is added. `kept` answers True, while a fresh compute gives `a`.

A tool that checks for an optional module, or reads a spec's origin, is ordinary use (W1). Grade 4's
tools call neither `find_spec` nor `import_module` (grep), so no grade 4 record is affected.

**What closes it.** Record resolutions below every binding of the name. One way is to wrap
`PathFinder.find_spec`, which every path-based resolution reaches. The other is to also rebind
`importlib.util._find_spec` when the watch starts. Either way, add the probe as a test.

## Effect on the grade 4 run

`_format` hashes all of `resume.py`. So the fix to I1, like every earlier one, invalidates every
trace written before it, and the next run recomputes every unit once. No grade 4 certificate is wrong
because of I1.

## Not yet done: `verify.py --full`

This is owed after the grade 4 certify and rank chain lands under the helper that passes review. A
clean rebuild then checks every record.
