"""Theory review 11 of note 104 (round 6, reader A): the reviewer's own checks.

Run in a scratch tree of 310d3c42 with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-11-check.py mixed
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-11-check.py mutate
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-11-check.py drafts

mixed  - every signature of every production (not only the 176 `ports` types counter_check.py runs):
         how many are mixed (a single-input and a multi-input port of one sort), have two multi-input
         ports, or an optional single-input port (count refuses all three).
mutate - whether counter_check.py's words oracle catches a `LAWS` entry that is not its words: edits one
         entry at a time in a copy of tools/bindings.py, reruns counter_check.py, prints the number of
         disagreements, and restores the file.
drafts - which A1 options and status quos of the committed drafts say that the reading is stated on an
         unmixed signature only (§1: "Every ordered reading below is stated on unmixed signatures only").
"""
import sys, json, pathlib, re, shutil, subprocess

ROOT = pathlib.Path('../../..')


def mixed():
    sys.path[:0] = ['tools', '.', str(ROOT / 'procedure')]
    import productions as P, construct as K
    n = {'productions': len(P.PRODUCTIONS), 'signatures': 0, 'mixed': 0, 'two_multi_input': 0, 'optional_single': 0}
    for r, p in P.PRODUCTIONS.items():
        for sig in p.get('ports') or []:
            n['signatures'] += 1
            toks = [K.parse_token(x) for x in sig]
            var = [i for i, t in enumerate(toks) if t[3] is None or t[3] > 1]
            fixed = [i for i in range(len(toks)) if i not in var]
            n['two_multi_input'] += len(var) > 1
            n['mixed'] += any(toks[i][0] == toks[v][0] for v in var for i in fixed)
            n['optional_single'] += any(toks[i][2] != 1 or toks[i][3] != 1 for i in fixed)
    print(json.dumps(n, indent=1))


MUTATIONS = [
    ('"H2": (2, None,', '"H2": (3, None,'),
    ('"H2-1": (2, 1,', '"H2-1": (2, 2,'),
    ('"H": (None, None, (False, True)', '"H": (None, None, (False, False)'),
    ('"H": (None, None, (False, True)', '"H": (None, None, (True, True)'),
    ('"H*": (None, None, (True, True), "sort")', '"H*": (None, None, (True, True), "all")'),
]


def mutate():
    f = pathlib.Path('tools/bindings.py')
    orig = f.read_text()
    try:
        for old, new in MUTATIONS:
            assert orig.count(old) == 1, old
            f.write_text(orig.replace(old, new))
            out = subprocess.run([sys.executable, str(ROOT / 'docs/theory/104-measurements/counter_check.py')],
                                 capture_output=True, text=True).stdout
            print(f"{old} -> {new}: {len(json.loads(out)['disagreements'])} disagreements")
    finally:
        f.write_text(orig)


def drafts():
    pat = re.compile(r'no single-input and multi-input port of one sort|unmixed')
    for s in ['pick-fixed-ports', 'pick-star-ports', 'pick-star-size-bound']:
        a1 = json.loads((ROOT / 'docs/ask-drafts' / f'{s}.json').read_text())['steps']['A1']
        print(s, '| decided restricted:', bool(pat.search(a1['decided'])))
        for o in a1['options']:
            print('   ', 'restricted' if pat.search(o) else 'NOT restricted', '|', o[:90])
        print('    status quo', 'restricted' if pat.search(a1['status_quo']) else 'NOT restricted')


{'mixed': mixed, 'mutate': mutate, 'drafts': drafts}[sys.argv[1]]()
