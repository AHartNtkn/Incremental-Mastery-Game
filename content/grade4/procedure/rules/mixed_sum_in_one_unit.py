"""Grade 4: mixed_sum_in_one_unit's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written as in mixed_sum.py, whose helpers and result rule
this method shares: it answers the same question. Its steps are other skills' (writing each amount in one unit,
adding the counts), so it has no own rule beyond its result. Its result is the total as a count of the one unit it
wrote every amount in, a unit some amount uses (or, where a unit is named, of that unit); a bare number is read as a
count of any unit the amounts use in which it is the total. Renaming that count in two units afterwards, even where
the answer is wanted in two units, is a rewrite after the method (P step 4).
"""
import importlib.util as _iu
import pathlib as _pl

_spec = _iu.spec_from_file_location("rules_mixed_sum_shared", _pl.Path(__file__).with_name("mixed_sum.py"))
_ms = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_ms)


def _result_check(result, xs, unit="any", **_):
    if _ms._result_check(result, xs, unit):
        return True
    if unit not in ("any", "mixed") or isinstance(result, (list, str, bool)):
        return False
    given = [p for x in xs for p in _ms._parts(x)]
    total, _ = _ms._value(given)
    return any(_ms._num(result) * _ms._unit(u)[1] == total for _, u in given)


RULES = {
    "mixed_sum_in_one_unit": {
        "result": {
            "words": _ms.RULES["mixed_sum"]["result"]["words"],
            "check": _result_check,
        },
    },
}
