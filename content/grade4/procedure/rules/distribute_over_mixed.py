"""Grade 4: distribute_over_mixed's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The product is written as the problems write it, a string such as
"5 × 8 1/5"; the result is written "(k × w) + (k × f)". A mixed number's parts are the list [whole, fraction], each a
string, as the problems write a list of parts.
"""
import re as _re


def _distribute(k, parts):
    w, f = parts
    return f"({k} × {w}) + ({k} × {f})"


def _result(expr):
    m = _re.fullmatch(r"\s*(\d+)\s*×\s*(\d+)\s+(\d+/\d+)\s*", expr)
    if not m:
        raise ValueError(expr)
    return _distribute(int(m.group(1)), [m.group(2), m.group(3)])


RULES = {
    "distribute_over_mixed": {
        "result": {
            "words": "the whole number times the whole part, plus the whole number times the fraction part, written "
                     "(k × w) + (k × f)",
            "run": _result,
            "same": lambda v: _re.sub(r"\s+", "", v),
        },
        "distribute": {
            "words": "k times the whole part plus k times the fraction part, written (k × w) + (k × f)",
            "run": _distribute,
            "same": lambda v: _re.sub(r"\s+", "", v),
        },
    },
}
