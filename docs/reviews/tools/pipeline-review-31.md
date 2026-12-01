# Tool review 31: pipeline (unit reuse by trace, note 114 round 4)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 1414d6f6: `procedure/resume.py` (`-S` and `site.main()` under the watch, `from_import`
by caller and caller's caller, `_format` over the whole helper), `procedure/tests/test_pipeline.py`;
probed in a scratch worktree of 1414d6f6, never on main
**Governing:** note 114 §3 (Theorem 1's base case), §4 R2, §5; pipeline review 30 G1–G2;
workflow-correction.md W1, W8, W9
**Verdict:** fail (H1: a file in the standard library's folder that is not part of Python is kept by
its path alone, `sitecustomize.py` among them)

The tool's own tests pass: `test_pipeline.py`, 47 of 47.

## What round 4 closes

These are rerun as one unit on 1414d6f6:

```
fork   base      kept: True
spawn  base      kept: False   (untraced: fork_exec)
fork   F1        kept: False   (file read at import changed)
fork   F2        kept: False   (method under `try` changed)
fork   worker    kept: False   (pool worker's file changed)
fork   G2        kept: False   (a module's own file read by pkgutil.get_data changed)
fork   pth-env   kept: False   (SETUPTOOLS_USE_DISTUTILS, read by a .pth file, set)
fork   reset     kept: True
```

- **G2 is closed.** A read is the import system's own only when its caller and its caller's caller are
  importlib.
- **G1 is closed except for one case.** Start-up now runs under the watch. A probe unit's trace holds
  the two `.pth` files in `site-packages` by content. It also holds the variables start-up reads:
  `HOME`, `PYTHONUSERBASE`, `SANDBOX_PYTHON_HUGE_PAGES` and `SETUPTOOLS_USE_DISTUTILS`.
- **A changed helper never holds a trace.** `_format` now hashes all of `resume.py`, so a trace
  written by another version of the helper is never held. This also closes the residual review 28
  noted.

## Finding

**H1 (blocking). `sitecustomize.py` is still traced by path only.**

Review 30's G1 named this case: "It sits in the stdlib folder, so `stdlib()` counts it as covered by
`sys.version`, which it is not." It still holds.

- `stdlib("/usr/local/lib/python3.13/sitecustomize.py")` is True. So its code events go to
  `ran_std`, and its import system read is skipped. The trace keeps only the import's resolution
  (`sitecustomize` → that path), which a new content at the same path still satisfies.
- **Probe.** A module `zz_review_probe.py` was placed in the same folder, holding `V = 1`, and the unit
  imported it and returned `V`. Then the file was changed to `V = 2`, and `kept` answered True. The
  probe file was removed afterwards.

The sandbox image adds this file ("Added by the sandbox image's build; not part of
python-build-standalone's Python"). Every session starts from a freshly built container, and the
traces stay in the repository. So an image whose `sitecustomize.py` changes while `sys.version`
stays the same keeps units it should recompute. That is ordinary use (W1). The version stands for
the files Python ships, not for every file in the folder.

One fix is to hash by content every module file the trace records as an import resolution,
standard library included, or at least every one that Python does not ship.

## Effect on the grade 4 run

The grade 4 certify run starts from 1414d6f6. `_format` now hashes the whole helper, so any fix to
`resume.py`, H1's included, invalidates every trace that run writes, and the next run recomputes all
of them (about five hours).

H1 does not make a certificate that run writes wrong. The image's `sitecustomize.py` is the same
during the run. It only installs a `zlib` finder and a heap setting, and grade 4's tools do not
import `zlib` (grep). The cost is one more full run after the fix.

## Not yet done: `verify.py --full`

This is owed after the grade 4 certify and rank chain lands. A clean rebuild then checks every
record the run wrote, and it does not depend on H1.
