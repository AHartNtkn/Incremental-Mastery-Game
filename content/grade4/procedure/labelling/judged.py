"""Job 3's judgments on each question's solutions (labelling/JUDGE.md), applied to ../labels.json.

    python3 judged.py preview <question>     apply only judged/<question>.json to a copy and check its rules there
    python3 judged.py apply                  apply every judged/*.json to ../labels.json

labels.json is job 3's output: these judgments are applied to it in place. Each judged/<question>.json
settles, for every solution of the question, the method it uses (P step 3, "Problems that differ only in what they
give", "Different methods and different questions" and the sameness of methods there), the steps that give that
method's result where it goes on past it (P step 4, "Only the steps from B's inputs to B's result belong to B"), and
the steps that only gather the results of one skill on several inputs (P step 3, the gathering sentence):

    {"question": q,
     "skills": {id: {"takes": ..., "produces": ...}},       new methods of q, or new wording for one of its methods
     "decisions": [{"solution": "<problem>.<solution>", "method": id,
                    "result_steps": [step ids]?,             only where the solution goes on past the method's result
                    "gather": [step ids]?,                   steps that only gather, count or order results
                    "relabel": {step id: label}?,            any other step label job 3 corrects
                    "why": one line}],
     "wording_gaps": [where P's wording left the judgment open, quoting the sentence]}

Applying is idempotent. A method no solution uses any more is dropped: steps that named it name its question, and
solvable lists the methods its solutions went to. A step naming a method of a question with several methods, outside
that question's own solutions, names the question (P step 4); a step naming a question with one method names that
method."""
import json, sys, pathlib, collections, os, shutil
HERE = pathlib.Path(__file__).resolve().parent
P = HERE.parent
sys.path.insert(0, str(P.parents[2] / 'procedure'))


def apply(labels, files):
    sols, steps, mo = labels['solutions'], labels['steps'], labels['method_of']
    labels.setdefault('result_steps', {})
    q_old = dict(mo)
    sols0 = dict(sols)
    went = collections.defaultdict(set)
    Js = [(f, json.loads(pathlib.Path(f).read_text())) for f in files]
    for f, J in Js:  # every judgment's definitions first: a decision may name a method another judgment defines
        for sid, d in (J.get('skills') or {}).items():
            labels['skills'][sid] = {'takes': d['takes'], 'produces': d['produces']}
            mo[sid] = J['question']
    for f, J in Js:
        Q = J['question']
        mine = {k for k, m in sols0.items() if q_old.get(m, m) == Q}
        seen = set()
        for dec in J['decisions']:
            k, new = dec['solution'], dec['method']
            if k not in sols:
                raise SystemExit(f'{f}: {k} is no solution')
            if new not in labels['skills']:
                raise SystemExit(f'{f}: {k}: method {new} has no definition')
            mo.setdefault(new, Q)
            seen.add(k)
            old = sols[k]
            went[old].add(new)
            sols[k] = new
            d = json.loads((P / f'divided/{k}.json').read_text())
            ids = [s['id'] for s in d['steps']]
            if old != new:
                for i in ids:
                    if steps[f'{k}.{i}'] == old:
                        steps[f'{k}.{i}'] = new
            if dec.get('result_steps'):
                labels['result_steps'][k] = list(dec['result_steps'])
            else:
                labels['result_steps'].pop(k, None)
            for i in dec.get('gather') or []:
                steps[f'{k}.{i}'] = 'gather'
            for i, l in (dec.get('relabel') or {}).items():
                if i not in ids:
                    raise SystemExit(f'{f}: {k}.{i} is no step')
                steps[f'{k}.{i}'] = l
        missing = mine - seen
        if missing:
            raise SystemExit(f'{f}: no decision for {len(missing)} solutions of {Q}, such as {sorted(missing)[0]}')
    used = set(sols.values())
    dropped = {m for m in mo if m not in used}
    for m in dropped:
        del mo[m]
    by_q = collections.defaultdict(set)
    for m, q in mo.items():
        by_q[q].add(m)
    for st, l in list(steps.items()):
        if l in dropped:
            l = q_old.get(l, l)
        if l in dropped and l not in by_q:  # a question all of whose methods went elsewhere: where its solutions went
            to = {mo.get(m, m) for m in went.get(l, ())}
            if len(to) == 1:
                l = next(iter(to))
        if l in by_q and len(by_q[l]) == 1 and l not in by_q[l]:
            l = next(iter(by_q[l]))
        own_q = mo.get(sols[st.rsplit('.', 1)[0]])
        if l in mo and len(by_q[mo[l]]) > 1 and mo[l] != own_q:
            l = mo[l]
        steps[st] = l
    labelled = used | set(steps.values()) | set(mo) | set(mo.values())
    for sk in list(labels['skills']):
        if sk not in labelled:
            del labels['skills'][sk]
    for pid, ms in labels.get('solvable', {}).items():
        out = set()
        for m in ms:
            out |= (went.get(m, {m}) if m in dropped else {m})
        labels['solvable'][pid] = sorted(x for x in out if x in mo or x in used)
    if not labels['result_steps']:
        del labels['result_steps']
    return dropped


def preview(Q):
    import rules as R, solutions as S
    tmp = pathlib.Path(f'/tmp/judge_preview/{Q}')
    shutil.rmtree(tmp, ignore_errors=True)
    (tmp / 'procedure').mkdir(parents=True)
    for x in ('divided', 'domain', 'rules'):
        os.symlink(P / x, tmp / 'procedure' / x)
    labels = json.loads((P / 'labels.json').read_text())
    named = {d['method'] for d in json.loads((HERE / f'judged/{Q}.json').read_text())['decisions']}
    for f in (HERE / 'judged').glob('*.json'):  # methods another judgment defines that this one sends solutions to
        o = json.loads(f.read_text())
        if o['question'] != Q:
            for sid, d in (o.get('skills') or {}).items():
                if sid in named and sid not in labels['skills']:
                    labels['skills'][sid] = {'takes': d['takes'], 'produces': d['produces']}
                    labels['method_of'][sid] = o['question']
    dropped = apply(labels, [HERE / f'judged/{Q}.json'])
    (tmp / 'procedure/labels.json').write_text(json.dumps(labels))
    S.read(tmp)  # refuses malformed labels
    ms = {m for m, q in labels['method_of'].items() if q == Q} | {Q}
    mine = {k for k, m in labels['solutions'].items() if m in ms}
    bad, seen = R.check(tmp)
    bad = [(w, m) for w, m in bad if w.split('.')[0] + '.' + w.split('.')[1] in mine or m.split(':')[0].split('.')[0] in ms]
    seen = {k: v for k, v in seen.items() if k in ms}
    for w, m in bad:
        print(f'{w}: {m}')
    print(f'{Q}: methods now {sorted(ms - {Q}) or [Q]}; dropped {sorted(dropped)}; {sum(seen.values())} steps checked; {len(bad)} disagree')
    return not bad


if __name__ == '__main__':
    if sys.argv[1:2] == ['preview']:
        sys.exit(0 if preview(sys.argv[2]) else 1)
    if sys.argv[1:] == ['apply']:
        labels = json.loads((P / 'labels.json').read_text())
        dropped = apply(labels, sorted((HERE / 'judged').glob('*.json')))
        (P / 'labels.json').write_text(json.dumps(labels, indent=1, ensure_ascii=False, sort_keys=True) + '\n')
        print(f'applied; dropped methods {sorted(dropped)}')
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
