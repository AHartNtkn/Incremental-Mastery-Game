# Each skill's problems

One file per skill, `<skill id>.json`, `{"node": "<skill id>", "problems": [{"givens": {...}, "answer": ..., "why": "..."}, ...]}`,
written one problem at a time with `procedure/problem_brief.py` (procedure/tasks.md job 5), which judges each
answer by the skill's rule `result` and refuses a problem a listed wrong method (`../wrong.py`) passes.
