"""Note 101 round 12: per-trace validity over a family's certified Θ, not the bank. Run from the repo
root: python3 docs/theory/101-measurements/theta.py <family> [...]
Each instance of Θ is enumerated and solved as certify.py does (certify.instances, cls.solve_all).
Rows are computed over Θ by Tally's rule under each keying. An instance is valid for the per-trace
rule when each shared commit gets one cell and no two conflicting commits share one (measure.py's
conflict test)."""
import sys, collections, json, runpy
sys.path.insert(0, 'content/grade4/procedure/tools'); sys.path.insert(0, 'content/grade4/procedure')
import certify, catalog as C, chart, prove
sys.argv_saved = sys.argv
src = open('docs/theory/101-measurements/measure.py').read().split("probs = [json.load")[0]
ns = {}; exec(src, ns)
sigs, conflict, closure = ns['sigs'], ns['conflict'], ns['closure']


def keyed(traces, per_instance):
    out, ordn, keyof = [], collections.Counter(), {}
    for steps in traces:
        so = sigs(steps); pl = chart.place_of(steps)
        read = {r.partition(':')[2].partition('#')[0] for st in steps if st['rule'] == chart.READS for r in st.get('inputs') or []}
        seq = []
        for st in steps:
            p = pl.get(st['id'])
            if not p: continue
            s_ = so[st['id']]
            if per_instance:
                if s_ not in keyof: keyof[s_] = (p[0], p[1], ordn[(p[0], p[1])]); ordn[(p[0], p[1])] += 1
                k = keyof[s_]
            else:
                k = p
            seq.append((s_, k, st['id'] in read))
        out.append(seq)
    return out


def deps_of(traces):
    held, deps = [], {}
    for steps in traces:
        so = sigs(steps); held.append(set(so.values()))
        for st in steps:
            d = {so[r.partition('#')[0][5:]] for r in (st.get('inputs') or []) + (st.get('after') or []) if r.startswith('step:')}
            deps[so[st['id']]] = deps.get(so[st['id']], set()) | d
    return held, deps


for fam in sys.argv[1:]:
    cls = C.FAMILIES[fam]
    insts = []
    cert = json.load(open(f'content/grade4/procedure/certificates/{fam}.json'))
    if cert['method'] == 'proof':   # Θ too large to enumerate: the proof's replays (prove.representatives)
        spec = prove.PROOFS[fam] if hasattr(prove, 'PROOFS') else None
        gs = [g for kw in spec['cells']() for g in prove.representatives(fam, kw)]
    else:
        gs = certify.instances(cls)
    for g in gs:
        try: insts.append([t.steps for _, t in cls.solve_all(g)])
        except Exception: pass
    for per_instance in (False, True):
        ks = [keyed(tr, per_instance) for tr in insts]
        oc, rd = collections.Counter(), collections.Counter()
        for kk in ks:
            for seq in kk:
                for s_, k, r in seq: oc[k] += 1; rd[k] += r
        row = {k: ('answer' if rd[k] == oc[k] else chart.FIXED_ROW.get(k[1], 'working')) for k in oc}
        valid = invalid = multi = 0
        for tr, kk in zip(insts, ks):
            multi += len(tr) > 1
            held, deps = deps_of(tr)
            cell = collections.defaultdict(set)
            for seq in kk:
                used = collections.Counter()
                for s_, k, _ in seq:
                    cr = (k[0], row[k]); cell[s_].add((cr, used[cr])); used[cr] += 1
            occ = collections.defaultdict(set)
            for s_, cs in cell.items():
                for c in cs: occ[c].add(s_)
            ok = all(len(v) == 1 for v in cell.values()) and not any(
                conflict(a, b, held, deps) for ss in occ.values() for a in ss for b in ss if a < b)
            valid += ok; invalid += not ok
        print(fam, 'instance keys' if per_instance else 'trace keys', '| instances of Θ:', len(insts),
              '| with more than one method:', multi, '| per-trace rule valid:', valid, '| invalid:', invalid)
