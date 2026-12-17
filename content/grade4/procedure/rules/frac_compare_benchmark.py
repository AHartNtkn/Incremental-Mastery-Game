"""Grade 4: frac_compare_benchmark's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions.
Values are written the way the problems' givens are: a fraction "7/12", a mixed number "4 4/10". How x compares with
y is written "<", "=" or ">", read from x to y. A number placed against a benchmark (a whole number, or a whole
number and a half) is written as a sign "<", "=" or ">" where the benchmark is known from what the step works on,
and as a statement "7/12 > 1/2" (read the same backwards) where the step itself picks the benchmark.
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


def _text(q):
    """An exact value written as a whole number, a fraction less than 1, or a mixed number."""
    w, r = divmod(q.numerator, q.denominator)
    if r == 0:
        return str(w)
    return f"{r}/{q.denominator}" if w == 0 else f"{w} {r}/{q.denominator}"


def _whole(v):
    q = _q(v)
    return q.numerator // q.denominator


def _part(v):
    return _q(v) - _whole(v)


def _is_bench(v):
    """A benchmark: a whole number, or a whole number and a half."""
    q = _q(v)
    return q >= 0 and (2 * q).denominator == 1


def _stmt(s):
    """A statement "a < b", "a = b" or "a > b" as (a, sign, b), as written."""
    parts = re.split(r"\s*([<>=])\s*", str(s).strip())
    if len(parts) != 3 or not parts[0] or not parts[2]:
        raise ValueError(s)
    return parts[0], parts[1], parts[2]


def _holds(a, sign, b):
    qa, qb = _q(a), _q(b)
    return {"<": qa < qb, "=": qa == qb, ">": qa > qb}[sign]


def _sign(a, b):
    qa, qb = _q(a), _q(b)
    return "<" if qa < qb else ">" if qa > qb else "="


def _same_stmt(s):
    """A statement by the values it compares, read so that its sign is never ">"."""
    a, g, b = _stmt(s)
    qa, qb = _q(a), _q(b)
    if g == ">" or (g == "=" and qa > qb):
        qa, qb, g = qb, qa, "<" if g == ">" else "="
    return [str(qa), g, str(qb)]


_INF = None


def _range_of(s):
    """Where a number lies, from a statement comparing it with something: (number, lo, lo_closed, hi, hi_closed)."""
    a, g, b = _stmt(s)
    qb = _q(b)
    if g == "<":
        return a, _INF, False, qb, False
    if g == ">":
        return a, qb, False, _INF, False
    return a, qb, True, qb, True


def _above(r1, r2):
    """True where everything in range r1 is greater than everything in range r2, False where everything in r1 is
    less; None otherwise."""
    _, lo1, lc1, hi1, hc1 = r1
    _, lo2, lc2, hi2, hc2 = r2
    if hi2 is not None and lo1 is not None and (lo1 > hi2 or (lo1 == hi2 and not (lc1 and hc2))):
        return True
    if hi1 is not None and lo2 is not None and (lo2 > hi1 or (lo2 == hi1 and not (lc2 and hc1))):
        return False
    return None


def _result(result, x, y):
    """How x compares with y: "<", "=" or ">"; or a true statement comparing x and y, in either order."""
    if result in ("<", "=", ">"):
        return result == _sign(x, y)
    a, g, b = _stmt(result)
    return sorted([_q(a), _q(b)]) == sorted([_q(x), _q(y)]) and _holds(a, g, b)


def _side(vs, b):
    """A number's place against a benchmark: from a statement "t < b", or from a sign with the benchmark."""
    if vs in ("<", "=", ">"):
        if b is None:
            raise ValueError(vs)
        return _range_of(f"? {vs} {b}")
    return _range_of(vs)


def _compare(x_vs, y_vs, b=None, x_b=None, y_b=None, wholes=None):
    """From each of two numbers placed against a benchmark (a statement, or a sign with its benchmark), how the
    first compares with the second."""
    if wholes is not None and len(set(wholes)) != 1:
        raise ValueError(wholes)
    rx, ry = _side(x_vs, x_b if x_b is not None else b), _side(y_vs, y_b if y_b is not None else b)
    if rx[1] is not None and rx[1] == rx[3] and ry[1] is not None and ry[1] == ry[3] and rx[1] == ry[1]:
        return "="
    up = _above(rx, ry)
    if up is None:
        raise ValueError((x_vs, y_vs))
    return ">" if up else "<"


def _by_parts(parts=None, x=None, y=None, wholes=None, x_part=None, y_part=None):
    """How x compares with y by their parts: by the whole parts where they differ; where they are equal, as the
    fraction parts compare (given as parts, or found from the parts as written or renamed in like units)."""
    if x is not None and y is not None:
        if _whole(x) != _whole(y):
            return _sign(_whole(x), _whole(y))
        px = _q(x_part) if x_part is not None else _part(x)
        py = _q(y_part) if y_part is not None else _part(y)
        if px != _part(x) or py != _part(y):
            raise ValueError((x_part, y_part))
        g = _sign(px, py)
        if parts is not None and parts != g:
            raise ValueError(parts)
        return g
    if parts not in ("<", "=", ">") or wholes is None or len(set(wholes)) != 1:
        raise ValueError((parts, wholes))
    return parts


def _lift(part_vs, x=None, benchmark=None, b=None):
    """From the fraction part of a mixed number compared with a benchmark below 1 (a statement, or a sign with the
    benchmark b and the number x), the mixed number compared with its whole part plus that benchmark."""
    if part_vs in ("<", "=", ">"):
        if x is None or b is None:
            raise ValueError(part_vs)
        t, g = _text(_part(x)), part_vs
    else:
        t, g, b = _stmt(part_vs)
    if not _q(b) < 1 or not 0 <= _q(t) < 1:
        raise ValueError(part_vs)
    if x is not None:
        if _part(x) != _q(t):
            raise ValueError((x, part_vs))
        w = _whole(x)
    elif benchmark is not None:
        if _part(benchmark) != _q(b):
            raise ValueError((benchmark, part_vs))
        w = _whole(benchmark)
    else:
        raise ValueError(part_vs)
    return f"{x if x is not None else _text(w + _q(t))} {g} {_text(w + _q(b))}"


def _bench_between(result, x, y):
    lo, hi = sorted([_q(x), _q(y)])
    return lo != hi and _is_bench(result) and lo <= _q(result) <= hi


def _vs_ok(result, x):
    t, g, b = _stmt(result)
    return _q(t) == _q(x) and _is_bench(b) and _holds(t, g, b)


def _past_ok(result, x):
    return (isinstance(result, list) and len(result) == 2 and _is_bench(result[0]) and _q(result[1]) >= 0
            and _q(result[0]) + _q(result[1]) == _q(x))


RULES = {
    "frac_compare_benchmark": {
        "result": {
            "words": "how x compares with y: \"<\" when x is less, \">\" when x is greater, \"=\" when they "
                     "are the same number (a true statement comparing the two says the same)",
            "check": _result,
        },
        "compare": {
            "words": "from each of two numbers placed against a benchmark (less than, equal to or greater than "
                     "it; one benchmark for both, or one for each), how the first compares with the second: the one "
                     "on the greater side of the benchmarks is greater, and two numbers equal to the same benchmark are equal; where the "
                     "statements are about the fraction parts of two numbers with the same whole part, the numbers "
                     "compare the same way",
            "run": _compare,
        },
        "vs": {
            "words": "the number compared with a benchmark (a whole number, or a whole number and a half): less than, "
                     "equal to or greater than it",
            "check": _vs_ok,
        },
        "past": {
            "words": "a benchmark at or below the number (a whole number, or a whole number and a half) and how far "
                     "the number is past it: [benchmark, distance]",
            "check": _past_ok,
        },
        "farther": {
            "words": "from how far each of two numbers is past a benchmark, how the first compares with the "
                     "second: past the same benchmark, the one farther past it is greater (each number is its "
                     "benchmark plus its distance)",
            "run": lambda x_past, y_past: _sign(_q(x_past[0]) + _q(x_past[1]), _q(y_past[0]) + _q(y_past[1])),
        },
        "benchmark": {
            "words": "a benchmark that lies between the two numbers: a whole number, or a whole number and a half",
            "check": _bench_between,
        },
        "lift": {
            "words": "from the fraction part of a number compared with a benchmark less than 1, the number "
                     "compared with its whole part plus that benchmark: the same way",
            "run": _lift,
            "same": _same_stmt,
        },
        "by_parts": {
            "words": "how x compares with y by their parts: as the whole parts compare where they differ; where "
                     "they are equal, as the fraction parts compare (as already compared, or as written or renamed "
                     "in like units)",
            "run": _by_parts,
        },
    },
}


# ---- what the skill takes (its definition's takes), for picking among the methods of its question (procedure/rules.py)
from fractions import Fraction as _TF


def _tk_parts(v):
    """(whole, numerator, denominator) of a whole number, "a/b" or "w a/b"; numerator and denominator None for a
    whole number."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v, None, None
    p = str(v).strip().split()
    w = int(p[0]) if len(p) == 2 else 0
    f = p[-1]
    if "/" not in f:
        return int(f), None, None
    n, d = f.split("/")
    return w, int(n), int(d)


def _tk_val(v):
    w, n, d = _tk_parts(v)
    return _TF(w) + (_TF(n, d) if d else 0)


def _tk_is_fraction(v):
    w, n, d = _tk_parts(v)
    return d is not None and len(str(v).split()) == 1


def _tk_single_digit_times_power_of_ten(n):
    t = str(n)
    return t[0] != "0" and set(t[1:]) <= {"0"}


def _tk_opposite(x, y):
    """On opposite sides of a benchmark: 0, 1/2, 1 or a whole number lies strictly between them."""
    lo, hi = sorted((_tk_val(x), _tk_val(y)))
    import math
    marks = {_TF(1, 2)} | set(range(math.floor(lo), math.ceil(hi) + 1))
    return any(lo < m < hi for m in marks)

RULES["frac_compare_benchmark"]["result"]["takes"] = _tk_opposite
