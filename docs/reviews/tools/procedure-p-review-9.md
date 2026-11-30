# Tool review 9: procedure-p

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** e012651d: `procedure/construct.py` (`_e`, `_feasible`, `_score`, the decomposed e*, `select`), `procedure/check.py` (the evidence check), both test files, `procedure/README.md`
**Governing:** note 91 §§1–2, §5 rule 1; note 15 §7.18 rules 8 and 11; decision 2026-11-30 "Evidence is taken over required commits; free commits are listed beside it (note 91 rule 1 in procedure-p)"; docs/workflow-correction.md W9, W10; note 87 R1
**Verdict:** fail

## The change matches rule 1

**Evidence is taken over required commits.**

- `_e` reads e, or e_declared, as the least e over the required commits.
- A null e is +inf (the least over an empty set) and is refused unless `free_commits` is non-empty.
- `_feasible`, `_score` and the decomposed e* all read e through `_e`.
- `select` carries `free_commits` onto the selected type.

**Free commits are listed beside it.**

- Rule 1 asks for "each site, and their count". The list gives both.
- `check.py` refuses a non-list or blank sites, refuses a null e with no free commits, and still refuses e ≤ 0 when free commits are listed. So a free commit never excuses a required commit with no evidence.

**Ranking a free candidate as e = +inf is consistent with note 91 §1.** At a free commit every template ties at e = 0, so freeness belongs to the step over Θ, not to the template. A type's candidates therefore share their free commits, and the +inf only removes them from the minimum.

**Checks run.**

- `pytest procedure/tests`: 186 passed.
- `check.py content/grade4` and `content/euclid-book1`: pass.
- `verify.py`: 0 errors.

## F1. No producer writes `free_commits`, and the migration is not listed with an owner (W10)

The decision's stated measured defect is that 8 of 34 Book I families (7.5 of 25.0 units of weight) could not pass, because their free commits made e = 0. After this commit nothing in the repository writes `free_commits`: a search of `content/*/procedure` and its tools finds none.

Book I's types record (`translation_types.json`, written by `tools/translate.py`, book1-tools) still computes each candidate's e over every commit, free ones included. Where e ≤ 0 it lists the commits as `zero_at`. It writes no `free_commits`. So when the translate record selects on that file, those candidates still have e = 0 and no free list. `construct._feasible` and `check.py` will still refuse them, and the 8 families are exactly where they were.

W10 asks that the work in flight be migrated in the same commit, or listed with its owner. The commit states "Rules 2–5 belong to the record and item tools". But the producer of rule 1's own input, the types stage, is not named. Nothing in `owners.json`, the Book I status or `workflow-changes.md` lists it, so no thread is told to emit e over required commits with `free_commits` beside it.

**To pass:**

- Name the owner and the change owed: book1-tools' `translate.py` takes e over the required commits, and writes `free_commits` with each free site, certified over Θ by rule 5.
- List that change where the owner will see it, as review 7's migration was listed.
- Add the change to `workflow-changes.md` for grading.

## Observation (not about procedure-p)

The commit also rewrote three Book I bank anchors: `anchor.I.17.json`, `anchor.I.19.json` and `anchor.pick:>:a:I.17.json`. The diff only swaps the order of two point entries, with the same values. These are outputs of the split-anchor stage, rerun here. A rerun that reorders a JSON object means `anchors.py` writes in a nondeterministic key order, which will show as a byte difference under `verify --full`. This is book1-tools' to fix (sort the keys or use a fixed order). I record it only.
