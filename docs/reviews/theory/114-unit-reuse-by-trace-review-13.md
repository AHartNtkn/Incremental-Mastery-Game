# Theory review 13 of note 114: keeping a unit's result while what it used is unchanged (round 7, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 13: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 14). I did not look for it before recording
  this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `ed004f58` (the
  round 7 commit, whole note, with the diff from `f0a4a560`) and its index row, and
  `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** review 11 (mine) and §12's table; CPython 3.13's `posixpath.realpath`,
  `pathlib` and `os.walk`; CLAUDE.md rules 2 and 12; `docs/workflow-correction.md` W9.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-13-check.py`](114-unit-reuse-by-trace-review-13-check.py) (same
  directory). It reruns my probes from reviews 1, 3, 5, 7, 9 and 11 against `ed004f58`. Review 11's
  link probe now also asserts that a retargeted link gives the new target's content. It adds one probe
  of link kinds seen through a listing. `test_pipeline.py`: 53 pass.

## Question

Does round 7 close review 11 B1 without opening the unsound case that review named (a link retargeted
to another existing file)? Do §2's recomputation claims and §3's reads match the code?

## Verdict

**Pass.** No finding.

- **Review 11 B1 is closed.**
  - An `lstat`, or a `stat` with `follow_symlinks=False`, is recorded under `lstats` with the path's own
    kind (`link` included) and checked by `lkind`, which is `lstat` again.
  - A `stat` is recorded under `stats` and checked by `kind`.
  - Each `os.readlink` is recorded under `links` with its target and checked by `link_target`.
  - `posixpath.realpath` (used by `Path.resolve()` and `os.path.realpath`) and `os.path.islink` reach
    `os.lstat` and `os.readlink` through the module attribute at each call, so the wrappers see them.
  - Probe `test_r6_b1`: with nothing changed, the unit is kept. With the link retargeted to `b.json`,
    it recomputes and gives `"b"`.
- **No new hole found.**
  - New probe `test_new_walk_into_a_folder_that_becomes_a_link`: a folder replaced by a link to an
    equal folder. `os.walk` then stops descending into it. The unit recomputes and gives the new
    result.
  - My probes from reviews 1, 3, 5, 7 and 9 still pass.
- **§2** now lists the two further over-recomputations this costs, a retargeted link and a changed
  own or followed kind. Each recomputes once.
- **§3, H2 and §12** state what the code does.

## Earlier rounds' findings

| Finding | Status at `ed004f58` |
|---|---|
| Review 11 B1 (lstat recorded by kind of the link, checked by `stat`) | Closed (probe `test_r6_b1`: unchanged kept, retargeted recomputes). |
| Reviews 1, 3, 5, 7 and 9 (my probes) | Still closed. |

## Live instances

None.
