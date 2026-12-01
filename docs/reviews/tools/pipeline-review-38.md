# Tool review 38: pipeline (unit reuse by trace, note 114 round 10: the system-call watch)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 345544b6: `procedure/resume.py` (each unit under `strace -ff` from its exec on, `syscalls`
reading every file-system call as the kernel answered it, the Python-level `os.*` and importlib wrappers
removed, the bracket start, start-up environment and helper hash taken before the unit's process),
`procedure/tests/test_pipeline.py`. Probed and measured in a scratch worktree of 345544b6, never on
main.
**Governing:** note 114 §3, §4 R2, §5; pipeline reviews 28–37; workflow-correction.md W1, W8, W9
**Verdict:** fail (M1, M2 from theory review 20, both reproduced here; this review's own pass draft missed them)

The tool's own tests pass: `test_pipeline.py`, 60 of 60.

## Why the class of I1 and L1 is closed

Rounds 5 and 9 each failed on a Python-level reference that the wrappers did not reach. Round 5 was
`importlib.util`'s saved `_find_spec`, and round 9 was `glob`'s saved `os.lstat` and `os.scandir`. The
watch now reads the kernel's answers. No binding a module saves, in Python or in C, can reach the
file system without a system call that strace reports.

What remains at the Python level is what no system call shows:

- code by AST;
- which opens are the import machinery loading a repository module (those are excluded only up to
  the number of such loads);
- a finder's answers from its cache;
- environment reads.

Anything the reader does not model makes the unit untraced: exec, chdir and fchdir, sockets,
io_uring, `O_PATH`, a non-regular read, an unfinished call, or no tracer installed.

## Probes, rerun on 345544b6

```
glob_nested   Path.glob("*/f.txt"), linked target file -> folder      kept: False   (L1 probe 1, was kept)
glob_literal  Path.glob("lit.txt"), file created                      kept: False   (L1 probe 2, was kept)
entry         is_symlink(), folder -> link                            kept: False   (J1)
isfile        is_file(), file -> dangling link                        kept: False   (J1)
util          importlib.util.find_spec, shadowed                      kept: False   (I1)
k1            a listed link's target changes kind in the run          kept: False   (K1)
fork  F1 / F2 / worker / G2 / H1 / pth-env                            kept: False each
spawn                                                                 untraced (exec, chdir)
fork  base, reset, and a comment appended to the tool module          kept: True
```

All of these are sound, and an unchanged or comment-only state is still kept. The two probes under
Findings are not.

## Findings

Theory review 20 (reader B, round 10) reported both of these. I reproduced each one in a scratch
worktree of 345544b6. Before reading review 20 I had drafted a pass, so both are holes my own probes
missed. I had seen the `/proc` test in the code but judged it out of ordinary use, wrongly.

**M1 (blocking). `trace` drops every read under `/proc/<digits>/`, not only reads of the unit's own
processes.** The test `p.startswith("/proc/self/") or p.startswith("/proc/") and
p.split("/")[2].isdigit()` matches any process's entry, but note 114 §3 leaves out only the unit's own
state.

Probe: the unit returns `/proc/<pid>/oom_score_adj` of a `sleep` started outside it, and gets `"0"`.
The value is then set to 500, and `kept` answers True.

The tracer's per-process logs name the unit's own pids. Dropping only those, and treating any other
pid's entry as kernel state compared by content, closes it.

**M2 (blocking). A write call's outcome is a read, and `syscalls` drops write calls.** `mkdir`
answers whether the path already existed. `unlink`, `rmdir`, `rename` and `link` answer whether it was
there.

Probe: the unit returns `{"first": True}` when `os.mkdir("flag")` succeeds, and `{"first": False}` on
`FileExistsError`. With `flag` present, the traced record is `False`. Then `flag` is removed, and `kept`
answers True, while a fresh run gives `True`.

`try: os.mkdir(d) except FileExistsError` is an ordinary idiom (W1). Recording each write call's
outcome as the path's prior kind closes it: a success of `mkdir` or an exclusive create means
missing, `EEXIST` means present, a success of `unlink` means present. That excludes paths the unit
made itself.

Neither occurs in grade 4's units. They read no `/proc` entry and make no write call outside the
pool's own semaphores: `prove.py`'s `mkdir` and `rank.py`'s `unlink` are in the main loops. So the
records in the cost table below are sound, and no grade 4 record is affected.

## Cost (asked for by the coordinator)

These are grade 4 families on this container's 4 processors. `certify()` was called directly in one
process, and `resume.compute` ran under strace in pipeline mode. Both used the same arguments as
`certify.py`'s main loop.

| Family | Instances | Direct | Traced | Overhead |
|---|---|---|---|---|
| `forms_compare` (run 1) | 53,618 | 20.6 s | 22.5 s | +1.9 s (+9 %) |
| `forms_compare` (run 2) | 53,618 | 20.7 s | 22.4 s | +1.7 s (+8 %) |
| `round_cards` | 311,040 | 277.9 s | 276.4 s | −1.5 s (noise) |

The overhead is a fixed cost of about 2 s per unit: the tracer, the fresh interpreter and the reading
of the call logs. It does not grow with the work, because the families compute in memory and make
few system calls. Across the roughly 98 certified families, it adds about 3 to 4 minutes to a full run
of about five hours. A kept unit costs one `kept` check, measured at 0.46 s for `forms_compare`.

**Records.** For both families, the traced record is byte-equal to the direct `certify()` record.
`round_cards`'s trace holds:

- 8 repository modules by AST;
- 107 files by content (the standard library, libpython and `resume.py` included);
- 4 folders read whole and 16 listings;
- 561 stat answers and 4 variables.

## Residuals (W9)

These are note 114 §5's, which hold as stated:

- nondeterminism, `/dev/urandom` included;
- `getenv` from C;
- stat fields other than kind used as data;
- kernel state, where `/proc` and `/sys` are compared by content but not bracketed.

Two more are outside ordinary use, and neither occurs in this repository's tools:

- A read through a descriptor the unit inherited, such as `sys.stdin` redirected from a file, makes no
  open call.
- `open_by_handle_at` takes no path, so strace's file class does not show it.

`verify.py --full` shows any of these, because it compares records.

## Owed: `verify.py --full`

This runs after the grade 4 certify and rank chain lands, against the records the chain wrote.
