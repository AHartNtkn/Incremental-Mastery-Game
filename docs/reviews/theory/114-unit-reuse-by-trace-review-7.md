# Theory review 7 of note 114: keeping a unit's result while what it used is unchanged (round 4, reader A)

- **Reviewer:** thread "Review note 114 round 1 (reviewer A)", reader A of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 7: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 8). It landed on main while I worked; I did
  not open it. Round 3's reviews (5, mine; 6, reader B) and pipeline review 30 were read for their
  findings, since round 4 answers them.
- **Reviewed:** [note 114](../../theory/114-unit-reuse-by-trace-resolution.md) at `1414d6f6` (the
  round 4 commit; whole note, with the diff from `4d2e7d52`) and its index row, and
  `procedure/resume.py` and `procedure/tests/test_pipeline.py` at that commit.
- **Checked against:** reviews 5 and 6 and pipeline review 30 (each finding's closure, §9); the
  interpreter these units run on (`/usr/local/lib/python3.13`); CLAUDE.md rules 2 and 12;
  `docs/workflow-correction.md` W9.
- **Method.** Reading, and
  [`114-unit-reuse-by-trace-review-7-check.py`](114-unit-reuse-by-trace-review-7-check.py) (same
  directory). It reruns my probes from reviews 1, 3 and 5 against `1414d6f6` and adds one. I also ran
  review 6's check script: all its probes, R3-1 and R3-2 included, now recompute.
  `test_pipeline.py`: 47 pass.

## Question

Does round 4 close round 3's findings? With `site` now run under the watch, is everything that start-up
reads and runs either in the trace or under a hypothesis?

## Verdict

**Not accepted.** One blocking finding and one editorial item.

- **Round 3 is closed as reported.**
  - Review 5 B1 = review 6 G1 = pipeline review 30 G1: the unit starts with `-S` and runs `site.main()`
    under the watch. My usercustomize probe and review 6's R3-1 recompute.
  - Review 6 G2: an import-system read is now one whose caller and caller's caller are importlib. R3-2
    recomputes.
  - The helper's whole code is now hashed, so a trace written by another helper is not held.
  - My earlier probes (reviews 1 and 3) still pass.
- **B1** is blocking: the start-up code `site` runs is now watched, but a start-up module that lives in
  the standard library's directory is still counted as standard library. Its content is not in the
  trace, and on this interpreter that module is not part of Python.
- **E1** is editorial: §9 says review 5 "reported nothing".

## Blocking finding

**B1. `sitecustomize.py` in the library directory is treated as part of the standard library, so its
content is not traced.**

- **What the note says.** §3, *the rest*: "the Python version, which stands for the standard
  library". The proof: `site` runs "as their first watched step, so the `.pth` files, `sitecustomize`
  and `usercustomize` it reads and runs … are steps of the run like any other." For each step, the
  proof needs its code to be "a function body recorded in T, or top-level code covered by a skeleton
  recorded in T", or standard-library code that the version fixes.
- **What the implementation does.** `resume.stdlib(p)` is true for any path under the interpreter's
  `stdlib` or `platstdlib` directory, except site- or dist-packages. `trace` skips code and file events
  for such paths. It also hashes an import outside the standard library by content only when
  `not stdlib(o)`.
- **This interpreter.** `/usr/local/lib/python3.13/sitecustomize.py` is, in its own docstring,
  "Added by the sandbox image's build; not part of python-build-standalone's Python". It installs a
  `sys.meta_path` finder for `zlib` and reads an environment variable. `resume.stdlib` returns `True`
  for it. Its content can change without `sys.version` changing.
- **Probe** (`test_new_sitecustomize_in_the_stdlib_directory_is_traced`, fails at `1414d6f6`). This
  probe does not edit the system file. A unit runs under the watch, and its trace holds `sitecustomize`
  only under `imports`, as a resolved path, and in neither `files` nor `code`. So a change to that file
  (an image rebuild, say) leaves every unit kept, although the code it runs at start-up (an import
  finder) can change any later import.
- **What would fix it.** Hash by content each start-up module `site` imports from a library directory
  (`sitecustomize`, `usercustomize`), and each `.pth` there. More generally, count a file under the
  library directory as standard library only when it belongs to the distribution. Otherwise the Python
  version does not stand for it, and §3 should say what does. Either way, this is the same class of gap
  as review 2 B6 (code outside the distribution kept by path only), in the one directory the B6 fix
  exempts.
- **Scope.** This touches every unit on this interpreter, grade 4's included, from their first traced
  run on. No trace is stored yet (`content/grade4/procedure/traces/` is absent on main at `2ba05b1e`),
  so nothing has been kept under R2.

## Editorial item

- **E1.** §9: "Round 3 failed on theory reviews 5 and 6 (review 5 reported nothing; review 6 found G1
  and G2)." Review 5 (`7fcc3118`) failed the round on B1, which is the same finding as review 6 G1,
  and its probe is the user-site case the round 4 tests cover. `resume.py`'s comment at the `-S` call
  already cites "note 114 review 5 B1". §9's sentence and its table should say so.

## Earlier rounds' findings

| Finding | Status at `1414d6f6` |
|---|---|
| Review 5 B1 = review 6 G1 (start-up code unwatched) | Closed for code `site` imports from outside the library directory; B1 above is what remains. |
| Review 6 G2 (module source read as data) | Closed (review 6's R3-2 recomputes). |
| Pipeline review 30 G1, G2 | Same changes as review 6 G1 and G2. |
| Reviews 1 to 4, pipeline reviews 28 and 29 | Still closed (my probes from reviews 1 and 3 pass; review 6's script runs every earlier probe soundly; tests 47 pass). |

## Live instances

None yet. B1 becomes live on this interpreter with the first traced run.
