"""Grade 4: symmetry_lines's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: a point is
[x, y], a line is written by two of its points, [[x, y], [x, y]] (any two will do). A figure is {"polygon": its
corners in order}. A list of lines means the same lines whatever their order.
"""
from fractions import Fraction as _F


def _q(c):
    if isinstance(c, bool):
        raise ValueError(c)
    return _F(str(c)) if isinstance(c, float) else _F(c)


def _pt(p):
    if not (isinstance(p, list) and len(p) == 2):
        raise ValueError(p)
    return (_q(p[0]), _q(p[1]))


def _line(l):
    """A line through two distinct points as (a, b, c) with a x + b y = c, scaled to one form."""
    (x1, y1), (x2, y2) = _pt(l[0]), _pt(l[1])
    a, b = y2 - y1, x1 - x2
    if a == 0 and b == 0:
        raise ValueError("a line needs two different points")
    c = a * x1 + b * y1
    k = a if a != 0 else b
    return (a / k, b / k, c / k)


def _reflect(p, line):
    a, b, c = line
    t = (a * p[0] + b * p[1] - c) / (a * a + b * b)
    return (p[0] - 2 * a * t, p[1] - 2 * b * t)


def _corners(figure):
    return [_pt(p) for p in figure["polygon"]]


def _is_symmetry(line, corners):
    """Folding on the line carries the figure onto itself: every corner lands on a corner, and corners that are
    next to each other land on corners next to each other."""
    n = len(corners)
    image = [_reflect(p, line) for p in corners]
    if set(image) != set(corners):
        return False
    idx = {p: i for i, p in enumerate(corners)}
    return all((idx[image[(i + 1) % n]] - idx[image[i]]) % n in (1, n - 1) for i in range(n))


def _all_lines(figure):
    """Every line of symmetry: each passes through the centre of the corners and through a corner or the midpoint of
    a side, so those are the lines to try."""
    cs = _corners(figure)
    n = len(cs)
    centre = (sum(p[0] for p in cs) / n, sum(p[1] for p in cs) / n)
    tries = cs + [((cs[i][0] + cs[(i + 1) % n][0]) / 2, (cs[i][1] + cs[(i + 1) % n][1]) / 2) for i in range(n)]
    out, seen = [], set()
    for p in tries:
        if p == centre:
            continue
        line = _line([list(centre), list(p)])
        if line not in seen and _is_symmetry(line, cs):
            seen.add(line)
            out.append([[_num(centre[0]), _num(centre[1])], [_num(p[0]), _num(p[1])]])
    return out


def _num(q):
    return int(q) if q.denominator == 1 else float(q)


def _same_lines(v):
    return sorted(str(_line(l)) for l in v)


RULES = {
    "symmetry_lines": {
        "result": {
            "words": "every line of symmetry of the figure, each once (none, an empty list, where it has none): every "
                     "line folding on which carries the figure onto itself",
            "run": _all_lines,
            "same": _same_lines,
        },
        "test": {
            "words": "a line of symmetry of the figure: a line such that folding the figure on it carries every corner "
                     "onto a corner and every side onto a side",
            "check": lambda result, figure: _is_symmetry(_line(result), _corners(figure)),
        },
        "all": {
            "words": "the lines found to be lines of symmetry, gathered into one list, each line once",
            "run": lambda lines: [l for i, l in enumerate(lines) if _line(l) not in {_line(m) for m in lines[:i]}],
            "same": _same_lines,
        },
    },
}
