# Job 2's tools and its returns to job 1

- `find.py`: ranks the collected problems by what they give and ask, letters set aside, so a step resting on a
  collected result is found and written as an `answers` step.
- `sync.py`: carries the divided files over a recollection, by unchanged text.

Job 2 (procedure/tasks.md, "Dividing worked solutions into steps") divides each solution in
`domain/collect/collected.json` into `divided/<problem>.<solution>.json`. What it finds wrong with the
collection goes back to job 1 here, by id only:

- `not_divided.json`: `{"<problem>.<solution>": why}` for each text that is not a solution of its problem as
  cut (it runs into or starts inside another item, stops early, only states the result or points to one,
  holds two methods, rests on a result outside the domain, is illegible, or names where it came from). Job 1 recuts it, or marks it bare or
  illegible in `cut_fixes.json`; a recut text is divided once its new text is collected.
- `for_collect.json`: texts holding two methods, groups of problems that give and ask the same thing, and
  problems whose gives or asks were reported not to match their solutions.
