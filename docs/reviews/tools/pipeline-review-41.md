# Tool review 41: pipeline (note 114 round 12)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** c2c6fcf1: `procedure/resume.py` (a write open without truncation is a read of the file,
hashed and bracketed; `pidfd_open`, `pidfd_getfd`, `process_vm_readv`, `ptrace` and
`open_by_handle_at` traced and untraced), `procedure/tests/test_pipeline.py`, note 114 H2 and §16.
Probed in a scratch worktree of c2c6fcf1, never on main.
**Governing:** note 114 §3 (*files*), §4 R2, §5, H2, §16; pipeline review 40 N1; theory reviews 21 B1
and 22 N1; workflow-correction.md W1, W8, W9
**Verdict:** fail (O1)

The tool's own tests pass: `test_pipeline.py`, 63 of 63. The round's two theory reviews had not been
filed when I recorded this.

## Review 40's N1 is closed

```
append   open("log", "a").tell(), then log grows from 3 to 10 bytes      kept: False (fresh: 10; was kept)
fstat    os.fstat of an O_WRONLY descriptor, then the file grows        kept: False
rw       open("log2", "r+").read(), then the file grows                 kept: False
amiss    append to a missing file, returning tell()                     untraced (it wrote the file)
aself    append to an existing file, returning tell(), then writing      untraced (it wrote the file)
trunc    open("out.txt", "w")                                           kept (truncating write left out)
pidfd    os.pidfd_open of another process                               untraced
vm       process_vm_readv                                               untraced ("a process_vm_readv call")
```

## Earlier probes, rerun on c2c6fcf1

```
glob_nested (L1, target file -> folder), glob_literal (L1, file created)    recomputed each
mkdir (M2): flag present, then removed                                      untraced
proc (M1): another process's /proc entry                                    untraced
fork  F1 / F2 / worker / G2 / H1 / pth-env                                  recomputed each
spawn                                                                       untraced (exec, chdir)
fork  base, reset, a comment appended to the unit's module                  kept
disk  shutil.disk_usage (statfs)                                            untraced
xattr os.getxattr                                                           untraced
```

**Grade 4, end to end.** `forms_compare` under the watch took 22.6 s. Its record is equal to a direct
`certify()` call, it stays traced, and it is then kept.

## Finding

**O1 (blocking). H2 says every descriptor call the tracer does not show is safe because of where
its descriptor came from: for an open the tracer saw, "every answer that is a function of its
content (bytes, size) is fixed". A lock query on that descriptor answers something that is not a
function of the content: whether another process holds a lock on the file.**

`flock` and `fcntl` are not in the tracer's filter, so the answer is neither recorded nor makes the
unit untraced. This is the same class as N1: a descriptor call that answers outside state.

**Probe.** `lk` holds `k`. The unit opens it for reading and returns whether
`fcntl.flock(f, LOCK_SH | LOCK_NB)` succeeds. The traced record is `{"free": true}`, and the trace
holds `lk` by content. Another process then takes `LOCK_EX` on `lk`. `kept` answers True, while a
fresh run gives `{"free": false}`.

A non-blocking lock attempt with a fallback is an ordinary standard-library idiom (W1): it is used for
pidfiles and single-run guards, by `filelock`'s timeout, and by `sqlite3`'s busy error. The same gap
covers `fcntl`'s `F_GETLK`, `F_SETLK` and `F_OFD_*` commands, and `lockf` with `LOCK_NB`. `fstatvfs` is a
related case. It answers free space through a traced descriptor and was kept in the probe, while
`os.statvfs` and `shutil.disk_usage` on a path are untraced. A blocking lock (`LOCK_EX`, `F_SETLKW`)
answers nothing, because it only waits.

No grade 4 unit is affected. The one lock in grade 4's tools is a blocking `flock` in `extend.py`,
which is not a unit.

**What closes it.** Add `flock`, `fcntl` and `fstatfs` to the tracer. Make a non-blocking lock call,
a lock query, and `fstatfs` untraced, and leave the blocking forms and `fcntl`'s descriptor-flag
commands alone. H2 should then list locks with the calls it names. Alternatively, derive in §5 why
lock state is nondeterminism, and say so in H2. But a lock left held by a stopped process is not a
race, so that argument would have to cover it.

## Residuals (W9)

These are note 114 §5's, which hold as stated:

- nondeterminism;
- `getenv` from C;
- stat fields other than kind and size used as data;
- kernel tunables under `/proc/sys` and `/sys`;
- a read through an inherited descriptor.

System V shared memory, semaphores and message queues (`shmget`, `semctl`, `msgrcv`) are outside the
file system and are not traced. The standard library has no binding for them: `multiprocessing`'s
shared memory is POSIX, under `/dev/shm`, which is traced. They are outside ordinary use, and H2 should
name them as a residual.

## Owed: `verify.py --full`

This runs after the grade 4 certify and rank chain lands, against the records it wrote.
