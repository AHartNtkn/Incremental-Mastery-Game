# 114. Keeping a unit's result while what it used is unchanged

> **Withdrawn 2026-12-01** by decision "Process has to earn its place" (docs/decisions.md). The process this note designs or tunes is removed; kept as history only. Do not apply it or continue its rounds.

**Status:** research (Claude, 2026-12-01); rule by derivation (no ask); **how an item is judged unchanged is amended by [note 115](115-staleness-without-byte-checks-resolution.md) R2 and R3** (decision 2026-12-01 "No byte-for-byte checks"): no file is hashed; a repository file is unchanged while git reports no change since the run's commit or its form (a module's skeleton and the definitions that ran, a .json file's value) is the same, a file not committed when read is judged by its stat, a file outside the repository by its size and time, and the trace is bound to no record or helper hash. Round 14 (tracer hardening) was stopped before it was pushed. Before that: implemented in `procedure/resume.py` with tests; rounds 1 to 12 failed (theory reviews 1 to 24, pipeline reviews 28 to 41), fixed in round 13; round 5 removed the carve-outs, round 6 records module searches at the file system rather than at an entry point, round 7 compares a link's kind and target by the call that read them, round 8 records each listed entry's own and followed kind, round 9 records every item as the unit read it, round 10 moves the watch to the system-call layer, and round 11 denies by default what the model does not name (any read under `/proc` but the process's own state, any write call whose answer is not recorded), and round 12 makes every open of a file a read of it, since its descriptor answers through calls the tracer did not show, and round 13 traces the calls on descriptors under the same default deny, brackets every file the unit opens or makes, and gives the unit /dev/null as its input; awaiting review round 13. Replaces note 93 R2. A unit-by-unit stage keeps a unit's stored result exactly while every item its computation used (the code that ran, by AST; each file read; the working directory; each directory listed; each path's kind; each environment variable; each import's resolution; every file of code outside the repository, the standard library included, by content; the interpreter's binary; the unit's function and arguments) is unchanged. Governs: note 93 R2 replaced: procedure/resume.py (a unit is kept while its recorded trace holds) and every unit-by-unit stage tool. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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
8 of them Python sources. Any byte change in any of them, a comment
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

Taking 939ff2c6 as the baseline, the four comparisons recomputed 432
certificates, of which 75 changed, and 120 rank records, none of
which changed. The last run changed nothing: the hygiene
commit removed the `"seconds"` field, and the records were otherwise
identical (the DAG thread's comparison, 2026-12-01 03:22).

## 2. The options

- **S, status quo (note 93 R2).** Every change to a declared file
  recomputes every unit. It keeps a stale unit only when the changed file
  is undeclared (note 93 §6).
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
- **T, the observed trace, stored in the record.** Run each unit in a
  process that records what its computation used, and keep it while all
  of that is unchanged. The trace is a field of the output file.
- **T′, the observed trace, stored beside the record (this note).** As T,
  but the trace is a separate file and the record holds only the result.

**Soundness first.** Theorem 1 (§3) holds for T and T′ under its stated
hypotheses (H1–H4). Their residuals are §5's: the items outside the
model or the trace. S's residual is a changed undeclared file. T and T′
trace every file the unit opens, declared or not, so they have no such
residual. The claim the choice needs: T′ keeps no stale unit that S
recomputes, unless the cause is one of §5's items. S recomputes only
when a declared file changes, and T′ traces every file a step opens
together with the start-up environment. So a declared file the unit
used is in T′'s trace, and T′ recomputes too. Two of §5's items escape
T′ but not S, because S hashes their file as a declared input:
- a change to `resume.py`'s watching code;
- a change to a declared file that the unit reads only by a route §5
  names (a C library's own open, for example).

The converse fails. S keeps a stale unit whenever an undeclared file it
read changes, and T′ recomputes it. S's digest also covers no working
directory and no environment.

**Then the least recomputation.**
- T′ against S. When a declared file changes, T′ recomputes only the
  units whose trace holds that file or the code that ran. S recomputes
  all of them.
- T′ recomputes more than S in one case: a unit R2 writes untraced
  while S would have kept it. That happens when the unit:
  - starts a process (exec, spawn, `fork_exec`);
  - uses a socket;
  - calls `ctypes.dlopen`;
  - reads the whole environment;
  - uses a path relative to a directory descriptor;
  - sees a path's kind change between two stats;
  - or when a traced undeclared file's ctime moves during the run.

  T′ recomputes such a unit on every run, while S keeps it until a
  declared file changes.
- T′ also recomputes a traced unit where S would keep it in two more
  cases, each a change to a read that may not change the result:
  - a symbolic link the unit resolved now names another target, even
    one with the same content (the target is a read, §3);
  - a path's own kind (by `lstat`) or its followed kind (by `stat`)
    changed, for example a file replaced by a link to an equal file.

  Both recompute once; the next run keeps the unit. Before round 7 a
  path lstat'ed through a link was recorded by `lstat` and checked by
  `stat`, so the two never agreed and every such unit recomputed on
  every run (review 11 B1). Grade 4's checkout has no link in its
  path, so its units were not affected. A refusal is no difference: note 93's rank
  stage also wrote refusals unstamped.
- No grade 4 unit is untraced, so on the stored work T′ never recomputes
  more than S.
- T′ against T. A unit recomputed with an unchanged result leaves T′'s
  record bytes as they were. That covers a change to code the unit ran
  that does not change its result. T rewrites them with the new trace.
  Every reader of the record then sees a changed input: in grade 4,
  every rank unit reads every certificate, so all 40 rank records
  recompute. Theorem 1 keeps a downstream unit whose read bytes are
  unchanged, so T′ recomputes a subset of what T recomputes, and in this
  case strictly fewer.

D and P are unsound. T′ is at least as sound as S, and recomputes no
more than T. It recomputes no more than S except for untraced units. So
T′ is taken. The options are separated, so no ask is sent
(research-asks A4, second exit).

## 3. The formulation and the theorem

A unit is a call `f(a)` of a function in a tool module. It runs in a
fresh Python interpreter that `resume.compute` starts from the tool's
process, in that process's working directory and environment. The
interpreter's execution is a sequence of steps. Each step executes one
instruction of some code object: a function's body, or the top-level
code of a module or class run at import. A step's effect is a function
of three things: the instruction, the interpreter state before it, and
the value of any read the step makes from outside the process. A read
from outside the process is either a system call that asks the kernel
about the file system (an open, a stat, a `readlink`, an `access`, a
directory listing), or a read of the process's environment, which lies
in its own memory and no system call reads. Forked processes are the
same model, one sequence per process.

**Where the reads are seen** (round 10). Every system call of the
unit's process and of every process it forks is seen by a system-call
tracer (`strace -f`, by `ptrace`), from the interpreter's `exec` on. No
binding a Python module took before the watch, and no C code, can make a
file-system read without a system call. The Python level records only
what no system call shows: which code ran (`sys.monitoring`), which
opens are the import machinery loading a module whose code is then
traced by AST, what a finder answered from its cache, and the
environment reads.

The **trace** of a run records the following:

- *code*: for each module of the repository that ran, two kinds of hash.
  - The skeleton: the module's AST with the body of every function not
    nested in a function replaced, at module or class level or under
    `if`, `try`, `with` or a loop. The skeleton keeps what a function
    shows without starting: its header (name, arguments, defaults,
    decorators), its kind (function, generator, coroutine or async
    generator), and its docstring when docstrings are read.
  - The full AST of each such function whose code started executing. A
    nested function counts as its enclosing one.
  - When a module that ran reads code objects (a `__code__`, `co_`,
    `gi_code`, `__wrapped__`, `dis.` or `getsource` token), no body is
    removed.
- *files*: each file the unit's processes opened, for reading or for
  writing, with its content hash. A descriptor answers what its file
  holds (its size through `lseek` or `fstat`, its bytes through `read`
  or `mmap`), so an open is a read whatever its flags (reviews 21 B1,
  22 N1, 24 P2). A unit that then writes the file moves its ctime and is
  untraced. A directory opened is recorded under *stats* as a
  directory, bracketed by its ctime. A file is kept wherever it lies,
  provided the kernel's name for the opened file (`-y`) is the path the
  tool's process resolves now; otherwise the unit is untraced (a magic
  link under `/proc`, `/dev/stdin`, a descriptor's name such as a pipe). That includes the interpreter's own start-up reads
  (`libpython`, `libc` and the other system libraries the dynamic
  linker opens, the standard library, `resume.py` itself), every
  module's source outside the repository, data read through a loader,
  and locale data. A directory all of whose files were read is recorded
  as one hash of them by name. Three kinds of open are left out:
  - a repository module's source the import machinery loaded as a
    module (a source loader's `exec_module` running its `get_code`), for
    as many opens as the Python level saw it load; its code is traced by
    AST under *code*;
  - a file the unit created itself (`O_CREAT|O_EXCL`), which holds only
    its own writes. It is still bracketed: once made, another process
    could write it (review 24 P2). One that is still there after the run
    has the unit's own ctime, so the unit is untraced; one the unit
    removed has nothing left to check (H5);
  - the helper's own scratch for this unit (its request, its fresh
    bytecode cache, its log), and the unit process's own memory map and
    status line (`/proc/<pid>/maps` and `/proc/<pid>/stat` for a pid the
    tracer logged), which the runtime reads (H1). The interpreter's
    own link, `/proc/self/exe`, is left out of *links*: `startup` keeps
    the binary by content.

  Nothing else under `/proc` is a file of the file system: it holds the
  environment, every file again (through `root`, `cwd` and `fd`) and
  other processes' state. Any other read there, an open, a stat, a
  listing, an `access` or a `readlink`, or one that reaches `/proc`
  through a link, makes the unit untraced. Tunables under `/proc/sys`
  are the one exception, kept by content (H4).

  `/dev/null`, `/dev/zero` and `/dev/full` are constant; `/dev/urandom`
  and `/dev/random` are randomness (H1). A read of any other file that
  is neither regular nor a directory (a pipe, a socket, a terminal) makes
  the unit untraced.
- *dirs*: each directory listed (a `getdents` on a descriptor the tracer
  names), with its listing: every entry's name and its own kind (link,
  directory, file, other), which the listing itself gives. A listing is
  left out only when the Python level saw it as a `FileFinder` filling
  its cache for the wrapped `find_spec`, which records instead what the
  search used from the cache (below).
- *writes*: each name the unit made (`mkdir`, `link`, `symlink`,
  `mknod`, an exclusive create), whose success answers that the name was
  free and its folder writable, recorded as `new`; and each file it
  opened for writing, whose success answers that it could, recorded as
  `create` (a writable file there, or the name free in a writable
  folder) or `open` (a writable file there). They are checked by the
  same test at the next run (`resume.writable`). A call that changes or
  removes a name (`unlink`, `rmdir`, `rename`, `chmod`, `utime`, …) is
  modelled only on a name the unit made earlier in the run. Any other
  such call, and any write call that fails, makes the unit untraced,
  since its answer tells of a state no item names (reviews 19 B2, 20
  M2).
- *stats*, *lstats*, *links* and *access*, each as the call returned it:
  - each `stat` (the link followed) and the kind it found (file,
    directory, other, missing on any error);
  - each `lstat`, or `stat` with `AT_SYMLINK_NOFOLLOW`, and the path's
    own kind, a link included;
  - each `readlink` and the target it returned;
  - each `access` and its answer, with its mode and whether it asked
    for the effective ids.

  A `DirEntry`'s kind answers are these calls too: its own kind comes
  from the listing, and a followed kind of a link is a `stat`.
- *searches*: a folder is searched by `FileFinder.find_spec`, which
  answers from its cache of the folder's names with no system call. Its
  answer is a function of which of the name's candidates are in the
  folder (the name as a package folder, the name with each loader
  suffix) and of the paths it then stats (which the tracer sees). Each
  candidate is recorded with the kind the search saw (missing when not
  in the cache). Every finder's cache is invalidated as the watch starts,
  so each search is made under it. A finder reached without the wrapper
  fills its cache by a listing that is recorded whole.
- *env*: each environment variable read through `os.environ` or
  `os.environb` (and so `os.getenv`), with the value it had at that read
  (missing when unset). Reading the environment whole makes the unit
  untraced.
- *code*: as above.
- *the rest*:
  - the Python version, and the interpreter's own files by content (the
    executable and `libpython`);
  - the unit's module, function, arguments and working directory;
  - the start-up environment, taken in the tool's process before the
    unit's process exists: the interpreter, and every `PYTHON*`, `LANG`,
    `LANGUAGE` and `LC_*` variable the interpreter reads before any step
    runs;
  - the hash of the helper's code (`resume.py`, by AST) as the tool's
    process loaded it; the unit's process reads `resume.py` too, and
    that read is in *files*;
  - the hash of the record the run wrote.

**When each item is recorded.** No item may describe the state after
the unit read it. `started` is taken in the tool's process before the
unit's process is created, less 50 ms for the file system's coarser
clock. Each item is taken at the read, or after the run and bracketed
back to `started` by a ctime, which no writer can set back:
- *at the read*: each `stat`, `lstat`, `readlink` and `access`, and
  each write call's answer (the
  tracer records the value the kernel returned); each finder search's
  candidates; each environment variable; the start-up environment and
  the helper's hash (before the process exists);
- *after the run, bracketed*: each file's content, each repository
  module's code, and each fully read folder's digest, each file by its
  own ctime, those folded into a folder included; each listing's names
  and own kinds by the folder's ctime, which any change to them moves;
  and each link on the way to any of these paths by its own ctime (a
  link is replaced, never changed in place, and the check after the run
  otherwise follows the link as it is then). Files under `/proc/sys` and
  `/sys` have no meaningful ctime; their content is compared (H4);
- *fixed by the request*: the unit's module, function, arguments and
  working directory, and the Python version.

**Hypotheses.**
- **H1.** The unit is deterministic: no read of the clock, no unseeded
  randomness, and no order of a set of strings under hash randomisation.
- **H2.** Every read from outside the process is a system call the
  tracer sees, or a read of `os.environ` (§5 lists the rest). The
  kernel answers a system call from the file system's state, which the
  trace records as the call returned it or brackets by ctime. The
  tracer shows every file-system call, every call on a descriptor
  (`%desc`), every network and System V IPC call, and the calls that
  reach another process (`pidfd_open`, `pidfd_getfd`,
  `process_vm_readv`, `process_vm_writev`, `ptrace`) or a file by handle
  (`open_by_handle_at`). A call on a descriptor is allowed only where its
  answer is one the trace holds or the unit's own processes made
  (review 24 P1, review 23 B1, pipeline review 41 O1). By the kernel's
  name for the descriptor, its class is:
  - *file*: a file the unit opened, which is in *files* (hashed and
    bracketed) or is its own (made, and bracketed); a directory it
    opened; a constant device or randomness (H1); or the process's own
    `/proc` state;
  - *own*: the helper's scratch;
  - *pipe*, *epoll*, *eventfd*: made by the unit's own processes, so
    they hold only what those processes put there;
  - *out*: the two pipes `compute` gives the unit as its output and
    error, which it can only write.

  The calls allowed, each on the classes named in `resume.DESC_CALLS`,
  are reads (`read`, `pread`, `readv`) and `lseek`, `fstat` and `mmap`,
  which answer from the file's content and kind, or from what the
  unit's processes wrote; writes and `fsync`, `ftruncate`, which change
  only what the trace brackets (a failure answers outside state, so a
  failed one on a file or an output pipe is untraced); `dup`, `close`
  and `fcntl`'s descriptor-flag commands (`F_GETFD`, `F_SETFD`,
  `F_GETFL`, `F_SETFL`, `F_DUPFD`), which answer the unit's own
  descriptor table; `ioctl`'s `TCGETS` (none of these classes is a
  terminal, so it always fails the same way) and `FIOCLEX`; `poll` and
  `epoll` on these classes; and copies between them. Any other call on a
  descriptor (a lock, `fcntl`'s lock and lease commands, `fstatfs`,
  extended attributes, any other `ioctl`), and any call on a descriptor
  of any other class (a socket, a descriptor no traced call made), makes
  the unit untraced. The unit inherits only `/dev/null` as its input and
  the two output pipes (`subprocess` closes every other descriptor), so
  nothing it inherits can be read.

  The fields of a stat answer other than the kind and, for a file in
  *files*, the size (mode, owner, times, link count) are §5's residual,
  whether they come from `stat` or `fstat`.
- **H3.** No step reads a docstring, a line position or a code object
  by a route §4's scans miss. That route would need a token the scan
  looks for, or a standard-library function it lists.
- **H4.** Kernel state that is not in a file with a ctime is unchanged
  during a run: tunables under `/proc/sys` and `/sys`, whose content is
  compared between runs but cannot be bracketed (§5).
- **H5.** No other process writes a file the unit made and removed
  within its run. Such a file has no ctime left to bracket once it is
  removed, and while it existed the unit's own writes moved its ctime,
  so no check after the run can tell another writer's write from the
  unit's. Grade 4's only such files are the pool's semaphores under
  `/dev/shm`: each is made under a random name with mode 0600, linked to
  a second random name and both removed within the pool's start, and no
  process of the pipeline opens them. Making such units untraced instead
  would leave every unit that starts a pool untraced.

**Theorem 1.** Assume H1–H5. Let a unit's run produce record r and trace
T. Suppose the code, files, environment, working directory and arguments
change, and every item of T still has its recorded value. Then the
unit's run on the new state executes the same steps and produces r.

*Proof.* The two interpreters start equal. They are the same Python and
the same executable. Their start-up environment is equal, and it fixes
the interpreter's configuration: flags, default encodings, hash
seed and warnings. Their interpreter files are equal by content, so
their frozen and built-in modules are equal. Both start without `site` and run it as their first
watched step, so the `.pth` files, `sitecustomize` and `usercustomize`
it reads and runs, and the search path it builds, are steps of the run
like any other. Both were watched by the same helper, whose code is in
T. Every file either reads before its first Python step (the
executable's libraries, the standard library, locale data) is a read in
T. They get the same arguments, working directory and
environment for every variable a step reads. By induction on steps, the two runs are in
equal states before step k. Step k executes code that ran in the old
run: a function body recorded in T, or top-level code covered by a
skeleton recorded in T.

Equal AST hashes give equal instructions, because the interpreter
version is equal and compilation is a function of the AST. Top-level
code also builds the code objects of functions that never start, from
their full bodies. A step can read such a code object without running
it in three ways:
- calling it, which returns an object at once if it is a generator or
  coroutine; that kind is in the skeleton;
- reading its docstring, which is in the skeleton when docstrings are
  read (H3);
- reading its other attributes, which needs a code-object token, and
  then the whole body is in the skeleton (H3).

Line positions and docstrings are left out of the hashes only when the
scans find that nothing that ran can read them (H3). Any read the step
makes is of an item in T (H2), so it returns the same value. So step k
has the same effect.

Code that never started in the old run is never started in the new
one: starting it would need a first step that differs, and there is
none. The import system's choice of file is a function of the
candidate kinds and stats its searches saw, which are reads in T. Each forked
process starts from an equal state, and the induction applies to it. ∎

**Corollary.** A change that touches nothing in a unit's trace keeps
the unit, and keeping it is sound. That covers:
- a comment or formatting;
- a docstring that nothing reads;
- a print in the tool's main loop (the main loop runs in the parent,
  which passes only the recorded arguments, working directory and
  environment);
- the body of a function the unit never started;
- another family's generator;
- a file the unit never opened.

A change that touches the trace recomputes the unit, even when it would
not change the record. The removal of the `"seconds"` field from
`certify()` itself is such a change. Whether a code change preserves a
function's output is undecidable in general (Rice), so recomputing is
the only sound answer there. The record's bytes are then unchanged, and
so is every reader downstream (§2, T′). After this note, the tools
compute their run times only in their main loops, outside every unit.

## 4. Rule

**R1** (note 93 R1 is kept, with one addition). `pipeline.py run` gives
each stage's commands a fresh bytecode cache (`PYTHONPYCACHEPREFIX`). A
stage then always executes its source as it is, never a stale `.pyc`
whose source changed within the same second at the same size.

**R2** (replaces note 93 R2). A stage tool that works unit by unit runs
each unit through `procedure/resume.py`.

> **Amended by [note 115](115-staleness-without-byte-checks-resolution.md) R3 (2026-12-01).** Where this rule and §3 compare an item by its content hash (a file read, a directory read whole, a file outside the repository, the interpreter's binary, the record, the helper's version, an environment value's hash), note 115 R2 and R3 govern instead: `kept` is false outside the pipeline (no `PIPELINE_BASE`) or when `out` is missing, and holds while git reports each repository file unchanged since the run's commit or its form unchanged, each file not committed when read keeps its stat, each file outside the repository keeps its size and modification time, and every other answer, values included, is equal.

- **`resume.kept(out, f, *a)`** is true when the trace at
  `resume.trace_path(out)` names `out`'s current content and still
  holds (§3). The trace path is `<dir>/../traces/<dir name>/<name>`. It
  is always false outside the pipeline (no `PIPELINE_INPUTS_DIGEST`).
- **`resume.compute(out, f, *a)`** runs `f(*a)` in its own interpreter,
  with its own fresh bytecode cache, in the caller's working directory.
  - That interpreter imports the tool by name, so its
    `if __name__ == "__main__"` block never runs there. The skeleton
    drops that block's body unless the module rebinds `__name__`.
  - It starts that interpreter without `site` (`-S`) and runs
    `site.main()` as the first watched step. Everything start-up adds
    beyond the interpreter's own configuration (the `.pth` files and
    the `import` lines they execute, `sitecustomize`, `usercustomize`,
    the user site that `HOME` or `PYTHONUSERBASE` locates, and the
    search path built from them) is then read, run and imported under
    the watch. `sys.flags.no_site` stays set; nothing in grade 4 reads
    it.
  - It makes `fork` multiprocessing's default start method, so a pool
    that takes the default is watched (Python 3.14 makes forkserver the
    Linux default).
  - It runs that interpreter under `strace -ff` (`--seccomp-bpf`, `-y`
    to name every descriptor by its path, `-xx` so every path is
    printed exactly), tracing every file-system call, `getdents`,
    every call on a descriptor, every network and System V IPC call,
    `fchdir`, `io_uring_setup`, `pidfd_open`, `pidfd_getfd`,
    `process_vm_readv`, `process_vm_writev`, `ptrace` and
    `open_by_handle_at`. The unit's input is `/dev/null` and its output
    and error are two pipes of the tool's process, copied to the tool's
    own as they come. After
    the process exits, the tool's process reads the per-process logs
    from the interpreter's `exec` on (`resume.syscalls`). A call it does
    not model makes the unit untraced, and so does anything the model
    does not name: a read under `/proc` other than the process's own
    memory map and status line, a write call that fails, and a write call
    that changes a name the unit did not make. A write call's answer is
    a read: a name made is recorded as free, a file opened for writing
    as writable (*writes*, §3) and as read (*files*), and a file made
    is bracketed. Its effect on anything else the unit
    read shows in that item's ctime bracket. A call on a descriptor is
    allowed only as H2 lists (`resume.DESC_CALLS`).
  - At the Python level it records only what no system call shows:
    - `sys.monitoring` reports each code object's first start;
    - an audit hook reports an open as a module load only when its
      frames are importlib's `get_data`, called by a source loader's
      `get_code`, called by its `exec_module`, and the file is that
      `get_code`'s source or its bytecode;
    - an audit hook reports a listing as a finder's cache fill only
      when it is `FileFinder._fill_cache` called by the wrapped
      `FileFinder.find_spec`, which records each candidate's kind;
    - a wrapper of `os.environ`'s class reports each variable read with
      its value.

    All of these reach forked workers through a shared log.
  - The tool's process then builds the trace (`resume.trace`), writes
    the record, and then the trace beside it, each atomically. It
    removes any old trace first, so a record written without a trace is
    never kept.
- **A record is written without a trace**, so the next run recomputes
  it, in any of these cases:
  - the run is outside the pipeline;
  - a declared input's stat moved since the run started (note 93 R1,
    pipeline reviews 18 and 19);
  - a traced file (each file of a fully read directory included), a
    fully read directory, a listed directory, or a link on the way to
    any of them has a ctime after the unit started, or the directory of
    a file that was read and is now missing does;
  - a path's kind, a link's target or an `access` answer changed
    between two calls;
  - no system-call tracer is installed (`strace`);
  - the unit started a process by `exec` (spawn and forkserver
    included), changed its working directory, made a call on a
    descriptor that H2 does not allow (a lock, `fstatfs`, an extended
    attribute, an `ioctl` other than `TCGETS`), read under `/proc`
    (§3), made a write call that failed or that changed a name it did
    not make, used a socket (`glibc`'s
    user lookup through `nscd` included, which `site` makes when `HOME`
    is unset), set up `io_uring`, read a file that is neither regular
    nor a directory, read the whole environment, or made any system
    call the reader does not model;
  - the tool marks the record as a refusal (`unstamped_if`).
- **Docstrings** are hashed when any repository module that ran contains
  `__doc__`, `getdoc`, `pydoc` or `help(`. They are also hashed when a
  standard-library reader of docstrings ran: `functools.update_wrapper`,
  `inspect.getdoc`, `inspect.cleandoc`, dataclasses' class processing,
  or `pydoc`.
- **Line positions** are hashed when a repository module that ran
  contains a line-number or frame token (`lineno`, `_getframe`,
  `__traceback__`, `traceback`, …). They are also hashed when a
  function of `traceback`, `linecache`, `warnings`, `logging`, `pdb`,
  `dis` or the profilers ran.

## 5. Residual (W9)

- **Nondeterminism (H1).** The clock, unseeded randomness, and the order
  of a set of strings under hash randomisation are not reads in the
  model. `verify.py --full`, a clean rebuild, shows a unit that is not a
  function of its inputs. The grade 4 certificates are reproducible
  (39bff8c9).
- **Kernel state without a ctime (H4).** Files under `/proc/sys` and
  `/sys` (glibc reads `/proc/sys/vm/overcommit_memory`) are compared by
  content between runs but cannot be bracketed during one. The system
  libraries and locale data, which the dynamic linker and glibc open,
  are now ordinary reads in *files*.
- **The cost of hashing everything and tracing system calls.** About
  110 files per unit on grade 4 (61 KB of trace). `forms_compare`:
  29.1 and 28.6 s bare, 29.3 and 28.9 s as a traced unit, about 1%
  (review 19); 20.6 and 20.7 s bare, 22.5 and 22.4 s traced, about 8%
  (pipeline review 38, on another load); 30.8 and 33.3 s in round 10.
  Until round 12 the overhead was a fixed 1 to 2 s per unit (its own
  process, the tracer, reading the call logs and hashing), and
  `round_cards` (278 s) showed none beyond noise. Round 13 traces the
  calls on descriptors too, which stops the unit at every read and write
  of its pool's pipes: `forms_compare` took 32.9 s bare and 41.8 and
  39.0 s traced, about 20 to 25%, and `turn_degrees` 2.9 s traced
  (`round_cards` not yet measured under round 13). The strings the tracer
  prints are cut at 4096 bytes, a path's limit, so a read's data costs
  at most that; a call whose path was cut is untraced. A hash is reused
  within one process while the file's device, inode, size, mtime and
  ctime are those it had, and only when its ctime was more than two
  seconds old when hashed, so a write in the same clock tick cannot
  reuse it. `turn_degrees`: computed in 1.6 s, kept in 0.47 s for the
  first check of a process, records identical to round 4's. A comment
  added to `catalog.py` keeps it.
- **Reads the tracer does not see (H2).** These include:
  - `getenv` called from C, and the environment read through a
    reference to its dictionary taken before the watch;
  - a stat's fields other than its kind (size or time used as data);
  - state the unit inherits other than descriptors, such as resource
    limits (its descriptors are `/dev/null` and its own output pipes);
  - memory shared with another process other than through a file the
    trace holds (a file the unit made and removed, H5).

  A Python binding taken before the watch is no longer a route: every
  file-system read is a system call. Grade 4's tools use none of these.
- **Introspection by a route the scans miss (H3).** This means a
  docstring, line number or code object read without any scanned token,
  for example through a name built at run time, or through a
  standard-library reader not listed in §4.
- **The tracer.** `strace` is the watch. Where it is not installed, or
  `ptrace` is not allowed, every unit is written untraced. The reader of
  its logs is part of the helper.
- **The helper itself.** `resume.py`'s whole code is in the trace, so
  a trace written by another version of it is never held, and a change
  to the helper recomputes every unit once. Its correctness (that it
  sees what H2 says it sees) is not something the trace can show; it is
  a kernel change reviewed under W7.
- **Stage-level staleness still reads declared inputs** (note 93 §6). A
  change to an undeclared file leaves the stage `current`, and `run`
  skips it. The traces name every file the units used, so `verify` could
  compare them with the declared inputs. That is a follow-up, not part
  of this rule.

## 6. How it is applied

- **certify and rank.** `tools/certify.py` and `tools/rank.py` (grade 4)
  run each family through `resume.compute`.
  - `certify()` returns its certificate instead of writing it.
  - `rank_family()` builds a family's rank record, and its refusals are
    written untraced.
  - Their traces are declared outputs of the same stages
    (`traces/certificates/*.json`, `traces/ranks/*.json`).
  - `verify.py --full` treats the traces as provenance, like the ledger.
    Its clean rebuild runs outside the pipeline and writes no traces, so
    it compares the records and not the traces.
  - `tools/prove.py` still recomputes its 10 proof families on every run,
    as before (it never used R2).
- **Measured on the stored work** (grade 4, 2026-12-01). The
  certificates were identical to the stored ones apart from the removed
  run time. Each of these kept `turn_degrees` and `regroup_units` with no
  recomputation:
  - a changed print in `certify.py`'s main loop;
  - a comment added to `catalog.py`;
  - a change to another family's generator (`AddMulti.draw`).

  A change to `TurnDegrees.draw` recomputed `turn_degrees` alone.
  Watching costs about 7% (`forms_compare`, 53,618 instances: 10.5 s
  bare, 11.2 s as a unit).
- **Migration (W10).** The stored certificates and rank records carry
  note 93's digest stamp and no trace beside them, so the first run under
  R2 recomputes every unit once. That run writes the records without the
  stamp field. The grade 4 thread's next certify run (note 104's
  translate change, which changes code every family runs) recomputes
  them anyway. The grade 4 thread agreed on 2026-12-01 to start that run
  after this lands.
- **Tests** (`procedure/tests/test_pipeline.py`):
  - note 93's resume, cut-off and changed-during-run tests, on the new
    API;
  - a comment, a docstring, a main-loop print and an unused body keep
    every unit;
  - a function run only in a pool worker for unit 1 recomputes unit 1
    alone, and a module constant recomputes all;
  - each of the following recomputes:
    - an environment variable read;
    - a module that comes to shadow an import;
    - a file read while a module is imported;
    - a method of a class under `if`;
    - another working directory;
    - a never-started generator becoming a function, or its docstring
      changing;
  - a module's own source read through `pkgutil.get_data`, and a
    `usercustomize` module appearing in the user site, recompute;
  - a trace written by another version of the helper is not held;
  - a module's source read through its loader's `get_source`, and a
    module that `importlib.import_module` loaded becoming shadowed,
    recompute;
  - a standard-library module and the interpreter are in the trace by
    content, and a different content recomputes;
  - a module that comes to shadow one `importlib.util.find_spec` found,
    or that appears in a folder a finder was asked about directly,
    recomputes;
  - a unit that starts a process, or a spawn pool, is never kept;
  - a recomputed unit with the same result leaves its record's bytes;
  - a raising unit fails the run.

## 7. Round 1

Round 1 failed on theory reviews 1 and 2 and pipeline review 28. Each
blocking finding was reproduced and is closed in round 2:

| Finding | Closed by |
|---|---|
| Reads during import dropped | review 28 F1, review 2 B1: only the import system's own reads are excluded (immediate caller) |
| Methods of a class under a compound statement | review 28 F2, review 2 B2: every def not inside a function is a unit |
| Spawn workers unwatched | review 28 F3, review 2 B3: `fork_exec` makes the unit untraced; pools default to fork |
| Working directory and `PIPELINE_` variables | review 2 B4: both in the trace |
| Soundness claim of §2 | review 2 B5, review 1 E3: §2 orders soundness, then recomputation |
| Extension modules by path only | review 2 B6, review 1 B3: kept by content |
| A never-started function's docstring and kind | review 1 B1: in the skeleton, full bodies when code objects are read |
| Trace inside the record | review 1 B2: kept beside it (T′) |

Editorial items are also applied:
- §1's count of Python inputs and of the comparisons;
- the 10 proof families;
- about 7% overhead;
- hypotheses H1–H3;
- the scan wording;
- the module's own code no longer marking its first def as run.

## 8. Round 2

Round 2 failed on pipeline review 29 and theory reviews 3 and 4. Each
blocking finding was reproduced and is closed in round 3:

| Finding | Closed by |
|---|---|
| `verify --full` cannot rebuild the traces | review 29 F4: traces are provenance, not compared; folders above the checkout are no longer recorded |
| Interpreter start-up configuration untraced | review 4 F1: the start-up environment and the executable are in the trace (H4 for what is not) |
| `pkgutil.get_data` reads dropped | review 3 B1, review 4 F2: only the import system's reads of the modules it loaded are dropped |
| §2's comparison stated backwards | review 3 E1, review 4 F3: restated as "T′ keeps no stale unit that S recomputes" |

Editorial items are also applied:
- §2's list of untraced cases, with refusals noted as no difference
  (review 4 E1);
- §5 is now "outside the model or the trace" (review 3 E2);
- the libraries an extension module links are under H4 (review 3 E3).

## 9. Round 3

Round 3 failed on theory reviews 5 and 6. Review 5 found B1 and
review 6 found the same hole as G1, with G2. Both were reproduced with
the reviews' probes and are closed in round 4:

| Finding | Closed by |
|---|---|
| Start-up code that `site` runs is unwatched | review 5 B1, review 6 G1: the unit starts with `-S` and runs `site.main()` under the watch (§4); probe R3-1 recomputes |
| A module's own source read as data is dropped | review 6 G2: an import-system read is one whose caller and caller's caller are importlib; probe R3-2 recomputes |
| A trace written by an older helper is held | found while fixing G1: the trace now hashes the helper's whole code, not only its serialisation (§3, §5) |

Each has a test that fails on round 3's helper and passes now.

## 10. Round 4

Round 4 failed on theory reviews 7 and 8 and pipeline review 31. They
found two more holes, each a carve-out:

| Finding | Closed by |
|---|---|
| `sitecustomize.py` in the library directory is traced by path only, as if the Python version fixed it | review 7 B1, review 8 H2, pipeline review 31: the standard-library carve-out is removed. Every file of code outside the repository is kept by content, and the interpreter's binary too (§3) |
| A loader's `get_source` of a module's own source is dropped | review 8 H1, pipeline review 31: a read is the import machinery's only when `exec_module` → `get_code` → `get_data` reads that `get_code`'s source or bytecode (§4); probe R4-1 recomputes |
| `importlib.import_module` and `find_spec` resolutions are unrecorded | found while fixing H1: a module newly shadowing one that `import_module` loaded was kept. Resolutions are recorded at `_find_spec` (§3) |
| §9 said review 5 reported nothing | review 7 E1: corrected |

Four rounds each found a new carve-out hole, so round 5 removes the
carve-outs rather than adding another. The trace exempts nothing by
location. The one read it leaves out is defined by what the
interpreter does with it: compile and execute it as a module. Each
finding has a test that fails on round 4's helper and passes now.

## 11. Round 5

Round 5 failed on theory reviews 9 and 10 and pipeline review 32, all on
one hole:

| Finding | Closed by |
|---|---|
| `importlib.util.find_spec` holds its own binding of `_find_spec`, so its resolutions were not recorded, and a cache filled earlier hid the folder's listing | review 9 B1, review 10 I1, pipeline review 32: searches are recorded at the file system (§3, §4). Each folder search records the kind of every candidate it could load, and every finder stat is recorded. Every finder's cache is invalidated as the watch starts. Probe R5-1 recomputes, and so does a test with the finder called directly. The candidate kinds alone close the probe, with the recorded lookups switched off |
| §3 named entry points that do not all pass through `_find_spec` | review 10: §3 now names the file-system record and what reaches `PathFinder.find_spec` |

Recording whole folder listings was the other way to put the evidence
at the file system. It is sound too, but any new file in a searched
folder would then recompute every unit, the tool's own outputs
included when they sit beside it. A folder search uses only its
candidates' presence, so recording those is the exact read. The I1 test
fails on round 5's helper. The direct-finder test passes on both
helpers, since round 5 traced that listing too, and stays as a
regression test.

## 12. Round 6

Round 6 failed on theory review 11 alone. Review 12 and pipeline review
33 passed it.

| Finding | Closed by |
|---|---|
| An `lstat` was recorded with the link's own kind and checked with `stat`, so a unit that resolved a link recomputed on every run | review 11 B1: an `lstat` is recorded as `lstats` and checked by `lstat`, and each `readlink` target is recorded as `links` and checked by `readlink` (§3, H2). Comparing the kinds alone would be unsound: a link retargeted to another existing file keeps its kind. The target closes that, and §2 lists the over-recomputation it costs |

The test (an unchanged link keeps the unit; the link retargeted to
another file recomputes it) fails on round 6's helper and passes now.

## 13. Round 7

Round 7 failed on pipeline review 34. Review 14 passed it apart from
one editorial item.

| Finding | Closed by |
|---|---|
| A listing recorded each entry as its name and `is_dir()`, so `is_file()` and `is_symlink()` answered from the listing unrecorded | pipeline review 34 J1: a listing records each entry's name, own kind and followed kind (§3); both of the review's probes recompute |
| §4's watch list omitted `readlink` and what `lstat` records | review 14 E1: listed |

The test (a listed file becoming a broken link, a listed folder becoming
a link to a folder) fails on round 7's helper and passes now.

## 14. Round 8

Round 8 failed on theory review 16 and pipeline review 36:

| Finding | Closed by |
|---|---|
| A listed link's target outside the listed folder changed kind during the run, and the listing hashed after the run recorded the new kind | review 16 K1, pipeline review 36: an entry's answers are recorded when the unit asks them (§3), so the record cannot postdate the read. Probe R8-1 now recomputes the unit |
| The same "record at the read" property for every item | audited (§3, "When each item is recorded"). It found and fixed three more ways a record could postdate the read. An environment variable was hashed after the run, after the unit may have set it. The start-up environment was taken after the run. A file folded into a fully read folder lost its own ctime bracket, which a write in place escapes. One more gap was a link on the way to a traced path retargeted during the run. Each has a test that fails on round 8's helper |

The K1 test, the environment test, the fully read folder test and the
link retarget test each fail on round 8's helper and pass now.

## 15. Round 9

Round 9 failed on theory reviews 17 and 18 and pipeline review 37:

| Finding | Closed by |
|---|---|
| `glob` holds `os.lstat` and `os.scandir` bound before the watch, so a link that became a folder and a literal name that appeared were both kept | pipeline review 37 L1. This is the class of I1: a Python wrapper is skipped by any binding taken before it. The watch moves below Python, to the system calls (§3, §4), which no binding skips. The `stat`, `lstat`, `readlink`, `scandir`, `_path_stat` and `fork_exec` wrappers are removed |
| The bracket started 140 to 190 ms after the interpreter had read its binary, `libpython` and the helper's imports | review 18 L1: `started` is taken in the tool's process before the unit's process exists, and the tracer records every read from the `exec` on, so those files are in *files*, bracketed |
| The helper's hash was taken after the run | review 17 B1: it is taken once, as the tool's process loads `resume.py`. The unit's process reads `resume.py` too, and that read is in *files*, bracketed |

Of the options for a lower layer, `strace` is installed here and
`ptrace` is allowed, so the system calls are traced. fanotify reports
opens and not stats or listings' callers, and seccomp user notification
needs a supervisor written in C. Two tests (review 37's two probes, and
the start-up reads in *files*) fail on round 9's helper and pass now.
Reviews 5, 7, 11, 13 and 15's probe scripts delete `HOME` in one probe
and leave it unset. Under the tracer, the following probes then see
`site`'s user lookup open a socket to `nscd`, so they are untraced (sound).
With `HOME` restored they pass, as does every other probe from reviews
4 to 16. Review 18's script times the old in-process start and does not
apply.

## 16. Round 10

Round 10 failed on theory reviews 19 and 20:

| Finding | Closed by |
|---|---|
| Every path under `/proc/self/` and `/proc/<digits>/` was dropped from *files*: the environment (`/proc/self/environ`), any file (`/proc/self/root/…`, `/proc/self/cwd/…`) and another process's state were read and not kept | reviews 19 B1, 20 M1. Only the process's own `maps` and `stat`, for a pid the tracer logged, are left out; any other read under `/proc` (an open, a stat, a listing, an `access`, a `readlink`), or one that reaches it through a link, makes the unit untraced. An opened file must be the one the tool's process resolves by the same path (`-y`), which also catches `/dev/stdin` and a descriptor's name (§3) |
| A write call's answer was discarded: a failed `mkdir`, `unlink` or `rename` tells whether a name exists | reviews 19 B2, 20 M2. A failed write call makes the unit untraced. A name made is recorded as free, and a file opened for writing as writable (*writes*), checked by the same test at the next run. A call that changes or removes a name is allowed only on a name the unit made in the run |
| The overhead was reported as 8% | review 19: about 1% on `forms_compare`; pipeline review 38 measured 8% there on another load. §5 now gives the overhead as what it is, a fixed 1 to 2 s per unit |

The rule is now default deny for every call the tracer shows: such a
call is left out of the trace only when the model names it (the
process's own state, a constant device, the helper's scratch, a name the
unit made), and everything else is either recorded or makes the unit
untraced. ~~It is default deny throughout.~~ [Round 12: that held only
for the calls the tracer shows; the calls on a descriptor are not shown,
and H2 now states why each is safe (§17).] Grade 4's
`certify` units stay traced: their only writes are the pool's
semaphores under `/dev/shm`, each made by an exclusive create and a
`link` and removed by the unit, and their only reads under `/proc` are
the process's own `maps` and `stat` and `/proc/sys/vm/overcommit_memory`.
Two tests (review 19 and 20's probes: four `/proc` routes, a listing of
`/proc/self/fd` and a stat through `/proc/self/root`; a failed `mkdir`,
`unlink`, `rename` and `rmdir`, and a name made and removed, which is
kept while the name stays free) fail on round 10's helper and pass now.

## 17. Round 11

Round 11 failed on theory reviews 21 and 22:

| Finding | Closed by |
|---|---|
| A file opened for writing without truncation was recorded only as writable, but its descriptor answers its size (`lseek` in append mode, `fstat`), through calls the tracer does not show; a unit returning `open(f, 'a').tell()` was kept after the file grew | reviews 21 B1, 22 N1. Every open of a file is a read of it (*files*, hashed and bracketed) unless the file is the unit's own (an exclusive create) or a write-only open truncates it. A unit's own write then moves the ctime and leaves it untraced |
| §16 claimed default deny throughout, but the calls on a descriptor (`read`, `pread`, `lseek`, `fstat`, `mmap`) are filtered out | review 22 N1. §16's claim is narrowed to the calls the tracer shows. H2 now lists the untraced descriptor calls and why each is safe, by where its descriptor came from. The calls that take a descriptor or memory from another process (`pidfd_open`, `pidfd_getfd`, `process_vm_readv`, `ptrace`) and `open_by_handle_at` are added to the tracer and make the unit untraced |

The toy tools of `test_pipeline.py` logged each run by appending to a
shared log from inside the unit. That append is a read of the log's
size, so no unit could be kept; the tools now log from their main loop,
outside the unit. One new test (review 21 and 22's probe: a file opened
for appending grows) fails on round 11's helper and passes now. Grade
4's `turn_degrees` stays traced (107 files) and is kept in 0.46 s.

## 18. Round 12

Round 12 failed on theory reviews 23 and 24 and pipeline review 41:

| Finding | Closed by |
|---|---|
| A call on the descriptor of a file in *files* answered what is not its content: a lock held by another process (`flock`, `fcntl`'s `F_GETLK`), a file system's counts (`fstatvfs`), extended attributes (`fgetxattr`), attribute flags (`ioctl`) | review 23 B1, review 24 P1, pipeline review 41 O1. The tracer shows every call on a descriptor (`%desc`), and network and System V IPC calls. Each call is allowed only on the descriptor classes H2 names, and `fcntl` and `ioctl` only for the commands that answer the unit's own descriptor state or a kind; any other call makes the unit untraced. A blocking lock is untraced too, though it answers nothing: allowing it would need a model of its commands, and no unit uses one |
| A truncating write open and an exclusive create were left out of every bracket, so another process writing the file during the run was missed | review 24 P2. Every file the unit opens is in *files*, truncated ones included, and every file it made is bracketed. One still there after the run is untraced; one the unit removed is covered by H5, which states why it cannot be checked and where grade 4 relies on it |
| A read of an inherited standard input was kept (§5's residual, R10-3) | `compute` gives the unit `/dev/null` as its input and two pipes of its own as output and error, copied to the tool's as they come, so the unit inherits nothing it can read |

The cost is in §5: tracing every read and write of the pool's pipes adds
about 20 to 25% to `forms_compare`. Three tests (the lock, `fstatvfs`,
`F_GETLK` and `flistxattr` probes; a file written and a file made and
left) fail on round 12's helper and pass now. Reviews 23 and 24's probe
scripts give the sound outcome on every probe.
