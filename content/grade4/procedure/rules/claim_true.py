"""Grade 4: claim_true's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A kind of shape, or what a claim says about it, is written as a record of
the attributes it fixes, the way the problems give a shape's attributes: {"sides": 3, "equal_sides": [">=", 2]}, a
whole number meaning exactly that many and [">=", n] meaning at least n. equal_sides counts the sides in the largest
group of equal sides (0 when no two are equal).

Whether a claim holds is settled over every triangle and quadrilateral, each described by its numbers of sides,
equal sides, right angles, obtuse angles, pairs of parallel sides and pairs of perpendicular sides.
"""
import itertools as _it


def _shapes():
    out = []
    for es, (r, o) in _it.product((0, 2, 3), ((1, 0), (0, 1), (0, 0))):
        if not (es == 3 and (r or o)):  # an equilateral triangle's angles are all acute
            out.append(dict(sides=3, equal_sides=es, right_angles=r, obtuse_angles=o, parallel_pairs=0,
                            perpendicular_pairs=r))
    quads = []  # (parallel pairs, right angles, obtuse angles, equal sides, perpendicular pairs)
    for es in (0, 2, 3):
        for r, obt in ((0, (1, 2, 3)), (1, (1, 2)), (2, (1,))):  # no parallel sides
            quads += [(0, r, o, es, p) for o in obt for p in (r, r + 1)]
        quads += [(1, 0, o, es, p) for o in (1, 2) for p in (0, 1)]  # exactly one pair of parallel sides
        quads += [(1, 2, 1, es, 2)]
    quads += [(2, 0, 2, es, 0) for es in (2, 4)] + [(2, 4, 0, es, 4) for es in (2, 4)]
    for pp, r, o, es, p in quads:
        out.append(dict(sides=4, equal_sides=es, right_angles=r, obtuse_angles=o, parallel_pairs=pp,
                        perpendicular_pairs=p))
    return out


_SHAPES = _shapes()


def _fits(shape, attrs):
    for k, v in attrs.items():
        if k not in shape:
            return False
        if isinstance(v, list):
            op, n = v
            if not {">=": shape[k] >= n, "<=": shape[k] <= n}[op]:
                return False
        elif shape[k] != v:
            return False
    return True


def _both(a, b):
    return any(_fits(s, a) and _fits(s, b) for s in _SHAPES)


def _every(a, b):
    return all(_fits(s, b) for s in _SHAPES if _fits(s, a))


_ADJ = {"equilateral": {"equal_sides": 3}, "isosceles": {"equal_sides": [">=", 2]}, "scalene": {"equal_sides": 0},
        "right": {"right_angles": [">=", 1]}, "obtuse": {"obtuse_angles": [">=", 1]},
        "acute": {"right_angles": 0, "obtuse_angles": 0}}
_NOUN = {"shape": {}, "polygon": {}, "triangle": {"sides": 3}, "quadrilateral": {"sides": 4},
         "trapezoid": {"sides": 4, "parallel_pairs": [">=", 1]}, "parallelogram": {"sides": 4, "parallel_pairs": 2},
         "rectangle": {"sides": 4, "right_angles": 4}, "rhombus": {"sides": 4, "equal_sides": 4},
         "square": {"sides": 4, "right_angles": 4, "equal_sides": 4}}
_COUNT = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4}
_FEATURE = {"right angle": "right_angles", "obtuse angle": "obtuse_angles", "parallel sides": "parallel_pairs",
            "perpendicular sides": "perpendicular_pairs", "sides": "sides", "equal sides": "equal_sides"}


def _words(phrase):
    w = phrase.lower().replace("pairs of ", "").replace("pair of ", "").split()
    return [x[:-1] if x == "angles" or (x.endswith("s") and x[:-1] in _NOUN) else x for x in w]


def _feature(phrase):
    """What a phrase such as "at least one right angle" or "parallel sides" fixes."""
    w = _words(phrase)
    at_least = w[:2] == ["at", "least"]
    w = w[2:] if at_least else w
    n = None
    if w and (w[0] in _COUNT or w[0].isdigit()):
        n, w = _COUNT.get(w[0]) or int(w[0]), w[1:]
    rest = " ".join(w)
    if rest in _ADJ:
        return dict(_ADJ[rest])
    key = _FEATURE[rest]
    return {key: [">=", n or 1] if at_least or n is None else n}


def _define(kind):
    """The attributes that make a shape the kind a phrase such as "an isosceles triangle" names."""
    head, _, extra = kind.lower().partition(" with ")
    w = [x for x in _words(head) if x not in ("a", "an", "every", "any", "all")]
    out = dict(_NOUN[w[-1]])
    for adj in w[:-1]:
        out.update(_ADJ[adj])
    if extra:
        out.update(_feature(extra))
    return out


def _negate(attrs):
    (k, v), = attrs.items()
    if v != [">=", 1]:
        raise ValueError(attrs)
    return {k: 0}


def _parse(claim):
    """(how the claim relates its two parts, the shapes it is about, what it says of them)."""
    c = claim.lower().strip().rstrip(".")
    for sep, rel in ((" can be both ", "both"), (" cannot have ", "none"), (" cannot be ", "none"),
                     (" can have ", "both"), (" can be ", "both"), (" has ", "every"),
                     (" have ", "every"), (" is ", "every"), (" are ", "every")):
        if sep in c:
            subj, prop = c.split(sep, 1)
            a = _define(subj)
            if rel == "both" and " and " in prop:
                p, q = prop.split(" and ")
                return "both", {**a, **_feature(p)}, {**a, **_feature(q)}
            kind = _words(prop)[-1] in _NOUN
            b = _define(prop) if kind else _feature(prop)
            if not kind and "sides" in a and "sides" not in b and rel == "every":
                b = {"sides": a["sides"], **b}
            if rel == "none":
                one = list(b.values()) == [[">=", 1]]
                return ("every", a, _negate(b)) if one else ("none", a, b)
            return rel, a, b
    raise ValueError(claim)


def _holds(claim):
    rel, a, b = _parse(claim)
    return {"both": _both, "every": _every, "none": lambda a, b: not _both(a, b)}[rel](a, b)


RULES = {
    "claim_true": {
        "result": {
            "words": "true if the claim holds for every shape it is about (for a claim that a shape can be something, "
                     "if some shape is; for a claim that it can't be, if none is), false if not",
            "run": lambda claim: _holds(claim),
        },
        "define": {
            "words": "the attributes that make a shape the named kind",
            "run": lambda kind: _define(kind),
        },
        "restate": {
            "words": "the claim as two records of attributes: the shapes it is about, and what it says every one of "
                     "them has",
            "run": lambda claim: list(_parse(claim)[1:]),
        },
        "both": {
            "words": "true if some shape has every attribute of both kinds, false if no shape can",
            "run": lambda a, b: _both(a, b),
        },
        "every": {
            "words": "true if every shape with the first record's attributes also has the second's, false if some "
                     "shape has the first's and not the second's",
            "run": lambda a, b: _every(a, b),
        },
    },
}
