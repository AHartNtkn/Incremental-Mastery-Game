"""Stress test of the puzzle-creation procedure (the project lead 2026-11-26, verbatim 910): generate many candidates from
grade 4's kit, solve each to its Pareto front, measure, and select a set. Family tried: a number workshop.
Cards on the table; each move applies one learned unit (a production of content/grade4/procedure/productions.py)
to cards, which are used up, and puts the result down. Make the target. Metrics: moves, distinct units used."""
import itertools, json, random, sys
from collections import defaultdict

REPO = sys.argv[1]
sys.path.insert(0, f"{REPO}/content/grade4/procedure")
import productions as P

dag = json.load(open(f"{REPO}/content/grade4/dag.json"))
ref = json.load(open(sys.argv[2]))
start = ref["starts"][0]
built_at = dict(zip(start["order"], start["at"]))
intro = {n["newUnit"]: n["id"] for n in dag["nodes"] if n.get("newUnit")}

def ok(name, v):
    d = P.PRODUCTIONS[name]
    try:
        return bool(d["in_bounds"](v)) if "in_bounds" in d else True
    except Exception:
        return False

def run(name, v):
    r = P.PRODUCTIONS[name]["run"](v)
    return r if isinstance(r, int) and not isinstance(r, bool) and 0 <= r <= 100000 else None

# Units usable on whole numbers: execute productions of arity 1 or 2 whose run gives a whole number on some small input.
UNARY, BINARY = [], []
for k, d in P.PRODUCTIONS.items():
    if d.get("role") != "execute" or "run" not in d or k in ("copy", "ans.state") or k not in intro:
        continue
    a = d.get("arity")
    probe = [(x,) for x in range(0, 60)] if a == 1 else [(x, y) for x in range(0, 30) for y in range(0, 30)] if a == 2 else []
    hits = 0
    for v in probe:
        if ok(k, list(v)):
            try:
                if run(k, list(v)) is not None: hits += 1
            except Exception:
                pass
    if hits >= 5:
        (UNARY if a == 1 else BINARY).append(k)
UNITS = UNARY + BINARY

def opening(units):
    """The return after the last node introducing one of the units is built (note 88 §4c)."""
    return 1 + max(built_at[intro[u]] for u in units)

def moves_from(cards, units):
    out = []
    n = len(cards)
    for u in units:
        if u in UNARY:
            for i in range(n):
                v = [cards[i]]
                if ok(u, v):
                    try: r = run(u, v)
                    except Exception: r = None
                    if r is not None and r != cards[i]:
                        rest = cards[:i] + cards[i + 1:]
                        out.append((u, tuple(sorted(rest + (r,)))))
        else:
            for i, j in itertools.permutations(range(n), 2):
                v = [cards[i], cards[j]]
                if ok(u, v):
                    try: r = run(u, v)
                    except Exception: r = None
                    if r is not None:
                        rest = tuple(c for k, c in enumerate(cards) if k not in (i, j))
                        out.append((u, tuple(sorted(rest + (r,)))))
    return out

def front(cards, target, units, depth):
    """Pareto front over (moves, distinct units) of every solution up to `depth` moves, with route counts."""
    layer = {(tuple(sorted(cards)), frozenset()): 1}
    best = {}  # (moves, distinct) -> routes
    seen_any = set()
    for m in range(1, depth + 1):
        nxt = defaultdict(int)
        for (st, used), w in layer.items():
            for u, s2 in moves_from(st, units):
                key = (s2, used | {u})
                nxt[key] += w
        layer = nxt
        for (st, used), w in layer.items():
            if target in st:
                best[(m, len(used))] = best.get((m, len(used)), 0) + w
        if len(layer) > 400000:
            return None
    pts = sorted(best)
    nd = [p for p in pts if not any(q != p and q[0] <= p[0] and q[1] <= p[1] for q in pts)]
    return {"front": nd, "routes": {f"{p[0]},{p[1]}": best[p] for p in nd}, "all": len(pts)}

def main():
    rnd = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    N = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    cands = []
    tries = 0
    while len(cands) < N and tries < N * 20:
        tries += 1
        units = sorted(rnd.sample(UNITS, rnd.choice([3, 4, 5])))
        cards = tuple(rnd.randint(1, 9) for _ in range(rnd.choice([3, 4])))
        # a target the units can reach: a random walk of 3-5 moves
        st = tuple(sorted(cards))
        for _ in range(rnd.choice([3, 4, 5])):
            ms = moves_from(st, units)
            if not ms: break
            st = rnd.choice(ms)[1]
        target = max(st)
        if target in cards or target < 10:
            continue
        f = front(cards, target, units, 5)
        if not f or not f["front"]:
            continue
        cands.append({"units": units, "cards": list(cards), "target": target, "opens": opening(units), **f})
    json.dump({"units_usable": UNITS, "tries": tries, "candidates": cands}, open(sys.argv[5], "w"))
    print("usable units", len(UNITS), UNITS)
    print("tries", tries, "candidates", len(cands))

main()
