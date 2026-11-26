"""Extend the bank by the generator (note 15 §7.3 step 1) so that every step type in a family's
support has a sampled problem that shows it.

    python3 content/grade4/procedure/tools/extend.py FAMILY:TYPE [FAMILY:TYPE ...]
    python3 content/grade4/procedure/tools/extend.py FAMILY:@gate   (a realization whose lesson adds one unit)
    python3 content/grade4/procedure/tools/extend.py FAMILY:@stated (a stated-method realization, note 72 rule 2)

Σ_D is taken over the whole support of D (§7.3), and the families' generators are D's support. A step
type that the support uses but no item's problem shows would have no unit and no template. For each
(family, type) named, the family's own draw is run from a fixed seed until an instance's worked solution
shows the type; its givens are written to domain/extend.json, and tools/build.py writes it into the bank
as a generated problem. The certificates (tools/certify.py, tools/prove.py) name the pairs needed.
"""
import json, pathlib, random, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
import catalog as C          # noqa: E402
import certify as CE         # noqa: E402

OUT = PROC / "domain" / "extend.json"
TRIES = 5_000_000
GATE_DRAWS = 200_000


def find(fid, rule):
    cls = C.FAMILIES[fid]
    r = random.Random(f"extend:{fid}:{rule}")
    kws = CE.grid(cls)
    for i in range(TRIES):
        g = cls.draw(r, **kws[i % len(kws)])
        if not g:
            continue
        if any(s["rule"] == rule for _, t in cls.solve_all(g) for s in t.steps):
            # the numbers only: the story and the fixed givens are written again from them (cls.finish)
            return {k: v for k, v in g.items() if k != "story" and k not in cls.fixed}, kws[i % len(kws)]
    raise SystemExit(f"{fid}: no draw in {TRIES:,} shows {rule}")


def find_gate(fid):
    """FAMILY:@gate (note 15 §7.14 items 1 and 4; §7.15 item 1): an instance of the family with a stored
    method that adds at most one unit to the units every method shares, so that the family's lesson can
    introduce one unit. Of the first GATE_DRAWS draws from a fixed seed, the least by the DAG's own order
    of realizations (procedure/dag.py _size_key: longest method, total steps, the steps' rules)."""
    sys.path.insert(0, str(PROC.parents[2] / "procedure"))
    import construct
    aof = construct.atom_of(json.loads((PROC / "split.json").read_text()))
    base = set(construct.signature(PROC).BASE)
    cls = C.FAMILIES[fid]
    r = random.Random(f"extend:{fid}:@gate")
    kws = CE.grid(cls)
    best = None
    for i in range(GATE_DRAWS):
        g = cls.draw(r, **kws[i % len(kws)])
        if not g:
            continue
        ms = [t.steps for _, t in cls.solve_all(g)]
        U = [frozenset(aof[s["rule"]] for s in st if s["rule"] not in base) for st in ms]
        common = frozenset.intersection(*U)
        if min(len(u - common) for u in U) > 1:
            continue
        key = (max(len(st) for st in ms), sum(len(st) for st in ms), json.dumps(sorted(s["rule"] for st in ms for s in st)))
        if best is None or key < best[0]:
            best = (key, {k: v for k, v in g.items() if k != "story" and k not in cls.fixed}, kws[i % len(kws)])
    if best is None:
        raise SystemExit(f"{fid}: no draw in {GATE_DRAWS:,} has a method adding at most one unit to the shared ones")
    return best[1], best[2]


def find_stated(fid):
    """FAMILY:@stated (note 72 rule 2): the least single-method realization, in dag.py's order of
    realizations (one method: its steps, then the steps' rules), over the first GATE_DRAWS draws from a
    fixed seed. Returns the instance's numbers, the draw's arguments and the method's plan picks."""
    cls = C.FAMILIES[fid]
    r = random.Random(f"extend:{fid}:@stated")
    kws = CE.grid(cls)
    best = None
    for i in range(GATE_DRAWS):
        g = cls.draw(r, **kws[i % len(kws)])
        if not g:
            continue
        for label, t in cls.solve_all(g):
            key = (len(t.steps), json.dumps(sorted(s["rule"] for s in t.steps)))
            if best is None or key < best[0]:
                # the plan: the picks where more than one taught method applies (Trace.pick), or, for a family
                # whose solve_all names its methods itself, the method's name
                plan = [[k, o] for k, o, *_ in t.taken] or [["method", label.partition(": ")[2]]]
                best = (key, {k: v for k, v in g.items() if k != "story" and k not in cls.fixed}, kws[i % len(kws)], plan, label)
    return best[1], best[2], best[3], best[4]


def _save(entry):
    """Add one entry to domain/extend.json as soon as it is found (several runs may add at once)."""
    import fcntl
    with open(OUT.with_suffix(".lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        have = json.loads(OUT.read_text()) if OUT.exists() else []
        if all((e["family"], e["type"]) != (entry["family"], entry["type"]) for e in have):
            have.append(entry)
            have.sort(key=lambda e: e["id"])
            OUT.write_text(json.dumps(have, indent=1, ensure_ascii=False, default=str) + "\n")


def main(pairs):
    have = json.loads(OUT.read_text()) if OUT.exists() else []
    known = {(e["family"], e["type"]) for e in have}
    for p in pairs:
        fid, rule = p.split(":", 1)
        if (fid, rule) in known:
            continue
        if rule == "@stated":
            g, kw, plan, label = find_stated(fid)
            _save({"id": f"GEN-stated-{fid}", "family": fid, "type": rule, "plan": plan, "method": label, "params": kw, "givens": g})
            print(f"{fid}: stated method {[o for _, o in plan]} on {g}", flush=True)
            continue
        g, kw = find_gate(fid) if rule == "@gate" else find(fid, rule)
        _save({"id": f"GEN-{fid}-{rule.lstrip('@')}", "family": fid, "type": rule, "params": kw, "givens": g})
        print(f"{fid}: {rule} shown by {g}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
