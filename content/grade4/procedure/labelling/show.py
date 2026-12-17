"""Job 3's view of one question for judging its solutions (labelling/JUDGE.md): every method of the question with
its definition and rules, then every solution grouped by method, form and shape.

    python3 show.py <question> [examples per group, default 3]

A shape is the solution's steps by the skill each uses (procedure/dag.py shape). Each example prints its problem's
givens and every step: id, label, what it works on, inputs, result."""
import json, sys, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
P = HERE.parent
sys.path.insert(0, str(P.parents[2] / 'procedure'))
import dag, rules as R

L = json.load(open(P / 'labels.json'))
gives = {p['id']: p.get('gives') for p in json.load(open(P / 'domain/collect/collected.json'))}
RU = R.load(P.parent)
mo = L['method_of']
Q = sys.argv[1]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
ms = sorted(m for m, q in mo.items() if q == Q) or [Q]
print(f'question {Q}: methods {ms}')
for m in ms:
    print(f'\n## {m}: {json.dumps(L["skills"].get(m), ensure_ascii=False)}')
    for r, x in RU.get(m, {}).items():
        print(f'   rule {r}: {x["words"]}')
users = collections.Counter(l for st, l in L['steps'].items() if l in ms + [Q] and L['solutions'][st.rsplit('.', 1)[0]] not in ms)
print(f'\nsteps in other skills\' solutions that use this question or its methods: {dict(users)}')
groups = collections.defaultdict(list)
for k, v in sorted(L['solutions'].items()):
    if v not in ms: continue
    d = json.load(open(P / f'divided/{k}.json'))
    lab = lambda x, k=k: (None if L['steps'][f'{k}.{x}'] in ('base', 'gather') else L['steps'][f'{k}.{x}'])
    groups[(v, L['forms'].get(d['problem']), str(dag.shape(d, lab)))].append((k, d))
for (m, f, t), ks in sorted(groups.items(), key=lambda x: (x[0][0], -len(x[1]))):
    print(f'\n=== method {m} | form {f} | shape {t} | {len(ks)} solutions')
    for k, d in ks[:n]:
        print(f'-- {k} gives {json.dumps(gives[d["problem"]], ensure_ascii=False)[:200]} answer {d["answer"]} result_steps {L.get("result_steps", {}).get(k)}')
        for s in d['steps']:
            ex = (f' decides {s["decides"]}' if s.get('decides') else '') + (f' answers {s["answers"]}' if s.get('answers') else '') + (f' rule {s["rule"]}' if s.get('rule') else '')
            print(f'   {s["id"]} [{L["steps"][k + "." + s["id"]]}] on {s.get("works_on")} {json.dumps(s.get("inputs"), ensure_ascii=False)[:140]} -> {json.dumps(s["produces"], ensure_ascii=False)[:100]}{ex}')
    if len(ks) > n: print(f'   (+{len(ks) - n} more: {", ".join(k for k, _ in ks[n:])})')
