"""Theory review 15 of note 104 (round 8, reader A): the reviewer's own check.

Run in a scratch tree of 0c6aee64 with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-15-check.py multisig

multisig - §6 step 5 (round 8) makes "a type's `ports` candidates there" ineligible on a mixed signature.
           The record's `ineligible` is a field of a candidate of a type (translation.json
           candidates.types[r][i]), not of a signature. Lists the `ports` types whose production declares
           more than one signature (where "there" can mean the whole candidate or only that signature),
           which fields a recorded candidate carries, and which of those types also hold a feasible,
           eligible candidate whose template does not pick `ports` (as check.py's refusal test reads it).
"""
import sys, json

sys.path[:0] = ['tools', '.', '../../../procedure']


def multisig():
    import construct, productions as P
    t = json.load(open('translation.json'))
    laws, ct = t['conventions']['laws'], t['candidates']['types']
    binds = lambda c: laws[c['template']]['pick']['binds']
    fields = sorted({k for cs in ct.values() for c in cs for k in c})
    out = {}
    for r, cs in sorted(ct.items()):
        if not any(binds(c) == 'ports' for c in cs):
            continue
        sigs = (P.PRODUCTIONS.get(r) or {}).get('ports') or []
        if len(sigs) > 1:
            other = sorted({c['template'] for c in cs if binds(c) != 'ports'
                            and construct._feasible(c) and not c.get('ineligible')})
            out[r] = {'signatures': len(sigs), 'feasible_other': other}
    print(json.dumps({'candidate_fields': fields, 'ports_types': sum(
        any(binds(c) == 'ports' for c in cs) for cs in ct.values()),
        'ports_types_with_several_signatures': len(out), 'by_type': out}, indent=1))


{'multisig': multisig}[sys.argv[1]]()
