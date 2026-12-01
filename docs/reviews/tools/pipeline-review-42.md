# Tool review 42: pipeline (note 114 round 13)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** ca19da57: `procedure/resume.py` (every call on a descriptor traced and allowed by class
in `DESC_CALLS`, `fcntl` and `ioctl` by command; network and System V IPC calls traced; the unit's
input `/dev/null` and its output through the tool's own pipes; every opened file in *files*; files
the unit made bracketed), `procedure/tests/test_pipeline.py`, note 114 H2, H5 and §5. Probed in a
scratch worktree of ca19da57, never on main.
**Governing:** note 114 §3, §4 R2, §5, H2, H5; pipeline review 41 O1; theory reviews 25 and 26;
workflow-correction.md W1, W8, W9
**Verdict:** fail (P1, P2: theory review 25 B1 and review 26 Q1, both reproduced here)

The tool's own tests pass: `test_pipeline.py`, 65 of 65. I read both of the round's theory reviews
before recording this one.

## Review 41's O1 is closed

```
flock     flock(LOCK_SH | LOCK_NB) on a file the unit opened       untraced ("a flock call")
lockf     lockf(LOCK_SH | LOCK_NB)                                  untraced ("a fcntl F_SETLK")
getlk     fcntl F_GETLK, F_OFD_GETLK                                untraced
lease     fcntl F_GETLEASE                                          untraced
fsvfs     os.fstatvfs                                               untraced ("a fstatfs call")
fionread  ioctl FIONREAD                                            untraced
select    select on a file                                          untraced ("a pselect6 call")
asyncio   asyncio.run (its socketpair)                              untraced
getfl     fcntl F_GETFL, then a read                                kept; recomputed once the file changes
stdin     sys.stdin.read()                                          kept ('' from /dev/null)
big       a listing of 3,000 names                                  kept; recomputed once a name is added
```

## Earlier probes, rerun on ca19da57

```
append, fstat (N1)       kept, then recomputed once the file grows
trunc                    untraced (the unit wrote the file it opened)
mkdir (M2), proc (M1)    untraced
glob_nested, glob_literal (L1)                     recomputed after each change
fork  F1 / F2 / worker / G2 / H1 / pth-env          recomputed each
spawn                                              untraced (exec, chdir)
fork  base, reset, a comment appended              kept
pidfd                                              untraced
```

**Grade 4, end to end.** `forms_compare` under the watch took 30.8 s. Its record is equal to a direct
`certify()` call, it stays traced (107 files, 8 modules by AST), and it is then kept in 0.33 s. A
comment appended to `chart.py` keeps it. A change inside a definition it used makes it recompute.

## Findings

Both readers of round 13 failed the note. I reproduced each finding in a scratch worktree of
ca19da57.

**P1 (blocking; theory review 25 B1). `lseek` is allowed on a file for any `whence`, but `SEEK_HOLE`
and `SEEK_DATA` answer where the file system holds blocks. That is not a function of the bytes the
trace hashes.**

Probe: `sp.bin` is 4,096 bytes of `a`, a gap, then `b` at 1 MiB, so it is sparse. The unit returns
`os.lseek(fd, 0, SEEK_HOLE)` and gets 4096. Then the same bytes are written out densely to a new
file, which replaces `sp.bin`. The hash is unchanged, so `kept` answers True, while a fresh call gives
1048577. Review 25 notes that no grade 4 tool seeks this way.

**P2 (blocking; theory review 26 Q1). The tracer's filter is a list of strace's classes. A call
outside them is neither shown nor refused, and some such calls answer live system state.**

- `uname`: under `unshare -u`, the unit returns the host name and gets `probe-a`. The host name
  becomes `probe-b`, and `kept` answers True.
- `sysinfo`: the unit returns whether `os.sysconf("SC_AVPHYS_PAGES")` is over a threshold and gets
  True. Another process then takes 400 MB, and `kept` answers True while a fresh call gives False.
- My own probe adds `sched_getaffinity`. A unit returns `len(os.sched_getaffinity(0))` and gets 4. Run
  under `taskset -c 0`, it is kept, while a fresh call gives 1. §5 lists inherited state "such as
  resource limits", which arguably covers affinity. It does not cover the host name or free memory.

No grade 4 unit reads any of these: its tools seek only with `SEEK_SET`, `SEEK_CUR` and `SEEK_END`,
and call no `uname`, `sysinfo` or affinity function in a unit. So no grade 4 record is affected.

**What closes them.** For P1, read `lseek`'s third argument, as `fcntl` and `ioctl` commands already
are, and make any `whence` other than `SEEK_SET`, `SEEK_CUR` and `SEEK_END` untraced. For P2, trace
every call, or every call except a named list that answers only about the process itself or the
clock. Then allow by name only what the model names, so that H2's list is finite and stated rather
than strace's. Review 26 gives both routes. If P2 is instead taken as a residual, §5 must name each
call and why it is outside ordinary use.

## Residuals (W9)

These are note 114 §5's:

- nondeterminism;
- `getenv` from C;
- stat fields other than kind and size used as data;
- kernel tunables under `/proc/sys` and `/sys`;
- inherited process state other than descriptors;
- memory shared with another process outside a file the trace holds (H5).

## Owed: `verify.py --full`

This runs after the grade 4 certify and rank chain lands, against the records it wrote.
