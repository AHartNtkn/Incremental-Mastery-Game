# Each skill's problems

One file per skill, `<skill id>.json`, `{"node": "<skill id>", "problems": [{"givens": {...}, "why": "..."}, ...]}`,
written one problem at a time with `procedure/problem_brief.py` (procedure/tasks.md job 5). The format and the
problems stage that turns each set into `solved/<skill id>.json` are in the docstring of `tools/problems.py`.
