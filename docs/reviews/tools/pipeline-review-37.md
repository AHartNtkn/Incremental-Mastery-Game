# Tool review 37: pipeline (unit reuse by trace, note 114 round 9)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** cba4b48e: `procedure/resume.py` (entries that record each kind answer when asked;
variables recorded at the read; start-up environment at interpreter start; each file and each link on
the way to it bracketed by its ctime), `procedure/tests/test_pipeline.py`; probed in a scratch
worktree of cba4b48e, never on main
**Governing:** note 114 §3, §4 R2 (the watch list: `os.stat`, `os.lstat`, `os.scandir` entries); pipeline
review 36 K1; workflow-correction.md W1, W8, W9
**Verdict:** fail (L1: `Path.glob` uses `os.lstat` and `os.scandir` as bound before the watch starts)

The tool's own tests pass: `test_pipeline.py`, 58 of 58.

## Review 36's K1 is closed

Probe: `d/l` is a link to `../x`. The unit records `[(e.name, e.is_file())]`, then replaces `x` with a
folder. On cba4b48e the trace records `d/l` as `file` at the moment the unit asked, and the next `kept`
answers False.

## Finding

**L1 (blocking). The watch replaces `os.lstat` and `os.scandir` on the `os` module. `glob` binds both
functions on a class when it is imported:**

```python
class _StringGlobber(_Globber):
    lstat = staticmethod(os.lstat)
    scandir = staticmethod(os.scandir)
```

`resume.py` imports `pathlib`, which imports `glob`, before the watch starts. So `Path.glob` gets
unwrapped entries and an unwrapped `lstat`:

- The `os.scandir` audit event still records the listing, but only as each entry's name and own kind.
- An entry's followed `is_dir()`, which `glob` asks for every part of a pattern that has more parts
  after it, is not recorded.
- The `lstat` that checks a pattern made only of literal parts is not recorded.

A scan of the unit's modules for the original `os` functions finds exactly these two class attributes
(`glob._StringGlobber` and its alias in `pathlib._local`).

- **Probe 1.** The unit returns `Path("d").glob("*/f.txt")`, where `d/s` is a link to the file `x`,
  and gets `[]`. Then `x` becomes a folder holding `f.txt`. `kept` answers True, while a fresh compute
  gives `['d/s/f.txt']`.
- **Probe 2.** The unit returns `Path("d").glob("lit.txt")` and gets `[]`. Then `d/lit.txt` is
  created. `kept` answers True, while a fresh compute gives `['d/lit.txt']`.

`Path.glob` is ordinary use: grade 4's tools call it. Grade 4's patterns are all one wildcard part
(`"*.json"`), which neither asks a followed kind nor lstats. So no grade 4 record is affected.

**What closes it.** Rebind every reference to the replaced functions that a module imported before the
watch holds. The scan above finds them, and binding `_StringGlobber.lstat` and `.scandir` to the
wrappers covers this interpreter. Alternatively, wrap below the Python layer. Either way, the
residual (§5) should say how a binding taken by value is found.

## Earlier probes

The J1, I1, F1–F3, G2, H1 and `.pth` probes were not all rerun this round, because the verdict
already fails. They are owed on the fix.

## Effect on the grade 4 run

No grade 4 record is wrong because of L1. As before, the fix changes `resume.py`, so traces written
before it recompute once.
