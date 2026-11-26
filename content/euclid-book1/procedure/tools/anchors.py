"""P steps 3 and 4 for Book I: split and anchor (note 15 §7.3).

    python3 content/euclid-book1/procedure/tools/anchors.py

Split and anchor are procedure/construct.py's (construct.split and
construct.anchor_order, the one implementation of §7.3 steps 3-4 for every
subject; note 56). Every step type is its own atom: executions, inferences
and recognitions are never merged (§7.15 item 9, §7.17 item 2). The order
uses sampled problems first and asks for a written anchor only where no
sampled problem isolates an atom on top of those already placed.

This file supplies only the written anchor (`write` below): one
application of the rule on given premises, taken from the step's
occurrence on the row the construction names (or, when that occurrence
reads a supposed position, the first usable occurrence in the bank): the
step's inputs become the givens, with the figure the step was taken in, and
the step is the whole worked solution. Supposing a scope cannot be a single
step: the construction anchors it by a sampled problem.

Writes bank/anchor.<rule>.json, the anchor families in
anchor_families.json (kind "anchor", checker "anchor"), split.json and
anchors.json. Rerun after any change to the bank's traces.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
from trace import P  # noqa: E402
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import construct  # noqa: E402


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


def _usable(vals):
    # a supposed position is an input only inside its scope (note 52)
    return not any(isinstance(v, list) and v and isinstance(v[0], str) and v[0] in P.POSITIONAL_FACTS for v in vals)


def _matches(st, t):
    if t.startswith("pick:"):
        pk = st.get("pick")
        return isinstance(pk, dict) and f"pick:{pk.get('goal')}:{st.get('rule')}" == t
    return st.get("rule") == t


def main():
    for f in (PROC / "bank").glob("anchor.*.json"):
        f.unlink()
    bank = {}
    for f in sorted((PROC / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        bank[q["id"]] = q
    # the anchor families are this stage's own output, apart from the domain's
    # chosen families (note 66 §6 item 4)
    fams = []
    rws = construct.rows([bank[k] for k in sorted(bank)], P)
    spl = construct.split(rws, P)

    def write(atom, row, t):
        if t == "suppose":
            return None     # a scope has steps of its own: no single-step anchor (note 51)
        qid, method = row.split("/", 1)
        q = bank[qid]
        occ = [o for o in occurrences({**q, "traces": [x for x in q["traces"] if x.get("method", "?") == method]})
               if _matches(o[0], t) and _usable(o[1])]
        if not occ:
            occ = [o for k in sorted(bank) for o in occurrences(bank[k]) if _matches(o[0], t) and _usable(o[1])]
            qid = next(k for k in sorted(bank) if any(_matches(o[0], t) and _usable(o[1]) for o in occurrences(bank[k])))
        st, vals, fig = occ[0]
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
        step = {"id": "s1", "rule": st["rule"], "inputs": refs, **{k: st[k] for k in ("result", "reason") if k in st}}
        for k in ("kind", "options", "feature", "pick", "free"):
            if k in st:
                step[k] = st[k]
        if not t.startswith("pick:"):
            step.pop("pick", None)   # one application of the rule on its premises: no rival to pick among
        aid = f"anchor.{atom}"
        problem = {"id": aid, "family": aid, "item": None, "anchor_of": st["rule"], "written_anchor": atom,
                        "taken_from": qid, "params": {}, "givens": givens,
                        "traces": [{"method": "one_step", "steps": [step]}]}
        fams.append({"id": aid, "kind": "anchor", "rule": st["rule"], "givens": sorted(givens),
                     "requested": f"one application of {st['rule']} on given premises (P step 4 anchor, outside the support of D)",
                     "params": {}, "constraints": [], "fixed": {}, "checker": "anchor"})
        return problem

    an = construct.anchor_order(rws, construct.atom_of(spl), write, P)
    written = an["problems"]
    for q in written:
        (PROC / "bank" / f"{q['id']}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
    (PROC / "anchor_families.json").write_text(json.dumps(fams, indent=1, ensure_ascii=False) + "\n")
    (PROC / "split.json").write_text(json.dumps(spl, indent=1) + "\n")
    (PROC / "anchors.json").write_text(json.dumps({"order": an["order"], "anchors": an["anchors"]}, indent=1) + "\n")
    print(f"{len(spl['atoms'])} atoms; {len(an['order']) - len(written)} anchored by sampled problems; {len(written)} anchors written")


if __name__ == "__main__":
    main()
