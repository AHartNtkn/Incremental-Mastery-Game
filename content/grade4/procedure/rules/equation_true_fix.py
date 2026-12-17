"""Grade 4: equation_true_fix's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. An equation, and each side of it, is written as the problems write it
("7/8 + 7/8 = 4 × 7/8", "7 1/3"); whether it holds is true or false. Where it doesn't hold, the answer is false
together with a right-hand side that makes it hold (or several), in any order.
"""
import re as _re
from fractions import Fraction as _F

_TOKEN = _re.compile(r"\s*(?:(\d[\d,]*)|([-+*/()]))")


def _tokens(e):
    s = str(e).replace("−", "-").replace("×", "*").replace("÷", "/").strip()
    out, i = [], 0
    while i < len(s):
        m = _TOKEN.match(s, i)
        if not m:
            raise ValueError(f"not an expression: {e!r}")
        out.append(int(m[1].replace(",", "")) if m[1] else m[2])
        i = m.end()
        while i < len(s) and s[i].isspace():
            i += 1
    return out


def _value(e):
    """The exact value of an expression as the problems write it: whole numbers, fractions "n/d", mixed numbers
    "w n/d", + − × ÷ and brackets."""
    if isinstance(e, bool):
        raise ValueError(e)
    if isinstance(e, int):
        return _F(e)
    ts, pos = _tokens(e), [0]

    def peek(k=0):
        return ts[pos[0] + k] if pos[0] + k < len(ts) else None

    def take():
        pos[0] += 1
        return ts[pos[0] - 1]

    def factor():
        t = take()
        if t == "(":
            v = expr()
            if take() != ")":
                raise ValueError(f"unbalanced brackets: {e!r}")
            return v
        if not isinstance(t, int):
            raise ValueError(f"not an expression: {e!r}")
        if isinstance(peek(), int):  # a mixed number: whole part, then numerator / denominator
            n = take()
            if take() != "/" or not isinstance(peek(), int):
                raise ValueError(f"not an expression: {e!r}")
            return t + _F(n, take())
        return _F(t)

    def term():
        v = factor()
        while peek() in ("*", "/"):
            v = v * factor() if take() == "*" else v / factor()
        return v

    def expr():
        v = term()
        while peek() in ("+", "-"):
            v = v + term() if take() == "+" else v - term()
        return v

    v = expr()
    if pos[0] != len(ts):
        raise ValueError(f"not an expression: {e!r}")
    return v


def _sides(eq):
    parts = str(eq).split("=")
    if len(parts) != 2:
        raise ValueError(f"not an equation: {eq!r}")
    return parts[0].strip(), parts[1].strip()


def _single(e):
    """Whether e is a single number: a whole number, a fraction or a mixed number."""
    return isinstance(e, int) and not isinstance(e, bool) or \
        bool(_re.fullmatch(r"\s*\d[\d,]*(?:\s+\d+\s*/\s*\d+|\s*/\s*\d+)?\s*", str(e)))


def _result(result, eq):
    """True if the equation holds; if not, false together with a right-hand side equal to the left (in any order)."""
    left, right = _sides(eq)
    if _value(left) == _value(right):
        return result is True
    if not isinstance(result, list) or [r for r in result if isinstance(r, bool)] != [False]:
        return False
    rest = [r for r in result if not isinstance(r, bool)]
    return bool(rest) and all(_value(r) == _value(left) for r in rest)


def _compare(left, right):
    return _value(left) == _value(right)


def _rewrite(result, side, other):
    """The side written in another form equal to it: a single number, or the other side's form."""
    return _value(result) == _value(side) and str(result).strip() != str(side).strip() and \
        (_single(result) or str(result).strip() == str(other).strip())


def _fix(result, left):
    """A right-hand side that makes the equation hold: written otherwise than the left side, equal to it."""
    return _value(result) == _value(left) and str(result).strip() != str(left).strip()


RULES = {
    "equation_true_fix": {
        "result": {
            "words": "true if the two sides have the same value; if not, false, and a right-hand side that makes it "
                     "hold: an expression whose value is the left-hand side's",
            "check": _result,
        },
        "rewrite_side": {
            "words": "one side of the equation written in another form with the same value, so that it can be "
                     "compared with the other side: a single number (whole number, fraction or mixed number), or the "
                     "other side's own form",
            "check": _rewrite,
        },
        "compare": {
            "words": "with the two sides in forms that can be compared: true if they have the same value, false if not",
            "run": _compare,
        },
        "fix": {
            "words": "a right-hand side that makes the equation hold: the left-hand side written another way with the "
                     "same value (a mixed number in it written as its whole part plus its fraction part)",
            "check": _fix,
        },
    },
}
