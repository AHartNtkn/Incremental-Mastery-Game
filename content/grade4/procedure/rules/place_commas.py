"""Grade 4: place_commas's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The number is given as its digits with no separators; the result is
the same digits with commas, as a string.
"""
import re as _re


def _group(n):
    s = str(n) if isinstance(n, int) and not isinstance(n, bool) else n
    if not isinstance(s, str) or not _re.fullmatch(r"\d+", s):
        raise ValueError(n)
    s = s.lstrip("0") or "0"
    head = len(s) % 3 or 3
    return ",".join([s[:head]] + [s[i:i + 3] for i in range(head, len(s), 3)])


RULES = {
    "place_commas": {
        "result": {
            "words": "the number's digits split into groups of three places counting from the ones (the leftmost "
                     "group may have one or two digits), with a comma between groups",
            "run": _group,
        },
        "group": {
            "words": "the number's digits split into groups of three places counting from the ones (the leftmost "
                     "group may have one or two digits), with a comma between groups",
            "run": _group,
        },
    },
}
