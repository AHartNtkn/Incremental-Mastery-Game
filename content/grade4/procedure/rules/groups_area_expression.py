"""Grade 4: groups_area_expression's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. An area model of rectangles joined into one is written [the joined
side, as its lengths in order, the other side]: [[10, 10, 10, 10], 22]. An expression is written as text with ×, +
and brackets, "(4 × 10) × 22".
"""
import re as _re


def _whole(*vs):
    for v in vs:
        if isinstance(v, bool) or not isinstance(v, int) or v < 1:
            raise ValueError(v)


def _model(k, r, c):
    _whole(k, r, c)
    return [[r] * k, c]


def _eval(expr):
    """The value of an expression of whole numbers with ×, + and brackets; None where it isn't one."""
    toks = _re.findall(r"\d[\d,]*|[×x*+()]|\S", expr)
    pos = 0

    def atom():
        nonlocal pos
        if pos < len(toks) and toks[pos] == "(":
            pos += 1
            v = add()
            if pos >= len(toks) or toks[pos] != ")":
                raise ValueError(expr)
            pos += 1
            return v
        if pos < len(toks) and _re.fullmatch(r"\d[\d,]*", toks[pos]):
            pos += 1
            return int(toks[pos - 1].replace(",", ""))
        raise ValueError(expr)

    def mul():
        nonlocal pos
        v = atom()
        while pos < len(toks) and toks[pos] in "×x*":
            pos += 1
            v *= atom()
        return v

    def add():
        nonlocal pos
        v = mul()
        while pos < len(toks) and toks[pos] == "+":
            pos += 1
            v += mul()
        return v

    v = add()
    if pos != len(toks):
        raise ValueError(expr)
    return v, any(t in "×x*+" for t in toks)


def _check(result, k, r, c):
    if not isinstance(result, list) or len(result) != 2 or not isinstance(result[1], str):
        return False
    model, expr = result
    v, is_expression = _eval(expr)
    return model == _model(k, r, c) and is_expression and v == k * r * c


def _expression(model):
    """The total area of the model: its joined side, k equal lengths, as k × r, times its other side."""
    side, c = model
    if not side or len(set(side)) != 1:
        raise ValueError("not a side of equal lengths joined")
    _whole(len(side), side[0], c)
    return f"({len(side)} × {side[0]}) × {c}"


RULES = {
    "groups_area_expression": {
        "result": {
            "words": "[the area model: one rectangle whose side is the k sides of length r joined end to end and "
                     "whose other side is c; an expression, not just a number, whose value is the total area k × r "
                     "× c]",
            "check": _check,
        },
        "join": {
            "words": "the area model of k rectangles r by c joined along their sides of length c: one rectangle "
                     "whose side is the k sides of length r end to end and whose other side is c",
            "run": _model,
        },
        "expression": {
            "words": "the area model: an expression for its area, the joined side written as the number of lengths "
                     "times the length, in brackets, times the other side",
            "run": _expression,
            "same": lambda v: _re.sub(r"\s+", "", str(v)),
        },
    },
}
