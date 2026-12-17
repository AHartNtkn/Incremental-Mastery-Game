"""Grade 4: relations_find's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Values are written the way the problems' givens are: an amount with
its unit as a string ("7 ft 2 in", "7 1/6 ft"), or a plain number where a given fixes the unit; a relation between
amounts is a statement, a string "B = 3 × A", in the names (single capital letters), amounts, whole numbers and
fractions, joined by +, −, ×, ÷ and brackets. The skill's own steps each write such a statement: the asked-for
expression (or a named amount) written another way, which follows from what the step works on.

Every expression here is a sum of whole-number (or fraction) multiples of the names and of amounts, so whether a
statement follows from others is a question of linear equations: it follows exactly where its equation is a
combination of theirs.
"""
import re as _re
from fractions import Fraction as _F

_FAMILIES = [
    {"mm": 1, "cm": 10, "m": 1000, "km": 1000000},
    {"in": 1, "ft": 12, "yd": 36, "mi": 63360},
    {"mg": 1, "g": 1000, "kg": 1000000},
    {"oz": 1, "lb": 16, "ton": 32000},
    {"mL": 1, "L": 1000},
    {"c": 8, "pt": 16, "qt": 32, "gal": 128},
    {"s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800},
    {"cent": 1, "dollar": 100},
]
_ALIASES = {"hr": "h", "sec": "s", "d": "day", "cents": "cent", "dollars": "dollar", "lbs": "lb"}


def _unit(u):
    """(family, size in the family's smallest unit)."""
    u = _ALIASES.get(u, u)
    for i, fam in enumerate(_FAMILIES):
        if u in fam:
            return i, fam[u]
    raise ValueError(f"unknown unit {u!r}")


_TOKEN = _re.compile(r"\s*(?:(\d+ \d+/\d+|\d+/\d+|\d[\d,]*)|([A-Za-z]+)|([-+−×÷()=*/]))")


def _tokens(s):
    out, i = [], 0
    s = s.strip()
    while i < len(s):
        m = _TOKEN.match(s, i)
        if not m or m.end() == i:
            raise ValueError(f"can't read {s!r}")
        i = m.end()
        if m[1]:
            out.append(("num", m[1]))
        elif m[2]:
            out.append(("word", m[2]))
        else:
            out.append(("op", {"-": "−", "*": "×", "/": "÷"}.get(m[3], m[3])))
    return out


def _number(t):
    t = t.replace(",", "")
    if " " in t:
        w, f = t.split(" ")
        return int(w) + _F(f)
    return _F(t)


class _Form:
    """A sum of multiples of names plus a constant; `amount` says whether it is an amount (names are amounts) or a
    pure number. family: the kind of unit its amounts are in."""

    def __init__(self, coef=None, const=_F(0), amount=False, family=None):
        self.coef = {k: v for k, v in (coef or {}).items() if v}
        self.const, self.amount, self.family = _F(const), amount, family

    def _join(self, other, sign):
        if self.amount != other.amount:
            raise ValueError("an amount and a pure number added")
        fam = self.family if other.family is None else other.family
        if self.family is not None and other.family is not None and self.family != other.family:
            raise ValueError("amounts of different kinds added")
        coef = dict(self.coef)
        for k, v in other.coef.items():
            coef[k] = coef.get(k, 0) + sign * v
        return _Form(coef, self.const + sign * other.const, self.amount, fam)

    def scale(self, k):
        return _Form({n: k * v for n, v in self.coef.items()}, k * self.const, self.amount, self.family)

    def pure(self):
        return not self.amount and not self.coef


class _Parser:
    def __init__(self, s):
        self.t, self.i = _tokens(s), 0

    def peek(self, k=0):
        return self.t[self.i + k] if self.i + k < len(self.t) else (None, None)

    def take(self):
        tok = self.peek()
        self.i += 1
        return tok

    def expr(self):
        f = self.term()
        while self.peek() in (("op", "+"), ("op", "−")):
            sign = 1 if self.take()[1] == "+" else -1
            f = f._join(self.term(), sign)
        return f

    def term(self):
        f = self.factor()
        while self.peek() in (("op", "×"), ("op", "÷")):
            op = self.take()[1]
            g = self.factor()
            if op == "×":
                if g.pure():
                    f = f.scale(g.const)
                elif f.pure():
                    f = g.scale(f.const)
                else:
                    raise ValueError("two amounts multiplied")
            else:
                if not g.pure() or g.const == 0:
                    raise ValueError("divided by something other than a number")
                f = f.scale(1 / g.const)
        return f

    def factor(self):
        kind, v = self.take()
        if kind == "op" and v == "(":
            f = self.expr()
            if self.take() != ("op", ")"):
                raise ValueError("unclosed bracket")
            return f
        if kind == "op" and v == "−":
            return self.factor().scale(-1)
        if kind == "num":
            n = _number(v)
            if self.peek()[0] != "word" or not self._is_unit(self.peek()[1]):
                return _Form(const=n)
            total, fam = _F(0), None
            while True:
                fu, size = _unit(self.take()[1])
                if fam is not None and fu != fam:
                    raise ValueError("one amount in units of different kinds")
                fam, total = fu, total + n * size
                if self.peek()[0] == "num" and self.peek(1)[0] == "word" and self._is_unit(self.peek(1)[1]):
                    n = _number(self.take()[1])
                    continue
                return _Form(const=total, amount=True, family=fam)
        if kind == "word" and _re.fullmatch(r"[A-Z]", v):
            return _Form({v: _F(1)}, amount=True)
        raise ValueError(f"can't read {v!r}")

    @staticmethod
    def _is_unit(w):
        try:
            _unit(w)
            return True
        except ValueError:
            return False

    def done(self):
        if self.i != len(self.t):
            raise ValueError("more after the end")


def _form(s):
    p = _Parser(s)
    f = p.expr()
    p.done()
    return f


def _equation(s):
    """A statement "left = right" as the form left − right, which is 0."""
    if not isinstance(s, str) or s.count("=") != 1:
        raise ValueError(f"not one statement: {s!r}")
    left, right = s.split("=")
    return _form(left)._join(_form(right), -1)


def _known(expr, amount):
    f = _form(expr)._join(_form(amount), -1)
    if not _form(amount).amount or _form(amount).coef:
        raise ValueError(f"not an amount: {amount!r}")
    return f


def _reduce(rows, f):
    """f less the combination of rows (each kept with a leading name or constant) that clears what it can."""
    vec = dict(f.coef)
    vec[None] = f.const
    for lead, row in rows:
        if vec.get(lead):
            k = vec[lead] / row[lead]
            for n, v in row.items():
                vec[n] = vec.get(n, 0) - k * v
    return {n: v for n, v in vec.items() if v}


def _system(eqs):
    rows = []
    for f in eqs:
        vec = _reduce(rows, f)
        if not vec:
            continue
        lead = sorted((n for n in vec if n is not None), key=str)[0] if any(n is not None for n in vec) else None
        if lead is None:
            raise ValueError("the statements contradict each other")
        new = []
        for l2, r2 in rows:  # keep every row clear of the new leading name
            if r2.get(lead):
                k = r2[lead] / vec[lead]
                r2 = {n: r2.get(n, 0) - k * vec.get(n, 0) for n in set(r2) | set(vec)}
                r2 = {n: v for n, v in r2.items() if v}
            new.append((l2, r2))
        rows = new + [(lead, vec)]
    return rows


def _follows(statement, eqs):
    return not _reduce(_system(eqs), _equation(statement))


def _eqs(relations=None, given=None, facts=None, known=None):
    eqs = []
    for name, amount in (given or {}).items():
        eqs.append(_known(name, amount))
    for s in list(relations or []) + list(facts or []):
        eqs.append(_equation(s))
    for expr, amount in (known or {}).items():
        eqs.append(_known(expr, amount))
    return eqs


def _relate(result, relations=None, given=None, facts=None, amounts=None, **known):
    """The step's statement follows from the relations, the given amounts, the earlier statements and the earlier
    amounts it works on (an amount found for an expression is given under that expression); an amount the step only
    rewrites ("amounts") adds nothing to follow from. A statement that says nothing (the same on both sides as
    written) is not a step."""
    left, right = (x.strip() for x in result.split("=")) if isinstance(result, str) and "=" in result else (None, None)
    if left is None or left == right:
        return False
    return _follows(result, _eqs(relations, given, facts, known))


def _find(result, **kw):
    """relations_find's own step: an amount found, for a name, for the expression or for an amount written another
    way: the right side holds amounts only, no names; and it follows as _relate says."""
    if not isinstance(result, str) or result.count("=") != 1 or _form(result.split("=")[1]).coef:
        return False
    return _relate(result, **kw)


def _value(given, relations, find):
    rows = _system(_eqs(relations, given))
    rest = _reduce(rows, _form(find))
    if any(n is not None for n in rest):
        raise ValueError("the relations don't fix the expression")
    return rest.get(None, _F(0))


def _parts(s):
    """An amount written in units: [(number, unit), ...]."""
    toks = _tokens(s)
    if len(toks) % 2 or not toks:
        raise ValueError(s)
    out = []
    for i in range(0, len(toks), 2):
        if toks[i][0] != "num" or toks[i + 1][0] != "word":
            raise ValueError(s)
        out.append((_number(toks[i][1]), toks[i + 1][1]))
    return out


def _answer_ok(result, given, relations, find, unit):
    """The value of the expression, written in the unit asked for: one unit (a plain number, or that number with
    the unit's name); two units ("lb oz": in the larger and the smaller, the smaller part less than one of the
    larger, as a string or as [larger, smaller]); "any": in any one or two units of the kind."""
    want = _value(given, relations, find)
    if isinstance(result, str) and "=" in result:
        result = result.rsplit("=", 1)[1].strip()
    asked = unit.split()
    if unit == "any":
        if not isinstance(result, str):
            return False
        parts = _parts(result)
        fam = {_unit(u)[0] for _, u in parts}
        if len(fam) != 1 or len(parts) > 2:
            return False
        if len(parts) == 2 and not (_unit(parts[0][1])[1] > _unit(parts[1][1])[1] and
                                    parts[1][0] < _F(_unit(parts[0][1])[1], _unit(parts[1][1])[1])):
            return False
        return sum(n * _unit(u)[1] for n, u in parts) == want
    sizes = [_unit(u)[1] for u in asked]
    if len(asked) == 1:
        if isinstance(result, str):
            parts = _parts(result)
            if len(parts) != 1 or _unit(parts[0][1]) != _unit(asked[0]):
                return False
            result = parts[0][0]
        elif isinstance(result, bool) or not isinstance(result, int):
            return False
        return _F(result) * sizes[0] == want
    if len(asked) == 2:
        if isinstance(result, list):
            if len(result) != 2:
                return False
            nums = [_F(x) for x in result]
        else:
            parts = _parts(result)
            byunit = {_unit(u): n for n, u in parts}
            if not set(byunit) <= {_unit(u) for u in asked} or len(byunit) != len(parts):
                return False
            nums = [byunit.get(_unit(u), _F(0)) for u in asked]
        if nums[1] < 0 or nums[1] >= _F(sizes[0], sizes[1]) or nums[0].denominator != 1:
            return False
        return nums[0] * sizes[0] + nums[1] * sizes[1] == want
    return False


RULES = {
    "relations_find": {
        "result": {
            "words": "the value of the expression, every named amount in it found from the given amounts and the "
                     "relations, written in the unit asked for (in two units: the larger and the smaller, the "
                     "smaller part less than one of the larger; any unit: in one unit, or in two that way)",
            "check": _answer_ok,
        },
        "find": {
            "words": "the amount of a defined name, or of the asked-for expression, or an amount already found written "
                     "in other units, as a statement \"left = right\" whose right side holds amounts only (the given "
                     "amounts and amounts already found put in for names, worked out or not); it must follow from the "
                     "relations, the given amounts and what earlier steps found",
            "check": _find,
        },
    },
}
