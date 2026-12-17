"""Grade 4: mixed_sum_compensate's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts and counts are written as in mixed_sum.py, whose helpers and
result rule this method shares: it answers the same question, so its result is the same; only its steps differ.
Taking back the excess is mixed_difference's step, not this method's own.
"""
import importlib.util as _iu
import pathlib as _pl

_spec = _iu.spec_from_file_location("rules_mixed_sum_shared", _pl.Path(__file__).with_name("mixed_sum.py"))
_ms = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_ms)


def _takes(xs, unit="any", **_):
    """At least one amount has a nonzero part below the larger unit, to be rounded up to a whole larger unit."""
    given = [p for x in xs for p in _ms._parts(x)]
    sizes = sorted({(_ms._unit(u)[1], u) for _, u in given})
    big = sizes[-1][1] if len(sizes) > 1 else _ms._next_up(sizes[0][1])
    return any(n and u != big for n, u in given)


RULES = {
    "mixed_sum_compensate": {
        "result": {**_ms.RULES["mixed_sum"]["result"], "takes": _takes},
        "add": _ms.RULES["mixed_sum"]["add"],
    },
}
