"""Grade 4: mixed_difference_compensate's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written as in mixed_difference.py, whose helpers and result
rule this method shares: it answers the same question, so its result is the same; only its steps differ.
Adding to both amounts what takes the smaller up to a whole larger unit, then taking that whole from the raised larger amount.
"""
import importlib.util as _iu
import pathlib as _pl

_spec = _iu.spec_from_file_location("rules_mixed_difference_shared", _pl.Path(__file__).with_name("mixed_difference.py"))
_md = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_md)
_R = _md._ALL


def _rems(a, b):
    """The parts of a and b below the larger unit a and b use, in the smallest unit."""
    big = _md._size(_md._units(a, b)[0])
    return _md._value(a) % big, _md._value(b) % big


def _needs_rename(a, b, **_):
    """The larger amount's part below the larger unit is less than the smaller amount's."""
    x, y = (a, b) if _md._value(a) >= _md._value(b) else (b, a)
    rx, ry = _rems(x, y)
    return rx < ry


def _smaller_has_part(a, b, **_):
    """The smaller amount has a part below the larger unit, to be rounded up to a whole larger unit."""
    x, y = (a, b) if _md._value(a) >= _md._value(b) else (b, a)
    return _rems(x, y)[1] > 0


RULES = {
    "mixed_difference_compensate": {
        "result": {**_R["result"], "takes": _smaller_has_part},
        "to_next": _R["to_next"],
        "add": _R["add"],
        "subtract": _R["subtract"],
    },
}
