"""Grade 4: names_correct's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A name for a whole number is written as the problems write it, in
words ("four thousand, four hundred", "forty-four hundred") or as a count of a unit ("44 hundred"). A number is a
whole number, a list of terms that add to it ([4000, 400]) or a record of place-value counts ({"100": 44}).
"""
import re

_SMALL = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen".split())}
_SMALL.update({w: 10 * (i + 2) for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split())})
_SCALE = {"thousand": 1000, "million": 1000000, "billion": 1000000000}


def _read(name):
    """The whole number a name in words (or digits with unit words) stands for."""
    toks = re.findall(r"[a-z]+|\d[\d,]*", str(name).lower().replace("-", " "))
    if not toks:
        raise ValueError(name)
    total = cur = 0
    for t in toks:
        if t[0].isdigit():
            cur += int(t.replace(",", ""))
        elif t == "and":
            continue
        elif t.rstrip("s") == "hundred":
            cur *= 100
        elif t.rstrip("s") in _SCALE:
            total += cur * _SCALE[t.rstrip("s")]
            cur = 0
        elif t in _SMALL:
            cur += _SMALL[t]
        else:
            raise ValueError(name)
    return total + cur


def _number(v):
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return v
    if isinstance(v, list):
        return sum(_number(x) for x in v)
    if isinstance(v, dict):
        return sum(int(u) * c for u, c in v.items())
    raise ValueError(v)


def _same_set(v):
    return sorted(v)


RULES = {
    "names_correct": {
        "result": {
            "words": "the names that are correct: those that, read as a number, are the number n; in any order",
            "run": lambda n, names: [m for m in names if _read(m) == n],
            "same": _same_set,
        },
        "correct": {
            "words": "the names that are correct: each name beside the number it was matched with (the number "
                     "rewritten the way that name counts it), the names whose reading is that number; in any order",
            "run": lambda names, values: [m for m, v in zip(names, values) if _read(m) == _number(v)],
            "same": _same_set,
        },
    },
}
