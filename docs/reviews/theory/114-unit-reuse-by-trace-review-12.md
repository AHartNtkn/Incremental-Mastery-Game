# Theory review 12 of note 114: keeping a unit's result while what it used is unchanged (round 6, reader B)

- **Reviewer:** thread "Review note 114 round 1 (reviewer B)", reader B of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 12: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round (review 11). I did not look for it before recording this.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `f0a4a560` (the
  latest commit touching it), with what that commit changed in `procedure/resume.py`.
- **Checked against:** my review 10 (round 5), the §11 closure table, and note 114 §3 to §5 as they
  stand. I also read the 3.13 `FileFinder.find_spec`, `path_hook_for_FileFinder` and
  `PathFinder.invalidate_caches` for what a folder search reads.
- **Method.**
  - [`114-unit-reuse-by-trace-review-12-check.py`](114-unit-reuse-by-trace-review-12-check.py) is
    review 10's probe script with two probes added. In both, the earlier path entry `first/` is
    missing when the unit first runs. It writes nothing in the repo. Python 3.13.18.
  - `procedure/tests/test_pipeline.py` run: 52 pass.

## Question

Is round 5's finding closed? Does recording each folder search's candidate kinds, together with
the finders' stats, record everything a name resolution reads, whatever the route?

## Verdict

**Pass.** No finding.

```
control, B1 .. B4b, R2-1 .. R3-2, R4-1                                     all sound
R5-1: a module newly shadows one importlib.util.find_spec resolved          KEPT -> COMPUTED  sound
R6-1: a path entry absent at first appears, holding an imported module      KEPT -> COMPUTED  sound
R6-2: the same for importlib.util.find_spec                                 KEPT -> COMPUTED  sound
```

- **Review 10 I1 is closed.**
  - The record no longer depends on which binding of `_find_spec` a caller holds.
    `PathFinder.find_spec` and `FileFinder.find_spec` are replaced on their classes, and every
    finder reaches them by attribute lookup. `_path_stat` is looked up by global name in
    `_bootstrap_external` by `_path_isfile`, `_path_isdir` and the finders.
  - Probe R5-1 recomputes.
- **A folder search's result is a function of what is recorded.** `FileFinder.find_spec` answers
  from three things:
  - the folder's mtime, a `_path_stat` that is recorded;
  - the cached presence of the name as a folder and with each loader suffix, which are the
    recorded candidates;
  - the `_path_isfile` and `_path_isdir` checks of the package's `__init__` files and of the
    candidates, which are recorded stats.

  A cache that is stale within one mtime tick records the kinds the search saw. A later run that
  sees the file then differs and recomputes, so that race is sound too.
- **Path entries.** A path entry missing at the first run is rejected by the FileFinder hook
  through `_path_isdir`, which records it as missing. `invalidate_caches` at the start of the
  watch drops `None` entries from `sys.path_importer_cache`, so the hook runs again under the
  watch. Probes R6-1 and R6-2 recompute.
- **Listings left out.** A listing is left out only when `_fill_cache` is called by
  `FileFinder.find_spec` from the wrapper. `pkgutil.iter_modules` and other direct listings are
  recorded as listings.
- **The text.** §3 and §4 now name what is wrapped and why no earlier binding bypasses it, and the
  §11 table matches the commit.

## Earlier rounds' findings

| Findings | Status at `f0a4a560` |
|---|---|
| Review 2 B1–B6, review 4 F1–F3, review 6 G1–G2, review 8 H1–H2 | Closed. Every probe is sound, as above. Review 2's spawn probe stops at its own assertion by design: such a unit is recomputed on every run. |
| Review 10 I1 | Closed, as above. |

## Not checked here

`verify.py --full` and §6's measurement on stored work need a grade 4 run.
