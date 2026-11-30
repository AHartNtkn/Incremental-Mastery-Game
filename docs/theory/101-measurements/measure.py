"""Note 101's measurements on grade 4 (round 3). Run from the repo root:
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


def least(nodes, adj, lo):
    """The lexicographically least colouring, in the order of nodes, among those with the fewest colours.
    lo is a lower bound (a trace's commits in the (column, row) form a clique)."""
    for k in range(lo, len(nodes) + 1):
        col = {}
        def go(i):
            if i == len(nodes): return True
            for c in range(k):
                if all(col.get(m) != c for m in adj[nodes[i]]):
                    col[nodes[i]] = c
                    if go(i + 1): return True
                    del col[nodes[i]]
            return False
        if go(0): return col
    return {}


def o4min(per, held, deps):
    """Rule C″: per (column, row), the fewest indexes such that conflicting commits differ; the
    lexicographically least such assignment in first-occurrence order (traces in stored order)."""
    order, crof = [], {}
    for seq in per:
        for s, cr, _ in seq:
            if s not in crof: crof[s] = cr; order.append(s)
    out = {}
    for cr in dict.fromkeys(crof[s] for s in order):
        nodes = [s for s in order if crof[s] == cr]
        adj = {x: {y for y in nodes if y != x and conflict(x, y, held, deps)} for x in nodes}
        lo = max(sum(1 for t, c, _ in seq if c == cr) for seq in per)
        for x, i in least(nodes, adj, lo).items(): out[x] = (cr, i)
    return out


def o4(per, held, deps):
    """first-fit: first occurrence, traces in stored order; the lowest index in the (column, row) held by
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
    c4 = o4min(per, held, deps); o4n = collections.Counter()
    ff = o4(per, held, deps); ffn = collections.Counter()
    for x, (cr, i) in ff.items(): ffn[cr] = max(ffn[cr], i + 1)
    tot['first-fit'] += sum(ffn.values())
    for s, (cr, i) in c4.items(): o4n[cr] = max(o4n[cr], i + 1)
    tot['O1 (per trace)'] += sum(o1n.values()); tot["O2′ (distinct commits, today's keys)"] += sum(len(v) for v in o2n.values()); tot['C″ (least colouring)'] += sum(o4n.values())
    aff = {c[0] for c in multi}
    for cr in aff:
        affected['O1'] += o1n[cr]; affected["O2′"] += len(o2n[cr]); affected['C″'] += o4n[cr]
    if q['id'] not in refused and any(c4[s] != (cr, i) for seq in per for s, cr, i in seq):
        changed.append(q['id'])
    big = max(((len(o2n[cr]), o4n[cr], o1n[cr], cr) for cr in o2n), default=None)
    if big and big[0] > 10: print('  largest (column, row) by O2:', q['id'], big[3], 'O2', big[0], 'C″', big[1], 'O1', big[2])
print('problems compile.ts refuses under per-trace indexes (a commit with two cells):', len(refused), refused)
print('cells holding two or more distinct commits under per-trace indexes:', shared_cells_o1, '| pairs of them that conflict (same trace or co-offered):', coo)
print('cells over all problems, sum of (column, row) counts per instance:', dict(tot))
print('cells in the (column, row)s that hold two or more distinct commits under per-trace indexes:', dict(affected))
print("problems compile.ts builds today whose cells C″ changes:", len(changed), changed)


# --- Round 3: the review's counts (G3), O2 under its own keys and rows (V3), and the cells a player
# searches for at a commit whose gesture targets its cell ---
types = tr['types']
d25 = 0; rowdiff = 0; split = collections.Counter()
for q in probs:
    per, held, deps = instance(q)
    cells = collections.defaultdict(set); rws = collections.defaultdict(set)
    for seq in per:
        for s, cr, i in seq: cells[s].add((cr, i)); rws[s].add(cr[1])
    d25 += sum(len(v) > 1 for v in cells.values()); rowdiff += sum(len(v) > 1 for v in rws.values())
    occ = collections.defaultdict(set)
    for s, cs in cells.items():
        for c in cs: occ[c].add(s)
    for c, ss in occ.items():
        ss = sorted(ss); split[q['id']] += sum(conflict(a, b, held, deps) for i, a in enumerate(ss) for b in ss[i + 1:])
print('distinct commits with two or more cells:', d25, '| shared commits whose traces give them different rows:', rowdiff)
print('conflicting pairs sharing a cell, per problem:', {k: v for k, v in split.items() if v})


def o2keys(q):
    """O2's keys: ordinals among the instance's distinct products of the production in the column,
    first occurrence, traces in stored order; per trace, [(sig, key, read by pv.compose, rule)]."""
    ordn, keyof, out = collections.Counter(), {}, []
    for trc in q['traces']:
        steps = trc['steps']; so = sigs(steps); pl = chart.place_of(steps)
        read = {r.partition(':')[2].partition('#')[0] for st in steps if st['rule'] == chart.READS for r in st.get('inputs') or []}
        seq = []
        for st in steps:
            p = pl.get(st['id'])
            if not p: continue
            s = so[st['id']]
            if s not in keyof: keyof[s] = (p[0], p[1], ordn[(p[0], p[1])]); ordn[(p[0], p[1])] += 1
            seq.append((s, keyof[s], st['id'] in read, st['rule']))
        out.append(seq)
    return out


byfam = collections.defaultdict(list)
for q in probs: byfam[q['family']].append(q)
TARGETED = lambda rule: types[rule]['template'] in ('tile-to-cell', 'slot-fill') or types[rule]['mode'] == 'entry'
fewer = more = same = 0; tot2 = tot4 = 0; famcmp = collections.Counter()
for fam, qs in sorted(byfam.items()):
    rec = fams[fam]['rows']
    # O2 rows by the Tally rule over the bank, under O2's keys
    oc, rd = collections.Counter(), collections.Counter()
    for q in qs:
        for seq in o2keys(q):
            for s, k, r, _ in {(s, k, r, ru) for s, k, r, ru in seq}: oc[k] += 1; rd[k] += r
    row2 = {k: ('answer' if rd[k] == oc[k] else chart.FIXED_ROW.get(k[1], 'working')) for k in oc}
    n2, n4 = collections.Counter(), collections.Counter()
    for q in qs:
        per, held, deps = instance(q)
        c4 = o4min(per, held, deps); m = collections.Counter()
        for s, (cr, i) in c4.items(): m[cr] = max(m[cr], i + 1)
        for cr, v in m.items(): n4[cr] = max(n4[cr], v)
        d = collections.defaultdict(set)
        for seq in o2keys(q):
            for s, k, _, _ in seq: d[(k[0], row2[k])].add(s)
        for cr, v in d.items(): n2[cr] = max(n2[cr], len(v))
    tot2 += sum(n2.values()); tot4 += sum(n4.values())
    famcmp['C″ fewer' if sum(n4.values()) < sum(n2.values()) else 'equal' if sum(n4.values()) == sum(n2.values()) else 'C″ more'] += 1
    for q in qs:
        per, _, _ = instance(q); ks = o2keys(q)
        for seq, kseq in zip(per, ks):
            for (s, cr, _), (_, k, _, ru) in zip(seq, kseq):
                if not TARGETED(ru): continue
                a, b = n4[cr], n2[(k[0], row2[k])]
                fewer += a < b; more += a > b; same += a == b
print('[not one basis of rows: C″ on the record\'s rows, O2 on rows recomputed from the bank; review 5 H2] family cells over the', len(byfam), 'families: O2 under its own keys and rows', tot2, '| C″', tot4, '| per family:', dict(famcmp))
print('commits whose gesture targets their cell (tile-to-cell, slot-fill, entry):',
      'fewer cells in their row under C″ than O2', fewer, '| equal', same, '| more', more)


# O2′: today's keys and rows, one cell per distinct commit; against C″ per family and per commit
f2 = f4 = 0; fam_lt = 0; c_lt = c_eq = c_gt = 0
for fam, qs in sorted(byfam.items()):
    n2, n4 = collections.Counter(), collections.Counter()
    for q in qs:
        per, held, deps = instance(q)
        d = collections.defaultdict(set)
        for seq in per:
            for s_, cr, _ in seq: d[cr].add(s_)
        for cr, v in d.items(): n2[cr] = max(n2[cr], len(v))
        m = collections.Counter()
        for s_, (cr, i) in o4min(per, held, deps).items(): m[cr] = max(m[cr], i + 1)
        for cr, v in m.items(): n4[cr] = max(n4[cr], v)
    assert all(n4[cr] <= n2[cr] for cr in n2)
    f2 += sum(n2.values()); f4 += sum(n4.values()); fam_lt += sum(n4.values()) < sum(n2.values())
    for q in qs:
        for seq, trc in zip(instance(q)[0], q['traces']):
            rule = {sigs(trc['steps'])[st['id']]: st['rule'] for st in trc['steps']}
            for s_, cr, _ in seq:
                if TARGETED(rule[s_]): c_lt += n4[cr] < n2[cr]; c_eq += n4[cr] == n2[cr]; c_gt += n4[cr] > n2[cr]
print("O2′ (today's keys and rows, a cell per distinct commit) against C″, per family over the bank as Θ:",
      'cells', f2, 'against', f4, '| families where C″ draws fewer:', fam_lt, 'of', len(byfam), '| C″ never draws more in any (column, row)')
print('commits whose gesture targets their cell: fewer cells in their (column, row) under C″', c_lt, '| equal', c_eq, '| more', c_gt)


# --- Round 6: per family, today's keys (C″) against per-instance keys (O5), both with rows recomputed
# from the bank by Tally's rule (one basis), each with the least colouring. Copies: directly read
# occurrences (pv.compose reads the step) whose row is working, which note 79 §2.2 gives a copy.
# Locate: at each commit whose gesture targets its cell, the cells drawn in its (column, row). ---
def keyed(q, per_instance):
    out, ordn, keyof = [], collections.Counter(), {}
    for trc in q['traces']:
        steps = trc['steps']; so = sigs(steps); pl = chart.place_of(steps)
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
            seq.append((s_, k, st['id'] in read, st['rule']))
        out.append(seq)
    return out


def family_eval(qs, per_instance):
    """Per problem: (copies, cells at each targeted commit), in a fixed order of occurrences."""
    oc, rd = collections.Counter(), collections.Counter()
    ks = {q['id']: keyed(q, per_instance) for q in qs}
    for q in qs:
        for seq in ks[q['id']]:
            for s_, k, r, _ in seq: oc[k] += 1; rd[k] += r
    row = {k: ('answer' if rd[k] == oc[k] else chart.FIXED_ROW.get(k[1], 'working')) for k in oc}
    n = collections.Counter()
    for q in qs:
        _, held, deps = instance(q)
        per = [[(s_, (k[0], row[k]), 0) for s_, k, _, _ in seq] for seq in ks[q['id']]]
        m = collections.Counter()
        for s_, (cr, i) in o4min(per, held, deps).items(): m[cr] = max(m[cr], i + 1)
        for cr, v in m.items(): n[cr] = max(n[cr], v)
    out = {}
    for q in qs:
        copies, cells = [], []
        for seq in ks[q['id']]:
            for s_, k, r, ru in seq:
                cr = (k[0], row[k]); copies.append(bool(r and cr[1] == 'working'))
                if TARGETED(ru): cells.append(n[cr])
        out[q['id']] = (copies, cells)
    return out


def cmp(a, b):
    """-1 if a ≤ b everywhere and < somewhere, 1 the reverse, 0 equal, None mixed."""
    lt = any(x < y for x, y in zip(a, b)); gt = any(x > y for x, y in zip(a, b))
    return None if lt and gt else -1 if lt else 1 if gt else 0


verdict = collections.Counter(); rows_out = []
for fam, qs in sorted(byfam.items()):
    if not any(len(q['traces']) > 1 for q in qs): continue
    e1, e5 = family_eval(qs, False), family_eval(qs, True)
    both = [cmp(e5[q['id']][0] + e5[q['id']][1], e1[q['id']][0] + e1[q['id']][1]) for q in qs]
    copies_only = [cmp(e5[q['id']][0], e1[q['id']][0]) for q in qs]
    def agg(xs):
        if None in xs or (-1 in xs and 1 in xs): return 'mixed'
        return 'O5 dominates' if -1 in xs else 'C″ dominates' if 1 in xs else 'same'
    v, w = agg(both), agg(copies_only)
    verdict[(v, w)] += 1
    if (v, w) != ('same', 'same'):
        rows_out.append((fam, 'with locate:', v, '| copies only:', w, '| copies C″', sum(sum(e1[q['id']][0]) for q in qs), 'O5', sum(sum(e5[q['id']][0]) for q in qs)))
print('per family with more than one method, every problem compared (with locate cells, copies only):', dict(verdict))
for r in rows_out: print('  ', *r)


# --- Round 11: the per-trace rule under each family's Rule K keys (bank rows). Per problem: is the
# per-trace assignment valid (a shared commit one cell, conflicting commits apart)? Family counts from
# the valid problems' per-trace assignments, against counts with the least colouring at the rest. ---
INSTANCE_KEYED = {'angle_missing', 'equiv_test', 'larger_perimeter', 'sum_times', 'closest_left', 'estimate_total', 'rect_perimeter_units'}
for fam in sorted(INSTANCE_KEYED):
    qs = byfam[fam]; ks = {q['id']: keyed(q, True) for q in qs}
    oc, rd = collections.Counter(), collections.Counter()
    for q in qs:
        for seq in ks[q['id']]:
            for s_, k, r, _ in seq: oc[k] += 1; rd[k] += r
    row = {k: ('answer' if rd[k] == oc[k] else chart.FIXED_ROW.get(k[1], 'working')) for k in oc}
    valid_n, all_n, invalid = collections.Counter(), collections.Counter(), []
    for q in qs:
        _, held, deps = instance(q)
        per = []
        for seq in ks[q['id']]:
            used = collections.Counter(); t = []
            for s_, k, _, _ in seq:
                cr = (k[0], row[k]); t.append((s_, cr, used[cr])); used[cr] += 1
            per.append(t)
        cell = collections.defaultdict(set)
        for t in per:
            for s_, cr, i in t: cell[s_].add((cr, i))
        occ = collections.defaultdict(set)
        for s_, cs in cell.items():
            for c in cs: occ[c].add(s_)
        ok = all(len(v) == 1 for v in cell.values()) and not any(
            conflict(a, b, held, deps) for c, ss in occ.items() for a in ss for b in ss if a < b)
        if ok:
            for s_, cs in cell.items():
                (cr, i), = cs; valid_n[cr] = max(valid_n[cr], i + 1)
        else:
            invalid.append(q['id'])
        m = collections.Counter()
        for s_, (cr, i) in o4min(per, held, deps).items(): m[cr] = max(m[cr], i + 1)
        for cr, v in m.items(): all_n[cr] = max(all_n[cr], v)
    extra = sum(max(0, all_n[cr] - valid_n[cr]) for cr in all_n)
    print('instance keys,', fam, '| problems where the per-trace rule is invalid:', invalid, '| cells the least colouring adds to the valid problems\' counts:', extra)
