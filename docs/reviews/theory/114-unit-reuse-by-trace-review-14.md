# Theory review 14 of note 114: keeping a unit's result while what it used is unchanged (round 7, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 14: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 13), or of round 6 (review 11). I did not
  look for either before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `ed004f58` (the
  latest commit touching it), with what that commit changed in `procedure/resume.py`.
- **Checked against:** the §12 closure table and note 114 §2 to §4 as they stand.
- **Method.**
  - [`114-unit-reuse-by-trace-review-14-check.py`](114-unit-reuse-by-trace-review-14-check.py) is
    review 12's probe script with two probes added. The unit returns
    `basename(realpath("ln"))` for a relative link `ln → a.txt`, and `islink("ln2")` for a plain
    file. It writes nothing in the repo. Python 3.13.18.
  - `procedure/tests/test_pipeline.py` run: 53 pass.

## Question

Does round 7 record what a unit reads through a symbolic link, by `lstat` and `readlink`, so that a
kept unit equals a fresh compute? Does an unchanged link still keep the unit? Does the text state
the rule as implemented?

## Verdict

**Fail.** One editorial item; no blocking finding.

```
control, B1 .. B4b, R2-1 .. R6-2, R4-1                         all sound
R7-1: a symbolic link resolved by realpath is retargeted        KEPT -> COMPUTED  sound
R7-2: a plain file tested by islink becomes a link              KEPT -> COMPUTED  sound
```

- **The change is sound.**
  - `os.path.realpath` and `os.path.islink` reach `os.lstat` and `os.readlink` through the `os`
    module, so both go through the wrappers.
  - An `lstat` (or a `stat` with `follow_symlinks=False`) is recorded under `lstats` and compared
    by `lkind`. A `readlink` is recorded under `links` and compared by `link_target`.
  - Each probe's unchanged rerun is kept (the "unchanged rerun" column), so the round 6 defect of
    recomputing on every run is gone. Each probe's change recomputes.
  - A link retargeted to another existing file keeps its kind, so it is caught by the target, as
    §12 says.
- **§2's over-recomputation.** The two added cases (a retargeted link, and a change of kind to an
  equal file) are what the new items cost, and each recomputes once. That matches the probes.
- **Earlier rounds.** Every probe from reviews 2 to 12 is sound.

## Editorial item

- **E1.** §4 R2, under `compute`, still says the wrappers report "`os.stat` and `os.lstat` with the
  kind found, `os.environ` reads, and `_posixsubprocess.fork_exec`". Round 7 adds an `os.readlink`
  wrapper that records the target, and records an `lstat` by the link's own kind. §3 and H2 describe
  this, but the rule's list of what is watched does not. Add `os.readlink` with its target, and say
  that `lstat`, and `stat` with `follow_symlinks=False`, record the path's own kind.

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run.
