"""Grade 4: frac_as_whole_times_by_whole_times_frac's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A fraction is written "8/3"; products as the problems write them:
"8 × 1/3", "4 × 2 × 1/3", "4 × 2/3".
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


def _split_ok(result, x):
    """result is x = "n × 1/d" with n written as a product of two whole numbers, each at least 2."""
    a = re.fullmatch(r"\s*(\d+)\s*×\s*1/(\d+)\s*", str(x))
    b = re.fullmatch(r"\s*(\d+)\s*×\s*(\d+)\s*×\s*1/(\d+)\s*", str(result))
    if not a or not b:
        return False
    n, d = int(a.group(1)), a.group(2)
    k, m = int(b.group(1)), int(b.group(2))
    return k * m == n and k >= 2 and m >= 2 and b.group(3) == d


def _same(v):
    return re.sub(r"\s+", " ", str(v).strip())


RULES = {
    "frac_as_whole_times_by_whole_times_frac": {
        "result": {
            "words": "every way to write the fraction as a whole number k times a fraction m/d over its denominator "
                     "d, where k × m is its numerator and k and m are both at least 2; each way once, in any order "
                     "(the given ways does not change the result)",
            "run": lambda x, ways: _ways(x),
            "same": lambda v: sorted(_same(w) for w in (v if isinstance(v, list) else [v])),
        },
        "split": {
            "words": "the whole number times the unit fraction, with the whole number written as a product of two "
                     "whole numbers, each at least 2 (any such product)",
            "check": _split_ok,
        },
    },
}
