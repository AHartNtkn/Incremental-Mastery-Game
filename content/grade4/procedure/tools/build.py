"""Build the grade-4 domain files and the bank (procedure P steps 1 and 2).

    python3 content/grade4/procedure/tools/build.py

Reads domain/statements.json (each sampled problem's id, family, givens and
weight, written by the sample stage, domain/statements.py: never the item
table's standards, tags or answer formats, procedure/tasks.md row 2),
writes families.json and families.md from the catalogue, and
writes one bank problem per in-scope item part, each with its worked
solution written by the family's taught method (tools/teacher.py) and
step-checked as it is written. procedure/check.py checks the result.
"""
import itertools, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
import catalog, teacher
sys.path.insert(0, str(HERE.parents[3] / "procedure"))
import construct  # noqa: E402

STATEMENTS = json.loads((PROC / "domain" / "statements.json").read_text())


def families():
    out = []
    for fid, c in catalog.FAMILIES.items():
        out.append({"id": fid, "givens": c.givens, "requested": c.requested, "fixed": c.fixed, "checker": c.checker, "method": (c.solve.__doc__ or "").strip() or None})
    return out


def instance(fid, givens):
    """A sampled problem's givens, completed by its family."""
    cls = catalog.FAMILIES[fid]
    g = cls.complete(givens) if hasattr(cls, "complete") else dict(givens)
    return cls.finish(g)


def _accepts(rule, vals, option):
    """Whether production `rule` takes `option` on these inputs (in bounds and checked)."""
    q = teacher.P.PRODUCTIONS[rule]
    try:
        return q.get("picks") == option and q["in_bounds"](vals) and bool(q["check"](vals, option))
    except Exception:
        return False


def free_choices(written):
    """Drop every method choice a learner cannot get wrong (note 140, generalized; P "how skills are found":
    a skill is "something a learner can fail on its own"). A pick among methods is written as a step by the
    taught method wherever two are taught; it is kept only where it can be wrong:
      - where every option on its menu is a method that works on its inputs, no option is wrong (note 140);
      - where the method it picks works at every menu, over the bank, that offers it, picking it is never
        wrong, whatever the other options.
    The traces then part at their first differing step. `written`: [(problem, [(method, Trace)])]."""
    picks = {}
    for _, ts in written:
        for _, t in ts:
            for st in t.steps:
                for o in st.get("options") or []:
                    picks.setdefault(o, []).append(t.vals[st["id"]])
    by_pick = {}
    for r, q in teacher.P.PRODUCTIONS.items():
        if q.get("role") == "choose" and q.get("picks") is not None:
            by_pick.setdefault(q["picks"], []).append(r)
    never_wrong = {r for o, rs in by_pick.items() for r in rs
                   if picks.get(o) and all(any(_accepts(r2, v, o) for r2 in rs) for v in picks[o])}
    dropped = {}
    for _, ts in written:
        for _, t in ts:
            gone = set()
            for st in t.steps:
                q = teacher.P.PRODUCTIONS[st["rule"]]
                if q.get("role") != "choose" or q.get("picks") is None:
                    continue
                v = t.vals[st["id"]]
                free = all(any(_accepts(r, v, o) for r in by_pick.get(o, [])) for o in st["options"])
                if free or st["rule"] in never_wrong:
                    gone.add(st["id"])
                    dropped[st["rule"]] = dropped.get(st["rule"], 0) + 1
            if gone:
                _remove(t, gone)
    return dropped


def _value(t, ref):
    """The value a reference on the page holds."""
    kind, _, rest = ref.partition(":")
    name, _, comp = rest.partition("#")
    if kind == "place":
        return int(name)
    v = t.givens[name] if kind == "given" else next(x["result"] for x in t.steps if x["id"] == name)
    for c in comp.split("#") if comp else []:
        v = v[int(c)]
    return v


def no_rival(written):
    """Drop a where-step that no learner can get wrong: every way to take the step's inputs from the page (the
    givens and the results written before it, each whole and each part of one that has parts, of the sort
    each input takes: productions.PORTS, SORTS) that the operation applies to gives the result the method's
    inputs give, as its checker judges it (productions.where_ok). A choice that cannot be failed is no choice (note 140; eleventh review:
    the one picture on the page, a digit that becomes 0 whichever is taken). Returns how many were dropped."""
    S, PORTS, R = teacher.P.SORTS, teacher.P.PORTS, getattr(teacher.P, "REFINE", {})
    key = lambda v: json.dumps(v, sort_keys=True, default=str)

    def fit(tk, v):
        srt, ref, _, _ = tk
        try:
            return S[srt](v) and (ref is None or R[srt](v) in ref)
        except Exception:      # a value the sort's test cannot read is not of that sort
            return False
    def each(sig, vals):
        """The port of the signature each input fills, read in order (a repeated port takes inputs while they
        fit), or None when the inputs do not fill it."""
        out, i = [], 0
        for tk in sig:
            lo, hi, k = tk[2], tk[3], 0
            while i < len(vals) and (hi is None or k < hi) and fit(tk, vals[i]):
                out.append(tk)
                i, k = i + 1, k + 1
            if k < lo:
                return None
        return out if i == len(vals) else None
    n, occ, failable = 0, [], set()
    for _, ts in written:
        for _, t in ts:
            seen = {}

            def show(v):
                seen.setdefault(key(v), v)
                if isinstance(v, (list, tuple)):
                    for x in v:
                        seen.setdefault(key(x), x)
            for v in t.givens.values():
                show(v)
            for st in t.steps:
                for ax in st.get("aux") or []:
                    # a call's choice is of the call's inputs, for its operation and what the call gives
                    c = ax.get("call")
                    k = construct.aux_keys({"rule": st["rule"], "aux": [ax]})[0]
                    occ.append((st, ax, k))
                    if c and c.get("out") is None:
                        failable.add(k)
                        continue
                    ins, rule = (c["inputs"], ax["op"]) if c else (st["inputs"], st["rule"])
                    res = _value(t, c["out"]) if c else st["result"]
                    vals = [_value(t, r) for r in ins]
                    sigs = [[construct.parse_token(x) for x in ps] for ps in PORTS.get(rule, [])]
                    toks = next((m for m in (each(sg, vals) for sg in sigs) if m), None)
                    pools = [[v for v in seen.values() if fit(tk, v)] for tk in toks] if toks else None
                    size = 1
                    for pl in pools or []:
                        size *= len(pl)
                    if not (pools and size <= 20_000 and all(teacher.P.where_ok(rule, list(x), res) or not teacher.P.where_applies(rule, list(x))
                                                             for x in itertools.product(*pools))):
                        failable.add(k)
                show(st["result"])
    # a choice is one rule wherever it is made (note 151 R2), so it is dropped only where no occurrence of it can
    # be got wrong; one page whose values happen to leave no rival does not remove it (fourteenth review)
    for st, ax, k in occ:
        if k not in failable:
            n += 1
            st["aux"] = [a for a in st["aux"] if a is not ax]
            if not st["aux"]:
                del st["aux"]
    return n


def free_order(written):
    """Drop the where-step of a step outside every method that takes one part of a given, where the solution
    does the same step on every part of that given in the same input place (each candidate read, each model
    counted): any part first leads to a passing solution, so choosing one resolves nothing (note 140, as for
    method choices). Returns how many were dropped."""
    n = 0
    for _, ts in written:
        for _, t in ts:
            for st in t.steps:
                axs = st.get("aux") or []
                if not any("key" not in a for a in axs):
                    continue
                parts = [(j, r) for j, r in enumerate(st["inputs"]) if not (r.startswith("place:") or t._given_whole(r))]
                def every(j, r):
                    name, _, comp = r[6:].partition("#") if r.startswith("given:") else (None, "", "")
                    if not comp or not isinstance(t.givens.get(name), (list, tuple)):
                        return False
                    return all(any(x["rule"] == st["rule"] and len(x["inputs"]) > j and x["inputs"][j] == f"given:{name}#{k}"
                                   for x in t.steps) for k in range(len(t.givens[name])))
                if parts and all(every(j, r) for j, r in parts):
                    keep = [a for a in axs if "key" in a]
                    n += len(axs) - len(keep)
                    if keep:
                        st["aux"] = keep
                    else:
                        del st["aux"]
    return n


def _remove(t, gone):
    """Remove steps `gone` from a trace and renumber; a step that followed a removed decision follows what
    that decision followed."""
    succ = {}
    for st in t.steps:
        if st["id"] in gone:
            succ[st["id"]] = [a for a in st.get("after") or []]
    def resolve(refs):
        out = []
        for a in refs:
            sid = a.partition(":")[2]
            out += resolve(succ[sid]) if sid in succ else [a]
        return out
    kept = [st for st in t.steps if st["id"] not in gone]
    for st in kept:
        for i in st["inputs"]:
            assert i.partition("#")[0].partition(":")[2] not in gone, f"{st['rule']} reads a removed choice"
    new = {st["id"]: f"s{k + 1}" for k, st in enumerate(kept)}
    t.vals = {new[st["id"]]: t.vals[st["id"]] for st in kept}
    ren = lambda ref: (lambda base, sep, tail: f"step:{new[base[5:]]}" + sep + tail if base.startswith("step:") else ref)(*ref.partition("#"))
    order = {st["id"]: k for k, st in enumerate(t.steps)}
    for st in kept:
        for ax in st.get("aux") or []:
            c = ax.get("call")
            if c:      # an operation call's span, operands and result, renumbered
                lo = order[st["id"]]
                c["span"] = sum(1 for x in t.steps[lo:lo + c["span"]] if x["id"] not in gone)
                c["inputs"] = [ren(i) for i in c["inputs"]]
                c["out"] = ren(c["out"]) if c["out"] else None
    for st in kept:
        st["inputs"] = [ren(i) for i in st["inputs"]]
        if "after" in st:
            aft = list(dict.fromkeys(ren(a) for a in resolve(st["after"])))
            if aft:
                st["after"] = aft
            else:
                del st["after"]
        st["id"] = new[st["id"]]
    t.steps[:] = kept
    t.answer = [ren(a) for a in t.answer]


def main():
    fams = families()
    (PROC / "families.json").write_text(json.dumps(fams, indent=1, ensure_ascii=False) + "\n")
    used = {}
    for st in STATEMENTS:
        used.setdefault(st["family"], []).append(st["id"])
    md = ["# Grade 4 families (generated by tools/build.py)", "",
          "Each family is a sampled item's problem in our own words (note 39 S4, S5).",
          "Weights are in `statements.json`. Instances are in `../bank/`.", ""]
    for f in fams:
        md.append(f"## {f['id']}")
        md.append(f"Find {f['requested']}. Givens: {', '.join(f['givens'])}"
                  + (f" (fixed by the family: {', '.join(f'{k} = {v}' for k, v in f['fixed'].items())})" if f["fixed"] else "")
                  + f". Checker: `{f['checker']}`. Items: {', '.join(used.get(f['id'], [])) or 'none'}.")
        md.append("")
    (PROC / "families.md").write_text("\n".join(md))
    unused = [f["id"] for f in fams if f["id"] not in used]
    if unused:
        sys.exit(f"families with no item: {unused}")

    bank = PROC / "bank"
    bank.mkdir(exist_ok=True)
    for p in bank.glob("*.json"):
        p.unlink()
    written = []   # (problem without traces, [(method, Trace)])
    for st in STATEMENTS:
        key, fid = st["id"], st["family"]
        g = instance(fid, st["givens"])
        ts = list(catalog.FAMILIES[fid].solve_all(g))
        for method, t in ts:
            if t.givens != g:
                sys.exit(f"{key}: the solver changed the givens")
        written.append(({"id": key, "family": fid, "givens": g}, ts))
    # the bank extended (§7.3 step 1, "D extended by a generator"; LOG item 87): a problem of a sampled family,
    # written for it (no generator is built yet; its givens are in extend.json), whose worked solution shows a
    # step type its family's support uses and no sampled problem shows
    ext = PROC / "extend.json"
    for e in (json.loads(ext.read_text()) if ext.exists() else []):
        fid, g = e["family"], catalog.FAMILIES[e["family"]].finish(e["givens"])
        ts = list(catalog.FAMILIES[fid].solve_all(g))
        written.append(({"id": e["id"], "family": fid, "extends": True, "numbers": f"written for its family to extend the bank (no generator is built yet): it shows {e['type']}, which no sampled problem does",
                         "params": e.get("params", {}), "givens": g, "_type": e["type"]}, ts))
    dropped = free_choices(written)
    print(f"where-steps whose every order passes, not written (note 140): {free_order(written)}")
    print(f"where-steps no learner can get wrong, not written (note 140): {no_rival(written)}")
    n = 0
    for q, ts in written:
        typ = q.pop("_type", None)
        traces = []
        for method, t in ts:
            if t.answer != [f"step:{t.steps[-1]['id']}"]:
                sys.exit(f"{q['id']}: the trace does not end with the answer")
            if any(tr["steps"] == t.steps for tr in traces):
                continue        # the same worked solution reached by choices that were not written (note 140)
            if any(tr["method"] == method for tr in traces):
                method = f"{method} ({sum(tr['method'].startswith(method) for tr in traces) + 1})"
            traces.append({"method": method, "answer": t.answer[0], "steps": t.steps, "calls": t.nest})
        if typ is not None and not any(s["rule"] == typ for tr in traces for s in tr["steps"]):
            sys.exit(f"{q['id']}: its worked solution no longer shows {typ}; rewrite it in extend.json")
        q["traces"] = traces
        (bank / f"{q['id']}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
        n += 1
    if dropped:
        print("method choices no learner can get wrong, not written (note 140):",
              ", ".join(f"{r} {k}" for r, k in sorted(dropped.items())))
    print(f"{len(fams)} families, {n} bank problems")


if __name__ == "__main__":
    main()
