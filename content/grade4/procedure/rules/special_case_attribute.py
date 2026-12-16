"""Grade 4: special_case_attribute's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A kind's attributes are a list of statements, each written one way:
"4 right angles", "4 sides the same length", "opposite sides the same length", "2 pairs of parallel sides", "at least
1 pair of parallel sides", "3 sides the same length", "at least 2 sides the same length". A list of attributes
describes a kind when every shape with all of them is of that kind and every shape of that kind has all of them;
several lists can describe one kind, so the rules that give such lists check.
"""

RIGHT4, EQ4, OPP, PAR2, PAR1 = ("4 right angles", "4 sides the same length", "opposite sides the same length",
                                "2 pairs of parallel sides", "at least 1 pair of parallel sides")
EQ3, EQ2 = "3 sides the same length", "at least 2 sides the same length"

# what a shape with one attribute also has (among shapes of the same number of sides)
_IMPLIES = {RIGHT4: {PAR2}, EQ4: {PAR2}, PAR2: {OPP, PAR1}, OPP: {PAR2}, EQ3: {EQ2}}

# each kind's definition
_KINDS = {
    "quadrilateral": set(), "trapezoid": {PAR1}, "parallelogram": {PAR2}, "rectangle": {RIGHT4},
    "rhombus": {EQ4}, "square": {RIGHT4, EQ4},
    "triangle": set(), "isosceles triangle": {EQ2}, "equilateral triangle": {EQ3},
}


def _closure(attrs):
    out, todo = set(), list(attrs)
    while todo:
        a = todo.pop()
        if a not in out:
            out.add(a)
            todo += _IMPLIES.get(a, ())
    return out


def _has(kind):
    return _closure(_KINDS[kind])


def _describes(attrs, kind):
    return isinstance(attrs, list) and bool(attrs) and _closure(attrs) == _has(kind)


def _extra(of, shape):
    general = _closure(of)
    return [a for a in shape if a not in general]


def _result_check(result, shape, of):
    if not isinstance(result, list) or not result or not _has(of) <= _has(shape):
        return False
    return (all(a in _has(shape) and a not in _has(of) for a in result)
            and _closure(_has(of) | set(result)) == _has(shape))


RULES = {
    "special_case_attribute": {
        "result": {
            "words": "what the first kind has beyond the second: attributes every shape of the first kind has and not "
                     "every shape of the second does, which together with the second kind's make a shape of the first "
                     "kind",
            "check": _result_check,
            "same": sorted,
        },
        "attributes": {
            "words": "the kind's attributes: attributes every shape of that kind has, which together make a shape of "
                     "that kind",
            "check": lambda result, kind: _describes(result, kind),
            "same": sorted,
        },
        "extra": {
            "words": "the attributes listed for the first kind that the second kind's attributes don't already give",
            "run": _extra,
            "same": sorted,
        },
    },
}
