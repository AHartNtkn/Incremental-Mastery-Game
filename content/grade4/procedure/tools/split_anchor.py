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
import hashlib, json, re, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
import teacher
from single_step import single_step  # noqa: E402
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import construct  # noqa: E402

P = teacher.P


def main():
    """The split and the order are procedure/construct.py's (the one implementation of §7.3 steps 3-4);
    this tool supplies only the subject's single-step anchor problem (tools/single_step.py)."""
    bdir = PROC / "bank"
    for f in bdir.glob("anchor-*.json"):
        f.unlink()
    fpath = PROC / "families.json"
    fams = [f for f in json.loads(fpath.read_text()) if not f["id"].startswith("step:")]
    bank = [json.loads(f.read_text()) for f in sorted(bdir.glob("*.json"))]
    R = construct.rows(bank, P)
    spl = construct.split(R, P)

    def write(atom, row, rule):
        qid, method = row.split("/", 1)
        q = next(b for b in bank if b["id"] == qid)
        steps = next(t for t in q["traces"] if t["method"] == method)["steps"]
        if rule.startswith("aux:"):
            # the step the key names, where the bank has it (the key names the operation as the text calls it,
            # which the values may re-type: an anchor that does the named operation is defined by it)
            op = rule.split(":")[1]
            occ = [(b, t["method"], s) for b in [q] + [x for x in bank if x is not q and not x.get("written_anchor")]
                   for t in b.get("traces") or [] if b is not q or t["method"] == method
                   for s in t["steps"] if construct.step_types([s], P)[-1:] == [rule]]
            assert occ, (atom, row, rule)
            q_, m_, st = next((o for o in occ if o[2]["rule"] == op), occ[0])
            a = where_step(q_, m_, st, rule)
        else:
            st = next((s for s in steps if s["rule"] == rule), None)
            assert st, (atom, row, rule, [s["rule"] for s in steps])
            a = single_step((qid, method), st, bank)
        a["written_anchor"] = atom
        return a

    # note 77 rule 3: a decision's Θ is the sampled bank's input tuples plus its declared domain
    inputs = construct.decision_inputs([q for q in bank if not q.get("written_anchor")], P)
    an = construct.anchor_order(R, construct.atom_of(spl), write, P, inputs=inputs)
    written = an["problems"]
    # Every atom gets a single-step problem written for it, so each node of the DAG has an item to pose and a
    # definition that is its step's (note 147 C5: nothing sampled crosses). A sampled problem that does the
    # step alone still places the atom in the order, but never stands as its anchor: one is written from the
    # step's first use on the traces, and the anchor points at it.
    aof = construct.atom_of(spl)
    base = set(P.BASE)
    alone = {q["written_anchor"] for q in written}
    for atom in sorted(spl["atoms"]):
        if atom in alone:
            continue
        rules = set(spl["atoms"][atom]["steps"])
        hit = next(((q["id"], t["method"], ty) for q in bank if not q.get("written_anchor")
                    for t in q.get("traces") or [] for st in t["steps"] for ty in construct.step_types([st], P) if ty in rules), None)
        if hit:
            w = write(atom, f"{hit[0]}/{hit[1]}", hit[2])
            if all(x["id"] != w["id"] for x in written):
                written.append(w)
            if atom in an["anchors"]:
                an["anchors"][atom] = w["id"]
    for q in written:
        (bdir / f"{q['id']}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
        rule = q["family"].split(":", 1)[1]
        fams.append({"id": q["family"], "givens": list(q["givens"]), "requested": f"the result of one step of {rule}",
                     "params": {}, "fixed": {}, "checker": q["family"], "method": None,
                     # the anchor's theta (the bank's input tuples) stays on the skill side, in the bank: the family's
                     # declaration is read by the problem side and carries no sampled value (procedure/tasks.md §3);
                     # a step's declared domain is in the step library
                     "written": "anchor written where missing (P step 4)"})
    fpath.write_text(json.dumps(fams, indent=1, ensure_ascii=False) + "\n")
    (PROC / "split.json").write_text(json.dumps(spl, indent=1) + "\n")
    (PROC / "anchors.json").write_text(json.dumps({"order": an["order"], "anchors": an["anchors"]}, indent=1) + "\n")
    print(f"{len(spl['atoms'])} atoms, {sum(1 for a in an['anchors'] if not any(q['id'] == an['anchors'][a] for q in written))} anchored by sampled problems, "
          f"{len(written)} single-step problems written")


def where_step(q, method, st, atom):
    """The anchor of a where-step (note 151 §5): the step inside the run of its method on the problem it comes
    from, every earlier step done (their results are on the page, as givens named by the step) and the step's
    inputs to be chosen. It is accepted when the inputs chosen are the method's: the stored step's."""
    steps = next(t for t in q["traces"] if t["method"] == method)["steps"]
    givens = dict(q["givens"])
    for s in steps:
        if s["id"] == st["id"]:
            break
        givens[s["id"]] = s["result"]
    step = {k: v for k, v in st.items() if k != "after"}
    step["inputs"] = [("given:" + r[5:]) if r.startswith("step:") else r for r in st["inputs"]]
    step["id"] = "s1"
    # a file name: the key's punctuation is dropped, and a digest of the key keeps two keys apart
    name = re.sub(r"[^A-Za-z0-9_.-]+", "-", atom).strip("-") + "-" + hashlib.sha1(atom.encode()).hexdigest()[:6]
    return {"id": f"anchor-{name}", "family": f"step:{atom}",
            "numbers": f"sampled (the work of {q['id']} before step {st['id']})",
            # the inputs the method chooses, which the checker accepts, and the operation done on them: not on
            # the page (the key names the operation as the method's text writes it, note 151 §4)
            "params": {"inputs": step["inputs"], "rule": st["rule"]}, "givens": givens, "traces": [{"method": "taught", "answer": "step:s1", "steps": [step]}]}


# Anchor reasons in the learner's terms, from what the anchor shows (review 3 L1, review 4): v the inputs,
# r the result. A rule not listed keeps its source reason when that names only what is shown.
if __name__ == "__main__":
    main()
