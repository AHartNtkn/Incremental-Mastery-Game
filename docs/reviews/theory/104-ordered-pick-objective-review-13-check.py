"""Theory review 13 of note 104 (round 7, reader A): the reviewer's own checks.

Run in a scratch tree of facfa7e6 with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-13-check.py signatures
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-13-check.py refusal

signatures - round 7's "mixed" (two ports of one sort, at least one taking a list) over every signature
             of every production, read from the port tokens by a regular expression of its own (not
             construct.parse_token, not counter_check.py's `mixed`), with the token shapes seen.
refusal    - §6 step 5 refuses "a type whose production has a mixed signature" under rule 7(d). check.py's
             translate stage (decision 2026-11-30 "A family refused under rule 7(d) is a reported
             obstruction") fails a refused type that has a candidate feasible under rule 8 and eligible.
             Lists the types whose recorded candidates hold a `ports` template beside such a candidate
             whose template does not pick `ports`: refusing any of them on its signature would be failed.
"""
import sys, json, re, collections

sys.path[:0] = ['tools', '.', '../../../procedure']


def signatures():
    import productions as P
    n, mixed, shapes = 0, [], collections.Counter()
    for r, p in sorted(P.PRODUCTIONS.items()):
        for sig in p.get('ports') or []:
            n += 1
            by = collections.defaultdict(list)
            for x in sig:
                s, suf = re.fullmatch(r'([a-z_]+)(.*)', x).groups()
                shapes['<sort>' + suf] += 1
                hi = suf.strip('{}').split(',')[-1] if suf.startswith('{') else None
                by[s].append(suf in ('*', '+') or (hi is not None and hi != '1'))
            if any(len(v) > 1 and any(v) for v in by.values()):
                mixed.append([r, sig])
    print(json.dumps({'productions': len(P.PRODUCTIONS), 'signatures': n, 'mixed': mixed,
                      'token_shapes': dict(shapes)}, indent=1))


def refusal():
    import construct
    t = json.load(open('translation.json'))
    laws, ct = t['conventions']['laws'], t['candidates']['types']
    binds = lambda c: laws[c['template']]['pick']['binds']
    both = {}
    for r, cs in sorted(ct.items()):
        ports = [c['template'] for c in cs if binds(c) == 'ports']
        other = [c['template'] for c in cs
                 if binds(c) != 'ports' and construct._feasible(c) and not c.get('ineligible')]
        if ports and other:
            both[r] = {'ports': ports, 'feasible_other': other}
    print(json.dumps({'types': len(both), 'by_type': both}, indent=1))


{'signatures': signatures, 'refusal': refusal}[sys.argv[1]]()
