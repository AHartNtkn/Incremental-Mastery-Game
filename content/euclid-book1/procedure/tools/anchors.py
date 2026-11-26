"""P steps 3 and 4 for Book I: split and anchor (note 15 §7.3).

    python3 content/euclid-book1/procedure/tools/anchors.py

Split. Every step type the bank's traces use, base excluded, is an
execution, an inference or a recognition (or the supposing of a scope).
Those are never merged (§7.15 item 9, §7.17 item 2): each has a separating
problem, its own single-step problem. So every step type is its own atom
and no merge needs a stopping certificate.

Anchor. An anchor of atom a is a problem whose atoms are a and atoms that
come earlier. A problem asking for one application of a's rule on given
premises has the atom set {a}, so it anchors a at any place in the order.
For each atom this writes that problem, taken from the first occurrence of
the rule in the bank (problems in id order, steps in trace order): the
step's inputs become the givens, with the figure the step was taken in, and
the step is the whole worked solution. Supposing a scope cannot be a single
step (its argument has steps of its own), so it is anchored by a bank
problem whose other atoms all come earlier, and it is placed last.

Writes bank/anchor.<rule>.json, the anchor families in
domain/families.json (kind "anchor", checker "anchor"), split.json and
anchors.json. Rerun after any change to the bank's traces.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
from trace import P  # noqa: E402


def occurrences(q):
    """Yield (step, value of each input, figure points) over a problem's traces, scopes included."""
    for t in q["traces"]:
        yield from _walk(t["steps"], q["givens"], {}, None, None)


def _walk(steps, givens, res, args, fig):
    for st in steps:
        vals = []
        for ref in st["inputs"]:
            ref, _, comp = str(ref).partition("#")
            kind, _, name = ref.partition(":")
            v = {"given": lambda: givens[name], "step": lambda: res[name],
                 "arg": lambda: args[int(name)], "fig": lambda: fig[name]}[kind]()
            if comp:
                v = P.facts_of(v)[int(comp)] if isinstance(v, dict) else v[int(comp)]
            vals.append(v)
        if st.get("kind") == "suppose":
            yield from _walk(st["expansion"], givens, {}, [st["supposed"]] + vals, st["figure"])
        else:
            yield st, vals, (fig if fig is not None else None)
        res[st["id"]] = st["result"]


def points_in(v):
    if P.is_point(v):
        return {v["pt"]}
    if isinstance(v, dict):
        out = set()
        for k in ("seg", "ray", "circle"):
            if k in v:
                out |= set("".join(v[k]))
        for f in v.get("facts", []):
            out |= points_in(f)
        return out
    return set()


def main():
    bank = {}
    for f in sorted((PROC / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        if not q["id"].startswith("anchor."):
            bank[q["id"]] = q
    fams = [f for f in json.loads((PROC / "domain" / "families.json").read_text()) if f.get("kind") != "anchor"]
    first = {}
    for qid in sorted(bank):
        q = bank[qid]
        for st, vals, fig in occurrences(q):
            r = st["rule"]
            if r in P.BASE or r in first:
                continue
            if any(isinstance(v, list) and v and isinstance(v[0], str) and v[0] in P.POSITIONAL_FACTS for v in vals):
                continue      # a supposed position is an input only inside its scope (note 52)
            first[r] = (qid, st, vals, fig)
    for f in (PROC / "bank").glob("anchor.*.json"):
        f.unlink()
    for r, (qid, st, vals, fig) in sorted(first.items()):
        where = {**{k: v for k, v in bank[qid]["givens"].items() if P.is_point(v)}, **(fig or {})}
        givens, refs, nf, no = {}, [], 0, 0
        for v in vals:
            if P.is_point(v):
                name = v["pt"]
            elif isinstance(v, dict):
                no += 1
                name = f"o{no}"
            else:
                nf += 1
                name = f"h{nf}"
            givens[name] = v
            refs.append(f"given:{name}")
        for v in vals:
            for k in points_in(v):
                if k not in givens and k in where:
                    givens[k] = where[k]
        step = {k: st[k] for k in ("rule", "result", "reason") if k in st}
        step = {"id": "s1", "rule": r, "inputs": refs, **{k: v for k, v in step.items() if k != "rule"}}
        for k in ("kind", "options", "feature"):
            if k in st:
                step[k] = st[k]
        aid = f"anchor.{r}"
        (PROC / "bank" / f"{aid}.json").write_text(json.dumps(
            {"id": aid, "family": aid, "item": None, "anchor_of": r, "taken_from": qid, "params": {},
             "givens": givens, "traces": [{"method": "one_step", "steps": [step]}]}, indent=1, ensure_ascii=False) + "\n")
        fams.append({"id": aid, "kind": "anchor", "rule": r, "givens": sorted(givens),
                     "requested": f"one application of {r} on given premises (P step 4 anchor, outside the support of D)",
                     "params": {}, "constraints": [], "fixed": {}, "checker": "anchor"})
    (PROC / "domain" / "families.json").write_text(json.dumps(fams, indent=1, ensure_ascii=False) + "\n")
    rules = sorted(first)
    atoms = {f"A:{r}": {"steps": [r]} for r in rules}
    order = [f"A:{r}" for r in rules]
    anchors = {f"A:{r}": f"anchor.{r}" for r in rules}
    supposing = sorted(qid for qid, q in bank.items()
                       if any(st.get("kind") == "suppose" for t in q["traces"] for st in t["steps"]))
    if supposing:
        atoms["A:suppose"] = {"steps": ["suppose"]}
        order.append("A:suppose")
        anchors["A:suppose"] = supposing[0]
    (PROC / "split.json").write_text(json.dumps({"atoms": atoms}, indent=1) + "\n")
    (PROC / "anchors.json").write_text(json.dumps({"order": order, "anchors": anchors}, indent=1) + "\n")
    print(f"{len(atoms)} atoms; {len(rules)} single-step anchors written; supposing anchored by {supposing[:1]}")


if __name__ == "__main__":
    main()
