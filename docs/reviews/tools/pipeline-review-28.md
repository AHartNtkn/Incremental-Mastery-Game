# Tool review 28: pipeline (unit reuse by trace, note 114)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** a08fc93c: `procedure/resume.py`, `procedure/pipeline.py` (`run`'s fresh bytecode cache),
`procedure/tests/test_pipeline.py`, and the grade 4 callers `tools/certify.py`, `tools/rank.py`,
`tools/record.py`; probed in a scratch worktree of a08fc93c, never on main
**Governing:** note 114 §3 (the trace and Theorem 1) and §4 R1–R2; note 93 R1; workflow-correction.md
W1, W8, W9, W10
**Verdict:** fail (F1–F3: a changed input the unit used is kept)

Soundness was the order of the review: a kept unit must equal what the current tools would compute
(note 114, "The question"). The tool's own tests pass: `test_pipeline.py`, 36 of 36.

## What works

- The design is the one note 114 derives, and most of it holds under probing: a comment, a docstring, a
  main-loop print and another function's body keep a unit; a function body that ran, a module constant,
  a file read inside the unit, a variable read and a shadowing import recompute it.
- Work forked from the unit (`mp.Pool` under the default `fork` context, as grade 4 uses) is watched: a
  file read only in a pool worker, changed afterwards, recomputes the unit (probed).
- The `forkserver` context is refused (it opens a socket), so it is written untraced: sound.
- `run`'s fresh `PYTHONPYCACHEPREFIX` closes the stale-`.pyc` case R1 names.

## Findings

Each is in the domain note 114 quantifies over: §3 takes "a call `f(a)` of a function in a tool
module" and its trace records "each file opened for reading", the AST of every function that ran, and
R2 says a unit that starts a process by spawn is written untraced. A tool edit that adds any of the
three constructs below is the ordinary use this change exists for (W1). None of them occurs in grade 4's
certify or rank units today (checked for each below), so no stored or in-flight result is wrong.

**F1 (blocking). A file read or directory listed while any module is being imported is not recorded.**
`Watch.from_import` walks the whole stack and drops an open or a listing if any frame is the import
system. Every module's top-level code, the tool's own included (`_unit_main` loads it with
`exec_module`), runs under such a frame. So `DATA = (HERE / "d.txt").read_text()` at module level, or a
module imported lazily inside the unit that reads a table when imported, leaves `files` empty.
Probe: a unit returning `DATA`; trace `"files": {}`; `d.txt` changed from `one` to `two`; `kept` →
True, and the stored record still says `one`. Grade 4: importing `certify`, `rank` and `prove` (the
modules the units load, including `rank_family`'s lazy `import prove`) opens no data file, so today's
traces are complete. (`record.py` does read the bank at import, at `CHART_FAMS = _chart_fams()`, but it
runs no units.) Checking only the immediate caller (`sys._getframe(2)`), which is what the import
system's own source reads come from, records `d.txt` and recomputes after the change (probed).

**F2 (blocking). Methods of a class defined under a compound statement are hashed nowhere.**
`code_units` collects spans only through `Module` and `ClassDef` bodies, but strips function bodies in
every `ClassDef` that `ast.walk` reaches. A class under a module-level `if`, `try`, `with` or loop
therefore has its method bodies replaced by `pass` in the skeleton and is in no span, so a code event
in it maps to nothing. Probe: `if True: class K: def f(self): return 1`; the unit calls `K().f()`;
`return 1` changed to `return 2`; `kept` → True. Grade 4 and every other module in the repository have
no class under a compound statement at module level (AST scan), so no trace is affected. Collecting
spans through the same nodes the stripping reaches closes it without changing any existing module's
hash.

**F3 (blocking). A process started by the `spawn` context is not seen.** R2 lists "started a process by
exec or spawn" as untraced. `multiprocessing`'s spawn starts its workers through
`_posixsubprocess.fork_exec`, which raises no audit event, so neither the `x` event nor the workers'
reads reach the log. Probe: the same pool unit under `get_context("spawn")`, the worker's file changed;
`kept` → True (under `fork` → False, under `forkserver` untraced). Grade 4 uses the default context,
`fork` on Python 3.13. Wrapping `_posixsubprocess.fork_exec` (or `multiprocessing.util.spawnv_passfds`)
in `Watch.start` to put an `x` event closes it.

## Notes (not findings)

- None of the three fixes changes the trace of a grade 4 unit: no unit hits F1–F3, and the watcher's
  code is not in `_format()`. The certify run the grade 4 thread starts under a08fc93c is therefore not
  redone by the fix.
- On Python 3.14 the default context on Linux becomes `forkserver`, so every pooled unit would be written
  untraced and reuse would silently stop (sound, but the 5-hour reruns return). The version is in the
  trace, so this shows only when the interpreter changes.
- `_format()` hashes `_dump` and `_write` only; `_unit_main` also shapes the record. Note 114 §5 states
  this as a residual reviewed under W7, which is where it belongs.

## Not yet done: `verify.py --full`

The grade 4 certify and rank chain under a08fc93c has not landed (main at 54db5a0f), and running a clean
rebuild of certify beside it would compete for the same processors, so `verify --full` was not run in
this round. It is owed in the round that reviews the fix, after that chain lands.
