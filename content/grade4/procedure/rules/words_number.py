"""Grade 4: words_number's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A whole number is a JSON number; number words are a string as
written ("and", hyphens and commas between words are allowed).
"""

_ONES = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen".split())}
_TENS = {w: 10 * i for i, w in enumerate("_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()) if i >= 2}
_PLACES = {"thousand": 1000, "million": 1000000, "billion": 1000000000}


def _words(text):
    return [w for w in text.lower().replace("-", " ").replace(",", " ").split() if w != "and"]


def _under_thousand(ws):
    """The number below 1,000 that hundreds, tens and ones words name."""
    n = 0
    for w in ws:
        if w in _ONES:
            n += _ONES[w]
        elif w in _TENS:
            n += _TENS[w]
        elif w == "hundred":
            if not 0 < n < 10:
                raise ValueError(f"'hundred' after {n}")
            n *= 100
        else:
            raise ValueError(f"not a number word: {w}")
    return n


def _number(text):
    """The whole number the words name: each group of hundreds, tens and ones words, times the place word
    (thousand, million) that ends it, added together."""
    total, group = 0, []
    for w in _words(text):
        if w in _PLACES:
            total += _under_thousand(group) * _PLACES[w]
            group = []
        else:
            group.append(w)
    return total + _under_thousand(group)


RULES = {
    "words_number": {
        "result": {
            "words": "the whole number the words name, written with digits",
            "run": lambda words: _number(words),
        },
        "group": {
            "words": "the number one group of the words names: its hundreds, tens and ones words added together, "
                     "times the place word (thousand, million) that ends the group, if one does",
            "run": lambda words: _number(words),
        },
    },
}
