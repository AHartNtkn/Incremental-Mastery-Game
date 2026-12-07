"""Grade 4: the registered productions (the published signature, note 15 §7.10 item 3).

Every step of a stored worked solution applies exactly one of these
(§7.16 rule 12). A production is keyed by its role, the sorts of its
inputs and the sort of its result; values enter a key only through a
declared finite class (the place of a digit, the option a decision picks).
A decision whose production computes its option is keyed by its goal,
feature and option set (note 77; §7.9 rule 3): the option picked is its
result, and its `run` computes the option the feature settles, so a wrong
pick fails the step check. (Formerly keyed by the option picked under
§7.15 item 13, which now governs only picks among rival productions and
choices among admitted methods.)

Base: what every player the course is for can already do, kept as small
as possible (P "Where the graph starts"): moving a value, unchanged, to
another place on the display (`copy`) and writing the parts of an answer
already reached in the answer boxes (`ans.state`; the gesture is a field,
LOG item 80). Each carries `base`, its reason. Every other production,
the number facts included, is a skill.

Givens that are pictures (shapes cut into parts, a scale, a number line, a
figure of rays, a protractor reading) are displayed objects, not numbers:
what a learner counts or reads off them is a step (`cnt.*`, `line.*`,
`ang.*`). A story is displayed as its text, with its quantities; which operation a
clause states, read as a relation with its known quantities in place
(`rel.*`), the method where two are taught (`meth.*`) and what to do with a
remainder (`rem.*`) are steps.

Revised after the first trace review (the first trace review).
"""
import itertools
from fractions import Fraction as _F


def _figure_name(f):
    """The name of a figure drawn as {rays, endpoints, common_endpoint}: a point is one endpoint alone,
    a line segment two endpoints, a line neither, a ray one ray from an endpoint, an angle two rays from one
    shared endpoint; None for any other drawing."""
    r, e = f.get("rays", 0), f.get("endpoints", 1 if f.get("rays") else 0)
    if r == 2 and f.get("common_endpoint"):
        return "angle"
    if r == 1:
        return "ray"
    if r == 0:
        return {0: "line", 1: "point", 2: "line segment"}.get(e)
    return None


def _int(*xs):
    return all(isinstance(x, int) and not isinstance(x, bool) for x in xs)

def _digit(*xs):
    return _int(*xs) and all(0 <= x <= 9 for x in xs)

def _pow10(p):
    return _int(p) and p in (10, 100, 1000, 10000, 100000, 1000000)

def _disjoint(vals):
    seen = set()
    for v in vals:
        for k, c in enumerate(reversed(str(v))):
            if c != "0":
                if k in seen:
                    return False
                seen.add(k)
    return True

def _zeros(n):
    return len(str(n)) - len(str(n).rstrip("0"))

def _split(n):
    return [int(c) for c in reversed(str(n))]

def _dec_read(s):
    """'0.37' -> [37, 100]; '0.4' -> [4, 10]; '1.32' -> [132, 100]: the digits after the whole, counted in the last place's unit."""
    w, _, f = str(s).partition(".")
    return [int((w or "0") + f), 10 ** len(f)]

def _dec_units(s, u):
    x = _F(str(s)) * u
    return int(x) if x.denominator == 1 else None

def _dec_h(s):
    n, u = _dec_read(s)
    return n * (100 // u)

def _dec_digits(s):
    w, _, f = str(s).partition(".")
    f = f + "0" * (2 - len(f))
    return [int(w or 0), int(f[0]), int(f[1])]

def _dec_w(n, d):
    if d == 10:
        return f"{n // 10}.{n % 10}"
    return f"{n // 100}.{n % 100:02d}"


# ---- number names
_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def _words999(n):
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

def _from_words(w):
    th, rest = _periods(w)
    return (_read999(th) * 1000 if th else 0) + (_read999(rest) if rest else 0)


# ---- cards (rounding with number cards)
def _fits(cards, prefix, lo, hi):
    left = list(cards)
    for d in prefix:
        if d not in left:
            return False
        left.remove(d)
    return any(lo <= int("".join(map(str, list(prefix) + list(p)))) <= hi for p in itertools.permutations(left))



def _decision(fn, picks, arity, bounds=None):
    d = dict(role="choose", arity=arity, run=fn, picks=picks)
    if bounds:
        d["in_bounds"] = bounds
    return d

def _scale(v):
    if v[0] == v[1]:
        return "already the same"
    return "scale one fraction" if (v[1] % v[0] == 0 or v[0] % v[1] == 0) else "use the product of the denominators"

def _ranks(v):
    order = sorted(set(v))
    return [order.index(x) for x in v]

_HALF = {"<": -1, "=": 0, ">": 1}

def _half_settles(an, ad, cn, cd):
    """One half settles the comparison, and each numerator can be doubled as a fact (mul.double's bound: a
    fact's operand is a digit, as mul.fact's are). Past that the benchmark route is not offered: the common
    denominator, which always works, compares them (LOG item 82)."""
    if not PRODUCTIONS["mul.double"]["in_bounds"]([an]) or not PRODUCTIONS["mul.double"]["in_bounds"]([cn]):
        return False
    a, c = _rel(2 * an, ad), _rel(2 * cn, cd)
    return a != c or a == "="

def _num_scale(v):
    if v[0] == v[1]:
        return "already the same"
    return "scale one fraction" if (v[1] % v[0] == 0 or v[0] % v[1] == 0) else "use the product of the numerators"

def _one_settles(an, ad, cn, cd):
    """Placing each fraction against 1 (a benchmark such as 1/2; 1 is the other benchmark the bank
    uses) settles the order when they fall on different sides of 1, or both are 1 (review 12 S-1)."""
    a, c = _rel(an, ad), _rel(cn, cd)
    return a != c or a == "="

def _gap_applies(an, ad, cn, cd):
    """Comparing what each fraction is short of a whole settles it in one comparison when both are below 1,
    short by the same number of parts, of different sizes (review 12 S-1)."""
    return 1 <= an < ad and 1 <= cn < cd and ad - an == cd - cn and ad != cd

def _card_left(v):
    """card.put's cards not yet placed: the whole numbers after the card, before the decisions."""
    out = []
    for x in v[1:]:
        if not _int(x):
            break
        out.append(x)
    return out


def _order_value(x):
    """An ordered item's value, for checking a comparison: a whole number, a decimal or fraction
    written as text ("0.5", "3/4"), or [n, d] / [w, n, d]. None for anything else."""
    from fractions import Fraction
    try:
        if _int(x):
            return Fraction(x)
        if isinstance(x, str):
            return Fraction(x)
        if isinstance(x, (list, tuple)) and len(x) in (2, 3) and all(_int(y) for y in x) and x[-1] > 0:
            return (x[0] if len(x) == 3 else 0) + Fraction(x[-2], x[-1])
    except (ValueError, ZeroDivisionError):
        return None
    return None


def _place_gap(v):
    """(gap, row length) for ord.place's inputs, or None when they do not place the item: the comparisons
    run from the row's greatest down, each "<" but the last; the last is ">" (it goes just after that
    one) or "<" with every member compared (it goes first). Where the item and the row are whole
    numbers, each comparison must be the true one."""
    if not v:
        return None
    rels = []
    for x in reversed(v[1:]):
        if x in ("<", ">"):
            rels.append(x)
        else:
            break
    rels.reverse()
    row = v[1:len(v) - len(rels)]
    if not rels or not row or len(rels) > len(row) or any(x != "<" for x in rels[:-1]):
        return None
    if rels[-1] == "<" and len(rels) != len(row):
        return None
    vals = [_order_value(x) for x in (v[0], *row)]
    if all(x is not None for x in vals):
        if any(_rel(vals[0], vals[-1 - j]) != r for j, r in enumerate(rels)):
            return None
    k = sum(1 for r in rels if r == "<")
    return len(row) - k, len(row)


def _numerators_apply(an, ad, cn, cd):
    """Comparing by the sizes of the parts applies whenever both numerators are at least 1 (creating
    common numerators: equal already, one scaled, or both scaled by the other's numerator;
    review 13 S-1), unless the fractions are the same."""
    if not (an >= 1 and cn >= 1 and ad != cd):   # parts already the same size: scaling numerators shortens nothing (review 14 M-2)
        return False
    # one numerator a multiple of the other: the scale is found by dividing by the smaller, so it must be a
    # divisor some division step takes (a division fact's divisor, or 10 for pv.div10); past that the common
    # denominator compares them (LOG item 83). Neither a multiple: both are scaled by multiplying, which has no
    # such limit.
    if an != cn and (an % cn == 0 or cn % an == 0):
        lo, hi = min(an, cn), max(an, cn)
        return PRODUCTIONS["div.fact"]["in_bounds"]([hi, lo]) or lo == 10
    return True

def _rel(a, b):
    return "<" if a < b else ">" if a > b else "="

def _term(k):
    """A count of one place's units written as a number: 36 tens is 360 (place k). Where the place was
    found by a step, the place found is an input too (LOG items 36, 70)."""
    return dict(role="execute", arity=None, run=lambda v: v[0] * 10 ** k,
                in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 999 and (len(v) == 1 or len(v) == 2 and v[1] in (k, 10 ** k)))

def _add_fact(a, b):
    return _int(a, b) and min(a, b) >= 0 and min(a, b) <= 9 and max(a, b) <= 18 and a + b <= 19


# ---- stories (LOG item 27). A story is a list of parts: each part is a clause of the displayed text
# with the quantities in it, and the relations it states ("asks"), each with its situation and its
# operands `q` (values, in the order the inverse operation takes them: whole first, then the part
# or the divisor). The learner reads the text; the asks are what the checker knows.
# Each situation is its own recognition (§7.15 items 9 and 10; LOG item 45): what the clause describes
# and which of its quantities is sought. Its pattern says which relation the known quantities fill:
# a product of known factors, a sum of known parts, a factor of a known product, or a part of a known whole.
PATTERN = {"equal_groups_total": "product", "area": "product", "join": "sum", "perimeter": "sum",
           "take_away": "part", "missing_part": "part", "share_equally": "factor", "how_many_groups": "factor",
           "area_side": "factor", "square_side": "factor", "square_area": "square",
           # an equation with an unknown addend, read as a missing part (review 9 M-5); a square's perimeter, 4 × side
           "equation_addend": "part", "square_perimeter": "product", "add_to_make": "part"}
INVERSE = {"product": "×", "sum": "+", "part": "−", "factor": "÷", "square": "√"}

def _missing_mul(k, total):
    """`k × ? = total` is a recalled fact (the bounds of div.fact), other than × 1 or a number by itself, which
    are their own keys with no second method (`div.one`, `div.self`; LOG items 42, 74, 75)."""
    return _int(k, total) and 2 <= k <= 10 and k != total and 0 <= total <= 10 * k and total % k == 0

def _missing_add(k, total):
    """`k + ? = total` is a recalled fact, other than + 0 or a number from itself, which are their own keys
    with no second method (as `_missing_mul`; LOG item 78)."""
    return _int(k, total) and 1 <= k < total and _add_fact(k, total - k)

def _part(x):
    return isinstance(x, dict) and isinstance(x.get("asks"), list) and isinstance(x.get("text"), str)

def _matches(ask, sit, r):
    """The relation as the recognition writes it: the operation that finds its unknown (INVERSE of its
    pattern), then its known quantities: a product's factors and a sum's parts in any order; a factor's
    product then the known factor; a part's whole then the known parts. The operation is what the reading
    adds; the quantities alone would be the clause's numbers copied out."""
    if ask["situation"] != sit or not isinstance(r, list) or not r:
        return False
    pat = PATTERN[sit]
    q = ask["q"]
    if r[0] != INVERSE[pat]:
        return False
    r = r[1:]
    return sorted(r) == sorted(q) if pat in ("product", "sum") else r == list(q)

def _relation(sit):
    """Reading a clause as a relation with one quantity unknown, and putting its known quantities in their
    places (note 43 Q1: which quantities go where is part of the step). Inputs: the clause, the earlier
    clauses it reads with, and any earlier result it refers to (one of the quantities placed, or all)."""
    def check(v, r):
        return any(_matches(a, sit, r) for a in v[0]["asks"]) and all(_part(x) or x in r[1:] or x == r[1:] for x in v[1:])
    return dict(role="recognize", arity=None, in_bounds=lambda v: len(v) >= 1 and _part(v[0]), check=check)

# A relation read from quantities already found, not from a clause (a part of a full turn, a tick's worth,
# units converted; review 13 S-2). Its premises are two numbers and what they count, not a clause, so it is
# a step type of its own (P §7.3 "Ingredients": one schema, one type), and the clause-reading rel.* is not
# held by a learner who holds it, nor the reverse. Three schemas, by where the unknown sits: so many of a
# size (the total unknown), a whole cut into so many equal parts (the size unknown), a whole in parts of a
# size (the count unknown). The result is the operation that finds the unknown, then the two quantities in
# the order it takes them; which schema is read is the step.
QTY_RELATION = {"rel.equal_groups_total": "qty.groups_total", "rel.square_perimeter": "qty.groups_total",
                "rel.share_equally": "qty.share", "rel.how_many_groups": "qty.how_many",
                "geo.rect_sides": "geo.rect_sides_from"}
def canonical(rule, v):
    """The one step type for a step whose typed premises another name also covers (P §7.9 rule 3: a key is
    the role, the typed conclusion and the typed premises; equal keys are one type, different keys never
    united). Only two things in a key are read off the values here, because a bare number carries no other
    sort: (1) a law's special premise: a number times 1 is `mul.one`, by 1 `div.one`, shared into itself
    `div.self`, less itself `sub.self`, 0s added or taken `pv.bring_down` / `pv.all_zero`, and a share that
    fits exactly is the fact `div.fact` (`div.qdigit` is the largest that fits, with some left); (2) whether
    an addend is one digit: a digit and a digit is the fact `add.fact`, a larger number and a digit
    `add.digit_on`, numbers whose places differ `pv.combine`. Two names for one schema take the one name:
    the tens in a number, carried or not, are `pv.tens_count`; one taken from a place, lent or not, is
    `cnt.prev` (what lending adds is where the one goes, a separate step). Every other name is the move the
    solution writer made, never re-typed by a bound. A relation read from two quantities rather than a
    clause is QTY_RELATION's."""
    if rule in QTY_RELATION and v and not _part(v[0]):
        return QTY_RELATION[rule]
    rule = {"pv.tens": "pv.tens_count", "sub.lend": "cnt.prev"}.get(rule, rule)
    if rule == "add.fact" and _int(*v) and max(v) >= 10 and min(v) >= 1:
        rule = "add.digit_on"
    if rule == "add.digit_on" and _int(*v) and _disjoint(v):
        return "pv.combine"
    if rule == "div.qdigit" and _int(*v) and v[1] >= 1 and v[0] % v[1] == 0:
        rule = "div.fact"
    if rule == "mul.fact" and _int(*v) and v[1] == 1:
        return "mul.one"
    if rule == "div.fact" and _int(*v) and v[1] == 1:
        return "div.one"
    if rule == "div.fact" and _int(*v) and v[0] == v[1] >= 1:
        return "div.self"
    if rule == "sub.fact" and _int(*v) and v[0] == v[1] >= 1:
        return "sub.self"
    if rule in ("add.fact", "sub.fact") and _int(*v) and v[1] == 0 or rule == "add.fact" and _int(*v) and v[0] == 0:
        return "pv.all_zero" if v[0] == v[1] == 0 else "pv.bring_down"
    return rule

PATTERN_OF_QTY = {"qty.groups_total": "product", "qty.share": "factor", "qty.how_many": "factor"}

def _rect_sides(v, r):
    """A rectangle's four sides from its length and width: two of each (opposite sides are equal). Read from
    a clause, or from a length and width already found (review 12 M-3)."""
    if not (isinstance(r, list) and len(r) == 4 and r[0] == r[2] and r[1] == r[3]):
        return False
    return any(PATTERN[a["situation"]] == "sum" and sorted(a["q"]) == sorted(r) for a in v[0]["asks"]) and all(_part(x) or x in r for x in v[1:])

def _same_count(v):
    a, b = v[0]["asks"], v[1]["asks"]
    return (len(a) == len(b) == 1 and a[0]["situation"] == b[0]["situation"] == "equal_groups_total"
            and a[0]["q"][0] == b[0]["q"][0] and any(x["situation"] == "join" for x in v[2]["asks"]))

def _leftover_kind(part):
    return next((a["leftover"] for a in part["asks"] if "leftover" in a), None) if _part(part) else None


PRODUCTIONS = {
    # ---- base: what every player the course is for can already do
    "copy": dict(role="execute", arity=1, run=lambda v: v[0], gesture="drag a value to a place",
                 base="moving a value, unchanged, to another place; which value and where are separate steps"),
    "ans.state": dict(role="execute", arity=None, run=lambda v: v[0] if len(v) == 1 else list(v),
                      gesture="write the answer's parts in the answer boxes",
                      base="putting an answer already reached into the answer boxes"),

    # ---- place value
    "pv.split": dict(role="execute", arity=1, run=lambda v: _split(v[0]),
                     in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999_999),
    # digits written side by side, the highest place first, read as one number (a count of the lowest place's
    # unit: 3 hundreds left and 6 tens are 36 tens); a 0 in front reads as nothing
    "pv.compose": dict(role="execute", arity=None, run=lambda v: int("".join(str(d) for d in v)),
                       in_bounds=lambda v: 1 <= len(v) <= 7 and _digit(*v)),
    "pv.term_tens": _term(1), "pv.term_hundreds": _term(2), "pv.term_thousands": _term(3),
    "pv.term_ten_thousands": _term(4), "pv.term_hundred_thousands": _term(5),
    "pv.decide_term": _decision(lambda v: "write a term" if v[0] else "no term", "write a term", 1, lambda v: _digit(v[0])),
    "pv.decide_no_term": _decision(lambda v: "write a term" if v[0] else "no term", "no term", 1, lambda v: _digit(v[0])),
    "pv.empty_zero": dict(role="execute", arity=1, run=lambda v: 0, in_bounds=lambda v: v[0] in (1, 10, 100, 1000, 10000, 100000)),
    "pv.zero_out": dict(role="execute", arity=1, run=lambda v: 0, in_bounds=lambda v: _digit(v[0])),
    # the place a unit names, counted from the ones (1,000 names the thousands, place 3): where rounding to that
    # unit applies, which places become 0 and which stay (P §7.15 item 6: choosing where to apply is a step)
    "pv.place_of_unit": dict(role="recognize", arity=1, run=lambda v: _zeros(v[0]), in_bounds=lambda v: _pow10(v[0]) and v[0] >= 10),
    "pv.digit_up": dict(role="execute", arity=1, run=lambda v: v[0] + 1, in_bounds=lambda v: _digit(v[0])),
    # how a numerator over 10 is written over 100 (inputs: the numerator and the two denominators): find the
    # scale and multiply, or each tenth is ten hundredths (review 16 M-3)
    "frac.meth_find_scale": dict(role="choose", arity=3, picks="find the scale", in_bounds=lambda v: _int(*v),
                                 check=lambda v, r: r == "find the scale"),
    "frac.meth_tenths": dict(role="choose", arity=3, picks="each tenth is ten hundredths", in_bounds=lambda v: _int(*v),
                             check=lambda v, r: r == "each tenth is ten hundredths" and v[1] == 10 and v[2] == 100),
    # each tenth is ten hundredths: a count of tenths as hundredths (LOG item 78)
    "pv.tenths_as_hundredths": dict(role="execute", arity=1, run=lambda v: v[0] * 10, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 99_999),
    # dividing by ten (inputs: the number, and the 10 it is divided by where that is a value shown; review 11 L-1)
    "pv.div10": dict(role="execute", arity=None, run=lambda v: v[0] // 10, in_bounds=lambda v: len(v) in (1, 2) and _int(v[0]) and 0 <= v[0] <= 9_999_999 and v[0] % 10 == 0 and (len(v) == 1 or v[1] == 10)),
    # how many tens a number has (all its digits above the ones): 46 has 4 tens
    "pv.tens_count": dict(role="execute", arity=1, run=lambda v: v[0] // 10, in_bounds=lambda v: _int(v[0]) and 10 <= v[0] <= 99_999),
    "pv.times_pow10": dict(role="execute", arity=2, run=lambda v: v[0] * v[1],
                           in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999 and _pow10(v[1])),
    # the place a product of two places lands in: tens × tens make hundreds (inputs: the two place values, e.g. 20 and 30)
    "pv.unit_product": dict(role="infer", arity=2, run=lambda v: 10 ** (_zeros(v[0]) + _zeros(v[1])),
                            in_bounds=lambda v: _int(*v) and all(x >= 10 and len(str(x).rstrip("0")) == 1 for x in v)),
    # numbers whose nonzero digits are in different places, added by writing each digit in its place
    "pv.combine": dict(role="execute", arity=None, run=lambda v: sum(v),
                       in_bounds=lambda v: len(v) >= 2 and _int(*v) and all(x >= 0 for x in v) and sum(v) <= 9_999_999 and _disjoint(v)),
    # a column whose digits are all 0, with nothing carried in: 0 (inputs: its digits)
    # a digit with only 0s with it in its column is written unchanged (inputs: the digit, then the 0s)
    # a number with only 0s added to it or taken from it is itself (a digit in a column, or any number)
    "pv.bring_down": dict(role="infer", arity=None, run=lambda v: sum(v), in_bounds=lambda v: len(v) >= 2 and _int(*v) and sum(1 for x in v if x != 0) == 1),
    "pv.all_zero": dict(role="infer", arity=None, run=lambda v: 0, in_bounds=lambda v: len(v) >= 2 and all(x == 0 for x in v)),
    "pv.half_unit": dict(role="execute", arity=1, run=lambda v: v[0] // 2, in_bounds=lambda v: _pow10(v[0])),
    "pv.units_in": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                        in_bounds=lambda v: _pow10(v[0]) and _pow10(v[1]) and v[0] > v[1]),
    "pv.place_ratio": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                           in_bounds=lambda v: _int(*v) and v[1] > 0 and v[0] % v[1] == 0 and _pow10(v[0] // v[1])
                           and str(v[0]).rstrip("0") == str(v[1]).rstrip("0")),
    "pv.place_of": dict(role="recognize", arity=2, run=lambda v: v[0].index(v[1]) if v[1] in v[0] else None,
                        in_bounds=lambda v: isinstance(v[0], list) and _digit(v[1]) and v[0].count(v[1]) == 1),
    # the value of a digit in place k (inputs: the digit, its place found by pv.place_of)
    "pv.count_places": dict(role="recognize", arity=1, run=lambda v: len(v[0]), in_bounds=lambda v: isinstance(v[0], list) and 1 <= len(v[0]) <= 7),
    "pv.ones": dict(role="execute", arity=1, run=lambda v: v[0] % 10, in_bounds=lambda v: _int(v[0]) and 10 <= v[0] <= 99),
    "pv.add_ten": dict(role="execute", arity=1, run=lambda v: v[0] + 10, in_bounds=lambda v: _digit(v[0])),

    # ---- comparing
    "cmp.digits": dict(role="infer", arity=2, run=lambda v: _rel(*v), in_bounds=lambda v: _digit(*v)),
    "cmp.decide_next_place": _decision(lambda v: "compare the next place" if v[0] == "=" else "settled", "compare the next place", 1,
                                       lambda v: v[0] in ("<", ">", "=")),
    "cmp.decide_settled": _decision(lambda v: "compare the next place" if v[0] == "=" else "settled", "settled", 1,
                                    lambda v: v[0] in ("<", ">", "=")),
    # lining up (inputs: place counts, or the digits of one place): the rank of each, ties sharing one
    # a number written in its spot in the order (inputs: the number, then the comparisons or orderings that put it there)
    # inputs: the item, then its comparisons with the placed items from the greatest down; it goes just after
    # the first one it is greater than, or first when it is less than all, so every comparison before the last
    # is "<" (review 22 M-2)
    # inserting: the gap the item goes in, counted from the start of the row (inputs: the item, the row
    # placed so far from least to greatest, then the comparisons with the row from its greatest down)
    "ord.place": dict(role="execute", arity=None, run=lambda v: _place_gap(v)[0],
                      in_bounds=lambda v: _place_gap(v) is not None),
    # lining up: the number that comes next, read off the rankings (inputs: the number, then the rankings
    # that put it there; LOG item 80)
    # inputs: the number taken, the numbers not yet taken, then the rankings that order them; the number
    # taken is less than every other one left (review 22 M-2)
    "ord.next": dict(role="infer", arity=None, run=lambda v: v[0],
                     in_bounds=lambda v: len(v) >= 3 and _int(v[0]) and any(_int(x) for x in v[1:])
                     and all(v[0] < x for x in v[1:] if _int(x))),
    "ord.by_places": dict(role="infer", arity=None, run=lambda v: _ranks(v), in_bounds=lambda v: len(v) >= 2 and all(_int(x) and 1 <= x <= 7 for x in v)),
    "ord.by_digit": dict(role="infer", arity=None, run=lambda v: _ranks(v), in_bounds=lambda v: len(v) >= 2 and _digit(*v)),
    "ord.decide_settled": _decision(lambda v: "settled" if len(set(v[0])) == len(v[0]) else "compare the next place", "settled", 1, lambda v: isinstance(v[0], list)),
    "ord.decide_next_place": _decision(lambda v: "settled" if len(set(v[0])) == len(v[0]) else "compare the next place", "compare the next place", 1, lambda v: isinstance(v[0], list)),
    # comparing whole numbers: first by how many places (input: the relation of the place counts)
    "cmp.decide_more_places": _decision(lambda v: "line up the places" if v[0] == "=" else "more places wins", "more places wins", 1, lambda v: v[0] in ("<", ">", "=")),
    "cmp.decide_same_places": _decision(lambda v: "line up the places" if v[0] == "=" else "more places wins", "line up the places", 1, lambda v: v[0] in ("<", ">", "=")),
    # comparing mixed numbers: first the wholes (input: their relation)
    "mix.decide_wholes_differ": _decision(lambda v: "compare the fractions" if v[0] == "=" else "the wholes settle it", "the wholes settle it", 1, lambda v: v[0] in ("<", ">", "=")),
    "mix.decide_wholes_equal": _decision(lambda v: "compare the fractions" if v[0] == "=" else "the wholes settle it", "compare the fractions", 1, lambda v: v[0] in ("<", ">", "=")),
    # keeping the best so far (closest, …): the relation of the new candidate's measure to the best's
    "cmp.decide_take": _decision(lambda v: "take the new one" if v[0] == "<" else "keep the one you have", "take the new one", 1, lambda v: v[0] in ("<", ">", "=")),
    "cmp.decide_keep": _decision(lambda v: "take the new one" if v[0] == "<" else "keep the one you have", "keep the one you have", 1, lambda v: v[0] in ("<", ">", "=")),
    # inserting into an ordered list: the relation of the new item to the one compared
    "ins.decide_here": _decision(lambda v: "place it here" if v[0] == ">" else "go lower", "place it here", 1, lambda v: v[0] in ("<", ">")),
    "ins.decide_lower": _decision(lambda v: "place it here" if v[0] == ">" else "go lower", "go lower", 1, lambda v: v[0] in ("<", ">")),
    # the distance between two numbers: which to take from which (input: the candidate's relation to the number)
    "dist.decide_from_candidate": _decision(lambda v: "take the number from it" if v[0] == ">" else "take it from the number", "take the number from it", 1, lambda v: v[0] in ("<", "=", ">")),
    "dist.decide_from_number": _decision(lambda v: "take the number from it" if v[0] == ">" else "take it from the number", "take it from the number", 1, lambda v: v[0] in ("<", "=", ">")),   # a candidate equal to the number is not above it: 0 away (LOG item 83)
    # two fractions with the same denominator: compare the numerators (inputs: n1, d1, n2, d2)
    "frac.cmp_like": dict(role="infer", arity=4, run=lambda v: _rel(v[0], v[2]), in_bounds=lambda v: _int(*v) and v[1] == v[3] and v[1] >= 1 and all(0 <= x <= 1000 for x in v)),
    "test.relation": dict(role="infer", arity=2, run=lambda v: v[0] == v[1], in_bounds=lambda v: all(x in ("<", ">", "=") for x in v)),
    "test.equal": dict(role="infer", arity=2, run=lambda v: v[0] == v[1], in_bounds=lambda v: _int(*v) or all(isinstance(x, list) for x in v)),
    "test.is_equal": dict(role="infer", arity=1, run=lambda v: v[0] == "=", in_bounds=lambda v: v[0] in ("<", ">", "=")),
    "test.is_greater": dict(role="infer", arity=1, run=lambda v: v[0] == ">", in_bounds=lambda v: v[0] in ("<", ">", "=")),
    "test.is_less": dict(role="infer", arity=1, run=lambda v: v[0] == "<", in_bounds=lambda v: v[0] in ("<", ">", "=")),
    "test.zero": dict(role="infer", arity=1, run=lambda v: v[0] == 0, in_bounds=lambda v: _int(v[0])),
    "logic.and": dict(role="infer", arity=2, run=lambda v: bool(v[0] and v[1]), in_bounds=lambda v: all(isinstance(x, bool) for x in v)),
    "logic.and_not": dict(role="infer", arity=2, run=lambda v: bool(v[0] and not v[1]), in_bounds=lambda v: all(isinstance(x, bool) for x in v)),

    # ---- facts (recalled in one step)
    # a digit added on to a sum past the facts, inside a column or a short list (25 + 7)
    "add.digit_on": dict(role="execute", arity=2, run=lambda v: v[0] + v[1], in_bounds=lambda v: _int(*v) and 10 <= v[0] <= 99 and 1 <= v[1] <= 9 and v[0] + v[1] <= 99),
    "add.fact": dict(role="execute", arity=2, run=lambda v: v[0] + v[1], in_bounds=lambda v: _int(*v) and min(v) >= 1 and v[0] <= 9 and min(v) <= 9 and max(v) <= 18 and sum(v) <= 19),
    # a subtraction fact is an addition fact read backwards: a − b where b + (a − b) is an addition fact
    "sub.fact": dict(role="execute", arity=2, run=lambda v: v[0] - v[1], in_bounds=lambda v: _int(*v) and 1 <= v[1] < v[0] and _add_fact(v[1], v[0] - v[1])),
    # a number take away itself leaves nothing
    "sub.self": dict(role="infer", arity=2, run=lambda v: 0, in_bounds=lambda v: _int(*v) and v[0] == v[1] and v[0] >= 1),
    # 1 group of a number is the number (inputs: the number, 1)
    "div.one": dict(role="infer", arity=2, run=lambda v: v[0], in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999_999 and v[1] == 1),
    "div.self": dict(role="infer", arity=2, run=lambda v: 1, in_bounds=lambda v: _int(*v) and v[0] == v[1] and v[0] >= 1),
    "mul.one": dict(role="infer", arity=2, run=lambda v: v[0], in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999_999 and v[1] == 1),
    # whether a place of a factor takes part in the partial products
    "mul.fact": dict(role="execute", arity=2, run=lambda v: v[0] * v[1], in_bounds=lambda v: _digit(*v) and v[1] != 1),
    "div.fact": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                     in_bounds=lambda v: _int(*v) and 2 <= v[1] <= 9 and 0 <= v[0] <= 9 * v[1] and v[0] % v[1] == 0 and v[0] != v[1]),
    "div.qdigit": dict(role="execute", arity=2, run=lambda v: v[0] // v[1],
                       in_bounds=lambda v: _int(*v) and 1 <= v[1] <= 9 and 0 <= v[0] < 10 * v[1] and v[0] % v[1] != 0),
    # divisibility by the ones digit: input the ones digit
    "test.even": dict(role="infer", arity=1, run=lambda v: v[0] % 2 == 0, in_bounds=lambda v: _digit(v[0])),
    "test.ends_0_or_5": dict(role="infer", arity=1, run=lambda v: v[0] in (0, 5), in_bounds=lambda v: _digit(v[0])),
    "test.ends_0": dict(role="infer", arity=1, run=lambda v: v[0] == 0, in_bounds=lambda v: _digit(v[0])),
    "test.divides": dict(role="infer", arity=2, run=lambda v: v[0] % v[1] == 0,
                         in_bounds=lambda v: _int(*v) and 1 <= v[1] <= 9 and 0 <= v[0] <= 9 * v[1]),   # n among k's multiplication facts (digits, as mul.fact)
    "mul.double": dict(role="execute", arity=1, run=lambda v: 2 * v[0], in_bounds=lambda v: _digit(v[0])),

    # ---- counting on and back by one
    "cnt.next": dict(role="execute", arity=1, run=lambda v: v[0] + 1, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 9_999_998),
    "cnt.prev": dict(role="execute", arity=1, run=lambda v: v[0] - 1, in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 9_999_999),

    # ---- column algorithms: carrying, regrouping, place by place
    "add.decide_carry": _decision(lambda v: "carry" if v[0] >= 10 else "no carry", "carry", 1, lambda v: _int(v[0]) and 0 <= v[0] <= 99),
    "add.decide_no_carry": _decision(lambda v: "carry" if v[0] >= 10 else "no carry", "no carry", 1, lambda v: _int(v[0]) and 0 <= v[0] <= 99),
    "sub.decide_regroup": _decision(lambda v: "regroup" if v[0] < v[1] else "no regroup", "regroup", 2, lambda v: _digit(*v)),
    "sub.decide_no_regroup": _decision(lambda v: "regroup" if v[0] < v[1] else "no regroup", "no regroup", 2, lambda v: _digit(*v)),
    "sub.decide_look_further": _decision(lambda v: "look further left" if v[0] == 0 else "take one here", "look further left", 1, lambda v: _digit(v[0])),
    "sub.decide_lend_here": _decision(lambda v: "look further left" if v[0] == 0 else "take one here", "take one here", 1, lambda v: _digit(v[0])),
    "div.decide_divide": _decision(lambda v: "zero in this place" if v[0] < v[1] else "divide", "divide", 2, lambda v: _int(*v) and 1 <= v[1] <= 9),
    "div.decide_zero": _decision(lambda v: "zero in this place" if v[0] < v[1] else "divide", "zero in this place", 2, lambda v: _int(*v) and 1 <= v[1] <= 9),

    # ---- rounding
    # rounding by the halfway number between the two multiples (review 13 M-4): the method choice, then up or down by the number against the halfway number (input: that relation)
    "rnd.meth_digit": dict(role="choose", arity=2, picks="look at the next digit", in_bounds=lambda v: _int(*v), check=lambda v, r: r == "look at the next digit"),
    "rnd.meth_halfway": dict(role="choose", arity=2, picks="find the halfway number", in_bounds=lambda v: _int(*v), check=lambda v, r: r == "find the halfway number"),
    "rnd.decide_up_half": _decision(lambda v: "round down" if v[0] == "<" else "round up", "round up", 1, lambda v: v[0] in ("<", "=", ">")),
    "rnd.decide_down_half": _decision(lambda v: "round down" if v[0] == "<" else "round up", "round down", 1, lambda v: v[0] in ("<", "=", ">")),
    "rnd.decide_up": _decision(lambda v: "round up" if v[0] >= 5 else "round down", "round up", 1, lambda v: _digit(v[0])),
    "rnd.decide_down": _decision(lambda v: "round up" if v[0] >= 5 else "round down", "round down", 1, lambda v: _digit(v[0])),
    # a card against the digit in the same place of the least (low) or greatest (high) number in the range
    "card.decide_fits_low": _decision(lambda v: "too small" if v[0] == "<" else "it fits", "it fits", 1, lambda v: v[0] in ("<", "=", ">")),
    "card.decide_too_small": _decision(lambda v: "too small" if v[0] == "<" else "it fits", "too small", 1, lambda v: v[0] in ("<", "=", ">")),
    "card.decide_fits_high": _decision(lambda v: "too big" if v[0] == ">" else "it fits", "it fits", 1, lambda v: v[0] in ("<", "=", ">")),
    "card.decide_too_big": _decision(lambda v: "too big" if v[0] == ">" else "it fits", "too big", 1, lambda v: v[0] in ("<", "=", ">")),

    # ---- stories: what to do with a remainder, as the clause says
    "rem.decide_round_up": _decision(lambda v: ("one more for what is left" if _leftover_kind(v[0]) == "must_fit" else "drop what is left") if v[1] > 0 else None,
                                     "one more for what is left", 2, lambda v: _leftover_kind(v[0]) is not None and _int(v[1])),
    "rem.decide_drop": _decision(lambda v: ("one more for what is left" if _leftover_kind(v[0]) == "must_fit" else "drop what is left") if v[1] > 0 else None,
                                 "drop what is left", 2, lambda v: _leftover_kind(v[0]) is not None and _int(v[1])),
    # the unknown of `k × ? = total` and `k + ? = total`, recalled (inputs: k, total)

    # ---- fractions
    "frac.decide_same": _decision(lambda v: _scale(v), "already the same", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.decide_scale_one": _decision(lambda v: _scale(v), "scale one fraction", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.decide_scale_both": _decision(lambda v: _scale(v), "use the product of the denominators", 2, lambda v: _int(*v) and min(v) >= 1),
    # one whole cut into d equal parts is d/d (the result is the fraction, not the d it is read from)
    "frac.whole_as": dict(role="execute", arity=1, run=lambda v: [v[0], v[0]], in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100),
    "mix.decide_trade": _decision(lambda v: "trade a whole" if v[0] < v[1] else "subtract as is", "trade a whole", 2, lambda v: _int(*v)),
    "mix.decide_no_trade": _decision(lambda v: "trade a whole" if v[0] < v[1] else "subtract as is", "subtract as is", 2, lambda v: _int(*v)),
    "mix.decide_make_whole": _decision(lambda v: "make a whole" if v[0] >= v[1] else "keep the fraction", "make a whole", 2, lambda v: _int(*v) and v[1] >= 1),
    "mix.decide_keep": _decision(lambda v: "make a whole" if v[0] >= v[1] else "keep the fraction", "keep the fraction", 2, lambda v: _int(*v) and v[1] >= 1),
    # two fractions placed against one half (each "<", "=" or ">" one half): that settles the order when
    # they fall on different sides, or both are one half
    "frac.via_benchmark": dict(role="infer", arity=2, run=lambda v: _rel(_HALF[v[0]], _HALF[v[1]]),
                               in_bounds=lambda v: v[0] in _HALF and v[1] in _HALF and (v[0] != v[1] or v[0] == "=")),
    # how two fractions are compared, where both taught methods apply (inputs: the two numerators and
    # denominators): against one half, or over a common denominator (LOG item 40)
    # how mixed numbers are added or subtracted: wholes and parts separately, or each turned into parts
    # first (both are taught; LOG item 40). Either always works.
    "mix.meth_wholes": dict(role="choose", arity=None, picks="wholes and parts separately", in_bounds=lambda v: _int(*v),
                            check=lambda v, r: r == "wholes and parts separately"),
    "mix.meth_convert": dict(role="choose", arity=None, picks="turn each into parts", in_bounds=lambda v: _int(*v),
                             check=lambda v, r: r == "turn each into parts"),
    # a number to try where any number in a range will do (inputs: the bounds); whether it is in the
    # range is found by comparing it with them
    "cnt.choose": dict(role="recognize", arity=None, in_bounds=lambda v: _int(*v), check=lambda v, r: _int(r) and r >= 1,
                       accepted_runs=lambda v: [[1, None]]),
    # where any number in a range is an answer (review 3 M3): one past the bound, by counting, or a number
    # chosen and checked against the bounds. Either always works.
    # keep a chosen number or try another (inputs: its comparison with the lower bound, if any, then with the upper)
    "cnt.decide_keep": _decision(lambda v: "keep it" if v[-1] == "<" and (len(v) == 1 or v[0] == ">") else "try another", "keep it", None,
                                 lambda v: 1 <= len(v) <= 2 and all(x in ("<", ">", "=") for x in v)),
    "cnt.decide_try_again": _decision(lambda v: "keep it" if v[-1] == "<" and (len(v) == 1 or v[0] == ">") else "try another", "try another", None,
                                      lambda v: 1 <= len(v) <= 2 and all(x in ("<", ">", "=") for x in v)),
    "cnt.meth_next": dict(role="choose", arity=None, picks="count one past the bound", in_bounds=lambda v: _int(*v),
                          check=lambda v, r: r == "count one past the bound"),
    "cnt.meth_choose": dict(role="choose", arity=None, picks="choose a number and check it", in_bounds=lambda v: _int(*v),
                            check=lambda v, r: r == "choose a number and check it"),
    "frac.meth_half": dict(role="choose", arity=4, picks="compare each with one half", in_bounds=lambda v: _int(*v),
                           check=lambda v, r: r == "compare each with one half" and _half_settles(*v)),
    "frac.meth_one": dict(role="choose", arity=4, picks="compare each with one whole", in_bounds=lambda v: _int(*v),
                          check=lambda v, r: r == "compare each with one whole" and _one_settles(*v)),
    "frac.meth_gap": dict(role="choose", arity=4, picks="compare what each is short of a whole", in_bounds=lambda v: _int(*v),
                          check=lambda v, r: r == "compare what each is short of a whole" and _gap_applies(*v)),
    # the parts missing from a whole compared (input: their relation): the larger the piece missing, the
    # smaller the fraction (review 12 S-1)
    "frac.via_gap": dict(role="infer", arity=1, run=lambda v: {"<": ">", ">": "<", "=": "="}[v[0]], in_bounds=lambda v: v[0] in ("<", ">", "=")),
    # number cards: the card tried next, for the greatest (least) number, among those not yet tried in the place
    "card.largest_left": dict(role="recognize", arity=None, run=lambda v: max(v), in_bounds=lambda v: len(v) >= 2 and _digit(*v)),
    "card.smallest_left": dict(role="recognize", arity=None, run=lambda v: min(v), in_bounds=lambda v: len(v) >= 2 and _digit(*v)),
    # whether a bound of the range still limits the places below (input: the card against the bound's digit)
    "card.decide_low_binds": _decision(lambda v: "still binds" if v[0] == "=" else "no longer binds", "still binds", 1, lambda v: v[0] in ("=", ">")),
    "card.decide_low_free": _decision(lambda v: "still binds" if v[0] == "=" else "no longer binds", "no longer binds", 1, lambda v: v[0] in ("=", ">")),
    "card.decide_high_binds": _decision(lambda v: "still binds" if v[0] == "=" else "no longer binds", "still binds", 1, lambda v: v[0] in ("=", "<")),
    # the greatest number in the range has more places than the cards fill: it limits no place (input: the
    # count of cards against the bound's places; review 22 L-3)
    "card.decide_places_free": _decision(lambda v: "no longer binds" if v[0] == "<" else "still binds", "no longer binds", 1, lambda v: v[0] in ("<", "=", ">")),
    "card.decide_high_free": _decision(lambda v: "still binds" if v[0] == "=" else "no longer binds", "no longer binds", 1, lambda v: v[0] in ("=", "<")),
    "frac.meth_numerators": dict(role="choose", arity=4, picks="compare the sizes of the parts", in_bounds=lambda v: _int(*v),
                                 check=lambda v, r: r == "compare the sizes of the parts" and _numerators_apply(*v)),
    # the same number of parts (inputs: the two denominators): the fewer the parts in a whole, the larger each
    "frac.via_numerators": dict(role="infer", arity=4, run=lambda v: _rel(v[3], v[1]), in_bounds=lambda v: _int(*v) and min(v) >= 1 and v[0] == v[2]),
    "frac.meth_common": dict(role="choose", arity=4, picks="use a common denominator", in_bounds=lambda v: _int(*v),
                             check=lambda v, r: r == "use a common denominator"),

    # ---- decimals
    "dec.read": dict(role="execute", arity=1, run=lambda v: _dec_read(v[0]),
                     in_bounds=lambda v: isinstance(v[0], str) and 1 <= len(str(v[0]).partition(".")[2]) <= 2 and _dec_read(v[0])[0] <= 999),
    "dec.digits": dict(role="execute", arity=1, run=lambda v: _dec_digits(v[0]),
                       in_bounds=lambda v: isinstance(v[0], str) and 1 <= len(str(v[0]).partition(".")[2]) <= 2),
    # a decimal counted in tenths or hundredths: 1 is 10 tenths, 0.1 is 10 hundredths (inputs: the decimal, 10 or 100)
    "dec.in_units": dict(role="execute", arity=2, run=lambda v: _dec_units(v[0], v[1]),
                         in_bounds=lambda v: isinstance(v[0], str) and v[1] in (10, 100) and _dec_read(v[0])[1] != v[1] and _dec_units(v[0], v[1]) is not None and _dec_units(v[0], v[1]) <= 999),
    "dec.write": dict(role="execute", arity=2, run=lambda v: _dec_w(v[0], v[1]),
                      in_bounds=lambda v: _int(*v) and v[1] in (10, 100) and 0 <= v[0] <= 999),

    # ---- pictures: counting and reading
    "cnt.parts": dict(role="execute", arity=1, run=lambda v: v[0][0], in_bounds=lambda v: isinstance(v[0], list) and 1 <= v[0][0] <= 12),
    "cnt.shaded": dict(role="execute", arity=1, run=lambda v: v[0][1], in_bounds=lambda v: isinstance(v[0], list) and 0 <= v[0][1] <= v[0][0] <= 12),
    "cnt.items": dict(role="execute", arity=1, run=lambda v: len(v[0]), in_bounds=lambda v: isinstance(v[0], list) and 1 <= len(v[0]) <= 12),
    "cnt.true": dict(role="execute", arity=None, run=lambda v: sum(1 for x in v if x is True), in_bounds=lambda v: all(isinstance(x, bool) for x in v)),
    "cnt.intervals": dict(role="execute", arity=1, run=lambda v: v[0]["intervals"], in_bounds=lambda v: isinstance(v[0], dict) and 1 <= v[0].get("intervals", 0) <= 20),
    "cnt.level": dict(role="execute", arity=1, run=lambda v: v[0]["level"], in_bounds=lambda v: isinstance(v[0], dict) and 1 <= v[0].get("intervals", 0) <= 20 and 0 <= v[0].get("level", -1) <= v[0]["intervals"]),
    "line.tick_unit": dict(role="execute", arity=3, run=lambda v: (100 // (_dec_h(v[1]) - _dec_h(v[0]))) * v[2] if _dec_h(v[1]) > _dec_h(v[0]) else None,
                           in_bounds=lambda v: isinstance(v[0], str) and isinstance(v[1], str) and _int(v[2]) and _dec_h(v[1]) - _dec_h(v[0]) in (10, 100)),

    # ---- measurement and geometry
    "unit.factor": dict(role="execute", arity=2, run=lambda v: {("L", "mL"): 1000, ("kg", "g"): 1000, ("km", "m"): 1000, ("m", "cm"): 100,
                                                               ("cm", "mm"): 10, ("h", "min"): 60, ("min", "s"): 60, ("yd", "ft"): 3, ("ft", "in"): 12}.get((v[0], v[1])),
                        in_bounds=lambda v: (v[0], v[1]) in {("L", "mL"), ("kg", "g"), ("km", "m"), ("m", "cm"), ("cm", "mm"), ("h", "min"), ("min", "s"), ("yd", "ft"), ("ft", "in")}),
    "unit.compare": dict(role="infer", arity=2, run=lambda v: _rel(*[{"mm": 1, "cm": 10, "m": 1000, "km": 1_000_000}[u] for u in v]),
                         in_bounds=lambda v: all(u in ("mm", "cm", "m", "km") for u in v)),
    "ang.full_turn": dict(role="recognize", arity=1, run=lambda v: 360, in_bounds=lambda v: v[0] == "circle"),
    "ang.decide_inner": _decision(lambda v: "inner scale" if v[0] == "right" else "outer scale", "inner scale", 1, lambda v: v[0] in ("right", "left")),
    "ang.decide_outer": _decision(lambda v: "inner scale" if v[0] == "right" else "outer scale", "outer scale", 1, lambda v: v[0] in ("right", "left")),
    "ang.read": dict(role="execute", arity=2, run=lambda v: v[0][0] if v[1] == "inner scale" else v[0][1],
                     in_bounds=lambda v: isinstance(v[0], list) and len(v[0]) == 2 and v[1] in ("inner scale", "outer scale")),
    "ang.is_straight": dict(role="recognize", arity=1, run=lambda v: abs(v[0][0] - v[0][1]) == 180, in_bounds=lambda v: isinstance(v[0], list) and len(v[0]) == 2),
    # the named figures, from what the figure is drawn with: point, line, line segment, ray, angle
    "geo.name_angle": dict(role="recognize", arity=1, run=lambda v: _figure_name(v[0]),
                           in_bounds=lambda v: isinstance(v[0], dict) and _figure_name(v[0]) is not None),
    # the sides of a shape: from its name, or from its four sides written out when they are all equal (a square
    # found as a rectangle, LOG item 78)
    "geo.side_count": dict(role="recognize", arity=1, run=lambda v: {"triangle": 3, "square": 4, "rectangle": 4}.get(v[0]),
                           in_bounds=lambda v: v[0] in ("triangle", "square", "rectangle")),
    # a rectangle whose length and width are equal is a square (inputs: its length and width; LOG item 79)
    "geo.is_square": dict(role="recognize", arity=2, run=lambda v: "square", in_bounds=lambda v: _int(*v) and v[0] == v[1] >= 1),
    # ten hundredths make a tenth (tenths as hundredths in reverse; LOG item 78): a count of hundredths, a multiple of ten, as tenths
    "pv.hundredths_as_tenths": dict(role="execute", arity=1, run=lambda v: v[0] // 10, in_bounds=lambda v: _int(v[0]) and 0 <= v[0] <= 999_990 and v[0] % 10 == 0),

    # ---- number names
    "name.periods": dict(role="execute", arity=1, run=lambda v: _periods(v[0]), in_bounds=lambda v: isinstance(v[0], str)),
    "name.read": dict(role="execute", arity=1, run=lambda v: _read999(v[0]), in_bounds=lambda v: isinstance(v[0], str) and _read999(v[0]) is not None),

    # ---- factors
    "fac.one": dict(role="execute", arity=1, run=lambda v: [1, v[0]], in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100),
    # a pair of factors recalled as a times fact (both at most 10)
    # prime when the factors written are only 1 and the number (input: the factors written, smallest first)
    "fac.is_prime": dict(role="infer", arity=None, run=lambda v: len(v) == 2 and v[0] == 1 and v[1] > 1,
                         in_bounds=lambda v: len(v) >= 2 and _int(*v) and v[0] == 1 and v == sorted(set(v))),
    # the route to a different rectangle (inputs: the area and the sides shown)
    "rect.meth_one": dict(role="choose", arity=3, picks="1 by the area", in_bounds=lambda v: _int(*v) and v[1] * v[2] == v[0], check=lambda v, r: r == "1 by the area"),
    "rect.meth_recall": dict(role="choose", arity=3, picks="recall a times fact", in_bounds=lambda v: _int(*v) and v[1] * v[2] == v[0],
                             check=lambda v, r: r == "recall a times fact" and any(v[0] % j == 0 and v[0] // j <= 10 and j not in (v[1], v[2]) for j in range(2, 11))),
    "rect.meth_divide": dict(role="choose", arity=3, picks="choose a side and divide", in_bounds=lambda v: _int(*v) and v[1] * v[2] == v[0], check=lambda v, r: r == "choose a side and divide"),
    # a square's side from its area, recalled (input: the area): the number that times itself makes it
    "mul.square_fact": dict(role="execute", arity=1, run=lambda v: _isqrt(v[0]),
                            in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100 and _isqrt(v[0]) ** 2 == v[0]),
    # every pair its check accepts is right, and an item takes any of them (P §7.16 rule 13, decision 2026-12-01
    # "Items are playgrounds"); a written worked solution recalls the pair with the least factor above 1, or 1
    # and the number where it has no other (theory/128 §4)
    "fac.recall_pair": dict(role="recognize", arity=1, in_bounds=lambda v: _int(v[0]) and 1 <= v[0] <= 100,
                            pick=lambda v: next(([a, v[0] // a] for a in [*range(2, 11), 1] if v[0] % a == 0 and a <= v[0] // a <= 10), None),
                            check=lambda v, r: isinstance(r, list) and len(r) == 2 and _int(*r) and 1 <= r[0] <= r[1] <= 10 and r[0] * r[1] == v[0]),
    # a side chosen to try (input: the area): any whole number from 2 to 9
    "fac.pick_side": dict(role="recognize", arity=1, in_bounds=lambda v: _int(*v),
                          check=lambda v, r: _int(r) and 2 <= r <= 9, accepted_runs=lambda v: [[2, 9]]),
    "fac.decide_pair": _decision(lambda v: "write the pair" if v[0] else "go on", "write the pair", 1, lambda v: isinstance(v[0], bool)),
    "fac.decide_go_on": _decision(lambda v: "write the pair" if v[0] else "go on", "go on", 1, lambda v: isinstance(v[0], bool)),
    # inputs: the number to try next and the partner of the last pair found; stop when it reaches that
    # partner, or when the times tables are done (10; numbers below 100, LOG item 29)
    "fac.decide_try": _decision(lambda v: "try it" if v[0] < v[1] and v[0] < 10 else "stop", "try it", 2, lambda v: _int(*v) and 2 <= v[0] and v[1] <= 99),
    "fac.decide_stop": _decision(lambda v: "try it" if v[0] < v[1] and v[0] < 10 else "stop", "stop", 2, lambda v: _int(*v) and 2 <= v[0] and v[1] <= 99),

    # ---- equations
    # an equation written from a relation, one key per form (review 9 M-5; §7.15 item 13):
    # `total ÷ k = n`, `whole − k = n` (the letter alone on the right) …
    # an equation for a missing factor or part, the letter for the unknown (inputs: total or whole, the known
    # factor or part, the letter). Any correct form is the step: `total ÷ k = x` and `k × x = total` take the
    # same inputs to an equation of the same relation, so they are one schema (P §7.3 "Ingredients"; LOG item 89)
    "eq.write_quotient": dict(role="execute", arity=3, in_bounds=lambda v: _int(v[0], v[1]) and isinstance(v[2], str),
                              check=lambda v, r: r in (f"{v[0]} ÷ {v[1]} = {v[2]}", f"{v[1]} × {v[2]} = {v[0]}")),
    "eq.write_difference": dict(role="execute", arity=3, in_bounds=lambda v: _int(v[0], v[1]) and isinstance(v[2], str),
                                check=lambda v, r: r in (f"{v[0]} − {v[1]} = {v[2]}", f"{v[1]} + {v[2]} = {v[0]}")),
    # … or a product with its value found: `a × b = p`
    # … or a product with a letter for its value: `a × b = n` (inputs: a, b, the letter)
    "eq.write_total": dict(role="execute", arity=3, run=lambda v: f"{v[0]} × {v[1]} = {v[2]}", in_bounds=lambda v: _int(v[0], v[1]) and isinstance(v[2], str)),
    "eq.write_product": dict(role="execute", arity=3, run=lambda v: f"{v[0]} × {v[1]} = {v[2]}", in_bounds=lambda v: _int(*v) and v[0] * v[1] == v[2]),
    # a sum of fractions with its value: `a/d + b/d = s/d` (inputs: a, b, s, d)
    "eq.write_frac_sum": dict(role="execute", arity=4, run=lambda v: f"{v[0]}/{v[3]} + {v[1]}/{v[3]} = {v[2]}/{v[3]}", in_bounds=lambda v: _int(*v) and v[0] + v[1] == v[2] and v[3] >= 1),
    # d/d of a whole is 1 whole (inputs: the parts, the parts in a whole)
    # a count of parts of size 1/d named as a fraction: the parts keep their size (inputs: the count, d)
    "frac.of_parts": dict(role="infer", arity=2, run=lambda v: [v[0], v[1]], in_bounds=lambda v: _int(*v) and v[0] >= 0 and v[1] >= 2,
                          base="writing a count of parts over the size of the parts it counts, both already found: the "
                               "fraction's notation, which no learner holding the count and the size can get wrong"),
    # whether two fractions' numerators are the same, or one fraction must be scaled to make them so
    # (inputs: the two numerators; review 11 S-2)
    "frac.decide_num_same": _decision(_num_scale, "already the same", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.decide_num_scale": _decision(_num_scale, "scale one fraction", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.decide_num_scale_both": _decision(_num_scale, "use the product of the numerators", 2, lambda v: _int(*v) and min(v) >= 1),
    "frac.as_whole": dict(role="infer", arity=2, run=lambda v: 1, in_bounds=lambda v: _int(*v) and v[0] == v[1] >= 1),
    # a straight angle measures 180° (input: the clause that names it)
    "ang.straight": dict(role="recognize", arity=1, run=lambda v: 180, in_bounds=lambda v: _part(v[0]) and any(a.get("named") == "straight" for a in v[0]["asks"])),
    # a decimal model: a grid cut into 10 or 100 equal parts, some shaded, read as tenths or hundredths
    "dec.read_model": dict(role="execute", arity=1, run=lambda v: [v[0][1], v[0][0]], in_bounds=lambda v: isinstance(v[0], list) and v[0][0] in (10, 100) and 0 <= v[0][1] <= v[0][0]),
    # a card put in its place, with the checks or decisions that let it go there (review 9 L-2)
    # inputs: the card, the cards not yet placed (it among them), then the checks or decisions that let it go
    # here; the result is the card and its place, counted from the highest (a puzzle of four cards fills its
    # places from the thousands down, so the place is how many cards are already placed; review 24 M-3)
    "card.put": dict(role="execute", arity=None, run=lambda v: [v[0], 4 - len(_card_left(v))],
                     in_bounds=lambda v: _digit(v[0]) and 2 <= len(_card_left(v)) <= 4 and v[0] in _card_left(v)
                     and all(x in ("it fits", "no longer binds") for x in v[1 + len(_card_left(v)):])),
    # the unit a perimeter or an area is measured in, from the clause that gives the side lengths' unit
    "unit.perimeter": dict(role="recognize", arity=1, run=lambda v: v[0]["unit"], in_bounds=lambda v: _part(v[0]) and isinstance(v[0].get("unit"), str)),
    "unit.area": dict(role="recognize", arity=1, run=lambda v: "square " + v[0]["unit"], in_bounds=lambda v: _part(v[0]) and isinstance(v[0].get("unit"), str)),
}

for _sit in PATTERN:
    PRODUCTIONS[f"rel.{_sit}"] = _relation(_sit)
# a rectangle's perimeter (input: its four sides): add the four, or add a length and a width and double
# the sum (2 × (l + w)); either always works (LOG item 46)
_PERIM = lambda v: isinstance(v[0], list) and len(v[0]) == 4 and v[0][0] == v[0][2] and v[0][1] == v[0][3]
PRODUCTIONS["meth.add_sides"] = dict(role="choose", arity=1, picks="add the four sides", in_bounds=_PERIM,
                                     check=lambda v, r: r == "add the four sides")
PRODUCTIONS["meth.twice_each"] = dict(role="choose", arity=1, picks="double each side and add", in_bounds=_PERIM,
                                      check=lambda v, r: r == "double each side and add")
PRODUCTIONS["meth.double_sum"] = dict(role="choose", arity=1, picks="double a length plus a width", in_bounds=_PERIM,
                                      check=lambda v, r: r == "double a length plus a width")
# a whole less several known parts (input: the relation's known quantities, the whole first)
_SEVERAL = lambda v: len(v) >= 3 and _int(*v)
PRODUCTIONS["meth.subtract_each"] = dict(role="choose", arity=None, picks="take each away in turn", in_bounds=_SEVERAL,
                                         check=lambda v, r: r == "take each away in turn")
PRODUCTIONS["meth.add_known_first"] = dict(role="choose", arity=None, picks="add the known parts first", in_bounds=_SEVERAL,
                                           check=lambda v, r: r == "add the known parts first")
# equal groups of two kinds with the same count (n at p1 and n at p2; inputs: the three clauses): multiply
# each and add, or add the prices and multiply once (the distributive property; LOG item 52)
_TWO = lambda v: len(v) == 3 and all(_part(x) for x in v)
PRODUCTIONS["meth.each_then_add"] = dict(role="choose", arity=3, picks="multiply each, then add", in_bounds=_TWO,
                                         check=lambda v, r: r == "multiply each, then add")
PRODUCTIONS["meth.combine_first"] = dict(role="choose", arity=3, picks="add the prices, then multiply once", in_bounds=_TWO,
                                         check=lambda v, r: r == "add the prices, then multiply once" and _same_count(v))
PRODUCTIONS["rel.same_count"] = dict(role="recognize", arity=3, in_bounds=_TWO,
                                     check=lambda v, r: _same_count(v) and r == [v[0]["asks"][0]["q"][0], v[0]["asks"][0]["q"][1], v[1]["asks"][0]["q"][1]])
# the same number of times several amounts (inputs: the count and the amounts): add the amounts and
# multiply once, or multiply each and add (the distributive property; LOG item 54)
PRODUCTIONS["meth.sum_first"] = dict(role="choose", arity=None, picks="add them, then multiply", in_bounds=lambda v: len(v) >= 3 and _part(v[0]) and _int(*v[1:]),
                                     check=lambda v, r: r == "add them, then multiply")
PRODUCTIONS["meth.times_each"] = dict(role="choose", arity=None, picks="multiply each, then add", in_bounds=lambda v: len(v) >= 3 and _part(v[0]) and _int(*v[1:]),
                                      check=lambda v, r: r == "multiply each, then add")
# the order of several numbers (inputs: the numbers): line them up by place, or insert them one by one
PRODUCTIONS["ord.meth_line_up"] = dict(role="choose", arity=None, picks="line them up", in_bounds=lambda v: len(v) >= 2 and _int(*v),
                                       check=lambda v, r: r == "line them up")
PRODUCTIONS["ord.meth_insert"] = dict(role="choose", arity=None, picks="insert them one by one", in_bounds=lambda v: len(v) >= 2 and _int(*v),
                                      check=lambda v, r: r == "insert them one by one")
PRODUCTIONS["geo.rect_sides"] = dict(role="recognize", arity=None, in_bounds=lambda v: len(v) >= 1 and _part(v[0]), check=_rect_sides)
# a rectangle's four sides from a length and a width already found (review 12 M-3): two of each
PRODUCTIONS["geo.rect_sides_from"] = dict(role="recognize", arity=2, in_bounds=lambda v: _int(*v) and min(v) >= 1,
                                          run=lambda v: [v[0], v[1], v[0], v[1]])
for _q in PATTERN_OF_QTY:
    PRODUCTIONS[_q] = dict(role="recognize", arity=2, in_bounds=lambda v: _int(*v) and min(v) >= 1,
                           check=lambda v, r, _q=_q: r == [INVERSE[PATTERN_OF_QTY[_q]], *v])
# equal rows of a number with none left over (input: the clause): the number of rows and the number in each
# row are a factor pair of it, so the row sizes are its factors (review 12 M-2)
PRODUCTIONS["rel.arrays"] = dict(role="recognize", arity=1, in_bounds=lambda v: _part(v[0]),
                                 check=lambda v, r: any(a["situation"] == "arrays" and r == a["q"][0] for a in v[0]["asks"]),
                                 accepted_runs=lambda v: [[a["q"][0], a["q"][0]] for a in v[0]["asks"] if a["situation"] == "arrays" and _int(a["q"][0])])
# accepted_runs: a check type with whole-number responses states the whole numbers its check accepts, as runs
# [lo, hi] (hi None: no end), so a field's accepted count over its whole language is exact (note 15 §7.18 rule 8;
# tools/translate.py reproduces the runs against the check on the board and at every run's ends)

# B is read from the `base` reasons (procedure/construct.py base_of)
BASE = {k for k, p in PRODUCTIONS.items() if p.get("base")}
READERS = set()


# ---- checkers ✓, one per family (each recomputes the answer from the givens)
def _isqrt(n):
    return round(n ** 0.5)

def _mixed(n, d):
    """n/d as a mixed number with the same parts (no step of the method changes the size of the parts); a fraction below 1
    stays a fraction, and whole parts with nothing over are a whole number (review 3 M4). The fraction of a
    mixed number is its own value [n, d], named by `frac.of_parts` (review 12 M-1)."""
    if n >= d and n % d == 0:
        return n // d
    return [n // d, [n % d, d]] if n >= d else [n, d]

def _factors(n):
    return [k for k in range(1, n + 1) if n % k == 0]

def _round(n, u):
    return (n + u // 2) // u * u

def _expanded(n):
    """The nonzero terms, highest first; a number with one nonzero digit is its own expanded form, a
    one-part answer (LOG item 26), so it is the number itself (LOG item 82)."""
    ts = [int(c) * 10 ** i for i, c in reversed(list(enumerate(reversed(str(n))))) if c != "0"]
    return ts[0] if len(ts) == 1 else ts

def _ratio(g):
    return 10 ** (str(g["b"])[::-1].index(str(g["digit"])) - str(g["a"])[::-1].index(str(g["digit"])))

def _mx(w, n, d):
    return _F(w * d + n, d)

def _leftover(story, total, size):
    kind = next(k for k in map(_leftover_kind, story) if k)
    return total // size + (1 if kind == "must_fit" and total % size else 0)

def _cards_ok(g, r):
    if not _int(r) or sorted(str(r)) != sorted("".join(map(str, g["cards"]))) or _round(r, g["unit"]) != g["target"]:
        return False
    if g["want"] == "any":
        return True
    ok = [int("".join(map(str, q))) for q in itertools.permutations(g["cards"]) if q[0] != 0 and _round(int("".join(map(str, q))), g["unit"]) == g["target"]]
    return r == (max(ok) if g["want"] == "greatest" else min(ok))

CHECKERS = {
    "sum": lambda g, p, r: r == g["a"] + g["b"],
    "difference": lambda g, p, r: r == g["a"] - g["b"],
    "missing_addend": lambda g, p, r: r == g["s"] - g["a"],
    "product": lambda g, p, r: r == g["a"] * g["b"],
    "partial_product": lambda g, p, r: r == g["x"] * g["y"],
    "product_test": lambda g, p, r: r == (g["a"] * g["b"] == g["c"]),
    "quotient_remainder": lambda g, p, r: r == [g["a"] // g["b"], g["a"] % g["b"]],
    "quotient": lambda g, p, r: r == g["a"] // g["b"] and g["a"] % g["b"] == 0,
    "remainder_in_context": lambda g, p, r: r == _leftover(g["story"], g["a"], g["b"]),
    "rounded": lambda g, p, r: r == _round(g["n"], g["unit"]),
    "round_test": lambda g, p, r: r == (_round(g["n"], g["unit"]) == g["target"]),
    "expanded": lambda g, p, r: r == _expanded(g["n"]),
    "relation_test": lambda g, p, r: r == (_rel(g["a"], g["b"]) == g["op"]),
    "ascending": lambda g, p, r: r == sorted([g["a"], g["b"], g["c"], g["d"]]),
    "forms_compare": lambda g, p, r: r == [_expanded(g["a"]), _expanded(g["b"]), _rel(g["a"], g["b"])],
    "digit_ratio": lambda g, p, r: r == _ratio(g),
    "digit_ratio_test": lambda g, p, r: r == (_ratio(g) == g["ratio"]),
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
    "between_test": lambda g, p, r: r == (_mx(*g["lo"]) < _mx(*g["mid"]) < _mx(*g["hi"])),
    "like_sum": lambda g, p, r: r == [sum(g["nums"]), g["d"]],
    "like_difference": lambda g, p, r: r == [g["a_n"] - g["c_n"], g["d"]],
    "from_whole": lambda g, p, r: r == [g["d"] - sum(g["nums"]), g["d"]],
    "sum_test": lambda g, p, r: r == (sum(g["nums"]) == g["t_n"]),
    "mixed_sum": lambda g, p, r: r == _mixed(g["w1"] * g["d"] + g["n1"] + g["w2"] * g["d"] + g["n2"], g["d"]),
    "mixed_difference": lambda g, p, r: r == _mixed(g["w1"] * g["d"] + g["n1"] - g["w2"] * g["d"] - g["n2"], g["d"]),
    "mixed_add_sub": lambda g, p, r: r == _mixed(g["w1"] * g["d"] + g["n1"] + g["w2"] * g["d"] + g["n2"] - g["w3"] * g["d"] - g["n3"], g["d"]),
    "mixed_missing": lambda g, p, r: r == _mixed(g["w2"] * g["d"] + g["n2"] - g["w1"] * g["d"] - g["n1"], g["d"]),
    "mixed_from_model": lambda g, p, r: r == [sum(1 for s in g["shapes"] if s[1] == s[0]), [g["shapes"][-1][1], g["shapes"][-1][0]]],
    "whole_times": lambda g, p, r: r == [g["k"] * g["a_n"], g["a_d"]],
    "whole_times_mixed": lambda g, p, r: r == _mixed(g["k"] * g["a_n"], g["a_d"]),
    "whole_times_test": lambda g, p, r: r == (g["k"] * _F(g["a_n"], g["a_d"]) == g["m"] * _F(g["c_n"], g["c_d"])),
    "model_product": lambda g, p, r: r == [len(g["shapes"]), [g["shapes"][0][1], g["shapes"][0][0]]],
    "sum_times": lambda g, p, r: r == _mixed(g["days"] * sum(g["nums"]), g["d"]),
    "th_sum": lambda g, p, r: r == 10 * g["a"] + g["b"],
    "th_missing_tenths": lambda g, p, r: r == (g["t"] - g["b"]) // 10,
    "decimal": lambda g, p, r: r == _dec_w(g["n"], g["d"]),
    "decimal_test": lambda g, p, r: r == (_F(_dec_h(g["x"]), 100) == _F(g["n"], g["d"])),
    "dec_relation": lambda g, p, r: r == _rel(_dec_h(g["x"]), _dec_h(g["y"])),
    "dec_relation_test": lambda g, p, r: r == (_rel(_dec_h(g["x"]), _dec_h(g["y"])) == g["op"]),
    "tick": lambda g, p, r: r == (_dec_h(g["x"]) - _dec_h(g["start"])) * g["line"]["intervals"] // (_dec_h(g["end"]) - _dec_h(g["start"])),
    "converted": lambda g, p, r: r == g["q"] * {("L", "mL"): 1000, ("kg", "g"): 1000, ("km", "m"): 1000, ("m", "cm"): 100, ("cm", "mm"): 10, ("h", "min"): 60, ("min", "s"): 60, ("yd", "ft"): 3}[(g["from"], g["to"])] + g.get("extra", 0),
    "units_ascending": lambda g, p, r: r == sorted(g["units"], key=lambda u: {"mm": 1, "cm": 10, "m": 1000, "km": 1_000_000}[u]),
    "area": lambda g, p, r: r == g["l"] * g["w"],
    "perimeter": lambda g, p, r: r == 2 * (g["l"] + g["w"]),
    "side_from_area": lambda g, p, r: r == g["A"] // g["l"],
    "square_side": lambda g, p, r: r == g["P"] // 4,
    "area_perimeter": lambda g, p, r: r == [g["l"] * g["w"], 2 * (g["l"] + g["w"])],
    "larger_perimeter": lambda g, p, r: r == [2 * (g["A1"] // g["s1"] + g["s1"]), 4 * _isqrt(g["A2"]),
                                              _rel(2 * (g["A1"] // g["s1"] + g["s1"]), 4 * _isqrt(g["A2"]))],
    "model_difference": lambda g, p, r: r == [g["models"][0][1] - g["models"][1][1], g["models"][0][0]],
    "model_parts_for": lambda g, p, r: r == g["a_n"] * g["model"][0] // g["a_d"],
    "equiv_test_model": lambda g, p, r: r == (_F(g["a_n"], g["a_d"]) == _F(g["model"][1], g["model"][0])),
    "angle_missing": lambda g, p, r: r == g["whole"] - sum(g["known"]),
    "angle_sum": lambda g, p, r: r == sum(g["parts"]),
    "angle_measure": lambda g, p, r: r == (g["ray"][0] if g["base"] == "right" else g["ray"][1]),
    "circle_fraction": lambda g, p, r: r == [g["deg"], 360],
    "turn_degrees": lambda g, p, r: r == 360 * g["n"] // g["d"],
    "count_degrees": lambda g, p, r: r == g["n"],
    "straight_test": lambda g, p, r: r == (abs(g["figure"][0] - g["figure"][1]) == 180),
    "figure_name": lambda g, p, r: r == _figure_name(g["figure"]),
    "from_words": lambda g, p, r: r == _from_words(g["words"]) and _words(r) == g["words"],
    "words_relation_test": lambda g, p, r: r == (_rel(_from_words(g["words"]), g["b"]) == g["op"]),
    "expanded_words_test": lambda g, p, r: r == (sum(c * u for c, u in zip(g["coefs"], g["units"])) == _from_words(g["words"])),
    "other_rectangle": lambda g, p, r: isinstance(r, list) and len(r) == 2 and r[0] * r[1] == g["A"] and sorted(r) != sorted([g["l"], g["A"] // g["l"]]),
    "dec_between": lambda g, p, r: _dec_h(g["x"]) < _dec_h(r) < _dec_h(g["y"]),
    "dec_less": lambda g, p, r: 0 < _dec_h(r) < _dec_h(g["x"]),
    "dec_closest": lambda g, p, r: r in g["cands"] and all(abs(_dec_h(r) - _dec_h(g["x"])) <= abs(_dec_h(c) - _dec_h(g["x"])) for c in g["cands"]),
    "estimate_total": lambda g, p, r: r == sum(_round(n, g["unit"]) for n in g["nums"]),
    "closest_left": lambda g, p, r: r in g["cands"] and all(abs(r - (g["goal"] - g["done1"] - g["done2"])) < abs(c - (g["goal"] - g["done1"] - g["done2"]))
                                                           for c in g["cands"] if c != r),
    "scale_read": lambda g, p, r: r == g["label"] // g["scale"]["intervals"] * g["scale"]["level"],
    "between_units": lambda g, p, r: g["low"] < r < g["q"] * 1000,
    "rounds_to_with_cards": lambda g, p, r: _cards_ok(g, r),
    "plot_tick": lambda g, p, r: r == g["n"] * g["line"]["intervals"] // g["d"] and (g["n"] * g["line"]["intervals"]) % g["d"] == 0,
    "mixed_sum_test": lambda g, p, r: r == (g["wholes"] * g["d"] + sum(g["nums"]) == g["t_w"] * g["d"] + g["t_n"]),
    "more_than_one": lambda g, p, r: r == (g["k"] * g["a_n"] > g["a_d"]),
    "multiple_with_factor": lambda g, p, r: r == (g["m"] % g["of"] == 0 and g["m"] % g["k"] == 0),
    "model_sum": lambda g, p, r: r == [sum(s[1] for s in g["shapes"]), g["shapes"][0][0]],
    "place_quotient_test": lambda g, p, r: r == (g["a"] // g["b"] == g["c"]),
    "chain_mul_div": lambda g, p, r: r == g["a"] * g["b"] // g["c"] and g["a"] * g["b"] % g["c"] == 0,
    "chain_mul_add": lambda g, p, r: r == g["n"] * g["p1"] + g["n"] * g["p2"],
    "chain_mul_group": lambda g, p, r: r == _leftover(g["story"], g["rows"] * g["per_row"], g["size"]),
    "chain_sub_div": lambda g, p, r: r == _leftover(g["story"], g["total"] - g["used"], g["size"]),
    "angle_equation_straight": lambda g, p, r: r in (f"180 − {g['known'][0]} = {g['letter']}", f"{g['known'][0]} + {g['letter']} = 180"),
    "angle_equation": lambda g, p, r: r in (f"{g['whole']} − {g['known'][0]} = {g['letter']}", f"{g['known'][0]} + {g['letter']} = {g['whole']}"),
    "angle_equation_solve": lambda g, p, r: isinstance(r, list) and len(r) == 2 and r[1] == g["whole"] - g["known"][0] and r[0] in (
        f"{g['whole']} − {g['known'][0]} = {g['letter']}", f"{g['known'][0]} + {g['letter']} = {g['whole']}"),
    "equations_mul_div": lambda g, p, r: isinstance(r, list) and len(r) == 2 and r[0] in (f"{g['a']} × {g['b']} = {g['a'] * g['b']}", f"{g['b']} × {g['a']} = {g['a'] * g['b']}")
        and r[1] in (f"{g['a'] * g['b']} ÷ {g['c']} = {g['letter']}", f"{g['c']} × {g['letter']} = {g['a'] * g['b']}"),
    "frac_relation_model": lambda g, p, r: r == _rel(_F(g["models"][0][1], g["models"][0][0]), _F(g["models"][1][1], g["models"][1][0])),
    "fracs_from_models": lambda g, p, r: r == [[g["models"][0][1], g["models"][0][0]], [g["models"][1][1], g["models"][1][0]]],
    "frac_relation_model_write": lambda g, p, r: r == [g["models"][0][1], g["models"][0][0], g["models"][1][1], g["models"][1][0],
                                                       _rel(_F(g["models"][0][1], g["models"][0][0]), _F(g["models"][1][1], g["models"][1][0]))],
    "dec_less_model": lambda g, p, r: 0 < _dec_h(r) < g["model"][1] * (100 // g["model"][0]),
    "perimeter_units": lambda g, p, r: r == [2 * (g["l"] + g["w"]), g["unit"]],
    "area_units": lambda g, p, r: r == [g["l"] * g["w"], "square " + g["unit"]],
    "frac_add_equation": lambda g, p, r: r == f"{g['nums'][0]}/{g['d']} + {g['nums'][1]}/{g['d']} = {sum(g['nums'])}/{g['d']}",
    "to_whole": lambda g, p, r: r == [g["d"] - g["n"], g["d"]],
    "th_expr": lambda g, p, r: r == [10 * g["a"], g["b"]],
    "th_expr_model": lambda g, p, r: r == [10 * g["models"][0][1], g["models"][1][1]],
    "model_product_test": lambda g, p, r: r == (len(g["shapes"]) == g["k"] and all(s == [g["a_d"], g["a_n"]] for s in g["shapes"])),
    "circle_degrees": lambda g, p, r: r == 360,
    "relation": lambda g, p, r: r == _rel(g["a"], g["b"]),
    "chain_times_join_group": lambda g, p, r: r == _leftover(g["story"], g["a"] + g["k"] * g["a"], g["size"]),
    "chain_add_div": lambda g, p, r: r == _leftover(g["story"], g["a"] + g["b"], g["size"]),
    "chain_add_sub": lambda g, p, r: r == sum(g["nums"]) - g["used"],
    "improper": lambda g, p, r: r == [g["w"] * g["d"] + g["n"], g["d"]],
    "to_mixed": lambda g, p, r: r == _mixed(g["n"], g["d"]),
    "hours_minutes": lambda g, p, r: r == g["w"] * 60 + 60 // g["d"] * g["n"],
    "lengths_ascending": lambda g, p, r: r == sorted(q * {"in": 1, "ft": 12, "yd": 36}[u] for q, u in zip(g["qs"], g["units"])),
    "dec_ascending": lambda g, p, r: r == sorted(g["xs"], key=_dec_h),
    "frac_ascending": lambda g, p, r: r == sorted([g["f1"], g["f2"], g["f3"]], key=lambda f: _F(f[0], f[1])),
    "from_expanded": lambda g, p, r: r == sum(g["terms"]),
    "missing_whole_times": lambda g, p, r: r == g["m"] * g["c_n"] // g["a_n"] and (g["m"] * g["c_n"]) % g["a_n"] == 0,
    "equation_total": lambda g, p, r: r in (f"{g['k']} × {g['each']} = {g['letter']}", f"{g['each']} × {g['k']} = {g['letter']}"),
    "whole_minus_times": lambda g, p, r: r == _mixed(g["whole"] * g["a_d"] - g["k"] * g["a_n"], g["a_d"]),
    "equation_and_answer": lambda g, p, r: isinstance(r, list) and len(r) == 2 and r[1] == g["total"] // g["each"] and r[0] in (
        f"{g['total']} ÷ {g['each']} = {g['letter']}", f"{g['each']} × {g['letter']} = {g['total']}"),
}

# ---- single-step problems (anchors written where missing, P step 4): the result of one production on given inputs
def _one_step(prod):
    def chk(g, p, r):
        vals = [g[f"in{i}"] for i in range(len(g))]
        return prod["run"](vals) == r if "run" in prod else prod["check"](vals, r)
    return chk

for _k, _v in PRODUCTIONS.items():
    CHECKERS[f"step:{_k}"] = _one_step(_v)


def _where_step(name):
    """A where-step's single-step problem (family step:aux:<operation>[:<method>:<positions>], note 151 §5): the
    work so far is on the page and the operation's inputs are to be chosen; a choice is accepted when the
    operation on it gives what it gives on the inputs the method chooses (the problem's params)."""
    prod = PRODUCTIONS[name.split(":")[2]]

    def value(g, ref):
        _, _, rest = ref.partition(":")
        k, _, comp = rest.partition("#")
        return g[k][int(comp)] if comp else g[k]

    def chk(g, p, r):
        vals = [value(g, ref) for ref in p["inputs"]]
        return prod["run"](vals) == r if "run" in prod else prod["check"](vals, r)
    return chk


class _Checkers(dict):
    """The checkers by name; a where-step's is made from its name (its keys come from the traces)."""
    def get(self, k, d=None):
        return _where_step(k) if k.startswith("step:aux:") else super().get(k, d)


CHECKERS = _Checkers(CHECKERS)


# ---- one decision, one production (note 77 rules 1 and 3; decision "A computed decision is one unit,
# keyed by its feature"). A choose production with a run is typed by (choose, goal, feature, option set):
# the option picked is its result, not its key. These groups were registered one production per option
# (picks) and are one test each; the first name stands for the group.
ONE_DECISION = {
    'card.decide_places_free': ['card.decide_places_free'],
    'dist.decide_from_candidate': ['dist.decide_from_candidate', 'dist.decide_from_number'],
    'add.decide_carry': ['add.decide_carry', 'add.decide_no_carry'],
    'ang.decide_inner': ['ang.decide_inner', 'ang.decide_outer'],
    'card.decide_fits_high': ['card.decide_fits_high', 'card.decide_too_big'],
    'card.decide_fits_low': ['card.decide_fits_low', 'card.decide_too_small'],
    'card.decide_high_binds': ['card.decide_high_binds', 'card.decide_high_free'],
    'card.decide_low_binds': ['card.decide_low_binds', 'card.decide_low_free'],
    'cmp.decide_keep': ['cmp.decide_keep', 'cmp.decide_take'],
    'cmp.decide_more_places': ['cmp.decide_more_places', 'cmp.decide_same_places'],
    'cmp.decide_next_place': ['cmp.decide_next_place', 'cmp.decide_settled'],
    'cnt.decide_keep': ['cnt.decide_keep', 'cnt.decide_try_again'],
    'div.decide_divide': ['div.decide_divide', 'div.decide_zero'],
    'fac.decide_go_on': ['fac.decide_go_on', 'fac.decide_pair'],
    'fac.decide_stop': ['fac.decide_stop', 'fac.decide_try'],
    'frac.decide_num_same': ['frac.decide_num_same', 'frac.decide_num_scale', 'frac.decide_num_scale_both'],
    'frac.decide_same': ['frac.decide_same', 'frac.decide_scale_both', 'frac.decide_scale_one'],
    'ins.decide_here': ['ins.decide_here', 'ins.decide_lower'],
    'mix.decide_keep': ['mix.decide_keep', 'mix.decide_make_whole'],
    'mix.decide_no_trade': ['mix.decide_no_trade', 'mix.decide_trade'],
    'mix.decide_wholes_differ': ['mix.decide_wholes_differ', 'mix.decide_wholes_equal'],
    'ord.decide_next_place': ['ord.decide_next_place', 'ord.decide_settled'],
    'pv.decide_no_term': ['pv.decide_no_term', 'pv.decide_term'],
    'rem.decide_drop': ['rem.decide_drop', 'rem.decide_round_up'],
    'rnd.decide_down': ['rnd.decide_down', 'rnd.decide_up'],
    'rnd.decide_down_half': ['rnd.decide_down_half', 'rnd.decide_up_half'],
    'sub.decide_lend_here': ['sub.decide_lend_here', 'sub.decide_look_further'],
    'sub.decide_no_regroup': ['sub.decide_no_regroup', 'sub.decide_regroup'],
}
# old name -> (production, the option it used to pick): kept for the anchor reasons (tools/split_anchor.py)
MERGED = {}
for _canon, _members in ONE_DECISION.items():
    for _m in _members:
        MERGED[_m] = (_canon, PRODUCTIONS[_m]["picks"])
    PRODUCTIONS[_canon] = {k: v for k, v in PRODUCTIONS[_canon].items() if k != "picks"}
    for _m in _members[1:]:
        del PRODUCTIONS[_m]
# Declared finite input domains (note 77, "The declared input domain"; note 137): every input tuple the step
# takes, where each input is a symbol from a finite set (a relation sign, a truth value, a side, a digit). The
# tuples are the carrier's values that the production's bounds admit (construct.finite_units refuses any other).
PRODUCTIONS["cnt.decide_keep"]["domain"] = [[a] for a in "<=>"] + [[a, b] for a in "<=>" for b in "<=>"]
_CARRIERS = {"sign": ["<", "=", ">"], "truth": [True, False], "side": ["left", "right"], "digit": list(range(10))}
for _rule, (_carrier, _arity) in {
        "card.decide_places_free": ("sign", 1), "card.decide_fits_high": ("sign", 1), "card.decide_fits_low": ("sign", 1),
        "card.decide_high_binds": ("sign", 1), "card.decide_low_binds": ("sign", 1), "cmp.decide_keep": ("sign", 1),
        "cmp.decide_more_places": ("sign", 1), "cmp.decide_next_place": ("sign", 1), "dist.decide_from_candidate": ("sign", 1),
        "frac.via_gap": ("sign", 1), "ins.decide_here": ("sign", 1), "mix.decide_wholes_differ": ("sign", 1),
        "rnd.decide_down_half": ("sign", 1), "test.is_equal": ("sign", 1), "test.is_greater": ("sign", 1),
        "test.is_less": ("sign", 1), "test.relation": ("sign", 2), "fac.decide_go_on": ("truth", 1),
        "logic.and": ("truth", 2), "logic.and_not": ("truth", 2), "ang.decide_inner": ("side", 1),
        "pv.decide_no_term": ("digit", 1), "sub.decide_lend_here": ("digit", 1), "test.ends_0_or_5": ("digit", 1)}.items():
    _p = PRODUCTIONS[_rule]
    PRODUCTIONS[_rule]["domain"] = [list(t) for t in itertools.product(_CARRIERS[_carrier], repeat=_arity)
                                    if _p.get("in_bounds", lambda v: True)(list(t))]

# Steps whose input is a symbol of a finite carrier on D (note 128 §4, resolved 2026-12-03): each takes only
# the values the carrier has, so its whole domain is declared and note 137 decides how it is posed.
#   a digit: the digit raised, cleared, tested for even, read for rounding, or moved up a place as ten more
for _rule in ("pv.digit_up", "pv.zero_out", "test.even", "rnd.decide_down", "pv.add_ten"):
    PRODUCTIONS[_rule]["domain"] = [[d] for d in range(10) if PRODUCTIONS[_rule]["in_bounds"]([d])]
#   the digit lent from: a place's digit, or the 10 a place holds after it was lent to
#   the hundred-thousands term is written for the digit in that place, and only a digit that is not zero
#   (a zero writes no term); a count of ten or more is a million or more, written as a millions term
PRODUCTIONS["pv.term_hundred_thousands"]["domain"] = [[d] for d in range(1, 10)]
#   a double recalled as a fact: a count of at most 12 (a larger one is not doubled from memory, LOG item 82)
PRODUCTIONS["mul.double"]["domain"] = [[n] for n in range(10)]
#   a square fact recalled: the squares of the times table, 1 × 1 to 10 × 10
PRODUCTIONS["mul.square_fact"]["domain"] = [[n * n] for n in range(1, 11)]
#   where each fraction falls against one half, a sign each
PRODUCTIONS["frac.via_benchmark"]["domain"] = [[a, b] for a in "<=>" for b in "<=>" if PRODUCTIONS["frac.via_benchmark"]["in_bounds"]([a, b])]
#   two metric length units; one unit's factor to the next smaller
PRODUCTIONS["unit.compare"]["domain"] = [[a, b] for a in ("mm", "cm", "m", "km") for b in ("mm", "cm", "m", "km")]
PRODUCTIONS["unit.factor"]["domain"] = [list(t) for t in (("L", "mL"), ("kg", "g"), ("km", "m"), ("m", "cm"), ("cm", "mm"),
                                                          ("h", "min"), ("min", "s"), ("yd", "ft"), ("ft", "in"))]
#   a shape named by its sides
PRODUCTIONS["geo.side_count"]["domain"] = [["triangle"], ["square"], ["rectangle"]]
#   the unit of a place (10 to 1,000,000), halved to find the halfway mark
PRODUCTIONS["pv.half_unit"]["domain"] = [[10 ** k] for k in range(1, 7)]
#   the digits of the places a chart's numbers leave empty: two to six places (the widest chart D shows
#   holds six, pv.count_places)
PRODUCTIONS["pv.all_zero"]["domain"] = [[0] * k for k in range(2, 7)]

# test.zero asks whether anything is left over when a number is shared into groups of a trial divisor; every
# trial divisor is below 10 (fac.decide_try tries partners under 10; the leftovers of division by a digit are
# less than the digit), so what is left is 0 to 8 (note 137 §5)
PRODUCTIONS["test.zero"]["domain"] = [[v] for v in range(9)]

# ---- port sorts (note 69 §5; procedure/construct.py 'port sorts'): the sort of carrier each input takes
# A sort is the shape of a value as the display carries it. Each production's signatures are the sorts its
# in_bounds admits, as its steps use them in the bank and in the families' draws over Θ; a variadic tail
# takes one or more of its sort.
import re as _re_ports
SORTS = {
    'truth': lambda x: isinstance(x, bool),
    'number': lambda x: (isinstance(x, int) and not isinstance(x, bool)) or (isinstance(x, str) and bool(_re_ports.fullmatch(r'\d+', x))),
    'decimal': lambda x: isinstance(x, str) and bool(_re_ports.fullmatch(r'\d*\.\d+', x)),
    'fraction': lambda x: isinstance(x, str) and bool(_re_ports.fullmatch(r'\d+/\d+', x)),
    'word': lambda x: isinstance(x, str) and not _re_ports.fullmatch(r'\d+|\d*\.\d+|\d+/\d+', x),
    'numbers': lambda x: isinstance(x, (list, tuple)) and all(isinstance(y, int) and not isinstance(y, bool) for y in x),
    'words': lambda x: isinstance(x, (list, tuple)) and len(x) > 0 and all(isinstance(y, str) for y in x),
    'table': lambda x: isinstance(x, (list, tuple)) and len(x) > 0 and not all(isinstance(y, (int, str)) and not isinstance(y, bool) for y in x),
    'clause': lambda x: isinstance(x, dict) and 'text' in x,
    'figure': lambda x: isinstance(x, dict) and 'text' not in x,
}
PORTS = {
    'add.decide_carry': [["number"]],
    'add.decide_no_carry': [["number"]],
    'add.digit_on': [["number", "number"]],
    'add.fact': [["number", "number"]],
    'ang.decide_inner': [["word"]],
    'ang.decide_outer': [["word"]],
    'ang.full_turn': [["word"]],
    'ang.is_straight': [["numbers"]],
    'ang.read': [["numbers", "word"]],
    'ang.straight': [["clause"]],
    'ans.state': [["decimal*"], ["number", "number", "word*"], ["number", "numbers", "word*"], ["number", "numbers*"], ["number", "word*"], ["number*"], ["numbers", "number", "word*"], ["numbers", "numbers", "word*"], ["numbers*"], ["word", "number*"], ["word*"]],
    'card.decide_fits_high': [["word"]],
    'card.decide_fits_low': [["word"]],
    'card.decide_high_binds': [["word"]],
    'card.decide_high_free': [["word"]],
    'card.decide_low_binds': [["word"]],
    'card.decide_low_free': [["word"]],
    'card.decide_places_free': [["word"]],
    'card.decide_too_big': [["word"]],
    'card.decide_too_small': [["word"]],
    'card.largest_left': [["number*"]],
    'card.put': [["number", "number", "number", "number", "number", "word*"], ["number", "number", "number", "number", "word*"], ["number", "number", "number", "word*"]],
    'card.smallest_left': [["number*"]],
    'cmp.decide_keep': [["word"]],
    'cmp.decide_more_places': [["word"]],
    'cmp.decide_next_place': [["word"]],
    'cmp.decide_same_places': [["word"]],
    'cmp.decide_settled': [["word"]],
    'cmp.decide_take': [["word"]],
    'cmp.digits': [["number", "number"]],
    'cnt.choose': [["number*"]],
    'cnt.decide_keep': [["word*"]],
    'cnt.decide_try_again': [["word{1,2}"]],
    'cnt.intervals': [["figure"]],
    'cnt.items': [["numbers"], ["table"]],
    'cnt.level': [["figure"]],
    'cnt.meth_choose': [["number*"]],
    'cnt.meth_next': [["number*"]],
    'cnt.next': [["number"]],
    'cnt.parts': [["numbers"]],
    'cnt.prev': [["number"]],
    'cnt.shaded': [["numbers"]],
    'cnt.true': [["truth*"]],
    'copy': [["number"]],
    'dec.digits': [["decimal"]],
    'dec.in_units': [["number", "number"]],
    'dec.read': [["decimal"]],
    'dec.read_model': [["numbers"]],
    'dec.write': [["number", "number"]],
    'dist.decide_from_candidate': [["word"]],
    'dist.decide_from_number': [["word"]],
    'div.decide_divide': [["number", "number"]],
    'div.decide_zero': [["number", "number"]],
    'div.fact': [["number", "number"]],
    'div.one': [["number", "number"]],
    'div.qdigit': [["number", "number"]],
    'div.self': [["number", "number"]],
    'eq.write_difference': [["number", "number", "word"]],
    'eq.write_frac_sum': [["number", "number", "number", "number"]],
    'eq.write_product': [["number", "number", "number"]],
    'eq.write_quotient': [["number", "number", "word"]],
    'eq.write_total': [["number", "number", "word"]],
    'fac.decide_go_on': [["truth"]],
    'fac.decide_pair': [["truth"]],
    'fac.decide_stop': [["number", "number"]],
    'fac.decide_try': [["number", "number"]],
    'fac.is_prime': [["number*"]],
    'fac.one': [["number"]],
    'fac.pick_side': [["number"]],
    'fac.recall_pair': [["number"]],
    'frac.as_whole': [["number", "number"]],
    'frac.cmp_like': [["number", "number", "number", "number"]],
    'frac.decide_num_same': [["number", "number"]],
    'frac.decide_num_scale': [["number", "number"]],
    'frac.decide_num_scale_both': [["number", "number"]],
    'frac.decide_same': [["number", "number"]],
    'frac.decide_scale_both': [["number", "number"]],
    'frac.decide_scale_one': [["number", "number"]],
    'frac.meth_common': [["number", "number", "number", "number"]],
    'frac.meth_find_scale': [["number", "number", "number"]],
    'frac.meth_gap': [["number", "number", "number", "number"]],
    'frac.meth_half': [["number", "number", "number", "number"]],
    'frac.meth_numerators': [["number", "number", "number", "number"]],
    'frac.meth_one': [["number", "number", "number", "number"]],
    'frac.meth_tenths': [["number", "number", "number"]],
    'frac.of_parts': [["number", "number"]],
    'frac.via_benchmark': [["word", "word"]],
    'frac.via_gap': [["word"]],
    'frac.via_numerators': [["number", "number", "number", "number"]],
    'frac.whole_as': [["number"]],
    'geo.is_square': [["number", "number"]],
    'geo.name_angle': [["figure"]],
    'geo.rect_sides': [["clause", "clause", "number*"], ["clause*"], ["number*"]],
    'geo.side_count': [["word"]],
    'ins.decide_here': [["word"]],
    'ins.decide_lower': [["word"]],
    'line.tick_unit': [["decimal", "decimal", "number"]],
    'logic.and': [["truth", "truth"]],
    'logic.and_not': [["truth", "truth"]],
    'meth.add_known_first': [["number*"]],
    'meth.add_sides': [["numbers"]],
    'meth.combine_first': [["clause", "clause", "clause"]],
    'meth.double_sum': [["numbers"]],
    'meth.each_then_add': [["clause", "clause", "clause"]],
    'meth.subtract_each': [["number*"]],
    'meth.sum_first': [["clause", "number*"]],
    'meth.times_each': [["clause", "number*"]],
    'meth.twice_each': [["numbers"]],
    'mix.decide_keep': [["number", "number"]],
    'mix.decide_make_whole': [["number", "number"]],
    'mix.decide_no_trade': [["number", "number"]],
    'mix.decide_trade': [["number", "number"]],
    'mix.decide_wholes_differ': [["word"]],
    'mix.decide_wholes_equal': [["word"]],
    'mix.meth_convert': [["number*"]],
    'mix.meth_wholes': [["number*"]],
    'mul.double': [["number"]],
    'mul.fact': [["number", "number"]],
    'mul.one': [["number", "number"]],
    'mul.square_fact': [["number"]],
    'name.periods': [["word"]],
    'name.read': [["word"]],
    'ord.by_digit': [["number*"]],
    'ord.by_places': [["number*"]],
    'ord.decide_next_place': [["numbers"]],
    'ord.decide_settled': [["numbers"]],
    'ord.meth_insert': [["number*"]],
    'ord.meth_line_up': [["number*"]],
    'ord.next': [["number", "number", "number", "number", "numbers*"], ["number", "number", "number", "numbers*"], ["number", "number", "numbers*"]],
    'ord.place': [["number", "number", "number", "number", "word*"], ["number", "number", "number", "word*"], ["number", "number", "word*"], ["word*"], ["number", "number", "number", "number", "number", "word*"], ["numbers", "numbers", "word*"], ["numbers", "numbers", "numbers", "word*"]],
    'pv.add_ten': [["number"]],
    'pv.all_zero': [["number*"]],
    'pv.bring_down': [["number*"]],
    'pv.combine': [["number*"]],
    'pv.compose': [["number*"]],
    'pv.count_places': [["numbers"]],
    'pv.decide_no_term': [["number"]],
    'pv.decide_term': [["number"]],
    'pv.digit_up': [["number"]],
    'pv.div10': [["number*"]],
    'pv.empty_zero': [["number"]],
    'pv.half_unit': [["number"]],
    'pv.ones': [["number"]],
    'pv.place_of': [["numbers", "number"]],
    'pv.place_ratio': [["number", "number"]],
    'pv.split': [["number"]],
    'pv.tens_count': [["number"]],
    'pv.term_hundred_thousands': [["number*"]],
    'pv.term_tens': [["number*"]],
    'pv.place_of_unit': [["number"]],
    'pv.term_hundreds': [["number*"]],
    'pv.term_ten_thousands': [["number*"]],
    'pv.term_thousands': [["number*"]],
    'pv.tenths_as_hundredths': [["number"]],
    'pv.hundredths_as_tenths': [["number"]],
    'pv.times_pow10': [["number", "number"]],
    'pv.unit_product': [["number", "number"]],
    'pv.units_in': [["number", "number"]],
    'pv.zero_out': [["number"]],
    'rect.meth_divide': [["number", "number", "number"]],
    'rect.meth_one': [["number", "number", "number"]],
    'rect.meth_recall': [["number", "number", "number"]],
    'rel.add_to_make': [["clause", "number*"]],
    'rel.area': [["clause*"]],
    'rel.area_side': [["clause*"]],
    'rel.arrays': [["clause"]],
    'rel.equal_groups_total': [["clause", "clause", "number*"], ["clause", "number*"], ["clause*"], ["number*"]],
    'rel.equation_addend': [["clause*"]],
    'rel.how_many_groups': [["clause", "clause", "number*"], ["clause*"], ["number*"], ["clause", "clause", "clause", "number*"]],
    'rel.join': [["clause", "clause", "clause", "number*"], ["clause", "number*"], ["clause*"], ["clause", "clause", "number*"]],
    'rel.missing_part': [["clause", "number*"], ["clause*"]],
    'rel.perimeter': [["clause", "clause", "numbers*"], ["clause", "numbers*"]],
    'rel.same_count': [["clause", "clause", "clause"]],
    'rel.share_equally': [["clause", "clause", "number*"], ["clause*"], ["number*"]],
    'rel.square_area': [["clause*"]],
    'rel.square_perimeter': [["clause", "clause", "number*"], ["number*"]],
    'rel.square_side': [["clause", "number*"]],
    'rel.take_away': [["clause", "number*"], ["clause*"], ["clause", "clause", "number*"]],
    'rem.decide_drop': [["clause", "number"]],
    'rem.decide_round_up': [["clause", "number"]],
    'rnd.decide_down': [["number"]],
    'rnd.decide_down_half': [["word"]],
    'rnd.decide_up': [["number"]],
    'rnd.decide_up_half': [["word"]],
    'rnd.meth_digit': [["number", "number"]],
    'rnd.meth_halfway': [["number", "number"]],
    'sub.decide_lend_here': [["number"]],
    'sub.decide_look_further': [["number"]],
    'sub.decide_no_regroup': [["number", "number"]],
    'sub.decide_regroup': [["number", "number"]],
    'sub.fact': [["number", "number"]],
    'sub.self': [["number", "number"]],
    'test.divides': [["number", "number"]],
    'test.ends_0': [["number"]],
    'test.ends_0_or_5': [["number"]],
    'test.equal': [["number", "number"]],
    'test.even': [["number"]],
    'test.is_equal': [["word"]],
    'test.is_greater': [["word"]],
    'test.is_less': [["word"]],
    'test.relation': [["word", "word"]],
    'test.zero': [["number"]],
    'unit.area': [["clause"]],
    'unit.compare': [["word", "word"]],
    'unit.factor': [["word", "word"]],
    'unit.perimeter': [["clause"]],
}
for _k, _sigs in PORTS.items():
    _to = MERGED.get(_k, (_k,))[0]
    PRODUCTIONS[_to]['ports'] = PRODUCTIONS[_to].get('ports', []) + [s for s in _sigs if s not in PRODUCTIONS[_to].get('ports', [])]


# ---- registry equivalences (note 35 L1: aliases only under declared registry equivalences), read by
# tools/translate.py --record into translation.json (same_task, why) and by procedure/dag.py. Kept here,
# in a kernel file, so that a declaration needs a decision (review dag-builder-review-3 R3-1).
# None declared: under ruling 10 no family is a node, so no containment cycle between families calls for one.
SAME_TASK = {}
