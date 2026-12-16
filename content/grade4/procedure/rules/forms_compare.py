"""Grade 4: forms_compare's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Values are written the way the problems' givens are: whole numbers as numbers; counts of place-value units as a
record keyed by the unit's value, {"1000": 508}; a number in words as text; a comparison as "<", "=" or ">" (the
first number against the second). A given number is a record of the form it is written in: {"standard": n},
{"units": counts}, {"expanded": [terms]}, {"words": text}, {"sum": [numbers]} or {"difference": [number, number]},
each number inside a sum or difference again such a record. Turning unit counts or expanded form into a number,
and adding or subtracting, are other skills used whole; the method's own steps are comparing two whole numbers,
and reading a number given in words, one group (a count of millions, of thousands, or of ones) at a time.
"""
import re

_SMALL = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen".split())}
_TENS = {w: 10 * i for i, w in enumerate("_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()) if i > 1}
_GROUPS = {"thousand": 1000, "million": 1000000}


def _words_below_1000(ws):
    """The number named by words for a number from 0 to 999 ("nine hundred one")."""
    n, seen = 0, False
    for w in ws:
        if w in _SMALL:
            n += _SMALL[w]
        elif w in _TENS:
            n += _TENS[w]
        elif w == "hundred" and seen:
            n *= 100
        else:
            raise ValueError(w)
        seen = True
    if not seen or n > 999:
        raise ValueError(ws)
    return n


def _tokens(text):
    return [w for w in re.split(r"[\s,\-]+", text.lower()) if w and w != "and"]


def _read_group(words):
    """One group of a number in words: {"1000000": count}, {"1000": count} or {"1": count}."""
    ws = _tokens(words)
    unit = 1
    if ws and ws[-1] in _GROUPS:
        unit = _GROUPS[ws.pop()]
    if any(w in _GROUPS for w in ws):
        raise ValueError("more than one group")
    return {str(unit): _words_below_1000(ws)}


def _words(text):
    ws, total, start = _tokens(text), 0, 0
    for i, w in enumerate(ws):
        if w in _GROUPS:
            total += _words_below_1000(ws[start:i]) * _GROUPS[w]
            start = i + 1
    if start < len(ws):
        total += _words_below_1000(ws[start:])
    return total


def _counts(rec):
    return sum(int(k) * c for k, c in rec.items())


def _number(form):
    """The whole number a given form stands for."""
    if isinstance(form, int) and not isinstance(form, bool):
        return form
    (kind, v), = form.items()
    if kind == "standard":
        return v
    if kind == "units":
        return _counts(v)
    if kind == "expanded":
        return sum(v)
    if kind == "words":
        return _words(v)
    if kind == "sum":
        return sum(_number(x) for x in v)
    if kind == "difference":
        first, second = v
        return _number(first) - _number(second)
    raise ValueError(kind)


def _compare(a, b):
    return "<" if a < b else ">" if a > b else "="


RULES = {
    "forms_compare": {
        "result": {
            "words": "\"<\" if the first number is less than the second, \">\" if it is greater, \"=\" if they are "
                     "equal, each number being the whole number its form stands for",
            "run": lambda a, b: _compare(_number(a), _number(b)),
        },
        "compare": {
            "words": "\"<\" if the first whole number is less than the second, \">\" if it is greater, \"=\" if they "
                     "are equal: the one with more digits is greater, and with as many digits, the first place from "
                     "the left where their digits differ decides",
            "run": lambda a, b: _compare(a, b),
        },
        "read_group": {
            "words": "one group of a number in words, the words for a number below a thousand followed by \"million\", "
                     "\"thousand\" or nothing, as a count of that unit: {unit: the number the words name}",
            "run": _read_group,
        },
        "join_groups": {
            "words": "the whole number made by the groups read from a number in words: each count times its unit, "
                     "added",
            "run": lambda groups: sum(_counts(g) for g in groups),
        },
    },
}
