"""Grade 4: frac_missing_addend_parts's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Values and helpers as in rules/frac_missing_addend.py. The method finds
the unknown addend's fractional part (what the addends' fractional parts must make, then the missing part of that),
the whole that part carries, its whole part from the whole parts, and joins the two.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_frac_missing_addend_rules", _p.Path(__file__).with_name("frac_missing_addend.py"))
_c = _u.module_from_spec(_s)
_s.loader.exec_module(_c)


RULES = {
    "frac_missing_addend_parts": {
        "result": _c.RESULT,
        "parts_target": {
            "words": "what the fractional parts of the two addends must add up to, written with a's denominator: s's "
                     "fractional part, and 1 whole more when s's fractional part is less than a's",
            "run": _c._parts_target,
        },
        "whole_part": {
            "words": "the whole part of the unknown addend: s's whole part minus a's whole part minus the whole the "
                     "fractional parts made together (carry)",
            "run": _c._whole_part,
        },
        "join": {
            "words": "the whole number w and the fraction f, less than 1, written together as the mixed number w f",
            "run": _c._join,
        },
    },
}
