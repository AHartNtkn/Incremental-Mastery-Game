# Theory review 16 of note 114: keeping a unit's result while what it used is unchanged (round 8, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 16: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 15). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `e9859291` (the
  latest commit touching it), with what that commit changed in `procedure/resume.py`.
- **Checked against:** my review 14 (round 7), the §13 closure table, and note 114 §3 and §4 R2 as
  they stand.
- **Method.**
  - [`114-unit-reuse-by-trace-review-16-check.py`](114-unit-reuse-by-trace-review-16-check.py) is
    review 14's probe script with one probe added, R8-1, which runs first. It writes nothing in the
    repo. Python 3.13.18.
  - `procedure/tests/test_pipeline.py` run: 54 pass.

## Question

Is review 14 E1 addressed? Now that a listing records each entry's followed kind, is that kind
protected the way R2 protects every other traced item: a change made while the unit runs
leaves the record untraced?

## Verdict

**Fail.** One blocking finding. Review 14 E1 is closed, and every earlier probe is sound.

```
R8-1: a listed link target changes kind during the run   first: COMPUTED  next: KEPT  STALE  kept [l, True], now [l, False]
control, B1 .. B4b, R2-1 .. R7-2, R4-1                      all sound
```

- **Review 14 E1 is closed.** §4 R2 now lists `os.readlink` with its target, `os.lstat` and
  `stat(follow_symlinks=False)` with the path's own kind, and `os.stat` with the followed kind.
- **J1 (pipeline review 34).** `listing` now hashes each entry's name, its own kind and its
  followed kind. That covers every answer a `DirEntry` gives from the listing.

## Blocking finding

**K1. R2 writes a record untraced when "a traced file, a fully read directory or a listed
directory has a ctime after the unit started". A listed entry's followed kind is the kind of the
link's target. That target can lie outside the listed directory, and the ctime check does not
cover it. The listing's hash is computed after the run, so a target that changes kind while the
unit runs is recorded with its new kind. The unit read the old one. The next run sees the new kind,
equal to the trace, and keeps a record computed from the old.**

- **Probe R8-1.**
  - `d/l` is a link to `../x`, and `x` is a file.
  - The unit records `[(e.name, e.is_file()) for e in os.scandir("d")]`, then replaces `x` with a
    folder. Here the unit makes the change itself. Another process could make it, as R2's
    changed-during-run rule assumes.
  - The run writes a trace, and the next `kept` holds it: the record says `l` is a file, while a
    fresh listing says it is not.
  - The listed folder `d` is untouched, so its ctime does not move.
- **Why only the target.** A file opened through a link is covered, because the ctime check's
  `os.stat` follows the link to the target. A listing's entries are not stat'ed in that check.
  This gap existed before round 8, through `is_dir()`, and round 8's followed kind widens it to
  `is_file()`.
- **What closes it.** Add the target of every listed entry that is a link to the ctime check, the
  same `os.stat` that follows the link. Or record the listing as the unit saw it, at the listing,
  as `stats` already records the kind the unit saw.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run.
