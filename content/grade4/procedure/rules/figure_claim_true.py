"""Grade 4: figure_claim_true's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A figure is given the way the problems give it: a polygon's corners in
order, their names (points), the sides marked equal (equal: groups of side numbers, side i running from corner i to
the next), the corners marked right (right: corner numbers), side lengths (labels: side number -> length) and their
unit. What the figure is or has is read from these marks, never measured off the drawing. A truth value is true or
false; a length with its unit is written as text, "1 cm"; a line is [[x, y], [x, y]]; a kind of triangle is text,
"right triangle".

Claims are read in three forms: two named angles are equal; a named triangle is one kind of triangle or both of two
kinds; if a named triangle is some kind, a named side must be some length. A claim in other words is outside what the
rules read.
"""
import re as _re


def _corners(figure):
    poly = figure["polygon"]
    names = {tuple(v): k for k, v in figure["points"].items()}
    return [names[tuple(p)] for p in poly]


def _sides(figure):
    c = _corners(figure)
    return [frozenset((c[i], c[(i + 1) % len(c)])) for i in range(len(c))]


def _side_index(figure, name):
    s = frozenset(name)
    return _sides(figure).index(s)


def _equal_groups(figure):
    """Sides known equal: the marked groups, and sides labelled the same length."""
    groups = [set(g) for g in figure.get("equal", [])]
    by_len = {}
    for i, v in (figure.get("labels") or {}).items():
        by_len.setdefault(v, set()).add(int(i))
    groups += [g for g in by_len.values() if len(g) > 1]
    return groups


def _known_equal(figure, i, j):
    return i == j or any(i in g and j in g for g in _equal_groups(figure))


def _is_kind(figure, kind):
    n = len(figure["polygon"])
    if n != 3:
        raise ValueError("not a triangle")
    most = max([len(g) for g in _equal_groups(figure)] + [1])
    return {"right": bool(figure.get("right")), "isosceles": most >= 2, "equilateral": most >= 3}[kind]


def _opposite_side(figure, corner):
    return next(i for i, s in enumerate(_sides(figure)) if corner not in s)


def _angle(name):
    n = name.replace("∠", "")
    if len(n) != 3:
        raise ValueError(name)
    return n[1], frozenset((n[0], n[2]))


def _parse(claim):
    m = _re.search(r"(∠\w{3}) and (∠\w{3}).* are equal", claim)
    if m:
        return "equal_angles", (m.group(1), m.group(2))
    m = _re.fullmatch(r"\s*if △(\w{3}) is (?:an? )?(\w+), (\w{2}) must be ([\d.]+) ?(\w+)\s*", claim)
    if m:
        return "length_if", (m.group(2), m.group(3), m.group(4) + " " + m.group(5))
    m = _re.fullmatch(r"\s*△(\w{3}) is (?:both )?(?:an? )?(\w+) triangle(?: and (?:an? )?(\w+) triangle)?\s*", claim)
    if m:
        return "kinds", [k for k in (m.group(2), m.group(3)) if k]
    raise ValueError(claim)


def _num(s):
    v = float(s)
    return int(v) if v == int(v) else v


def _length_if(figure, claim):
    kind, side, _ = _parse(claim)[1]
    if kind != "equilateral":
        raise ValueError("the kind doesn't fix the side")
    labels = figure.get("labels") or {}
    if not labels:
        raise ValueError("no side's length is known")
    i = _side_index(figure, side)
    v = labels.get(str(i), next(iter(labels.values())))
    return f"{_num(v)} {figure['unit']}"


def _same_length(a, b):
    na, ua = a.split()
    nb, ub = b.split()
    return float(na) == float(nb) and ua == ub


def _result(figure, claim):
    form, what = _parse(claim)
    if form == "equal_angles":
        (v1, _), (v2, _) = (_angle(a) for a in what)
        return _known_equal(figure, _opposite_side(figure, v1), _opposite_side(figure, v2))
    if form == "kinds":
        return all(_is_kind(figure, k) for k in what)
    return _same_length(_length_if(figure, claim), what[2])


def _symmetry(figure):
    """The line from the corner between two sides known equal to the middle of the side across from it."""
    sides = _sides(figure)
    for g in _equal_groups(figure):
        for i in g:
            for j in g:
                if i < j and sides[i] & sides[j]:
                    (apex,) = sides[i] & sides[j]
                    a, b = (figure["points"][x] for x in sides[_opposite_side(figure, apex)])
                    mid = [_num(round((a[0] + b[0]) / 2, 6)), _num(round((a[1] + b[1]) / 2, 6))]
                    return [list(figure["points"][apex]), mid]
    raise ValueError("no two sides with a corner between them are known equal")


def _same_line(v):
    return sorted([round(float(c), 6) for c in p] for p in v)


def _fold(line, claim, figure):
    """Whether the two angles the claim names are the same angle folded over the line: the corner on the line stays,
    the two corners off it change places."""
    form, what = _parse(claim)
    if form != "equal_angles":
        raise ValueError(claim)
    on = [k for k, p in figure["points"].items() if [float(c) for c in p] in [[float(c) for c in q] for q in line]]
    if len(on) != 1:
        raise ValueError("the line doesn't run from one corner")
    a, b = [k for k in figure["points"] if k != on[0]]
    swap = {a: b, b: a, on[0]: on[0]}
    (v1, e1), (v2, e2) = (_angle(x) for x in what)
    return swap[v1] == v2 and frozenset(swap[x] for x in e1) == e2


def _kind_check(result, figure):
    m = _re.fullmatch(r"(\w+) triangle", result) if isinstance(result, str) else None
    return bool(m) and _is_kind(figure, m.group(1))


def _all_kinds(kinds, claim):
    form, what = _parse(claim)
    if form != "kinds":
        raise ValueError(claim)
    have = {k.replace(" triangle", "") for k in kinds}
    return all(k in have for k in what)


def _compare_length(length, claim):
    form, what = _parse(claim)
    if form != "length_if":
        raise ValueError(claim)
    return _same_length(length, what[2])


RULES = {
    "figure_claim_true": {
        "result": {
            "words": "true if what the figure's marks and lengths fix makes the claim hold, false if it makes the "
                     "claim fail",
            "run": _result,
        },
        "symmetry": {
            "words": "the triangle's line of symmetry: from the corner between the two sides known equal to the middle "
                     "of the side across from it",
            "run": _symmetry,
            "same": _same_line,
        },
        "fold": {
            "words": "whether the claim that two angles are equal holds because folding along the line of symmetry, "
                     "which keeps the corner on it and swaps the other two, lays one angle exactly on the other",
            "run": _fold,
        },
        "kind": {
            "words": "a kind of triangle the figure's marks make it: right if a corner is marked right, isosceles if "
                     "two sides are known equal, equilateral if all three are",
            "check": _kind_check,
        },
        "all_kinds": {
            "words": "true if the triangle is every kind the claim names, false if it isn't one of them",
            "run": _all_kinds,
        },
        "length_if": {
            "words": "the length the claim's side must have if the triangle is the kind the claim supposes: in an "
                     "equilateral triangle every side is as long as a side whose length is known",
            "run": _length_if,
            "same": lambda v: [float(v.split()[0]), v.split()[1]],
        },
        "compare_length": {
            "words": "true if the length the side must have is the length the claim says, false if not",
            "run": _compare_length,
        },
    },
}
