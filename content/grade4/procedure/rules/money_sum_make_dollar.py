"""Grade 4: money_sum_make_dollar's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written as in money_sum.py, whose helpers and rules this
method shares: it answers the same question, so its result is the same; only its steps differ (part of one amount's
cents taken to make the other amount's cents up to a whole dollar, in place of adding the cents and renaming 100 of
them as a dollar).
"""
import importlib.util as _iu
import pathlib as _pl

_spec = _iu.spec_from_file_location("rules_money_sum_shared", _pl.Path(__file__).with_name("money_sum.py"))
_ms = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_ms)


def _takes(a, b, **_):
    """The two amounts' cents below a dollar together make at least one dollar."""
    return _ms._whole_cents(a) % 100 + _ms._whole_cents(b) % 100 >= 100


_own = _ms.RULES["money_sum"]

RULES = {
    "money_sum_make_dollar": {
        "result": {**_own["result"], "takes": _takes},
        "as_amount": _own["as_amount"],
        "add": _own["add"],
        "write": _own["write"],
    },
}
