"""Grade 4: measure_sum_units_apart's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written as in measure_sum.py, whose helpers and rules this
method shares: it answers the same question, so its result is the same; only its steps differ (each unit's counts
added apart, the sums written in the unit wanted and added, in place of every amount written in one unit first).
"""
import importlib.util as _iu
import pathlib as _pl

_spec = _iu.spec_from_file_location("rules_measure_sum_shared", _pl.Path(__file__).with_name("measure_sum.py"))
_ms = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_ms)

RULES = {
    "measure_sum_units_apart": {
        "result": _ms.RULES["measure_sum"]["result"],
        "make_ten": _ms.RULES["measure_sum"]["make_ten"],
    },
}
