"""Grade 4: frac_compare_distance's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: a fraction "7/12",
a mixed number "4 4/10"; a distance may also be written as a count of a unit fraction ("1 1/2 fifths"). How x
compares with y is written "<", "=" or ">", read from x to y. A benchmark is a whole number, or a whole number and a
half.
"""
import re
from fractions import Fraction as _F

_UNITS = {"half": 2, "halves": 2, "third": 3, "thirds": 3, "fourth": 4, "fourths": 4, "quarter": 4, "quarters": 4,
          "fifth": 5, "fifths": 5, "sixth": 6, "sixths": 6, "seventh": 7, "sevenths": 7, "eighth": 8, "eighths": 8,
          "ninth": 9, "ninths": 9, "tenth": 10, "tenths": 10, "twelfth": 12, "twelfths": 12,
          "hundredth": 100, "hundredths": 100}
_NUM = re.compile(r"^(\d+)\s+(\d+)/(\d+)$|^(\d+)/(\d+)$|^(\d+)$")


def _q(v):
    """The exact value of a whole number, fraction "n/d", mixed number "w n/d", a sum "w + n/d" or a list of parts
    (added), or a count of a fraction unit ("1 1/2 fifths")."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, _F):
        return v
    if isinstance(v, int):
        return _F(v)
    if isinstance(v, list):
        if not v:
            raise ValueError(v)
        return sum((_q(p) for p in v), _F(0))
    s = str(v).strip()
    if "+" in s:
        return sum((_q(p) for p in s.split("+")), _F(0))
    words = s.split()
    if len(words) > 1 and words[-1] in _UNITS:
        return _q(" ".join(words[:-1])) / _UNITS[words[-1]]
    m = _NUM.match(s)
    if not m:
        raise ValueError(v)
    if m.group(1):
        return int(m.group(1)) + _F(int(m.group(2)), int(m.group(3)))
    if m.group(4):
        return _F(int(m.group(4)), int(m.group(5)))
    return _F(int(m.group(6)))


def _is_bench(v):
    """A benchmark: a whole number, or a whole number and a half."""
    q = _q(v)
    return q >= 0 and (2 * q).denominator == 1


def _sign(a, b):
    qa, qb = _q(a), _q(b)
    return "<" if qa < qb else ">" if qa > qb else "="


def _flip(c):
    if c not in ("<", "=", ">"):
        raise ValueError(c)
    return {"<": ">", ">": "<", "=": "="}[c]


def _from_gaps(x_gap, y_gap, gaps):
    """Two numbers below the same benchmark: they compare as their gaps below it, reversed."""
    if _sign(x_gap, y_gap) != gaps:
        raise ValueError("the comparison isn't of the two gaps")
    return _flip(gaps)


def _past_ok(result, x):
    return (isinstance(result, list) and len(result) == 2 and _is_bench(result[0]) and _q(result[1]) >= 0
            and _q(result[0]) + _q(result[1]) == _q(x))


def _farther(x_past, y_past):
    if _q(x_past[0]) != _q(y_past[0]):
        raise ValueError("not past the same benchmark")
    return _sign(x_past[1], y_past[1])


def _nearer(x_below=None, y_below=None, x_above=None, y_above=None):
    if x_below is not None and y_below is not None:
        return _sign(y_below, x_below)
    if x_above is not None and y_above is not None:
        return _sign(x_above, y_above)
    raise ValueError((x_below, y_below, x_above, y_above))


def _conclude(x_vs, y_vs, nearer):
    """How x compares with y, from each one's side of the same benchmark ("<", "=" or ">", read against it) and how
    x's distance from the benchmark compares with y's: on different sides, the one above is greater; both below,
    the nearer is greater; both above, the nearer is less."""
    order = {"<": 0, "=": 1, ">": 2}
    if x_vs not in order or y_vs not in order or nearer not in order:
        raise ValueError((x_vs, y_vs, nearer))
    if x_vs != y_vs:
        return "<" if order[x_vs] < order[y_vs] else ">"
    if x_vs == "=" or nearer == "=":
        return "="
    return _flip(nearer) if x_vs == "<" else nearer


RULES = {
    "frac_compare_distance": {
        "result": {
            "words": "how x compares with y: \"<\" when x is less, \">\" when x is greater, \"=\" when they "
                     "are the same number",
            "run": lambda x, y: _sign(x, y),
        },
        "vs": {
            "words": "a number compared with the benchmark b it is measured from (b written as a number or as a "
                     "fraction equal to it): \"<\" below it, \"=\" at it, \">\" above it",
            "run": lambda x, b: _sign(x, b),
        },
        "past": {
            "words": "a benchmark at or below the number and how far the number is past it: [benchmark, distance]",
            "check": _past_ok,
        },
        "farther": {
            "words": "from how far each of two numbers is past the same benchmark, how the first compares with the "
                     "second: the one farther past it is greater",
            "run": _farther,
        },
        "from_gaps": {
            "words": "two numbers below the same benchmark, given how far each falls short of it and how those gaps "
                     "compare: the one with the larger gap is the smaller, so the numbers compare as the gaps "
                     "reversed",
            "run": _from_gaps,
        },
        "nearer": {
            "words": "from how far each of two numbers is below the same benchmark, how the first compares with "
                     "the second: the one less far below it is greater (or, from how far each is above it, the one "
                     "farther above)",
            "run": _nearer,
        },
        "conclude": {
            "words": "from each number's side of the same benchmark and how their distances from it compare: on "
                     "different sides, the one above the benchmark is greater; both below, the nearer one is "
                     "greater; both above, the nearer one is less",
            "run": _conclude,
        },
        "compare": {
            "words": "how the first gap compares with the second: \"<\", \"=\" or \">\"",
            "run": lambda x, y: _sign(x, y),
        },
    },
}
