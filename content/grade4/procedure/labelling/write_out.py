"""P step 2, "Where a source ... skips a step, each is written as a step of its own": write out the step that
products by place value skip.

A solution that multiplies the place-value parts of the factors one by one has used the distributive split
a × b = (part × part) + (part × part) + ...; where no step writes it, this adds that step, made from the parts the
solution multiplies, and has those multiplications work on it.

    python3 write_out.py [--dry]      (rewrites ../divided/ in place)
"""
import json, re, sys, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
UNIT = r'(?:hundred thousands?|ten thousands?|thousands?|hundreds?|tens?|ones?)'
Q = rf'[\d,]+(?: {UNIT})?'
MUL = re.compile(rf'^({Q}) × ({Q}) = ')
EXPAND = re.compile(r'^[\d,]+ = (?!.*×)')


def fmt(n):
    return f'{n:,}'


def write_out(d, gives):
    steps = d['steps']
    if any(re.search(r'= .*×.*\+', s['produces'].split(':')[0]) or re.search(r'= \(.*×.*\) [+−]', s['produces']) for s in steps):
        return False  # the split is written
    givens = {f'given:{n}' for n in gives}
    expansions = {s['id'] for s in steps if EXPAND.match(s['produces']) and set(s['works_on']) <= givens}
    units = [s for s in steps if MUL.match(s['produces']) and set(s['works_on']) <= givens | expansions
             and set(s['works_on']) & (givens | expansions)]
    if len(units) < 2:
        return False
    terms = [MUL.match(s['produces']) for s in units]
    a, b = gives['a'], gives['b']
    text = f'{fmt(a)} × {fmt(b)} = ' + ' + '.join(f'{m.group(1)} × {m.group(2)}' for m in terms)
    works = sorted(set().union(*[set(s['works_on']) for s in units]), key=lambda w: (not w.startswith('given'), w))
    ids = [s['id'] for s in steps]
    after = max([ids.index(w) for w in works if w in ids], default=-1)
    new_id = 'split'
    assert new_id not in ids
    for s in units:
        s['works_on'] = [new_id]
    steps.insert(after + 1, {'id': new_id, 'works_on': works, 'produces': text})
    return True


if __name__ == '__main__':
    dry = '--dry' in sys.argv
    collected = {p['id']: p for p in json.loads((PROC / 'domain/collect/collected.json').read_text())}
    n = collections.Counter()
    for f in sorted((PROC / 'divided').glob('*.json')):
        d = json.loads(f.read_text())
        p = collected[d['problem']]
        if p['form'] != 'product':
            continue
        if write_out(d, p['gives']):
            n['written'] += 1
            if dry and n['written'] <= 4:
                print(json.dumps(d['steps'], ensure_ascii=False, indent=0)[:1500])
            if not dry:
                f.write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
    print(dict(n))
