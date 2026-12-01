# 114. Keeping a unit's result while what it used is unchanged

**Status:** research (Claude, 2026-12-01); rule by derivation (no ask), implemented in `procedure/resume.py` with tests; awaiting review round 1. Replaces note 93 R2. A unit-by-unit stage keeps a unit's stored result exactly while every item its computation used (the code that ran, by AST; each file read; each directory listed; each path's kind; each environment variable; each import's resolution; the Python version; the unit's function and arguments) is unchanged. Governs: note 93 R2 replaced: procedure/resume.py (a unit is kept while its recorded trace holds) and every unit-by-unit stage tool. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-12-01. Claude's research. Procedure only. From Anthony's question
of 2026-12-01 03:21 UTC: "Was the full five-hour recheck actually
justified? It seems to me unlikely that the only way to detect breaks is
by doing that."

**The question.** When may a stage reuse a unit's stored result (one
family's certificate, one rank record) instead of computing it again?
The objective has an order. First, soundness: a kept result must equal
what the current tools would compute from the current inputs, since a
stale certificate is a wrong certificate that nothing downstream can
see. Second, among sound rules, the least recomputation.

## 1. The measurement (W1)

Note 93 R2 keeps a unit while one digest of every declared input of
its stage is unchanged. The certify stage of grade 4 declares 11 inputs,
5 of them tool sources. Any byte change in any of them, a comment
included, recomputes all 108 families (about 5 hours on 4 processes),
and the rank stage, which declares the same tools, recomputes all 40 rank
records.

Main holds four full certify runs since the stage became resumable
(939ff2c6, 9c702926, 0eade90e, eaa1d06e), and the DAG thread's run of
2026-11-30 22:15 is a fifth. Comparing each run's outputs with the
previous run's, with the stamp and the stored run time set aside
(`git show`, field by field):

| Run | Certificates changed | Rank records changed | What changed in the inputs |
|---|---|---|---|
| 9c702926 | 2 of 108 | (first run) | catalog.py (5 lines), certify.py, translate.py, resume.py |
| 0eade90e | 3 of 108 | 0 of 40 | productions.py, translate.py |
| eaa1d06e | 70 of 108 | 0 of 40 | chart.py (Rule K, Rule C″), prove.py, proofs |
| 22:15 run | 0 of 108 | 0 of 40 | certify, prove, rank stopped storing the run time (39bff8c9) |

So 75 of 432 recomputed certificates changed, and none of the 120
recomputed rank records. The last run changed nothing: the hygiene
commit removed the `"seconds"` field, and the records were otherwise
identical (the DAG thread's comparison, 2026-12-01 03:22).

## 2. The options

- **S, status quo (note 93 R2).** Sound up to note 93 §6's residual (an
  undeclared input). Every change to a declared file recomputes every
  unit.
- **D, a declared computation core.** Key the stamp on the files or
  functions a builder declares as the computation, so reporting code
  does not count. A declaration can be wrong, and the change it misses
  is then kept silently. It is sound only if the boundary is derived,
  not declared, which is option T.
- **P, sample and compare.** After a tool change, recompute k of the n
  units. If they come out byte-equal, re-stamp the rest. A change can act
  on one unit only: a fix to one family's generator in `catalog.py`
  changes one certificate (run 9c702926 changed 2). A sample misses it
  with probability (n − k)/n and then keeps a stale certificate. So P is
  unsound.
- **T, the observed trace (this note).** Run each unit in a process that
  records what its computation actually used, and keep it while all of
  that is unchanged.

S is sound but coarse, and D and P are unsound. T is sound by Theorem 1
below and is never coarser than S on the files S hashes, so T is taken.
The options are separated, so no ask is sent (research-asks A4, second
exit).

## 3. The formulation and the theorem

A unit is a call `f(a)` of a function in a tool module, run in a fresh
Python interpreter. The interpreter's execution is a sequence of steps.
Each step executes one instruction of some code object: a function's
body, or the top-level code of a module or class run at import. A step's
effect is a function of three things: the instruction, the interpreter
state before it, and the value of any read the step makes from outside
the process. Those reads are a file's content, a directory's listing, a
path's kind, an environment variable, and which file an import loads.
Forked processes are the same model, one sequence per process.

The **trace** of a run records the following:

- *code*: for each module of the repository that ran, the hash of its
  AST with every module- or class-level function body replaced by
  `pass` (its skeleton: imports, constants, class bodies, decorators,
  default arguments and the def headers that bind names), and the hash
  of the full AST of each module- or class-level function whose code
  started executing, any nested function counting as its enclosing one;
- *files*: each file opened for reading and its content hash (a
  directory all of whose files were read is recorded as one hash of
  them by name);
- *dirs*, *stats*, *env* and *imports*: each directory listed and its
  listing, each path stat'ed and the kind it had (file, directory,
  missing), each environment variable read and its value, and each
  import with the file it resolved to along its search path;
- *the rest*: the Python version (it stands for the standard library),
  any code outside the repository and the standard library by file
  content, the unit's module, function and arguments, and the hash of
  the helper's own serialisation code.

**Theorem 1.** Let a deterministic unit run produce record r and trace
T. Suppose the code, files, environment and arguments change, and every
item of T still has its recorded value. Then the unit's run on the new
state executes the same steps and produces r.

*Proof.* By induction on steps, the two runs are in equal states before
step k. Step k executes code that ran in the old run. That code is a
function body recorded in T, or top-level code covered by a skeleton
recorded in T. Equal AST hashes give equal instructions: the interpreter
version is equal, and compilation is a function of the AST. Line
positions and docstrings are excluded from the hash only when §4's scan
finds that nothing that ran can read them. Any read the step makes is of
an item in T, so it returns the same value. So step k has the same
effect. Code that never ran in the old run is never reached in the new
one: reaching it would need a first step that differs, and there is
none. The import system's choice of file is a read in T. Each forked
process starts from an equal state and the induction applies to it. ∎

**Corollary.** A change that touches nothing in a unit's trace keeps the
unit and is sound to keep. That covers a comment, formatting, a
docstring nobody reads, a print in the tool's main loop (the main loop
runs in the parent, which passes only the recorded arguments), a body of
a function the unit never called, another family's generator, and a
file the unit never opened. A change that touches the trace recomputes
the unit, even when it would not change the record (the removal of the
`"seconds"` field from `certify()` itself is such a change). Whether a
code change preserves a function's output is undecidable in general
(Rice), so recomputing is the only sound answer there. After this note,
the tools compute their run times only in their main loops, outside
every unit.

## 4. Rule

**R1** (note 93 R1, kept; one addition). `pipeline.py run` gives each
stage's commands a fresh bytecode cache (`PYTHONPYCACHEPREFIX`), so a
stage always executes its source as it is, and never a stale `.pyc`
whose source changed within the same second at the same size.

**R2** (replaces note 93 R2). A stage tool that works unit by unit runs
each unit through `procedure/resume.py`:

- `resume.kept(out, f, *a)` is true when `out` holds a record whose
  trace still holds (§3). It is always false outside the pipeline (no
  `PIPELINE_INPUTS_DIGEST`).
- `resume.compute(out, f, *a)` runs `f(*a)` in its own interpreter, with
  its own fresh bytecode cache. That interpreter imports the tool by
  name, so its `if __name__ == "__main__"` block never runs there, and
  the skeleton drops that block's body unless the module rebinds
  `__name__`. It watches the run from the first instruction:
  - `sys.monitoring` reports each code object's first start;
  - audit hooks report opens (write-only opens excluded), listings,
    imports, process starts and sockets;
  - wrappers report `os.stat` and `os.lstat` with the kind found, and
    `os.environ` reads.

  All of these reach forked workers through the shared log. `compute`
  writes the record with its trace, atomically.
- A record is written **without** a trace, so the next run recomputes
  it, in any of these cases:
  - the run is outside the pipeline;
  - a declared input's stat moved since the run started (note 93 R1,
    pipeline reviews 18 and 19);
  - a traced file, a fully read directory or a listed directory has a
    ctime after the unit started, or the directory of a file that was
    read and is now missing does;
  - a path's kind changed between two stats;
  - the unit started a process by exec or spawn, used a socket, loaded
    a C library, read the whole environment, or used a path relative to
    a directory descriptor;
  - the tool marks the record as a refusal (`unstamped_if`).
- Docstrings are hashed when any module that ran contains `__doc__`,
  `getdoc`, `pydoc` or `help(`. Line positions are hashed when one
  contains a line-number or frame token (`lineno`, `_getframe`,
  `__traceback__`, `traceback`, …), or when a function of `traceback`,
  `linecache`, `warnings`, `logging`, `pdb`, `dis` or the profilers ran.

## 5. Residual (W9)

- **Nondeterminism.** The clock, unseeded randomness, and the order of a
  set of strings under hash randomisation are not reads in the model.
  `verify.py --full`, a clean rebuild, shows a unit that is not a
  function of its inputs. The grade 4 certificates are reproducible
  (39bff8c9).
- **I/O the hooks do not see.** A C extension that reads a file without
  Python's `open`, `getenv` called from C, and a stat's fields other
  than its kind (size or time used as data). Grade 4's tools use none of
  these.
- **Introspection by an unscanned route.** A docstring or a line number
  read without any of the scanned tokens, for example through a name
  built at run time.
- **The helper itself.** `resume.py`'s watching code is not in the
  trace; its serialisation code is. A change to how it calls the unit is
  a kernel change reviewed under W7.
- **Stage-level staleness still reads declared inputs** (note 93 §6). A
  change to an undeclared file leaves the stage `current`, and `run`
  skips it. The traces name every file the units used, so `verify` could
  compare them with the declared inputs; that is a follow-up, not part
  of this rule.

## 6. How it is applied

- **certify and rank.** `tools/certify.py` and `tools/rank.py` (grade 4)
  run each family through `resume.compute`. `certify()` returns its
  certificate instead of writing it; `rank_family()` builds a family's
  rank record, and its refusals are written untraced. `tools/prove.py`
  still recomputes its 12 proof families on every run, as before (it
  never used R2).
- **Measured on the stored work** (grade 4, 2026-12-01; certificates
  identical to the stored ones apart from the removed run time). Each of
  these kept `turn_degrees` and `regroup_units` with no recomputation:
  - a changed print in `certify.py`'s main loop;
  - a comment added to `catalog.py`;
  - a change to another family's generator (`AddMulti.draw`).

  A change to `TurnDegrees.draw` recomputed `turn_degrees` alone.
  Watching costs about 6% (`forms_compare`, 53,618 instances: 10.5 s
  bare, 11.2 s as a unit).
- **Migration (W10).** The stored certificates and rank records carry
  note 93's digest stamp, not a trace, so the first run under R2
  recomputes every unit once. The grade 4 thread's next certify run
  (note 104's translate change, which changes code every family runs)
  recomputes them anyway and writes their traces. The grade 4 thread
  agreed on 2026-12-01 to start that run after this lands.
- **Tests.** `procedure/tests/test_pipeline.py`:
  - note 93's resume, cut-off and changed-during-run tests, on the new
    API;
  - a comment, a docstring, a main-loop print and an unused body keep
    every unit;
  - a function run only in a pool worker for unit 1 recomputes unit 1
    alone;
  - a module constant recomputes all;
  - an environment variable read;
  - a module that comes to shadow an import;
  - a unit that starts a process is never kept;
  - a raising unit fails the run.
