"""Theory review 12 of note 104 (round 6, reader B): the reviewer's own measurements.

Run in a scratch tree of 310d3c42 with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure:
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-12-check.py signatures
    python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-12-check.py runs

signatures - over every production (not only `ports` types): signatures that are mixed in §1's sense (a
             single-input and a multi-input port of one sort), signatures with two multi-input ports, and
             those with two multi-input ports of one sort.
runs       - (H)'s words on made-up signatures with two multi-input ports of one sort, which §1's
             definition calls unmixed, so (H) is stated there: the port functions §1's (H) row admits
             ("every sort-respecting port function" at bounded ports; "distinct carriers, length <= n_s"
             within each `*` list), against the same with no carrier in both runs. And what
             bindings.count says on each signature under LAWS["H"].
"""
import sys, itertools


def setup():
    sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')


def multi(tk):
    return tk[3] is None or tk[3] > 1


def signatures():
    setup()
    import productions as P, construct as K
    mixed, two, two_same, n = [], [], [], 0
    for r, p in sorted(P.PRODUCTIONS.items()):
        for sig in p.get('ports') or []:
            n += 1
            toks = [K.parse_token(x) for x in sig]
            var = [t for t in toks if multi(t)]
            fix = [t for t in toks if not multi(t)]
            if any(f[0] == v[0] for f in fix for v in var):
                mixed.append((r, sig))
            if len(var) > 1:
                two.append((r, sig))
                if len({v[0] for v in var}) < len(var):
                    two_same.append((r, sig))
    print({"productions": len(P.PRODUCTIONS), "signatures": n, "mixed": mixed,
           "two_multi_input": two, "two_multi_input_one_sort": two_same})


def runs():
    setup()
    import bindings as B
    ns = 2
    car = list(range(ns))

    def lists(lo, hi, distinct):
        return [r for k in range(lo, hi + 1) for r in itertools.product(car, repeat=k)
                if not distinct or len(set(r)) == len(r)]

    cases = {
        "two bounded ports word{1,2}, word{1,2}": (lists(1, 2, False), lists(1, 2, False)),
        "two `*` ports number*, number*": (lists(1, ns, True), lists(1, ns, True)),
        "a bounded and a `*` port word{1,2}, word*": (lists(1, 2, False), lists(1, ns, True)),
    }
    for name, (a, b) in cases.items():
        words = len(a) * len(b)
        apart = sum(1 for x in a for y in b if not set(x) & set(y))
        print(f"{name}, {ns} carriers of the sort: (H)'s words admit {words} ordered port functions; "
              f"with no carrier in both runs {apart}")
    import productions as P
    for r, sig, srt in [("zz.two_bounded", ["word{1,2}", "word{1,2}"], "word"),
                        ("zz.two_star", ["number*", "number*"], "number"),
                        ("zz.mix_star", ["number", "number*"], "number")]:
        P.PRODUCTIONS[r] = {"ports": [sig]}
        try:
            print(r, "count:", B.count(r, {srt: ns}, None, "H"))
        except SystemExit as e:
            print(r, "refused:", e)


if __name__ == "__main__":
    {"signatures": signatures, "runs": runs}[sys.argv[1]]()
