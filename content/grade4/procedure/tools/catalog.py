"""Grade 4 families (note 39 S4): each sampled item's problem in our own words.

A family is the problem, not the publisher's format (S5; note 15 §7.18
rule 1). Where the source asks for a value, the family asks for that
value. Where the source's stem quantifies over its answer options ("which
comparison is true?", "which number rounds to 17,000?"), the obligation it
samples is a test of one statement, so the family is that test on one
candidate (LOG item 2).

Each family: givens, requested, params (declared ranges, machine-readable),
checker (a name in productions.CHECKERS), draw (a generator inside the
declared ranges) and solve (the taught method, written as a Trace). A
family whose problem has several right answers writes one trace per answer
(`solve_all`).

Givens that are pictures are displayed objects: a shape cut into equal
parts is [parts, shaded]; a scale or number line is a dict of what is drawn
on it; a protractor reading is the pair [inner scale, outer scale] where
the ray crosses. A story is a list of sentences, each with its text and
the situation it describes; recognising what a sentence asks for is a
step of the trace. Revised after the first trace review
(the first trace review).
"""
import inspect
import json
import itertools
from teacher import (Ref, times_one, Trace, missing_part_of, choose_checked, ans, against_half, range_method, RANGE_METHODS, mix_method, MIX_METHODS, setup, unknown, make_wholes, chart, compose, as_number, term, expanded, column_add, column_sub,
                     add_any, sub_any, sub_many, add_many, multiply, divide, quotient, divides, partner, pair_decision, factor_pairs, compare_big, count_places,
                     round_to, common_scale, frac_compare, to_improper, compare_mixed, mixed_add, mixed_sub,
                     mixed_answer, read_dec, PLACE, P, REL_WHY, unit_counts, of_parts, read_rel, TERM, missing_part_fact, whole_as, combine)

FAMILIES = {}


def family(fid, givens, requested, params, checker, fixed=None):
    """`fixed`: givens whose value the family's statement settles (the story's
    sentences, the shape named, the picture of a full turn). They are givens of
    every problem of the family, declared here and displayed with the problem."""
    fixed = fixed or {}

    def deco(cls):
        # Θ is the support of the draw over its parameters: the draw's arguments, each with its declared
        # values (§7.18 rule 12; TRANSLATE.md §4). A declared range of a given that is not an argument
        # describes the givens and is kept apart (`ranges`); tools/pool.py records the values the pool takes.
        # An argument whose default is None only pins an instance inside the support (a source's number);
        # any other argument is a parameter and must be declared.
        sig = inspect.signature(cls.draw)
        args = {k: p for k, p in sig.parameters.items() if k != "r" and p.kind == p.POSITIONAL_OR_KEYWORD}
        undeclared = [k for k, p in args.items() if p.default is not None and k not in params]
        if undeclared:
            raise SystemExit(f"family {fid}: draw arguments {undeclared} are parameters and must be declared")
        cls.id, cls.requested, cls.checker = fid, requested, checker
        cls.params = {k: v for k, v in params.items() if k in args}
        cls.ranges = {k: v for k, v in params.items() if k not in args}
        cls.givens = list(givens) + [k for k in fixed if k not in givens]
        cls.fixed = fixed
        orig = cls.draw
        tell = getattr(cls, "tell", None)

        def finish(g):
            """Givens as displayed: the story told from the numbers, and the family's fixed givens."""
            return {**(tell(g) if tell else g), **fixed}

        def draw(*a, **k):
            g = orig(*a, **k)
            return finish(g) if g else g
        cls.draw = staticmethod(draw)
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
            if x.startswith("given:"):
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
    """One trace per taught method (§7.16 rule 11): where a step admits more than one method
    (Trace.pick), run each, depth first. The first is named "taught"; the others by their choices."""
    out, stack = [], [{}]
    while stack:
        forced = stack.pop()
        t = _run(solve, g, *a, forced=forced)
        for n, (key, o, opts, label) in enumerate(t.taken):
            if key in forced:
                continue
            prefix = {k: x for k, x, _, _ in t.taken[:n]}
            for alt in opts[1:]:
                stack.append({**prefix, key: alt})
        alts = [f"{label} by {o}" for key, o, opts, label in t.taken if o != opts[0]]
        out.append(("taught: " + ", ".join(alts) if alts else "taught", t))
    return out


def Pt(text, *asks):
    """A part of a story: a clause of the displayed text and the relations it states (productions.py, stories)."""
    return {"text": text, "asks": list(asks)}


def tenths_as_hundredths(t, n, ten, hundred):
    """A count of tenths written as hundredths: two taught methods (4.NF.5; LOG items 75, 76), finding the scale
    (100 ÷ 10, then times the count) or each tenth is ten hundredths. ten, hundred: the denominators (Refs)."""
    ms = ["find the scale", "each tenth is ten hundredths"]
    m = t.pick(f"tenths/{n.ref}", ms, f"{n.value} tenths as hundredths")
    t.step("frac.meth_find_scale" if m == ms[0] else "frac.meth_tenths", [n, ten, hundred], m,
           (ms, "either works when tenths are written as hundredths"), result=m)
    if m == ms[1]:
        return t.step("pv.times10", [n], f"each tenth is ten hundredths: {n.value} tenths = {n.value * 10} hundredths")
    k = quotient(t, hundred, ten, "the hundredths")
    return multiply(t, n, k, "the numerator", "the scale")


def hundredths_as_tenths(t, h, ten, hundred):
    """A count of hundredths (a multiple of ten) written as tenths: item 76's two methods in reverse (LOG item 77):
    find the scale (100 ÷ 10) and divide by it, or ten hundredths make a tenth."""
    ms = ["find the scale", "each tenth is ten hundredths"]
    m = t.pick(f"tenths/{h.ref}", ms, f"{h.value} hundredths as tenths")
    t.step("frac.meth_find_scale" if m == ms[0] else "frac.meth_tenths", [h, ten, hundred], m,
           (ms, "either works when hundredths are written as tenths"), result=m)
    if m == ms[1]:
        return t.step("pv.tenths_of", [h], f"ten hundredths make a tenth: {h.value} hundredths = {h.value // 10} tenths")
    k = quotient(t, hundred, ten, "the hundredths in a tenth")
    return quotient(t, h, k, "the hundredths")


def rel_div(t, sit, total, k, why, what):
    """A quotient whose relation is read from a figure or from quantities found (review 13 S-2)."""
    o, xs = read_rel(t, sit, [total, k], why)
    return unknown(t, o.value, xs, lambda a, b: quotient(t, a, b, what))


def rel_mul(t, a, b, why, wa, wb):
    """A product of equal groups read from a figure or from quantities found (review 13 S-2)."""
    _, xs = read_rel(t, "equal_groups_total", [a, b], why)
    return multiply(t, xs[0], xs[1], wa, wb)


def A(situation, q, **kw):
    return {"situation": situation, "q": list(q), **kw}


def ndig(r, k):
    return r.randint(10 ** (k - 1), 10 ** k - 1)


def items(t, name):
    return [t.g(name)[i] for i in range(len(t.givens[name]))]


def leftover(t, part, q, rem):
    """What the story does with what is left over: one more group for it, or leave it out."""
    opts = (["one more for what is left", "drop what is left"], "what the question says about every item")
    if P._leftover_kind(part.value) == "must_fit":
        t.step("rem.decide_drop", [part, rem], f"{rem.value} are left over and every one must go somewhere: one more", opts)
        return t.step("cnt.next", [q], f"{q.value} + 1")
    t.step("rem.decide_drop", [part, rem], f"the {rem.value} left over cannot fill another, and only full ones count", opts)
    return q


# ============================================================ whole-number operations
@family("add_multi", ["a", "b"], "the sum a + b", {"a_digits": {"range": [3, 6]}, "b_digits": {"range": [3, 6]}}, "sum")
class AddMulti:
    def draw(r, a_digits=5, b_digits=4):
        return {"a": ndig(r, a_digits), "b": ndig(r, b_digits)}

    def solve(t):
        return ans(t, [as_number(t, column_add(t, t.g("a"), t.g("b")), "the sum")])


@family("sub_multi", ["a", "b"], "the difference a − b", {"a_digits": {"range": [4, 6]}, "b_digits": {"range": [3, 5]}}, "difference")
class SubMulti:
    def draw(r, a_digits=5, b_digits=4):
        a, b = ndig(r, a_digits), ndig(r, b_digits)
        return {"a": max(a, b), "b": min(a, b)} if a != b else None

    def solve(t):
        return ans(t, [as_number(t, column_sub(t, t.g("a"), t.g("b")), "the difference")])


@family("add_missing", ["a", "s", "story"], "the missing addend: a + ? = s, shown as an equation", {"a_digits": {"values": [3]}, "s_digits": {"values": [3, 4]}}, "missing_addend")
class AddMissing:
    def draw(r, a_digits=3, s_digits=4):
        # the sum three or four digits (MCAS-2018-2, MCAS-2021-10: 147 + ? = 325; LOG item 88)
        a, s = ndig(r, a_digits), ndig(r, s_digits)
        return {"a": a, "s": s} if s > a else None

    def tell(g):
        # the item names an addend and a sum, no context: an equation (LOG item 58; review 14 L-3)
        return {**g, "story": [Pt(f"{g['a']:,} + □ = {g['s']:,}. What number goes in the box?", A("equation_addend", [g["s"], g["a"]]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        n = unknown(t, o.value, xs, lambda w, k: as_number(t, column_sub(t, w, k, "the sum", "the addend given"), "the missing number"))
        return ans(t, [n])


@family("mul_1digit", ["a", "b"], "the product a × b", {"a_digits": {"range": [2, 5]}, "b": {"range": [2, 9]}}, "product")
class Mul1Digit:
    def draw(r, a_digits=4, b=None):
        return {"a": ndig(r, a_digits), "b": b or r.randint(2, 9)}

    def solve(t):
        return ans(t, [multiply(t, t.g("a"), t.g("b"))])


@family("mul_2by2", ["a", "b"], "the product a × b", {"a": {"range": [11, 99]}, "b": {"range": [11, 99]}}, "product")
class Mul2by2:
    def draw(r):
        return {"a": r.randint(11, 99), "b": r.randint(11, 99)}

    def solve(t):
        return ans(t, [multiply(t, t.g("a"), t.g("b"))])


@family("mul_area_model", ["a", "b"], "the product a × b, from the parts of an area model",
        {"a": {"range": [11, 99]}, "b": {"range": [11, 99]}}, "product")
class MulAreaModel:
    def draw(r):
        a, b = r.randint(11, 99), r.randint(11, 99)
        return {"a": a, "b": b} if a % 10 and b % 10 else None

    def solve(t):
        return ans(t, [multiply(t, t.g("a"), t.g("b"))], "the parts of the area model added: that is the product")


@family("mul_tens_by_ones", ["x", "y"], "one part of an area model: a multiple of ten times a one-digit number",
        {"x": {"values": [10, 20, 30, 40, 50, 60, 70, 80, 90]}, "y": {"range": [1, 9]}}, "partial_product")
class MulTensByOnes:
    def draw(r):
        return {"x": 10 * r.randint(1, 9), "y": r.randint(1, 9)}

    def solve(t):
        return ans(t, [multiply(t, t.g("x"), t.g("y"))])


@family("mul_test", ["a", "b", "c"], "whether a × b = c", {"a_digits": {"range": [3, 4]}, "b": {"range": [2, 9]}}, "product_test")
class MulTest:
    def draw(r, a_digits=4):
        a, b = ndig(r, a_digits), r.randint(2, 9)
        # half the statements are true; a false one is off by 1, 10, 50 or 100 either way
        # (a released item is off by 50; LOG item 83)
        off = 0 if r.randint(0, 1) == 0 else r.choice([-1, 1]) * r.choice([1, 10, 50, 100])
        return {"a": a, "b": b, "c": a * b + off}

    def solve(t):
        p = multiply(t, t.g("a"), t.g("b"))
        return ans(t, [t.step("test.equal", [p, t.g("c")], f"the product is {p.value:,}; the statement says {t.givens['c']:,}")])


@family("div_1digit", ["a", "b"], "the quotient and remainder of a ÷ b", {"a_digits": {"range": [3, 5]}, "b": {"range": [2, 9]}}, "quotient_remainder")
class Div1Digit:
    def draw(r, a_digits=4, b=None, q=None, rem=None):
        if q is not None:
            b = r.randint(max(rem + 1, 2), 9)
            a = q * b + rem
            return {"a": a, "b": b} if len(str(a)) == a_digits else None
        return {"a": ndig(r, a_digits), "b": b or r.randint(2, 9)}

    def solve(t):
        q, rem = divide(t, t.g("a"), t.g("b"))
        return ans(t, [q, rem], f"{t.givens['a']:,} ÷ {t.givens['b']} is {q.value:,} with {rem.value} left over")


@family("div_exact", ["a", "b"], "the quotient a ÷ b (it divides exactly)", {"a_digits": {"range": [3, 5]}, "b": {"range": [2, 9]}}, "quotient")
class DivExact:
    def draw(r, a_digits=4, b=None):
        b = b or r.randint(2, 9)
        q = r.randint(-(-10 ** (a_digits - 1) // b), (10 ** a_digits - 1) // b)
        return {"a": q * b, "b": b}

    def solve(t):
        q, rem = divide(t, t.g("a"), t.g("b"))
        return ans(t, [q], f"nothing is left over: {q.value:,}")


@family("div_word", ["a", "b", "story"], "a story: a items shared equally among b; how many each", {"a_digits": {"range": [3, 4]}, "b": {"range": [2, 9]}}, "quotient")
class DivWord:
    def draw(r, a_digits=3):
        # a three- or four-digit dividend (MCAS-2026-30; MCAS-2019-28, LOG item 88)
        b = r.randint(2, 9)
        lo, hi = 10 ** (a_digits - 1), 10 ** a_digits - 1
        return {"a": b * r.randint(-(-lo // b), hi // b), "b": b}

    def tell(g):
        return {**g, "story": [Pt(f"{g['a']:,} stickers are shared equally among {g['b']} friends. How many stickers does each friend get?",
                                  A("share_equally", [g["a"], g["b"]]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        return ans(t, [unknown(t, o.value, xs, lambda a, b: quotient(t, a, b, "the stickers"))])


def _groups_text(a, b, kind):
    if kind == "must_fit":
        return f"{a:,} people need a ride, and each van holds {b} people. How many vans are needed so that everyone gets a ride?"
    return f"{a:,} eggs are packed in cartons of {b}. How many cartons can be filled?"


@family("div_in_context", ["a", "b", "story"], "how many groups, with what is left over treated as the story says",
        {"a": {"range": [20, 999]}, "b": {"range": [2, 9]}, "leftover": {"values": ["must_fit", "drop"]}}, "remainder_in_context")
class DivInContext:
    def draw(r, leftover=None):
        a, b = r.randint(20, 999), r.randint(2, 9)
        return {"a": a, "b": b, "leftover": leftover or r.choice(["must_fit", "drop"])} if a % b else None

    def tell(g):
        a, b, kind = g["a"], g["b"], g["leftover"]
        return {"a": a, "b": b, "story": [Pt(_groups_text(a, b, kind), A("how_many_groups", [a, b], leftover=kind))]}

    def solve(t):
        part = t.g("story")[0]
        o, xs = setup(t, part)
        q, rem = divide(t, xs[0], xs[1])
        return ans(t, [leftover(t, part, q, rem)])


# ============================================================ place value and rounding
@family("round", ["n", "unit"], "n rounded to the nearest unit", {"n_digits": {"range": [4, 6]}, "unit": {"values": [10, 100, 1000, 10000, 100000]}}, "rounded")
class Round:
    def draw(r, n_digits=5, unit=1000):
        return {"n": ndig(r, n_digits), "unit": unit} if unit < 10 ** (n_digits - 1) * 10 else None

    def solve(t):
        return ans(t, [round_to(t, t.g("n"), t.g("unit"))])


@family("round_test", ["n", "unit", "target"], "whether n rounds to target at the nearest unit",
        {"n_digits": {"range": [4, 6]}, "unit": {"values": [10, 100, 1000, 10000, 100000]}}, "round_test")
class RoundTest:
    def draw(r, n_digits=5, unit=1000):
        n = ndig(r, n_digits)
        tgt = (n + unit // 2) // unit * unit + r.choice([0, 0, unit, -unit])
        return {"n": n, "unit": unit, "target": tgt} if unit < 10 ** n_digits and tgt > 0 else None

    def solve(t):
        rr = round_to(t, t.g("n"), t.g("unit"))
        return ans(t, [t.step("test.equal", [rr, t.g("target")], f"it rounds to {rr.value:,}; the statement says {t.givens['target']:,}")])


@family("expanded", ["n"], "n written in expanded form", {"n_digits": {"range": [4, 6]}}, "expanded")
class Expanded:
    def draw(r, n_digits=6):
        return {"n": ndig(r, n_digits)}

    def solve(t):
        return ans(t, [v for k, d, v in expanded(t, t.g("n"))], "the expanded form: the sum of these values")


@family("compare_whole_test", ["a", "op", "b"], "whether the statement a op b is true", {"digits": {"range": [4, 6]}, "op": {"values": ["<", ">"]}}, "relation_test")
class CompareWholeTest:
    def draw(r, digits=6):
        a, b = close_pair(r, digits)
        return {"a": a, "op": r.choice(["<", ">"]), "b": b}

    def solve(t):
        rel = compare_big(t, t.g("a"), t.g("b"))
        return ans(t, [t.step("test.relation", [rel, t.g("op")], f"the statement says {t.givens['op']}; the numbers say {rel.value}")])


def close_pair(r, digits):
    """Two different numbers of `digits` digits. The place where they first differ is drawn first, so
    numbers that share their leading digits are as likely as any (released items compare 369,254 with
    368,459 and 13,831 with 13,084; LOG item 83). Every pair of different numbers of that many digits
    can be drawn: it first differs at some place."""
    a = ndig(r, digits)
    s, p = str(a), r.randint(0, digits - 1)
    d = r.choice([c for c in "0123456789" if c != s[p] and not (p == 0 and c == "0")])
    return a, int(s[:p] + d + "".join(str(r.randint(0, 9)) for _ in range(digits - p - 1)))


INSERT = (["go lower", "place it here"], "the new one is less than the one compared")


def insert_all(t, xs, compare, say):
    """Insertion: put the first in the row, then each next one in turn, compared with those already
    placed from the greatest down, and put where it belongs (every placing is a step, LOG item 34)."""
    placed = []
    for n, x in enumerate(xs):
        i = len(placed)
        seen = []
        while i > 0:
            rel = compare(x, placed[i - 1])
            seen.append(rel)
            if rel.value == ">":
                t.step("ins.decide_here", [rel], f"{say(x)} is greater than {say(placed[i - 1])}: it goes just after it", INSERT)
                break
            t.step("ins.decide_here", [rel], f"{say(x)} is less than {say(placed[i - 1])}: look lower", INSERT)
            i -= 1
        where = "first in the row" if n == 0 else ("at the start of the row" if i == 0 else f"just after {say(placed[i - 1])}")
        # the comparisons that put it there are its inputs (review 8 L-1)
        # the first item starts the row as it stands: any item could, so placing it has no wrong
        # response and carries no evidence (LOG items 26, 81)
        if seen:
            # the result is the gap: its place in the row from the start (review 23 M-1)
            t.step("ord.place", [x, *placed, *seen], f"place {say(x)} {where}: gap {i} of the row from its start")
        placed.insert(i, x)
    return placed


def line_up(t, xs):
    """Lining up (4.NBT.2): write the numbers in one place-value chart, order them by how many places
    they have, then, among those still tied, by the digits of each place from the highest. Returns the
    numbers from least to greatest."""
    cs = [chart(t, x, "a number") for x in xs]
    cnt = [count_places(t, x, "a number") for x in xs]
    opts = (["settled", "compare the next place"], "some numbers are still tied")
    r = t.step("ord.by_places", cnt, "order them by how many places they have: fewer places, smaller number")
    groups = {}
    why = {x.ref: [r] for x in xs}      # the ordering steps that fix each number's spot (review 8 L-1)
    for x, c, k in zip(xs, cs, r.value):
        groups.setdefault(k, []).append((x, c))
    if all(len(g) == 1 for g in groups.values()):
        t.step("ord.decide_next_place", [r], "no two have the same number of places: that settles the order", opts)
    else:
        t.step("ord.decide_next_place", [r], "some have the same number of places: line them up and compare the highest place", opts)
    out = []
    for key in sorted(groups):
        out += _order_group(t, groups[key], len(groups[key][0][1]) - 1, opts, why)
    # which number comes next is read off the rankings (LOG item 81): its own key, apart from inserting
    # a number among those placed; the last one left has no rival and is not a step (LOG item 26)
    # its inputs: the number, those still left to take, and the rankings (review 22 M-2)
    return [t.step("ord.next", [x, *out[i + 1:], *why[x.ref]], f"{x.value:,} comes {'first' if i == 0 else 'next'}") if i < len(out) - 1 else x
            for i, x in enumerate(out)]


def _order_group(t, group, k, opts, why):
    if len(group) == 1 or k < 0:
        return [x for x, _ in group]
    r = t.step("ord.by_digit", [c[k] for _, c in group], f"order these by their {PLACE[k]} digits: " + ", ".join(str(c[k].value) for _, c in group))
    for x, _ in group:
        why[x.ref].append(r)
    sub = {}
    for (x, c), rk in zip(group, r.value):
        sub.setdefault(rk, []).append((x, c))
    if k == 0:
        pass      # the ones are the last place: nothing is left to compare, so no choice (§7.15 item 13; review 22 L-7)
    elif all(len(g) == 1 for g in sub.values()):
        t.step("ord.decide_next_place", [r], f"the {PLACE[k]} digits are all different: that settles these", opts)
    else:
        t.step("ord.decide_next_place", [r], f"some {PLACE[k]} digits are the same: compare those numbers in the next place", opts)
    out = []
    for key in sorted(sub):
        out += _order_group(t, sub[key], k - 1, opts, why)
    return out


@family("order_whole", ["a", "b", "c", "d"], "the four numbers from least to greatest", {"digits": {"range": [1, 9]}}, "ascending")
class OrderWhole:
    def draw(r, digits=6):
        base = ndig(r, digits)
        xs = {base, base + r.randint(1, 9) * 1000, base + r.randint(1, 9) * 10, base - r.randint(1, 9) * 10000}
        return dict(zip("abcd", r.sample(sorted(xs), 4))) if len(xs) == 4 and all(len(str(x)) == digits for x in xs) else None

    @staticmethod
    def solve(t, method="line up"):
        xs = [t.g(k) for k in "abcd"]
        t.step("ord.meth_insert" if method == "insert" else "ord.meth_line_up", xs,
               "insert them one by one" if method == "insert" else "line them up",
               (["line them up", "insert them one by one"], "either works: lining up compares a place at a time, inserting a number at a time"),
               result="insert them one by one" if method == "insert" else "line them up")
        if method == "insert":
            placed = insert_all(t, xs, lambda x, y: compare_big(t, x, y, "the new number", "a placed number"), lambda x: f"{x.value:,}")
        else:
            placed = line_up(t, xs)
        return ans(t, placed, "least to greatest")

    def solve_all(g):
        """Two taught methods (§7.16 rule 11): lining the numbers up by place, and inserting them one by one."""
        return [("taught: line up", _run(OrderWhole.solve, g, "line up")), ("taught: insert", _run(OrderWhole.solve, g, "insert"))]


@family("forms_compare", ["a", "b"], "a and b in expanded form, and the relation between them", {"digits": {"range": [1, 9]}}, "forms_compare")
class FormsCompare:
    def draw(r, digits=4):
        a = ndig(r, digits)
        b = a + r.choice([1, -1]) * r.choice([10, 81, 100])
        return {"a": a, "b": b} if len(str(b)) == digits else None

    def solve(t):
        ea = expanded(t, t.g("a"), "the first number")
        eb = expanded(t, t.g("b"), "the second number")
        rel = compare_big(t, t.g("a"), t.g("b"))
        fa = ans(t, [v for k, d, v in ea], "the first number in expanded form, in its answer box")
        fb = ans(t, [v for k, d, v in eb], "the second number in expanded form, in its answer box")
        return ans(t, [fa, fb, rel], "both forms and the comparison")


def digit_value(t, n, digit, what):
    """The value of one digit of n: find its place in the chart, then write it as a number."""
    chart(t, n, what)
    k = t.step("pv.place_of", [t.wholes[n.ref], digit], f"find the {digit.value} in {what}: it is in the {PLACE[t.wholes[n.ref].value.index(digit.value)]}")
    cell = t.charts[n.ref][k.value]
    # the same term key per place as in expanded form (LOG item 70; review 13 M-3); in the ones the digit is its value
    if k.value == 0:
        return cell
    return t.step(TERM[k.value], [cell, k], f"a {digit.value} in the {PLACE[k.value]} is worth {digit.value * 10 ** k.value:,}")


def digit_ratio(t):
    va = digit_value(t, t.g("a"), t.g("digit"), "the first number")
    vb = digit_value(t, t.g("b"), t.g("digit"), "the second number")
    return t.step("pv.place_ratio", [vb, va], f"{vb.value:,} is {vb.value // va.value} times {va.value:,}: each place is ten times the one to its right")


@family("digit_ratio", ["a", "b", "digit"], "how many times the value of digit in b is the value of digit in a",
        {"digits": {"range": [4, 5]}, "digit": {"range": [1, 9]}}, "digit_ratio")
class DigitRatio:
    def draw(r, digits=4):
        d = r.randint(1, 9)
        i = r.randint(0, digits - 2)

        def num(pos):
            s = [r.choice([c for c in range(10) if c != d]) for _ in range(digits)]
            s[digits - 1 - pos] = d
            return int("".join(map(str, s))) if s[0] else None
        a, b = num(i), num(i + 1)
        return {"a": a, "b": b, "digit": d} if a and b else None

    def solve(t):
        return ans(t, [digit_ratio(t)])


@family("digit_ratio_test", ["a", "b", "digit", "ratio"], "whether the digit's value in b is ratio times its value in a",
        {"digits": {"range": [4, 5]}, "digit": {"range": [1, 9]}, "ratio": {"values": [10, 100]}}, "digit_ratio_test")
class DigitRatioTest:
    def draw(r, digits=5):
        g = DigitRatio.draw(r, digits)
        if g:
            g["ratio"] = r.choice([10, 10, 100])
        return g

    def solve(t):
        k = digit_ratio(t)
        return ans(t, [t.step("test.equal", [k, t.g("ratio")], f"it is {k.value} times; the statement says {t.givens['ratio']} times")])


@family("regroup_units", ["count", "from_unit", "to_unit"], "count from_units expressed in to_units",
        {"count": {"range": [1, 900]}, "from_unit": {"values": [1, 10, 100, 1000, 10000, 100000]},
         "to_unit": {"values": [1, 10, 100, 1000, 10000, 100000]}}, "regroup_units")
class RegroupUnits:
    def draw(r):
        # any whole count of one place's unit written in another place's unit, within the places of the subject's
        # whole numbers (to 1,000,000): a larger unit into smaller ones (3 thousands = 30 hundreds), or smaller
        # ones grouped into a larger one (40 tens = 4 hundreds). The sampled items regroup 1 or 10 of a unit
        # into the next place; the skill is the same at every place and count (note 39 S6: where sampled
        # problems are few, the domain is filled by authored ones; theory/136 §6).
        f, to = r.sample([1, 10, 100, 1000, 10000, 100000], 2)
        c = r.randint(1, 9) if f > to else (to // f) * r.randint(1, 9)
        return {"count": c, "from_unit": f, "to_unit": to} if c * f <= 1_000_000 else None

    def solve(t):
        c, f, to = t.g("count"), t.g("from_unit"), t.g("to_unit")
        if f.value > to.value:
            k = t.step("pv.units_in", [f, to], f"how many {to.value:,}s in one {f.value:,}? {f.value // to.value}")
            res = k if c.value == 1 else rel_mul(t, c, k, f"{c.value} {f.value:,}s, each {k.value} {to.value:,}s", "the count", "the units in one")
        else:
            # the place-value fact alone, then how many groups of it the count makes (review 13 L-4, S-2)
            k = t.step("pv.units_in", [to, f], f"how many {f.value:,}s make one {to.value:,}? {to.value // f.value}")
            res = rel_div(t, "how_many_groups", c, k, f"{c.value} {f.value:,}s in groups of {k.value}: each group makes one {to.value:,}", "the count")
        return ans(t, [res])


@family("from_units", ["c1", "u1", "c2", "u2"], "the number made of c1 u1s and c2 u2s, in standard form",
        {"c1": {"range": [1, 9]}, "u1": {"values": [1000]}, "c2": {"values": [10, 20, 30, 40, 50, 60, 70, 80, 90]}, "u2": {"values": [10]}}, "from_units")
class FromUnits:
    def draw(r):
        return {"c1": r.randint(1, 9), "u1": 1000, "c2": 10 * r.randint(1, 9), "u2": 10}

    def solve(t):
        # a count of one place's units is that place's term key, as everywhere (LOG item 70; review 14 M-3)
        a = term(t, t.g("c1"), len(str(t.givens["u1"])) - 1, f"{t.givens['c1']} {t.givens['u1']:,}s is {t.givens['c1'] * t.givens['u1']:,}")
        b = term(t, t.g("c2"), len(str(t.givens["u2"])) - 1, f"{t.givens['c2']} {t.givens['u2']}s is {t.givens['c2'] * t.givens['u2']:,}")
        return ans(t, [add_any(t, a, b, "the thousands", "the tens")])


# ============================================================ factors
@family("factors", ["n"], "all the factors of n", {"n": {"range": [12, 60]}}, "factors")
class Factors:
    def draw(r):
        return {"n": r.randint(12, 60)}

    def solve(t):
        fs, _ = factor_pairs(t, t.g("n"))
        return ans(t, fs, "the factors, smallest to largest")


@family("factors_story", ["n", "story"], "all the factors of n, told as a story of equal rows", {"n": {"range": [12, 60]}}, "factors")
class FactorsStory(Factors):
    def tell(g):
        # the item is a word problem (LOG item 56): the context is read as a factor pair (review 12 M-2)
        return {**g, "story": [Pt(f"{g['n']} chairs are set out in equal rows, with none left over. List every number of chairs that could be in one row.",
                                  A("arrays", [g["n"]]))]}

    def solve(t):
        n = t.step("rel.arrays", [t.g("story")[0]], f"{t.givens['n']} chairs in equal rows with none left over: the rows times the chairs in each row make "
                   f"{t.givens['n']}, so a row can hold any factor of {t.givens['n']}", result=t.givens["n"])
        fs, _ = factor_pairs(t, n)
        return ans(t, fs, "the factors, smallest to largest")


@family("factor_test", ["n", "k"], "whether k is a factor of n", {"n": {"range": [10, 99]}, "k": {"range": [2, 9]}}, "factor_test")
class FactorTest:
    def draw(r):
        return {"n": r.randint(10, 99), "k": r.randint(2, 9)}

    def solve(t):
        return ans(t, [divides(t, t.g("n"), t.g("k"))])


@family("multiple_factor_test", ["m", "of", "b", "factor"], "whether m is a multiple of `of` and is (or is not) a factor of b",
        {"m": {"range": [4, 9]}, "of": {"range": [2, 4]}, "b": {"range": [24, 60]}, "factor": {"values": [True, False]}}, "multiple_factor_test")
class MultipleFactorTest:
    def draw(r):
        return {"m": r.choice([4, 6, 8, 9]), "of": r.choice([2, 3, 4]), "b": r.choice([24, 36, 40, 48, 60]), "factor": r.choice([True, False])}

    def solve(t):
        a = divides(t, t.g("m"), t.g("of"))
        b = divides(t, t.g("b"), t.g("m"))
        rule = "logic.and" if t.givens["factor"] else "logic.and_not"
        return ans(t, [t.step(rule, [a, b], "the statement asks for both: " + ("a multiple, and a factor" if t.givens["factor"] else "a multiple, and not a factor"))])


@family("multiple_with_factor_test", ["m", "of", "k"], "whether m is a multiple of `of` and has k as a factor",
        {"m": {"range": [16, 56]}, "of": {"range": [4, 8]}, "k": {"range": [3, 7]}}, "multiple_with_factor")
class MultipleWithFactorTest:
    def draw(r):
        return {"m": r.choice([16, 18, 24, 32, 36, 48, 56]), "of": r.choice([4, 6, 8]), "k": r.choice([3, 5, 7])}

    def solve(t):
        a = divides(t, t.g("m"), t.g("of"))
        b = divides(t, t.g("m"), t.g("k"))
        return ans(t, [t.step("logic.and", [a, b], "both must hold")])


@family("prime_test", ["n"], "whether n is prime", {"n": {"range": [2, 60]}}, "prime_test")
class PrimeTest:
    def draw(r):
        return {"n": r.randint(2, 60)}      # as declared (a released item asks about 7; LOG item 83)

    def solve(t):
        fs, tests = factor_pairs(t, t.g("n"), first_only=True)
        n = t.givens["n"]
        return ans(t, [t.step("fac.is_prime", fs, f"the only factors written are 1 and {n}, so {n} is prime" if len(fs) == 2
                              else f"{n} has a factor other than 1 and itself ({fs[1].value}), so it is not prime")])


# ============================================================ fractions
@family("equiv_numerator", ["a_n", "a_d", "D"], "the fraction equal to a_n/a_d with denominator D",
        {"a_d": {"values": [2, 3, 4, 5, 6, 10]}, "D": {"values": [6, 8, 10, 12, 100]}}, "equiv_numerator")
class EquivNumerator:
    def draw(r):
        # the declared denominators: a_d one of 2, 3, 4, 5, 6, 10 and D one of 6, 8, 10, 12, 100, a multiple of it
        # (a released item writes 3/10 in hundredths; LOG item 83)
        ad = r.choice([2, 3, 4, 5, 6, 10])
        D = r.choice([d for d in (6, 8, 10, 12, 100) if d % ad == 0 and d > ad])
        return {"a_n": r.randint(1, ad - 1), "a_d": ad, "D": D}

    def solve(t):
        if t.givens["a_d"] == 10 and t.givens["D"] == 100:
            # tenths to hundredths: two taught methods (4.NF.5; LOG items 75, 76)
            h = tenths_as_hundredths(t, t.g("a_n"), t.g("a_d"), t.g("D"))
            return ans(t, [h, t.g("D")], f"{h.value}/100")
        k = quotient(t, t.g("D"), t.g("a_d"))
        n = multiply(t, t.g("a_n"), k, "the numerator", "the scale")
        return ans(t, [n, t.g("D")], f"each part split into {k.value}: {n.value}/{t.givens['D']}")


@family("equiv_denominator", ["a_n", "a_d", "c_n"], "the denominator that makes c_n/? equal to a_n/a_d",
        {"a_d": {"range": [3, 6]}, "c_n": {"range": [2, 15]}}, "equiv_denominator")
class EquivDenominator:
    def draw(r):
        ad = r.randint(3, 6)
        an = r.randint(1, ad - 1)
        return {"a_n": an, "a_d": ad, "c_n": an * r.randint(2, 3)}

    def solve(t):
        k = quotient(t, t.g("c_n"), t.g("a_n"))
        d = multiply(t, t.g("a_d"), k, "the denominator", "the scale")
        return ans(t, [t.g("c_n"), d], f"the top was multiplied by {k.value}, so the bottom is too: {t.givens['c_n']}/{d.value}")


def frac_rel(t):
    return frac_compare(t, t.g("a_n"), t.g("a_d"), t.g("c_n"), t.g("c_d"))


@family("equiv_numerator_model", ["a_n", "a_d", "model"], "how many parts of a model cut into equal parts make a_n/a_d",
        {"a_d": {"values": [2, 3, 4, 5, 6]}}, "model_parts_for")
class EquivNumeratorModel:
    # rule 12's restricted scope (LOG item 82; review 22 L-5): a model is cut into at most 12 parts (cnt.parts),
    # so (a_d, k) = (5, 3) and (6, 3), models of 15 and 18 parts, are left out: 2 of the 10 equally likely pairs
    restricted = {"lost": "models of 15 and 18 parts: (a_d, k) = (5, 3) and (6, 3), beyond the 12 parts a model is cut into", "lost_mass": 0.2}
    def draw(r):
        ad = r.choice([2, 3, 4, 5, 6])
        k = r.randint(2, 3)
        if ad * k > 12:       # a model is cut into at most 12 parts (cnt.parts; as equiv_test_model)
            return None
        return {"a_n": r.randint(1, ad - 1), "a_d": ad, "model": [ad * k, 0]}

    def solve(t):
        D = t.step("cnt.parts", [t.g("model")], "count the equal parts of the model")
        k = quotient(t, D, t.g("a_d"))
        return ans(t, [multiply(t, t.g("a_n"), k, "the numerator", "the parts in each part")])


@family("equiv_test_model", ["a_n", "a_d", "model"], "whether the shaded model shows a_n/a_d", {"a_d": {"range": [2, 6]}}, "equiv_test_model")
class EquivTestModel:
    def draw(r):
        ad = r.randint(2, 6)
        an = r.randint(1, ad - 1)
        k = r.randint(2, 12 // ad)      # a model is cut into at most 12 parts (cnt.parts); 2/3 on 12 parts is released
        return {"a_n": an, "a_d": ad, "model": [ad * k, an * k + r.choice([0, 0, 1])]}

    def solve(t):
        D = t.step("cnt.parts", [t.g("model")], "count the equal parts of the model")
        n = t.step("cnt.shaded", [t.g("model")], "count the shaded parts")
        rel = frac_compare(t, t.g("a_n"), t.g("a_d"), n, D)
        return ans(t, [t.step("test.is_equal", [rel], "the model shows the fraction only if the relation is =" + (": it is" if rel.value == "=" else f": it is {rel.value}, so it does not"))])


@family("equiv_test", ["a_n", "a_d", "c_n", "c_d"], "whether c_n/c_d equals a_n/a_d", {"a_d": {"range": [2, 12]}, "c_d": {"range": [2, 12]}, "over1": {"values": [False, True]}}, "equiv_test")
class EquivTest:
    def draw(r, over1=False):
        """Two fractions with different denominators from 2 to 12, as declared (a released item compares 5/10
        with 3/6, neither denominator a multiple of the other; LOG item 83). Half the time the second is the
        first's equivalent where one exists. over1: both fractions greater than 1."""
        ad, cd = r.randint(2, 12), r.randint(2, 12)
        if ad == cd:
            return None
        an = r.randint(ad + 1, 2 * ad - 1) if over1 else r.randint(1, ad - 1)
        if r.randint(1, 2) == 1:
            if (an * cd) % ad:
                return None
            cn = an * cd // ad
        else:
            cn = r.randint(cd + 1, 2 * cd - 1) if over1 else r.randint(1, cd - 1)
        return {"a_n": an, "a_d": ad, "c_n": cn, "c_d": cd}

    def solve(t):
        rel = frac_rel(t)
        return ans(t, [t.step("test.is_equal", [rel], "the fractions are equivalent only if the relation is =" + (": it is" if rel.value == "=" else f": it is {rel.value}, so they are not"))])


# no sampled item uses frac_compare since review 9 (its items show models or ask for units); kept for the families built on it
class FracCompare:
    def draw(r):
        # denominators 2 to 12, as frac_compare_test declares (a released item compares 5/12 with 4/8; LOG item 83)
        ad, cd = r.randint(2, 12), r.randint(2, 12)
        return {"a_n": r.randint(1, ad - 1), "a_d": ad, "c_n": r.randint(1, cd - 1), "c_d": cd} if ad != cd else None

    def solve(t):
        return ans(t, [frac_rel(t)])


def read_model(t, m, which):
    d = t.step("cnt.parts", [m], f"count the equal parts of the {which} model")
    n = t.step("cnt.shaded", [m], f"count the shaded parts of the {which} model")
    return n, d


@family("frac_compare_model", ["models"], "the relation between the fractions shown by two models of the same size and shape",
        {"parts": {"range": [2, 12]}}, "frac_relation_model")
class FracCompareModel:
    def draw(r):
        g = FracCompare.draw(r)
        return g and {"models": [[g["a_d"], g["a_n"]], [g["c_d"], g["c_n"]]]}

    def solve(t):
        m = items(t, "models")
        (a_n, a_d), (c_n, c_d) = read_model(t, m[0], "first"), read_model(t, m[1], "second")
        return ans(t, [frac_compare(t, a_n, a_d, c_n, c_d)])


@family("fracs_from_models", ["models"], "the fractions shown by two models of the same size and shape",
        {"parts": {"range": [2, 12]}}, "fracs_from_models")
class FracsFromModels(FracCompareModel):
    def solve(t):
        m = items(t, "models")
        (a_n, a_d), (c_n, c_d) = read_model(t, m[0], "first"), read_model(t, m[1], "second")
        return ans(t, [of_parts(t, a_n, a_d), of_parts(t, c_n, c_d)], "the two fractions")


@family("frac_compare_test", ["a_n", "a_d", "op", "c_n", "c_d"], "whether a_n/a_d op c_n/c_d is true",
        {"a_d": {"range": [2, 12]}, "c_d": {"range": [2, 12]}, "op": {"values": ["<", ">"]}}, "frac_relation_test")
class FracCompareTest:
    def draw(r, holds=None):
        """holds: the statement drawn true (the option the key marks, LOG items 2, 51)."""
        g = FracCompare.draw(r)
        if g:
            rel = P._rel(g["a_n"] * g["c_d"], g["c_n"] * g["a_d"])
            # a statement of equality too (NYSTP-2023-32: 2/3 = 4/6; LOG item 88)
            g["op"] = rel if holds else r.choice(["<", ">", "="])
        return g

    def solve(t):
        rel = frac_rel(t)
        return ans(t, [t.step("test.relation", [rel, t.g("op")], f"the statement says {t.givens['op']}; the fractions say {rel.value}")])


@family("frac_compare_half", ["a_n", "a_d", "c_n", "c_d"], "the relation between two fractions, found by comparing each with 1/2",
        {"a_d": {"range": [3, 12]}, "c_d": {"range": [3, 12]}}, "frac_relation")
class FracCompareHalf:
    def draw(r):
        # denominators 3 to 12, as declared (a released item compares 3/5 with 4/10; LOG item 83)
        ad, cd = r.randint(3, 12), r.randint(3, 12)
        an, cn = r.randint(1, ad - 1), r.randint(1, cd - 1)
        return {"a_n": an, "a_d": ad, "c_n": cn, "c_d": cd} if (2 * an - ad) * (2 * cn - cd) < 0 else None

    def solve(t):
        rels = [against_half(t, t.g("a_n"), t.g("a_d"), "the first fraction"), against_half(t, t.g("c_n"), t.g("c_d"), "the second fraction")]
        return ans(t, [t.step("frac.via_benchmark", rels, "one is above one half and the other below, so that settles it")])


@family("between_test", ["lo", "mid", "hi"], "whether the middle mixed number is between the other two (each [whole, numerator, denominator])",
        {"d": {"values": [2, 3, 4, 5, 6, 8, 10, 12]}, "w": {"range": [1, 6]}}, "between_test")
class BetweenTest:
    def draw(r):
        def mx():
            d = r.choice([2, 3, 4, 5, 6, 8, 10, 12])
            return [r.randint(1, 6), r.randint(1, d - 1), d]
        xs = [mx() for _ in range(3)]
        val = [w + n / d for w, n, d in xs]
        if len(set(val)) < 3:
            return None
        xs = [x for _, x in sorted(zip(val, xs))]
        if r.randint(1, 10) <= 3:
            xs = [xs[1], xs[0], xs[2]]
        return {"lo": xs[0], "mid": xs[1], "hi": xs[2]}

    def solve(t):
        lo, mid, hi = (t.g(k) for k in ("lo", "mid", "hi"))
        r1 = compare_mixed(t, [lo[0], lo[1], lo[2]], [mid[0], mid[1], mid[2]])
        a = t.step("test.is_less", [r1], "is the lower number less than the middle one?")
        r2 = compare_mixed(t, [mid[0], mid[1], mid[2]], [hi[0], hi[1], hi[2]])
        b = t.step("test.is_less", [r2], "is the middle number less than the upper one?")
        return ans(t, [t.step("logic.and", [a, b], "between means both")])


@family("frac_add_like", ["nums", "d"], "the sum of fractions with the same denominator d", {"terms": {"range": [2, 4]}, "d": {"range": [3, 12]}}, "like_sum")
class FracAddLike:
    def draw(r, terms=2):
        d = r.randint(3, 12)
        return {"nums": [r.randint(1, d) for _ in range(terms)], "d": d}

    def solve(t):
        s = add_many(t, unit_counts(t, items(t, "nums"), t.g("d")), "the parts")
        return ans(t, [of_parts(t, s, t.g("d"))])


@family("frac_sub_like", ["models"], "the difference of two fractions with the same denominator, each shown by a shaded model (the larger first)",
        {"d": {"range": [3, 12]}}, "model_difference")
class FracSubLike:
    def draw(r):
        d = r.randint(3, 12)
        a = r.randint(2, d)
        return {"models": [[d, a], [d, r.randint(1, a - 1)]]}

    def solve(t):
        sh = items(t, "models")
        parts = same_parts(t, sh)
        a = t.step("cnt.shaded", [sh[0]], "count the shaded parts of the first model")
        c = t.step("cnt.shaded", [sh[1]], "count the shaded parts of the second model")
        s_ = sub_any(t, a, c, "the parts", "the parts taken away")
        return ans(t, [of_parts(t, s_, parts)])


@family("frac_add_equation", ["nums", "d", "story"], "the equation, with its sum, for a story adding two fractions with the same denominator, the sum more than 1",
        {"d": {"range": [3, 12]}}, "frac_add_equation")
class FracAddStory:
    def draw(r):
        d = r.randint(3, 12)
        a, b = r.randint(1, d - 1), r.randint(1, d - 1)
        return {"nums": [a, b], "d": d} if a + b > d else None

    def tell(g):
        a, b, d = g["nums"][0], g["nums"][1], g["d"]
        return {**g, "story": [Pt(f"A recipe uses {a}/{d} cup of milk and {b}/{d} cup of water. Write the equation that shows how many cups of liquid it uses in all.",
                                  A("join", [a, b]))]}

    def solve(t):
        d = t.givens["d"]
        us = unit_counts(t, items(t, "nums"), t.g("d"))
        o, xs = setup(t, t.g("story")[0], extra=us, show=" + ".join(f"{n}/{d}" for n in t.givens["nums"]))
        s_ = add_many(t, xs, "the parts")
        return ans(t, [t.step("eq.write_frac_sum", [xs[0], xs[1], s_, t.g("d")], f"same-size parts: {xs[0].value}/{d} + {xs[1].value}/{d} = {s_.value}/{d}")])


@family("frac_from_whole_story", ["nums", "d", "story"], "what is left of one whole after taking away nums/d, told as a story",
        {"d": {"range": [4, 12]}}, "from_whole")
class FracFromWholeStory:
    def draw(r):
        # the parts taken leave some of the whole (a released item takes 3/8 and 4/8; LOG item 83)
        d = r.randint(4, 12)
        ns = [r.randint(1, d - 2) for _ in range(2)]
        return {"nums": ns, "d": d} if sum(ns) < d else None

    def tell(g):
        d, ns = g["d"], g["nums"]
        return {**g, "story": [Pt(f"A bag holds 1 pound of flour. A baker uses {ns[0]}/{d} pound and then {ns[1]}/{d} pound. How much flour is left?",
                                  A("take_away", [d, *ns]))]}      # amounts removed from what is there (LOG item 50; review 17 M-2)

    def solve(t):
        d = t.givens["d"]
        whole = t.step("frac.whole_as", [t.g("d")], f"1 pound is {d}/{d}")
        us = unit_counts(t, items(t, "nums"), t.g("d"))
        o, xs = setup(t, t.g("story")[0], extra=[whole, *us], show=f"1 = {d}/{d}")
        left = missing_part_of(t, xs[0], xs[1:], "the parts used")
        return ans(t, [of_parts(t, left, t.g("d"), f"{left.value} {'part' if left.value == 1 else 'parts'} of size 1/{d} {'is' if left.value == 1 else 'are'} left: {left.value}/{d}")])


@family("frac_from_whole", ["nums", "d"], "what is left of one whole after taking away nums/d", {"terms": {"range": [1, 2]}, "d": {"range": [4, 12]}}, "from_whole")
class FracFromWhole:
    def draw(r, terms=1):
        # the parts taken leave some of the whole (a released item takes 5/8 and 1/8; LOG item 83)
        d = r.randint(4, 12)
        ns = [r.randint(1, d - terms) for _ in range(terms)]
        return {"nums": ns, "d": d} if sum(ns) < d else None

    def solve(t):
        left = t.step("frac.whole_as", [t.g("d")], f"one whole is {t.givens['d']}/{t.givens['d']}")
        ks = unit_counts(t, items(t, "nums"), t.g("d"))
        left = missing_part_of(t, left, ks, "the parts taken away") if len(ks) > 1 else sub_any(t, left, ks[0], "the parts left", "the parts taken away")
        return ans(t, [of_parts(t, left, t.g("d"), f"{left.value} {'part' if left.value == 1 else 'parts'} of size 1/{t.givens['d']} {'is' if left.value == 1 else 'are'} left: {left.value}/{t.givens['d']}")])


@family("frac_sum_test", ["nums", "d", "t_n"], "whether the sum of nums/d equals t_n/d", {"terms": {"range": [2, 6]}, "d": {"range": [3, 10]}}, "sum_test")
class FracSumTest:
    def draw(r, terms=3):
        d = r.randint(3, 10)
        nums = [r.randint(1, d) for _ in range(terms)]
        return {"nums": nums, "d": d, "t_n": sum(nums) + r.choice([0, 0, 1])}

    def solve(t):
        """Counted in parts, both sides. Taking a whole term as 1 first (LOG item 63) is refused here: the
        target is a fraction counted in parts, so a whole would be turned back into parts before the test
        and the route saves nothing (review 21 L-3; LOG item 80)."""
        s = add_many(t, unit_counts(t, items(t, "nums"), t.g("d")), "the parts")
        tgt = t.step("frac.unit_count", [t.g("t_n"), t.g("d")], f"{t.givens['t_n']}/{t.givens['d']} is {t.givens['t_n']} parts of size 1/{t.givens['d']}")
        return ans(t, [t.step("test.equal", [s, tgt], f"{s.value} parts and {t.givens['t_n']} parts")])


@family("mixed_add_sub", ["w1", "n1", "w2", "n2", "w3", "n3", "d", "story"], "w1 n1/d + w2 n2/d − w3 n3/d as a mixed number, told as a story",
        {"d": {"range": [3, 10]}, "w": {"range": [1, 9]}}, "mixed_add_sub")
class MixedAddSub:
    def draw(r):
        d = r.randint(3, 10)
        g = {"w1": r.randint(1, 9), "n1": r.randint(1, d - 1), "w2": r.randint(1, 9), "n2": r.randint(1, d - 1),
             "w3": r.randint(1, 9), "n3": r.randint(1, d - 1), "d": d}
        tot = (g["w1"] + g["w2"] - g["w3"]) * d + g["n1"] + g["n2"] - g["n3"]
        return g if tot > d else None

    def tell(g):
        # the item is a word problem (LOG item 56): which amount joins and which is taken away is read (review 12 M-2)
        w1, n1, w2, n2, w3, n3, d = (g[k] for k in ("w1", "n1", "w2", "n2", "w3", "n3", "d"))
        return {**g, "story": [Pt(f"A baker has {w1} {n1}/{d} cups of flour and buys {w2} {n2}/{d} cups more.", A("join", [w1, n1, w2, n2])),
                               Pt(f"The baker uses {w3} {n3}/{d} cups. How many cups of flour are left?", A("take_away", [w3, n3]))]}

    def solve(t):
        G, d = t.givens, t.g("d")
        st = t.g("story")
        _, xs = setup(t, st[0], why=f"{G['w1']} {G['n1']}/{G['d']} cups and {G['w2']} {G['n2']}/{G['d']} cups more are put together: the flour the baker has is their sum")
        r = t.step("rel.take_away", [st[1], st[0]], f"{G['w3']} {G['n3']}/{G['d']} cups used are taken away from the flour the baker has: what is left is the rest",
                   result=[G["w3"], G["n3"]])
        g = [*xs, r[0], r[1]]
        m = mix_method(t, [*g, d])
        g[1], g[3], g[5] = unit_counts(t, [g[1], g[3], g[5]], d)
        if m == MIX_METHODS[0]:
            w, n = mixed_add(t, *g[:4], d)
            w, n = mixed_sub(t, w, n, g[4], g[5], d)
        else:
            a, b, c = (to_improper(t, g[2 * i], g[2 * i + 1], d) for i in range(3))
            s = add_any(t, a, b, "the first number's parts", "the second number's parts")
            w, n = make_wholes(t, sub_any(t, s, c, "the parts of the sum", "the parts taken away"), d)
        return mixed_answer(t, w, n, d)


@family("mixed_sub", ["w1", "n1", "w2", "n2", "d"], "w1 n1/d − w2 n2/d as a mixed number", {"d": {"range": [3, 10]}, "w": {"range": [1, 9]}}, "mixed_difference")
class MixedSub:
    # rule 12's restricted scope (LOG item 82): two whole numbers (both remainders 0) are left out, since there is
    # no fraction to work; under the earlier draw they were 3.7% of its mass
    restricted = {"lost": "both numbers whole (n1 = n2 = 0): no fraction to work", "lost_mass": 0.0373}
    def draw(r):
        d = r.randint(3, 10)
        a, b = r.randint(d + 1, 9 * d), r.randint(d + 1, 9 * d)
        a, b = max(a, b), min(a, b)
        if a % d == 0 and b % d == 0:      # two whole numbers: no fraction to work (LOG item 82)
            return None
        return {"w1": a // d, "n1": a % d, "w2": b // d, "n2": b % d, "d": d} if a // d > b // d else None

    def solve(t):
        g, d = [t.g(k) for k in ("w1", "n1", "w2", "n2")], t.g("d")
        m = mix_method(t, [*g, d])
        g[1], g[3] = unit_counts(t, [g[1], g[3]], d)     # the parts as counts of one size (LOG item 64; review 12 M-1)
        if m == MIX_METHODS[0]:
            w, n = mixed_sub(t, *g, d)
        else:
            a, b = to_improper(t, g[0], g[1], d), to_improper(t, g[2], g[3], d)
            w, n = make_wholes(t, sub_any(t, a, b, "the first number's parts", "the parts taken away"), d)
        return mixed_answer(t, w, n, d)


@family("mixed_missing", ["w1", "n1", "w2", "n2", "d", "story"], "the number to add to w1 n1/d to make w2 n2/d, told as a story", {"d": {"range": [3, 10]}}, "mixed_missing")
class MixedMissing:
    restricted = MixedSub.restricted      # its draw is MixedSub's (LOG item 82)

    def draw(r):
        g = MixedSub.draw(r)
        return g and {"w1": g["w2"], "n1": g["n2"], "w2": g["w1"], "n2": g["n1"], "d": g["d"]}

    def tell(g):
        w1, n1, w2, n2, d = (g[k] for k in ("w1", "n1", "w2", "n2", "d"))
        return {**g, "story": [Pt(f"A trail is {w2} {n2}/{d} miles long, and a hiker has walked {w1} {n1}/{d} miles of it. How many miles are left to walk?",
                                  A("missing_part", [w2, n2, w1, n1]))]}

    WHY = "{w2} {n2}/{d} miles in all, and {w1} {n1}/{d} of it walked: what is left is the missing part"

    @classmethod
    def solve(cls, t):
        g = t.givens
        o, xs = setup(t, t.g("story")[0], why=cls.WHY.format(**g))
        d = t.g("d")
        m = mix_method(t, [*xs, d])
        xs[1], xs[3] = unit_counts(t, [xs[1], xs[3]], d)
        if m == MIX_METHODS[0]:
            w, n = mixed_sub(t, xs[0], xs[1], xs[2], xs[3], d, missing=True)
        else:
            a, b = to_improper(t, xs[0], xs[1], d), to_improper(t, xs[2], xs[3], d)
            w, n = make_wholes(t, missing_part_fact(t, a, b, "the parts in all", "the parts known"), d)
        return mixed_answer(t, w, n, d)


@family("mixed_missing_eq", ["w1", "n1", "w2", "n2", "d", "story"], "the unknown addend of w1 n1/d + ? = w2 n2/d, shown as an equation",
        {"d": {"range": [3, 10]}}, "mixed_missing")
class MixedMissingEq(MixedMissing):
    WHY = "the equation: {w1} {n1}/{d} and the unknown make {w2} {n2}/{d}, so the unknown is the missing part"

    def tell(g):
        w1, n1, w2, n2, d = (g[k] for k in ("w1", "n1", "w2", "n2", "d"))
        return {**g, "story": [Pt(f"{w1} {n1}/{d} + □ = {w2} {n2}/{d}. What goes in the box?", A("equation_addend", [w2, n2, w1, n1]))]}


@family("to_whole", ["n", "d", "story"], "the fraction that is added to n/d to make 1 whole", {"d": {"range": [2, 12]}}, "to_whole")
class ToWhole:
    def draw(r):
        d = r.randint(2, 12)
        return {"n": r.randint(1, d - 1), "d": d}

    def tell(g):
        return {**g, "story": [Pt(f"Which fraction can be added to {g['n']}/{g['d']} to make 1 whole?", A("add_to_make", [g["d"], g["n"]]))]}

    def solve(t):
        d = t.g("d")
        w = t.step("frac.whole_as", [d], f"1 whole is {d.value}/{d.value}")
        u = t.step("frac.unit_count", [t.g("n"), d], f"{t.givens['n']}/{d.value} is {t.givens['n']} parts of size 1/{d.value}")
        o, xs = setup(t, t.g("story")[0], extra=[w, u], show=f"1 = {d.value}/{d.value}")
        n = unknown(t, o.value, xs, lambda a, b: sub_any(t, a, b, "the parts in a whole", "the parts given"))
        return ans(t, [of_parts(t, n, d)])


@family("mixed_from_model", ["shapes"], "the mixed number shown by equal shapes, each cut into the same number of equal parts",
        {"shapes": {"range": [2, 4]}, "parts": {"range": [3, 12]}}, "mixed_from_model")
class MixedFromModel:
    def draw(r, shapes=3):
        p = r.randint(3, 12)
        return {"shapes": [[p, p]] * (shapes - 1) + [[p, r.randint(1, p - 1)]]}

    def solve(t):
        ones = []
        for i, sh in enumerate(items(t, "shapes"), 1):
            parts = t.step("cnt.parts", [sh], f"shape {i}: count its equal parts")
            shaded = t.step("cnt.shaded", [sh], f"shape {i}: count the shaded parts")
            if shaded.value == parts.value:      # the one key for "n/n is 1 whole" (review 13 L-1)
                ones.append(t.step("frac.as_whole", [shaded, parts], f"shape {i}: {shaded.value}/{parts.value} is 1 whole"))
        w = ones[0] if len(ones) == 1 else add_many(t, ones, "the wholes")
        f = of_parts(t, shaded, parts, f"the last shape: {shaded.value} parts of size 1/{parts.value} is {shaded.value}/{parts.value}")
        return ans(t, [w, f], f"{w.value} wholes and {shaded.value}/{parts.value}")


def times_count(t, k, n):
    """k × n/d is k × n parts of size 1/d."""
    return multiply(t, k, n, "the number of groups", "the parts in each")


@family("whole_times", ["k", "a_n", "a_d"], "k × a_n/a_d as a fraction", {"k": {"range": [2, 9]}, "a_d": {"range": [2, 12]}}, "whole_times")
class WholeTimes:
    def draw(r):
        d = r.randint(2, 12)
        return {"k": r.randint(2, 9), "a_n": r.randint(1, min(9, d - 1)), "a_d": d}

    def solve(t):
        u = unit_counts(t, [t.g("a_n")], t.g("a_d"))[0]
        n = times_count(t, t.g("k"), u)
        return ans(t, [of_parts(t, n, t.g("a_d"), f"{t.givens['k']} groups of {t.givens['a_n']}/{t.givens['a_d']}: {n.value} parts of size 1/{t.givens['a_d']}, {n.value}/{t.givens['a_d']}")])


def _pieces(g, mixed):
    k, n, d = g["k"], g["a_n"], g["a_d"]
    q = "How many yards of ribbon are there in all, as a mixed number?" if mixed else "How many yards of ribbon are there in all?"
    return {**g, "story": [Pt(f"Each piece of ribbon is {n}/{d} yard long, and there are {k} pieces. {q}",
                              A("equal_groups_total", [k, n]))]}


def _times_story(t, mixed):
    g = t.givens
    u = unit_counts(t, [t.g("a_n")], t.g("a_d"))[0]
    o, xs = setup(t, t.g("story")[0], extra=[u], show=f"{g['k']} × {g['a_n']}/{g['a_d']}")
    n = multiply(t, xs[0], xs[1], "the number of pieces", "the parts in each")
    if not mixed:
        return ans(t, [of_parts(t, n, t.g("a_d"))])
    w, rem = make_wholes(t, n, t.g("a_d"))
    return mixed_answer(t, w, rem, t.g("a_d"))


@family("whole_times_mixed", ["k", "a_n", "a_d", "story"], "k equal pieces of a_n/a_d, told as a story, as a mixed number", {"k": {"range": [2, 9]}, "a_d": {"range": [3, 9]}}, "whole_times_mixed")
class WholeTimesMixed:
    def draw(r):
        d = r.randint(3, 9)
        g = {"k": r.randint(2, 9), "a_n": r.randint(1, d - 1), "a_d": d}
        return g if g["k"] * g["a_n"] > d else None

    def tell(g):
        return _pieces(g, True)

    def solve(t):
        return _times_story(t, True)


@family("whole_times_story", ["k", "a_n", "a_d", "story"], "k equal pieces of a_n/a_d, told as a story, as a fraction", {"k": {"range": [2, 9]}, "a_d": {"range": [2, 12]}}, "whole_times")
class WholeTimesStory:
    def draw(r):
        d = r.randint(2, 12)
        return {"k": r.randint(2, 9), "a_n": r.randint(1, min(9, d - 1)), "a_d": d}

    def tell(g):
        return {**g, "story": [Pt(f"A runner runs {g['a_n']}/{g['a_d']} mile each day for {g['k']} days. How many miles does the runner run, as a fraction?",
                                  A("equal_groups_total", [g["k"], g["a_n"]]))]}

    def solve(t):
        return _times_story(t, False)


@family("whole_times_test", ["k", "a_n", "a_d", "m", "c_n", "c_d"], "whether k × a_n/a_d equals m × c_n/c_d",
        {"k": {"range": [2, 30]}, "a_d": {"range": [3, 12]}, "m": {"range": [1, 82]}}, "whole_times_test")
class WholeTimesTest:
    def draw(r, holds=None):
        """holds: whether the statement drawn is true (the option the key marks, LOG item 2); None: either."""
        # k from 2 to 30 with k × a_n at most 81, as declared (a released item multiplies by 28); a false
        # statement is off by one part, or has multiplied the denominator too where that stays within 20
        # (a released item sets 5 × 3/4 against 15/20; LOG item 83)
        d = r.randint(3, 12)
        a = r.randint(1, min(9, d - 1))
        k = r.randint(2, min(30, 81 // a))
        off = r.choice([0, 0, 1]) if holds is None else (0 if holds else 1)
        if off and k * d <= 20 and r.randint(1, 2) == 1:
            return {"k": k, "a_n": a, "a_d": d, "m": 1, "c_n": k * a, "c_d": k * d}
        if r.randint(1, 2) == 1:
            return {"k": k, "a_n": a, "a_d": d, "m": k * a + off, "c_n": 1, "c_d": d}
        return {"k": k, "a_n": a, "a_d": d, "m": 1, "c_n": k * a + off, "c_d": d}

    def solve(t):
        left = of_parts(t, times_count(t, t.g("k"), unit_counts(t, [t.g("a_n")], t.g("a_d"))[0]), t.g("a_d"))
        if t.givens["m"] == 1:      # a plain fraction: nothing to multiply
            right = [t.g("c_n"), t.g("c_d")]
        else:
            r_ = of_parts(t, times_count(t, t.g("m"), unit_counts(t, [t.g("c_n")], t.g("c_d"))[0]), t.g("c_d"))
            right = [r_[0], r_[1]]
        rel = frac_compare(t, left[0], left[1], right[0], right[1])
        return ans(t, [t.step("test.is_equal", [rel], "the two sides are equal only if the fractions are")])


@family("more_than_one", ["k", "a_n", "a_d"], "whether k × a_n/a_d is more than 1", {"k": {"range": [2, 9]}, "a_d": {"range": [2, 10]}}, "more_than_one")
class MoreThanOne:
    def draw(r):
        d = r.randint(2, 10)
        return {"k": r.randint(2, 9), "a_n": r.randint(1, min(9, d - 1)), "a_d": d}

    def solve(t):
        n = times_count(t, t.g("k"), unit_counts(t, [t.g("a_n")], t.g("a_d"))[0])
        one = t.step("frac.whole_as", [t.g("a_d")], f"one whole is {t.givens['a_d']}/{t.givens['a_d']}")
        rel = t.step("cmp.whole", [n, one], f"{n.value} parts against the {one.value} parts in one whole")
        return ans(t, [t.step("test.is_greater", [rel], "more parts than one whole holds means more than 1")])


def same_parts(t, sh):
    """Count the equal parts of every shape: they must all be cut the same way for the parts to be one
    size (the shapes are drawn as equal wholes, a given of the picture). Returns the first count."""
    parts = t.step("cnt.parts", [sh[0]], "count the equal parts of shape 1: that is the denominator")
    for i, x in enumerate(sh[1:], 2):
        p_ = t.step("cnt.parts", [x], f"count the equal parts of shape {i}")
        # the same recognition as everywhere else: same denominators, same-size parts (review 12 L-1)
        t.step("frac.decide_same", [p_, parts], f"shape {i} is cut into {p_.value} parts too: the parts are the same size",
               (["already the same", "scale one fraction", "use the product of the denominators"], "the denominators are equal, or one is a multiple of the other"))
    return parts


@family("model_product", ["shapes"], "the product shown by equal shapes with the same fraction shaded", {"shapes": {"range": [2, 5]}, "parts": {"range": [3, 8]}, "unit": {"values": [False, True]}}, "model_product")
class ModelProduct:
    def draw(r, unit=False):
        p, s = r.randint(3, 8), r.randint(2, 4)
        return {"shapes": [[p, 1 if unit else r.randint(1, p - 1)]] * s}

    def solve(t):
        sh = items(t, "shapes")
        cnt = t.step("cnt.items", [t.g("shapes")], "count the shapes")
        parts = same_parts(t, sh)
        first = t.step("cnt.shaded", [sh[0]], "count the shaded parts of shape 1")
        for i, s in enumerate(sh[1:], 2):
            x = t.step("cnt.shaded", [s], f"count the shaded parts of shape {i}")
            t.step("test.equal", [x, first], f"shape {i} has {x.value} shaded, the same as shape 1")
        f = of_parts(t, first, parts, f"each shape: {first.value} parts of size 1/{parts.value} is {first.value}/{parts.value}")
        return ans(t, [cnt, f], f"{cnt.value} equal groups of {first.value}/{parts.value}: {cnt.value} × {first.value}/{parts.value}")


@family("model_product_test", ["k", "a_n", "a_d", "shapes"], "whether the model of equal shapes shows k × a_n/a_d",
        {"shapes": {"range": [2, 5]}, "parts": {"range": [3, 8]}, "unit": {"values": [False, True]}}, "model_product_test")
class ModelProductTest:
    def draw(r, unit=False):
        p, k = r.randint(3, 8), r.randint(2, 4)
        n = 1 if unit else r.randint(1, p - 1)
        return {"k": k, "a_n": n, "a_d": p, "shapes": [[p, n]] * k}

    def solve(t):
        sh = items(t, "shapes")
        cnt = t.step("cnt.items", [t.g("shapes")], "count the shapes")
        a = t.step("test.equal", [cnt, t.g("k")], f"{cnt.value} shapes for {t.givens['k']} groups")
        parts = same_parts(t, sh)
        first = t.step("cnt.shaded", [sh[0]], "count the shaded parts of shape 1")
        for i, s_ in enumerate(sh[1:], 2):
            x = t.step("cnt.shaded", [s_], f"count the shaded parts of shape {i}")
            t.step("test.equal", [x, first], f"shape {i} has {x.value} shaded, the same as shape 1")
        b = t.step("test.equal", [first, t.g("a_n")], f"{first.value} shaded in each, against {t.givens['a_n']}")
        c = t.step("test.equal", [parts, t.g("a_d")], f"{parts.value} parts in each, against {t.givens['a_d']}")
        ab = t.step("logic.and", [a, b], "the groups and the parts shaded both match" if a.value and b.value else "not both match")
        return ans(t, [t.step("logic.and", [ab, c], "and the size of the parts" + (": the model shows the product" if ab.value and c.value else ""))])


@family("frac_from_model", ["shapes"], "the fraction shown by equal shapes, each cut into the same number of parts, as one fraction",
        {"shapes": {"range": [2, 4]}, "parts": {"range": [3, 8]}}, "model_sum")
class FracFromModel:
    def draw(r):
        p = r.randint(3, 8)
        return {"shapes": [[p, p]] * r.randint(1, 3) + [[p, r.randint(1, p - 1)]]}

    def solve(t):
        sh = items(t, "shapes")
        parts = same_parts(t, sh)
        shaded = [t.step("cnt.shaded", [s], f"count the shaded parts of shape {i}") for i, s in enumerate(sh, 1)]
        s = add_many(t, shaded, "the shaded parts")
        return ans(t, [of_parts(t, s, parts)])


@family("sum_times", ["nums", "d", "days", "story"], "days × (the sum of nums/d), as a mixed number, told as a story",
        {"terms": {"range": [2, 3]}, "d": {"range": [4, 8]}, "days": {"range": [2, 6]}}, "sum_times")
class SumTimes:
    def draw(r):
        d = r.randint(4, 8)
        return {"nums": [r.randint(1, d - 1) for _ in range(3)], "d": d, "days": r.randint(2, 6)}

    def tell(g):
        d, ns = g["d"], g["nums"]
        runs = ", then ".join(f"{n}/{d} mile" for n in ns)
        return {**g, "story": [Pt(f"Each day a runner runs {runs}.", A("join", ns)),
                               # the clause read whole (days × one day's run) or, by the method that multiplies
                               # each run, once per run (days × that run): review 8 M-2
                               Pt(f"How many miles does the runner run in {g['days']} days?", A("equal_groups_total", [g["days"], sum(ns)]),
                                  *[A("equal_groups_total", [g["days"], n]) for n in ns])]}

    def solve(t):
        d = t.givens["d"]
        us = unit_counts(t, items(t, "nums"), t.g("d"))
        o, xs = setup(t, t.g("story")[0], extra=us, show=" + ".join(f"{n}/{d}" for n in t.givens["nums"]))
        ms = ["add them, then multiply", "multiply each, then add"]
        m = t.pick("sum_times", ms, "the total")
        t.step("meth.sum_first" if m == ms[0] else "meth.times_each", [t.g("story")[1], *xs], m,
               (ms, "either works: the same number of days times each run"), result=m)
        if m == ms[1]:
            prods = []
            for k, x in enumerate(xs):
                _, ys = setup(t, t.g("story")[1], 1 + k, extra=[x], show=f"{t.givens['days']} × {x.value}/{d}")
                prods.append(multiply(t, ys[0], ys[1], "the days", "the parts in one run"))
            n = add_many(t, prods, "the parts")
        else:
            s = add_many(t, xs, "the parts")
            o, ys = setup(t, t.g("story")[1], extra=[s], show=f"{t.givens['days']} × {s.value}/{d}")
            n = multiply(t, ys[0], ys[1], "the days", "the parts in one day")
        w, rem = make_wholes(t, n, t.g("d"))
        return mixed_answer(t, w, rem, t.g("d"))


@family("mixed_sum_test", ["wholes", "nums", "d", "t_w", "t_n"], "whether wholes + the sum of nums/d equals t_w t_n/d",
        {"d": {"range": [3, 8]}, "terms": {"range": [2, 6]}}, "mixed_sum_test")
class MixedSumTest:
    def draw(r):
        d = r.randint(3, 8)
        w = r.randint(0, 1)
        nums = [r.randint(1, d) for _ in range(r.randint(2, 6))]      # 2 to 6 fractions, as declared (a released item adds six; LOG item 83)
        tot = w * d + sum(nums) + r.choice([0, 0, 1])
        return {"wholes": w, "nums": nums, "d": d, "t_w": tot // d, "t_n": tot % d}

    def solve(t):
        d = t.g("d")
        m = mix_method(t, [t.g("wholes"), *items(t, "nums"), d, t.g("t_w"), t.g("t_n")])
        # every fraction read as a count of parts of one size (LOG item 64; review 12 M-1)
        us = unit_counts(t, items(t, "nums") + ([t.g("t_n")] if t.givens["t_n"] else []), d)
        nums, t_n = us[:len(t.givens["nums"])], (us[-1] if t.givens["t_n"] else t.g("t_n"))
        if m == MIX_METHODS[1]:
            parts = [whole_as(t, d) for _ in range(t.givens["wholes"])]
            s = add_many(t, parts + nums, "the parts")
            tgt = to_improper(t, t.g("t_w"), t_n, d) if t.givens["t_w"] else t_n
            return ans(t, [t.step("test.equal", [s, tgt], f"{s.value} parts and {tgt.value} parts")])
        ones = [t.step("frac.as_whole", [x, d], f"{x.value}/{d.value} is 1 whole") for x in nums if x.value == d.value]
        rest = [x for x in nums if x.value != d.value]
        if ones and rest:
            # the whole terms are counted as wholes, the rest added as parts and made into wholes if they can
            wsum = ones[0] if len(ones) == 1 else add_many(t, ones, "the wholes")
            s = rest[0] if len(rest) == 1 else add_many(t, rest, "the parts")
            w2, n = make_wholes(t, s, d)
            w = wsum if w2 is None else add_any(t, wsum, w2, "the whole terms", "the wholes the parts make")
            if t.givens["wholes"]:
                w = add_any(t, t.g("wholes"), w, "the whole given", "the wholes found")
            a = t.step("test.equal", [w, t.g("t_w")], f"{w.value} wholes and {t.givens['t_w']} wholes")
            b = t.step("test.equal", [n, t_n], f"{n.value} parts over and {t.givens['t_n']} parts over")
            return ans(t, [t.step("logic.and", [a, b], "equal when both the wholes and the parts over match")])
        s = add_many(t, nums, "the parts")
        w, n = make_wholes(t, s, d)
        if w is None:
            w = t.g("wholes")
        elif t.givens["wholes"]:
            w = add_any(t, t.g("wholes"), w, "the whole given", "the wholes the parts make")
        a = t.step("test.equal", [w, t.g("t_w")], f"{w.value} wholes and {t.givens['t_w']} wholes")
        b = t.step("test.equal", [n, t_n], f"{n.value} parts over and {t.givens['t_n']} parts over")
        return ans(t, [t.step("logic.and", [a, b], "equal when both the wholes and the parts over match")])


# ============================================================ tenths and hundredths, decimals
TH_OPTS = (["already the same", "scale one fraction", "use the product of the denominators"], "the denominators are equal, or one is a multiple of the other")


@family("th_expr", ["a", "b"], "the expression in hundredths equal to a/10 + b/100", {"a": {"range": [1, 9]}, "b": {"range": [1, 9]}}, "th_expr",
        fixed={"tenths": 10, "hundredths": 100})
class THExpr:
    def draw(r):
        return {"a": r.randint(1, 9), "b": r.randint(1, 9)}

    def solve(t):
        # whether the parts match is decided before converting (review 11 M-1)
        t.step("frac.decide_same", [t.g("tenths"), t.g("hundredths")], "100 is a multiple of 10: write the tenths as hundredths", TH_OPTS)
        h = tenths_as_hundredths(t, t.g("a"), t.g("tenths"), t.g("hundredths"))
        return ans(t, [h, t.g("b")], f"{h.value}/100 + {t.givens['b']}/100")


@family("th_expr_model", ["models"], "the expression in hundredths for a tenths model and a hundredths model", {"a": {"range": [1, 9]}, "b": {"range": [1, 9]}}, "th_expr_model")
class THExprModel:
    def draw(r):
        return {"models": [[10, r.randint(1, 9)], [100, r.randint(1, 99)]]}

    def solve(t):
        m = items(t, "models")
        a = t.step("dec.read_model", [m[0]], "the first model is cut into 10 equal parts: count the shaded ones")
        b = t.step("dec.read_model", [m[1]], "the second model is cut into 100 equal parts: count the shaded ones")
        t.step("frac.decide_same", [a[1], b[1]], "100 is a multiple of 10: write the tenths as hundredths", TH_OPTS)
        h = tenths_as_hundredths(t, a[0], a[1], b[1])
        return ans(t, [h, b[0]], f"{h.value}/100 + {b.value[0]}/100")


@family("th_missing", ["b", "t", "story"], "the tenths that make ?/10 + b/100 = t/100", {"b": {"range": [1, 9]}, "t": {"range": [11, 99]}}, "th_missing_tenths",
        fixed={"tenths": 10, "hundredths": 100})
class THMissing:
    def draw(r, tenths=None):
        a, b = tenths or r.randint(1, 9), r.randint(1, 9)
        return {"b": b, "t": 10 * a + b}

    def tell(g):
        # the item shows an equation, so the clause is the equation, read as one (review 9 M-5)
        return {**g, "story": [Pt(f"□/10 + {g['b']}/100 = {g['t']}/100. What number goes in the box?", A("equation_addend", [g["t"], g["b"]]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0], show=None)
        # the total and the part given are both hundredths: decided before they are worked (review 12 M-1)
        t.step("frac.decide_same", [t.g("hundredths"), t.g("hundredths")], "the total and the part given are both in hundredths: the parts are the same size", TH_OPTS)
        h = unknown(t, o.value, xs, lambda w, k: sub_any(t, w, k, "the total hundredths", "the hundredths given"))
        t.step("frac.decide_same", [t.g("tenths"), t.g("hundredths")], "the box is in tenths and the rest in hundredths: write the hundredths found as tenths", TH_OPTS)
        return ans(t, [hundredths_as_tenths(t, h, t.g("tenths"), t.g("hundredths"))])


@family("decimal_write", ["n", "d"], "n/d written as a decimal", {"d": {"values": [10, 100]}, "n": {"range": [1, 99]}}, "decimal")
class DecimalWrite:
    def draw(r, d=100):
        return {"n": r.randint(1, d - 1), "d": d}

    def solve(t):
        return ans(t, [t.step("dec.write", [t.g("n"), t.g("d")], f"{t.givens['n']} {'hundredths' if t.givens['d'] == 100 else 'tenths'}: the last digit goes in that place")])


@family("decimal_test", ["x", "n", "d"], "whether the decimal x equals n/d", {"d": {"values": [10, 100]}}, "decimal_test")
class DecimalTest:
    def draw(r, holds=None):
        d = r.choice([10, 100])
        n = r.randint(1, d - 1)
        right = f"0.{n:02d}" if d == 100 else f"0.{n}"
        if d == 100 and n % 10 == 0 and r.randint(0, 1):      # 30/100 written 0.3 (MCAS-2018-21; LOG item 88)
            right = f"0.{n // 10}"
        wrong = f"0.{n}" if d == 100 and n < 10 else right[:-1] + str((int(right[-1]) + 1) % 10)
        return {"x": right if holds or r.randint(1, 10) <= 6 else wrong, "n": n, "d": d}

    def solve(t):
        xn, xd = read_dec(t, t.g("x"))
        rel = frac_compare(t, xn, xd, t.g("n"), t.g("d"))
        return ans(t, [t.step("test.is_equal", [rel], "equal only if they are the same number of same-size parts")])


def dec_rel(t):
    """Compare two decimals as counts of one unit: tenths are turned into hundredths when the other
    has hundredths (4.NF.5: each tenth is ten hundredths)."""
    xn, xd = read_dec(t, t.g("x"))
    yn, yd = read_dec(t, t.g("y"))
    opts = (["already the same", "scale one fraction", "use the product of the denominators"],
            "the denominators are equal, or one is a multiple of the other")
    if xd.value == yd.value:
        t.step("frac.decide_same", [xd, yd], f"both are counted in {'tenths' if xd.value == 10 else 'hundredths'}: compare the counts", opts)
    else:
        t.step("frac.decide_same", [xd, yd], "one is in tenths and one in hundredths: write the tenths as hundredths", opts)
        if xd.value == 10:
            xn = tenths_as_hundredths(t, xn, xd, yd)
            xd = yd
        else:
            yn = tenths_as_hundredths(t, yn, yd, xd)
            yd = xd
    # the same unit read off both is what lets the counts be compared (review 9 L-1)
    return t.step("frac.cmp_like", [xn, xd, yn, yd], f"same-size parts, so compare how many: {xn.value} and {yn.value}")


def _fmt(v):
    """v hundredths as a decimal, in tenths when its last digit is 0: 132 -> '1.32', 40 -> '0.4'."""
    w, f = divmod(v, 100)
    return f"{w}.{f // 10}" if f % 10 == 0 else f"{w}.{f:02d}"


@family("dec_compare", ["x", "y"], "the relation between the decimals x and y", {"places": {"values": [1, 2]}}, "dec_relation")
class DecCompare:
    def draw(r):
        # a whole part from 0 to 9 (a released item compares 1.32 with 1.23; LOG item 83); not a whole number
        a, b = r.randint(1, 999), r.randint(1, 999)
        return {"x": _fmt(a), "y": _fmt(b)} if a != b and a % 100 and b % 100 else None

    def solve(t):
        return ans(t, [dec_rel(t)])


@family("dec_compare_test", ["x", "op", "y"], "whether the statement x op y is true", {"op": {"values": ["<", ">", "="]}}, "dec_relation_test")
class DecCompareTest:
    def draw(r):
        g = DecCompare.draw(r)
        if g:
            g["op"] = r.choice(["<", ">", "="])
        return g

    def solve(t):
        rel = dec_rel(t)
        return ans(t, [t.step("test.relation", [rel, t.g("op")], f"the statement says {t.givens['op']}; the decimals say {rel.value}")])


@family("dec_plot", ["x", "start", "end", "line"], "the tick of a number line from start to end, cut into equal intervals, where x lies",
        {"intervals": {"range": [1, 10]}, "span": {"values": ["0 to 1", "one tenth"]}}, "tick")
class DecPlot:
    def draw(r, intervals=10, zoom=None):
        """zoom: a line from one tenth to the next, cut into hundredths (MCAS-2024-29's description; review 20 L-4).
        The line's span is ten of x's unit, so its intervals are a whole number of units, and x is on a tick,
        only where `intervals` divides 10; any line beyond ten intervals puts ticks between units."""
        if 10 % intervals:
            return None
        step = 10 // intervals
        if not zoom and (zoom is False or r.randint(1, 2) == 1):
            if intervals < 2:
                return None
            return {"x": f"0.{step * r.randint(1, intervals - 1)}", "start": "0", "end": "1", "line": {"intervals": intervals}}
        lo = r.randint(1, 8)
        k = r.randint(1, intervals - 1) if intervals > 1 else None
        return {"x": f"0.{lo}{step * k}", "start": f"0.{lo}0", "end": f"0.{lo + 1}0", "line": {"intervals": intervals}} if k else None

    def solve(t):
        """Count the labels and x in x's unit, find what one tick is worth, then how many ticks x is from
        the start (4.NF.6)."""
        xn, xd = read_dec(t, t.g("x"))
        unit = "tenths" if xd.value == 10 else "hundredths"
        zero = t.givens["start"] == "0"      # 0 is 0 of any unit: nothing to count or take away
        def label(key, name):
            # a label already written in x's unit is read like x; only a rescaling (1 is 10 tenths) counts it anew (review 21 L-1)
            g = t.g(key)
            if P._dec_read(t.givens[key])[1] == xd.value:
                return read_dec(t, g)[0]
            return t.step("dec.in_units", [g, xd], f"the {name}, {t.givens[key]}, is {P._dec_units(t.givens[key], xd.value)} {unit}")
        s = None if zero else label("start", "start")
        e = label("end", "end")
        span = e if zero else sub_any(t, e, s, "the end", "the start")
        k = t.step("cnt.intervals", [t.g("line")], "count the equal intervals between the two labels")
        tick = rel_div(t, "share_equally", span, k, f"the {span.value} {unit} from start to end cut into {k.value} equal intervals: one interval times {k.value} makes {span.value}",
                       f"the {unit} from start to end")
        off = xn if zero else sub_any(t, xn, s, f"the {unit} of the number", "those of the start")
        # a tick worth one unit: the count in that unit is the count of ticks, with nothing to divide (review 4 L-b)
        n = off if tick.value == 1 else rel_div(t, "how_many_groups", off, tick, f"{off.value} {unit} in ticks of {tick.value}: {tick.value} times the number of ticks makes {off.value}",
                                               f"the {unit} from the start")
        return ans(t, [t.step("line.count_on", [n] + ([tick] if tick.value == 1 else []), f"each tick is one of the {unit}: count {n.value} ticks on from {t.givens['start']}"
                              if tick.value == 1 else f"count {n.value} ticks on from {t.givens['start']}")])


@family("frac_plot", ["n", "d", "line"], "the tick (counting from 0, with the line's ticks per whole) where n/d lies",
        {"d": {"values": [2, 3, 4, 6]}, "intervals": {"values": [2, 3, 4, 6, 8, 12]}}, "plot_tick")
class FracPlot:
    def draw(r, n=None, d=None, mult=None):
        d = d or r.choice([2, 3, 4, 6])
        k = d * (mult or r.choice([1, 2]))
        n = n or r.randint(d + 1, 3 * d - 1)
        return {"n": n, "d": d, "line": {"intervals": k}} if k <= 12 else None

    def solve(t):
        k = t.step("cnt.intervals", [t.g("line")], "count the equal intervals from 0 to 1")
        if k.value == t.givens["d"]:
            return ans(t, [t.step("line.count_on", [t.g("n")], f"each tick is 1/{t.givens['d']}: count {t.givens['n']} ticks from 0")])
        d = t.givens["d"]
        per = rel_div(t, "share_equally", k, t.g("d"), f"the {k.value} ticks of one whole shared among its {d} parts of 1/{d}", "the ticks in one whole")
        c = rel_mul(t, t.g("n"), per, f"{t.givens['n']} parts of 1/{d}, each {per.value} ticks", "the parts", "the ticks in each part")
        return ans(t, [t.step("line.count_on", [c], f"each 1/{t.givens['d']} is {per.value} ticks: count {c.value} ticks from 0")])


@family("dec_between", ["x", "y"], "a decimal between x and y", {"places": {"values": [1, 2]}}, "dec_between")
class DecBetween:
    def draw(r):
        a, b = sorted(r.sample(range(1, 100), 2))
        ok = b - a >= 2 and not (a % 10 == 0 and b % 10 == 0 and b - a == 10)
        return {"x": _fmt(a), "y": _fmt(b)} if ok else None

    def solve(t):
        xn, xd = read_dec(t, t.g("x"))
        yn, yd = read_dec(t, t.g("y"))
        n1, n2, D = common_scale(t, xn, xd, yn, yd)
        if range_method(t, [n1, n2]) == RANGE_METHODS[0]:
            n = t.step("cnt.next", [n1], f"one more: {n1.value + 1}")
        else:
            out = n2.value + (n2.value - n1.value) // 2
            n = choose_checked(t, [n1, n2], (n1.value + n2.value) // 2, out if out <= 99 else None,
                               lambda n: [t.step("frac.cmp_like", [n, D, n1, D], f"{n.value} against {n1.value}"), t.step("frac.cmp_like", [n, D, n2, D], f"{n.value} against {n2.value}")])
        if t.steps[-1]["rule"] == "cnt.next":
            t.step("frac.cmp_like", [n, D, n2, D], f"{n.value} is less than {n2.value}")
        return ans(t, [t.step("dec.write", [n, D], f"{n.value} {'hundredths' if D.value == 100 else 'tenths'} as a decimal")])


# no sampled item uses dec_less since review 9 (its items show models or ask for units); kept for the families built on it
class DecLess:
    def draw(r):
        return {"x": f"0.{r.randint(2, 99):02d}"}

    def solve(t):
        xn, xd = read_dec(t, t.g("x"))
        if range_method(t, [xn]) == RANGE_METHODS[0]:
            n = t.step("cnt.prev", [xn], f"one less: {xn.value - 1}")
        else:
            n = choose_checked(t, [xn], max(1, xn.value // 2), xn.value + max(1, xn.value // 2) if xn.value + max(1, xn.value // 2) <= 99 else None,
                               lambda n: [t.step("frac.cmp_like", [n, xd, xn, xd], f"{n.value} against {xn.value}")])
        return ans(t, [t.step("dec.write", [n, xd], f"{n.value} {'hundredths' if xd.value == 100 else 'tenths'} as a decimal")])


@family("dec_less_model", ["model"], "a decimal less than the one a decimal model shows (and more than 0)", {"x": {"range": [2, 99]}}, "dec_less_model")
class DecLessModel:
    def draw(r):
        return {"model": [100, r.randint(2, 99)]}

    def solve(t):
        x = t.step("dec.read_model", [t.g("model")], "the grid is cut into equal parts: count the shaded ones")
        xn, xd = x[0], x[1]
        if range_method(t, [xn]) == RANGE_METHODS[0]:
            n = t.step("cnt.prev", [xn], f"one less: {xn.value - 1}")
        else:
            n = choose_checked(t, [xn], max(1, xn.value // 2), xn.value + max(1, xn.value // 2) if xn.value + max(1, xn.value // 2) <= 99 else None,
                               lambda n: [t.step("frac.cmp_like", [n, xd, xn, xd], f"{n.value} against {xn.value}")])
        return ans(t, [t.step("dec.write", [n, xd], f"{n.value} {'hundredths' if xd.value == 100 else 'tenths'} as a decimal")])


@family("dec_closest", ["x", "cands"], "which of the candidate decimals is closest to x", {"cands": {"values": [3]}}, "dec_closest")
class DecClosest:
    def draw(r):
        xs = r.sample(range(1, 100), 4)
        d = [abs(v - xs[0]) for v in xs[1:]]
        return {"x": f"0.{xs[0]:02d}", "cands": [f"0.{v:02d}" for v in xs[1:]]} if len(set(d)) == 3 else None

    def solve(t):
        x, xd = read_dec(t, t.g("x"))
        best, bestd = None, None
        opts = (["take the new one", "keep the one you have"], "the new candidate is closer than the best so far")
        dopts = (["take the number from it", "take it from the number"], "the candidate is above the number")
        for c in items(t, "cands"):
            cn, cd = read_dec(t, c)
            rel = t.step("frac.cmp_like", [cn, cd, x, xd], f"is {cn.value} above or below {x.value}?")
            if rel.value == ">":
                t.step("dist.decide_from_candidate", [rel], f"{cn.value} is above {x.value}: the distance is {cn.value} − {x.value}", dopts)
                dist = sub_any(t, cn, x, "the candidate", "the number")
            else:
                t.step("dist.decide_from_candidate", [rel], f"{cn.value} is below {x.value}: the distance is {x.value} − {cn.value}", dopts)
                dist = sub_any(t, x, cn, "the number", "the candidate")
            if best is None:
                best, bestd = c, dist
                continue
            rr = t.step("frac.cmp_like", [dist, xd, bestd, xd], f"{dist.value} hundredths away, against {bestd.value} for the best so far")
            if rr.value == "<":
                t.step("cmp.decide_keep", [rr], f"{c.value} is closer", opts)
                best, bestd = c, dist
            else:
                t.step("cmp.decide_keep", [rr], f"{best.value} is still closer", opts)
        return ans(t, [best], f"{best.value} is the closest")


# ============================================================ measurement
FACTORS = {("L", "mL"): 1000, ("kg", "g"): 1000, ("km", "m"): 1000, ("m", "cm"): 100, ("h", "min"): 60, ("yd", "ft"): 3}


def unit_times(t, q, k):
    """q of the large unit is q groups of the factor (4.MD.1; review 13 S-2)."""
    _, xs = read_rel(t, "equal_groups_total", [q, k], f"{q.value} of the large unit is {q.value} groups of {k.value:,} of the small unit")
    if k.value in (10, 100, 1000):
        return t.step("pv.times_pow10", xs, f"{q.value} × {k.value:,}")
    return multiply(t, xs[0], xs[1], "the number of big units", "the small units in one")


@family("convert", ["q", "from", "to"], "q in the unit `from`, expressed in the smaller unit `to`",
        {"q": {"range": [2, 9]}, "from": {"values": ["L", "kg", "km", "m", "h", "yd"]}}, "converted")
class Convert:
    def draw(r):
        f, to = r.choice(list(FACTORS))
        return {"q": r.randint(2, 9), "from": f, "to": to}

    def solve(t):
        k = t.step("unit.factor", [t.g("from"), t.g("to")], f"how many {t.givens['to']} in one {t.givens['from']}?")
        return ans(t, [unit_times(t, t.g("q"), k)])


@family("convert_compound", ["q", "from", "to", "extra", "story"], "q `from` and `extra` `to`, all in `to`, told as a story",
        {"q": {"range": [1, 9]}, "extra": {"range": [1, 59]}, "from": {"values": ["h", "min"]}}, "converted")
class ConvertCompound:
    def draw(r):
        # hours and minutes, or minutes and seconds (MCAS-2022-11a; LOG item 88)
        f, to = r.choice([("h", "min"), ("min", "s")])
        return {"q": r.randint(1, 9), "from": f, "to": to, "extra": r.randint(1, 59)}

    def tell(g):
        m = g["q"] * {("h", "min"): 60, ("min", "s"): 60}[(g["from"], g["to"])]
        big, small = {"h": "hours", "min": "minutes"}[g["from"]], {"min": "minutes", "s": "seconds"}[g["to"]]
        return {**g, "story": [Pt(f"A race takes {g['q']} {big} and {g['extra']} {small}. How many {small} long is the race?", A("join", [m, g["extra"]]))]}

    def solve(t):
        k = t.step("unit.factor", [t.g("from"), t.g("to")], f"how many {t.givens['to']} in one {t.givens['from']}?")
        m = unit_times(t, t.g("q"), k)
        o, xs = setup(t, t.g("story")[0], extra=[m])
        return ans(t, [add_any(t, xs[0], xs[1], "the minutes in the hours", "the extra minutes")])


@family("between_units", ["q", "low", "from", "to"], "a mass in grams more than `low` grams and less than q kilograms",
        {"q": {"range": [2, 9]}, "low": {"range": [1500, 8900]}}, "between_units", fixed={"from": "kg", "to": "g"})
class BetweenUnits:
    def draw(r):
        q = r.randint(2, 9)
        return {"q": q, "low": q * 1000 - 100 * r.randint(1, 5)}

    def solve(t):
        k = t.step("unit.factor", [t.g("from"), t.g("to")], "how many grams in one kilogram?")
        hi = unit_times(t, t.g("q"), k)
        if range_method(t, [t.g("low"), hi]) == RANGE_METHODS[0]:
            n = t.step("cnt.next", [t.g("low")], f"one gram more than {t.givens['low']:,}")
        else:
            m = (t.givens["low"] + hi.value) // 2
            n = choose_checked(t, [t.g("low"), hi], m, hi.value + 100,
                               lambda n: [compare_big(t, n, t.g("low"), "that mass", "the lower limit"), compare_big(t, n, hi, "that mass", "the upper limit")], " g")
        if t.steps[-1]["rule"] == "cnt.next":
            compare_big(t, n, hi, "that mass", "the upper limit")
        return ans(t, [n], f"{n.value:,} g is more than {t.givens['low']:,} g and less than {hi.value:,} g")


@family("order_units", ["units"], "metric length units from smallest to largest", {"units": {"values": [["km", "m", "cm", "mm"]]}}, "units_ascending")
class OrderUnits:
    def draw(r):
        u = ["km", "m", "cm", "mm"]
        r.shuffle(u)
        return {"units": u}

    def solve(t):
        placed = insert_all(t, items(t, "units"), lambda x, y: t.step("unit.compare", [x, y], f"is a {x.value} shorter or longer than a {y.value}?"),
                            lambda x: f"a {x.value}")
        return ans(t, placed, "smallest to largest")


def _rect_text(l, w, name="A rectangle"):
    return f"{name} is {l} units long and {w} units wide."


def rect_area(t, part, i=0):
    o, xs = setup(t, part, i)
    return multiply(t, xs[0], xs[1], "the length", "the width")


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


def perim_of(t, l, w, m, what, choose=True):
    """The perimeter of a rectangle whose length and width were found, not read from a clause (review 12 M-3);
    m: the method, chosen once for both rectangles, so the choice is a step only the first time (review 13 M-1)."""
    sides = t.step("geo.rect_sides", [l, w], f"{what} has two sides of {l.value} and two of {w.value}", result=[l.value, w.value, l.value, w.value])
    if choose:
        t.step(PERIM_METH[m], [sides], m, (PERIM, "each works for a rectangle: its four sides are two lengths and two widths"), result=m)
    return perim_by(t, [sides[k] for k in range(4)], m)


def rect_perim(t, part, i=0, extra=()):
    """Three taught methods (LOG items 46, 58): add the four sides, 2 × (l + w), or 2 × l + 2 × w."""
    o, xs = setup(t, part, i, extra=extra)
    sides = Ref(xs[0].ref.rsplit("#", 1)[0], [x.value for x in xs])
    m = t.pick(f"perimeter/{part.ref}/{i}", PERIM, "the perimeter")
    t.step(PERIM_METH[m], [sides], m, (PERIM, "each works: the four sides are two lengths and two widths"), result=m)
    return perim_by(t, xs, m)


# no sampled item uses rect_area since review 9 (its items show models or ask for units); kept for the families built on it
class RectArea:
    def draw(r):
        return {"l": r.randint(2, 12), "w": r.randint(2, 9)}

    def tell(g):
        return {**g, "story": [Pt(_rect_text(g["l"], g["w"]) + " How many square units cover it?", A("area", [g["l"], g["w"]]))]}

    def solve(t):
        return ans(t, [rect_area(t, t.g("story")[0])])


# no sampled item uses rect_perimeter since review 9 (its items show models or ask for units); kept for the families built on it
class RectPerimeter:
    def draw(r):
        return {"l": r.randint(3, 25), "w": r.randint(2, 20)}

    def tell(g):
        l, w = g["l"], g["w"]
        return {**g, "story": [Pt(_rect_text(l, w) + " How many units is it around the rectangle?", A("perimeter", [l, w, l, w]))]}

    def solve(t):
        return ans(t, [rect_perim(t, t.g("story")[0])])


@family("rect_area_units", ["l", "w", "unit", "story"], "the area of an l by w rectangle and the unit it is measured in",
        {"l": {"range": [2, 12]}, "w": {"range": [2, 12]}}, "area_units")
class RectAreaUnits:
    def draw(r):
        # a width up to 12 (MCAS-2019-20: 12 by 10 feet; LOG item 88)
        return {"l": r.randint(2, 12), "w": r.randint(2, 12), "unit": r.choice(["centimeters", "meters", "inches", "feet"])}

    def tell(g):
        return {**g, "story": [{**Pt(f"A rectangle is {g['l']} {g['unit']} long and {g['w']} {g['unit']} wide. What is its area, and in what unit?",
                                     A("area", [g["l"], g["w"]])), "unit": g["unit"]}]}

    def solve(t):
        a = rect_area(t, t.g("story")[0])
        u = t.step("unit.area", [t.g("story")[0]], f"the sides are in {t.givens['unit']}, so the area is in square {t.givens['unit']}")
        return ans(t, [a, u], "the area and its unit")


@family("rect_perimeter_units", ["l", "w", "unit", "story"], "the perimeter of an l by w rectangle and the unit it is measured in",
        {"l": {"range": [3, 25]}, "w": {"range": [2, 20]}}, "perimeter_units")
class RectPerimeterUnits:
    def draw(r):
        return {"l": r.randint(3, 25), "w": r.randint(2, 20), "unit": r.choice(["centimeters", "meters", "inches", "feet"])}

    def tell(g):
        l, w = g["l"], g["w"]
        return {**g, "story": [{**Pt(f"A rectangle is {l} {g['unit']} long and {w} {g['unit']} wide. What is its perimeter, and in what unit?",
                                     A("perimeter", [l, w, l, w])), "unit": g["unit"]}]}

    def solve(t):
        p = rect_perim(t, t.g("story")[0])
        u = t.step("unit.perimeter", [t.g("story")[0]], f"the sides are in {t.givens['unit']}, so the distance around is in {t.givens['unit']}")
        return ans(t, [p, u], "the perimeter and its unit")


@family("area_perimeter", ["l", "w", "story"], "the area and the perimeter of an l by w rectangle", {"l": {"range": [3, 12]}, "w": {"range": [2, 9]}}, "area_perimeter")
class AreaPerimeter:
    def draw(r):
        return {"l": r.randint(3, 12), "w": r.randint(2, 9)}

    def tell(g):
        l, w = g["l"], g["w"]
        return {**g, "story": [Pt(_rect_text(l, w)), Pt("How many square units cover it, and how many units is it around it?",
                                                     A("area", [l, w]), A("perimeter", [l, w, l, w]))]}

    def solve(t):
        a = rect_area(t, t.g("story")[1], 0)
        p = rect_perim(t, t.g("story")[1], 1)
        return ans(t, [a, p], "the area and the perimeter")


@family("side_from_area", ["A", "l", "story"], "the width of a rectangle with area A and length l", {"A": {"range": [4, 100]}, "l": {"range": [2, 10]}}, "side_from_area")
class SideFromArea:
    def draw(r):
        l, w = r.randint(2, 10), r.randint(2, 10)
        return {"A": l * w, "l": l}

    def tell(g):
        return {**g, "story": [Pt(f"A rectangle covers {g['A']} square units and is {g['l']} units long. How many units wide is it?",
                                  A("area_side", [g["A"], g["l"]]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        return ans(t, [unknown(t, o.value, xs, lambda a, b: quotient(t, a, b, "the area"))])


@family("square_side", ["P", "shape", "story"], "the side of a square with perimeter P", {"P": {"range": [12, 240]}}, "square_side", fixed={"shape": "square"})
class SquareSide:
    def draw(r):
        return {"P": 4 * r.randint(3, 60)}

    def tell(g):
        return {**g, "story": [Pt(f"A square is {g['P']} units around. How many units long is each side?", A("square_side", [g["P"], 4]))]}

    def solve(t):
        four = t.step("geo.side_count", [t.g("shape")], "a square has 4 equal sides")
        o, xs = setup(t, t.g("story")[0], extra=[four])
        return ans(t, [unknown(t, o.value, xs, lambda a, b: quotient(t, a, b, "the perimeter"))])


@family("larger_perimeter", ["A1", "s1", "A2", "shape", "story"], "the perimeters of rectangle A (its area and one side given) and square B (its area given), and which is larger",
        {"A": {"range": [4, 81]}, "s": {"range": [2, 9]}}, "larger_perimeter", fixed={"shape": "square"})
class LargerPerimeter:
    def draw(r):
        a, b, c = (r.randint(2, 9) for _ in range(3))
        return {"A1": a * b, "s1": a, "A2": c * c}

    def tell(g):
        A1, s1, A2 = g["A1"], g["s1"], g["A2"]
        o1, sq = A1 // s1, round(A2 ** 0.5)
        return {**g, "story": [
            Pt(f"Rectangle A covers {A1} square units and is {s1} units long, and square B covers {A2} square units.",
               A("area_side", [A1, s1]), A("square_area", [A2])),
            Pt("What is the perimeter of each shape, and which perimeter is greater?",
               A("perimeter", [s1, o1, s1, o1]), A("square_perimeter", [4, sq]))]}

    def solve(t):
        out = []
        for i in range(2):
            o, xs = setup(t, t.g("story")[0], i)
            if o.value == "√":
                other = t.step("mul.square_fact", [xs[0]], f"which number times itself is {xs[0].value}? {round(xs[0].value ** 0.5)} × {round(xs[0].value ** 0.5)} = {xs[0].value}")
            else:
                other = unknown(t, o.value, xs, lambda a, b: quotient(t, a, b, "the area"))
            if i == 0:
                out.append(rect_perim(t, t.g("story")[1], i, extra=[other]))
            else:
                # a square: 4 equal sides, so 4 times the side (LOG item 58; review 9 M-4)
                four = t.step("geo.side_count", [t.g("shape")], "a square has 4 equal sides")
                o, ys = setup(t, t.g("story")[1], i, extra=[four, other])
                out.append(multiply(t, ys[0], ys[1], "the sides", "the side"))
        rel = t.step("cmp.whole", out, f"compare {out[0].value} and {out[1].value}")
        return ans(t, [out[0], out[1], rel], "both perimeters and which is larger")


@family("other_rectangle", ["A", "l"], "the side lengths of a different rectangle with the same area A as an l by A/l rectangle",
        {"A": {"range": [6, 72]}, "l": {"range": [2, 9]}}, "other_rectangle")
class OtherRectangle:
    def draw(r):
        # the item's rectangles are named by a length and a width (MCAS-2024-12 description): drawn with sides that differ
        l, w = r.randint(2, 9), r.randint(2, 9)
        return {"A": l * w, "l": l} if l != w else None

    @staticmethod
    def solve(t, route="one", k=1):
        """Any other pair of sides whose product is A (LOG item 39). Three taught routes: 1 by A (1 is
        a factor of every number); a times fact with product A, recalled; or a chosen side k, with A ÷ k
        found by dividing. Each is checked to be a different rectangle."""
        A, l = t.g("A"), t.g("l")
        w = quotient(t, A, l, "the area")
        # which route: a decision keyed by the option picked (§7.15 item 13; review 5 S-1). 1 by the area always
        # applies; a recalled fact when A is in the times tables with another pair; a chosen side when A has
        # another pair with a side from 2 to 10 (review 22 M-3). With one route there is no choice and no step.
        Av = A.value
        other = [j for j in range(2, 11) if Av % j == 0 and Av // j >= 2 and j not in (l.value, w.value)]
        has_fact = any(Av // j <= 10 for j in other)
        ms = ["1 by the area"] + (["recall a times fact"] if has_fact else []) + (["choose a side and divide"] if other else [])
        opts = (ms, "1 by the area always works; a recalled fact works when the area has another pair in the times tables; "
                    "a chosen side works when the area has another pair with a side from 2 to 10")
        name = {"one": "1 by the area", "recall": "recall a times fact", "divide": "choose a side and divide"}[route]
        if len(ms) > 1:
            t.step({"one": "rect.meth_one", "recall": "rect.meth_recall", "divide": "rect.meth_divide"}[route], [A, l, w], name, opts, result=name)
        if route == "one":
            pair = t.step("fac.one", [A], f"1 × {A.value} = {A.value}: a 1 by {A.value} rectangle has the same area")
            K, mate = pair[0], pair[1]
        elif route == "recall":
            pair = t.step("fac.recall_pair", [A], f"{k} × {A.value // k} = {A.value} is a times fact", result=[k, A.value // k])
            K, mate = pair[0], pair[1]
        else:
            # a side chosen and the area divided by it; a side that leaves something over is no side, so
            # choose again (k: the sides tried in turn, the last one dividing; review 4 L-e)
            for kk in (k if isinstance(k, list) else [k]):
                K = t.step("fac.pick_side", [A], f"try {kk} as a side", result=kk)
                if A.value <= 10 * kk:      # within the facts: whether it divides is recalled, then the quotient (review 15 S-1)
                    z = t.step("test.divides", [A, K], f"is {A.value} in the {kk}s facts?")
                    if pair_decision(t, z, K):
                        mate = partner(t, A, K)      # the fact recalled names the partner (LOG item 74; review 16 M-2)
                        break
                    continue
                q, left = divide(t, A, K, "the area")
                z = t.step("test.zero", [left], f"{left.value} left over")
                if pair_decision(t, z, K):
                    mate = q
                    break
        if w.value == l.value:
            t.step("test.equal", [K, l], f"{K.value} is not {l.value}, so the {K.value} by {mate.value} rectangle is a different one")
        else:
            t.step("test.equal", [K, l], f"{K.value} is not {l.value}")
            t.step("test.equal", [K, w], f"{K.value} is not {w.value}, so the {K.value} by {mate.value} rectangle is a different one")
        # the item asks for a different perimeter too: both are found and compared (review 12 M-3)
        m = t.pick("perimeter/both", PERIM, "the perimeters")
        p1 = perim_of(t, l, w, m, "the first rectangle")
        if K.value == mate.value:
            # a square found as the answer: its perimeter is 4 × the side, as for every square (LOG items 63, 78)
            # its length and width are equal, so it is a square (its own recognition; review 20 S-1), and a square has 4 sides
            sq = t.step("geo.is_square", [K, mate], f"the new rectangle is {K.value} by {mate.value}: length and width are equal, so it is a square")
            four = t.step("geo.side_count", [sq], "a square has 4 equal sides")
            _, ys = read_rel(t, "square_perimeter", [four, K], f"a square has 4 equal sides of {K.value}: the distance around is 4 times the side")
            p2 = multiply(t, ys[0], ys[1], "the sides", "the side")
        else:
            p2 = perim_of(t, K, mate, m, "the new rectangle", choose=False)
        t.step("test.equal", [p2, p1], f"{p2.value} around against {p1.value} around: the perimeter is different")
        return ans(t, [K, mate], f"{K.value} by {mate.value}")

    def solve_all(g):
        """Every taught route, each run through every method choice inside it (the width, the perimeters):
        1 by the area; each other pair within the facts recalled; a chosen side divided, always (the route
        always applies, review 15 S-1). A side that leaves some over first is not a route (LOG item 85)."""
        A, l = g["A"], g["l"]
        sides = (l, A // l)
        out = []

        def add(name, *a):
            for label, t in _run_all(OtherRectangle.solve, g, *a):
                out.append((f"taught: {name}" + label[len("taught"):], t))
        add("1 by the area", "one")
        # a side k of another rectangle: k by A ÷ k, with neither side 1 (that is the first route) nor a side of the given one
        valid = [k for k in range(2, 11) if A % k == 0 and k not in sides and A // k >= 2]
        for k in valid:
            if k <= A // k and A // k <= 10:
                add(f"{k} by {A // k}, a times fact", "recall", k)
        big = [k for k in valid if A // k > 10]
        dk = (big or valid)[0] if valid else None
        if dk:
            add(f"{dk} by {A // dk}, dividing by a chosen side", "divide", dk)
        return out


# ============================================================ angles
@family("angle_missing", ["whole", "known", "story"], "the unknown part of an angle made of known parts", {"whole": {"values": [90, 120, 135, 180, 360]}, "parts": {"range": [1, 2]}}, "angle_missing")
class AngleMissing:
    def draw(r, parts=1):
        # each known part from 10°, leaving at least 10° (a released item knows 90° of 135°; LOG item 83)
        # any whole of at least 20° per part (MCAS-2021-19 splits 87°, MCAS-2018-28 108°, MCAS-2019-14 167°; LOG item 88)
        whole = r.randint(10 * (parts + 1), 360)
        known = [r.randint(10, whole - 10 * parts) for _ in range(parts)]
        return {"whole": whole, "known": known} if whole - sum(known) >= 10 else None

    def tell(g):
        ks = g["known"]
        known = f"one part measures {ks[0]}°" if len(ks) == 1 else "the known parts measure " + " and ".join(f"{k}°" for k in ks)
        return {**g, "story": [Pt(f"A {g['whole']}° angle is split into parts, and {known}. How many degrees is the part that is left?",
                                  A("missing_part", [g["whole"], *ks]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])

        if len(xs) > 2:
            return ans(t, [missing_part_of(t, xs[0], xs[1:], missing=True)])
        return ans(t, [unknown(t, o.value, xs, lambda w, k: sub_any(t, w, k, "the whole", "the known part"))])


EQ_FORMS = ["whole − part", "part + ? = whole"]
FACTOR_FORMS = ["total ÷ factor", "factor × ? = total"]


def factor_equation(t, rel, xs, L, what):
    """An equation for a missing factor, with a letter for it: `total ÷ k = x` or `k × x = total`. Either is
    correct whatever the numbers, so the form is a decision of its own, apart from how it is solved."""
    f = t.pick(f"equation_form/{rel.ref}", FACTOR_FORMS, "the equation")
    t.step("eq.decide_quotient" if f == FACTOR_FORMS[0] else "eq.decide_factor", [rel], f"write it as {f}",
           (FACTOR_FORMS, "either is a correct equation: the total divided by the known factor, or the known factor times the unknown"), result=f)
    say = f"write the equation, with the letter {L.value} for {what}"
    if f == FACTOR_FORMS[0]:
        return t.step("eq.write_quotient", [xs[0], xs[1], L], say)
    return t.step("eq.write_missing_factor", [xs[1], L, xs[0]], say)


def part_equation(t, r, xs, L, what):
    """An equation for a missing part, with a letter for it: `whole − part = x` or `part + x = whole`.
    Either is a correct equation whatever the numbers, so the form is a decision (review 9 M-5)."""
    rel = Ref(xs[0].ref.rsplit("#", 1)[0], [x.value for x in xs])
    f = t.pick("equation_form", EQ_FORMS, "the equation")
    t.step("eq.decide_difference" if f == EQ_FORMS[0] else "eq.decide_addend", [rel], f"write it as {f}",
           (EQ_FORMS, "either is a correct equation: the whole less the known part, or the known part plus the unknown"), result=f)
    if f == EQ_FORMS[0]:
        return t.step("eq.write_difference", [xs[0], xs[1], L], f"write the equation, with {L.value if L.value == '?' else 'the letter ' + L.value} for {what}")
    return t.step("eq.write_missing_addend", [xs[1], L, xs[0]], f"write the equation, with {L.value if L.value == '?' else 'the letter ' + L.value} for {what}")


@family("angle_equation", ["whole", "known", "letter", "story"], "an equation, with a letter for the unknown part, for an angle made of a known part and an unknown part",
        {"whole": {"values": [90, 120, 135, 180, 360]}}, "angle_equation")
class AngleEquation:
    def draw(r):
        g = AngleMissing.draw(r)
        return {**g, "letter": "x"}

    def tell(g):
        return {**g, "story": [Pt(f"An angle of {g['whole']}° is made of two angles, and one of them measures {g['known'][0]}°. "
                                  f"Write an equation with the letter {g['letter']} for the measure of the other angle.",
                                  A("missing_part", [g["whole"], *g["known"]]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        return ans(t, [part_equation(t, None, xs, t.g("letter"), "the unknown angle")])


@family("angle_equation_solve", ["whole", "known", "letter", "story"], "an equation for the unknown part of an angle, and its measure",
        {"whole": {"values": [90, 120, 135, 180, 360]}}, "angle_equation_solve")
class AngleEquationSolve(AngleEquation):
    def tell(g):
        return {**g, "story": [Pt(f"An angle of {g['whole']}° is made of two angles, and one of them measures {g['known'][0]}°. "
                                  f"Write and solve an equation with the letter {g['letter']} for the measure of the other angle.",
                                  A("missing_part", [g["whole"], *g["known"]]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        eq = part_equation(t, None, xs, t.g("letter"), "the unknown angle")
        # either form is solved by taking the known part from the whole
        return ans(t, [eq, sub_any(t, xs[0], xs[1], "the whole", "the known part")], "the equation and the measure")


@family("angle_equation_straight", ["known", "letter", "story"], "an equation, with a symbol for the unknown, for the other part of a straight angle split by a ray",
        {"known": {"range": [10, 170]}}, "angle_equation_straight")
class AngleEquationStraight:
    def draw(r):
        return {"known": [r.randint(10, 170)], "letter": "?"}

    def tell(g):
        return {**g, "story": [Pt(f"A ray splits a straight angle into two angles, and one of them measures {g['known'][0]}°. "
                                  f"Write an equation, with {g['letter']} for the measure of the other angle, that finds it.",
                                  A("missing_part", [180, g["known"][0]], named="straight"))]}

    def solve(t):
        # the 180 is not shown: a straight angle is known to measure 180° (review 9 S-1)
        s = t.step("ang.straight", [t.g("story")[0]], "a straight angle measures 180°")
        o, xs = setup(t, t.g("story")[0], extra=[s])
        return ans(t, [part_equation(t, None, xs, t.g("letter"), "the other angle")])


@family("angle_sum", ["parts", "story"], "the measure of an angle made of the given parts", {"parts": {"range": [2, 3]}}, "angle_sum")
class AngleSum:
    def draw(r, total=None, parts=2):
        # the whole first, then cut into parts of at least 10°, so a source's whole (MCAS-2026-7: 142°) is
        # an instance of the same draw (LOG item 83); the whole is at most a straight angle
        if total is None:
            total = r.randint(30, 180)
        cuts = sorted(r.sample(range(10, total - 9), parts - 1))
        xs = [b - a for a, b in zip([0] + cuts, cuts + [total])]
        return {"parts": xs} if min(xs) >= 10 else None

    def tell(g):
        ps = ", ".join(f"{p}°" for p in g["parts"][:-1]) + f" and {g['parts'][-1]}°"
        return {**g, "story": [Pt(f"An angle is made of parts that measure {ps}. How many degrees is the whole angle?", A("join", g["parts"]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        return ans(t, [add_many(t, xs, "the parts")])


@family("angle_measure", ["base", "ray"], "the measure of an angle on a protractor: the base ray points right or left, the other ray crosses the two scales at `ray`",
        {"base": {"values": ["right", "left"]}, "ray": {"range": [0, 180]}}, "angle_measure")
class AngleMeasure:
    def draw(r, obtuse=None):
        a = r.randint(10, 170)      # any whole degree (a released ray crosses at 22°; LOG item 83)
        g = {"base": r.choice(["right", "left"]), "ray": [a, 180 - a]}
        read = a if g["base"] == "right" else 180 - a
        return g if obtuse is None or (read > 90) == obtuse else None

    def solve(t):
        opts = (["inner scale", "outer scale"], "which scale reads 0 where the base ray lies")
        inner = t.givens["base"] == "right"
        sc = t.step("ang.decide_inner" if inner else "ang.decide_inner", [t.g("base")],
                    f"the base ray points {t.givens['base']}, where the {'inner' if inner else 'outer'} scale reads 0", opts)
        return ans(t, [t.step("ang.read", [t.g("ray"), sc], "read that scale where the other ray crosses it")])


CIRCLE = {"turn": "circle"}


@family("circle_fraction", ["deg", "turn"], "the fraction of a full turn that an angle of deg degrees turns through", {"deg": {"range": [1, 359]}}, "circle_fraction", fixed=CIRCLE)
class CircleFraction:
    def draw(r):
        return {"deg": r.randint(1, 359)}

    def solve(t):
        full = t.step("ang.full_turn", [t.g("turn")], "a full turn is 360 one-degree turns")
        return ans(t, [of_parts(t, t.g("deg"), full, f"{t.givens['deg']} of the 360 one-degree turns, each 1/360 of the turn: {t.givens['deg']}/360")])


@family("turn_degrees", ["n", "d", "turn"], "the degrees in n/d of a full turn", {"d": {"values": [2, 3, 4, 6, 8]}}, "turn_degrees", fixed=CIRCLE)
class TurnDegrees:
    def draw(r):
        d = r.choice([2, 3, 4, 6, 8])
        return {"n": r.randint(1, d - 1), "d": d}

    def solve(t):
        full = t.step("ang.full_turn", [t.g("turn")], "a full turn is 360 degrees")
        d = t.givens["d"]
        one = rel_div(t, "share_equally", full, t.g("d"), f"1/{d} of a full turn: the 360 degrees cut into {d} equal parts, so one part times {d} makes 360", "360 degrees")
        if t.givens["n"] == 1:
            return ans(t, [one], f"one 1/{d} turn is {one.value} degrees")
        return ans(t, [rel_mul(t, t.g("n"), one, f"{t.givens['n']}/{d} of a turn is {t.givens['n']} of those parts of {one.value} degrees", "the parts of the turn", "the degrees in each")])


@family("circle_degrees", ["turn"], "how many one-degree angles make a full turn", {}, "circle_degrees", fixed=CIRCLE)
class CircleDegrees:
    def draw(r):
        return dict(CIRCLE)

    def solve(t):
        return ans(t, [t.step("ang.full_turn", [t.g("turn")], "a full turn is 360 one-degree angles")])


@family("count_degrees", ["n"], "the measure of an angle that turns through n one-degree angles", {"n": {"range": [10, 180]}}, "count_degrees")
class CountDegrees:
    def draw(r):
        return {"n": r.randint(10, 180)}

    def solve(t):
        return ans(t, [t.step("ang.count_degrees", [t.g("n")], "each one-degree angle adds one degree")])


@family("straight_test", ["figure"], "whether the angle between two rays (their directions in degrees) is a straight angle", {"dir": {"range": [0, 359]}}, "straight_test")
class StraightTest:
    def draw(r, holds=None):
        a = 10 * r.randint(0, 17)
        return {"figure": [a, a + (180 if holds else r.choice([180, 180, 90, 135, 170]))]}

    def solve(t):
        return ans(t, [t.step("ang.is_straight", [t.g("figure")], "a straight angle's rays point in opposite directions, along one line")])


FIGURES = {"point": {"rays": 0, "endpoints": 1}, "line": {"rays": 0, "endpoints": 0},
           "line segment": {"rays": 0, "endpoints": 2}, "ray": {"rays": 1, "endpoints": 1},
           "angle": {"rays": 2, "common_endpoint": True}}
WHY_FIGURE = {"point": "one endpoint alone is a point", "line": "a straight path with no endpoints is a line",
              "line segment": "a straight path between two endpoints is a line segment",
              "ray": "a straight path from one endpoint going on without end is a ray",
              "angle": "two rays from one shared endpoint make an angle"}


@family("name_figure", ["figure"], "the name of a figure: point, line, line segment, ray or angle (4.G.1)",
        {"figure": {"values": list(FIGURES)}}, "figure_name")
class NameFigure:
    def draw(r, figure=None):
        return {"figure": dict(FIGURES[figure or r.choice(list(FIGURES))])}

    def solve(t):
        f = t.g("figure")
        return ans(t, [t.step("geo.name_angle", [f], WHY_FIGURE[next(k for k, v in FIGURES.items() if v == f.value)])])


# ============================================================ several steps
@family("mul_then_div", ["a", "b", "c", "story"], "(a × b) ÷ c: groups of equal size, then shared equally",
        {"a": {"range": [2, 9]}, "b": {"range": [6, 24]}, "c": {"range": [2, 9]}}, "chain_mul_div")
class MulThenDiv:
    def draw(r):
        a, b, c = r.randint(2, 9), r.randint(6, 24), r.randint(2, 9)
        return {"a": a, "b": b, "c": c} if (a * b) % c == 0 else None

    def tell(g):
        a, b, c = g["a"], g["b"], g["c"]
        return {**g, "story": [Pt(f"There are {a} boxes with {b} pencils in each,", A("equal_groups_total", [a, b])),
                               Pt(f"and the pencils are shared equally among {c} classes. How many pencils does each class get?",
                                  A("share_equally", [a * b, c]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        p = multiply(t, xs[0], xs[1], "the boxes", "the pencils in a box")
        o, ys = setup(t, t.g("story")[1], extra=[p])
        return ans(t, [unknown(t, o.value, ys, lambda a, b: quotient(t, a, b, "the pencils"))])


@family("equations_mul_div", ["a", "b", "c", "letter", "story"], "two equations for (a × b) ÷ c: the product found, then the share with a letter",
        {"a": {"range": [2, 9]}, "b": {"range": [6, 24]}, "c": {"range": [2, 9]}}, "equations_mul_div")
class EquationsMulDiv:
    def draw(r):
        g = MulThenDiv.draw(r)
        return g and {**g, "letter": "c"}

    def tell(g):
        a, b, c, L = g["a"], g["b"], g["c"], g["letter"]
        return {**g, "story": [Pt(f"Sam buys {a} packs with {b} cards in each,", A("equal_groups_total", [a, b])),
                               Pt(f"and shares all the cards equally among {c} friends. Write an equation for the number of cards, "
                                  f"and an equation with the letter {L} for the cards each friend gets.", A("share_equally", [a * b, c]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        p = multiply(t, xs[0], xs[1], "the packs", "the cards in a pack")
        e1 = t.step("eq.write_product", [xs[0], xs[1], p], "write the first equation, with the number of cards found")
        L, eqs = t.g("letter"), []
        rel = t.step("rel.share_equally", [t.g("story")[1], t.g("story")[0], p],
                     REL_WHY["share_equally"]([p.value, t.givens["c"]]), result=[p.value, t.givens["c"]])
        e2 = factor_equation(t, rel, [rel[0], rel[1]], L, "each friend's cards")
        return ans(t, [e1, e2], "the two equations")


@family("mul_then_add", ["n", "p1", "p2", "story"], "the total cost: n items at p1 each and n at p2 each",
        {"n": {"range": [12, 90]}, "p1": {"range": [2, 9]}, "p2": {"range": [2, 9]}}, "chain_mul_add")
class MulThenAdd:
    def draw(r):
        return {"n": r.randint(12, 90), "p1": r.randint(2, 9), "p2": r.randint(2, 9)}   # the declared box: p1 = p2 included

    def tell(g):
        n, p1, p2 = g["n"], g["p1"], g["p2"]
        return {**g, "story": [Pt(f"A club buys {n} pens at ${p1} each", A("equal_groups_total", [n, p1])),
                               Pt(f"and {n} notebooks at ${p2} each.", A("equal_groups_total", [n, p2])),
                               Pt("How many dollars does it spend in all?", A("join", [n * p1, n * p2]))]}

    def solve(t):
        """Two taught methods (LOG item 52): multiply each and add, or add the prices and multiply once."""
        st = t.g("story")
        ms = ["multiply each, then add", "add the prices, then multiply once"]
        m = t.pick("mul_then_add", ms, "the total cost")
        t.step("meth.each_then_add" if m == ms[0] else "meth.combine_first", [st[0], st[1], st[2]], m,
               (ms, "either works: the pens and notebooks are bought in the same number"), result=m)
        if m == ms[1]:
            q = t.step("rel.same_count", [st[0], st[1], st[2]],
                       f"{t.givens['n']} pens and {t.givens['n']} notebooks: {t.givens['n']} groups of one pen and one notebook",
                       result=[t.givens["n"], t.givens["p1"], t.givens["p2"]])
            each = add_any(t, q[1], q[2], "the price of a pen", "the price of a notebook")
            return ans(t, [multiply(t, q[0], each, "the number of pairs", "the price of a pair")])
        out = []
        for i, what in enumerate(("the price of a pen", "the price of a notebook")):
            o, xs = setup(t, st[i])
            out.append(multiply(t, xs[0], xs[1], "the number bought", what))
        o, xs = setup(t, st[2], extra=out)
        return ans(t, [add_any(t, xs[0], xs[1], "the cost of the pens", "the cost of the notebooks")])


@family("mul_then_group", ["rows", "per_row", "size", "story"], "how many containers of `size` hold rows × per_row items (every item packed)",
        {"rows": {"range": [6, 12]}, "per_row": {"range": [6, 12]}, "size": {"range": [3, 9]}, "leftover": {"values": ["must_fit", "drop"]}}, "chain_mul_group")
class MulThenGroup:
    def draw(r):
        # what is left over packed or dropped, and groups of 3 (MCAS-2022-10: 8 sheets of 10 stickers, 3 to a poster; LOG item 88)
        a, b, c = r.randint(6, 12), r.randint(6, 12), r.randint(3, 9)
        return {"rows": a, "per_row": b, "size": c, "leftover": r.choice(["must_fit", "drop"])} if (a * b) % c else None

    def tell(g):
        a, b, c, kind = g["rows"], g["per_row"], g["size"], g.get("leftover", "must_fit")
        ask = (f"How many trays of {c} are needed to hold every plant?" if kind == "must_fit"
               else f"How many trays of {c} plants can be filled?")
        return {"rows": a, "per_row": b, "size": c,
                "story": [Pt(f"A garden has {a} rows of {b} plants.", A("equal_groups_total", [a, b])),
                          Pt(ask, A("how_many_groups", [a * b, c], leftover=kind))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        n = multiply(t, xs[0], xs[1], "the rows", "the plants in a row")
        part = t.g("story")[1]
        o, ys = setup(t, part, extra=[n])
        q, rem = divide(t, ys[0], ys[1], "the plants")
        return ans(t, [leftover(t, part, q, rem)])


@family("sub_then_div", ["total", "used", "size", "story"], "(total − used) ÷ size, with what is left over treated as the story says",
        {"total": {"range": [200, 999]}, "used": {"range": [20, 150]}, "size": {"range": [3, 9]}, "leftover": {"values": ["must_fit", "drop"]}}, "chain_sub_div")
class SubThenDiv:
    def draw(r):
        tot, used, c = r.randint(200, 999), r.randint(20, 150), r.randint(3, 9)
        return {"total": tot, "used": used, "size": c, "leftover": r.choice(["must_fit", "drop"])} if (tot - used) % c else None

    def tell(g):
        tot, used, c, kind = g["total"], g["used"], g["size"], g["leftover"]
        ask = (f"How many bags of {c} are needed to hold every apple that is left?" if kind == "must_fit"
               else f"How many bags of {c} can be filled with the apples that are left?")
        return {"total": tot, "used": used, "size": c,
                "story": [Pt(f"A farm picks {tot} apples and sells {used} of them.", A("take_away", [tot, used])),
                          Pt(ask, A("how_many_groups", [tot - used, c], leftover=kind))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        left = unknown(t, o.value, xs, lambda a, b: sub_any(t, a, b, "the apples picked", "the apples sold"))
        part = t.g("story")[1]
        o, ys = setup(t, part, extra=[left])
        q, rem = divide(t, ys[0], ys[1], "the apples left")
        return ans(t, [leftover(t, part, q, rem)])


@family("equation_div", ["total", "each", "letter", "story"], "an equation for the number of items bought, with a letter for the unknown, and its solution",
        {"total": {"range": [4, 81]}, "each": {"range": [2, 9]}}, "equation_and_answer")
class EquationDiv:
    def draw(r):
        # the letter is one the family's items use (a released item writes b; LOG item 83)
        e, n = r.randint(2, 9), r.randint(2, 9)
        return {"total": e * n, "each": e, "letter": r.choice(["b", "n"])}

    def tell(g):
        return {**g, "story": [Pt(f"Pens cost ${g['each']} each, and Sam spends ${g['total']} on pens. "
                                  f"Write an equation with the letter {g['letter']} for the number of pens, and solve it.",
                                  A("how_many_groups", [g["total"], g["each"]]))]}

    def solve(t):
        eqs = []
        L = t.g("letter")
        # the equation's form is decided apart from how it is solved (review 10 S-2)
        o, xs = setup(t, t.g("story")[0], then=lambda r, xs: eqs.append(factor_equation(t, r, xs, L, "the number of pens")))
        n = unknown(t, o.value, xs, lambda a, b: quotient(t, a, b, "the dollars spent"))
        return ans(t, [eqs[0], n], "the equation and the number")


@family("estimate_total", ["nums", "unit", "story"], "about how many in all, rounding each number to the unit first",
        {"terms": {"range": [2, 3]}, "unit": {"values": [100]}}, "estimate_total")
class EstimateTotal:
    def draw(r, terms=3):
        return {"nums": [r.randint(100, 999) for _ in range(terms)], "unit": 100}

    def tell(g):
        ns = g["nums"]
        listed = ", ".join(str(n) for n in ns[:-1]) + f" and {ns[-1]}"
        months = {2: "two", 3: "three"}[len(ns)]
        return {**g, "story": [Pt(f"A store sells {listed} books in {months} months. About how many books is that in all, if each number is rounded to the nearest hundred?",
                                  A("join", [(n + 50) // 100 * 100 for n in ns]))]}

    def solve(t):
        rs = [round_to(t, x, t.g("unit"), "the number of books") for x in items(t, "nums")]
        o, xs = setup(t, t.g("story")[0], extra=rs)
        return ans(t, [add_many(t, xs, "the rounded numbers")])


def closest_of(t, x, cands, unit):
    """The candidate nearest x: for each, how far it is (the larger less the smaller), keeping the nearest so far."""
    best, bestd = None, None
    opts = (["take the new one", "keep the one you have"], "the new candidate is closer than the best so far")
    dopts = (["take the number from it", "take it from the number"], "the candidate is above the number")
    for c in cands:
        if c.value <= 1000 and x.value <= 1000:      # whole numbers up to 1,000 in one step (LOG item 51)
            rel = t.step("cmp.whole", [c, x], f"is {c.value:,} above or below {x.value:,}?")
        else:                                         # past 1,000, place by place (LOG item 83)
            rel = compare_big(t, c, x, "the candidate", "the number")
        if rel.value == ">":
            t.step("dist.decide_from_candidate", [rel], f"{c.value:,} is above {x.value:,}: the distance is {c.value:,} − {x.value:,}", dopts)
            dist = sub_any(t, c, x, "the candidate", "the number")
        else:
            where = "below" if rel.value == "<" else "the same as"
            t.step("dist.decide_from_candidate", [rel], f"{c.value:,} is {where} {x.value:,}: the distance is {x.value:,} − {c.value:,}", dopts)
            dist = sub_any(t, x, c, "the number", "the candidate")
        if best is None:
            best, bestd = c, dist
            continue
        rr = t.step("cmp.whole", [dist, bestd], f"{dist.value:,} {unit} away, against {bestd.value:,} for the best so far")
        if rr.value == "<":
            t.step("cmp.decide_keep", [rr], f"{c.value:,} is closer", opts)
            best, bestd = c, dist
        else:
            t.step("cmp.decide_keep", [rr], f"{best.value:,} is still closer", opts)
    return best


def _nearest(x, cands):
    return min(cands, key=lambda c: abs(c - x))


@family("closest_left", ["goal", "done1", "done2", "cands", "story"], "which candidate is closest to what is left of goal after done1 and then done2",
        {"goal": {"range": [300, 999]}, "cands": {"values": [4]}}, "closest_left")
class ClosestLeft:
    def draw(r):
        # each part up to half the goal, and at least 100 left (a released item puts in 252 and 155 of 750;
        # LOG item 83)
        g = r.randint(300, 999)
        d1, d2 = r.randint(50, g // 2), r.randint(50, g // 2)
        x = g - d1 - d2
        if x < 100:
            return None
        near = (x + 25) // 50 * 50
        start = max(0, near - 50 * r.randint(0, 3))
        cands = [start + 50 * i for i in range(4)]
        ds = sorted(abs(c - x) for c in cands)
        return {"goal": g, "done1": d1, "done2": d2, "cands": cands} if ds[0] < ds[1] else None

    def tell(g):
        cs = ", ".join(str(c) for c in g["cands"][:-1]) + f" or {g['cands'][-1]}"
        return {**g, "story": [Pt(f"A puzzle has {g['goal']} pieces. {g['done1']} pieces are put in on the first day and {g['done2']} on the second. "
                                  f"Which is closest to the number of pieces still to put in: {cs}?",
                                  A("missing_part", [g["goal"], g["done1"], g["done2"]]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        # rounding first is refused (LOG item 62): whether it picks the right option cannot be read before it is done
        left = missing_part_of(t, xs[0], xs[1:], "the pieces put in", missing=True)
        return ans(t, [closest_of(t, left, items(t, "cands"), "pieces")])


# ============================================================ number names, scales, cards
def from_words(t, w):
    per = t.step("name.periods", [w], "split the name at the word “thousand”")
    parts = []
    if per.value[0]:
        th = t.step("name.read", [per[0]], f"read the thousands: “{per.value[0]}”")
        parts.append(t.step("pv.term_thousands", [th], f"{th.value} thousand is {th.value * 1000:,}"))
    if per.value[1]:
        parts.append(t.step("name.read", [per[1]], f"read the rest: “{per.value[1]}”"))
    return parts[0] if len(parts) == 1 else add_any(t, parts[0], parts[1], "the thousands", "the rest")


@family("from_words", ["words"], "the number named by `words`, in standard form", {"n": {"range": [1000, 999999]}, "digits": {"range": [4, 6]}}, "from_words")
class FromWords:
    def draw(r, digits=5):
        return {"words": P._words(ndig(r, digits))}

    def solve(t):
        return ans(t, [from_words(t, t.g("words"))])


@family("words_compare_test", ["words", "op", "b"], "whether the statement (number named by words) op b is true",
        {"digits": {"range": [1, 9]}}, "words_relation_test")
class WordsCompareTest:
    def draw(r, digits=5):
        n, b = close_pair(r, digits)
        try:
            words = P._words(n)
            named = P._from_words(words) == n
        except (IndexError, TypeError):
            named = False
        if not named:           # a number the words do not name: not a problem of this family
            return None
        return {"words": words, "b": b, "op": r.choice(["<", ">"])}

    def solve(t):
        n = from_words(t, t.g("words"))
        rel = compare_big(t, n, t.g("b"), "the number named", "the other number")
        return ans(t, [t.step("test.relation", [rel, t.g("op")], f"the statement says {t.givens['op']}; the numbers say {rel.value}")])


@family("expanded_words_test", ["coefs", "units", "words"], "whether the expanded form (coefs[i] × units[i], summed) names the same number as `words`",
        {"n": {"range": [10000, 99999]}}, "expanded_words_test")
class ExpandedWordsTest:
    def draw(r):
        n = ndig(r, 5)
        terms = [[int(c), 10 ** i] for i, c in reversed(list(enumerate(reversed(str(n))))) if c != "0"]
        m = n if r.randint(1, 2) == 1 or str(n)[1] == "0" else int(str(n)[1:])
        return {"coefs": [c for c, u in terms], "units": [u for c, u in terms], "words": P._words(m)}

    def solve(t):
        vals = [times_one(t, c, u) if u.value == 1 else t.step("pv.times_pow10", [c, u], f"{c.value} × {u.value:,} = {c.value * u.value:,}")
                for c, u in zip(items(t, "coefs"), items(t, "units"))]
        a = add_many(t, vals, "the terms")
        b = from_words(t, t.g("words"))
        return ans(t, [t.step("test.equal", [a, b], f"{a.value:,} and {b.value:,}")])


@family("scale_read", ["scale", "label"], "the amount a measuring scale shows: its top mark is labelled `label`, the marks below it cut it into equal intervals",
        {"intervals": {"values": [2, 4, 5, 10]}, "per_mark": {"values": [1, 2, 5, 10, 50, 100]}}, "scale_read")
class ScaleRead:
    def draw(r):
        k, per = r.choice([2, 4, 5, 10]), r.choice([1, 2, 5, 10, 50, 100])
        return {"scale": {"intervals": k, "level": r.randint(1, k - 1)}, "label": k * per}

    def solve(t):
        k = t.step("cnt.intervals", [t.g("scale")], "count the equal intervals up to the labelled mark")
        L = t.givens["label"]
        per = rel_div(t, "share_equally", t.g("label"), k, f"{L:,} cut into {k.value} equal intervals: one interval times {k.value} makes {L:,}", "the label")
        lv = t.step("cnt.level", [t.g("scale")], "count the intervals up to the level")
        if lv.value == 1:      # one interval up: the level is one interval's worth (a count of 1 is not multiplied)
            return ans(t, [t.step("scale.one_interval", [lv, per], f"the level is 1 interval up: one interval's worth, {per.value:,}")])
        return ans(t, [rel_mul(t, lv, per, f"{lv.value} intervals of {per.value:,} each", "the intervals", "the amount in each")])


@family("round_cards", ["cards", "target", "unit", "want"], "the (greatest, least or any) number made of all the cards that rounds to target at the nearest unit",
        {"cards": {"values": [4]}, "unit": {"values": [100, 1000]}, "want": {"values": ["greatest", "least", "any"]}}, "rounds_to_with_cards")
class RoundCards:
    def draw(r, target=None, unit=None, want=None):
        cards = r.sample(range(10), 4)
        unit = unit or r.choice([100, 1000])
        nums = [int("".join(map(str, q))) for q in itertools.permutations(cards) if q[0]]
        if target is None:
            target = (r.choice(nums) + unit // 2) // unit * unit
        elif not any((n + unit // 2) // unit * unit == target for n in nums):
            return None
        if target - unit // 2 < 1000:
            return None      # the range starts at a 4-digit number (LOG item 33)
        return {"cards": cards, "target": target, "unit": unit, "want": want or r.choice(["greatest", "least", "any"])}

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
            """Fill place k (0 = thousands). Returns the cards placed from here on, or None if stuck."""
            left = list(cards)
            for p_ in picked:
                left.remove(p_.value)
            pk = 3 - k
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
                if k == 3:
                    # the last card left is the only one that can go here: no rival, no step (LOG items 26, 81)
                    return [cref]
                lrefs = [t.g("cards")[cards.index(x)] for x in left]
                d = t.step("card.put", [cref, *lrefs, *lic, *free], f"put the {c} in {where}" + ("" if tight_lo or tight_hi else ": the number is already inside the range, so the card fits"))
                # does each bound still bind the places below? only while the digits so far equal its digits (LOG item 48)
                bopts = (["still binds", "no longer binds"], "the card equals the bound's digit in this place")
                nlo, nhi = tight_lo and rl.value == "=", tight_hi and rh.value == "="
                nfree = list(free)
                if tight_lo:
                    bl = t.step("card.decide_low_binds" if nlo else "card.decide_low_binds", [rl],
                           f"{c} equals {L[pk].value}: the least number still limits the next place" if nlo else
                           f"{c} is more than {L[pk].value}: the number is above {lo_v:,} whatever comes next", bopts)
                    if not nlo:
                        nfree.append(bl)
                if tight_hi:
                    bh = t.step("card.decide_high_binds" if nhi else "card.decide_high_binds", [rh],
                           f"{c} equals {H[pk].value}: the greatest number still limits the next place" if nhi else
                           f"{c} is less than {H[pk].value}: the number is below {hi.value:,} whatever comes next", bopts)
                    if not nhi:
                        nfree.append(bh)
                rest = place(k + 1, picked + [d[0]], nlo, nhi, nfree)
                if rest is not None:
                    return [d[0]] + rest
            return None

        tight_hi, free = True, []
        if len(H) > len(cards):
            # the greatest number in the range has more places than the cards can fill: every number they
            # make is below it, so it limits no place (LOG item 82)
            ph = count_places(t, hi, "the greatest number in the range")
            nc = t.step("cnt.items", [t.g("cards")], f"count the cards: {len(cards)}")
            rp = t.step("cmp.whole", [nc, ph], f"{len(cards)} places against {ph.value}")
            free.append(t.step("card.decide_places_free", [rp], f"the cards make {len(cards)} places, fewer than the {ph.value} of {hi.value:,}: "
                               "every number they make is below it", (["still binds", "no longer binds"], "the cards make fewer places than the greatest number in the range")))
            tight_hi = False
        picked = place(0, [], True, tight_hi, free)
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


@family("div_place_test", ["a", "b", "c"], "whether a ÷ b = c, where a and b have the same digits and a has more zeros",
        {"a": {"range": [10, 90000]}}, "place_quotient_test")
class DivPlaceTest:
    def draw(r, holds=None):
        d = r.randint(1, 9)
        i, j = sorted(r.sample(range(0, 5), 2))
        q = 10 ** (j - i)
        return {"a": d * 10 ** j, "b": d * 10 ** i, "c": q if holds else r.choice([q, q, q * 10, q // 10 or 10])}

    def solve(t):
        k = t.step("pv.place_ratio", [t.g("a"), t.g("b")], f"{t.givens['a']:,} is {t.givens['b']:,} with its digits moved {len(str(t.givens['a'])) - len(str(t.givens['b']))} places left")
        return ans(t, [t.step("test.equal", [k, t.g("c")], f"the quotient is {k.value:,}; the equation says {t.givens['c']:,}")])


# ============================================================ families of the items sampled from the 2018–2023 forms
# (note 39 S2: MCAS 2018, 2019, 2021–2023 and NYSTP 2023 pooled with the forms already sampled; LOG item 88).
# Each is an item's problem in our own words, worked by the methods the families above already teach.
@family("compare_whole", ["a", "b"], "the relation between the whole numbers a and b", {"digits": {"range": [4, 6]}}, "relation")
class CompareWhole:
    def draw(r, digits=6):
        a, b = close_pair(r, digits)
        return {"a": a, "b": b}

    def solve(t):
        return ans(t, [compare_big(t, t.g("a"), t.g("b"))])


@family("compare_sum_group", ["a", "k", "size", "story"], "how many containers of `size` hold a items and k times as many more (every item packed)",
        {"a": {"range": [2, 12]}, "k": {"range": [2, 5]}, "size": {"range": [3, 9]}}, "chain_times_join_group")
class CompareSumGroup:
    def draw(r):
        a, k, c = r.randint(2, 12), r.randint(2, 5), r.randint(3, 9)
        return {"a": a, "k": k, "size": c} if (a + k * a) % c else None

    def tell(g):
        a, k, c = g["a"], g["k"], g["size"]
        return {**g, "story": [Pt(f"Ana buys {a} pretzels, and Ben buys {k} times as many as Ana.", A("equal_groups_total", [k, a])),
                               Pt("They put all their pretzels together.", A("join", [a, k * a])),
                               Pt(f"How many bags of {c} do they need to hold every pretzel?", A("how_many_groups", [a + k * a, c], leftover="must_fit"))]}

    def solve(t):
        st = t.g("story")
        o, xs = setup(t, st[0])
        b = multiply(t, xs[0], xs[1], "the times as many", "Ana's pretzels")
        o, xs = setup(t, st[1], extra=[t.g("a"), b])
        n = add_any(t, xs[0], xs[1], "Ana's pretzels", "Ben's pretzels")
        o, ys = setup(t, st[2], extra=[n])
        q, rem = divide(t, ys[0], ys[1], "the pretzels")
        return ans(t, [leftover(t, st[2], q, rem)])


@family("add_then_div", ["a", "b", "size", "story"], "(a + b) ÷ size, with what is left over treated as the story says",
        {"a": {"range": [10, 99]}, "b": {"range": [10, 99]}, "size": {"range": [3, 9]}, "leftover": {"values": ["must_fit", "drop"]}}, "chain_add_div")
class AddThenDiv:
    def draw(r):
        a, b, c = r.randint(10, 99), r.randint(10, 99), r.randint(3, 9)
        return {"a": a, "b": b, "size": c, "leftover": r.choice(["must_fit", "drop"])} if (a + b) % c else None

    def tell(g):
        a, b, c, kind = g["a"], g["b"], g["size"], g.get("leftover", "drop")
        ask = (f"How many bags of {c} are needed to hold every pin?" if kind == "must_fit"
               else f"Each poster takes {c} pins. How many posters can be hung with the pins?")
        return {"a": a, "b": b, "size": c,
                "story": [Pt(f"One box has {a} pins and another has {b} pins.", A("join", [a, b])),
                          Pt(ask, A("how_many_groups", [a + b, c], leftover=kind))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        n = add_any(t, xs[0], xs[1], "the first box", "the second box")
        part = t.g("story")[1]
        o, ys = setup(t, part, extra=[n])
        q, rem = divide(t, ys[0], ys[1], "the pins")
        return ans(t, [leftover(t, part, q, rem)])


@family("add_sub_story", ["nums", "used", "story"], "the sum of three amounts, less an amount taken away, told as a story",
        {"terms": {"values": [3]}, "digits": {"values": [4]}}, "chain_add_sub")
class AddSubStory:
    def draw(r):
        ns = [r.randint(1000, 4999) for _ in range(3)]
        used = r.randint(1000, sum(ns) - 1000)
        return {"nums": ns, "used": used}

    def tell(g):
        a, b, c = g["nums"]
        return {**g, "story": [Pt(f"A library has {a:,} books, a second has {b:,}, and a third has {c:,}.", A("join", [a, b, c])),
                               Pt(f"They give away {g['used']:,} books. How many books do they have left?", A("take_away", [a + b + c, g["used"]]))]}

    def solve(t):
        st = t.g("story")
        o, xs = setup(t, st[0])
        s = add_many(t, xs, "the books")
        o, ys = setup(t, st[1], extra=[s])
        return ans(t, [unknown(t, o.value, ys, lambda a, b: sub_any(t, a, b, "the books in all", "the books given away"))])


@family("to_improper", ["w", "n", "d"], "the mixed number w n/d as a fraction", {"w": {"range": [1, 5]}, "d": {"range": [2, 12]}}, "improper")
class ToImproper:
    def draw(r):
        d = r.randint(2, 12)
        return {"w": r.randint(1, 5), "n": r.randint(1, d - 1), "d": d}

    def solve(t):
        n = to_improper(t, t.g("w"), t.g("n"), t.g("d"))
        return ans(t, [of_parts(t, n, t.g("d"))])


@family("to_mixed", ["n", "d"], "the fraction n/d (more than 1) as a mixed number", {"d": {"range": [2, 9]}}, "to_mixed")
class ToMixed:
    def draw(r):
        d = r.randint(2, 9)      # the wholes are found by dividing by d, one digit (as whole_times_mixed)
        n = r.randint(d + 1, 9 * d)
        return {"n": n, "d": d} if n % d else None

    def solve(t):
        u = unit_counts(t, [t.g("n")], t.g("d"))[0]
        w, n = make_wholes(t, u, t.g("d"))
        return mixed_answer(t, w, n, t.g("d"))


def _mixed_add_solve(t, xs, d):
    """w1 n1/d + w2 n2/d by either taught method (LOG item 40); a second number with no wholes (w2 = 0) adds
    its parts alone."""
    m = mix_method(t, [*xs, d])
    xs[1], xs[3] = unit_counts(t, [xs[1], xs[3]], d)
    if m == MIX_METHODS[0]:
        if xs[2].value == 0:
            n = add_any(t, xs[1], xs[3], "the first parts", "the second parts")
            w = xs[0]
            opts = (["make a whole", "keep the fraction"], "the parts make at least one whole")
            if n.value >= d.value:
                t.step("mix.decide_keep", [n, d], f"{n.value} parts are at least {d.value}: they make another whole", opts)
                n = sub_any(t, n, d, "the parts", "one whole's parts")
                w = t.step("cnt.next", [w], f"one more whole: {w.value} + 1")
            else:
                t.step("mix.decide_keep", [n, d], f"{n.value} parts are less than a whole: keep them as a fraction", opts)
        else:
            w, n = mixed_add(t, *xs, d)
        return mixed_answer(t, w, n, d)
    a = to_improper(t, xs[0], xs[1], d)
    b = xs[3] if xs[2].value == 0 else to_improper(t, xs[2], xs[3], d)
    w, n = make_wholes(t, add_any(t, a, b, "the first number's parts", "the second number's parts"), d)
    return mixed_answer(t, w, n, d)


@family("mixed_add", ["w1", "n1", "w2", "n2", "d"], "w1 n1/d + w2 n2/d as a mixed number", {"d": {"range": [3, 10]}, "w": {"range": [1, 9]}}, "mixed_sum")
class MixedAdd:
    def draw(r):
        d = r.randint(3, 10)
        a, b = r.randint(d + 1, 9 * d), r.randint(d + 1, 9 * d)
        if a % d == 0 or b % d == 0:      # a whole number: no fraction to add (as mixed_sub, LOG item 82)
            return None
        return {"w1": a // d, "n1": a % d, "w2": b // d, "n2": b % d, "d": d}

    def solve(t):
        return _mixed_add_solve(t, [t.g(k) for k in ("w1", "n1", "w2", "n2")], t.g("d"))


@family("mixed_add_story", ["w1", "n1", "w2", "n2", "d", "story"], "w1 n1/d and w2 n2/d put together, told as a story, as a mixed number",
        {"d": {"range": [3, 10]}, "w": {"range": [0, 9]}}, "mixed_sum")
class MixedAddStory:
    def draw(r):
        d = r.randint(3, 10)
        a, b = r.randint(d + 1, 9 * d), r.randint(1, 9 * d)
        return {"w1": a // d, "n1": a % d, "w2": b // d, "n2": b % d, "d": d} if a % d and b % d else None

    def tell(g):
        w1, n1, w2, n2, d = (g[k] for k in ("w1", "n1", "w2", "n2", "d"))
        second = f"{n2}/{d}" if w2 == 0 else f"{w2} {n2}/{d}"
        return {**g, "story": [Pt(f"Rosa mixes {w1} {n1}/{d} gallons of one juice with {second} gallon{'s' if w2 else ''} of another. How many gallons of juice does she make?",
                                  A("join", [[w1, n1], [w2, n2]]))]}

    def solve(t):
        g = t.givens
        st = t.g("story")[0]
        t.step("rel.join", [st], REL_WHY["join"]([f"{g['w1']} {g['n1']}/{g['d']}", f"{g['n2']}/{g['d']}" if g["w2"] == 0 else f"{g['w2']} {g['n2']}/{g['d']}"]),
               result=[[g["w1"], g["n1"]], [g["w2"], g["n2"]]])
        return _mixed_add_solve(t, [t.g(k) for k in ("w1", "n1", "w2", "n2")], t.g("d"))


@family("hours_fraction", ["w", "n", "d", "from", "to"], "w n/d hours in minutes", {"w": {"range": [1, 5]}, "d": {"values": [2, 3, 4, 6]}}, "hours_minutes",
        fixed={"from": "h", "to": "min"})
class HoursFraction:
    def draw(r):
        d = r.choice([2, 3, 4, 6])
        return {"w": r.randint(1, 5), "n": r.randint(1, d - 1), "d": d}

    def solve(t):
        k = t.step("unit.factor", [t.g("from"), t.g("to")], "how many minutes in one hour?")
        m = unit_times(t, t.g("w"), k)
        # n/d of an hour: the hour's minutes cut into d equal parts, n of them (4.NF.4 with a whole number of minutes)
        one = rel_div(t, "share_equally", k, t.g("d"), f"{k.value} minutes cut into {t.givens['d']} equal parts: one part times {t.givens['d']} makes {k.value}", "the minutes in an hour")
        part = one if t.givens["n"] == 1 else rel_mul(t, t.g("n"), one, f"{t.givens['n']} of those parts", "the parts", "the minutes in one part")
        # the quotient's digits sit in the division, not in a place-value column (note 79 §1): the sum
        # writes the part into the chart afresh
        t.charts.pop(part.ref, None)
        return ans(t, [add_any(t, m, part, "the minutes in the whole hours", "the minutes in the part of an hour")])


@family("order_lengths", ["qs", "units", "small", "mid"], "lengths in inches, feet and yards, from least to greatest, as inches",
        {"lengths": {"values": [4]}}, "lengths_ascending", fixed={"small": "in", "mid": "ft"})
class OrderLengths:
    def draw(r):
        us = [r.choice(["in", "ft", "yd"]) for _ in range(4)]
        qs = [r.randint(13, 150) if u == "in" else r.randint(2, 12) if u == "ft" else r.randint(1, 4) for u in us]
        ins = [q * {"in": 1, "ft": 12, "yd": 36}[u] for q, u in zip(qs, us)]
        return {"qs": qs, "units": us} if len(set(ins)) == 4 and len(set(us)) > 1 else None

    @staticmethod
    def solve(t, method="insert"):
        k = {}
        ins = []
        for i, u in enumerate(t.givens["units"]):
            q = t.g("qs")[i]
            if u == "in":
                ins.append(q)
                continue
            if u == "yd":
                if "yd" not in k:
                    k["yd"] = t.step("unit.factor", [t.g("units")[i], t.g("mid")], "how many feet in one yard?")
                q = unit_times(t, q, k["yd"])
            if "ft" not in k:
                k["ft"] = t.step("unit.factor", [t.g("mid"), t.g("small")], "how many inches in one foot?")
            ins.append(unit_times(t, q, k["ft"]))
        placed = insert_all(t, ins, lambda x, y: t.step("cmp.whole", [x, y], f"compare {x.value} inches and {y.value} inches"), lambda x: f"{x.value} inches")
        return ans(t, placed, "least to greatest, in inches")


@family("dec_order", ["xs"], "the decimals from least to greatest", {"xs": {"range": [3, 5]}}, "dec_ascending")
class DecOrder:
    def draw(r):
        n = r.randint(3, 5)
        vs = r.sample(range(1, 200), n)
        return {"xs": [_fmt(v) for v in vs]} if all(v % 100 for v in vs) else None

    def solve(t):
        # every decimal counted in hundredths once (4.NF.5, item 36: decimals are compared as counts of one unit),
        # then the counts placed one by one (insertion, LOG item 34)
        xs = items(t, "xs")
        counts, hund = [], None
        for x in xs:
            n, d = read_dec(t, x)
            if d.value == 100:
                hund = d
            counts.append((n, d))
        out = {}
        for x, (n, d) in zip(xs, counts):
            if d.value == 10 and hund is not None:
                n = tenths_as_hundredths(t, n, d, hund)
            out[x.ref] = n
        D = hund or counts[0][1]
        by = {id(out[x.ref]): x for x in xs}
        placed = insert_all(t, [out[x.ref] for x in xs], lambda a, b: t.step("frac.cmp_like", [a, D, b, D], f"{a.value} against {b.value}"),
                            lambda a: f"{a.value} {'hundredths' if D.value == 100 else 'tenths'}")
        return ans(t, [by[id(p)] for p in placed], "least to greatest")


@family("order_fractions", ["f1", "f2", "f3"], "the three fractions (each [numerator, denominator]) from least to greatest", {"d": {"range": [2, 12]}}, "frac_ascending")
class OrderFractions:
    def draw(r):
        fs = []
        for _ in range(3):
            d = r.randint(2, 12)
            fs.append([r.randint(1, d - 1), d])
        vals = [P._F(*f) for f in fs]
        return {"f1": fs[0], "f2": fs[1], "f3": fs[2]} if len(set(vals)) == 3 else None

    def solve(t):
        fs = [t.g(k) for k in ("f1", "f2", "f3")]
        placed = insert_all(t, fs, lambda x, y: frac_compare(t, x[0], x[1], y[0], y[1]), lambda x: f"{x.value[0]}/{x.value[1]}")
        return ans(t, placed, "least to greatest")


@family("from_expanded", ["terms"], "the number whose expanded form is the sum of terms, in standard form", {"terms": {"range": [3, 6]}}, "from_expanded")
class FromExpanded:
    def draw(r):
        k = r.randint(4, 6)
        places = sorted(r.sample(range(k), r.randint(3, k)), reverse=True)
        if places[0] != k - 1:
            return None
        return {"terms": [r.randint(1, 9) * 10 ** p for p in places]}

    def solve(t):
        return ans(t, [combine(t, items(t, "terms"))])


@family("whole_times_missing", ["a_n", "d", "m", "c_n"], "the whole number □ that makes □ × a_n/d = m × c_n/d true",
        {"d": {"range": [2, 12]}, "k": {"range": [2, 9]}}, "missing_whole_times")
class WholeTimesMissing:
    def draw(r):
        d = r.randint(2, 12)
        a, c = r.randint(1, min(9, d - 1)), r.randint(1, d - 1)      # the divisor of the partial quotients is one digit
        k = r.randint(2, 9)
        if (k * a) % c:
            return None
        return {"a_n": a, "d": d, "m": k * a // c, "c_n": c}

    def solve(t):
        d = t.g("d")
        a, c = unit_counts(t, [t.g("a_n"), t.g("c_n")], d)
        right = c if t.givens["m"] == 1 else multiply(t, t.g("m"), c, "the number of groups", "the parts in each")
        why = f"{right.value} parts of size 1/{d.value} on the right, in groups of {a.value} parts on the left: the number of groups is the missing factor"
        return ans(t, [rel_div(t, "how_many_groups", right, a, why, "the parts")])


@family("equation_product", ["k", "each", "letter", "story"], "an equation, with a letter for the total, for k equal groups of `each`",
        {"k": {"range": [2, 9]}, "each": {"range": [2, 24]}}, "equation_total")
class EquationProduct:
    def draw(r):
        return {"k": r.randint(2, 9), "each": r.randint(2, 24), "letter": r.choice(["n", "m"])}

    def tell(g):
        return {**g, "story": [Pt(f"Tim has {g['k']} packs of markers, and each pack has {g['each']} markers. "
                                  f"Write an equation with the letter {g['letter']} for the number of markers Tim has.",
                                  A("equal_groups_total", [g["k"], g["each"]]))]}

    def solve(t):
        o, xs = setup(t, t.g("story")[0])
        return ans(t, [t.step("eq.write_total", [xs[0], xs[1], t.g("letter")], f"equal groups: the total is the product, so write {xs[0].value} × {xs[1].value} = {t.givens['letter']}")])


@family("whole_minus_times", ["whole", "a_n", "a_d", "k", "story"], "what is left of `whole` after k pieces of a_n/a_d are used, as a mixed number",
        {"whole": {"range": [2, 9]}, "a_d": {"range": [2, 8]}, "k": {"range": [2, 12]}}, "whole_minus_times")
class WholeMinusTimes:
    def draw(r):
        d = r.randint(2, 8)
        w, a, k = r.randint(2, 9), r.randint(1, d - 1), r.randint(2, 12)
        return {"whole": w, "a_n": a, "a_d": d, "k": k} if 0 < w * d - k * a and (w * d - k * a) % d else None

    def tell(g):
        return {**g, "story": [Pt(f"A cook uses {g['a_n']}/{g['a_d']} pound of meat for each burger and makes {g['k']} burgers.", A("equal_groups_total", [g["k"], g["a_n"]])),
                               Pt(f"The cook had {g['whole']} pounds of meat. How many pounds are left?", A("take_away", [g["whole"] * g["a_d"], g["k"] * g["a_n"]]))]}

    def solve(t):
        d = t.g("a_d")
        u = unit_counts(t, [t.g("a_n")], d)[0]
        o, xs = setup(t, t.g("story")[0], extra=[u], show=f"{t.givens['k']} × {t.givens['a_n']}/{t.givens['a_d']}")
        used = multiply(t, xs[0], xs[1], "the burgers", "the parts in each")
        one = whole_as(t, d)
        have = multiply(t, t.g("whole"), one, "the pounds", "the parts in one pound")
        o, ys = setup(t, t.g("story")[1], extra=[have, used])
        left = unknown(t, o.value, ys, lambda a, b: sub_any(t, a, b, "the parts the cook had", "the parts used"))
        w, n = make_wholes(t, left, d)
        return mixed_answer(t, w, n, d)
