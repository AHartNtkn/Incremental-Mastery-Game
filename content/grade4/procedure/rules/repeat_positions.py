"""Grade 4: repeat_positions's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A repeating pattern is given by the list of items in one repeat, its
unit; a stretch of the pattern written out is the list of its items, the first at position 1; positions are whole
numbers counted from 1; several positions are a list in increasing order.
"""


def _unit(unit):
    if not isinstance(unit, list) or not unit:
        raise ValueError(unit)
    return unit


def _positions(pattern, item, k=None, limit=None):
    """The positions of item in pattern, in increasing order: the first k of them, or those up to limit."""
    if (k is None) == (limit is None):
        raise ValueError("give exactly one of k and limit")
    ps = [i + 1 for i, x in enumerate(pattern) if x == item and (limit is None or i + 1 <= limit)]
    if k is not None:
        if len(ps) < k:
            raise ValueError("the stretch written out holds fewer than k of the item")
        ps = ps[:k]
    return ps


def _result(unit, item, k=None, limit=None):
    _unit(unit)
    if item not in unit:
        return []
    repeats = k if k is not None else -(-limit // len(unit))
    return _positions(unit * repeats, item, k, limit)


def _written_out(result, unit, k):
    """The unit written out a whole number of times, at least once."""
    m, r = divmod(len(result), len(_unit(unit)))
    return isinstance(result, list) and r == 0 and m >= 1 and result == unit * m


RULES = {
    "repeat_positions": {
        "result": {
            "words": "the positions where the item appears in the pattern made by writing the unit again and again, "
                     "in increasing order: its first k positions, or every one up to the limit",
            "run": _result,
        },
        "write_out": {
            "words": "the unit written out again and again a whole number of times, its items numbered from 1",
            "check": _written_out,
        },
        "find": {
            "words": "the positions in the written-out stretch that hold the item, in increasing order: the first k "
                     "of them, or every one up to the limit",
            "run": _positions,
        },
    },
}
