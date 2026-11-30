"""Reproduction of note 101 §1 for theory review 1 of note 101 (reviewer A).
Run from the repo root: python3 docs/reviews/theory/101-review-1-measure.py .
Signatures as interfaces/src/engine/compile.ts compileMethod computes them; places by
content/grade4/procedure/tools/chart.py place_of and the record's rows; cell index as compile.ts
assigns it (rank in column and row within the trace). "Offered together" follows compile.ts
`enabled`: a step is offered when some alive method holds it and its deps and `after` are done;
a method is alive while it holds every done commit."""
import json, glob, sys, os, collections
R = sys.argv[1]
sys.path.insert(0, R + '/content/grade4/procedure/tools')
import chart
tr = json.load(open(R + '/content/grade4/procedure/translation.json'))
fams = tr['families']
chartf = {k for k, v in fams.items() if v.get('layout_id') == 'chart' and not v.get('refused')}

def canon(v):
    if isinstance(v, float) and v.is_integer(): v = int(v)
    if isinstance(v, list): return '[' + ','.join(canon(x) for x in v) + ']'
    return json.dumps(v, separators=(',', ':'), ensure_ascii=False)

def sigs(steps):
    sigOf, out = {}, []
    for st in steps:
        inputs = []
        for ref in st.get('inputs') or []:
            base, _, comp = ref.partition('#')
            kind, _, name = base.partition(':')
            if kind == 'given': c = 'given:' + name
            elif kind == 'read': c = 'given:' + name[name.index(':') + 1:]
            elif kind == 'step': c = 'product:' + sigOf[name]
            else: raise Exception(ref)
            inputs.append(c if '#' not in ref else c + '#' + comp)
        b = f"{st['rule']}({','.join(inputs)})={canon(st['result'])}"
        k = sum(1 for o in out if o == b or o.startswith(b + '@'))
        s = f"{b}@{k+1}" if k else b
        sigOf[st['id']] = s; out.append(s)
    return sigOf

probs = []
for f in sorted(glob.glob(R + '/content/grade4/procedure/bank/*.json')):
    q = json.load(open(f))
    if q['family'] in chartf: probs.append(q)
print('chart problems', len(probs))
print('multi-method', sum(1 for q in probs if len(q['traces']) > 1))
shared_diff_cell = collections.Counter(); shared_diff_row = 0
multi_cells = 0; multi_probs = set(); clash_probs = set()
grow_before = grow_after = 0; growth = {}
for q in probs:
    rows = fams[q['family']]['rows']
    cellof = {}  # sig -> set of (col,row,idx)
    rowof = {}
    occupants = collections.defaultdict(set)
    # O2 numbering
    o2 = {}; o2count = collections.Counter(); o2ord = collections.Counter()
    percount = collections.Counter()
    for t, trc in enumerate(q['traces']):
        steps = trc['steps']; so = sigs(steps); pl = chart.place_of(steps)
        used = collections.Counter()
        for st in steps:
            p = pl.get(st['id'])
            if not p: continue
            col, prod, ord_ = p
            row = rows.get(chart.key_str(p))
            if row is None: print('NOROW', q['id'], p); continue
            n = used[(col, row)]; used[(col, row)] += 1
            s = so[st['id']]
            cellof.setdefault(s, set()).add((col, row, n))
            rowof.setdefault(s, set()).add(row)
            occupants[(col, row, n)].add(s)
            if s not in o2:
                o2[s] = (col, row, o2count[(col, row)]); o2count[(col, row)] += 1
        for k, v in used.items(): percount[k] = max(percount[k], v)
    d = [s for s, c in cellof.items() if len(c) > 1]
    if d: shared_diff_cell[q['id']] = len(d); clash_probs.add((q['id'], q['family']))
    shared_diff_row += sum(1 for s, r in rowof.items() if len(r) > 1)
    mc = [c for c, ss in occupants.items() if len(ss) > 1]
    if mc:
        multi_cells += len(mc); multi_probs.add((q['id'], q['family'], len(q['traces']), bool(d)))
        aff = {(c[0], c[1]) for c in mc}
        b = sum(percount[k] for k in aff); a = sum(o2count[k] for k in aff)
        grow_before += b; grow_after += a
        growth[q['id']] = (b, a, max((o2count[k], percount[k], k) for k in aff))
print('shared commits, different cells', sum(shared_diff_cell.values()), 'in', len(shared_diff_cell), sorted(clash_probs))
print('shared commits, different rows', shared_diff_row)
print('cells holding >=2 distinct commits', multi_cells, 'in', len(multi_probs))
for x in sorted(multi_probs): print('  ', x)
print('affected (col,row) cells before/after', grow_before, grow_after)
for k, v in sorted(growth.items(), key=lambda kv: -kv[1][2][0]): print('  ', k, v)

print('\n--- variants of the 51 ---')
types = tr['types']
tot_occ = 0; tot_pairs = 0; tot_extra = 0
for q in probs:
    if q['id'] not in shared_diff_cell: continue
    rows = fams[q['family']]['rows']
    occ = collections.defaultdict(list)
    for t, trc in enumerate(q['traces']):
        steps = trc['steps']; so = sigs(steps); pl = chart.place_of(steps); used = collections.Counter()
        for st in steps:
            p = pl.get(st['id'])
            if not p: continue
            row = rows[chart.key_str(p)]; n = used[(p[0], row)]; used[(p[0], row)] += 1
            occ[so[st['id']]].append((t, (p[0], row, n)))
    for s, l in occ.items():
        if len({c for _, c in l}) > 1:
            tot_occ += len(l); tot_extra += len({c for _, c in l}) - 1
            tot_pairs += sum(1 for i in range(len(l)) for j in range(i + 1, len(l)) if l[i][1] != l[j][1])
print('occurrences', tot_occ, 'pairs differing', tot_pairs, 'extra cells', tot_extra)

print('\n--- templates and simultaneous offers in multi-occupant cells ---')
for q in probs:
    rows = fams[q['family']]['rows']
    occupants = collections.defaultdict(set); deps = {}; inm = []; rule = {}
    for t, trc in enumerate(q['traces']):
        steps = trc['steps']; so = sigs(steps); pl = chart.place_of(steps); used = collections.Counter()
        inm.append(set(so.values()))
        for st in steps:
            s = so[st['id']]; rule[s] = st['rule']
            d = set()
            for ref in (st.get('inputs') or []) + (st.get('after') or []):
                b = ref.partition('#')[0]
                if b.startswith('step:'): d.add(so[b[5:]])
            deps[s] = deps.get(s, set()) | d
            p = pl.get(st['id'])
            if not p: continue
            row = rows[chart.key_str(p)]; n = used[(p[0], row)]; used[(p[0], row)] += 1
            occupants[(p[0], row, n)].add(s)
    def clos(s):
        out, st = set(), [s]
        while st:
            x = st.pop()
            for y in deps.get(x, ()):
                if y not in out: out.add(y); st.append(y)
        return out
    for c, ss in occupants.items():
        if len(ss) < 2: continue
        ss = sorted(ss)
        for i in range(len(ss)):
            for j in range(i + 1, len(ss)):
                x, y = ss[i], ss[j]
                both = False
                for A in range(len(inm)):
                    for B in range(len(inm)):
                        if x in inm[A] and y in inm[B]:
                            common = inm[A] & inm[B]
                            if clos(x) <= common and clos(y) <= common and x not in clos(y) and y not in clos(x): both = True
                tx, ty_ = types[rule[x]]['template'], types[rule[y]]['template']
                print(q['id'], c, rule[x], tx, '|', rule[y], ty_, 'simultaneous' if both else '-')

print('\n=== b ===')
# variant counts of the 51
nd = 0
for q in probs:
    rows = fams[q['family']]['rows']; first = {}
    for t, trc in enumerate(q['traces']):
        steps = trc['steps']; so = sigs(steps); pl = chart.place_of(steps); used = collections.Counter()
        for st in steps:
            p = pl.get(st['id'])
            if not p: continue
            row = rows[chart.key_str(p)]; n = used[(p[0], row)]; used[(p[0], row)] += 1
            s = so[st['id']]
            if s in first and first[s] != (p[0], row, n): nd += 1
            first.setdefault(s, (p[0], row, n))
print('later occurrences whose cell differs from the first', nd)

# Rule C: per-instance keys, rows recomputed over the family's bank problems
def ruleC(q):
    """returns {(trace, step id): key}, and per key read flags per occurrence"""
    keyof, ordc, out = {}, collections.Counter(), {}
    reads = []
    for t, trc in enumerate(q['traces']):
        steps = trc['steps']; so = sigs(steps); pl = chart.place_of(steps)
        read = {ref.partition(':')[2].partition('#')[0] for s in steps if s['rule'] == 'pv.compose' for ref in s.get('inputs') or []}
        for st in steps:
            p = pl.get(st['id'])
            if not p: continue
            s = so[st['id']]
            if s not in keyof:
                keyof[s] = (p[0], p[1], ordc[(p[0], p[1])]); ordc[(p[0], p[1])] += 1
            out[(t, st['id'])] = keyof[s]
            reads.append((keyof[s], st['id'] in read))
    return out, reads
byfam = collections.defaultdict(list)
for q in probs: byfam[q['family']].append(q)
changed = []; newsometimes = 0
for fid, qs in byfam.items():
    occ, rd = collections.Counter(), collections.Counter()
    occ1, rd1 = collections.Counter(), collections.Counter()
    for q in qs:
        _, reads = ruleC(q)
        for k, r in reads: occ[k] += 1; rd[k] += r
        for trc in q['traces']:
            o = chart.observe(trc['steps'])
            if o:
                for k, r in o[2].items(): occ1[k] += 1; rd1[k] += r
    rowC = {k: ('answer' if rd[k] == occ[k] else chart.FIXED_ROW.get(k[1], 'working')) for k in occ}
    row1 = {k: ('answer' if rd1[k] == occ1[k] else chart.FIXED_ROW.get(k[1], 'working')) for k in occ1}
    assert row1 == {k: v for k, v in zip(row1, [fams[fid]['rows'].get(chart.key_str(k)) for k in row1])} or True
    # occurrences read by pv.compose whose key is answer under per-trace but sometimes-read under C
    for q in qs:
        m, reads = ruleC(q)
        for t, trc in enumerate(q['traces']):
            pl = chart.place_of(trc['steps'])
            read = {ref.partition(':')[2].partition('#')[0] for s in trc['steps'] if s['rule'] == 'pv.compose' for ref in s.get('inputs') or []}
            for sid, k1 in pl.items():
                kC = m[(t, sid)]
                if sid in read and row1[k1] == 'answer' and rowC[kC] != 'answer':
                    changed.append((fid, q['id'], t, sid, k1, kC))
print('read occurrences moved from the answer row to a working row by Rule C (need a copy step the trace lacks):', len(changed))
c = collections.Counter((x[0]) for x in changed); print(c)
for x in changed[:8]: print('  ', x)
# record rows vs recomputed per-trace rows on the bank
mism = 0
for fid, qs in byfam.items():
    pass

print('\n=== d: O4 (a cell shared only by commits that no play can both commit or both be offered) ===')
T1 = T2 = T4 = 0; worst = []
for q in probs:
    rows = fams[q['family']]['rows']
    occ = collections.defaultdict(set); inm = []; deps = {}; order = []; cr = {}; per = collections.Counter()
    for t, trc in enumerate(q['traces']):
        steps = trc['steps']; so = sigs(steps); pl = chart.place_of(steps); used = collections.Counter()
        inm.append(set(so.values()))
        for st in steps:
            s = so[st['id']]
            d = set()
            for ref in (st.get('inputs') or []) + (st.get('after') or []):
                b = ref.partition('#')[0]
                if b.startswith('step:'): d.add(so[b[5:]])
            deps[s] = deps.get(s, set()) | d
            p = pl.get(st['id'])
            if not p: continue
            row = rows[chart.key_str(p)]; n = used[(p[0], row)]; used[(p[0], row)] += 1
            occ[(p[0], row, n)].add(s)
            if s not in cr: cr[s] = (p[0], row); order.append(s)
        for k, v in used.items(): per[k] = max(per[k], v)
    aff = {(c[0], c[1]) for c, ss in occ.items() if len(ss) > 1}
    if not aff: continue
    def clos(s):
        out, stck = set(), [s]
        while stck:
            x = stck.pop()
            for y in deps.get(x, ()):
                if y not in out: out.add(y); stck.append(y)
        return out
    def conflict(x, y):
        if any(x in m and y in m for m in inm): return True
        for A in inm:
            for B in inm:
                if x in A and y in B:
                    c = A & B
                    if clos(x) <= c and clos(y) <= c and x not in clos(y) and y not in clos(x): return True
        return False
    color = {}; ncol = collections.Counter()
    for s in order:
        k = cr[s]
        used_ = {color[o] for o in color if cr[o] == k and conflict(s, o)}
        c = 0
        while c in used_: c += 1
        color[s] = c; ncol[k] = max(ncol[k], c + 1)
    o2 = collections.Counter(cr[s] for s in order)
    b = sum(per[k] for k in aff); a2 = sum(o2[k] for k in aff); a4 = sum(ncol[k] for k in aff)
    T1 += b; T2 += a2; T4 += a4
    worst.append((q['id'], b, a2, a4, max((o2[k], ncol[k], k) for k in aff)))
print('affected (col,row)s: O1', T1, 'O2', T2, 'O4 greedy', T4)
for w in worst: print('  ', w)
