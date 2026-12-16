"""Grade 4: tape_as_whole_times_unit's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A tape is written the way the problems' givens write it: {"whole": how
many of its equal parts make 1, "shaded": how many parts are shaded}. Fractions are "n/d"; a sum of fractions is
the list of its terms; a whole number times a unit fraction is "k × 1/d", the way as_whole_times_unit writes it.
"""
import re


def _count(v):
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(v)
    return v


def _den(unit):
    m = re.fullmatch(r"1/(\d+)", str(unit).strip())
    if not m or int(m.group(1)) == 0:
        raise ValueError(unit)
    return int(m.group(1))


def _unit(whole):
    if _count(whole) == 0:
        raise ValueError(whole)
    return f"1/{whole}"


def _result(tape):
    n, d = _count(tape["shaded"]), _count(tape["whole"])
    if n == 0 or d == 0:
        raise ValueError(tape)
    return [[f"1/{d}"] * n, f"{n} × 1/{d}"]


RULES = {
    "tape_as_whole_times_unit": {
        "result": {
            "words": "the shaded part, each part being one over how many parts make 1: as a sum of that unit fraction, "
                     "one term per shaded part, and as the number of shaded parts times the unit fraction: [the terms, "
                     "\"k × 1/d\"]",
            "run": _result,
            "same": lambda v: [v[0], re.sub(r"\s+", " ", str(v[1]).strip())],
        },
        "unit": {
            "words": "the unit fraction of a tape: 1 over how many equal parts make 1",
            "run": _unit,
        },
        "shaded": {
            "words": "how many units are shaded, as a fraction: the number of shaded parts over the unit fraction's "
                     "denominator",
            "run": lambda unit, shaded: f"{_count(shaded)}/{_den(unit)}",
        },
    },
}
