"""Split and anchor (procedure P steps 3 and 4; note 15 §7.3, §7.17 item 2).

    python3 content/grade4/procedure/tools/split_anchor.py   (after build.py)

Split. Σ_D is the set of non-base step types on the stored traces. Every
step type here is an execution, an inference, a recognition or a decision
keyed by its goal and the option picked; each has a single-step problem in
𝒬 that contains it and no other step type (its own single-step gate, §7.15
items 9–10), so no two step types are inseparable and every atom is one
step type. No merge is made, so no stopping certificate is needed.

Anchor. Order the atoms so that each has an anchor: a bank problem whose
atoms are that atom plus earlier ones. Sampled problems are used first: in
each round, every atom that some sampled problem isolates on top of the
atoms already ordered is placed (in order of first use on the traces). When
no sampled problem isolates a new atom, an anchor is written where it is
missing (§7.3 step 4): the single-step problem of one atom, chosen from the
sampled problem with the fewest atoms not yet ordered (ties: the bank's
order), and among its new atoms the one used first on its trace. The
written anchors are bank problems of the family `step:<production>`, with
the inputs that step had on that trace.
"""
import json, re, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
import teacher

P = teacher.P


def rows(bank):
    out = {}
    for q in bank:
        for t in q["traces"]:
            out[(q["id"], t["method"])] = [s for s in t["steps"] if s["rule"] not in P.BASE]
    return out


def main():
    bdir = PROC / "bank"
    for f in bdir.glob("anchor-*.json"):
        f.unlink()
    fpath = PROC / "domain" / "families.json"
    fams = [f for f in json.loads(fpath.read_text()) if not f["id"].startswith("step:")]
    bank = [json.loads(f.read_text()) for f in sorted(bdir.glob("*.json"))]
    R = rows(bank)
    sets = {k: [] for k in R}
    for k, steps in R.items():
        for s in steps:
            if s["rule"] not in sets[k]:
                sets[k].append(s["rule"])
    sigma = sorted({r for v in sets.values() for r in v})
    first_use = {}
    for k, v in sets.items():
        for i, r in enumerate(v):
            first_use.setdefault(r, (list(R).index(k), i))

    order, anchors, written = [], {}, []
    placed = set()
    while len(placed) < len(sigma):
        new = {}
        for k, v in sets.items():
            rest = [r for r in v if r not in placed]
            if len(rest) == 1 and rest[0] not in new:
                new[rest[0]] = k[0]
        if new:
            for a in sorted(new, key=lambda a: first_use[a]):
                order.append(a)
                placed.add(a)
                anchors[a] = new[a]
            continue
        open_ = [k for k in sets if any(r not in placed for r in sets[k])]
        k = min(open_, key=lambda k: (len([r for r in sets[k] if r not in placed]), list(R).index(k)))
        a = [r for r in sets[k] if r not in placed][0]
        st = next(s for s in R[k] if s["rule"] == a)
        q = single_step(k, st, bank)
        written.append(q)
        order.append(a)
        placed.add(a)
        anchors[a] = q["id"]

    for q in written:
        (bdir / f"{q['id']}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
        rule = q["family"].split(":", 1)[1]
        fams.append({"id": q["family"], "givens": list(q["givens"]), "requested": f"the result of one step of {rule}",
                     "params": {}, "fixed": {}, "checker": q["family"], "method": None,
                     "written": "anchor written where missing (P step 4)"})
    fpath.write_text(json.dumps(fams, indent=1, ensure_ascii=False) + "\n")
    (PROC / "split.json").write_text(json.dumps({"atoms": {a: {"steps": [a]} for a in sigma}}, indent=1) + "\n")
    (PROC / "anchors.json").write_text(json.dumps({"order": order, "anchors": anchors}, indent=1) + "\n")
    print(f"{len(sigma)} atoms, {len(order) - len(written)} anchored by sampled problems, {len(written)} anchors written")


def single_step(key, st, bank):
    qid, method = key
    q = next(b for b in bank if b["id"] == qid)
    givens = {}
    # resolve the step's inputs to values on the trace it comes from
    res = {s["id"]: s["result"] for s in next(t for t in q["traces"] if t["method"] == method)["steps"]}
    for i, ref in enumerate(st["inputs"]):
        ref, _, comp = ref.partition("#")
        kind, _, name = ref.partition(":")
        v = q["givens"][name] if kind == "given" else res[name]
        if comp:
            v = v[int(comp)]
        givens[f"in{i}"] = v
    step = {k: v for k, v in st.items()}
    step["id"] = "s1"
    # the reason in the anchor's own terms: the original reason names things from its problem (review 2, D23)
    shown = ", ".join(json.dumps(givens[f"in{i}"], ensure_ascii=False) if not isinstance(givens[f"in{i}"], dict)
                      else "the " + ("clause" if "asks" in givens[f"in{i}"] else "picture") for i in range(len(st["inputs"])))
    # the original reason when everything it names is on the anchor (its numbers are among the inputs and
    # the result, and it names no quantity of the story); otherwise a reason from the anchor's own inputs
    nums = set(re.findall(r"\d[\d,]*(?:\.\d+)?", json.dumps([givens, st["result"]], ensure_ascii=False).replace(",", "")))
    said = set(x.replace(",", "") for x in re.findall(r"\d[\d,]*(?:\.\d+)?", st["reason"]))
    if said <= nums and not re.search(r"\b(the (total|candidate|number|area|parts|sides|wholes|terms|minutes|hours|best|first|second|third|lower|middle|upper|next|base)|that|these)\b", st["reason"]):
        step["reason"] = st["reason"]
    elif st.get("kind") == "decision":
        step["reason"] = f"{st['result']}: it turns on whether {st['feature']} (here {shown})"
    else:
        step["reason"] = f"from {shown}, the result is {json.dumps(st['result'], ensure_ascii=False)}"
    step["inputs"] = [f"given:in{i}" for i in range(len(st["inputs"]))]
    return {"id": f"anchor-{st['rule']}", "family": f"step:{st['rule']}", "numbers": f"written (the inputs of {qid} step {st['id']})",
            "params": {}, "givens": givens, "traces": [{"method": "taught", "answer": "step:s1", "steps": [step]}]}


if __name__ == "__main__":
    main()
