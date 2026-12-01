# Tool review 34: pipeline (unit reuse by trace, note 114 round 7)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** ed004f58: `procedure/resume.py` (an lstat recorded as one and checked by `lkind`, each
`readlink` target recorded and checked by `link_target`), `procedure/tests/test_pipeline.py`; probed in
a scratch worktree of ed004f58, never on main
**Governing:** note 114 §3 (the trace: "each directory listed and its listing", "each path stat'ed and
the kind it had"), §4 R2, §5; theory review 11 B1; pipeline review 33; workflow-correction.md W1, W8,
W9
**Verdict:** fail (J1: a listing does not record what a directory entry's own kind tests return)

The tool's own tests pass: `test_pipeline.py`, 53 of 53.

## Theory review 11's B1 is closed

There are three cases, and each is checked by the same call that recorded it:

- An `lstat` (or `stat(…, follow_symlinks=False)`) is recorded under `lstats` with the path's own kind,
  `link` included, and checked by `lstat`.
- A `stat` is recorded and checked with the link followed.
- A `readlink` is recorded with its target and checked by `readlink`.

So an unchanged link is kept, and a link retargeted to another file recomputes the unit. The new test
covers both, and the round-6 helper fails it.

## Finding

**J1 (blocking). `listing()` hashes each entry as `(name, is_dir())`, but a `DirEntry`'s other kind
tests answer from the same listing call, with no stat that the watch sees.** `DirEntry.is_file()`,
`is_symlink()`, and `is_dir(follow_symlinks=False)` answer from the entry's `d_type`, or from an
internal stat that bypasses the `os.stat` wrapper. Their answers are a read of the listing that the
trace does not record.

- **Probe 1.** The unit returns `[e.name for e in os.scandir("data") if e.is_file()]`, which gives
  `['g.txt']`. Then `data/g.txt` is replaced by a link to a missing file. `kept` answers True, while a
  fresh compute gives `[]`.
- **Probe 2.** The unit returns the names of the links in `data/` (`e.is_symlink()`), which gives
  `[]`. Then the folder `data/sub` is replaced by a link to a folder with the same contents. `kept`
  answers True, while a fresh compute gives `['sub']`. (`os.walk` over the same change recomputed,
  through its other reads.)

Probe 1 needs no link. A regular file that becomes any non-regular entry has the same effect.
Filtering a listing with `entry.is_file()` is an ordinary idiom: `resume.whole_dir` uses it itself.
So this is reached by ordinary use (W1). Grade 4's tools list folders only through `Path.glob("*.json")`
and `glob.glob`, which match names and do not test kinds. So no grade 4 record is affected.

**What closes it.** Record each entry's own kind and its followed kind in the listing, for example
`(name, lstat kind, stat kind)`. Then every answer a `DirEntry` can give is a function of the recorded
listing. `holds` then recomputes the listing the same way.

## Effect on the grade 4 run

`_format` hashes all of `resume.py`, so J1's fix, like this round's, invalidates traces written before
it. No grade 4 record is wrong because of J1.

## Owed: `verify.py --full`

This is owed after the grade 4 certify and rank chain lands under a helper that passes review.
