"""Grade 4: frac_as_whole_times_by_ordered_factor_pairs's step rules (P step 3, "Each step's rule"; format and checker
in procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "6/7"; a whole number times a fraction "3 × 2/7",
as the problems write it; an ordered pair of whole numbers [a, b].
"""
import re


def _frac(x):
    m = re.fullmatch(r"\s*(\d+)/(\d+)\s*", str(x))
    if not m or int(m.group(2)) == 0:
        raise ValueError(x)
    return int(m.group(1)), int(m.group(2))


def _ways(x):
    n, d = _frac(x)
    return [f"{k} × {n // k}/{d}" for k in range(2, n // 2 + 1) if n % k == 0 and n // k >= 2]


def _write(x, pair):
    n, d = _frac(x)
    k, m = pair
    if k * m != n:
        raise ValueError("the pair's product isn't the numerator")
    return f"{k} × {m}/{d}"


def _same(v):
    return re.sub(r"\s+", " ", str(v).strip())


RULES = {
    "frac_as_whole_times_by_ordered_factor_pairs": {
        "result": {
            "words": "every way to write the fraction as a whole number k times a fraction m/d over its denominator "
                     "d, where k × m is its numerator and k and m are both at least 2; each way once, in any order "
                     "(the given ways does not change the result)",
            "run": lambda x, ways: _ways(x),
            "same": lambda v: sorted(_same(w) for w in (v if isinstance(v, list) else [v])),
        },
        "write": {
            "words": "the fraction as the pair's first number times the fraction whose numerator is the pair's "
                     "second number and whose denominator is the fraction's (the pair's product is the fraction's "
                     "numerator)",
            "run": _write,
            "same": _same,
        },
    },
}
