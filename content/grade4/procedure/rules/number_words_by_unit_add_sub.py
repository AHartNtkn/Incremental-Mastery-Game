"""Grade 4: number_words_by_unit_add_sub's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

A number is a whole number; a number in words is a string, as written ("twenty-seven thousand, eighty-five"). The
skill's own step reads the number from what each of its periods comes to: the part that is millions, the part that
is thousands and the part below a thousand, each as a whole number (27,000 for twenty-seven thousand).
"""

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
         "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_PERIODS = [("billions", 10 ** 9, "billion"), ("millions", 10 ** 6, "million"), ("thousands", 1000, "thousand"),
            ("ones", 1, "")]


def _whole(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError(n)
    return n


def _below_thousand(n):
    """A whole number from 1 to 999 in words, without "and"."""
    h, r = divmod(n, 100)
    words = [_ONES[h] + " hundred"] if h else []
    if r >= 20:
        words.append(_TENS[r // 10] + ("-" + _ONES[r % 10] if r % 10 else ""))
    elif r:
        words.append(_ONES[r])
    return " ".join(words)


def _read(**parts):
    """The number in words from the value of each period's part."""
    if not parts or set(parts) - {p for p, _, _ in _PERIODS}:
        raise ValueError(parts)
    said = []
    for p, size, name in _PERIODS:
        v = _whole(parts.get(p, 0))
        if v % size or v >= size * 1000:
            raise ValueError(f"{v} is not a part of the {p} period")
        if v:
            said.append(_below_thousand(v // size) + (" " + name if name else ""))
    return ", ".join(said) if said else "zero"


def _words(n):
    n = _whole(n)
    if n >= 10 ** 12:
        raise ValueError(n)
    return _read(**{p: n // size % 1000 * size for p, size, _ in _PERIODS})


def _same(v):
    """Words compared without commas, case or spacing."""
    return " ".join(v.replace(",", " ").lower().split()) if isinstance(v, str) else v


RULES = {
    "number_words_by_unit_add_sub": {
        "result": {
            "words": "the number in words: each period that isn't zero (millions, thousands, ones), largest first, "
                     "read as a whole number below a thousand followed by its name (none for the ones), without "
                     "\"and\"",
            "run": _words,
            "same": _same,
        },
        "read": {
            "words": "the number in words from the parts that are its periods (the millions part, the thousands "
                     "part, the part below a thousand): each part that isn't zero read as the whole number of its "
                     "period's unit it holds, followed by the period's name (none for the ones), largest first, "
                     "without \"and\"",
            "run": _read,
            "same": _same,
        },
    },
}
