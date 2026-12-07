"""The skill definitions: what the skill side hands the problem side (procedure/tasks.md §3).

    python3 procedure/definitions.py content/<subject>      (the subject's dag stage runs it after dag.py)

Writes content/<subject>/skills.json, the one file the problem side reads from the skill side besides
dag.json, the step library (productions.py) and the taught methods. It carries no sampled problem:

  families   each written anchor's family (anchor_families.json; no family of families.json crosses, since
             no family declaration is a skill's definition, note 147 C5): its givens' names, requested
             result, checker and the rest of its schema; a family of families.json crosses under an
             opaque name (its id describes a sampled problem) as its kind "domain", its weight and
             whether it is in scope, nothing more; each with its
             in-scope weight (domain/statements.json, or domain/items.csv where the subject writes no
             statements) under "weight" and whether an in-scope item names it under
             "in_scope"; "weight_of" is the whole in-scope weight. A written anchor's family is declared
             by its step alone: the anchor's own figure (its givens and goal) was taken from a sampled
             problem, so it stays on the skill side, and each of the step's problems states its own.
  steps      for each unit posed alone (a written anchor of the bank, keyed by its unit): the step as its
             definition states it, never its inputs, result or reason: its rule (and, for a where-step,
             the choice it makes, `aux`: the method and its inputs as the method's text writes them, or the
             operation alone where no method makes it, and `op`, the operation its anchor does, note 151 §4), and its kind, options
             and deciding feature where the rule occurs at least twice in the stored worked solutions
             and every occurrence has the same one (one that differs between occurrences, or that only
             one occurrence shows, belongs to a figure, a sampled one included, and each problem of the
             step states its own); a subject's
             tools/definitions_hook.py may add what its layout needs (step_extra(anchor, proc) -> dict).
  sampled    per family (under its opaque name), the SHA-256 digest of each sampled problem's givens (the problems tool refuses an
             equal problem by digest, never by reading the bank).

Nothing here is typed: rerun the stage when the bank, the families or the anchors change.
"""
import csv
import hashlib
import importlib.util
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import construct  # noqa: E402

# what a step posed alone keeps of its anchor: the step's definition, never the anchor's own values
STEP_FIELDS = ("rule", "kind", "options", "feature")
# what a written anchor's family keeps of its own figure: nothing (module doc, families)
ANCHOR_FIGURE = ("givens", "goal")


def key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, default=str)


def walk(steps):
    for st in steps:
        yield st
        yield from walk(st.get("expansion") or [])


def digest(givens):
    """The digest a sampled problem's givens are compared by (the problems tool computes the same)."""
    return hashlib.sha256(key({k: v for k, v in givens.items() if k != "plan"}).encode()).hexdigest()


def opaque(fid):
    """The name a traced family crosses under: its id hashed, since the id describes a sampled problem."""
    return "D" + hashlib.sha256(str(fid).encode()).hexdigest()[:12]


def hook(proc):
    p = proc / "tools" / "definitions_hook.py"
    if not p.exists():
        return None
    sys.path.insert(0, str(p.parent))
    spec = importlib.util.spec_from_file_location("definitions_hook", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def build(subject):
    subject = pathlib.Path(subject)
    proc = subject / "procedure"
    # no family declaration is a skill's definition (note 147 C5): a node is a step, defined by its step; a
    # traced family is a problem of D, and for a subject whose families are single problems its declaration
    # is that problem. Only the written anchors' families, stripped of their figure, cross (below).
    fams = []
    # a unit the DAG does not teach (a method no problem needs; dag.py choose_methods, note 144) is no skill:
    # neither its step nor its anchor's family is defined
    dag = subject / "dag.json"
    taught = set(json.loads(dag.read_text())["units"]) if dag.exists() else None   # no DAG yet: every unit
    if (proc / "anchor_families.json").exists():
        fams += [{k: v for k, v in f.items() if k not in ANCHOR_FIGURE}
                 for f in json.loads((proc / "anchor_families.json").read_text())
                 if not f["id"].startswith("step:") or taught is None or f["id"][5:] in taught]
    weight, total, in_scope = {}, 0.0, set()
    items = proc / "domain" / "items.csv"
    statements = proc / "domain" / "statements.json"
    if statements.exists():         # the sample stage's stripped statements (procedure/tasks.md row 1)
        for st in json.loads(statements.read_text()):
            total += st["weight"]
            if st.get("family"):    # a part no family names yet weighs in D, untraced
                in_scope.add(st["family"])
                weight[st["family"]] = weight.get(st["family"], 0.0) + st["weight"]
    elif items.exists():
        with open(items, newline="") as fh:
            for r in csv.DictReader(fh):
                if str(r.get("in_scope", "")).strip().lower() in ("1", "true", "yes", "y"):
                    w = float(r.get("weight") or 0)
                    total += w
                    in_scope.add(r.get("family", ""))
                    weight[r.get("family", "")] = weight.get(r.get("family", ""), 0.0) + w
    fams = [f for f in fams if not f["id"].startswith("step:") or taught is None or f["id"][5:] in taught]
    families = {f["id"]: {**{k: v for k, v in f.items() if k != "id"}, "weight": weight.get(f["id"], 0.0),
                          "in_scope": f["id"] in in_scope} for f in fams}
    # a traced family crosses as its weight in D alone, for the accounting of D's mass the problem side
    # keeps (P §7.18 rule 7(d)); its declaration stays here (note 147 C5)
    # under an opaque name: a traced family's id says in words what its sampled problem is
    for f in json.loads((proc / "families.json").read_text()):
        families.setdefault(opaque(f["id"]), {"kind": "domain", "weight": weight.get(f["id"], 0.0),
                                              "in_scope": f["id"] in in_scope})
    h = hook(proc)
    steps, sampled = {}, {}
    bank = [json.loads(f.read_text()) for f in sorted((proc / "bank").glob("*.json"))]
    # each rule's value of every field at every occurrence on the domain's problems, scopes included, and
    # the number of distinct problems it occurs in: a written anchor copies a step of one of them, and two
    # occurrences in one problem share its figure, so neither is a second witness of a field's value
    seen = {}
    count = {}
    for q in bank:
        if q.get("written_anchor"):
            continue
        rules = set()
        for t in q["traces"]:
            for st in walk(t["steps"]):
                rules.add(st["rule"])
                for k in STEP_FIELDS:
                    seen.setdefault((st["rule"], k), set()).add(key(st.get(k)))
        for r in rules:
            count[r] = count.get(r, 0) + 1
    for q in bank:
        if q.get("written_anchor") and taught is not None and q["written_anchor"] not in taught:
            continue
        if q.get("written_anchor"):
            # keyed by the unit it anchors; its step is the one of that rule, or the anchor's last
            # (a written anchor poses its step first; a step made for a later one is followed by what it is for)
            ss = q["traces"][0]["steps"]
            st = next((x for x in ss if x["rule"] == q["written_anchor"]), ss[0])
            # a field crosses only where at least two occurrences agree on it: one occurrence's wording is
            # its figure's, a sampled one's included
            steps[q["written_anchor"]] = {"step": {k: st[k] for k in STEP_FIELDS
                                                   if k in st and (k == "rule" or (count.get(st["rule"], 0) >= 2
                                                                   and len(seen[(st["rule"], k)]) == 1))},
                                          **(h.step_extra(q, proc) if h else {})}
            if q["written_anchor"].startswith("aux:"):
                # a where-step is defined by the choice it makes (note 151 §4): its key, never its inputs. The
                # field is one choice or a list of them (construct.aux_keys); the anchor's is the one it is for
                axs = st.get("aux")
                axs = [axs] if isinstance(axs, dict) else axs or []
                ax = next(a for a in axs if construct.aux_keys({"rule": st["rule"], "aux": a}) == [q["written_anchor"]])
                # a choice with no op of its own is made for its step's rule (construct._aux_one reads it so)
                steps[q["written_anchor"]]["step"]["aux"] = {**{k: v for k, v in ax.items() if k == "key"},
                                                             "op": ax.get("op") or st["rule"]}
        else:
            sampled.setdefault(opaque(q.get("family")), set()).add(digest(q.get("givens") or {}))
    return {"schema": "skill-definitions/1", "subject": subject.resolve().name,
            "build": "procedure/definitions.py (procedure/tasks.md §3)",
            "weight_of": total, "families": families, "steps": steps,
            "sampled": {k: sorted(v) for k, v in sorted(sampled.items(), key=lambda kv: str(kv[0]))}}


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        sys.exit(2)
    d = build(argv[0])
    out = pathlib.Path(argv[0]) / "skills.json"
    out.write_text(json.dumps(d, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"definitions: {len(d['families'])} families, {len(d['steps'])} steps posed alone, "
          f"{sum(len(v) for v in d['sampled'].values())} sampled digests")


if __name__ == "__main__":
    main(sys.argv[1:])
