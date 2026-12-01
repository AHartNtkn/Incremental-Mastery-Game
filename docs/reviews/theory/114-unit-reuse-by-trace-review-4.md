# Theory review 4 of note 114: keeping a unit's result while what it used is unchanged (round 2, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 4: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 3). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `73af03be` (the
  latest commit touching it), with what that commit changed in `procedure/resume.py`,
  `procedure/tests/test_pipeline.py` and grade 4's `pipeline.json` and `tools/rank.py`.
- **Checked against:** my review 2 (round 1) and review 1 (reader A, round 1), read for the
  closure table of §7; note 93 R2 and §6; grade 4's `tools/certify.py`, `tools/teacher.py` and
  `tools/rank.py`.
- **Method.**
  - `procedure/tests/test_pipeline.py` run: 42 pass.
  - [`114-unit-reuse-by-trace-review-4-check.py`](114-unit-reuse-by-trace-review-4-check.py) is
    review 2's probe script with two probes added. The probe base no longer requires an unchanged
    rerun to be kept, because a unit that R2 writes untraced is recomputed on every run, and
    recomputing is sound. It writes nothing in the repo. Python 3.13.18.

## Question

Are round 1's findings closed by round 2? Does Theorem 1 now hold for what R2 records, so that a
kept unit equals a fresh compute? Does §2's ordering of the options hold?

## Verdict

**Fail.** Three blocking findings and one editorial item. Every round 1 finding of mine is closed.
The two new holes are in parts that round 2 did not change: the interpreter's starting state, and
the rule for excluding the import system's reads. The third is a sentence in §2 that states the
soundness comparison the wrong way round.

Check script output:

```
control: a comment added to lib.py                          unchanged rerun: KEPT      after change: KEPT      sound
control: the same file read in the unit's body changes      unchanged rerun: KEPT      after change: COMPUTED  sound
B1: a file read while lib is imported changes               unchanged rerun: KEPT      after change: COMPUTED  sound
B2: a method of a class under `if True:` changes            unchanged rerun: KEPT      after change: COMPUTED  sound
B3: a function run only in a spawn-pool worker changes      unchanged rerun: COMPUTED  after change: COMPUTED  sound
B4a: the unit runs from another working directory           unchanged rerun: KEPT      after change: COMPUTED  sound
B4b: a PIPELINE_ variable the unit reads changes            unchanged rerun: KEPT      after change: COMPUTED  sound
R2-1: interpreter configuration from the environment        unchanged rerun: KEPT      after change: KEPT      STALE  (opt: kept 'asserts on', fresh 'asserts off')
R2-2: package data read through pkgutil.get_data changes    unchanged rerun: KEPT      after change: KEPT      STALE  (pkgdata: kept 'one', fresh 'two')
```

## Round 1 findings

| Finding (review 2) | Status at `73af03be` |
|---|---|
| B1 reads during import | Closed. Probe B1 recomputes, and so does the new test. A remaining gap in the same exclusion is in F2 below. |
| B2 class under a compound statement | Closed. `walk` now enters every statement, and the skeleton removes only the bodies it hashes. |
| B3 spawn and forkserver | Closed. The `fork_exec` wrapper marks the unit untraced, so it is recomputed on every run, which is sound. Default pools are forced to fork, so grade 4's pools stay watched on Python 3.14. The builder is right that review 2's script no longer reaches its `KEPT` assertion here; that is by design. |
| B4 working directory, `PIPELINE_` variables | Closed for these two. F1 is another part of the inherited state. |
| B5 §2's soundness claim | Restructured. One sentence is wrong (F3). |
| B6 extension modules | Closed. A resolved import outside the repository and the standard library is hashed by content. |
| E1 to E5 | Applied (H1–H3, the 8 Python inputs, the 10 proof families, about 7%, the docstring). |

## Blocking findings

**F1. The proof's base case, "The two interpreters start equal. They are the same Python, and they
get the same arguments, working directory and environment for every variable a step reads", omits
the configuration the interpreter takes from the environment before any step runs. The trace
records none of it. That includes `PYTHONOPTIMIZE`, `PYTHONUTF8`, `LANG` and `LC_*` (the default
text encoding), `PYTHONHASHSEED` and `PYTHONWARNINGS`. §5 files "`getenv` called from C" under H2
and says "Grade 4's tools use none of these". But every interpreter makes these reads at startup,
and grade 4's results depend on two of them.**

- **Probe R2-1.** A unit returns whether `assert False` raises. Rerun with `PYTHONOPTIMIZE=1` and
  nothing else changed: the unit is kept with "asserts on", while a fresh run gives "asserts off".
- **Grade 4.**
  - `tools/teacher.py` asserts at lines 55 and 110. Under `-O` those checks vanish, and a worked
    solution they would refuse goes through.
  - `tools/certify.py` reads with `read_text()` and `open(...)` without an encoding (lines 207, 269
    and 372). The text decoded from the same bytes then depends on the locale or `PYTHONUTF8`.
  - So §5's claim about grade 4 is false, and H2 as stated does not hold for any unit.
- **What closes it.** Either record the startup state in the trace, or prove the base case for
  what `compute` passes. Recording it means `sys.flags`, `sys.getfilesystemencoding()`, the
  locale's preferred encoding, and the values of the `PYTHON*`, `LANG` and `LC_*` variables the
  interpreter reads. `compute` could also fix them when it starts the unit.

**F2. Data read through the import system's loader API is still excluded. R2's rule excludes "the
import system's own reads", meaning any open or listing whose immediate caller is a frozen
importlib frame. But `pkgutil.get_data` (and anything that calls a loader's `get_data`) reads a
package's data file through `FileLoader.get_data`. That is a frozen importlib frame, so the read
is dropped. §3 says *files* records "each file opened for reading, including during a module's
import", and that "The import system's own reads of sources are covered by *code* and
*imports*". A data file is not a source, and nothing else covers it.**

- **Probe R2-2.** `lib.data()` returns `pkgutil.get_data("pkg", "d.json")`. Changing `d.json`
  keeps the unit with the old content.
- **Scope.** Grade 4 does not call `pkgutil` or `get_data`, so nothing stored is affected. But R2
  governs every unit-by-unit stage tool, and `get_data` is the standard way to read package data.
- **What closes it.** Key the exclusion on what is read, not on the caller. The import system's
  reads are of sources and bytecode of modules whose resolution and code the trace already
  holds, and of directory listings that `imports` re-resolves. Exclude exactly those paths, and
  trace every other read whatever its caller.

**F3. §2, "Soundness first": "Every input a stage declares is a file, so S keeps no stale unit that
T′ recomputes unless the cause is one of §5's reads." This states the inclusion the wrong way
round, and as written it is false. When an undeclared file that a unit read changes, S keeps the
unit stale and T′ recomputes it. The cause is not one of §5's reads; it is S's own residual,
named two sentences earlier.**

- **What the argument needs** for "T′ is at least as sound as S": T′ keeps no stale unit that S
  recomputes, unless the cause is one of §5's reads. That direction holds: S recomputes only when
  a declared file changes, and T′ traces every file a step opens. It holds once F1 and F2 are
  closed. Today, F1's startup state and F2's `get_data` reads can sit in declared files or
  variables that T′ misses.

## Editorial item

- **E1.** §2: "T′ recomputes more than S in one case: a unit R2 writes untraced (it starts a
  process, uses a socket or the whole environment, or is a refusal)."
  - A refusal is not a difference. Note 93's rank stage also wrote refusals unstamped, so S
    recomputed them on every run too (`tools/rank.py` at `a08fc93c^`).
  - The list leaves out the other untraced cases of R2 in which S keeps the unit: a traced
    undeclared file whose ctime moved during the run, a path whose kind changed between two
    stats, `ctypes.dlopen`, and a path relative to a directory descriptor.
  - "One case" should list R2's untraced cases, minus the refusal.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run, and were not rerun.
No traces are stored under `content/grade4/procedure/traces/` yet, so "No grade 4 unit is
untraced" cannot be checked until the first run under R2.
