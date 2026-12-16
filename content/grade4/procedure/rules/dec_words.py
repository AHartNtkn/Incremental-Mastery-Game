"""Grade 4: dec_words's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Values are written the way the problems' givens are: a decimal "0.08", a fraction "8/100", a mixed number
"3 6/10", digits by place {place value: digit} with places "0.1", "0.01", and words as a string.
"""
import re

_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
         "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
_PLACE = {10: "tenth", 100: "hundredth"}


def _say(n):
    """A whole number below 1,000 in words."""
    if n < 20:
        return _ONES[n]
    if n < 100:
        t, o = divmod(n, 10)
        return _TENS[t] + ("-" + _ONES[o] if o else "")
    h, r = divmod(n, 100)
    return _ONES[h] + " hundred" + (" " + _say(r) if r else "")


def _words(f):
    """A fraction or mixed number with denominator 10 or 100 in words: "3 6/10" -> "three and six tenths"."""
    w, _, fr = f.strip().rpartition(" ")
    n, d = (int(p) for p in fr.split("/"))
    part = _say(n) + " " + _PLACE[d] + ("" if n == 1 else "s")
    return f"{_say(int(w))} and {part}" if w and int(w) else part


def _decimal_words(x):
    whole, _, frac = x.strip().partition(".")
    if len(frac) not in (1, 2):
        raise ValueError("not a decimal to tenths or hundredths")
    if int(frac) == 0:
        return _say(int(whole or "0"))
    return _words(f"{int(whole or '0')} {int(frac)}/{10 ** len(frac)}")


def _after_point(x):
    """The digit in each place after the point, as written: "0.08" -> {"0.1": 0, "0.01": 8}."""
    _, _, frac = x.strip().partition(".")
    return {"0." + "0" * (i - 1) + "1": int(d) for i, d in enumerate(frac, 1)}


def _same_words(v):
    """Words compared without regard to case, spacing or hyphens."""
    return re.sub(r"[\s-]+", " ", v.strip().lower())


RULES = {
    "dec_words": {
        "result": {
            "words": "the decimal in words: the whole part in words, then \"and\", then the digits after the point "
                     "read as a whole number followed by \"tenths\" or \"hundredths\" (\"tenth\" or \"hundredth\" "
                     "after one); no whole part and no \"and\" when the whole part is 0",
            "run": lambda x: _decimal_words(x),
            "same": _same_words,
        },
        "places": {
            "words": "the digit in each place after the decimal point, by its place (tenths, hundredths), zeros "
                     "included: the last place is the unit the decimal is read in",
            "run": lambda x: _after_point(x),
        },
        "words": {
            "words": "a fraction in tenths or hundredths (or a mixed number) in words: the whole part, if any, in "
                     "words and \"and\", then the numerator in words followed by \"tenths\" or \"hundredths\" "
                     "(\"tenth\" or \"hundredth\" after one)",
            "run": lambda f: _words(f),
            "same": _same_words,
        },
    },
}
