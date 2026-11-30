"""Theory review 15 of note 100 (round 9, reader A): the reviewer's own measurements.

Run from content/grade4/procedure, after pick_orders.py:
    python3 ../../../docs/theory/100-measurements/pick_orders.py > /tmp/orders.json
    python3 ../../../docs/reviews/theory/100-binding-counts-grade4-review-15-check.py /tmp/orders.json

How many distinct readings lie between the five the note names, at the bank's contexts:
- between (H2) and (H-): a cap k on how many single-input ports of one sort one carrier may fill. Cap k
  and cap k+1 differ at a context only when a signature has k+1 or more single-input ports of one sort
  and the display holds a carrier of it; the caps that differ somewhere are 2 .. K-1, K the largest such
  port count.
- between (H) and (H*): a cap r on how often one carrier may occur in a `*` list, whose length (H*)
  bounds by n, the display's carriers of the port's sort. Cap 1 is (H), cap n is (H*); caps 2 .. n-1 lie
  between, and they differ from their neighbours at a context with n >= 3. N is the largest such n.
Readings between (H-) and (H) ((H)'s two relaxations taken one at a time) and between (H*) and (H_D)
(length limits between the two) are not counted here.
"""
import sys, json, glob, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR, bindings as B

t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
is_ports = lambda r: bool(types.get(r, {}).get('template')) and laws[types[r]['template']]['pick']['binds'] == 'ports'
single_k = collections.Counter()   # largest same-sort single-input port count with a carrier on display -> types
star_n = collections.defaultdict(int)  # type -> largest display count of a `*` port's sort
for f in sorted(glob.glob('bank/*.json')):
    q = json.load(open(f)); tss = []
    for tr in q.get('traces') or []:
        ss = []; TR.walk(tr['steps'], ss, q); tss.append([s for s, _ in ss])
    ann = B.annotate(q, tss)
    for ti, ss in enumerate(tss):
        for s in ss:
            r = s['rule']
            if not is_ports(r):
                continue
            so = ann[(ti, s['id'])]['sorts']
            for toks in B._sigs(r):
                c = collections.Counter(tk[0] for tk in toks if tk[3] == 1)
                for x, v in c.items():
                    if so.get(x, 0) >= 1:
                        single_k[r] = max(single_k[r], v)
                for tk in toks:
                    if tk[3] is None and so.get(tk[0], 0) >= 2:
                        star_n[r] = max(star_n[r], so[tk[0]])
K = max(single_k.values()); N = max(star_n.values())
out = {
    "largest_same_sort_single_ports_K": K,
    "types_with_3plus_same_sort_single_ports": sum(1 for v in single_k.values() if v >= 3),
    "caps_between_H2_and_Hminus": list(range(3, K)),
    "types_by_K": dict(collections.Counter(v for v in single_k.values() if v >= 3)),
    "largest_star_sort_count_N": N,
    "types_with_star_port_and_2plus_carriers": len(star_n),
    "repeat_caps_between_H_and_Hstar": f"2 .. {N - 1} ({max(N - 2, 0)} readings)",
}
print(json.dumps(out, indent=1))

# |B| at the bank's contexts under the five named readings (tools/bindings.py at f07a5af1) and one reading
# between (H2) and (H-): a carrier at most three times at single-input ports ("H3", added here only).
B.LAWS["H3"] = (3,) + tuple(B.LAWS["H2"][1:])
names = ["H2", "H3", "H-", "H", "H*", "H_D"]
diff = {(a, b): collections.Counter() for a, b in zip(names, names[1:])}
from_decl = collections.Counter()
for f in sorted(glob.glob('bank/*.json')):
    q = json.load(open(f)); tss = []
    for tr in q.get('traces') or []:
        ss = []; TR.walk(tr['steps'], ss, q); tss.append([s for s, _ in ss])
    ann = B.annotate(q, tss)
    for ti, ss in enumerate(tss):
        for s in ss:
            r = s['rule']
            if not is_ports(r):
                continue
            so = ann[(ti, s['id'])]['sorts']
            c = {lw: B.count(r, so, law=lw) for lw in names}
            for a, b in diff:
                if c[a] != c[b]:
                    diff[(a, b)][r] += 1
            if any(c[lw] != c["H-"] for lw in names):
                from_decl[r] += 1
print(json.dumps({"adjacent_pairs": {f"{a}/{b}": {"types": len(v), "contexts": sum(v.values())} for (a, b), v in diff.items()},
                  "types_where_some_reading_differs_from_H-": len(from_decl),
                  "contexts": sum(from_decl.values())}, indent=1))
