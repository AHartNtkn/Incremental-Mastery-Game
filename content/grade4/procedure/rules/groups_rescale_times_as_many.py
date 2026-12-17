"""Grade 4: groups_rescale_times_as_many's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Amounts are written as in groups_rescale's rules, whose reading of
amounts this file uses. The method has no steps of its own: how many times n the number m is, and that many times
t, are other skills' steps.
"""
import importlib.util as _ilu
import pathlib as _pl

_spec = _ilu.spec_from_file_location("_groups_rescale_rules", _pl.Path(__file__).with_name("groups_rescale.py"))
_g = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_g)


def _takes(t, n, m):
    """True where the new number of groups is a whole number of times the old."""
    _g._whole(n, m)
    return m % n == 0


RULES = {
    "groups_rescale_times_as_many": {
        "result": {
            "words": "the total of m groups, each the size of one of the n equal groups that make t: t times the "
                     "number of times n that m is, in any of the ways the amount can be written",
            "check": _g._check,
            "takes": _takes,
        },
    },
}
