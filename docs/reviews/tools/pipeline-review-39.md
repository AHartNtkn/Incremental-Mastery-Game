# Tool review 39: pipeline (unit reuse by trace, note 114 round 11)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 6284e1c9 (and 0dfcc276, which changes only note 114 §5's overhead wording):
`procedure/resume.py` (`/proc` and write calls denied by default, the `writes` item checked by
`writable`, every opened file required to resolve to the name the tracer showed),
`procedure/tests/test_pipeline.py`. Probed in a scratch worktree of 6284e1c9, never on main.
**Governing:** note 114 §3, §4 R2, §5; pipeline review 38 M1–M2; workflow-correction.md W1, W8, W9
**Verdict:** pass (soundness); `verify.py --full` owed after the grade 4 chain lands

The tool's own tests pass: `test_pipeline.py`, 62 of 62.

## Review 38's M1 and M2 are closed

```
proc         another process's /proc/<pid>/oom_score_adj     untraced (review 38 M1, was kept)
self         the unit's own /proc/self/maps                  kept (the one read left out)
mkdir        mkdir found the folder existing (EEXIST)        untraced: "a failed mkdir call" (M2, was kept)
mkdir_new    mkdir and rmdir of a name the unit made          kept; recomputed once the name is taken
```

- A write call that fails tells of a state no item names, so the unit is untraced.
- A name the unit makes is recorded under `writes` as `new`. `writable` checks the name is still free
  and its folder still writable.
- Changing or removing a name is accepted only for a name the unit made in the same run.
- Under `/proc`, only the unit's own `maps` and `stat` are left out. Any other read there, or through
  a link into it (`/dev/stdin`, `/dev/fd`, `/proc/self/root`), makes the unit untraced, because every
  opened file must resolve to the tracer's `-y` name.

## Earlier probes, rerun on 6284e1c9

```
glob_nested, glob_literal (L1), entry, isfile (J1), util (I1)   each recomputed after its change
fork  F1 / F2 / worker / G2 / H1 / pth-env                       recomputed each
spawn                                                            untraced (exec, chdir)
fork  base, reset, a comment appended to the tool module         kept
```

**Grade 4, end to end.** `forms_compare` under the watch took 22.5 s. Its record is byte-equal to a
direct `certify()` call (20.6 s), it stays traced (the pool's semaphores in `/dev/shm` are names it
makes and removes), and it is then kept in 0.39 s.

## Note (not a finding)

A unit that writes files inside a `tempfile.TemporaryDirectory()` is written untraced: "a unlinkat
of a name the unit did not make". A plain `open(p, "w")` creates the file without `O_EXCL`, so it is
not recorded as made, and the folder's clean-up then removes it.

That is over-recomputation, never a stale keep. No grade 4 unit uses `tempfile`. If a tool comes to
need this, recording a successful `O_CREAT` open of a missing name as made, which `stats` can show,
would keep it.

## Residuals (W9)

These are note 114 §5's:

- nondeterminism;
- `getenv` from C;
- stat fields other than kind used as data;
- kernel tunables under `/proc/sys` and `/sys`, compared by content but not bracketed;
- a read through an inherited descriptor (standard input).

`verify.py --full` shows any of these, because it compares records.

## Owed: `verify.py --full`

This runs after the grade 4 certify and rank chain lands, against the records it wrote.
