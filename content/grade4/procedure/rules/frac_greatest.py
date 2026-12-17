"""Grade 4: frac_greatest's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3. frac_greatest is the question its methods answer (labels.json method_of): a step that uses it names
the question, so only its result is ruled here; the methods' own steps are in rules/frac_greatest_same_part.py and
rules/frac_greatest_common_denominator.py, whose helpers this file reuses.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_frac_greatest_cd_rules",
                                _p.Path(__file__).with_name("frac_greatest_common_denominator.py"))
_c = _u.module_from_spec(_s)
_s.loader.exec_module(_c)

RULES = {
    "frac_greatest": {
        "result": {
            "words": "the fraction of the list with the greatest value, written as the list writes it",
            "check": _c._greatest,
        },
    },
}
