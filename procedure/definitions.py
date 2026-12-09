"""The skill definitions: what the skill side hands the making side (procedure/tasks.md, "What crosses between them").

    python3 procedure/definitions.py content/<subject>      (the subject's dag stage runs it after dag.py)

Writes content/<subject>/skills.json. The making side gets only the skill graph and each skill's definition:
what the skill takes in, what it produces, and which skills it contains, written out by code that leaves out
every number and every piece of wording from the collected problems. So for each node of dag.json:

  takes      the names of the givens its problems give (the step library's own names)
  produces   the checker its result is judged by (the step library's own name)
  contains   the skills its solutions use directly (its prerequisites in dag.json; the ones those contain follow
             from the graph)
  own_steps  the rules of the step library that are its own in at least some of its solutions, not another skill's.
             Whether one step is the player's is that step's own `base` tag: a rule can be base on some values
             (a digit's value below 1,000) and the skill's own on others (18 thousands is 18,000), and the base
             is decided per step by its values (P "Where the graph starts")
  case_uses  the skills only some of its cases use (no edge: an edge needs every case to use it)
  givens     for each given it takes, what kind of value it is: `written`, how its problems write it (a whole
             number, a fraction "n/d", a mixed number "w n/d", a decimal, other writing, a flag, or a list or
             table of these), where the subject's families say so; and `sorts`, the step library's sorts
             (productions.py SORTS) its values fall in once its problems' solutions work on them, where they work
             on it under its own name. Kinds only,
             gathered over the skill's collected problems; never a value or a key of one.

and, per skill, `sampled`: the SHA-256 digest of each collected problem's givens, so a tool can answer yes or
no to whether a new problem matches a collected one without the making side reading the collected problems.
A family's id, its wording, its stated relations and goal, and every value stay on the skill side
(procedure/skill_forms.json).
"""
import hashlib
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import construct  # noqa: E402


def key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, default=str)


def digest(givens):
    """The digest a collected problem's givens are compared by (a matching tool computes the same)."""
    return hashlib.sha256(key({k: v for k, v in givens.items() if k != "plan"}).encode()).hexdigest()


def written_as(n):
    """A notation (a family's record of how one given is written) in words: "whole", "list of fraction or whole"."""
    if isinstance(n, str):
        return n
    if isinstance(n, list) and len(n) == 2 and n[0] in ("list", "table"):
        inner = sorted({written_as(json.loads(x)) for x in n[1]})
        return f"{n[0]} of " + (" or ".join(f"({x})" if " " in x else x for x in inner) if inner else "nothing")
    return json.dumps(n)


def kinds(P, fams, bank, families, problems, takes):
    """What kind of value each given is, over the skill's families and collected problems (see `givens` above)."""
    out = {}
    for g in takes:
        written = sorted({written_as(fams[f]["notation"][g]) for f in families if g in (fams[f].get("notation") or {})})
        sorts = sorted({s for i in problems for v in [(bank[i].get("givens") or {}).get(g)] if v is not None
                        for s, _ in construct.sorts_of(P, v)} - {"value"})
        out[g] = {**({"written": written} if written else {}), **({"sorts": sorts} if sorts else {})}
    return out


def build(subject):
    subject = pathlib.Path(subject)
    proc = subject / "procedure"
    dag = json.loads((subject / "dag.json").read_text())
    forms = json.loads((proc / "skill_forms.json").read_text())
    bank = {}
    for f in sorted((proc / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        bank[q["id"]] = q
    fams = {f["id"]: f for f in json.loads((proc / "families.json").read_text())} if (proc / "families.json").exists() else {}
    P = construct.signature(proc)
    skills = {}
    for n in dag["nodes"]:
        d = {"contains": n["prereqs"]}
        if n["id"] in forms:
            fs = [f for f in forms[n["id"]]["families"] if f in fams]
            # a skill's own problems are those of its families; the rest of `problems` use it inside a larger one
            own = [i for i in forms[n["id"]]["problems"] if bank[i].get("family") in set(fs)]
            d.update(takes=n["takes"], produces=n["produces"], own_steps=n.get("own_rules", []),
                     case_uses=n.get("case_uses", []),
                     givens=kinds(P, fams, bank, fs, own, n["takes"]),
                     sampled=sorted({digest(bank[i].get("givens") or {}) for i in forms[n["id"]]["problems"]}))
        skills[n["id"]] = d
    return {"schema": "skill-definitions/2", "subject": dag["subject"],
            "build": "procedure/definitions.py (procedure/tasks.md, \"What crosses between them\")",
            "base": dag["base"], "assumed": dag.get("assumed", []), "skills": skills}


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
