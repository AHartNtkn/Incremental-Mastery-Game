# Theory review 8 of note 114: keeping a unit's result while what it used is unchanged (round 4, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 8: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 7). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `1414d6f6` (the
  latest commit touching it), with what that commit changed in `procedure/resume.py`.
- **Checked against:** my review 6 (round 3), the §9 closure table, and note 114 §3 to §5 as they
  stand.
- **Method.**
  - [`114-unit-reuse-by-trace-review-8-check.py`](114-unit-reuse-by-trace-review-8-check.py) is
    review 6's probe script with one probe added. R3-2 and R4-1 each run with only their own read
    in the unit. It writes nothing in the repo. Python 3.13.18.
  - I also ran one unit through `resume.compute` on this interpreter and read its trace's `env`,
    `files` and `code` fields.

## Question

Are round 3's findings closed? Is every read of a module's file made as data, rather than by the
import system loading it, now traced? Does the start-up code that `site` runs now reach the trace
in full?

## Verdict

**Fail.** Two blocking findings. Both of round 3's findings are closed, and every earlier probe
is sound.

```
control, B1 .. B4b, R2-1, R2-2                                    all sound
R3-1: a usercustomize module appears in the user site            KEPT -> COMPUTED  sound
R3-2: a module's source read as data through get_data            KEPT -> COMPUTED  sound
R4-1: a module's source read through its loader's get_source     KEPT -> KEPT      STALE (kept '# v1', fresh '# v2')
```

**The spawn probe of review 2.** Review 2's script fails its own assertion at B3, because it
requires an unchanged rerun to be kept. A unit that starts a spawn pool is written untraced, so
every run recomputes it. That is sound, and it is what R2 says. Reviews 4, 6 and 8's scripts
accept it, and B3 is sound in each.

## Round 3 findings

| Finding (review 6) | Status at `1414d6f6` |
|---|---|
| G1 start-up code that `site` runs | Closed for what the watch can see. The unit starts with `-S` and runs `site.main()` under the watch. The trace on this interpreter records `HOME`, `PYTHONUSERBASE`, `SANDBOX_PYTHON_HUGE_PAGES` and `SETUPTOOLS_USE_DISTUTILS`, both `.pth` files, and `_distutils_hack`, and probe R3-1 recomputes. The one file it does not hash is H2. |
| G2 a module's file read through `get_data` | Closed for `get_data`. Probe R3-2 recomputes. The same exclusion still drops `get_source` (H1). |
| The whole helper hashed | Checked. `_format` now hashes the whole of `resume.py` by AST, so a trace written by another version of the helper is never held. |

## Blocking findings

**H1. A read is now dropped as the import system's own when the open's caller and that caller's
caller are both importlib frames. But a loader's public `get_source`, called by user code, reaches
`get_data` through another importlib frame (`SourceLoader.get_source`), so it passes the test.
The module's text, comments included, is then read as data with only its AST in the trace. This
is the same class as review 6 G2, by another entry point.**

- **Probe R4-1.** The unit returns
  `importlib.util.find_spec("pkg").loader.get_source("pkg")`. Changing the comment `# v1` to
  `# v2` keeps the unit with `# v1`.
- **Where.** `Watch.from_import` looks two frames up. The import system's own reads are the ones
  made while it finds or loads a module: `get_code` and the finder's listing, under `_find_and_load`.
  A public loader method (`get_source`, `get_data`, `get_resource_reader`'s readers) called from
  outside importlib is not that, however many importlib frames lie between it and the open.
- **What closes it.** Decide by the outermost caller rather than by depth: a read is the import
  system's only if the first frame outside importlib on the stack is an import statement (or
  `importlib.import_module` and `exec_module` reached from one). Otherwise hash every importlib
  read that is not `.pyc` by content, as review 6 G2 suggested.

**H2. `sitecustomize.py` on this interpreter lies in the standard-library directory, so `trace`
counts it as the standard library. It is then left out of *files* and treated as covered by the
Python version. It is not part of that version.**

- **The file.** Its first line says: "Added by the sandbox image's build; not part of
  python-build-standalone's Python." It installs an import finder that decides which `zlib`
  module every later `import zlib` loads, and it reads `SANDBOX_PYTHON_HUGE_PAGES`.
- **Checked.** A unit run through `resume.compute` here records that variable in `env`, since
  `site.main()` now runs under the watch. But it has no entry for
  `/usr/local/lib/python3.13/sitecustomize.py` in `files`: `stdlib()` is true for it, so its code
  events are skipped. A change to the file, from a rebuilt image or an edit, keeps every unit,
  though it changes the code that runs before the unit's first step.
- **What §3 and §5 say.** §3: "the Python version, which stands for the standard library". §5
  names no exception for a file placed in the standard-library directory that the version does
  not determine.
- **What closes it.** Hash `sitecustomize` and `usercustomize` by content wherever they are
  found, since `site` imports them by name and the Python version never fixes them. Or state in
  H4 and §5 that the standard-library directory is assumed to hold only what the version ships,
  and say that this interpreter breaks the assumption.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run.
