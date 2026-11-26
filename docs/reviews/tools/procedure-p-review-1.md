# Tool review: `procedure-p` (review 1)

**Verdict: fail.** Reviewer: "Review the pipeline and records tools"
(owners.json). Builder: "Build tools that make right work easy". Reviewed
at `f46dcb5` (port sorts, note 69 §5) on main `8b7b95d`. Judged against
note 15 §7.3 (procedure P), §7.4 (A), §7.16, §7.17 items 1–2, §7.18 rules
11–12, note 56 §§1–2, note 69 §§4–5, the decision "Productions declare
their port sorts as data (note 69 §5)", and `workflow-correction.md` W3,
W5, W9 and W10. Files: `procedure/construct.py`, `check.py`, `guard.py` and
the tests. Own tests: 62 of 62 pass.

## What was checked and holds

- **The split (§7.3 step 3, §7.17 item 2).** Every step type of Σ_D is its
  own atom unless a merge is supplied. A merge needs at least two step
  types the bank uses, equal supports in the bank and a stopping
  certificate. It is refused when it includes an execution, inference or
  recognition. This is the conservative reading of "co-occurrence only
  proposes; a merge stands only with a certificate".
- **Anchors (§7.3 step 4).** Rows that isolate one unplaced atom are used
  first, in order of first use. A written anchor is refused unless its
  atoms are that atom plus atoms already placed. This matches the
  definition A(q_a) = {a} ∪ P.
- **Joint selection (§7.18 rule 11).** I checked the fast path of
  `joint_best` independently against `brute_best` on 5,000 random menus
  (one to three rules, zero to three families, infeasible candidates
  included). There were 0 mismatches.
- **B = G (note 43 Q1).** `signature` derives BASE from the gestures and
  refuses a different hand-written set.
- **Port grammar (note 69 §5).** `port_table` refuses undeclared sorts, a
  refinement without REFINE, `*` before the last token and an arity
  outside the signature's range. `fits` backtracks over repeated tokens.
- **The guard** checks only the stages before the running one, via
  `PIPELINE_STAGE` (`7b24117`, already read in pipeline review 3).
- Grade 4: `check.py` passes, and the commit reran its trace and check
  stages with 0 outputs changed.

## Findings

**F1 (blocking). A port-declaration failure switches off the rest of the
check.** `Checker.run` now calls `port_table` before `domain()`.
`domain()` returns `{}` whenever `self.errors` is non-empty, a test meant
for its own missing-file findings. So any port finding empties the
families. Every bank problem then fails with "names no family of the
domain" and is skipped, and none of its trace steps is replayed.

Measured on Book I with `check.py` from just before `f46dcb5`: 2 findings
(split and anchors not yet written). With the current `check.py` there are
37: the port finding, 34 spurious "names no family" findings and the same
two. The reproduction of the trace construction stopped running for that
subject, and the report points at the domain instead of the ports.

`domain()` should test only its own findings, or `port_table` should run
after the bank. Add a test in which a port error coexists with a
valid bank.

**F2 (W10). The commit did not migrate Book I.** Book I's productions
declare ports for 74 of 88 productions but no `SORTS`, so `port_table`
refuses them even at the units stage. The commit message reports grade 4
rerun, but it does not say that Book I's check now fails on ports, and it
does not list the Book I thread as affected. W10 asks for both in the same
commit. Grade 4 declares no ports, so it passes the units stage. Its
`check-translate` stage will now refuse all 224 productions, which is the
intended gate, but that is migration the grade 4 thread should be told
about.

**F3. `cells_from_cuts` does not keep its "covering and disjoint by
construction" promise for unbounded ranges.** For `{"range": [1, None]}`
it accepts a cut of 0 and returns an inverted box `[1, -1]` and an
overlapping `[0, None]`. A cut of 1 returns an empty `[1, 0]`. Bounded
ranges refuse such cuts correctly. No family declares an unbounded range
today, so this is latent. Refuse cuts ≤ lo (and ≥ hi when hi is finite).

**F4 (minor).**

- `joint_best` with no rules raises `ValueError` (`min()` of an empty
  sequence) instead of returning a result or a `ConstructionError`.
- A merge is refused only for the three excluded roles, so a production
  with no `role` or an unknown one can be merged. §7.17 item 2 permits
  merging choice and scope steps only, so accept only those. Both
  subjects declare every role today.
- `PIPELINE_STAGE` is an environment variable anyone can set. A builder
  run outside the pipeline with it set skips the provenance of later
  stages; verify still reports the outputs. State it as a residual.

**F5 (ownership, for the coordinator).** `procedure/tests/test_guard.py`
is a kernel file that no tool in owners.json lists, so no review binds it.
The same holds for the pipeline tool's newer files: `git_gate.py`, the
four `githooks`, `.github/workflows/verify.yml`, `test_git_gate.py` and
`pipelines.json`. Pipeline reviews 2–4 read them, but their recorded
"covers the current files" does not include them. They should be added to
the tools' `files`.

## Against the four questions

- Right thing easy: yes. Subjects call one function per rule.
- Wrong thing hard: yes for the split, anchors, B and selection. F1 is a
  check that stops reproducing, and F3 is a construction that can emit an
  invalid partition.
- Real work goes through it: yes. Both subjects' tools call it, and
  `check.py` is a stage in both pipelines.
- Matches the governing text: yes, apart from F1–F3.

Fail, for F1, which is a small fix. F2 and F3 should be fixed in the same
pass.
