"""Helpers the collected forms' worked solutions share (tools/collected*.py), and the one family they still
solve through a class (round_cards).

Givens that are pictures are displayed objects, dicts of what is drawn, so no count of theirs is on the page as
a number (`draw`): a shape cut into equal parts is {parts, shaded}; a scale or number line is a dict of what is
drawn on it.
"""
import json
import itertools
from teacher import (Trace, ans, chart, compose, column_sub, add_any, add_many, multiply, quotient, compare, count_places, frac_compare, PLACE)

FAMILIES = {}


def family(fid, givens, requested, checker, fixed=None):
    """`fixed`: givens whose value the family's statement settles (the story's
    sentences, the shape named, the picture of a full turn). They are givens of
    every problem of the family, declared here and displayed with the problem."""
    fixed = fixed or {}

    def deco(cls):
        cls.id, cls.requested, cls.checker = fid, requested, checker
        cls.givens = list(givens) + [k for k in fixed if k not in givens]
        cls.fixed = fixed
        tell = getattr(cls, "tell", None)

        def finish(g):
            """Givens as displayed: the story told from the numbers, its pictures drawn, and the family's fixed
            givens."""
            return {**draw(tell(g) if tell else g), **fixed}

        cls.finish = staticmethod(finish)
        if "solve_all" not in cls.__dict__:      # a subclass family runs its own solve
            cls.solve_all = staticmethod(lambda g, _s=cls.solve: _run_all(_s, g))
        if not getattr(cls.solve_all, "admitted", False):
            cls.solve_all = staticmethod(_admitted(cls.solve_all))
        FAMILIES[fid] = cls
        return cls
    return deco


def step_signatures(steps, table=None):
    """Each step's canonical id: its rule, its inputs resolved to givens or to the canonical ids of the
    steps that made them, and its result. Two methods that take the same step share its id (as the item
    compiler, interfaces/src/engine/compile.ts). Ids are interned in `table` (shared across the methods
    compared), so an id is a number and does not grow with the depth of the trace."""
    table = {} if table is None else table
    made, out = {}, set()
    for s in steps:
        def res(x):
            if x.startswith(("given:", "place:")):
                return x
            sid, _, i = x[len("step:"):].partition("#")
            return [made[sid], i]
        key = json.dumps([s["rule"], [res(x) for x in s["inputs"]], s["result"]], sort_keys=True, default=str)
        made[s["id"]] = table.setdefault(key, len(table))
        out.add(made[s["id"]])
    return out


def _admitted(solve_all):
    """Only irredundant methods are admitted (§7.16 rule 11; note 36 defines a route as irredundant: no
    proper part of it succeeds). A method whose steps contain every step of another method is never
    irredundant, so it is not a method of the problem (LOG item 85)."""
    def run(g):
        out = solve_all(g)
        if len(out) < 2:
            return out
        table = {}
        sigs = [step_signatures(t.steps, table) for _, t in out]
        return [m for i, m in enumerate(out)
                if not any(j != i and len(sigs[j]) < len(sigs[i]) and sigs[j] <= sigs[i] for j in range(len(out)))]
    run.admitted = True
    return run


def _run(solve, g, *a, forced=None):
    t = Trace(dict(g))
    t.forced = dict(forced or {})
    solve(t, *a)
    return t


def _run_all(solve, g, *a):
    """Every taught method, each where it applies (§7.16 rule 11): the solution with the first method at every
    choice, then, for each kind of choice it makes, one solution with each other method at the first place that
    kind of choice is made and the first everywhere else. Every method that applies anywhere in the problem is
    written once, without writing every combination of them, which grows as the product of the choices (a list
    of 25 fractions to order), and without writing it again at every place the same kind of choice recurs (a
    divisibility test made for each of 100 numbers). The first is named "taught"; the others by their choice."""
    first = _run(solve, g, *a)
    out, seen = [("taught", first)], set()
    for key, o, opts, label in first.taken:
        for alt in opts[1:]:
            if (key.split("/")[0], alt) in seen:
                continue
            seen.add((key.split("/")[0], alt))
            t = _run(solve, g, *a, forced={key: alt})
            out.append((f"taught: {label} by {alt}", t))
    return out


def tenths_as_hundredths(t, n, ten, hundred):
    """A count of tenths written as hundredths: two taught methods (LOG items 75, 76), finding the scale
    (100 ÷ 10, then times the count) or each tenth is ten hundredths. ten, hundred: the denominators (Refs)."""
    ms = ["find the scale", "each tenth is ten hundredths"]
    m = t.pick(f"tenths/{n.ref}", ms, f"{n.value} tenths as hundredths")
    t.step("frac.meth_find_scale" if m == ms[0] else "frac.meth_tenths", [n, ten, hundred], m,
           (ms, "either works when tenths are written as hundredths"), result=m)
    if m == ms[1]:
        return t.step("pv.tenths_as_hundredths", [n], f"each tenth is ten hundredths: {n.value} tenths = {n.value * 10} hundredths")
    k = quotient(t, hundred, ten, "the hundredths")
    return multiply(t, n, k, "the numerator", "the scale")


# the givens that are pictures, by name, and how each is drawn from the numbers the sampled record gives
_SHAPE = lambda v: {"parts": v[0], "shaded": v[1]}
DRAWN = {"model": _SHAPE, "models": lambda v: [_SHAPE(x) for x in v], "shapes": lambda v: [_SHAPE(x) for x in v],
         "ray": lambda v: {"inner": v[0], "outer": v[1]}, "figure": lambda v: {"rays": v}}


def draw(g):
    """The givens with each picture drawn (a shape, a protractor reading); a picture already drawn is kept. A
    number name is shown as its words, one tile each ("forty-two", "thousand", ...), not as a sentence (P
    "Every skill can be done with pieces")."""
    out = dict(g)
    if isinstance(out.get("words"), str):
        out["words"] = [w.strip(",") for w in out["words"].split()]
    for k, f in DRAWN.items():
        v = out.get(k)
        if isinstance(v, list) and v and not any(isinstance(x, dict) for x in v):
            out[k] = f(v)
    return out


def items(t, name):
    return [t.g(name)[i] for i in range(len(t.givens[name]))]


def digit_value(t, n, digit, what):
    """The value of one digit of n: find its place in the chart, then write it as a number."""
    chart(t, n, what)
    k = t.step("pv.place_of", [t.wholes[n.ref], digit], f"find the {digit.value} in {what}: it is in the {PLACE[t.wholes[n.ref].value.index(digit.value)]}")
    cell = t.charts[n.ref][k.value]
    # the place was found by a step, so it is an input of one term step (LOG item 70); in the ones the digit is its value
    if k.value == 0:
        return cell
    return t.step("pv.term", [cell, k], f"a {digit.value} in the {PLACE[k.value]} is worth {digit.value * 10 ** k.value:,}")


def frac_rel(t):
    return frac_compare(t, t.g("a_n"), t.g("a_d"), t.g("c_n"), t.g("c_d"))


PERIM = ["add the four sides", "double a length plus a width", "double each side and add"]
PERIM_METH = {PERIM[0]: "meth.add_sides", PERIM[1]: "meth.double_sum", PERIM[2]: "meth.twice_each"}


def perim_by(t, xs, m):
    """The perimeter of a rectangle with sides xs (length, width, length, width) by the method m."""
    if m == PERIM[0]:
        return add_many(t, xs, "the sides")
    if m == PERIM[2]:      # double each: add it to itself, as in doubling the sum
        dl = add_any(t, xs[0], xs[0], "the length", "the same again")
        dw = add_any(t, xs[1], xs[1], "the width", "the same again")
        return add_any(t, dl, dw, "two lengths", "two widths")
    half = add_any(t, xs[0], xs[1], "the length", "the width")
    return add_any(t, half, half, "a length and a width", "the same again")      # double it: add it to itself, at any size


# ============================================================ number names, scales, cards
def from_words(t, w):
    per = t.step("name.periods", [w], "split the name's words at “thousand”")
    parts = []
    if per.value[0]:
        th = t.step("name.read", [per[0]], f"read the thousands: “{' '.join(per.value[0])}”")
        parts.append(t.step("name.thousand", [th], f"{th.value} thousand is {th.value * 1000:,}"))
    if per.value[1]:
        parts.append(t.step("name.read", [per[1]], f"read the rest: “{' '.join(per.value[1])}”"))
    return parts[0] if len(parts) == 1 else add_any(t, parts[0], parts[1], "the thousands", "the rest")


@family("round_cards", ["cards", "target", "unit", "want"], "the (greatest, least or any) number made of all the cards that rounds to target at the nearest unit", "rounds_to_with_cards")
class RoundCards:
    @staticmethod
    def solve(t, digits=None):
        """The numbers that round to target lie from lo = target − unit/2 to hi = target + unit/2 − 1. Place
        cards from the highest place. While the number so far matches lo's digits, a card must be at least
        lo's digit in its place; while it matches hi's digits, at most hi's digit. Try the cards from the
        largest down for the greatest number, from the smallest up for the least, and any card for some
        number (one trace per number it can be). If no card is left that fits a place, the card in the
        place before comes back out and the next one is tried there."""
        half = t.step("pv.half_unit", [t.g("unit")], f"half of {t.givens['unit']:,} is {t.givens['unit'] // 2:,}")
        L = column_sub(t, t.g("target"), half, "the target", "half the unit")      # the least number in the range, in the chart
        up = add_any(t, t.g("target"), half, "the target", "half the unit")
        hi = t.step("cnt.prev", [up], f"{up.value:,} already rounds up to the next {t.givens['unit']:,}; the largest that rounds to {t.givens['target']:,} is {up.value - 1:,}")
        H = chart(t, hi, "the greatest number in the range")
        lo_v = int("".join(str(c.value) for c in reversed(L)))
        want, cards = t.givens["want"], t.givens["cards"]
        lopts = (["it fits", "too small"], f"the card is at least the digit of the least number in this place")
        hopts = (["it fits", "too big"], f"the card is at most the digit of the greatest number in this place")

        def order(left, k):
            if want == "any" and digits == "shown":
                return list(left)          # the cards in the order they are shown, backing up when stuck
            if want == "any":
                return [digits[k]]
            return sorted(left, reverse=(want == "greatest"))

        def place(k, picked, tight_lo, tight_hi, free=()):
            """Fill place k (0 = the highest place the cards fill, len(cards) - 1 from the ones). Returns the
            cards placed from here on, or None if stuck."""
            left = list(cards)
            for p_ in picked:
                left.remove(p_.value)
            pk = len(cards) - 1 - k
            where = f"the {PLACE[pk]}"
            tried = []
            for c in order(left, k):
                cref = t.g("cards")[cards.index(c)]
                untried = [x for x in left if x not in tried]
                if want in ("greatest", "least") and len(untried) > 1:
                    pick = "card.largest_left" if want == "greatest" else "card.smallest_left"
                    t.step(pick, [t.g("cards")[cards.index(x)] for x in untried],
                           f"the {'largest' if want == 'greatest' else 'smallest'} card not yet tried here: {c}", result=c)
                tried.append(c)
                rl = rh = "<"
                lic = []
                if tight_lo:
                    rl = t.step("cmp.digits", [cref, L[pk]], f"{c} against {L[pk].value}, the {PLACE[pk]} of {lo_v:,}")
                    if rl.value == "<":
                        t.step("card.decide_fits_low", [rl], f"{c} is less than {L[pk].value}: the number would be below {lo_v:,}", lopts)
                        continue
                    lic.append(t.step("card.decide_fits_low", [rl], f"{c} is not less than {L[pk].value}", lopts))
                if tight_hi:
                    rh = t.step("cmp.digits", [cref, H[pk]], f"{c} against {H[pk].value}, the {PLACE[pk]} of {hi.value:,}")
                    if rh.value == ">":
                        t.step("card.decide_fits_high", [rh], f"{c} is more than {H[pk].value}: the number would be above {hi.value:,}", hopts)
                        continue
                    lic.append(t.step("card.decide_fits_high", [rh], f"{c} is not more than {H[pk].value}", hopts))
                # the checks here, and the decisions that freed the bounds, let the card go here (review 9 L-2)
                if pk == 0:
                    # the last card left is the only one that can go here: no rival, no step (LOG items 26, 81)
                    return [cref]
                lrefs = [t.g("cards")[cards.index(x)] for x in left]
                d = t.step("card.put", [cref, *lrefs], f"put the {c} in {where}" + ("" if tight_lo or tight_hi else ": the number is already inside the range, so the card fits"))
                # the checks here, and the decisions that freed the bounds, are what the card waits on, not pieces it takes
                t.steps[-1]["after"] = list(dict.fromkeys(t.steps[-1].get("after", []) + [x.ref.partition("#")[0] for x in [*lic, *free]]))
                # does each bound still bind the places below? only while the digits so far equal its digits (LOG item 48)
                bopts = (["still binds", "no longer binds"], "the card equals the bound's digit in this place")
                nlo, nhi = tight_lo and rl.value == "=", tight_hi and rh.value == "="
                nfree = list(free)
                if tight_lo:
                    bl = t.step("card.decide_binds", [rl],
                           f"{c} equals {L[pk].value}: the least number still limits the next place" if nlo else
                           f"{c} is more than {L[pk].value}: the number is above {lo_v:,} whatever comes next", bopts)
                    if not nlo:
                        nfree.append(bl)
                if tight_hi:
                    bh = t.step("card.decide_binds", [rh],
                           f"{c} equals {H[pk].value}: the greatest number still limits the next place" if nhi else
                           f"{c} is less than {H[pk].value}: the number is below {hi.value:,} whatever comes next", bopts)
                    if not nhi:
                        nfree.append(bh)
                rest = place(k + 1, picked + [d[0]], nlo, nhi, nfree)
                if rest is not None:
                    return [d[0]] + rest
            return None

        if len(H) > len(cards):
            raise ValueError("the greatest number in the range has more places than the cards: no collected problem asks this")
        picked = place(0, [], True, True, [])
        return ans(t, [compose(t, picked, "the number")])

    def solve_all(g):
        if g["want"] != "any":
            return [("taught", _run(RoundCards.solve, g))]
        u = g["unit"]
        nums = sorted({int("".join(map(str, q))) for q in itertools.permutations(g["cards"])
                       if q[0] and (int("".join(map(str, q))) + u // 2) // u * u == g["target"]})
        out = [(f"taught: {n}", _run(RoundCards.solve, g, [int(c) for c in str(n)])) for n in nums]
        # the order of trying is free (LOG item 35): a route that tries the cards as they are shown meets
        # cards that do not fit, and backs up (review 3 M3). It is admitted only where it is irredundant,
        # that is, where it does not contain a route that places the cards directly (LOG item 85)
        shown = _run(RoundCards.solve, g, "shown")
        if any(s["rule"] in ("card.decide_fits_low", "card.decide_fits_high") for s in shown.steps):
            out.append((f"taught: the cards in the order shown, {shown.steps[-1]['result']}", shown))
        return out


