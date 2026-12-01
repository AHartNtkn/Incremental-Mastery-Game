"""Family 'heavy or light': skills differ in the work each application takes (commits, roughly the digits it
writes). A target can be reached in few heavy applications or many light ones. Metrics: moves, total work."""
import itertools, json, random, sys
from collections import defaultdict
D = lambda x: len(str(x))
OPS = {
 "add_multi": (2, lambda a, c: a + c, lambda a, c: a >= 10 and c >= 10 and a + c <= 99999, lambda a, c: D(a + c) + max(D(a), D(c)) - 1),
 "sub_multi": (2, lambda a, c: a - c, lambda a, c: a > c >= 10, lambda a, c: D(a) + D(a) - 1),
 "mul_1digit": (2, lambda a, c: a * c, lambda a, c: 10 <= a <= 9999 and 2 <= c <= 9, lambda a, c: D(a * c) + D(a) - 1),
 "mul_2by2": (2, lambda a, c: a * c, lambda a, c: 10 <= a <= 99 and 10 <= c <= 99, lambda a, c: 4 + 3 + 3 + D(a * c)),
 "pv.times10": (1, lambda a: a * 10, lambda a: 1 <= a <= 9999, lambda a: 1),
 "mul.double": (1, lambda a: a * 2, lambda a: 1 <= a <= 9999, lambda a: D(2 * a)),
 "div_exact": (2, lambda a, c: a // c, lambda a, c: 2 <= c <= 9 and a % c == 0 and a >= 10, lambda a, c: 2 * D(a)),
}
def moves(st, ops):
    for u in ops:
        ar, run, ok, cost = OPS[u]
        for ix in itertools.permutations(range(len(st)), ar):
            v = [st[i] for i in ix]
            if ok(*v):
                r = run(*v); rest = tuple(c for k, c in enumerate(st) if k not in ix)
                yield u, tuple(sorted(rest + (r,))), cost(*v)
def solve(cards, target, ops, depth):
    layer = {(tuple(sorted(cards)), 0): 1}; best = defaultdict(int)
    for m in range(1, depth + 1):
        nxt = defaultdict(int)
        for (st, w), n in layer.items():
            for u, s2, c in moves(st, ops): nxt[(s2, w + c)] += n
        layer = nxt
        for (st, w), n in layer.items():
            if target in st: best[(m, w)] += n
        if len(layer) > 300000: break
    pts = list(best)
    return sorted(p for p in pts if not any(q != p and q[0] <= p[0] and q[1] <= p[1] for q in pts))
rnd = random.Random(5); out = []
for t in range(int(sys.argv[1])):
    ops = sorted(rnd.sample(list(OPS), rnd.choice([3, 4, 5])))
    cards = tuple(rnd.choice([rnd.randint(2, 9), rnd.randint(11, 99)]) for _ in range(rnd.choice([2, 3])))
    st = tuple(sorted(cards))
    for _ in range(rnd.choice([3, 4])):
        ms = list(moves(st, ops))
        if not ms: break
        st = rnd.choice(ms)[1]
    target = max(st)
    if target in cards: continue
    nd = solve(cards, target, ops, 6)
    if nd: out.append({"ops": ops, "cards": list(cards), "target": target, "front": nd})
from collections import Counter
print(len(out), "front sizes", sorted(Counter(len(x["front"]) for x in out).items()))
print("min moves", sorted(Counter(x["front"][0][0] for x in out).items()))
for x in [x for x in out if len(x["front"]) >= 3][:8]: print(x)
json.dump(out, open("cands4.json", "w"))
