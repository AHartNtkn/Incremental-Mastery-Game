"""Theory review 16 of note 100 (round 9, reader B): the reviewer's own measurements.

Run from content/grade4/procedure (tools/bindings.py at f07a5af1 or later, which counts all five readings):
    python3 ../../../docs/reviews/theory/100-binding-counts-grade4-review-16-check.py

1. At every bank context of a `ports` type, |B| under each of the five ordered readings of §2 item 4
   ((H2), (H-), (H), (H*), (H_D)), and for each pair the types and contexts where |B| differs.
2. Readings strictly between (H2) and (H-): a carrier at most 3 times at single-input ports ((H3)).
   (H3) and (H-) give a different |B| wherever a signature has four or more single-input ports of one
   sort and the display has a carrier of that sort (a carrier at four ports is legal under (H-) only).
"""
import sys, json, glob, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR, bindings as B

t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
is_ports = lambda r: bool(types.get(r, {}).get('template')) and laws[types[r]['template']]['pick']['binds'] == 'ports'
L = list(B.LAWS)
diff = {(a, b): collections.Counter() for i, a in enumerate(L) for b in L[i + 1:]}
anydiff, h3 = collections.Counter(), collections.Counter(); ctx = 0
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
            ctx += 1; so = ann[(ti, s['id'])]['sorts']
            c = {lw: B.count(r, so, law=lw) for lw in L}
            for k in diff:
                if c[k[0]] != c[k[1]]:
                    diff[k][r] += 1
            if len(set(c.values())) > 1:
                anydiff[r] += 1
            for toks in B._sigs(r):
                single = collections.Counter(tk[0] for tk in toks if tk[3] == 1)
                if any(v >= 4 and so.get(x, 0) >= 1 for x, v in single.items()):
                    h3[r] += 1
                    break
print(json.dumps({"contexts": ctx,
                  "pairs": {f"{a} vs {b}": {"types": len(v), "contexts": sum(v.values())} for (a, b), v in diff.items()},
                  "any_pair": {"types": len(anydiff), "contexts": sum(anydiff.values())},
                  "H3_vs_H-": {"types": len(h3), "contexts": sum(h3.values()), "which": dict(h3)}}, indent=1))
