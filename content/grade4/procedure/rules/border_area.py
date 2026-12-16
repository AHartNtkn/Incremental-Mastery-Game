"""Grade 4: border_area's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An amount in a known unit is a number (a whole number, "n/d" or
"w n/d"); the givens write lengths with their units ("4 ft 10 in", "2 1/2 in"). A step that sets up what to work out
next writes it as an expression ("(76 × 50) − (71 × 45)"); a rectangle is [length, width], and the strips a border is
cut into are a list of rectangles. Two expressions are the same when they differ only in the order of what is added
or multiplied, in units, or in how an equal number is written.
"""
import re
from fractions import Fraction as _F

_LENGTH = {"mi": 63360, "yd": 36, "ft": 12, "in": 1, "km": 100000, "m": 100, "cm": 1, "mm": _F(1, 10)}
_KIND = {"mi": "customary", "yd": "customary", "ft": "customary", "in": "customary",
         "km": "metric", "m": "metric", "cm": "metric", "mm": "metric"}


def _num(q):
    """An exact number as a whole number where it is one, else as "n/d" or "w n/d"."""
    q = _F(q)
    if q.denominator == 1:
        return int(q)
    w, r = divmod(q.numerator, q.denominator)
    return f"{w} {r}/{q.denominator}" if w else f"{r}/{q.denominator}"


def _q(v):
    """A number, or an amount written with its unit ("2 1/2 in", "4,050"), as an exact number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, _F)):
        return _F(v)
    if isinstance(v, str):
        parts = re.sub(r"(?<=\d),(?=\d{3})", "", v).split()
        parts = [p for p in parts if not re.fullmatch(r"[A-Za-z]+²?", p)]
        if len(parts) == 1:
            return _F(parts[0])
        if len(parts) == 2 and "/" in parts[1] and "/" not in parts[0]:
            return _F(parts[0]) + _F(parts[1])
    raise ValueError(v)


def _bare(v):
    """A number or an expression without its units, as written otherwise."""
    if isinstance(v, (int, _F)) and not isinstance(v, bool):
        return str(_num(v))
    if isinstance(v, str):
        return " ".join(p for p in re.sub(r"(?<=\d),(?=\d{3})", "", v).split() if not re.fullmatch(r"[A-Za-z]+²?", p))
    raise ValueError(v)


def _term(v):
    """An area, or a rectangle [length, width] as the product of its sides."""
    if isinstance(v, list):
        if len(v) != 2:
            raise ValueError(v)
        return f"({_bare(v[0])} × {_bare(v[1])})"
    return _bare(v)


# --- expressions, compared up to the order of what is added or multiplied

_TOKEN = re.compile(r"\s*(\d+\s+\d+/\d+|\d+/\d+|\d+(?:\.\d+)?|[+\-−×÷()])")


def _tokens(s):
    s = _bare(s) if not isinstance(s, str) else re.sub(r"(?<=\d),(?=\d{3})", "", s)
    s = re.sub(r"[A-Za-z]+²?", " ", s)
    out, i = [], 0
    s = s.strip()
    while i < len(s):
        m = _TOKEN.match(s, i)
        if not m:
            raise ValueError(s)
        out.append(m.group(1).replace("-", "−"))
        i = m.end()
        while i < len(s) and s[i] == " ":
            i += 1
    return out


def _tree(s):
    """An expression as a canonical nested list: sums and products flattened and their operands sorted."""
    toks = _tokens(s)
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def take():
        pos[0] += 1
        return toks[pos[0] - 1]

    def flat(op, a, b):
        kids = []
        for x in (a, b):
            kids += x[1] if x[0] == op else [x]
        return [op, sorted(kids, key=repr)]

    def expr():
        v = term()
        while peek() in ("+", "−"):
            op = take()
            r = term()
            v = flat("+", v, r) if op == "+" else ["−", [v, r]]
        return v

    def term():
        v = factor()
        while peek() in ("×", "÷"):
            op = take()
            r = factor()
            v = flat("×", v, r) if op == "×" else ["÷", [v, r]]
        return v

    def factor():
        t = take()
        if t == "(":
            v = expr()
            if take() != ")":
                raise ValueError(s)
            return v
        return ["n", str(_q(t))]

    v = expr()
    if pos[0] != len(toks):
        raise ValueError(s)
    return v


def _same_rects(rects):
    return sorted((sorted((_tree(_bare(x)) for x in r), key=repr) for r in rects), key=repr)


# --- the border's area, from the givens

def _parts(amount):
    """'1 ft 9 in' as [(1, 'ft'), (9, 'in')]; '2 1/2 in' as [(5/2, 'in')]."""
    out, nums = [], []
    for w in str(amount).replace(",", "").split():
        if w in _LENGTH:
            if not nums:
                raise ValueError(amount)
            out.append((sum(_F(n) for n in nums), w))
            nums = []
        else:
            nums.append(w)
    if nums or not out:
        raise ValueError(amount)
    return out


def _length(amount):
    return sum(n * _LENGTH[u] for n, u in _parts(amount))


def _units(*amounts):
    return {u for a in amounts for _, u in _parts(a)}


def _border_left(l, w, width, cuts):
    """The area left showing, in the smallest unit of its kind squared."""
    L, W, b = _length(l), _length(w), _length(width)
    area = (L + 2 * b) * (W + 2 * b) - L * W
    for c in cuts:
        if c:
            area -= _length(c[0]) * _length(c[1])
    return area


def _result_check(result, l, w, width, cuts):
    """The area left showing, in any of the units the givens use, squared; written with its unit if it has one."""
    amounts = [l, w, width] + [x for c in cuts for x in c]
    units = _units(*amounts)
    if len({_KIND[u] for u in units}) != 1:
        raise ValueError(amounts)
    area = _border_left(l, w, width, cuts)
    if isinstance(result, str) and re.search(r"[A-Za-z]", result):
        unit = re.search(r"([A-Za-z]+)²", result)
        return bool(unit) and unit.group(1) in units and _q(result) == area / _F(_LENGTH[unit.group(1)]) ** 2
    return any(_q(result) == area / _F(_LENGTH[u]) ** 2 for u in units)


def _strips(width, other, side=None, outer=None):
    w = _bare(width)
    long = _bare(outer) if outer is not None else f"{w} + {_bare(side)} + {w}"
    return [[w, long], [w, long], [w, _bare(other)], [w, _bare(other)]]


def _strips_area(strips, outer=None):
    groups = []
    for r in strips:
        if len(r) != 2:
            raise ValueError(r)
        r = [_bare(outer) if outer is not None and re.search(r"[+−]", _bare(x)) else _bare(x) for x in r]
        key = _same_rects([r])
        for g in groups:
            if g[0] == key:
                g[2] += 1
                break
        else:
            groups.append([key, r, 1])
    return " + ".join(f"{n} × ({r[0]} × {r[1]})" if n > 1 else f"({r[0]} × {r[1]})" for _, r, n in groups)


def _left(border, cuts):
    """The border less the rectangles laid on it, each an area or [length, width] in the border's unit."""
    covered = sum((_q(c[0]) * _q(c[1]) if isinstance(c, list) else _q(c)) for c in cuts)
    return _num(_q(border) - covered)


def _in_larger(q, unit, to):
    """q of the smaller unit as "q/n", n how many of the smaller unit make one of the larger."""
    if _KIND[unit] != _KIND[to] or _F(_LENGTH[to]) / _LENGTH[unit] <= 1:
        raise ValueError((unit, to))
    n = _F(_LENGTH[to]) / _LENGTH[unit]
    if n.denominator != 1 or isinstance(q, bool) or not isinstance(q, int):
        raise ValueError((q, unit, to))
    return f"{q}/{int(n)}"


_expr = {"same": lambda v: _tree(v)}

RULES = {
    "border_area": {
        "result": {
            "words": "the area of the border left showing: the rectangle with the border all around it (each side "
                     "longer by twice the border's width), less the rectangle, less each rectangle laid on the "
                     "border; in any of the units the givens use, squared",
            "check": _result_check,
        },
        "outer_side": {
            "words": "a side of the rectangle with its border: the border's width, the side, and the border's width "
                     "again, to be added",
            "run": lambda side, width: f"{_bare(width)} + {_bare(side)} + {_bare(width)}",
            **_expr,
        },
        "both_ends": {
            "words": "what the border adds to each side of the rectangle: its width at both ends, to be added",
            "run": lambda width: f"{_bare(width)} + {_bare(width)}",
            **_expr,
        },
        "take_away": {
            "words": "the area left when one area is taken from another: the larger area minus the one taken "
                     "away, each written as an area or as a rectangle's length times its width",
            "run": lambda whole, part: f"{_term(whole)} − {_term(part)}",
            **_expr,
        },
        "cover": {
            "words": "the area the rectangle and the rectangles laid on its border cover together: the sum of their "
                     "areas, each written as an area or as a rectangle's length times its width",
            "run": lambda inner, cuts: " + ".join(_term(x) for x in [inner] + list(cuts)),
            **_expr,
        },
        "area_of": {
            "words": "a rectangle's area to be found: its length times its width",
            "run": lambda l, w: f"{_bare(l)} × {_bare(w)}",
            **_expr,
        },
        "strips": {
            "words": "the border cut into four rectangles, each as wide as the border: two as long as the outside "
                     "of the bordered rectangle along one side (that side plus the border's width at each end, or "
                     "that length where it is already found), and two as long as the other side",
            "run": _strips,
            "same": _same_rects,
        },
        "strips_area": {
            "words": "the border's area from the rectangles it is cut into: the sum of their areas, each a length "
                     "times a width, equal rectangles counted together (a side still written as a sum replaced by "
                     "its value where that is found)",
            "run": _strips_area,
            **_expr,
        },
        "in_larger": {
            "words": "a count of a smaller unit written as a fraction of a larger unit of the same kind: the count "
                     "over how many of the smaller unit make one of the larger",
            "run": _in_larger,
        },
        "left": {
            "words": "the border's area left showing: the border's area less the area of each rectangle laid on it "
                     "(all of it, where none is)",
            "run": _left,
        },
    },
}
