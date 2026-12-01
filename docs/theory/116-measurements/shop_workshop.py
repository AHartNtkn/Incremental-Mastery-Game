"""Family with a built-in trade-off: a workshop with a card shop. Cards can be bought (a move, at a price: the
number of digits the card has); skills combine cards. Metrics: moves, coins spent. Buying a big card saves moves
and costs more, so the metrics conflict by construction."""
import itertools, json, random, sys
from collections import defaultdict
sys.path.insert(0, ".")
import importlib.util
spec = importlib.util.spec_from_file_location("sw", "gen2.py")
src = open("gen2.py").read().split("def main():")[0]
ns = {}; exec(compile(src.replace("ref = json.load(open(sys.argv[1]))", "ref = json.load(open('g4-path.json'))"), "sw", "exec"), ns)
OPS, moves = ns["OPS"], ns["moves"]
built = ns["built"]
SHOP = [d for d in range(2, 10)] + [10 * d for d in range(1, 10)] + [100 * d for d in range(1, 10)]
price = lambda c: len(str(c))

def solve(cards, target, ops, depth, maxcards=4):
    layer = {(tuple(sorted(cards)), 0): 1}
    best = defaultdict(int)
    for m in range(1, depth + 1):
        nxt = defaultdict(int)
        for (st, cost), w in layer.items():
            for u, s2, r in moves(st, ops): nxt[(s2, cost)] += w
            if len(st) < maxcards:
                for c in SHOP: nxt[(tuple(sorted(st + (c,))), cost + price(c))] += w
        layer = nxt
        for (st, cost), w in layer.items():
            if target in st: best[(m, cost)] += w
    pts = list(best)
    return sorted(p for p in pts if not any(q != p and q[0] <= p[0] and q[1] <= p[1] for q in pts)), best

rnd = random.Random(3); out = []
NODES = list(OPS)
for t in range(int(sys.argv[1])):
    ops = sorted(rnd.sample(NODES, rnd.choice([2, 3, 4])))
    target = rnd.choice([rnd.randint(100, 999), rnd.randint(1000, 5000)])
    if target in SHOP: continue
    nd, best = solve((), target, ops, 6)
    if not nd: continue
    out.append({"ops": ops, "target": target, "front": nd, "opens": 1 + max(built[u] for u in ops)})
from collections import Counter
print("candidates", len(out), "front sizes", sorted(Counter(len(x["front"]) for x in out).items()))
print("min moves", sorted(Counter(x["front"][0][0] for x in out).items()))
for x in out[:10]: print(x)
json.dump(out, open("cands3.json", "w"))
