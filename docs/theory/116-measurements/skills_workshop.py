"""Second run of the stress test: moves are grade 4's whole-number skills (DAG nodes), each the operation its
worked solutions compute, in the ranges the sampled domain uses. Cards and a target; a move uses up its operands.
Metrics: moves, distinct skills, and the largest number written on the way (smaller is cheaper)."""
import itertools, json, random, sys
from collections import defaultdict

ref = json.load(open(sys.argv[1]))
start = ref["starts"][0]
built = dict(zip(start["order"], start["at"]))

def b(lo, hi): return lambda *x: all(lo <= v <= hi for v in x)
OPS = {  # node: (arity, run, in_bounds)
    "add_multi": (2, lambda a, c: a + c, lambda a, c: a >= 10 and c >= 10 and a + c <= 99999),
    "sub_multi": (2, lambda a, c: a - c, lambda a, c: a > c >= 10),
    "mul_1digit": (2, lambda a, c: a * c, lambda a, c: 10 <= a <= 9999 and 2 <= c <= 9),
    "mul_2by2": (2, lambda a, c: a * c, lambda a, c: 10 <= a <= 99 and 10 <= c <= 99),
    "mul_tens_by_ones": (2, lambda a, c: a * c, lambda a, c: a % 10 == 0 and 10 <= a <= 900 and 2 <= c <= 9),
    "div_exact": (2, lambda a, c: a // c, lambda a, c: 2 <= c <= 9 and a % c == 0 and a >= 10),
    "round": (1, lambda a: (a + 5) // 10 * 10, lambda a: a >= 10 and a % 10 != 0),
}
NODES = list(OPS)

def moves(st, ops):
    out = []
    for u in ops:
        ar, run, ok = OPS[u]
        idx = itertools.permutations(range(len(st)), ar)
        for ix in idx:
            v = [st[i] for i in ix]
            if ok(*v):
                r = run(*v)
                rest = tuple(c for k, c in enumerate(st) if k not in ix)
                out.append((u, tuple(sorted(rest + (r,))), r))
    return out

def solve(cards, target, ops, depth):
    layer = {(tuple(sorted(cards)), frozenset(), max(cards)): 1}
    best = defaultdict(int)
    for m in range(1, depth + 1):
        nxt = defaultdict(int)
        for (st, used, big), w in layer.items():
            for u, s2, r in moves(st, ops):
                nxt[(s2, used | {u}, max(big, r))] += w
        layer = nxt
        for (st, used, big), w in layer.items():
            if target in st: best[(m, len(used), big)] += w
        if len(layer) > 300000: return None
    pts = list(best)
    nd = sorted(p for p in pts if not any(q != p and all(a <= c for a, c in zip(q, p)) for q in pts))
    return nd, dict(best)

def rarity(cards, target, ops, nd, rnd, n=400, depth=6):
    """Share of random playouts that solve it, and of those the share landing on the front."""
    hit = on = 0
    for _ in range(n):
        st, used, big = tuple(sorted(cards)), set(), max(cards)
        for m in range(1, depth + 1):
            ms = moves(st, ops)
            if not ms: break
            u, st, r = rnd.choice(ms); used.add(u); big = max(big, r)
            if target in st:
                hit += 1; on += (m, len(used), big) in nd; break
    return hit / n, (on / hit if hit else 0)

def main():
    rnd = random.Random(2)
    N = int(sys.argv[2]); out = []; tries = 0
    while len(out) < N and tries < 30 * N:
        tries += 1
        ops = sorted(rnd.sample(NODES, rnd.choice([3, 4, 5])))
        cards = tuple(rnd.choice([rnd.randint(2, 9), rnd.randint(10, 99)]) for _ in range(rnd.choice([3, 4])))
        st = tuple(sorted(cards))
        for _ in range(rnd.choice([3, 4, 5])):
            ms = moves(st, ops)
            if not ms: break
            st = rnd.choice(ms)[1]
        target = max(st)
        if target in cards: continue
        s = solve(cards, target, ops, 5)
        if not s or not s[0]: continue
        nd, allp = s
        hit, on = rarity(cards, target, ops, set(nd), rnd)
        out.append({"ops": ops, "cards": list(cards), "target": target, "front": nd, "points": len(allp),
                    "minmoves": min(p[0] for p in nd), "random_solves": hit, "random_on_front": on,
                    "opens": 1 + max(built[u] for u in ops)})
    json.dump(out, open(sys.argv[3], "w"))
    from collections import Counter
    print("tries", tries, "candidates", len(out))
    print("front sizes", sorted(Counter(len(x["front"]) for x in out).items()))
    print("min moves", sorted(Counter(x["minmoves"] for x in out).items()))
    good = [x for x in out if len(x["front"]) >= 2 and x["minmoves"] >= 3 and x["random_on_front"] < 0.2]
    print("trade-off, >=3 moves, best rare in random play:", len(good))
    print("opening returns of those:", sorted(x["opens"] for x in good))
    for x in good[:8]: print(x["cards"], "->", x["target"], x["ops"], x["front"], round(x["random_on_front"], 3))

main()
