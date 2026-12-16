"""Grade 4: symmetry_tells's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A figure is written the way the problems' givens write it: its
labelled points {"A": [x, y], ...} and its lines of symmetry [[x, y], [x, y]]. A side is named by its two labels,
"BA"; an angle by its corner's label, "∠A". What the symmetry shows is written as a statement of equal angles,
"∠A = ∠C" or "∠D = ∠E = ∠F" (a list of such statements where it shows more than one group). A drawing's points are
measured, so a point lands on a labelled point when it falls within a small fraction of the figure's size of it.
"""
import math


def _reflect(p, line):
    (x1, y1), (x2, y2) = line
    dx, dy = x2 - x1, y2 - y1
    t = ((p[0] - x1) * dx + (p[1] - y1) * dy) / (dx * dx + dy * dy)
    fx, fy = x1 + t * dx, y1 + t * dy
    return (2 * fx - p[0], 2 * fy - p[1])


def _lands(figure, label, line):
    """The labelled point that the point `label` lands on when the figure is folded on the line, or None."""
    pts = figure["points"]
    xs = [c for p in pts.values() for c in p]
    size = max(xs) - min(xs) or 1
    q = _reflect(pts[label], line)
    near = min(pts, key=lambda k: math.dist(pts[k], q))
    return near if math.dist(pts[near], q) <= 0.05 * size else None


def _swaps(figure, x, y):
    """Some line of symmetry of the figure carries the point x onto the point y."""
    return any(_lands(figure, x, line) == y for line in figure["lines"])


def _angle(a):
    s = str(a).strip()
    if not s.startswith("∠") or len(s) < 2:
        raise ValueError(a)
    return s[1:]


def _classes(pairs, names):
    """Groups of the names joined by the pairs (each pair says two are equal), groups of one left out."""
    group = {n: {n} for n in names}
    for a, b in pairs:
        if group[a] is not group[b]:
            merged = group[a] | group[b]
            for n in merged:
                group[n] = merged
    out = []
    for n in names:
        g = group[n]
        if len(g) > 1 and g not in out:
            out.append(g)
    return out


def _write(groups, order):
    lines = [" = ".join(f"∠{n}" for n in order if n in g) for g in groups]
    return lines[0] if len(lines) == 1 else lines


def _statements(v):
    return [v] if isinstance(v, str) else list(v)


def _parse(v):
    """The groups of equal angles a statement (or list of statements) says."""
    return [[_angle(a) for a in s.split("=")] for s in _statements(v)]


def _same(v):
    """Statements saying the same angles are equal are the same, whatever their order."""
    names = sorted({n for g in _parse(v) for n in g})
    pairs = [(g[0], n) for g in _parse(v) for n in g[1:]]
    return sorted(sorted(g) for g in _classes(pairs, names))


def _result(figure, about):
    names = [_angle(a) for a in about]
    pairs = [(a, b) for a in names for b in names if a != b and _swaps(figure, a, b)]
    return _write(_classes(pairs, names), names)


def _fold(result, figure):
    """[side, side]: folding on a line of symmetry carries the first side onto the second."""
    if not (isinstance(result, list) and len(result) == 2):
        return False
    s, t = (str(x) for x in result)
    if len(s) != 2 or len(t) != 2:
        return False
    for line in figure["lines"]:
        image = {_lands(figure, p, line) for p in s}
        if image == set(t):
            return True
    return False


def _from_sides(sides, about):
    """Two sides that fold onto each other share the corner on the fold; their other ends trade places, and so do
    the angles at those ends."""
    s, t = (str(x) for x in sides)
    common = set(s) & set(t)
    if len(common) != 1:
        raise ValueError(sides)
    a, b = (set(s) - common).pop(), (set(t) - common).pop()
    names = [_angle(x) for x in about]
    if a not in names or b not in names:
        raise ValueError("the angles aren't among those asked about")
    return _write([{a, b}], names)


def _pair(result, figure, about):
    g = _parse(result)
    names = [_angle(x) for x in about]
    return (len(g) == 1 and len(g[0]) == 2 and all(n in names for n in g[0])
            and _swaps(figure, g[0][0], g[0][1]))


def _chain(equalities):
    pairs = [(g[0], n) for g in _parse(equalities) for n in g[1:]]
    names = []
    for g in _parse(equalities):
        names += [n for n in g if n not in names]
    return _write(_classes(pairs, sorted(names)), sorted(names))


RULES = {
    "symmetry_tells": {
        "result": {
            "words": "which of the named angles the lines of symmetry show to be equal: two angles are equal where "
                     "folding on a line of symmetry lays one exactly on the other; the equal angles written as one "
                     "statement, \"∠A = ∠C\", per group",
            "run": _result,
            "same": _same,
        },
        "fold": {
            "words": "folding the figure on a line of symmetry: a side and the side it lands on, [side, side]",
            "check": _fold,
        },
        "angles": {
            "words": "from two sides that a fold lays on each other (they meet at a corner on the fold): their other "
                     "ends trade places, so the angles at those ends lie on each other and are equal: \"∠X = ∠Y\"",
            "run": _from_sides,
            "same": _same,
        },
        "pair": {
            "words": "two of the named angles that folding on one line of symmetry lays on each other, so they are "
                     "equal: \"∠X = ∠Y\"",
            "check": _pair,
        },
        "chain": {
            "words": "statements of equal angles joined: angles equal to the same angle are equal to each other, so "
                     "every group of angles linked by the statements is written as one statement",
            "run": _chain,
            "same": _same,
        },
    },
}
