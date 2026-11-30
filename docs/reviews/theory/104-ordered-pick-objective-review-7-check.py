"""Theory review 7 of note 104 (round 4, reader A): the reviewer's own measurement.

Run in a scratch tree of f53ead4e with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-7-check.py

1. Structure §1 states: the largest count of same-sort single-input ports in one signature; every
   bounded multi-input port; the signatures with a single-input and a multi-input port of one sort;
   over the bank's `ports` commit contexts, the largest display count of a `*` port's sort and the
   contexts with a populated `*` port (the 1,086 the `*` evaluation cites to per_option.py).
2. The cross-reuse clause in the counter whose (H) the note measures: bindings.LAWS["H"] against the
   same law with the run avoiding the single-input ports' carriers, on two made-up signatures that
   mix the sorts (a single-input port with a `*` port, and with a bounded port, of one sort), three
   carriers of the sort on the display, no symmetries.
3. The readings' words against the counter, by enumeration at frac.cmp_like's signature (four
   single-input number ports) with four number carriers, ordered groups: the counter's (H2), (H3),
   (H-) (a cap on every carrier's uses), and §1's words read as "one carrier may repeat up to the
   cap, every other carrier once" (which is (H2-1)'s rule with the cap raised).
"""
import sys, json, glob, itertools, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')
import translate as TR, bindings as B, productions as P, construct as K

out = {}
# 1. structure
max_same, bounded, share = 0, [], []
for r, p in P.PRODUCTIONS.items():
    for sig in p.get('ports') or []:
        toks = [K.parse_token(x) for x in sig]
        c = collections.Counter(tk[0] for tk in toks if tk[2] == 1 and tk[3] == 1)
        max_same = max([max_same] + list(c.values()))
        bounded += [[r, x] for x, tk in zip(sig, toks) if tk[3] is not None and tk[3] > 1]
        if {tk[0] for tk in toks if tk[3] == 1} & {tk[0] for tk in toks if tk[3] != 1}:
            share.append([r, sig])
t = json.load(open('translation.json')); types, laws = t['types'], t['conventions']['laws']
is_ports = lambda r: bool(types.get(r, {}).get('template')) and laws[types[r]['template']]['pick']['binds'] == 'ports'
starsorts = lambda r: {K.parse_token(x)[0] for sig in P.PRODUCTIONS[r].get('ports') or [] for x in sig if K.parse_token(x)[3] is None}
pop, top = 0, 0
for f in sorted(glob.glob('bank/*.json')):
    q = json.load(open(f)); tss = []
    for tr in q.get('traces') or []:
        ss = []; TR.walk(tr['steps'], ss, q); tss.append([s for s, _ in ss])
    ann = B.annotate(q, tss)
    for ti, ss in enumerate(tss):
        for s in ss:
            if not is_ports(s['rule']):
                continue
            so = ann[(ti, s['id'])]['sorts']
            st = starsorts(s['rule'])
            if any(so.get(x, 0) >= 1 for x in st):
                pop += 1
                top = max([top] + [so.get(x, 0) for x in st])
out["1_structure"] = {"max_same_sort_single_input_ports": max_same, "bounded_multi_input_ports": bounded,
                      "signatures_sharing_a_sort_between_single_and_multi_input_ports": share,
                      "largest_display_count_of_a_star_sort": top, "contexts_with_populated_star_port": pop,
                      "per_option_py_outputs_populated_count": "star_ctx" in open('../../../docs/theory/104-measurements/per_option.py').read().split("print(")[-1]}
# 2. cross reuse in the counter's (H)
cap, avoid, rep, reach = B.LAWS["H"]
B.LAWS["H_avoid"] = (cap, True, rep, reach)
P.PRODUCTIONS["zz.mix_star"] = {"ports": [["number", "number*"]]}
P.PRODUCTIONS["zz.mix_bounded"] = {"ports": [["word", "word{1,2}"]]}
out["2_counter_H"] = {"LAWS[H]": list(B.LAWS["H"]), "LAWS[H-]": list(B.LAWS["H-"])}
for r, srt in [("zz.mix_star", "number"), ("zz.mix_bounded", "word")]:
    B._SIGS.pop(r, None)
    out["2_counter_H"][r] = {lw: B.count(r, {srt: 3}, None, lw) for lw in ["H-", "H_avoid", "H"]}
# 3. words against the counter at four single-input ports, four carriers
fns = list(itertools.product(range(4), repeat=4))
def capped(c):            # the counter: every carrier at most c uses
    return sum(1 for f in fns if max(collections.Counter(f).values()) <= c)
def one_repeats(c):       # §1's words: one carrier up to c uses, every other carrier once
    return sum(1 for f in fns if sorted(collections.Counter(f).values())[:-1] in ([], [1], [1, 1], [1, 1, 1])
               and max(collections.Counter(f).values()) <= c)
out["3_frac_cmp_like_4_carriers"] = {"counter_H2": capped(2), "counter_H3": capped(3), "counter_H-": capped(4),
                                     "words_H2_1_and_H2": one_repeats(2), "words_H3": one_repeats(3), "words_H-": one_repeats(4)}
print(json.dumps(out, indent=1))
