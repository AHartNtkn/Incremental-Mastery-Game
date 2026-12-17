"""Grade 4: number_words's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number's name is a string of words ("six hundred eight million, four
hundred thirty thousand, three hundred twenty-five"); a period is its count (0 to 999) and its unit's value (1,
1000, 1000000, ...), or a record {unit's value: count}, or the whole number the period comes to (27000 for twenty-seven
thousand).
"""

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen " \
        "seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
_PERIODS = {1: "", 1000: "thousand", 1000000: "million", 1000000000: "billion"}


def _upto999(n):
    if not 0 < n < 1000:
        raise ValueError(n)
    h, r = divmod(n, 100)
    out = [f"{_ONES[h]} hundred"] if h else []
    if r >= 20:
        out.append(_TENS[r // 10] + (f"-{_ONES[r % 10]}" if r % 10 else ""))
    elif r:
        out.append(_ONES[r])
    return " ".join(out)


def _period(count, unit):
    unit = int(unit)
    return " ".join(w for w in (_upto999(count), _PERIODS[unit]) if w)


def _words(n):
    if n == 0:
        return "zero"
    parts, unit = [], 1
    while n:
        n, c = divmod(n, 1000)
        if c:
            parts.append(_period(c, unit))
        unit *= 1000
    return ", ".join(reversed(parts))


def _join(periods):
    out = []
    for p in periods:
        if isinstance(p, dict):
            (u, c), = p.items()
            p = _period(c, u)
        elif isinstance(p, int):
            p = _words(p)
        out.append(p)
    return ", ".join(out)


RULES = {
    "number_words": {
        "result": {
            "words": "the number in words: each period (millions, thousands, ones) that isn't zero read as a whole "
                     "number from 1 to 999 followed by its name, largest first, separated by commas, without \"and\"",
            "run": lambda n: _words(n),
        },
        "period": {
            "words": "one period in words: its count (1 to 999) read as hundreds and then the tens and ones "
                     "(hyphened from twenty-one to ninety-nine), followed by the period's name (none for the ones)",
            "run": _period,
        },
        "join": {
            "words": "the periods' words put together, largest period first, separated by commas (a period given as the "
                     "number it comes to is read first, as its count followed by its name)",
            "run": _join,
        },
    },
}
