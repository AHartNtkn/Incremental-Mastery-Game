"""Grade 4: measure_times_same_count's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts and units are written as in measure_times.py, whose helpers and
result rule this method shares: it answers the same question, so its result is the same; only its steps differ. It
takes only two amounts with the same count, each in one unit, the first in the larger unit: the answer is then how
many of the smaller unit make one of the larger, with nothing written in another unit.
"""
import importlib.util as _iu
import pathlib as _pl
import re as _re

_spec = _iu.spec_from_file_location("rules_measure_times_shared", _pl.Path(__file__).with_name("measure_times.py"))
_mt = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_mt)


def _one(q):
    """(count, unit) of an amount in one unit, else None."""
    parts = _re.findall(rf"({_mt._NUM}) ([A-Za-z][A-Za-z]*(?: oz)?)", q.strip())
    return (_mt._val(parts[0][0]), parts[0][1]) if len(parts) == 1 else None


def _takes(a, b, **_):
    """Both amounts in one unit each, with the same count, the first's unit the larger."""
    x, y = _one(a), _one(b)
    if not x or not y or x[0] != y[0]:
        return False
    (ka, sa), (kb, sb) = _mt._unit(x[1]), _mt._unit(y[1])
    return ka == kb and sa > sb


RULES = {
    "measure_times_same_count": {
        "result": {**_mt.RULES["measure_times"]["result"], "takes": _takes},
        "unit_ratio": {
            "words": "the units of two amounts of one kind: how many of the smaller unit make one of the larger",
            "run": _mt._unit_ratio,
            "same": lambda v: str(_mt._val(v)),
        },
        "same_count": {
            "words": "how many of the smaller unit make one of the larger, when the two amounts have the same count: "
                     "the first amount is that many times the second",
            "run": lambda ratio: _mt._out(_mt._val(ratio)),
            "same": lambda v: str(_mt._val(v)),
        },
    },
}
