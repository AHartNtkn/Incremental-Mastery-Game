"""Grade 4: mixed_difference_count_down's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written as in mixed_difference.py, whose helpers and result
rule this method shares: it answers the same question, so its result is the same; only its steps differ.
Taking the smaller amount away in parts: first the larger amount's smaller part, down to a whole number of the larger unit, then the rest from that whole renamed.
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
    "mixed_difference_count_down": {
        "result": {**_R["result"], "takes": _needs_rename},
        "subtract": _R["subtract"],
        "rename": _R["rename"],
        "split": _R["split"],
        "add": _R["add"],
    },
}
