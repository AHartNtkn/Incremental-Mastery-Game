# Tool review 35: pipeline (unit reuse by trace, note 114 round 8)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** e9859291: `procedure/resume.py` (`entry`: each listed entry as its name, own kind and
followed kind), `procedure/tests/test_pipeline.py`; probed in a scratch worktree of e9859291, never
on main
**Governing:** note 114 §3, §4 R2, §5; pipeline review 34 J1; workflow-correction.md W1, W8, W9
**Verdict:** pass (soundness); `verify.py --full` owed after the grade 4 chain lands

The tool's own tests pass: `test_pipeline.py`, 54 of 54.

## Review 34's J1 is closed

A listing now holds each entry as `(name, own kind, followed kind)`. That covers every answer a
`DirEntry` gives without a stat the watch sees: `is_symlink`, `is_dir` and `is_file`, each followed and
not followed. (A followed-kind stat goes through the same `stat()` the listing records, and its other
fields are note 114 §5's stat-as-data residual.)

```
entry   base               kept: True
entry   dir -> link        kept: False   (was kept, review 34 probe 2)
isfile  base               kept: True
isfile  file -> dangling   kept: False   (was kept, review 34 probe 1)
```

## Earlier probes, rerun on e9859291

```
util     base / shadowed by a/optmod.py   kept: True / False   (review 32 I1)
fork     base      kept: True
spawn    base      kept: False   (untraced: fork_exec)
fork     F1        kept: False   (file read at import changed)
fork     F2        kept: False   (method under `try` changed)
fork     worker    kept: False   (pool worker's file changed)
fork     G2        kept: False   (a module's own file read by get_data and get_source changed)
fork     H1        kept: False   (a module in the standard library's folder changed)
fork     pth-env   kept: False   (SETUPTOOLS_USE_DISTUTILS set)
fork     reset     kept: True
```

**Grade 4, end to end.** `forms_compare` was run through `resume.compute` in pipeline mode. Its
record equals `certify()` run directly in one process. It is then kept in 0.34 s, and a comment
appended to `tools/catalog.py` still keeps it.

## Residuals (W9)

These are note 114 §5's, as stated:

- nondeterminism;
- I/O by C code without an audit event;
- stat fields other than kind used as data;
- the system libraries the interpreter links (H4);
- introspection by a route the token scan does not see.

`verify.py --full` shows any of these, because it compares records.

## Owed: `verify.py --full`

The grade 4 certify and rank chain is running. Its thread tells this one when the chain lands, and the
clean rebuild is run then, against the records the chain wrote.
