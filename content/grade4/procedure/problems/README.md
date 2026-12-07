# Each skill's problems

One file per DAG node, `<node id>.json`, written for that skill (P, "A skill's problems"):

    {"node": "<node id>", "problems": [{"givens": {...}, "why": "..."}, ...]}

for a node that is a family (its givens, as the family's statement names them), and

    {"node": "<node id>", "problems": [{"inputs": [...], "why": "..."}, ...]}

for a node that is one step posed alone (the step's inputs; `result` too where the step's production
has no `run`). `why` says what the problem is for: the case it shows, the wrong method it is there to
catch.

`python3 tools/problems.py [node ...]` (the `problems` stage) builds each problem's worked solutions,
computes each problem's own prerequisites (the skills beyond the node's own that its worked solutions
use, `procedure/prereqs.py`, stored as `needs`; the game poses it only once they are learned), refuses a
problem that is a problem of a skill among them, that a wrong method in `wrong.py` passes,
or that repeats one, and reports uncovered cases and sets with fewer than POOL_PROBLEMS problems that need nothing beyond the
node's own prerequisites. It writes
`solved/<node>.json`, which is all the game poses. This folder existing is what tells the engine that
grade 4 poses only its skills' problems, never its sampled ones.
