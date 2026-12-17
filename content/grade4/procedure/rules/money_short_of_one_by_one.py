"""Grade 4: money_short_of_one_by_one's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written as in money_short_of.py, whose helpers and result
rule this method shares: it answers the same question, so its result is the same; only its steps differ (each amount
taken in turn from what the last subtraction left, in place of adding the amounts and taking the total once).
"""
import importlib.util as _iu
import pathlib as _pl

_spec = _iu.spec_from_file_location("rules_money_short_of_shared", _pl.Path(__file__).with_name("money_short_of.py"))
_ms = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_ms)

_own = _ms.RULES["money_short_of"]

RULES = {
    "money_short_of_one_by_one": {
        "result": _own["result"],
        "as_amount": _own["as_amount"],
        "subtract": {
            "words": "one amount of money less another: the number of dollars where it comes out whole, else the "
                     "dollars and cents left; any way of writing the same amount counts",
            "run": lambda a, b: _ms._amount(_ms._whole_cents(a) - _ms._whole_cents(b)),
            "same": _ms._cents_same,
        },
        "verdict": _own["verdict"],
    },
}
