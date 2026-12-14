"""The skill definitions: what the skill side hands the making side (procedure/tasks.md, "What crosses between them").

    python3 procedure/definitions.py content/<subject>      (run after procedure/dag.py)

Writes content/<subject>/skills.json. The making side gets only the skill graph and each skill's definition, written
out by code that leaves out every number and every piece of wording from the collected problems. For each node of
dag.json:

  takes, produces   what the skill takes in and what it produces, as job 3 wrote them in labels.json's skill list
  contains          the skills its solutions use, its prerequisites in dag.json
  own_steps         the skills of the steps that are its own (labels from the same list)
  extras            the skills only some of its problems use: they unlock those problems, not the skill
  method_steps      the steps its method takes: the skills its steps use in order, "own" for a step of its own
                    (P step 3, naming item 1); absent for a skill with no solution of its own
  sampled           the SHA-256 digest of each of its collected problems' givens, so a tool can answer yes or no to
                    whether a new problem matches a collected one without the making side reading them

The collected problems, their solutions and the step records stay on the skill side.
"""
import hashlib
import json
import pathlib
import sys


def digest(gives):
    return hashlib.sha256(json.dumps(gives, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


def build(subject):
    subject = pathlib.Path(subject)
    proc = subject / "procedure"
    dag = json.loads((subject / "dag.json").read_text())
    problems = json.loads((proc / "skill_problems.json").read_text())
    collected = {p["id"]: p for p in json.loads((proc / "domain/collect/collected.json").read_text())}
    skills = {}
    for n in dag["nodes"]:
        skills[n["id"]] = {"takes": n["takes"], "produces": n["produces"], "contains": n["prereqs"],
                           "own_steps": n["own_steps"], "extras": n["extras"],
                           **({"method_steps": n["method_steps"]} if n.get("method_steps") else {}),
                           "sampled": sorted({digest(collected[p].get("gives") or {}) for p in problems.get(n["id"], [])})}
    return {"schema": "skill-definitions/4", "subject": dag["subject"],
            "build": "procedure/definitions.py (procedure/tasks.md, \"What crosses between them\")",
            "base": dag["base"], "skills": skills}


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        sys.exit(2)
    d = build(argv[0])
    (pathlib.Path(argv[0]) / "skills.json").write_text(json.dumps(d, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"definitions: {len(d['skills'])} skills")


if __name__ == "__main__":
    main(sys.argv[1:])
