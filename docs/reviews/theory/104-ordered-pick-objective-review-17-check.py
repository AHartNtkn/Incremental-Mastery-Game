"""Theory review 17 of note 104 (round 9, reader A): the reviewer's own measurements.

perprod - run in a scratch tree of 3486ac9b with note 104's two patches applied
          (git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
          from content/grade4/procedure:
              python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-17-check.py perprod
          Round 9 reads §6 step 5 per production: "every `ports` candidate of a type whose production has a
          mixed signature (any one of its signatures) is ineligible, as `bindings.count` refuses the whole
          production". Checks that claim against the tool and the record: (1) the grade 4 `ports` types,
          those whose production has several signatures, and whether any signature is mixed; (2) count on
          two made-up productions that share one unmixed signature, one alone and one with a mixed second
          signature, at a display only the unmixed signature can fill (the first must count, the second
          must refuse under every LAWS entry); (3) which tool writes a candidate's `ineligible` field
          (a candidate is eligible or not as a whole).
sq      - run from the root of the repository at 3486ac9b:
              python3 docs/reviews/theory/104-ordered-pick-objective-review-17-check.py sq
          Each of note 104's six drafts' A1 status quo, and whether it is one of the options (ask.py's
          A1 test), so the clause record's new status quo can be read beside the others.
"""
import json, pathlib, re, sys


def perprod():
    sys.path[:0] = ['tools', '.', '../../../procedure']
    import productions as P, bindings as B
    t = json.load(open('translation.json'))
    laws, ct = t['conventions']['laws'], t['candidates']['types']
    ports = sorted(r for r, cs in ct.items() if any(laws[c['template']]['pick']['binds'] == 'ports' for c in cs))
    several = [r for r in ports if len((P.PRODUCTIONS.get(r) or {}).get('ports') or []) > 1]
    mixed = []
    for r in ports:
        try:
            for law in B.LAWS:
                B.count(r, {'number': 1}, None, law)
        except SystemExit as e:
            if 'mixed signature' in str(e):
                mixed.append(r)
    print(f"(1) ports types {len(ports)}; with several signatures {len(several)}; refused as mixed by count: {mixed}")
    P.PRODUCTIONS['zz.alone'] = {'ports': [['number', 'word']]}
    P.PRODUCTIONS['zz.with_mixed'] = {'ports': [['number', 'word'], ['number', 'number*']]}
    for rule in ('zz.alone', 'zz.with_mixed'):
        res = {}
        for law in B.LAWS:
            try:
                res[law] = B.count(rule, {'number': 1, 'word': 1}, None, law)
            except SystemExit as e:
                res[law] = 'refused: mixed' if 'mixed signature' in str(e) else f'refused: {e}'
        print(f"(2) {rule} at one number and one word: {res}")
    tools = pathlib.Path('tools')
    writers = sorted(p.name for p in tools.glob('*.py') if re.search(r'["\']ineligible["\']\s*:|ineligible=', p.read_text()))
    print(f"(3) tools that write `ineligible`: {writers}; fields of a candidate: "
          f"{sorted({k for cs in ct.values() for c in cs for k in c})}")


def sq():
    for p in sorted(pathlib.Path('docs/ask-drafts').glob('pick-*.json')):
        a1 = json.loads(p.read_text())['steps']['A1']
        print(f"{p.stem}: status quo is option {a1['options'].index(a1['status_quo']) + 1 if a1['status_quo'] in a1['options'] else None}"
              f" of {len(a1['options'])}: {a1['status_quo'][:110]}")


{'perprod': perprod, 'sq': sq}[sys.argv[1]]()
