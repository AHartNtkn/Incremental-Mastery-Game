"""Grade 4: tape_sentence_by_frac_add_like's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. Fractions are written "3/6"; a tape is {"whole": parts making 1,
"groups": the number of parts in each bracket}. The number sentence writing the total as the sum of the brackets is
the list of the brackets' fractions, the terms that add to the total; a solution that finds the sum instead gives the
total itself, and the two are the same sentence.
"""
from fractions import Fraction as _F


def _val(v):
    if isinstance(v, int) and not isinstance(v, bool):
        return _F(v)
    if isinstance(v, list):
        return sum((_val(x) for x in v), _F(0))
    parts = str(v).split()
    if len(parts) == 2:
        return _F(int(parts[0])) + _val(parts[1])
    n, _, d = parts[0].partition("/")
    return _F(int(n), int(d or 1))


def _result(tape):
    brackets = [f"{g}/{tape['whole']}" for g in tape["groups"]]
    return brackets + [brackets]


def _same(v):
    """Each bracket's fraction as written; the sentence by the total it writes as the sum."""
    return [str(x) for x in v[:-1]] + [str(_val(v[-1]))]


RULES = {
    "tape_sentence_by_frac_add_like": {
        "result": {
            "words": "the fraction each bracket shows, its count of parts over the parts making 1, and the number "
                     "sentence writing the total as the sum of those fractions",
            "run": _result,
            "same": _same,
        },
        "bracket": {
            "words": "the fraction a bracket shows: its count of parts over the number of parts making 1",
            "run": lambda whole, count: f"{count}/{whole}",
        },
    },
}
