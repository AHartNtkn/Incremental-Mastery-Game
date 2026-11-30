"""Note 101's measurements on grade 4 (round 2). Run from the repo root:
    python3 docs/theory/101-measurements/measure.py
Population: bank problems of families whose record has layout "chart", a chart and rows, and no
`refused` (square_side has layout "chart" but no chart record, so it is left out).
Signatures as interfaces/src/engine/compile.ts compileMethod builds them. Keys by
content/grade4/procedure/tools/chart.py place_of, rows from the record. Units are stated per line.
Co-offer: X and Y can be offered at one state iff some methods A holding X and B holding Y contain
the dependency closures (inputs and `after`) of X and of Y in A ∩ B, and neither depends on the
other; compile.ts's `after` on answer cells only removes offers, so this over-counts co-offers.
A state's done set is a set of signatures, so a wrong response does not change it."""
import json, glob, collections, sys
sys.path.insert(0, 'content/grade4/procedure/tools')
import chart

tr = json.load(open('content/grade4/procedure/translation.json'))
fams = tr['families']
chartf = {k for k, v in fams.items() if v.get('layout_id') == 'chart' and not v.get('refused') and v.get('chart') and v.get('rows')}


def canon(v):
    if isinstance(v, float) and v.is_integer(): v = int(v)
    if isinstance(v, list): return '[' + ','.join(canon(x) for x in v) + ']'
    return json.dumps(v, separators=(',', ':'), ensure_ascii=False)


def sigs(steps):
    sigOf, out = {}, []
    for st in steps:
        ins = []
        for ref in st.get('inputs') or []:
            base, _, comp = ref.partition('#')
            kind, _, name = base.partition(':')
            c = {'given': lambda: 'given:' + name, 'read': lambda: 'given:' + name[name.index(':') + 1:],
                 'step': lambda: 'product:' + sigOf[name]}[kind]()
            ins.append(c + ('#' + comp if '#' in ref else ''))
        b = f"{st['rule']}({','.join(ins)})={canon(st['result'])}"
        k = sum(1 for o in out if o == b or o.startswith(b + '@'))
        sigOf[st['id']] = f"{b}@{k+1}" if k else b
        out.append(sigOf[st['id']])
    return sigOf


def instance(q):
    """Per trace: [(sig, (col,row), ordinal-in-trace)]; the methods' sig sets; deps by sig."""
    rows = fams[q['family']]['rows']; per, held, deps = [], [], {}
    for trc in q['traces']:
        steps = trc['steps']; so = sigs(steps); pl = chart.place_of(steps); used = collections.Counter(); seq = []
        held.append(set(so.values()))
        for st in steps:
            d = {so[r.partition('#')[0][5:]] for r in (st.get('inputs') or []) + (st.get('after') or []) if r.startswith('step:')}
            deps[so[st['id']]] = deps.get(so[st['id']], set()) | d
            p = pl.get(st['id'])
            if not p: continue
            cr = (p[0], rows[chart.key_str(p)]); seq.append((so[st['id']], cr, used[cr])); used[cr] += 1
        per.append(seq)
    return per, held, deps


def closure(s, deps):
    out, todo = set(), [s]
    while todo:
        for y in deps.get(todo.pop(), ()):
            if y not in out: out.add(y); todo.append(y)
    return out


def conflict(x, y, held, deps):
    """Two distinct commits that may not share a cell: one trace holds both, or one state offers both."""
    cx, cy = closure(x, deps), closure(y, deps)
    for A in held:
        if x in A and y in A: return True
        for B in held:
            if x in A and y in B:
                common = A & B
                if cx <= common and cy <= common and x not in cy and y not in cx: return True
    return False


def o4(per, held, deps):
    """Rule C′: first occurrence, traces in stored order; the lowest index in the (column, row) held by
    no conflicting commit."""
    cell, occ = {}, collections.defaultdict(dict)
    for seq in per:
        for s, cr, _ in seq:
            if s in cell: continue
            taken = {i for t, i in occ[cr].items() if conflict(s, t, held, deps)}
            i = min(n for n in range(len(occ[cr]) + 1) if n not in taken)
            cell[s] = (cr, i); occ[cr][s] = i
    return cell


probs = [json.load(open(f)) for f in sorted(glob.glob('content/grade4/procedure/bank/*.json'))]
probs = [q for q in probs if q['family'] in chartf]
print('problems measured:', len(probs), '| with more than one stored method:', sum(len(q['traces']) > 1 for q in probs))
tot = collections.Counter(); refused = []; changed = []; shared_cells_o1 = 0; coo = 0; affected = collections.Counter()
for q in probs:
    per, held, deps = instance(q)
    o1 = collections.defaultdict(set); o1n = collections.Counter(); o2n = collections.defaultdict(set)
    for seq in per:
        n = collections.Counter()
        for s, cr, i in seq:
            o1[s].add((cr, i)); n[cr] += 1; o2n[cr].add(s)
        for cr, v in n.items(): o1n[cr] = max(o1n[cr], v)
    if any(len(v) > 1 for v in o1.values()): refused.append(q['id'])
    occ = collections.defaultdict(set)
    for s, cs in o1.items():
        for c in cs: occ[c].add(s)
    multi = [c for c, ss in occ.items() if len(ss) > 1]
    shared_cells_o1 += len(multi)
    for c in multi:
        ss = sorted(occ[c]); coo += sum(conflict(a, b, held, deps) for i, a in enumerate(ss) for b in ss[i + 1:])
    c4 = o4(per, held, deps); o4n = collections.Counter()
    for s, (cr, i) in c4.items(): o4n[cr] = max(o4n[cr], i + 1)
    tot['O1 (per trace)'] += sum(o1n.values()); tot['O2 (distinct commits)'] += sum(len(v) for v in o2n.values()); tot['C′ (O4)'] += sum(o4n.values())
    aff = {c[0] for c in multi}
    for cr in aff:
        affected['O1'] += o1n[cr]; affected['O2'] += len(o2n[cr]); affected['C′'] += o4n[cr]
    if q['id'] not in refused and any(c4[s] != (cr, i) for seq in per for s, cr, i in seq):
        changed.append(q['id'])
    big = max(((len(o2n[cr]), o4n[cr], o1n[cr], cr) for cr in o2n), default=None)
    if big and big[0] > 10: print('  largest (column, row) by O2:', q['id'], big[3], 'O2', big[0], 'C′', big[1], 'O1', big[2])
print('problems compile.ts refuses under per-trace indexes (a commit with two cells):', len(refused), refused)
print('cells holding two or more distinct commits under per-trace indexes:', shared_cells_o1, '| pairs of them that conflict (same trace or co-offered):', coo)
print('cells over all problems, sum of (column, row) counts per instance:', dict(tot))
print('cells in the (column, row)s that hold two or more distinct commits under per-trace indexes:', dict(affected))
print("problems compile.ts builds today whose cells C′ changes:", len(changed), changed)
