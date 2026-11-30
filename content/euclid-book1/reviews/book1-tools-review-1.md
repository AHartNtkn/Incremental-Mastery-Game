# Tool review: `book1-tools` (review 1)

**Verdict: fail**, on one finding (B1). B2 and B3 are minor.

- **B1.** The tool's own test suite has failed since `945cb974`, and
  nothing on the path runs it.
- **The rest holds.** The trace and split-anchor stages reproduce byte for
  byte. Their declared inputs are complete. The step builder refuses what
  it should.

This review sits beside the content because it names a Book I family and
production (CLAUDE.md rule 10).

- **Reviewer:** "Review the item, gates and graph tools", assigned by the
  coordinator on 2026-11-30. This is the first review of the tool.
  **Builder:** "Build teaching interfaces for each skill".
- **Reviewed:** main at `f8cb881d`.
  - The files: `tools/*.py`, `productions.py` and `pipeline.json` under
    `content/euclid-book1/procedure/`.
  - The stages owned: `trace` (`tools/solve.py`, which calls
    `tools/menus.py`) and `split-anchor` (`tools/anchors.py`).
  - `translate.py`, `record.py` and `sweep.py` are in this tool's files,
    but their stages are reviewed under `book1-translate` and
    `procedure-p`, so this review covers them only as inputs.
- **Against:**
  - note 15 §7.16 rules 1–3 and 8–12;
  - notes 51–65 (owners.json "governs");
  - note 56 (construct, don't check) and note 66 (tools are the write
    path);
  - workflow-correction W1–W11.
- **Method:**
  - `git archive` of HEAD into a scratch tree, with both stages rerun
    there;
  - probes of `trace.Trace`;
  - the tool's own test suite at HEAD and at earlier commits.

  Nothing in the repository was written except this review.

## What holds

- **Reproduction.** `tools/solve.py` writes 34 bank problems and computes
  their menus. Then `tools/anchors.py` reports 165 atoms, 41 anchored by
  sampled problems and 124 anchors written. Every tracked output is
  byte-identical to the stored one: 158 bank files, `split.json`,
  `anchors.json` and `anchor_families.json`. `pipeline.py status` shows
  both stages current.
- **Declared inputs.**
  - `solve.py` reads `domain/families.json` and `tools/bank_params.json`.
    It imports `trace.py`, which loads `productions.py`, and `menus.py`.
  - `anchors.py` reads the bank and imports `trace.py` and
    `/procedure/construct.py`.

  All of these are declared in `pipeline.json`.
- **The step builder** (note 15 §7.16 rules 1–3; note 56).
  - 71 of the 88 productions compute their result from the inputs (`run`),
    so a solver cannot state another. Probed: a join given a stated wrong
    result stores the computed one.
  - 11 check a stated result. 6 offer readings and refuse unless exactly
    one is kept.
  - Probed refusals: a join of an already drawn segment; the wrong arity.
  - The numeric guard refuses a stated fact that is false in the figure,
    outside suppositions (note 51).
  - A reading within the margin raises (note 64 J6).
  - The method decision's check accepts any named method, and `_record`
    asserts that the result is among the options. On the bank, the
    options of all 18 sampled method decisions are exactly that problem's
    stored methods, and each result is its trace's own method.
- **The owed changes in owners.json are done.**
  - All 199 ranges in `domain/families.json` are declared real; none
    lacks `"real": true`.
  - `translate.py` writes `free_commits` and takes e over required commits
    (`d4669f07`).
  - `anchors.py` writes points in sorted order: the rerun is
    byte-identical.
  - `anchors.py` no longer writes `domain/families.json`.

## Findings

**B1. `tools/test_menus.py` fails 1 of 35 at HEAD, and has done since
`945cb974`. Nothing on the path runs it (W2, workflow-correction step 3,
"run its tests").**

- `test_a_reading_through_a_known_line` pins two parameter sets of
  `bisect_parallelogram_from_point` as inside the box: "a parallelogram
  whose centre is near its long sides, but whose corners pass the angle
  stop, is kept". At HEAD the solver raises `OutsideBox` ("within the
  margin, and no declared relation holds it").
- **Bisected:**
  - 35 passed at `945cb974^`;
  - 1 failed at `945cb974` (2026-11-29, "a named figure whose centre the
    methods construct is read at half the bend"), at `207e71d3`, and at
    HEAD.
- That change reads the named figure's corners at half the bend. That is
  what refuses angles of 1.56° and 1.77°, so the change appears to intend
  this refusal. If so, the test is stale. If not, the change shrank Θ
  past what the test guards. Either way, the suite and the productions
  disagree.
- Nothing caught it. `test_menus.py` is not in CI
  (`.github/workflows/verify.yml` runs `procedure/tests` and
  `game/tools`), not in `kernel.json`, and not run by any stage.
- **For a pass:**
  - bring the test and the productions into agreement, under the decision
    that licenses the reading;
  - put the suite on the path (CI, or the trace stage), so that the next
    change to `productions.py` runs it.

**B2 (minor, note 56 "a construction refuses bad inputs"). `solve.py`
skips a family with no solver and still exits 0.**

- `main()` prints "no solver yet" and continues. It does not delete an
  older bank file for that problem. A missing solver would therefore leave
  a stale or absent problem while the stage reports success.
- No family is in that state now: all 34 of `bank_params.json` are
  written. The defect is in the refusal path.
- **For a pass:** refuse, and write nothing, when a sampled problem has no
  solver.

**B3 (minor, W-records). The owners.json note for `book1-tools` still
lists the four owed changes above as owed.** It also still says
split-anchor "refuses until anchors.py stops writing
domain/families.json". All four are done.

## For a pass

1. **B1:** `test_menus.py` passing, and run on the path.
2. **B2:** a missing solver refused.
3. **B3:** the owners.json note brought up to date.
