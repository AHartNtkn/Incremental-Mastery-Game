"""Lists, for job 3's judgment under P step 3 "Problems that differ only in what they give", every pair of extra
steps that problems of one form of a skill call for but that no collected solution takes together. Each pair is
judged by whether one hard problem could call for both; a pair that can't goes in labels.json exclusive_cases
(build.py).

    python3 cases.py
"""
import collections, itertools, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / 'procedure'))
import solutions  # noqa: E402

c, d, L = solutions.read(HERE.parents[1])
mo = L['method_of']
q = lambda x: mo.get(x, x)
sols = collections.defaultdict(list)
for k, s in L['solutions'].items():
    sols[s].append(k)
n = 0
for b, ks in sorted(sols.items()):
    uses = {k: {q(L['steps'][f"{k}.{st['id']}"]) for st in d[k]['steps']} - {'base', q(b)} for k in ks}
    byf = collections.defaultdict(list)
    for k, u in uses.items():
        byf[L['forms'][k.split('.')[0]]].append(u)
    for f, us in sorted(byf.items()):
        extra = sorted(set().union(*us) - set.intersection(*us))
        for x, y in itertools.combinations(extra, 2):
            if not any(x in u and y in u for u in us):
                n += 1
                print(f'{b} | {f} | {x} | {y}')
print(n, 'pairs')
