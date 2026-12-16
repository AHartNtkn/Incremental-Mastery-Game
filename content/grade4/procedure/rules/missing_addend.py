"""Grade 4: missing_addend's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The addends and the sum are whole numbers, or counts of one
unit written with it ("62 cm"), as the problems' givens write them. Every step of the skill's
solutions uses another skill whole, so the skill has only its result.
"""


def _whole(v):
    if isinstance(v, bool):
        raise ValueError(v)
    return int(v.replace(",", "")) if isinstance(v, str) else int(v)


def _count(v):
    """(count, unit) of a whole number or of a count written with its unit; unit None for a plain number."""
    if isinstance(v, str) and " " in v.strip():
        n, u = v.strip().split(" ", 1)
        return _whole(n), u
    return _whole(v), None


def _missing(a, s):
    (a, ua), (s, us) = _count(a), _count(s)
    if ua != us or a > s:
        raise ValueError("not two counts of one unit, the known addend at most the sum")
    return s - a if ua is None else f"{s - a:,} {ua}"


RULES = {
    "missing_addend": {
        "result": {
            "words": "the unknown addend: the sum minus the known addend",
            "run": _missing,
        },
    },
}
