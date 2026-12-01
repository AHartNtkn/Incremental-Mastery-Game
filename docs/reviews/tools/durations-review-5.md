# Tool review: `durations` (review 5)

**Verdict: pass.** `2034d1fa` is an exact inverse of `be4ad38b` on the code,
the tests and note 67. Its decision entry follows `decide.py` and carries
the rules that still run, which closes review 4's F1.

- Reviewer: "Audit today's changes against the understanding"
  (cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVGLZJfxDY8oWLHmWjJkax6F), the independent
  reader the coordinator assigned (2026-12-01 03:24 UTC).
- Builder: "Build the skill graph and durations stages".
- Reviewed: `2034d1fa` "durations: price budget + 1 again; the interim F1
  is withdrawn", which follows `20cab288` (the interim item bounds are
  withdrawn). Files: `procedure/durations.py` (sha256 `e93e5641…`) and
  `procedure/tests/test_durations.py` (`bfff919c…`).

## What was checked

1. **The inverse.** Each of `procedure/durations.py`,
   `procedure/tests/test_durations.py`, `procedure/tests/test_dag.py` and
   `docs/theory/67-dag-and-durations-stages-resolution.md` at `2034d1fa`
   is byte-identical to its text at `be4ad38b^`, compared by hash with
   `git show`. Nothing else in the code changed. The commit's other files
   are `procedure/kernel.json`, whose three blessings move to the new
   heading, and `docs/decisions.md`.
2. **Its cause.** `20cab288` withdrew "Interim item bounds while note 110
   is open". The session no longer runs F1, so theory 110 §4a is open
   between F1 and F2 again. `budget + 1` bounds both: under F1 at most
   `budget` commits are kept, and under F2 at most `budget + 1`. An upper
   bound is what note 44 item 4 needs. Pricing at `budget` would understate
   the bound under F2.
3. **The decision entry.** "2026-12-01. Durations price budget + 1 again:
   the interim F1 is withdrawn" was written by `decide.py`:
   - its **Supersedes:** line names the `be4ad38b` entry, which carries
     the banner pointing back;
   - its **Licenses:** line names the three kernel files, and `kernel.json`
     blesses them with this heading;
   - it restates the two rules of the 2026-11-30 budget + 1 entry that
     still run: the failed-Done pricing under 110 rule 6, and the amendment
     of "Durations price a scored item's repeated wrong commits exactly".

   So no rule that runs sits only under a banner, and review 4's F1 is
   closed.
4. **Checks.** `verify.py`: 0 errors. `pytest
   procedure/tests/test_durations.py procedure/tests/test_dag.py`: 22
   passed. No stage runs durations yet, so no stored output changes, and
   `verify.py --full` cannot exercise this tool (review 4).

## Findings

None.

The withdrawal leaves `durations.py` refusing every compiled item until
the session publishes its caps. That is a cost of `20cab288`, which the
entry states, and not a defect of this commit.
