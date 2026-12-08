"""Split and anchor (procedure P steps 3 and 4; note 15 §7.3, §7.17 item 2).

    python3 content/grade4/procedure/tools/split_anchor.py   (after build.py)

Split. Σ_D is the set of non-base step types on the stored traces. Every
step type here is an execution, an inference, a recognition, a decision
(one type per decision, the option picked its result), or a where-step (the choice of a
step's inputs in a method, note 151 §4). Each has a problem in 𝒬 that
separates it (§7.15 items 9–10): a one-step type's holds it and no other
step type; a where-step's holds the choice and the one step it is made
for, every earlier result on the page. So no two step types are
inseparable and every atom is one step type. No merge is made, so no
stopping certificate is needed.

Anchor. Order the atoms so that each has an anchor: a bank problem whose
atoms are that atom plus earlier ones. Sampled problems are used first: in
each round, every atom that some sampled problem isolates on top of the
atoms already ordered is placed (in order of first use on the traces). When
no sampled problem isolates a new atom, an anchor is written where it is
missing (§7.3 step 4): the problem of one atom, chosen from the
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
import routes  # noqa: E402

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
    lib = routes.Library(P, bank, routes.load_hook(PROC))
    inst = routes.instances(bank, P)
    order = {"separated": 0, "stopped": 1, "unsearched": 1, "shortcut": 2}

    aof = construct.atom_of(spl)
    # the units on every worked solution a unit is used on: what a player who meets the unit holds is among
    # them (the DAG's edges are read off the same uses, note 156: a unit's predecessors are on all of them)
    holds = {}
    for b in bank:
        for t in b.get("traces") or []:
            us = {aof.get(x) for s in t["steps"] for x in construct.step_types([s], P)} - {None}
            for u in us:
                holds[u] = holds[u] & (us - {u}) if u in holds else us - {u}

    def search(a, unit):
        """How the route search judges the anchor a for unit (P §7.15 items 10, 12; note 158): 0 separated, 1 not
        settled, 2 a shortcut. The mask is the base, the units on every worked solution the unit is used on but
        its own (`holds`), and the units the anchor does beyond it. The gate's own mask (dag.py M(v)) is searched again by the dag stage, which
        reports what is left (routes.json)."""
        made = routes.unit_steps(unit, spl, a["traces"][0]["steps"], lib.forms)
        if not made:
            return 1
        # and what the anchor itself does beyond the unit, held before it is posed (dag.py C8, design A5)
        own = {aof.get(t) for x in a["traces"][0]["steps"] for t in construct.step_types([x], P)} - {unit, None}
        allowed = {r for r in P.PRODUCTIONS if r in P.BASE or aof.get(r) in holds.get(unit, set()) | own}
        others = [g for g in inst.get(a["family"][5:], []) if len(g) == len(a["givens"])]
        r = routes.separation(lib, P, lib.hook, a, {"id": a["family"], "checker": a["family"]}, allowed, made,
                              others=others)
        return order[r["status"]]

    def first_separated(cands, make, unit):
        """The first candidate, in the order given, whose anchor the search finds no shortcut for (§7.16 rule 11:
        a shortcut is fixed by choosing the problem; a search that stops finds nothing wrong, P §7.15 item
        12); where every one has a shortcut, the first."""
        first = None
        for c in cands:
            a = make(c)
            if search(a, unit) < 2:
                return a
            first = first or a
        return first

    def write(atom, row, rule):
        qid, method = row.split("/", 1)
        q = next(b for b in bank if b["id"] == qid)
        steps = next(t for t in q["traces"] if t["method"] == method)["steps"]
        if rule.startswith("aux:"):
            # the occurrence that poses the choice best: first the one where the fewest other ways to take the inputs
            # pass its checker (`passing`; sixteenth review: a two-option decision passed most guesses), then one
            # whose operation (`op`) is the one this choice is made
            # for most often on the traces, so the skill is taught where it is mostly used; then one that does that
            # operation in its own form (a fact, where the values gave the call one); then one the method's text
            # reached after making the same choice before (a later column, the next number tried), so the work on
            # the page holds wrong inputs to take; the first such in the bank's order
            occ = [(b, t["method"], s, k) for b in [q] + [x for x in bank if x is not q and not x.get("written_anchor")]
                   for t in b.get("traces") or [] if b is not q or t["method"] == method
                   for k, s in enumerate(t["steps"]) if rule in construct.aux_keys(s)]
            assert occ, (atom, row, rule)

            def op_of(s):
                ax = next(a for a in s["aux"] if construct.aux_keys({"rule": s["rule"], "aux": a}) == [rule])
                return ax.get("op") or s["rule"]
            uses = {}
            for _, _, s, _ in occ:
                uses[op_of(s)] = uses.get(op_of(s), 0) + 1

            def score(o):
                b, m, s, k = o
                op = op_of(s)
                steps = next(t for t in b["traces"] if t["method"] == m)["steps"]
                again = any(rule in construct.aux_keys(x) for x in steps[:k])
                return (passing(b, steps, k, s), -uses[op], s["rule"] != op, not again)
            a = first_separated(sorted(occ, key=score), lambda o: where_step(o[0], o[1], o[2], rule), rule)
        else:
            # a step is matched by the step type its line gives (construct.line_units): a choice by the option it
            # picks (P naming rule 3)
            own = lambda s: (construct.line_units(s, P) or [None])[0]
            st = next((s for s in steps if own(s) == rule), None)
            assert st, (atom, row, rule, [s["rule"] for s in steps])
            # the step where the row's problem makes it first, then every other stored application of it in the
            # bank's order, each posed alone with its own inputs
            occ = [((qid, method), st)] + [((b["id"], t["method"]), x) for b in bank if not b.get("written_anchor")
                                           for t in b.get("traces") or [] for x in t["steps"]
                                           if own(x) == rule and x is not st]
            a = first_separated(occ, lambda o: single_step(o[0], o[1], bank), atom)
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
            # what the anchor does beyond its atom (the operation's form it poses) is held before it is posed: the
            # DAG checks that (procedure/dag.py C8, design A5), so the form most uses take is posed (fifteenth review)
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


def passing(b, steps, k, s):
    """The share of the ways to take a choice's inputs from its page (the givens and the results before step k,
    each whole and each part, of the sort each input takes) that its checker accepts, among those its operation
    applies to (productions.where_ok, where_applies). 1 where they cannot be counted."""
    import itertools
    key = lambda v: json.dumps(v, sort_keys=True, default=str)
    seen = {}
    for v in list(b["givens"].values()) + [x["result"] for x in steps[:k]]:
        for x in [v] + (list(v) if isinstance(v, (list, tuple)) else []):
            seen.setdefault(key(x), x)
    S, R = P.SORTS, getattr(P, "REFINE", {})

    def fit(tk, v):
        try:
            return S[tk[0]](v) and (tk[1] is None or R[tk[0]](v) in tk[1])
        except Exception:
            return False

    def value(ref):
        kind, _, rest = ref.partition(":")
        name, _, comp = rest.partition("#")
        if kind == "place":
            return int(name)
        v = b["givens"][name] if kind == "given" else next(x["result"] for x in steps if x["id"] == name)
        for c in comp.split("#") if comp else []:
            v = v[int(c)]
        return v
    best = 1.0
    for ax in s.get("aux") or []:
        c = ax.get("call")
        if c and c.get("out") is None:
            continue
        rule, ins, res = (ax["op"], c["inputs"], value(c["out"])) if c else (s["rule"], s["inputs"], s["result"])
        vals = [value(r) for r in ins]
        for ps in P.PORTS.get(rule, []):
            toks = [construct.parse_token(x) for x in ps]
            if len(toks) != len(vals) or not all(t[2] == t[3] == 1 and fit(t, v) for t, v in zip(toks, vals)):
                continue
            pools = [[v for v in seen.values() if fit(t, v)] for t in toks]
            size = 1
            for pl in pools:
                size *= len(pl)
            if size > 20_000:
                continue
            ok = [x for x in itertools.product(*pools) if P.where_applies(rule, list(x))]
            if ok:
                best = min(best, sum(P.where_ok(rule, list(x), res) for x in ok) / len(ok))
    return best


def where_step(q, method, st, atom):
    """The anchor of a where-step (note 151 §5): the step inside the run of its method on the problem it comes
    from, every earlier step done (their results are on the page, as givens named by the step) and the step's
    inputs to be chosen. Its checker accepts inputs the operation applies to on which it gives what it gives on
    the method's (productions.where_ok): any valid choice passes, judged by its end state. A choice made
    for an operation call that took several steps (the values gave it a column method) is posed with the whole
    call: its anchor chooses the call's operands and does the operation on them."""
    steps = next(t for t in q["traces"] if t["method"] == method)["steps"]
    ax = next(a for a in st["aux"] if construct.aux_keys({"rule": st["rule"], "aux": a}) == [atom])
    c = ax.get("call")
    i = next(k for k, s in enumerate(steps) if s["id"] == st["id"])
    seg = steps[i:i + c["span"]] if c and c["out"] and (c["span"] > 1 or c["inputs"] != st["inputs"]) else [st]
    if len(seg) > 1:      # posed up to the step that gives the call's result: what follows it is not asked
        last = c["out"][5:].partition("#")[0]
        seg = seg[:next(k for k, s in enumerate(seg) if s["id"] == last) + 1]
    givens = dict(q["givens"])
    for s in steps[:i]:
        givens[s["id"]] = s["result"]
    new = {s["id"]: f"s{k + 1}" for k, s in enumerate(seg)}

    def ref(r):
        if not r.startswith("step:"):
            return r
        base, sep, tail = r[5:].partition("#")
        return f"step:{new[base]}{sep}{tail}" if base in new else "given:" + r[5:]
    out = []
    for s in seg:
        x = {k: v for k, v in s.items() if k not in ("after", "aux")}
        x["inputs"] = [ref(r) for r in s["inputs"]]
        x["id"] = new[s["id"]]
        aft = [ref(a) for a in s.get("after") or [] if a.partition(":")[2] in new]
        if aft:
            x["after"] = aft
        # the anchor makes the choice it is for; the choices inside the operation it does stay theirs
        own = [ax] if s is st else list(s.get("aux") or [])
        if own:
            x["aux"] = [{k: v for k, v in a.items() if k != "call"} for a in own]
        out.append(x)
    if len(seg) > 1:
        chosen, rule, answer = [ref(r) for r in c["inputs"]], ax.get("op") or st["rule"], ref(c["out"])
    else:
        chosen, rule, answer = out[0]["inputs"], st["rule"], "step:s1"
    # a file name: the key's punctuation is dropped, and a digest of the key keeps two keys apart
    name = re.sub(r"[^A-Za-z0-9_.-]+", "-", atom).strip("-") + "-" + hashlib.sha1(atom.encode()).hexdigest()[:6]
    return {"id": f"anchor-{name}", "family": f"step:{atom}",
            "numbers": f"{'written to extend the bank' if q.get('extends') else 'sampled'} (the work of {q['id']} before step {st['id']})",
            # the inputs the method chooses, which the checker accepts, and the operation done on them: not on
            # the page (the key names the operation as the method's text writes it, note 151 §4)
            "params": {"inputs": chosen, "rule": rule}, "givens": givens,
            "traces": [{"method": "taught", "answer": answer, "steps": out}]}


if __name__ == "__main__":
    main()
