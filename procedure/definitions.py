"""The skill definitions: what the skill side hands the making side (procedure/tasks.md, "What crosses between them").

    python3 procedure/definitions.py content/<subject>      (the subject's dag stage runs it after dag.py)

Writes content/<subject>/skills.json. The making side gets only the skill graph and each skill's definition:
what the skill takes in, what it produces, and which skills it contains, written out by code that leaves out
every number and every piece of wording from the collected problems. So for each node of dag.json:

  takes      the names of the givens its problems give (the step library's own names)
  produces   the checker its result is judged by (the step library's own name)
  contains   the skills its solutions use directly (its prerequisites in dag.json; the ones those contain follow
             from the graph)
  own_steps  the rules of the step library its solutions apply that are its own, not another skill's

and, per skill, `sampled`: the SHA-256 digest of each collected problem's givens, so a tool can answer yes or
no to whether a new problem matches a collected one without the making side reading the collected problems.
A family's id, its wording, its stated relations and goal, and every value stay on the skill side
(procedure/skill_forms.json).
"""
import hashlib
import json
import pathlib
import sys


def key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, default=str)


def digest(givens):
    """The digest a collected problem's givens are compared by (a matching tool computes the same)."""
    return hashlib.sha256(key({k: v for k, v in givens.items() if k != "plan"}).encode()).hexdigest()


def build(subject):
    subject = pathlib.Path(subject)
    proc = subject / "procedure"
    dag = json.loads((subject / "dag.json").read_text())
    forms = json.loads((proc / "skill_forms.json").read_text())
    bank = {}
    for f in sorted((proc / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        bank[q["id"]] = q
    skills = {}
    for n in dag["nodes"]:
        d = {"contains": n["prereqs"]}
        if n["id"] in forms:
            d.update(takes=n["takes"], produces=n["produces"], own_steps=n["own_rules"],
                     sampled=sorted({digest(bank[i].get("givens") or {}) for i in forms[n["id"]]["problems"]}))
        skills[n["id"]] = d
    return {"schema": "skill-definitions/2", "subject": dag["subject"],
            "build": "procedure/definitions.py (procedure/tasks.md, \"What crosses between them\")",
            "base": dag["base"], "skills": skills}


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        sys.exit(2)
    d = build(argv[0])
    out = pathlib.Path(argv[0]) / "skills.json"
    out.write_text(json.dumps(d, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"definitions: {len(d['skills'])} skills, "
          f"{sum(len(v.get('sampled', [])) for v in d['skills'].values())} sampled digests")


if __name__ == "__main__":
    main(sys.argv[1:])
