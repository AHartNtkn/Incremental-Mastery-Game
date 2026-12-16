"""Grade 4: equation_true_fix_by_divide's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. An equation, and each side of it, is written as the problems write it
("5 × 3 3/4 = 15 + 3/4", "18 3/4"); whether it holds is true or false. Where it doesn't hold, the answer is false
together with a right-hand side that makes it hold (or several), in any order. A quotient and remainder are numbers.
The method works a side out as a fraction greater than 1 and turns it into a mixed number by dividing (a step of
divide) to compare the sides.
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


def _fix(result, left):
    """A right-hand side that makes the equation hold: written otherwise than the left side, equal to it."""
    return _value(result) == _value(left) and str(result).strip() != str(left).strip()


def _mixed(quotient, remainder, denominator):
    for v in (quotient, remainder, denominator):
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            raise ValueError(v)
    if not 0 <= remainder < denominator:
        raise ValueError(f"{remainder} is not a remainder of division by {denominator}")
    if remainder == 0:
        return quotient
    return f"{quotient} {remainder}/{denominator}" if quotient else f"{remainder}/{denominator}"


RULES = {
    "equation_true_fix_by_divide": {
        "result": {
            "words": "true if the two sides have the same value; if not, false, and a right-hand side that makes it "
                     "hold: an expression whose value is the left-hand side's",
            "check": _result,
        },
        "to_mixed": {
            "words": "a fraction greater than 1 written as a mixed number from its numerator's quotient and remainder "
                     "on division by its denominator: the quotient wholes and the remainder over the denominator",
            "run": _mixed,
            "same": lambda v: str(_value(v)),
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
