"""Grade 4: benchmark_nearest's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "n/d". Where x lies between 0 and 1 is written as
a statement: "0 < 7/8 < 1"; how x compares with 1/2 is written as every comparison with a benchmark the step knows
is, "<", "=" or ">", read x against 1/2. The benchmark it is nearest is one of "0", "1/2",
"1". Two statements are the same when one reads the other backwards ("1/2 < 7/8" is "7/8 > 1/2").
"""
import re
from fractions import Fraction as _F

_BENCH = ["0", "1/2", "1"]


def _q(v):
    if isinstance(v, bool):
        raise ValueError(v)
    return _F(str(v).strip())


def _between(x):
    q = _q(x)
    if not 0 <= q <= 1:
        raise ValueError(x)
    if q == 0:
        return f"{x} = 0"
    if q == 1:
        return f"{x} = 1"
    return f"0 < {x} < 1"


def _vs_half(x):
    q = _q(x)
    return f"{x} {'<' if q < _F(1, 2) else '>' if q > _F(1, 2) else '='} 1/2"


def _statement(s):
    """A chain like "a < b < c" as its terms and signs, read so that no sign is ">"."""
    parts = re.split(r"\s*([<>=])\s*", str(s).strip())
    terms, signs = parts[0::2], parts[1::2]
    if not signs or any(not t for t in terms):
        raise ValueError(s)
    if ">" in signs:
        if "<" in signs:
            raise ValueError(s)
        terms, signs = terms[::-1], ["<" if g == ">" else g for g in signs[::-1]]
    if signs == ["="] and terms[0] > terms[1]:
        terms = terms[::-1]
    return [terms, signs]


def _nearest_set(x, to_half=None, to_one=None):
    q = _q(x)
    if to_half is not None and _q(to_half) != abs(q - _F(1, 2)) or to_one is not None and _q(to_one) != 1 - q:
        raise ValueError("a distance that isn't x's")
    d = {"0": q, "1/2": abs(q - _F(1, 2)), "1": 1 - q}
    m = min(d.values())
    return {b for b in _BENCH if d[b] == m}


def _bench(v):
    return str(_num(_q(v)))


def _num(q):
    return q.numerator if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _result_check(result, x):
    if not isinstance(result, list) or len(result) != 3:
        return False
    return (_statement(result[0]) == _statement(_between(x)) and result[1] == _vs_half(x).split()[1]
            and _bench(result[2]) in _nearest_set(x))


RULES = {
    "benchmark_nearest": {
        "result": {
            "words": "where the fraction lies between 0 and 1, whether it is less than, equal to or greater than "
                     "1/2 (\"<\", \"=\" or \">\"), and which of 0, 1/2 and 1 it is nearest (any of them equally near)",
            "check": _result_check,
        },
        "between": {
            "words": "the fraction placed between 0 and 1: greater than 0 and less than 1 (or equal to one of them)",
            "run": _between,
            "same": _statement,
        },
        "nearest": {
            "words": "the benchmark the fraction is nearest: its distance from 0 is the fraction itself, from 1/2 "
                     "the distance found, from 1 what it lacks of 1 (or the distance found); the one with the least "
                     "distance (any of them "
                     "where two are equally near)",
            "check": lambda result, x, to_half, to_one=None: _bench(result) in _nearest_set(x, to_half, to_one),
        },
    },
}
