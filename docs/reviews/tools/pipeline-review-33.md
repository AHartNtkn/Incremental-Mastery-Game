# Tool review 33: pipeline (unit reuse by trace, note 114 round 6)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** f0a4a560: `procedure/resume.py` (module searches recorded at the file system:
`FileFinder.find_spec` candidates, `_path_stat`, `PathFinder.find_spec`, finder caches cleared at
watch start), `procedure/tests/test_pipeline.py`; probed in a scratch worktree of f0a4a560, never on
main
**Governing:** note 114 §3 (Theorem 1, "the import system's choice of file is a read in T"), §4 R2,
§5; pipeline reviews 28–32; workflow-correction.md W1, W8, W9
**Verdict:** pass (soundness); `verify.py --full` owed after the grade 4 chain lands

The tool's own tests pass: `test_pipeline.py`, 52 of 52.

## Review 32's I1 is closed, by every route to a module

Each probe puts `a/` before `b/` on `sys.path`, runs `import helper` first (so `a/`'s finder cache is
filled by an ordinary import, the case I1 escaped through), and then resolves `optmod`, found in `b/`.
Then `a/optmod.py` is added, or for the last row the package folder `a/optpkg/`:

```
route                               base    a module now shadows it    put back
importlib.util.find_spec            kept    recomputed                 kept
importlib.import_module             kept    recomputed                 kept
PathFinder.find_spec, called        kept    recomputed                 kept
a FileFinder made by the unit       kept    recomputed                 kept
find_spec of a missing package      kept    recomputed (folder added)  kept
```

The search is now recorded where every route meets the file system:

- `FileFinder.find_spec` answers only from whether each of the name's candidates is in its cache
  (the package folder, and the name with each loader's suffix). Each candidate is recorded with its
  kind.
- Every other stat a finder or loader makes goes through `_path_stat`, which is wrapped. That covers
  the path hooks' folder and zip checks.
- Caches filled before the watch are cleared when it starts, so a listing cannot be hidden.

## Earlier probes, rerun on f0a4a560

```
fork   base      kept: True
spawn  base      kept: False   (untraced: fork_exec)
fork   F1        kept: False   (file read at import changed)
fork   F2        kept: False   (method under `try` changed)
fork   worker    kept: False   (pool worker's file changed)
fork   G2        kept: False   (a module's own file read by get_data and get_source changed)
fork   H1        kept: False   (a module in the standard library's folder changed)
fork   pth-env   kept: False   (SETUPTOOLS_USE_DISTUTILS set)
fork   reset     kept: True
```

**Grade 4, end to end.** `forms_compare` was run through `resume.compute` in pipeline mode. Its
record equals `certify()` run directly in one process. It is then kept in 0.34 s, and a comment
appended to `tools/catalog.py` still keeps it. So reuse does what note 114 is for: a change the unit
did not use recomputes nothing.

## Residuals (W9)

These are note 114 §5's, and they hold as stated:

- nondeterminism;
- I/O made by C code without an audit event;
- system libraries that the interpreter links (H4);
- introspection by a route the token scan does not see.

`verify.py --full` is what catches any of these. It compares records, not traces.

## Owed: `verify.py --full`

Run this after the grade 4 certify and rank chain lands under f0a4a560. It is the check that the
records the run reuses and writes equal a clean rebuild. This thread runs it when the chain lands.
