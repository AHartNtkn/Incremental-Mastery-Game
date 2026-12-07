"""Draft each one-step skill's problems for the writer to look at (P, locked, "A skill's problems"; tasks.md row 6).

    python3 tools/propose.py [node ...]      (after tools/hosts.py; writes problems/<node>.json)

A draft, not a decision: every problem it writes is read by the writer, rendered, before release, and the
writer edits the file where a problem is not one to be proud of. The choice is made so the locked
section's tests are met where the step's inputs allow it:

  - Made for this skill: the step's inputs, in its own form, as the taught methods meet it on host problems
    (tools/hosts.py), so nothing beyond the skill is needed.
  - It must take the skill to pass: a problem a listed wrong method passes (wrong.py) is not taken; where
    the step's answer can differ from every value on the page, problems whose answer is one of their inputs
    are taken last, so copying an input fails (note 158 §3); answer classes are taken in turn, so no answer
    sheet passes more than its share (note 136 §3).
  - It covers the whole skill: every option of a decision, and every result class the hosts show, before any
    class twice.
  - Memory can't stand in for skill: POOL_PROBLEMS problems where the step's inputs give that many; a step
    with a declared finite domain is posed whole (note 137 §3 rule 2), every tuple once.

Each problem's `why` says which of these it is there for, computed from the problem.
"""
import json
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
import productions as P   # noqa: E402
import problems as T      # noqa: E402
import wrong as W         # noqa: E402

OCC = PROC / "hosts" / "occurrences.json"


def flat(v):
    if isinstance(v, dict):
        for x in v.values():
            yield from flat(x)
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from flat(x)
    else:
        yield v


def answer_on_page(ins, r):
    """Is the step's answer, or every part of it, already among the inputs shown (copying passes it)?"""
    shown = {json.dumps(x, sort_keys=True) for x in ins} | {json.dumps(x, sort_keys=True) for x in flat(ins)}
    if json.dumps(r, sort_keys=True) in shown:
        return True
    # a list each of whose entries is shown (n written as n/n, a pair of inputs) is copied entry by entry
    return isinstance(r, list) and bool(r) and all(json.dumps(x, sort_keys=True) in shown for x in r)


def size_key(ins):
    """A rough size of a problem's inputs, to spread the draft over small and large ones."""
    nums = [abs(x) for x in flat(ins) if isinstance(x, (int, float)) and not isinstance(x, bool)]
    return max(nums) if nums else 0


def candidates(rule, occ):
    pr = P.PRODUCTIONS[rule]
    defn = T.anchor_step(rule)
    if "domain" in pr:
        # a decision whose definition leaves its options to each problem states them as the methods do
        own = {}
        for o in occ.get(rule, []):
            own = {k: o[k] for k in ("options", "feature") if k in o and k not in defn}
            if own:
                break
        return [{"inputs": list(t), **own} for t in pr["domain"]], True
    seen, out = set(), []
    for o in occ.get(rule, []):
        p = {"inputs": o["inputs"]}
        for k in ("options", "feature"):
            if k in o and k not in defn:
                p[k] = o[k]
        # a problem is its inputs: where the production checks rather than computes, the hosts' results
        # are each one answer it accepts, and the first met is the one written
        k = json.dumps(p, sort_keys=True, default=str)
        if "run" not in pr:
            p["result"] = o["result"]
        if k not in seen:
            seen.add(k)
            out.append(p)
    # a step whose inputs are all whole numbers in fixed positions: each position's values, as the methods
    # meet them, recombined, so the answer classes are not only the ones the hosts happen to pair
    occs = occ.get(rule, [])
    if pr.get("arity") and occs and "run" in pr and all(
            len(o["inputs"]) == pr["arity"] and all(isinstance(x, int) and not isinstance(x, bool) for x in o["inputs"]) for o in occs):
        import itertools
        cols = [sorted({o["inputs"][i] for o in occs}) for i in range(pr["arity"])]
        combos = list(itertools.product(*cols))
        random.Random(rule).shuffle(combos)
        for c in combos[:3000]:
            p = {"inputs": list(c)}
            k = json.dumps(p, sort_keys=True)
            if k not in seen and ("in_bounds" not in pr or pr["in_bounds"](list(c))):
                seen.add(k)
                out.append(p)
    return out, False


def why(rule, p, r, dec, on_page, beats):
    bits = []
    if dec:
        bits.append(f"shows the outcome '{r}'")
    elif isinstance(r, (int, str, bool)):
        bits.append(f"answer {json.dumps(r, ensure_ascii=False)}")
    else:
        bits.append("answer " + json.dumps(r, ensure_ascii=False))
    if not on_page and not dec:
        bits.append("not among its inputs, so copying an input fails")
    for b in beats:
        bits.append(f"the wrong method '{b}' gives another answer")
    return "; ".join(bits)


def propose(nid, occ, n_want):
    rule = nid
    cands, whole = candidates(rule, occ)
    dec = T.anchor_step(rule).get("kind") == "decision"
    wrongs = W.WRONG.get(nid, [])
    rows = []
    for p in cands:
        try:
            g, traces, passes = T.solve_step(rule, p)
        except T.Refused:
            continue
        r = traces[0]["steps"][-1]["result"]
        beats, bad = [], False
        for w in wrongs:
            try:
                a = w["answer"](p["inputs"])
            except Exception:
                a = None
            if a is not None and passes(a):
                bad = True
            elif a is not None:
                beats.append(w["name"])
        if bad:
            continue
        rows.append((p, r, answer_on_page(p["inputs"], r), beats))
    if whole:
        chosen = rows
    else:
        rnd = random.Random(nid)
        rnd.shuffle(rows)
        # answer classes in turn; within a class, problems copying fails first, then spread by size
        by = {}
        for row in rows:
            by.setdefault(json.dumps(row[1], sort_keys=True, default=str), []).append(row)
        for k in by:
            xs = sorted(by[k], key=lambda x: (x[2], size_key(x[0]["inputs"])))
            # spread: alternate from the small and large ends among those copying fails
            by[k] = xs
        classes = sorted(by, key=lambda k: (all(x[2] for x in by[k]), rnd.random()))
        chosen, i = [], 0
        while len(chosen) < n_want and any(by[k] for k in classes):
            k = classes[i % len(classes)]
            if by[k]:
                chosen.append(by[k].pop(0 if len(chosen) % 2 == 0 else -1) if not by[k][0][2] and not by[k][-1][2] else by[k].pop(0))
            i += 1
    out = []
    for p, r, on_page, beats in chosen:
        out.append({**p, "why": why(rule, p, r, dec, on_page, beats)})
    return out, whole, len(rows)


def main(argv):
    occ = json.loads(OCC.read_text())
    nodes, _ = T.dag()
    todo = argv or sorted(n for n in nodes if not n.startswith("aux:"))
    for nid in todo:
        if nid.startswith("aux:"):
            print(f"{nid}: a where-step; not drafted here")
            continue
        probs, whole, avail = propose(nid, occ, T.POOL_PROBLEMS)
        (T.SRC / f"{nid}.json").write_text(json.dumps({"node": nid, "problems": probs}, ensure_ascii=False, indent=1) + "\n")
        print(f"{nid:28} {len(probs):>3} drafted of {avail} distinct" + ("  (whole domain)" if whole else ""))




# ---- where-steps (note 151 §5): a host problem, the method run on it, and which choice is posed

def carriers(page):
    """What the page shows that a step can take: each value, and each cell of a value with cells."""
    out = []
    for k, v in page.items():
        if isinstance(v, (dict,)) or (isinstance(v, list) and v and isinstance(v[0], dict)):
            continue
        out.append((f"given:{k}", v))
        if isinstance(v, list):
            out += [(f"given:{k}#{i}", x) for i, x in enumerate(v)]
    return out


def rivals(choice, page, r, limit=6000):
    """Other choices of the operation's inputs, among the page's carriers, on which the operation gives the
    posed answer (so taking them passes without making the choice): their count, and whether the answer is
    itself a value on the page (copying it passes). A carrier holding the same value as one the method took
    is the same choice (a number shown twice), so it is not a rival."""
    import itertools
    op, own = choice["op"], choice["inputs"]
    cs = carriers(page)
    shown = {json.dumps(v, sort_keys=True) for _, v in cs}
    copy = json.dumps(r, sort_keys=True) in shown
    val = dict(cs)
    if any(x not in val for x in own) or not 1 <= len(own) <= 3:
        return None, copy
    mine = sorted(json.dumps(val[x], sort_keys=True) for x in own)
    hits, tried, seen = 0, 0, set()
    for tup in itertools.permutations(cs, len(own)):
        vs = [v for _, v in tup]
        k = json.dumps(vs, sort_keys=True)
        if k in seen:
            continue
        seen.add(k)
        if sorted(json.dumps(v, sort_keys=True) for v in vs) == mine:
            continue
        tried += 1
        if tried > limit:
            break
        if P.where_ok(op, vs, r):
            hits += 1
    return hits, copy


def propose_where(nid, where, hosts, n_want, sample=120):
    rnd = random.Random(nid)
    occs = list({json.dumps(o, sort_keys=True): o for o in where.get(nid, [])}.values())
    rnd.shuffle(occs)
    nodes, base = T.dag()
    rows = []
    free = 0
    for o in occs[:sample * 20]:
        h = hosts[o["host"]]
        p = {"kind": h["kind"], "host": h["givens"], "method": o["method"], "at": o["at"]}
        try:
            page, traces, _ = T.solve_where(nid, p)
            needs, _ = T.PR.needs_of(nodes, base, nid, {s["rule"] for s in traces[0]["steps"]} | set(traces[0]["choices"]))
        except (T.Refused, T.PR.Refused):
            continue
        posed = traces[0]["steps"]
        r = next(x["result"] for x in posed if f"step:{x['id']}" == traces[0]["answer"])
        rv, copy = rivals(T.solve_where.last, page, r)
        rows.append({"p": p, "r": r, "needs": needs, "rivals": rv, "copy": copy, "size": len(page),
                     "dec": [x["result"] for x in posed if x.get("kind") == "decision"]})
        free += not needs
        if len(rows) >= sample and free >= 2 * n_want or len(rows) >= 6 * sample:
            break
    # a problem another choice passes doesn't count as evidence (locked): left out wherever enough remain
    clean = [x for x in rows if not x["rivals"]]
    if len(clean) >= n_want:
        rows = clean
    # the best first: needing nothing beyond the skill, no rival choice, the answer not on the page, a small page
    rows.sort(key=lambda x: (bool(x["needs"]), (x["rivals"] or 0) > 0, bool(x["copy"]), x["size"]))
    chosen, fams, classes = [], {}, {}
    for pass_ in range(3):
        for x in rows:
            if len(chosen) >= n_want or x in chosen:
                continue
            c = json.dumps(x["r"], sort_keys=True, default=str)
            # first pass: one per host kind and answer; then fill
            if pass_ == 0 and (fams.get(x["p"]["kind"], 0) >= 2 or classes.get(c, 0) >= 2):
                continue
            if pass_ == 1 and (fams.get(x["p"]["kind"], 0) >= 6):
                continue
            chosen.append(x)
            fams[x["p"]["kind"]] = fams.get(x["p"]["kind"], 0) + 1
            classes[c] = classes.get(c, 0) + 1
    out = []
    for x in chosen:
        bits = [f"choose what to use on the work so far; answer {json.dumps(x['r'], ensure_ascii=False)}"]
        if x["rivals"] == 0:
            bits.append("no other choice of what is on the page gives it")
        elif x["rivals"]:
            bits.append(f"{x['rivals']} other choices on the page give it too")
        if x["copy"]:
            bits.append("the answer is also on the page")
        if x["needs"]:
            bits.append("needs " + ", ".join(x["needs"]))
        out.append({**x["p"], "why": "; ".join(bits)})
    return out, len(rows)


def main_where(argv):
    where = json.loads((PROC / "hosts" / "where.json").read_text())
    hosts = json.loads((PROC / "hosts" / "hosts.json").read_text())
    nodes, _ = T.dag()
    todo = argv or sorted(n for n in nodes if n.startswith("aux:") and nodes[n].get("families"))
    for nid in todo:
        probs, avail = propose_where(nid, where, hosts, T.POOL_PROBLEMS)
        (T.SRC / f"{nid}.json").write_text(json.dumps({"node": nid, "problems": probs}, ensure_ascii=False, indent=1) + "\n")
        print(f"{nid:34} {len(probs):>3} drafted of {avail} built")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--where"]:
        main_where(sys.argv[2:])
    else:
        main(sys.argv[1:])
