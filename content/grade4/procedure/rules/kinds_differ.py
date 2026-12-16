"""Grade 4: kinds_differ's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A kind of shape is its name as written ("rhombus"). An attribute that
tells two kinds apart is [the kind that must have it, the attribute], the attribute written as a statement; the
attributes that tell them apart are a list of those, in any order.
"""

# What every shape of each kind must have, every attribute its definition brings with it written out. A kind is a
# special case of another when it must have everything the other must. (A trapezoid is a quadrilateral with at least
# one pair of parallel sides.)
_QUAD = {"4 sides"}
_PGRAM = _QUAD | {"at least 1 pair of parallel sides", "2 pairs of parallel sides", "opposite sides equal"}
_TRI = {"3 sides"}
_MUST = {
    "quadrilateral": _QUAD,
    "trapezoid": _QUAD | {"at least 1 pair of parallel sides"},
    "parallelogram": _PGRAM,
    "rectangle": _PGRAM | {"4 right angles"},
    "rhombus": _PGRAM | {"4 equal sides"},
    "square": _PGRAM | {"4 right angles", "4 equal sides"},
    "triangle": _TRI,
    "right triangle": _TRI | {"1 right angle"},
    "acute triangle": _TRI | {"3 acute angles"},
    "obtuse triangle": _TRI | {"1 obtuse angle"},
    "isosceles triangle": _TRI | {"at least 2 equal sides"},
    "equilateral triangle": _TRI | {"at least 2 equal sides", "3 equal sides", "3 acute angles"},
    "scalene triangle": _TRI | {"no equal sides"},
}


def _kind(name):
    n = name.strip().lower()
    n = n[:-1] if n.endswith("s") and n[:-1] in _MUST else n
    if n not in _MUST:
        raise ValueError(f"unknown kind of shape {name!r}")
    return n


def _apart(shapes):
    a, b = shapes
    ka, kb = _kind(a), _kind(b)
    ma, mb = _MUST[ka], _MUST[kb]
    if ma <= mb or mb <= ma:
        raise ValueError("one kind is a special case of the other")
    return [[a, t] for t in sorted(ma - mb)] + [[b, t] for t in sorted(mb - ma)]


def _same(v):
    return sorted([_kind(k), t] for k, t in v)


RULES = {
    "kinds_differ": {
        "result": {
            "words": "every attribute one of the two kinds must have and the other need not, each with the kind that "
                     "must have it",
            "run": _apart,
            "same": _same,
        },
        "attribute": {
            "words": "one attribute that tells the two kinds apart: an attribute one kind must have and the other "
                     "need not, with the kind that must have it",
            "check": lambda result, shapes: _same([result])[0] in _same(_apart(shapes)),
        },
    },
}
