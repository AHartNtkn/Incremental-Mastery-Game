# Theory review 2 of note 114: keeping a unit's result while what it used is unchanged (round 1, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 2: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 1). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `a08fc93c` (the
  only commit touching it), its index row, and what §4 and §6 say is implemented in that commit:
  `procedure/resume.py`, `procedure/pipeline.py` (R1), grade 4's `tools/certify.py` and
  `tools/rank.py`, and the note 114 tests in `procedure/tests/test_pipeline.py`.
- **Checked against:** note 93 (R1, R2, §6); UNDERSTANDING.md §2 (objective correctness);
  CLAUDE.md rules 2, 12 and 13; `docs/workflow-correction.md` W1, W9 and W10; grade 4's
  `pipeline.json` (certify and rank inputs).
- **Method.**
  - §1's table recomputed from git: each certify run's certificates and rank records compared with
    the previous run's, with the stamp and run time set aside.
  - `procedure/tests/test_pipeline.py` run: 36 pass.
  - [`114-unit-reuse-by-trace-review-2-check.py`](114-unit-reuse-by-trace-review-2-check.py) (same
    directory; it copies `resume.py` into a scratch tree and writes nothing in the repo) runs one toy
    unit through `resume.compute` and `resume.kept` under `PIPELINE_INPUTS_DIGEST`, makes one change
    at a time, and compares the kept record with a fresh compute. Python 3.13.18. Its output is
    quoted under each finding.

## Question

Is Theorem 1 true of the trace §3 defines, and does R2, as stated and as implemented, record that
trace, so that a kept unit equals what the current tools would compute (the note's first
objective)? Do §1's measurements and §2's separation of the options hold?

## Verdict

**Fail.** Six blocking findings and five editorial items.

- §1's table is right. Recomputed from git: certificates changed 2, 3, 70 and 0 of 108 at
  `9c702926`, `0eade90e`, `eaa1d06e` and HEAD; rank records changed 0 of 40 at the last three.
- Theorem 1's induction is right for a run that starts from an equal state and whose every outside
  read is one of §3's kinds. But the base case is not established (B4), and four items §3 says the
  trace records are not recorded by R2's implementation (B1, B2, B3, B6). In each, the check
  script keeps a unit whose fresh result differs.
- None of these affects grade 4's stored records today. Its tools read nothing while importing,
  define no class under a compound statement, and run their pools by fork on Python 3.13, and the
  pipeline fixes the working directory. But R2 governs "every unit-by-unit stage tool", and the
  note offers T as sound where S is not. As implemented, T keeps stale units in cases where S, with
  the files declared, recomputes them.

Check script output (abridged):

```
control: a comment added to lib.py                     KEPT      sound
control: the same file read in the unit's body changes COMPUTED  sound
B1: a file read while lib is imported changes          KEPT      STALE  kept table {'a': 1}, fresh {'a': 2}
B2: a method of a class under `if True:` changes       KEPT      STALE  kept box 1, fresh 2
B3: a function run only in a spawn-pool worker changes KEPT      STALE  kept spawn 0, fresh 100
B4a: the unit runs from another working directory      KEPT      STALE  kept rel-A, fresh rel-B
B4b: a PIPELINE_ variable the unit reads changes       KEPT      STALE  kept None, fresh 'z'
```

## Blocking findings

**B1. Reads made while a module is imported are not traced. §3 records "each file opened for
reading", and R2 says the audit hooks report opens and listings, excluding only write-only opens.
But `Watch.audit` also drops every open and every listing made while any frame of the call stack
belongs to the import machinery (`from_import`). Module top-level code runs inside
`exec_module`, so this drops every data file a module reads at import. That includes the tool
module itself, which `_unit_main` loads through `exec_module`.**

- **Where.** `resume.py`, `Watch.from_import`, which walks the whole stack for a
  `<frozen importlib` frame, and its use for `open`, `os.listdir` and `os.scandir`.
- **Probe B1.** `lib.py` does `TABLE = json.loads((HERE / "table.json").read_text())` at top
  level. Changing `table.json` keeps the unit with the old table. The control, the same read in
  the unit's body, recomputes.
- **What it breaks.** The proof's step "Any read the step makes is of an item in T" fails for every
  step of a module's top level. The exclusion is meant for the import system's own reads of
  sources and directory caches. Those are covered by the AST hashes and by import resolution.
  It should drop only an open or listing whose *immediate* caller is the import machinery, not
  one made by user code that is running under an import.

**B2. A method of a class defined under a compound statement at module level (`if`, `try`,
`with`, `for`) is in neither the skeleton nor the function hashes. A change to its body keeps
every unit that ran it.**

- **Where.** `code_units`.
  - `walk` registers spans and function hashes only for defs reached through the module's body and
    `ClassDef` bodies directly, so it never enters an `if` or `try`.
  - The skeleton loop uses `ast.walk`, which reaches *every* `ClassDef`, and replaces those
    classes' method bodies with `pass`.
  - A def directly under an `if` keeps its body in the skeleton, which is sound. A *method* of a
    class under an `if` loses its body from the skeleton and has no span. The code event of its
    run then falls in no span, so `trace` records only the skeleton.
- **Probe B2.** `if True:` / `class Box:` / `def val(self): return 1`. The unit calls
  `Box().val()`, and the trace's `defs` for `lib.py` is empty. Changing `return 1` to `return 2`
  keeps the unit with `box` 1.
- **What it breaks.** §3's code item ("the hash of the full AST of each module- or class-level
  function whose code started executing") is not what is recorded. `try: … except ImportError:`
  around a class is a common pattern.

**B3. A process started by multiprocessing's spawn or forkserver method is not detected, so the
unit is traced without what its workers ran. R2 says a unit that "started a process by exec or
spawn" is written untraced.**

- **Where.** `Watch.audit` treats `subprocess.Popen`, `os.posix_spawn`, `os.exec`, `os.spawn`,
  `os.system` and `os.startfile` as process starts.
  - multiprocessing's spawn and forkserver contexts start their processes through
    `multiprocessing.util.spawnv_passfds`, which calls `_posixsubprocess.fork_exec` directly and
    raises none of these events.
  - The started interpreter has no audit hook, no monitoring and no log, so nothing it runs or
    reads reaches the trace.
- **Probe B3.** A unit maps `w` over a `get_context("spawn")` pool of one. The trace's `code` for
  the tool holds `unit` only. Changing `w` keeps the unit with the old result.
- **Why it matters beyond the probe.** On Linux, CPython 3.14 changes the default start method of
  `multiprocessing` from fork to forkserver. Grade 4's `certify()` (`mp.Pool(procs)`) and
  `by_enumeration` in `rank.py` use the default. After such an upgrade, `_work` and everything it
  calls would be missing from every certify trace. The Python-version item recomputes each unit
  once after the upgrade. From then on, a change to a production, a generator's checks or a chart
  rule that runs only in the workers would keep every certificate. §3's sentence "Forked
  processes are the same model" holds only for fork.

**B4. The proof's base case is assumed. §3 says each unit runs "in a fresh Python interpreter",
and the induction starts from "the two runs are in equal states before step k". But a fresh
interpreter inherits state from the parent that is not in the trace. In particular, the working
directory decides what a relative path names. R2 also leaves out the `PIPELINE_` variables,
although §3 records "each environment variable read".**

- **Where.**
  - `compute` starts the unit with the parent's working directory.
  - `Watch.audit` records `os.path.abspath(path)`, the file the relative path named in *that*
    run. Neither the working directory nor the relative spelling is recorded.
  - `trace` drops every environment key starting with `PIPELINE_`. §3 and R2 state no exception.
- **Probe B4a.** The unit reads `open("data.txt")`. Run once from `t/`, then from `other/`. The
  file under `t/` is unchanged, so the unit is kept with `rel-A`, while a fresh run reads `rel-B`.
- **Probe B4b.** The unit reads `PIPELINE_MODE`. Setting it keeps the unit with `None`.
- **Scope.** `pipeline.py run` starts commands with `cwd=base`, but a tool's main loop may change
  directory before calling units. §3's corollary counts the main loop as outside every unit
  ("the parent … passes only the recorded arguments"), but the parent also passes its working
  directory, its environment and its file descriptors. The `resume.py` docstring lists "state
  outside files and the environment" as a residual, but §5 does not.
- **What a fix needs to establish.** Either record the inherited state a unit's steps can read
  (at least the working directory, and every `PIPELINE_` variable a unit reads that the
  pipeline does not fix by construction), or prove the base case for what `compute` passes. Then
  carry what remains into §5.

**B5. §2's separation rests on "T is sound by Theorem 1 below and is never coarser than S on the
files S hashes". Both parts fail as R2 stands.**

- **Sound.** By B1 to B4 and B6, T as implemented keeps stale units in cases where S, with the
  changed file declared, recomputes them. In probes B1, B2 and B3 the changed file (`table.json`,
  `lib.py`, `tool.py`) is exactly the kind of file a stage declares.
- **Never coarser.** R2 writes a unit untraced when it starts a process, uses a socket, loads a C
  library, reads the whole environment or uses a descriptor-relative path. T then recomputes that
  unit on *every* run, while S keeps it until a declared input changes. The same holds when a
  traced but undeclared file's ctime moves during the run.
- **Effect on the conclusion.** Under the note's lexicographic objective, T still beats S if T is
  sound wherever S is. So the claim to restate is the soundness ordering: which residuals T and S
  each have. Coarseness then follows second. As written, the option comparison (research-asks A4,
  second exit) is decided by a premise that is false.

**B6. Code outside the repository and the standard library is recorded "by file content" (§3,
"the rest") only when Python code from it starts executing. An extension module (`.so`) outside
the standard library runs no Python code, so the trace records only the path its import resolved
to, not its content.**

- **Where.** `trace`. Code events add non-repository, non-standard-library files to `files`, but an
  extension module produces no code event, and `imports` stores `resolve(...)`, which is a path.
- **Effect.** Reinstalling or upgrading a compiled package at the same path keeps every unit that
  used it. The Python version stands in only for the standard library (§3). Grade 4 imports no
  third-party package, so nothing stored is affected. §3's claim and §5's residual list need to
  agree: hash the resolved file of every import outside the standard library, or name the gap in
  §5.

## Editorial items

- **E1.** Theorem 1's statement carries only "deterministic". Its conclusion also needs the
  hypotheses §5 lists, since the trace omits what they cover: no read of a docstring or a line
  position by a route the scan misses, and no input except through the watched calls. The proof's
  sentence "excluded … only when §4's scan finds that nothing that ran can read them" presents a
  token scan as exact, and §5 rightly says it is not.
- **E2.** §1: "The certify stage of grade 4 declares 11 inputs, 5 of them tool sources." Of the 11,
  8 are Python sources: six under `tools/`, plus `productions.py` and `/procedure/resume.py`
  (`pipeline.json` at `a08fc93c^` and at `a08fc93c`).
- **E3.** §6: "`tools/prove.py` still recomputes its 12 proof families". `prove.PROOFS` holds 10.
  The 12 files in `proofs/` include `README.md` and `lemmas.md`.
- **E4.** §6: "Watching costs about 6% (… 10.5 s bare, 11.2 s as a unit)". 11.2 / 10.5 is 1.067,
  so about 7%.
- **E5.** `resume.py`'s docstring lists the residual "file metadata other than kind and size used as
  data". The trace records the kind only, and note §5 says "a stat's fields other than its kind
  (size or time used as data)".

## Not checked here

§6's measurement on the stored grade 4 work (which changes kept `turn_degrees` and
`regroup_units`) was not rerun, since it needs a certify run. `verify.py --full` and the tool
review of `resume.py` are owed under W8, and are not part of this theory review.
