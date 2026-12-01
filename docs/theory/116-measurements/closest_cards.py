"""Family 'make it close with few cards': digit cards; build two numbers from them (each card once) and combine
them with a learned operation; aim at a target. Metrics: distance from the target, cards used. Getting closer
takes more digits, so the metrics conflict by construction."""
import itertools, json, random, sys
from collections import Counter
OPS = {"add_multi": lambda a, b: a + b, "sub_multi": lambda a, b: a - b, "mul_1digit": lambda a, b: a * b if b < 10 else None,
       "mul_2by2": lambda a, b: a * b if 10 <= a <= 99 and 10 <= b <= 99 else None}
def numbers(cards, k):
    for perm in set(itertools.permutations(cards, k)):
        if perm[0] != 0: yield int("".join(map(str, perm))), perm
def solutions(cards, op, target):
    f = OPS[op]; pts = {}
    for ka in range(1, 5):
        for a, pa in numbers(cards, ka):
            rest = list(cards)
            for d in pa: rest.remove(d)
            for kb in range(1, min(4, len(rest)) + 1):
                for b, pb in numbers(rest, kb):
                    r = f(a, b)
                    if r is None or r < 0: continue
                    key = (abs(r - target), ka + kb)
                    pts[key] = pts.get(key, 0) + 1
    return pts
def front(pts):
    return sorted(p for p in pts if not any(q != p and q[0] <= p[0] and q[1] <= p[1] for q in pts))
rnd = random.Random(7); out = []
for t in range(int(sys.argv[1])):
    op = rnd.choice(list(OPS))
    cards = [rnd.randint(0, 9) for _ in range(rnd.choice([5, 6, 7]))]
    target = rnd.randint(100, 999) if op in ("add_multi", "sub_multi") else rnd.randint(200, 3000)
    pts = solutions(cards, op, target)
    if not pts: continue
    nd = front(pts); total = sum(pts.values())
    onfront = sum(pts[p] for p in nd) / total
    out.append({"op": op, "cards": cards, "target": target, "front": nd, "solutions": total, "share_on_front": onfront})
print(len(out), "front sizes", sorted(Counter(len(x["front"]) for x in out).items()))
good = [x for x in out if len(x["front"]) >= 3 and x["share_on_front"] < 0.02]
print("front >= 3 and best rare (<2% of solutions):", len(good))
print("solutions per candidate, median", sorted(x["solutions"] for x in out)[len(out)//2])
for x in good[:6]: print(x["op"], x["cards"], "->", x["target"], x["front"], round(x["share_on_front"], 4))
json.dump(out, open("cands5.json", "w"))
