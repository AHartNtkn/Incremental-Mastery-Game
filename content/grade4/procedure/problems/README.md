# Each skill's problems

One file per DAG node, `<node id>.json`, written for that skill (P, "A skill's problems"):

    {"node": "<node id>", "problems": [{"givens": {...}, "why": "..."}, ...]}

The file's format, how a writer solves one problem before keeping it
(`python3 tools/problems.py solve <node> '<givens>'`) and what the `problems` stage checks are in the
docstring of `tools/problems.py`.
