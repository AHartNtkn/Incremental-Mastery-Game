"""Grade 4: money_as_dollars_unit_fraction's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Coins and amounts are written as in money_as_dollars.py, whose helpers
and result rule this method shares: it answers the same question, so its result is the same; only its steps differ
(the fraction of a dollar one coin is, times how many there are, in place of the coins' cents over 100).
"""
import importlib.util as _iu
import pathlib as _pl

_spec = _iu.spec_from_file_location("rules_money_as_dollars_shared", _pl.Path(__file__).with_name("money_as_dollars.py"))
_md = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_md)


def _takes(coins, **_):
    """Coins of one kind only."""
    return len([c for c, n in coins.items() if n]) == 1


_own = _md.RULES["money_as_dollars"]

RULES = {
    "money_as_dollars_unit_fraction": {
        "result": {**_own["result"], "takes": _takes},
        "coin_fraction": _own["coin_fraction"],
        "count_times": {
            "words": "the fraction of a dollar some coins of one kind are: their count times the fraction of a "
                     "dollar one of them is, over the same denominator",
            "run": _md._count_times,
        },
        "as_decimal": _own["as_decimal"],
    },
}
