# Theory review 6 of note 114: keeping a unit's result while what it used is unchanged (round 3, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 6: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 5). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `4d2e7d52` (the
  latest commit touching it), with what that commit changed in `procedure/resume.py` and
  `procedure/verify.py`.
- **Checked against:** my review 4 (round 2), the §8 closure table, and note 114 §2 to §5 as they
  stand.
- **Method.** [`114-unit-reuse-by-trace-review-6-check.py`](114-unit-reuse-by-trace-review-6-check.py)
  is review 4's probe script with two probes added. Each unit's `HOME` is set inside the scratch
  tree, so the user site directory is the probe's own. It writes nothing in the repo. Python
  3.13.18.

## Question

Are round 2's findings closed? Does Theorem 1's base case, "The two interpreters start equal",
now hold for what R2 records? Does the rule for what the import system reads trace every data
read?

## Verdict

**Fail.** Two blocking findings. Every round 2 finding of mine is closed, and all earlier probes
are sound. Both new holes are narrower versions of round 2's two: code that runs at start-up
before the watch begins, and a data read that lands on a path the exclusion treats as a module.

```
control: a comment added to lib.py                           KEPT     -> KEPT      sound
control: the same file read in the unit's body changes       KEPT     -> COMPUTED  sound
B1 .. B4b (review 2)                                         all sound
R2-1: PYTHONOPTIMIZE                                         KEPT     -> COMPUTED  sound
R2-2: package data read through pkgutil.get_data changes     KEPT     -> COMPUTED  sound
R3-1: a usercustomize module appears in the user site        KEPT     -> KEPT      STALE (custom: kept None, fresh 'customized')
R3-2: a module's source read as data through get_data        KEPT     -> KEPT      STALE (src: kept '# v1', fresh '# v2')
```

## Round 2 findings

| Finding (review 4) | Status at `4d2e7d52` |
|---|---|
| F1 interpreter start-up configuration | Closed for the variables named. The `PYTHON*`, `LANG`, `LANGUAGE` and `LC_*` variables and the executable are in the trace, and probe R2-1 recomputes. What runs at start-up beyond them is G1. |
| F2 `pkgutil.get_data` | Closed for a data file. Probe R2-2 recomputes. G2 covers a read that lands on a module's own file. |
| F3 §2 backwards | Closed. §2 now states "T′ keeps no stale unit that S recomputes, unless the cause is one of §5's items", and names the two items that escape T′ but not S. |
| E1 §2's untraced list | Applied, with the refusal noted as no difference. |

## Blocking findings

**G1. The base case says "Their start-up environment is equal, and with H4 it fixes the
interpreter's configuration". But before the first step, `site` runs code chosen by files and
variables that neither the trace nor H4 covers:**
- `sitecustomize` and `usercustomize`;
- every `.pth` file in the site directories, whose `import` lines are executed;
- the user site directory, which `HOME` (or `PYTHONUSERBASE`) locates.

**That code can change any later step, and it can read environment variables outside
`startup()`'s prefixes. This is true of the interpreter these units run on.**

- **Probe R3-1.** A `usercustomize.py` that sets `builtins.SITE_MARK` appears in the user site.
  The unit returns `getattr(builtins, "SITE_MARK", None)`. It is kept with `None`, while a fresh
  run gives `'customized'`.
- **This interpreter.**
  - `/usr/local/lib/python3.13/sitecustomize.py` is loaded in every process. It installs an
    import finder for `zlib`, and reads `SANDBOX_PYTHON_HUGE_PAGES` from the environment.
  - `site-packages/zz-distutils-precedence.pth` executes
    `os.environ.get('SETUPTOOLS_USE_DISTUTILS', 'local')` and may install a shim.
  - Neither variable is recorded: neither has one of `startup()`'s prefixes, and both are read
    before the watch starts. The `.pth` file lies in `site-packages`, which `stdlib()` does not
    count as the standard library, so its content is not covered by the Python version either.
- **Effect.** The trace records which variables a step reads only from the first instruction of
  `_unit_main`. Start-up code reads its own without any record, and its effect is part of the
  "equal" starting state the proof assumes. H4 names locale data and linked libraries, but not
  this.
- **What closes it.** Either record the start-up code and the variables it reads, or remove it.
  - Recording means: the content of every `.pth` file in the site directories; the origin and
    content of `sitecustomize`, `usercustomize` and every module they import; and `HOME` or
    `PYTHONUSERBASE`.
  - Removing it means starting the unit's interpreter so that `site` runs none of it (`-s`
    removes the user site only). The modules the unit needs are then found by the search path
    the trace already records.

  Either way, §3's base case and §5 should say which was chosen.

**G2. A read through the import system is dropped when its path is a module's file, so a module's
source read as data escapes the trace. The final sort in `trace` keeps a file that importlib read
only if it is not in `code`, not the origin of a loaded module, not `.pyc`, and not the standard
library. But `loader.get_data` (`pkgutil.get_data`) returns the file's bytes, and *code* holds
only its AST. A unit that reads a module's own file through the loader depends on its comments
and formatting, which the AST drops.**

- **Probe R3-2.** `pkgutil.get_data("pkg", "__init__.py")`, returned in the record. Changing the
  comment `# v1` to `# v2` keeps the unit with `# v1`.
- **§3 says** *files* leaves out only "the import system's reads of the modules it loads (their
  sources, compiled bytecode and extension files), which *code* and *imports* cover". *Code*
  covers a source only up to its AST, so it covers a read as code, not a read as bytes.
- **Scope.** Grade 4 does not use `get_data`. A tool that hashes or embeds a module's text through
  its loader would be kept stale.
- **What closes it.** Drop a read only when it is the import system's own read made while
  importing (caller `get_data` reached from `exec_module` or `get_code`, not from user code), or
  hash every importlib read that is not `.pyc` by content. The second makes a comment in a
  module that ran recompute a unit only when the unit read that module as bytes.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run. The `verify.py` change
leaves the traces out of the comparison and keeps the records in it. That fits §6's statement and
the traces' role as provenance, and I found nothing against it.
