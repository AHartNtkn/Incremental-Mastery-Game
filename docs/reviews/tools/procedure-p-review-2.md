# Tool review 2: procedure-p

**Reviewer:** Review the pipeline and records tools (W8; a different thread from the builder)
**Reviewed:** 168509c ("Procedure P answers tool review 1") and 3314d47 (ownership of the kernel files)
**Verdict:** pass

## What was checked

| Review 1 finding | Fix | How I checked it | Result |
|---|---|---|---|
| F1: a port finding empties `domain()` and skips every trace replay | `domain()` stops only on its own missing-file findings | Book I check: 3 findings (ports, split, anchors), down from 37, with no "names no family" findings. Old check.py and construct.py were put back in a scratch copy and the new test was run against them | Fixed. `test_port_finding_keeps_the_rest_of_the_check` fails on the old code and passes on the new |
| F2: subjects not migrated (W10) | Stated in the decision as a residual; the subjects' productions files belong to their builders | Grade 4's own builder declared port sorts (4bbacc3), and its translate-stage check now has 0 port findings. Book I's check refuses, listing every missing sort in one finding that names the form to write | Accepted. The tool refuses unmigrated work, so the wrong thing is still hard. The Book I migration is for its builder |
| F3: bad cuts accepted on unbounded ranges | Cuts must satisfy lo < cut <= hi; a range with no least value is refused | On `[1, None]`, cuts 0 and 1 are refused and 2 and [2, 5] give covering, disjoint cells. A cut at hi gives the one-value cell [hi, hi]. A range with no lower bound is refused | Fixed. The builder's reading (a cut at hi is allowed) is correct: a cut starts a cell, so hi is a legitimate start. My review-1 wording ("≥ hi") was wrong on that point |
| F4: `joint_best` with no rules raises; merges admit unknown roles; PIPELINE_STAGE can be spoofed | `default=0` in the score; merges need choose or scope roles; spoofing stated as a residual (W9) | `test_no_rules` and `test_merge_needs_choose_or_scope_roles` both fail on the old code. `verify.py` still reports outputs run outside the pipeline | Fixed, and the residual is stated |
| F5: kernel files with no owning tool | 3314d47: the pipeline tool owns the hooks, gate, CI workflow and registry; procedure-p owns test_guard.py | owners.json read | Fixed |

Each fix has a decision entry whose Licenses line names the changed kernel files. All 142 procedure tests pass. `verify.py` reports 0 errors.

## Residuals (accepted, stated in the decision)

- `PIPELINE_STAGE` can be set by hand. The guard's early refusal can be bypassed, but `verify.py` still catches the unrecorded output.
- Book I's productions have no SORTS until its builder writes them. Its check refuses until then.
