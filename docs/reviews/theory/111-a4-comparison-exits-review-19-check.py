#!/usr/bin/env python3
"""Reproduce the computations of theory review 19 of note 111 (round 10, reader A).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-19-check.py [commit]

Written from note 111's round-10 text alone. Reads git objects only for the stored drafts and the
quotes (default commit 0d04d129). Finite tables, fixed exclusions, no infinite family, no measured
input (the scope's positions):
  - leaf(T) ("Leaves"): feasible options, undominated classes over T, S's status (in, dominated,
    excluded), C(S); an act when S is in and the one class has one member, or S is out and C(S) is
    one class; otherwise holding;
  - plans ("Plans"): the leaf over all readings and, with two regions, the ask whose rows are the
    regions' leaves; outcomes compared reading by reading, a held excluded S behind every act;
  - cases 1, 2, 3, 5, 6 in the order the note lists them ("Cases 1 to 7 are taken in order").
    With three regions no ask is defined ("Plans"), so "the ask, if there is one" is none.
Prints: 1. exhaustive and random searches inside the scope; 2. the examples of B1, B4, B5 and
review 17's B4 table; 3. the stored drafts undo-lessons-tests and real-box-certificates-3/-4;
4. quotes.
"""
import itertools, collections, random, json, subprocess, sys
C = sys.argv[1] if len(sys.argv) > 1 else "0d04d129"

def ge(a, b): return all(x >= y for x, y in zip(a, b))

def run(opts, feas, R):
    F = [n for n in opts if feas[n]]
    geT = lambda x, y, T: all(ge(opts[x][r], opts[y][r]) for r in T)
    eqT = lambda x, y, T: all(opts[x][r] == opts[y][r] for r in T)
    dom = lambda x, y, T: geT(x, y, T) and not eqT(x, y, T)
    def leaf(T):
        und = [x for x in F if not any(dom(y, x, T) for y in F)]
        cl = []
        for x in und:
            for c in cl:
                if eqT(x, c[0], T): c.append(x); break
            else: cl.append([x])
        st = 'excl' if 'S' not in F else 'dom' if any(dom(y, 'S', T) for y in F) else 'in'
        if st == 'in':
            return (cl[0][0] if len(cl) == 1 and len(cl[0]) == 1 else None), cl, st
        Cs = [c for c in cl if st == 'excl' or dom(c[0], 'S', T)]
        return (Cs[0][0] if len(Cs) == 1 else None), cl, st
    def cmp(a, b, r):
        if feas[a] != feas[b]: return 'gt' if feas[a] else 'lt'
        if not feas[a] or opts[a][r] == opts[b][r]: return 'eq'
        return 'gt' if ge(opts[a][r], opts[b][r]) else 'lt' if ge(opts[b][r], opts[a][r]) else 'tr'
    if not F: return 1, {}
    T = list(range(R)); X, cl, st = leaf(T)
    lf = [X or 'S'] * R
    ask = [leaf([r])[0] or 'S' for r in T] if R == 2 else None
    notahead = lambda p, q: all(cmp(p[r], q[r], r) in ('lt', 'eq') for r in T)
    geall = lambda p, q: all(cmp(p[r], q[r], r) in ('gt', 'eq') for r in T)
    beats = lambda p, q: geall(p, q) and any(cmp(p[r], q[r], r) == 'gt' for r in T)
    info = dict(st=st, leaf=X, ask=ask)
    if X:
        if len(cl) == 1 and len(cl[0]) == 1 and (ask is None or notahead(ask, lf)): return 2, info
        if st != 'in' and (ask is None or notahead(ask, lf)): return 3, info
    if R == 2 and beats(ask, lf): return 5, info
    if X is None and (ask is None or not beats(ask, lf)): return 6, dict(info, branch='held')
    if ask and not geall(ask, lf) and not geall(lf, ask): return 6, dict(info, branch='unordered')
    return 'none', info

def tally(it):
    c = collections.Counter()
    for opts, feas, R in it:
        k, i = run(opts, feas, R)
        c[(k, i.get('branch'), (i.get('st'), 'act' if i.get('leaf') else 'hold') if k == 5 else None)] += 1
    return c

def space(names, k, vals, R):
    vecs = list(itertools.product(vals, repeat=k))
    for vv in itertools.product(itertools.product(vecs, repeat=R), repeat=len(names)):
        for fe in itertools.product([True, False], repeat=len(names)):
            yield dict(zip(names, vv)), dict(zip(names, fe)), R

print("1. Searches inside the scope (cases as listed; 'none' would be a position no case covers)")
for R in (1, 2):
    for k in (1, 2):
        print(f"  S,A,B; regions {R}; coordinates {k}; values 0-2:", dict(tally(space(['S', 'A', 'B'], k, [0, 1, 2], R))))
print("  S,A,B,C; 2 regions; 2 coordinates; values 0-1:", dict(tally(space(['S', 'A', 'B', 'C'], 2, [0, 1], 2))))
random.seed(1)
def rnd():
    for _ in range(300000):
        n = random.randint(3, 5); k = random.randint(1, 3); nm = ['S'] + [chr(65 + i) for i in range(n - 1)]
        yield ({x: tuple(tuple(random.randint(0, 3) for _ in range(k)) for _ in range(2)) for x in nm},
               {x: random.random() < 0.85 for x in nm}, 2)
print("  random, 3-5 options, 1-3 coordinates, values 0-3, 2 regions, 300,000:", dict(tally(rnd())))

print("\n2. Examples")
ex = {
 "B1 review 15's case-7 example, three regions": ({'S': ((0,), (0,), (1,)), 'B': ((0,), (1,), (0,)), 'D': ((1,), (0,), (0,))}, 3),
 "B4 (S dominated, leaf over both an act, case 5)": ({'S': ((0,), (1,)), 'A': ((0,), (2,)), 'B': ((1,), (0,))}, 2),
 "B5 (case 6, unordered)": ({'S': ((0, 1), (0, 1)), 'A': ((3, 2), (3, 0)), 'B': ((3, 1), (2, 1)), 'C': ((1, 0), (1, 3))}, 2),
 "review 17 B4 table": ({'S': ((1, 1), (1, 1)), 'A': ((0, 0), (1, 2)), 'B': ((1, 1), (2, 1))}, 2),
}
for name, (o, R) in ex.items():
    k, i = run(o, {x: True for x in o}, R)
    print(f"  {name}: case {k}", i)
    if R == 3:
        print("    each region's leaf:", [run({x: (v[r],) and (v[r],) for x, v in o.items()}, {x: True for x in o}, 1)[1]['leaf'] for r in range(3)])

print("\n3. Stored drafts at", C)
def show(path): return subprocess.run(['git', 'show', f'{C}:{path}'], capture_output=True, text=True).stdout
d = json.loads(show('docs/ask-drafts/undo-lessons-tests.json'))
print("  undo-lessons-tests exit:", d['exit']['reason'][:120])
print("  status quo:", d['steps']['A1']['status_quo'])
for o, v in d['steps']['A4']['evaluations'].items(): print("   ", o, ":", v['value'][:110])
for f in ('real-box-certificates-3', 'real-box-certificates-4'):
    d = json.loads(show(f'docs/ask-drafts/{f}.json'))
    print(" ", f, "exit:", d['exit']['reason'][:60])
    for o, v in d['steps']['A4']['evaluations'].items(): print("   ", o, ":", v['value'][:110])
print("  commit times:", subprocess.run(['git', 'log', '-1', '--format=%h %ci %s', '59ac1301'], capture_output=True, text=True).stdout.strip(),
      "|", subprocess.run(['git', 'log', '-1', '--format=%h %ci %s', 'f19d1c86'], capture_output=True, text=True).stdout.strip())

print("\n4. Quotes")
n111 = show('docs/theory/111-a4-comparison-exits-resolution.md'); n109 = show('docs/theory/109-held-status-quo-resolution.md')
n106 = show('docs/theory/106-real-box-certificates-resolution.md'); n105 = show('docs/theory/105-usable-answers-resolution.md')
for src, q in [(n111, "Cases 1 to 7 are taken in order; the first whose condition holds applies."),
               (n111, "A position outside it is case 7"),
               (n111, "The tool computes the regions and checks the scope; outside it, it takes case 7's exit."),
               (n111, "Every stored A4 is inside it (one region, no measured input that ranges, exclusions that do not vary"),
               (n111, "case 2 decides U3, as their stored exits (\"the derivation decides\") say"),
               (n111, "a second not-determined answer stops the construction at case 6's route over both regions"),
               (n111, "Each row is exactly what the rule gives with that answer known in advance."),
               (n111, "so S is held only where the ask does not beat holding"),
               (n111, "(review 17 B4's table)"),
               (n111, "is case 3: landing B now is at least as good as the ask"),
               (n111, "every measurable input that ranges is measured"),
               (n109, "with S in or out"),
               (n106, "Whether s₁, s₃ or r holds for any family."),
               (n105, "The act on no information is the best act on current information.")]:
    print("  ", "OK " if q in src else "MISSING", q[:100])
