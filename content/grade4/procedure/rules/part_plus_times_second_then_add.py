"""Grade 4: part_plus_times_second_then_add's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Values are written as in rules/part_plus_times.py, whose helpers this file loads. The method finds the second amount
(k times the first) and adds the first amount to it.
"""
import importlib.util as _u
import pathlib as _p

_s = _u.spec_from_file_location("_part_plus_times_rules", _p.Path(__file__).with_name("part_plus_times.py"))
_m = _u.module_from_spec(_s)
_s.loader.exec_module(_m)
_k, _pair_same, _result, _money = _m._k, _m._pair_same, _m._result, _m._money

RULES = {
    "part_plus_times_second_then_add": {
        "result": {
            "words": "the two amounts together, by finding the second amount, k times the first, and adding the "
                     "first to it: k + 1 times the first amount, in any form equal to it (money in cents, in dollars "
                     "and cents, or with \"$\")",
            "check": _result,
        },
        "second_setup": {
            "words": "the second amount as a multiplication: k and the first amount, the two numbers to multiply",
            "run": lambda a, k: [_k(k), a],
            "same": _pair_same,
        },
        "sum_setup": {
            "words": "both amounts together as an addition: the first amount and the second, the two numbers to add",
            "run": lambda a, second: [a, second],
            "same": _pair_same,
        },
        "money": {
            "words": "an amount of money written another way: as dollars with \"$\", as a number of cents, or as "
                     "dollars and cents (100 cents make a dollar)",
            "check": _money,
        },
    },
}
