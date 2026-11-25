"""Grade 4: the registered productions (the published signature, note 15 §7.10 item 3).

Every step of a stored worked solution applies exactly one of these
(§7.16 rule 12). A production is keyed by its role, the sorts of its
inputs and the sort of its result; values enter a key only through a
declared finite class (the place of a digit, the option a decision picks).
A decision is keyed by its goal and the option it picks (§7.15 item 13), so
each picked option is its own production; its `run` computes the option
the feature settles, so a wrong pick fails the step check.

Base (note 43): exactly the operations a gesture performs directly. Here
that is moving a value, unchanged, to another place on the display
(`copy`) and placing results in the answer slots (`ans.state`). Every
other production needs an instructional account.
"""
from fractions import Fraction as _F

def _int(*xs):
    return all(isinstance(x, int) and not isinstance(x, bool) for x in xs)

def _digit(*xs):
    return _int(*xs) and all(0 <= x <= 9 for x in xs)

def _pow10(p):
    return _int(p) and p in (10, 100, 1000, 10000, 100000, 1000000)

def _split(n):
    return [int(c) for c in reversed(str(n))]

def _dec_h(s):
    """'0.45' -> 45 hundredths; '0.4' -> 40; '1.25' -> 125."""
    w, _, f = str(s).partition(".")
    f = (f + "00")[:2]
    return int(w or 0) * 100 + int(f)

def _dec_w(n, d):
    if d == 10:
        return f"{n // 10}.{n % 10}"
    return f"{n // 100}.{n % 100:02d}"

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def _words999(n):
    """The name of 1..999 (used to state problems and to check readings)."""
    out = []
    if n >= 100:
        out.append(_ONES[n // 100] + " hundred")
        n %= 100
    if n >= 20:
        out.append(_TENS[n // 10] + ("-" + _ONES[n % 10] if n % 10 else ""))
    elif n:
        out.append(_ONES[n])
    return " ".join(out)

def _words(n):
    th, rest = divmod(n, 1000)
    if th and rest:
        return f"{_words999(th)} thousand, {_words999(rest)}"
    return f"{_words999(th)} thousand" if th else _words999(rest)

def _read999(w):
    """'eight hundred one' -> 801; None when it is not the name of 1..999."""
    total, hund = 0, 0
    parts = w.replace("-", " ").split()
    i = 0
    if len(parts) >= 2 and parts[1] == "hundred" and parts[0] in _ONES[1:10]:
        hund = _ONES.index(parts[0]) * 100
        i = 2
    for x in parts[i:]:
        if x in _TENS[2:]:
            total += _TENS.index(x) * 10
        elif x in _ONES:
            total += _ONES.index(x)
        else:
            return None
    n = hund + total
    return n if 1 <= n <= 999 and _words999(n) == w else None

def _periods(w):
    th, sep, rest = w.partition(" thousand")
    if not sep:
        return ["", w]
    return [th, rest.lstrip(", ").strip()]

def _fits(cards, prefix, lo, hi):
    """Can the remaining cards complete the prefix to a number in [lo, hi]?"""
    import itertools
    left = list(cards)
    for d in prefix:
        if d not in left:
            return False
        left.remove(d)
    return any(lo <= int("".join(map(str, list(prefix) + list(p)))) <= hi for p in itertools.permutations(left))

def _card_pick(v, greatest):
    cards, prefix, lo, hi = v[0], list(v[1:-2]), v[-2], v[-1]
    left = list(cards)
    for d in prefix:
        left.remove(d)
    ok = sorted({c for c in left if (prefix or c != 0) and _fits(cards, prefix + [c], lo, hi)})
    return (ok[-1] if greatest else ok[0]) if ok else None

def _from_words(w):
    th, rest = _periods(w)
    return (_read999(th) * 1000 if th else 0) + (_read999(rest) if rest else 0)

def _disjoint(vals):
    seen = set()
    for v in vals:
        if not _int(v) or v < 0:
            return False
        for i, c in enumerate(reversed(str(v))):
            if c != "0":
                if i in seen:
                    return False
                seen.add(i)
    return True

def _term(k):
    return dict(role="execute", arity=1, run=lambda v: v[0] * 10 ** k, in_bounds=lambda v: _digit(v[0]))

def _decision(fn, picks, arity, bounds=None):
    d = dict(role="choose", arity=arity, run=fn, picks=picks)
    if bounds:
        d["in_bounds"] = bounds
    return d

OPS = {  # the operation a story relation calls for (goal: find the unknown)
    "equal_groups_total": "×", "share_equally": "÷", "how_many_groups": "÷",
    "join": "+", "take_away": "−", "times_as_many": "×", "area": "×", "perimeter": "+",
}

def _op(tag_pick):
    tag, pick = tag_pick
    return _decision(lambda v: OPS.get(v[0]), pick, 1, lambda v: v[0] == tag)

PRODUCTIONS = {
    # ---- base: gesture transports (note 43)
    "copy": dict(role="execute", arity=1, run=lambda v: v[0], gesture="drag a value to a place"),
    "ans.state": dict(role="execute", arity=None, run=lambda v: list(v), gesture="drag values into the answer slots"),

    # ---- place value
    "pv.split": dict(role="execute", arity=1, run=lambda v: _split(v[0]),
                     in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999_999),
    "pv.compose": dict(role="execute", arity=None, run=lambda v: int("".join(str(d) for d in v)),
                       in_bounds=lambda v: 1 <= len(v) <= 7 and _digit(*v)),
    "pv.term_tens": _term(1), "pv.term_hundreds": _term(2), "pv.term_thousands": _term(3),
    "pv.term_ten_thousands": _term(4), "pv.term_hundred_thousands": _term(5),
    "pv.combine": dict(role="execute", arity=None, run=lambda v: sum(v), in_bounds=lambda v: len(v) >= 2 and _disjoint(v)),
    "pv.times10": dict(role="execute", arity=1, run=lambda v: v[0] * 10, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 99_999),
    "pv.times_pow10": dict(role="execute", arity=2, run=lambda v: v[0] * v[1],
                           in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999 and _pow10(v[1])),
    "pv.units_value": dict(role="execute", arity=2, run=lambda v: v[0] * v[1],
                           in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 99 and (v[1] == 1 or _pow10(v[1]))),
    "name.periods": dict(role="execute", arity=1, run=lambda v: _periods(v[0]), in_bounds=lambda v: isinstance(v[0], str)),
    "name.read": dict(role="execute", arity=1, run=lambda v: _read999(v[0]), in_bounds=lambda v: isinstance(v[0], str) and _read999(v[0]) is not None),
    "pv.units_in": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                        in_bounds=lambda v: _int(v[0]) and _pow10(v[1]) and v[0] % v[1] == 0),
    "pv.place_ratio": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                           in_bounds=lambda v: _int(*v) and v[1] > 0 and v[0] % v[1] == 0 and _pow10(v[0] // v[1])
                           and str(v[0]).rstrip("0") == str(v[1]).rstrip("0")),
    "pv.ones": dict(role="execute", arity=1, run=lambda v: v[0] % 10, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 99),
    "pv.tens": dict(role="execute", arity=1, run=lambda v: v[0] // 10, in_bounds=lambda v: _int(v[0]) and 10 <= v[0] <= 99),
    "pv.add_ten": dict(role="execute", arity=1, run=lambda v: v[0] + 10, in_bounds=lambda v: _digit(v[0])),

    # ---- comparing
    "cmp.digits": dict(role="infer", arity=2, run=lambda v: "<" if v[0] < v[1] else ">" if v[0] > v[1] else "=",
                       in_bounds=lambda v: _digit(*v)),
    "cmp.whole": dict(role="infer", arity=2, run=lambda v: "<" if v[0] < v[1] else ">" if v[0] > v[1] else "=",
                      in_bounds=lambda v: _int(*v) and all(0 <= x <= 1000 for x in v)),
    "test.relation": dict(role="infer", arity=2, run=lambda v: v[0] == v[1],
                          in_bounds=lambda v: all(x in ("<", ">", "=") for x in v)),
    "test.equal": dict(role="infer", arity=2, run=lambda v: v[0] == v[1]),
    "logic.and": dict(role="infer", arity=2, run=lambda v: bool(v[0] and v[1]), in_bounds=lambda v: all(isinstance(x, bool) for x in v)),
    "logic.and_not": dict(role="infer", arity=2, run=lambda v: bool(v[0] and not v[1]), in_bounds=lambda v: all(isinstance(x, bool) for x in v)),

    # ---- facts and small computations
    "add.w100": dict(role="execute", arity=2, run=lambda v: v[0] + v[1], in_bounds=lambda v: _int(*v) and min(v) >= 0 and sum(v) <= 100),
    "sub.w100": dict(role="execute", arity=2, run=lambda v: v[0] - v[1], in_bounds=lambda v: _int(*v) and 0 <= v[1] <= v[0] <= 100),
    "mul.fact": dict(role="execute", arity=2, run=lambda v: v[0] * v[1], in_bounds=lambda v: _digit(*v)),
    "div.w100": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                     in_bounds=lambda v: _int(*v) and 1 <= v[1] <= 12 and 0 <= v[0] <= 100 and v[0] % v[1] == 0),
    "div.qdigit": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                       in_bounds=lambda v: _int(*v) and 1 <= v[1] <= 9 and 0 <= v[0] < 10 * v[1]),
    "mul.double": dict(role="execute", arity=1, run=lambda v: 2 * v[0], in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 50),
    "pv.div10": dict(role="execute", arity=1, run=lambda v: v[0] // 10, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 990 and v[0] % 10 == 0),
    "cnt.next": dict(role="execute", arity=1, run=lambda v: v[0] + 1, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999_998),
    "cnt.prev": dict(role="execute", arity=1, run=lambda v: v[0] - 1, in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 9_999_999),
    "cnt.true": dict(role="execute", arity=None, run=lambda v: sum(1 for x in v if x is True), in_bounds=lambda v: all(isinstance(x, bool) for x in v)),
    "cnt.items": dict(role="execute", arity=1, run=lambda v: len(v[0]), in_bounds=lambda v: isinstance(v[0], list) and len(v[0]) <= 12),
    "test.is_equal": dict(role="infer", arity=1, run=lambda v: v[0] == "=", in_bounds=lambda v: v[0] in ("<", ">", "=")),
    "test.is_greater": dict(role="infer", arity=1, run=lambda v: v[0] == ">", in_bounds=lambda v: v[0] in ("<", ">", "=")),
    "test.is_less": dict(role="infer", arity=1, run=lambda v: v[0] == "<", in_bounds=lambda v: v[0] in ("<", ">", "=")),
    "fac.one": dict(role="execute", arity=1, run=lambda v: [1, v[0]], in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100),
    "fac.decide_try": _decision(lambda v: "try it" if v[0] * v[0] <= v[1] else "stop", "try it", 2, lambda v: _int(*v) and 1 <= v[0] <= 11 and 1 <= v[1] <= 100),
    "fac.decide_stop": _decision(lambda v: "try it" if v[0] * v[0] <= v[1] else "stop", "stop", 2, lambda v: _int(*v) and 1 <= v[0] <= 11 and 1 <= v[1] <= 100),
    "fac.is_prime": dict(role="recognize", arity=1, run=lambda v: len(v[0]) == 2, in_bounds=lambda v: isinstance(v[0], list)),
    "test.divides": dict(role="infer", arity=2, run=lambda v: v[0] % v[1] == 0,
                         in_bounds=lambda v: _int(*v) and 1 <= v[1] <= 12 and 0 <= v[0] <= 100),

    # ---- column algorithms: regrouping
    "sub.lend": dict(role="execute", arity=1, run=lambda v: v[0] - 1, in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 10),
    "sub.decide_regroup": _decision(lambda v: "regroup" if v[0] < v[1] else "no regroup", "regroup", 2, lambda v: _int(*v) and 0 <= v[0] <= 10 and _digit(v[1])),
    "sub.decide_no_regroup": _decision(lambda v: "regroup" if v[0] < v[1] else "no regroup", "no regroup", 2, lambda v: _int(*v) and 0 <= v[0] <= 10 and _digit(v[1])),
    "div.decide_take_next": _decision(lambda v: "take the next digit too" if v[0] < v[1] else "divide", "take the next digit too", 2, lambda v: _int(*v) and v[1] >= 1),
    "div.decide_divide": _decision(lambda v: "take the next digit too" if v[0] < v[1] else "divide", "divide", 2, lambda v: _int(*v) and v[1] >= 1),

    # ---- rounding
    "rnd.decide_up": _decision(lambda v: "round up" if v[0] >= 5 else "round down", "round up", 1, lambda v: _digit(v[0])),
    "rnd.decide_down": _decision(lambda v: "round up" if v[0] >= 5 else "round down", "round down", 1, lambda v: _digit(v[0])),
    "rnd.down": dict(role="execute", arity=2, run=lambda v: v[0] - v[0] % v[1], in_bounds=lambda v: _int(v[0]) and _pow10(v[1])),
    "rnd.up": dict(role="execute", arity=2, run=lambda v: v[0] - v[0] % v[1] + v[1], in_bounds=lambda v: _int(v[0]) and _pow10(v[1])),
    "card.greatest": dict(role="execute", arity=None, run=lambda v: _card_pick(v, True),
                          in_bounds=lambda v: len(v) >= 3 and isinstance(v[0], list) and _digit(*v[0]) and _card_pick(v, True) is not None),
    "card.least": dict(role="execute", arity=None, run=lambda v: _card_pick(v, False),
                       in_bounds=lambda v: len(v) >= 3 and isinstance(v[0], list) and _digit(*v[0]) and _card_pick(v, False) is not None),
    "rnd.lowest": dict(role="execute", arity=2, run=lambda v: v[0] - v[1] // 2, in_bounds=lambda v: _int(v[0]) and _pow10(v[1]) and v[0] % v[1] == 0 and v[0] >= v[1]),
    "rnd.highest": dict(role="execute", arity=2, run=lambda v: v[0] + v[1] // 2 - 1, in_bounds=lambda v: _int(v[0]) and _pow10(v[1]) and v[0] % v[1] == 0),

    # ---- remainders in context
    "rem.decide_round_up": _decision(lambda v: "one more for what is left" if v[0] == "all_must_fit" else "drop what is left", "one more for what is left", 1),
    "rem.decide_drop": _decision(lambda v: "one more for what is left" if v[0] == "all_must_fit" else "drop what is left", "drop what is left", 1),
    "rem.one_more": dict(role="execute", arity=1, run=lambda v: v[0] + 1, in_bounds=lambda v: _int(v[0]) and v[0] >= 0),

    # ---- fractions
    "frac.decide_scale_one": _decision(lambda v: "scale one fraction" if (v[1] % v[0] == 0 or v[0] % v[1] == 0) else "use the product of the denominators", "scale one fraction", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.decide_scale_both": _decision(lambda v: "scale one fraction" if (v[1] % v[0] == 0 or v[0] % v[1] == 0) else "use the product of the denominators", "use the product of the denominators", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.whole_as": dict(role="execute", arity=1, run=lambda v: [v[0], v[0]], in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100),
    "mix.decide_trade": _decision(lambda v: "trade a whole" if v[0] < v[1] else "subtract as is", "trade a whole", 2, lambda v: _int(*v)),
    "mix.decide_no_trade": _decision(lambda v: "trade a whole" if v[0] < v[1] else "subtract as is", "subtract as is", 2, lambda v: _int(*v)),
    "mix.trade_whole": dict(role="execute", arity=3, run=lambda v: [v[0] - 1, v[1] + v[2], v[2]], in_bounds=lambda v: _int(*v) and v[0] >= 1 and v[1] + v[2] <= 100),
    "mix.decide_make_whole": _decision(lambda v: "make a whole" if v[0] >= v[1] else "keep the fraction", "make a whole", 2, lambda v: _int(*v) and v[1] >= 1),
    "mix.decide_keep": _decision(lambda v: "make a whole" if v[0] >= v[1] else "keep the fraction", "keep the fraction", 2, lambda v: _int(*v) and v[1] >= 1),
    "mix.carry_whole": dict(role="execute", arity=3, run=lambda v: [v[0] + 1, v[1] - v[2], v[2]], in_bounds=lambda v: _int(*v) and v[2] >= 1 and v[2] <= v[1] < 2 * v[2]),
    "frac.decide_vs_half_more": _decision(lambda v: ">" if v[0] > v[1] else "<" if v[0] < v[1] else "=", ">", 2, lambda v: _int(*v)),
    "frac.decide_vs_half_less": _decision(lambda v: ">" if v[0] > v[1] else "<" if v[0] < v[1] else "=", "<", 2, lambda v: _int(*v)),
    "frac.via_benchmark": dict(role="infer", arity=2, run=lambda v: ">" if (v[0], v[1]) == (">", "<") else "<" if (v[0], v[1]) == ("<", ">") else None,
                               in_bounds=lambda v: {v[0], v[1]} == {"<", ">"}),

    # ---- decimals
    "dec.hundredths": dict(role="execute", arity=1, run=lambda v: _dec_h(v[0]), in_bounds=lambda v: isinstance(v[0], str) and len(str(v[0]).partition(".")[2]) <= 2),
    "dec.write": dict(role="execute", arity=2, run=lambda v: _dec_w(v[0], v[1]),
                      in_bounds=lambda v: _int(*v) and v[1] in (10, 100) and 0 <= v[0] <= 999),

    # ---- measurement
    "unit.factor": dict(role="execute", arity=2, run=lambda v: {("L", "mL"): 1000, ("kg", "g"): 1000, ("km", "m"): 1000, ("m", "cm"): 100,
                                                               ("cm", "mm"): 10, ("h", "min"): 60, ("min", "s"): 60, ("ft", "in"): 12, ("yd", "ft"): 3,
                                                               ("lb", "oz"): 16}.get((v[0], v[1]))),
    "unit.compare": dict(role="infer", arity=2, run=lambda v: (lambda a, b: "<" if a < b else ">" if a > b else "=")(*[{"mm": 1, "cm": 10, "m": 1000, "km": 1_000_000}[u] for u in v]),
                         in_bounds=lambda v: all(u in ("mm", "cm", "m", "km") for u in v)),
    "ang.decide_inner": _decision(lambda v: "inner scale" if v[0] == 0 else "outer scale", "inner scale", 1, lambda v: v[0] in (0, 180)),
    "ang.decide_outer": _decision(lambda v: "inner scale" if v[0] == 0 else "outer scale", "outer scale", 1, lambda v: v[0] in (0, 180)),
    "ang.read_scale": dict(role="execute", arity=2, run=lambda v: v[0] if v[1] == "inner scale" else 180 - v[0],
                           in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 180 and v[1] in ("inner scale", "outer scale")),
    "ang.circle_fraction": dict(role="execute", arity=1, run=lambda v: [v[0], 360], in_bounds=lambda v: _int(v[0]) and 0 < v[0] <= 360),
    "ang.turn_degrees": dict(role="execute", arity=2, run=lambda v: 360 * v[0] // v[1], in_bounds=lambda v: _int(*v) and v[1] in (2, 3, 4, 6, 8, 12) and 0 < v[0] <= v[1]),
    "ang.count_degrees": dict(role="recognize", arity=1, run=lambda v: v[0], in_bounds=lambda v: _int(v[0]) and 0 < v[0] <= 360),
    "ang.is_straight": dict(role="recognize", arity=2, run=lambda v: abs(v[0] - v[1]) == 180, in_bounds=lambda v: _int(*v)),
    "geo.side_count": dict(role="recognize", arity=1, run=lambda v: {"triangle": 3, "square": 4, "rectangle": 4}.get(v[0]),
                           in_bounds=lambda v: v[0] in ("triangle", "square", "rectangle")),
    "geo.name_angle": dict(role="recognize", arity=2, run=lambda v: "angle" if (v[0] == 2 and v[1] is True) else "not an angle"),

    # ---- equations
    "eq.write": dict(role="execute", arity=3, run=lambda v: f"{v[0]} {v[1]} {v[2]} = ?", in_bounds=lambda v: v[1] in ("+", "−", "×", "÷")),
}

# operation choices, one production per (goal, option picked) (§7.15 item 13)
for _tag, _sym in OPS.items():
    PRODUCTIONS[f"op.{_tag}"] = _op((_tag, _sym))

BASE = {"copy", "ans.state"}
READERS = set()


# ---- checkers ✓, one per family (each recomputes the answer from the givens)
def _rel(a, b):
    return "<" if a < b else ">" if a > b else "="

def _mixed(n, d):
    """n/d as a mixed number with the same parts (grade 4 does not require lowest terms)."""
    return [n // d, n % d, d]

def _factors(n):
    return [k for k in range(1, n + 1) if n % k == 0]

def _round(n, u):
    return (n + u // 2) // u * u

def _expanded(n):
    return [int(c) * 10 ** i for i, c in reversed(list(enumerate(reversed(str(n))))) if c != "0"]

CHECKERS = {
    "sum": lambda g, p, r: r == g["a"] + g["b"],
    "difference": lambda g, p, r: r == g["a"] - g["b"],
    "missing_addend": lambda g, p, r: r == g["s"] - g["a"],
    "product": lambda g, p, r: r == g["a"] * g["b"],
    "partial_product": lambda g, p, r: r == g["x"] * g["y"],
    "product_test": lambda g, p, r: r == (g["a"] * g["b"] == g["c"]),
    "quotient_remainder": lambda g, p, r: r == [g["a"] // g["b"], g["a"] % g["b"]],
    "quotient_exact": lambda g, p, r: r == g["a"] // g["b"] and g["a"] % g["b"] == 0,
    "remainder_in_context": lambda g, p, r: r == (g["a"] // g["b"] + (1 if g["context"] == "all_must_fit" and g["a"] % g["b"] else 0)),
    "rounded": lambda g, p, r: r == _round(g["n"], g["unit"]),
    "round_test": lambda g, p, r: r == (_round(g["n"], g["unit"]) == g["target"]),
    "expanded": lambda g, p, r: r == _expanded(g["n"]),
    "relation_test": lambda g, p, r: r == (_rel(g["a"], g["b"]) == g["op"]),
    "ascending": lambda g, p, r: r == sorted([g["a"], g["b"], g["c"], g["d"]]),
    "forms_compare": lambda g, p, r: r == [_expanded(g["a"]), _expanded(g["b"]), _rel(g["a"], g["b"])],
    "digit_ratio": lambda g, p, r: r == 10 ** (str(g["b"])[::-1].index(str(g["digit"])) - str(g["a"])[::-1].index(str(g["digit"]))),
    "digit_ratio_test": lambda g, p, r: r == (10 ** (str(g["b"])[::-1].index(str(g["digit"])) - str(g["a"])[::-1].index(str(g["digit"]))) == g["ratio"]),
    "regroup_units": lambda g, p, r: r == g["count"] * g["from_unit"] // g["to_unit"],
    "from_units": lambda g, p, r: r == g["c1"] * g["u1"] + g["c2"] * g["u2"],
    "factors": lambda g, p, r: r == _factors(g["n"]),
    "factor_test": lambda g, p, r: r == (g["n"] % g["k"] == 0),
    "multiple_factor_test": lambda g, p, r: r == ((g["m"] % g["of"] == 0) and ((g["b"] % g["m"] == 0) == g["factor"])),
    "prime_test": lambda g, p, r: r == (len(_factors(g["n"])) == 2),
    "equiv_numerator": lambda g, p, r: r == [g["a_n"] * g["D"] // g["a_d"], g["D"]],
    "equiv_denominator": lambda g, p, r: r == [g["c_n"], g["a_d"] * g["c_n"] // g["a_n"]],
    "equiv_test": lambda g, p, r: r == (_F(g["a_n"], g["a_d"]) == _F(g["c_n"], g["c_d"])),
    "frac_relation": lambda g, p, r: r == _rel(_F(g["a_n"], g["a_d"]), _F(g["c_n"], g["c_d"])),
    "frac_relation_test": lambda g, p, r: r == (_rel(_F(g["a_n"], g["a_d"]), _F(g["c_n"], g["c_d"])) == g["op"]),
    "between_test": lambda g, p, r: r == (_F(g["lo_w"] * g["d"] + g["lo_n"], g["d"]) < _F(g["m_w"] * g["d"] + g["m_n"], g["d"]) < _F(g["hi_w"] * g["d"] + g["hi_n"], g["d"])),
    "like_sum": lambda g, p, r: r == [sum(g["nums"]), g["d"]],
    "like_difference": lambda g, p, r: r == [g["a_n"] - g["c_n"], g["d"]],
    "from_whole": lambda g, p, r: r == [g["d"] - sum(g["nums"]), g["d"]],
    "sum_test": lambda g, p, r: r == (sum(g["nums"]) == g["t_n"]),
    "mixed_sum": lambda g, p, r: r == [g["w1"] + g["w2"] + (g["n1"] + g["n2"]) // g["d"], (g["n1"] + g["n2"]) % g["d"], g["d"]],
    "mixed_difference": lambda g, p, r: r == [*divmod(g["w1"] * g["d"] + g["n1"] - g["w2"] * g["d"] - g["n2"], g["d"]), g["d"]],
    "mixed_missing": lambda g, p, r: _F(r[0] * r[2] + r[1], r[2]) == _F(g["w2"] * g["d"] + g["n2"] - g["w1"] * g["d"] - g["n1"], g["d"]) and r[2] == g["d"],
    "mixed_from_model": lambda g, p, r: r == [sum(1 for s in g["shaded"] if s == g["parts"]), sum(s for s in g["shaded"] if s != g["parts"]), g["parts"]],
    "whole_times": lambda g, p, r: r == [g["k"] * g["a_n"], g["a_d"]],
    "whole_times_mixed": lambda g, p, r: r == _mixed(g["k"] * g["a_n"], g["a_d"]),
    "whole_times_test": lambda g, p, r: r == (g["k"] * _F(g["a_n"], g["a_d"]) == g["m"] * _F(g["c_n"], g["c_d"])),
    "model_product": lambda g, p, r: r == [len(g["shaded"]), g["shaded"][0], g["parts"]],
    "sum_times": lambda g, p, r: r == _mixed(g["days"] * sum(g["nums"]), g["d"]),
    "th_sum": lambda g, p, r: r == 10 * g["a"] + g["b"],
    "th_missing_tenths": lambda g, p, r: r == (g["t"] - g["b"]) // 10,
    "decimal": lambda g, p, r: r == _dec_w(g["n"], g["d"]),
    "decimal_test": lambda g, p, r: r == (_F(_dec_h(g["x"]), 100) == _F(g["n"], g["d"])),
    "dec_relation": lambda g, p, r: r == _rel(_dec_h(g["x"]), _dec_h(g["y"])),
    "dec_relation_test": lambda g, p, r: r == (_rel(_dec_h(g["x"]), _dec_h(g["y"])) == g["op"]),
    "tick": lambda g, p, r: r == (_dec_h(g["x"]) - _dec_h(g["start"])) // g["step"],
    "converted": lambda g, p, r: r == g["q"] * {("L", "mL"): 1000, ("kg", "g"): 1000, ("km", "m"): 1000, ("m", "cm"): 100, ("cm", "mm"): 10, ("h", "min"): 60}[(g["from"], g["to"])] + g.get("extra", 0),
    "units_ascending": lambda g, p, r: r == sorted(g["units"], key=lambda u: {"mm": 1, "cm": 10, "m": 1000, "km": 1_000_000}[u]),
    "area": lambda g, p, r: r == g["l"] * g["w"],
    "perimeter": lambda g, p, r: r == 2 * (g["l"] + g["w"]),
    "side_from_area": lambda g, p, r: r == g["A"] // g["l"],
    "square_side": lambda g, p, r: r == g["P"] // 4,
    "area_perimeter": lambda g, p, r: r == [g["l"] * g["w"], 2 * (g["l"] + g["w"])],
    "larger_perimeter": lambda g, p, r: r == [2 * (g["A1"] // g["s1"] + g["s1"]), 2 * (g["A2"] // g["s2"] + g["s2"]),
                                              _rel(2 * (g["A1"] // g["s1"] + g["s1"]), 2 * (g["A2"] // g["s2"] + g["s2"]))],
    "angle_missing": lambda g, p, r: r == g["whole"] - sum(g["known"]),
    "angle_sum": lambda g, p, r: r == sum(g["parts"]),
    "angle_measure": lambda g, p, r: r == (g["ray"] if g["base"] == 0 else 180 - g["ray"]),
    "circle_fraction": lambda g, p, r: r == [g["deg"], 360],
    "turn_degrees": lambda g, p, r: r == 360 * g["n"] // g["d"],
    "count_degrees": lambda g, p, r: r == g["n"],
    "straight_test": lambda g, p, r: r == (abs(g["dir1"] - g["dir2"]) == 180),
    "figure_name": lambda g, p, r: r == "angle",
    "quotient": lambda g, p, r: r == g["a"] // g["b"] and g["a"] % g["b"] == 0,
    "from_words": lambda g, p, r: r == _from_words(g["words"]) and _words(r) == g["words"],
    "words_relation_test": lambda g, p, r: r == (_rel(_from_words(g["words"]), g["b"]) == g["op"]),
    "expanded_words_test": lambda g, p, r: r == (sum(c * u for c, u in zip(g["coefs"], g["units"])) == _from_words(g["words"])),
    "other_rectangle": lambda g, p, r: isinstance(r, list) and len(r) == 2 and r[0] * r[1] == g["A"] and sorted(r) != sorted([g["l"], g["A"] // g["l"]]),
    "dec_between": lambda g, p, r: _dec_h(g["x"]) < _dec_h(r) < _dec_h(g["y"]),
    "dec_less": lambda g, p, r: 0 < _dec_h(r) < _dec_h(g["x"]),
    "dec_closest": lambda g, p, r: r in g["cands"] and all(abs(_dec_h(r) - _dec_h(g["x"])) <= abs(_dec_h(c) - _dec_h(g["x"])) for c in g["cands"]),
    "estimate_total": lambda g, p, r: r == sum(_round(n, g["unit"]) for n in g["nums"]),
    "scale_read": lambda g, p, r: r == g["marks"] * g["per_mark"],
    "between_units": lambda g, p, r: g["low"] < r < g["q"] * 1000,
    "rounds_to_with_cards": lambda g, p, r: sorted(str(r)) == sorted("".join(map(str, g["cards"]))) and _round(r, g["unit"]) == g["target"]
                            and (g["want"] == "any" or r == (max if g["want"] == "greatest" else min)(
                                int("".join(map(str, q))) for q in __import__("itertools").permutations(g["cards"])
                                if q[0] != 0 and _round(int("".join(map(str, q))), g["unit"]) == g["target"])),
    "plot_tick": lambda g, p, r: r == g["n"] * g["tpw"] // g["d"] and (g["n"] * g["tpw"]) % g["d"] == 0,
    "mixed_sum_test": lambda g, p, r: r == (g["wholes"] * g["d"] + sum(g["nums"]) == g["t_w"] * g["d"] + g["t_n"]),
    "more_than_one": lambda g, p, r: r == (g["k"] * g["a_n"] > g["a_d"]),
    "multiple_with_factor": lambda g, p, r: r == (g["m"] % g["of"] == 0 and g["m"] % g["k"] == 0),
    "two_differences": lambda g, p, r: r == g["goal"] - g["done1"] - g["done2"],
    "model_sum": lambda g, p, r: r == [sum(g["shaded"]), g["parts"]],
    "place_quotient_test": lambda g, p, r: r == (g["a"] // g["b"] == g["c"]),
    "chain_mul_div": lambda g, p, r: r == g["a"] * g["b"] // g["c"] and g["a"] * g["b"] % g["c"] == 0,
    "chain_mul_add": lambda g, p, r: r == g["n"] * g["p1"] + g["n"] * g["p2"],
    "chain_mul_group": lambda g, p, r: r == -(-(g["rows"] * g["per_row"]) // g["size"]),
    "chain_sub_div": lambda g, p, r: r == ((g["total"] - g["used"]) // g["size"]
                                           + (1 if g["context"] == "all_must_fit" and (g["total"] - g["used"]) % g["size"] else 0)),
    "equation_and_answer": lambda g, p, r: r == [f"{g['total']} ÷ {g['each']} = ?", g["total"] // g["each"]],
}

# ---- single-step problems (anchors written where missing, P step 4): the result of one production on given inputs
def _one_step(run):
    return lambda g, p, r: r == run([g[f"in{i}"] for i in range(len(g))])

for _k, _v in PRODUCTIONS.items():
    CHECKERS[f"step:{_k}"] = _one_step(_v["run"])
