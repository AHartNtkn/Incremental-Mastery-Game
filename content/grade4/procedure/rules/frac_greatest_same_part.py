"""Grade 4: frac_greatest_same_part's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Values as in rules/frac_greatest_common_denominator.py, whose helpers
this file reuses. The method reads the greatest straight from the fractions as written: the most of a unit where the
denominators agree, the largest unit where the numerators agree; it takes only lists in which one fraction has both
the greatest numerator and the least denominator (every list with one denominator or one numerator is such a list).
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_frac_greatest_cd_rules",
                                _p.Path(__file__).with_name("frac_greatest_common_denominator.py"))
_c = _u.module_from_spec(_s)
_s.loader.exec_module(_c)


def _takes(xs):
    n = max(_c._num(x) for x in xs)
    d = min(_c._den(x) for x in xs)
    return any(_c._num(x) == n and _c._den(x) == d for x in xs)


RULES = {
    "frac_greatest_same_part": {
        "result": {
            "words": "the fraction of the list with the greatest value, written as the list writes it",
            "check": _c._greatest,
            "takes": _takes,
        },
        "greatest_numerator": {
            "words": "the greatest numerator among the fractions of the list",
            "run": lambda xs: max(_c._num(x) for x in xs),
        },
        "largest_unit": {
            "words": "the largest unit fraction among the list's denominators: 1 over the least denominator, since "
                     "the fewer equal parts a whole is cut into, the larger each part",
            "run": lambda xs: f"1/{min(_c._den(x) for x in xs)}",
        },
        "count_of_unit": {
            "words": "the fraction that is that many of that unit fraction: the count over the unit's denominator",
            "run": _c._count_of_unit,
        },
    },
}
