"""Grade 4 families (note 39 S4): each sampled item's problem in our own words.

A family is the problem, not the publisher's format (S5; note 15 §7.18
rule 1). Where the source asks for a value, the family asks for that
value. Where the source's stem quantifies over its answer options ("which
comparison is true?", "which number rounds to 17,000?"), the obligation it
samples is a test of one statement, so the family is that test on one
candidate (LOG item 2).

Each family: givens, requested, params (declared ranges, machine-readable),
checker (a name in productions.CHECKERS), draw (a generator inside the
declared ranges) and solve (the taught method, written as a Trace).
"""
import random
from fractions import Fraction as F
from teacher import (Trace, split, compose, column_add, column_sub, mul_by_digit, long_div, compare_big,
                     expanded, round_to, common_scale, to_mixed, to_improper, mul_any, PLACE, P)

FAMILIES = {}


def family(fid, givens, requested, params, checker, fixed=None):
    """`fixed`: givens whose value the family's statement settles (the story's
    relation, the quantity asked for, the shape named). They are givens of every
    problem of the family, declared here and displayed with the problem."""
    fixed = fixed or {}

    def deco(cls):
        cls.id, cls.requested, cls.params, cls.checker = fid, requested, params, checker
        cls.givens = list(givens) + [k for k in fixed if k not in givens]
        cls.fixed = fixed
        orig = cls.draw

        def draw(*a, **k):
            g = orig(*a, **k)
            return {**g, **fixed} if g else g
        cls.draw = staticmethod(draw)
        FAMILIES[fid] = cls
        return cls
    return deco


def ndig(r, k):
    return r.randint(10 ** (k - 1), 10 ** k - 1)


def ans(t, refs, reason="write the answer"):
    return t.step("ans.state", refs, reason)


# ============================================================ whole-number operations
@family("add_multi", ["a", "b"], "the sum a + b", {"a_digits": {"range": [3, 6]}, "b_digits": {"range": [3, 6]}}, "sum")
class AddMulti:
    def draw(r, a_digits=5, b_digits=4):
        return {"a": ndig(r, a_digits), "b": ndig(r, b_digits)}

    def solve(t):
        return compose(t, column_add(t, t.g("a"), t.g("b")), "the sum")


@family("sub_multi", ["a", "b"], "the difference a − b", {"a_digits": {"range": [4, 6]}, "b_digits": {"range": [3, 5]}}, "difference")
class SubMulti:
    def draw(r, a_digits=5, b_digits=4):
        a, b = ndig(r, a_digits), ndig(r, b_digits)
        return {"a": max(a, b), "b": min(a, b)} if a != b else None

    def solve(t):
        return compose(t, column_sub(t, t.g("a"), t.g("b")), "the difference")


@family("add_missing", ["a", "s"], "the missing addend: a + ? = s", {"a_digits": {"values": [3]}, "s_digits": {"values": [4]}}, "missing_addend",
        fixed={"relation": "take_away"})
class AddMissing:
    def draw(r, a_digits=3, s_digits=4):
        return {"a": ndig(r, a_digits), "s": ndig(r, s_digits)}

    def solve(t):
        t.step("op.take_away", [Ref_tag(t, "take_away")], "the sum minus the known part leaves the missing part",
               (["+", "−", "×", "÷"], "a whole and one of its parts are known"))
        return compose(t, column_sub(t, t.g("s"), t.g("a"), "the sum", "the known addend"), "the missing addend")


def Ref_tag(t, tag):
    """The story relation, a given of the problem (read from its wording)."""
    return _const_given(t, "relation", tag)


def _const_given(t, name, value):
    """A given the family fixes (declared with `fixed=`)."""
    if t.givens.get(name) != value:
        raise ValueError(f"given {name} must be declared fixed as {value!r}")
    return t.g(name)


@family("mul_1digit", ["a", "b"], "the product a × b", {"a_digits": {"range": [3, 5]}, "b": {"range": [2, 9]}}, "product")
class Mul1Digit:
    def draw(r, a_digits=4, b=None):
        return {"a": ndig(r, a_digits), "b": b or r.randint(2, 9)}

    def solve(t):
        A = split(t, t.g("a"), "the larger factor")
        return compose(t, mul_by_digit(t, A, t.g("b")), "the product")


def mul_2by2(t, a, b):
    """Standard algorithm: one row per digit of b, then add the rows."""
    A = split(t, a, "the top factor")
    B = split(t, b, "the bottom factor")
    row1 = mul_by_digit(t, A, B[0], " by the ones digit")
    r1 = compose(t, row1, "the first row")
    row2 = mul_by_digit(t, A, B[1], " by the tens digit")
    r2 = compose(t, row2, "the second row, in tens")
    r2t = t.step("pv.times10", [r2], f"those are tens: {r2.value} tens is {r2.value * 10}")
    return compose(t, column_add(t, r1, r2t, "the first row", "the second row"), "the product")


@family("mul_2by2", ["a", "b"], "the product a × b", {"a": {"range": [10, 99]}, "b": {"range": [10, 99]}}, "product")
class Mul2by2:
    def draw(r):
        return {"a": r.randint(11, 99), "b": r.randint(11, 99)}

    def solve(t):
        return mul_2by2(t, t.g("a"), t.g("b"))


@family("mul_area_model", ["a", "b"], "the product a × b, from the four parts of an area model",
        {"a": {"range": [11, 99]}, "b": {"range": [11, 99]}}, "product")
class MulAreaModel:
    def draw(r):
        a, b = r.randint(11, 99), r.randint(11, 99)
        return {"a": a, "b": b} if a % 10 and b % 10 else None

    def solve(t):
        A, B = split(t, t.g("a"), "the first factor"), split(t, t.g("b"), "the second factor")
        parts = []
        for i, j, what in ((1, 1, "tens × tens"), (1, 0, "tens × ones"), (0, 1, "ones × tens"), (0, 0, "ones × ones")):
            p = t.step("mul.fact", [A[i], B[j]], f"{what}: {A.value[i]} × {B.value[j]}")
            for _ in range(i + j):
                p = t.step("pv.times10", [p], f"one factor counts tens, so {p.value} becomes {p.value * 10}")
            parts.append(p)
        total = parts[0]
        for p in parts[1:]:
            total = compose(t, column_add(t, total, p, "the parts so far", "the next part"), "the running total")
        return total


@family("mul_tens_by_ones", ["x", "y"], "one part of an area model: a multiple of ten times a one-digit number",
        {"x": {"values": [10, 20, 30, 40, 50, 60, 70, 80, 90]}, "y": {"range": [1, 9]}}, "partial_product")
class MulTensByOnes:
    def draw(r):
        return {"x": 10 * r.randint(1, 9), "y": r.randint(1, 9)}

    def solve(t):
        X = split(t, t.g("x"), "the tens part")
        p = t.step("mul.fact", [X[1], t.g("y")], f"{X.value[1]} tens × {t.givens['y']}")
        return t.step("pv.times10", [p], f"they are tens: {p.value} tens is {p.value * 10}")


@family("mul_test", ["a", "b", "c"], "whether a × b = c", {"a_digits": {"range": [3, 4]}, "b": {"range": [2, 9]}}, "product_test")
class MulTest:
    def draw(r, a_digits=4):
        a, b = ndig(r, a_digits), r.randint(2, 9)
        return {"a": a, "b": b, "c": a * b + r.choice([0, 0, 10, -10, 100, 1])}

    def solve(t):
        A = split(t, t.g("a"), "the larger factor")
        p = compose(t, mul_by_digit(t, A, t.g("b")), "the product")
        return t.step("test.equal", [p, t.g("c")], f"compare {p.value} with the stated {t.givens['c']}")


@family("div_1digit", ["a", "b"], "the quotient and remainder of a ÷ b", {"a_digits": {"range": [3, 5]}, "b": {"range": [2, 9]}}, "quotient_remainder")
class Div1Digit:
    def draw(r, a_digits=4, b=None, q=None, rem=None):
        if q is not None:
            b = r.randint(rem + 1 if rem + 1 > 2 else 2, 9)
            a = q * b + rem
            return {"a": a, "b": b} if len(str(a)) == a_digits else None
        return {"a": ndig(r, a_digits), "b": b or r.randint(2, 9)}

    def solve(t):
        q, rem = long_div(t, t.g("a"), t.g("b"))
        return ans(t, [q, rem], f"{t.givens['a']} ÷ {t.givens['b']} is {q.value} with {rem.value} left over")


@family("div_in_context", ["a", "b", "context"], "how many groups, when the leftover must or cannot make its own group",
        {"a": {"range": [20, 999]}, "b": {"range": [2, 9]}, "context": {"values": ["all_must_fit", "whole_groups_only"]}}, "remainder_in_context",
        fixed={"relation": "how_many_groups"})
class DivInContext:
    def draw(r, context=None):
        a, b = r.randint(20, 999), r.randint(2, 9)
        return {"a": a, "b": b, "context": context or r.choice(["all_must_fit", "whole_groups_only"])} if a % b else None

    def solve(t):
        t.step("op.how_many_groups", [_const_given(t, "relation", "how_many_groups")], "how many groups of the size fit: divide",
               (["+", "−", "×", "÷"], "the total and the size of one group are known"))
        q, rem = long_div(t, t.g("a"), t.g("b"))
        return interpret(t, q, rem)


def interpret(t, q, rem):
    ctx = t.g("context")
    if ctx.value == "all_must_fit":
        t.step("rem.decide_round_up", [ctx], f"the {rem.value} left over still need a place",
               (["one more for what is left", "drop what is left"], "whether every item must be placed"))
        return t.step("rem.one_more", [q], f"so one more: {q.value} + 1")
    t.step("rem.decide_drop", [ctx], f"the {rem.value} left over are not enough for another one",
           (["one more for what is left", "drop what is left"], "whether every item must be placed"))
    return t.step("copy", [q], f"so the answer is {q.value}")


# ============================================================ place value and rounding
@family("round", ["n", "unit"], "n rounded to the nearest unit", {"n_digits": {"range": [4, 6]}, "unit": {"values": [10, 100, 1000, 10000, 100000]}}, "rounded")
class Round:
    def draw(r, n_digits=5, unit=1000):
        return {"n": ndig(r, n_digits), "unit": unit} if unit < 10 ** (n_digits - 1) * 10 else None

    def solve(t):
        return round_to(t, t.g("n"), t.g("unit"))


@family("round_test", ["n", "unit", "target"], "whether n rounds to target at the nearest unit",
        {"n_digits": {"range": [4, 6]}, "unit": {"values": [100, 1000, 10000, 100000]}}, "round_test")
class RoundTest:
    def draw(r, n_digits=5, unit=1000):
        n = ndig(r, n_digits)
        tgt = (n + unit // 2) // unit * unit + r.choice([0, 0, unit, -unit])
        return {"n": n, "unit": unit, "target": tgt} if unit < 10 ** n_digits and tgt > 0 else None

    def solve(t):
        rr = round_to(t, t.g("n"), t.g("unit"))
        return t.step("test.equal", [rr, t.g("target")], f"compare {rr.value} with {t.givens['target']}")


@family("expanded", ["n"], "n written in expanded form", {"n_digits": {"range": [4, 6]}}, "expanded")
class Expanded:
    def draw(r, n_digits=6):
        return {"n": ndig(r, n_digits)}

    def solve(t):
        return ans(t, expanded(t, t.g("n")), "the expanded form is the sum of these values")


@family("compare_whole_test", ["a", "op", "b"], "whether the statement a op b is true", {"digits": {"range": [4, 6]}, "op": {"values": ["<", ">", "="]}}, "relation_test")
class CompareWholeTest:
    def draw(r, digits=6):
        a = ndig(r, digits)
        b = a + r.choice([1, -1]) * r.choice([1, 10, 1000, 9000, 30000 % (10 ** digits)])
        return {"a": a, "op": r.choice(["<", ">"]), "b": b} if len(str(b)) == digits else None

    def solve(t):
        rel = compare_big(t, t.g("a"), t.g("b"))
        return t.step("test.relation", [rel, t.g("op")], f"the statement says {t.givens['op']}; the numbers say {rel.value}")


@family("order_whole", ["a", "b", "c", "d"], "the four numbers from least to greatest", {"digits": {"values": [6]}}, "ascending")
class OrderWhole:
    def draw(r, digits=6):
        base = ndig(r, digits)
        xs = {base, base + r.randint(1, 9) * 1000, base + r.randint(1, 9) * 10, base - r.randint(1, 9) * 10000}
        return dict(zip("abcd", r.sample(sorted(xs), 4))) if len(xs) == 4 and all(len(str(x)) == digits for x in xs) else None

    def solve(t):
        xs = [t.g(k) for k in "abcd"]
        # insertion: compare each new number with those already placed, from the top
        placed = []
        for x in xs:
            i = len(placed)
            while i > 0:
                rel = compare_big(t, placed[i - 1], x)
                if rel.value == "<":
                    break
                i -= 1
            placed.insert(i, x)
        return ans(t, placed, "least to greatest")


@family("forms_compare", ["a", "b"], "a and b in expanded form, and the relation between them", {"digits": {"values": [4]}}, "forms_compare")
class FormsCompare:
    def draw(r, digits=4):
        a = ndig(r, digits)
        b = a + r.choice([1, -1]) * r.choice([10, 81, 100])
        return {"a": a, "b": b} if len(str(b)) == digits else None

    def solve(t):
        ea = expanded(t, t.g("a"), "the first number")
        eb = expanded(t, t.g("b"), "the second number")
        rel = compare_big(t, t.g("a"), t.g("b"))
        fa = ans(t, ea, "the first number in expanded form")
        fb = ans(t, eb, "the second number in expanded form")
        return ans(t, [fa, fb, rel], "both forms and the comparison")


@family("digit_ratio", ["a", "b", "digit"], "how many times the value of digit in b is the value of digit in a",
        {"digits": {"range": [4, 5]}, "digit": {"range": [1, 9]}}, "digit_ratio")
class DigitRatio:
    def draw(r, digits=4):
        d = r.randint(1, 9)
        i = r.randint(0, digits - 2)
        j = i + 1
        def num(pos):
            s = [str(r.randint(0, 9)) for _ in range(digits)]
            s = [c if c != str(d) else str((d + 1) % 10) for c in s]
            s[digits - 1 - pos] = str(d)
            if s[0] == "0":
                s[0] = str(d % 9 + 1) if d % 9 + 1 != d else "1"
            return int("".join(s))
        return {"a": num(i), "b": num(j), "digit": d}

    def solve(t):
        return digit_ratio(t)


def digit_ratio(t):
    A, B = split(t, t.g("a"), "the first number"), split(t, t.g("b"), "the second number")
    d = t.givens["digit"]
    i, j = A.value.index(d), B.value.index(d)
    va = A[i] if i == 0 else t.step({1: "pv.term_tens", 2: "pv.term_hundreds", 3: "pv.term_thousands", 4: "pv.term_ten_thousands"}[i], [A[i]], f"the {d} in the first number is in the {PLACE[i]}: worth {d * 10 ** i}")
    vb = B[j] if j == 0 else t.step({1: "pv.term_tens", 2: "pv.term_hundreds", 3: "pv.term_thousands", 4: "pv.term_ten_thousands"}[j], [B[j]], f"the {d} in the second number is in the {PLACE[j]}: worth {d * 10 ** j}")
    return t.step("pv.place_ratio", [vb, va], f"{vb.value} is {vb.value // va.value} times {va.value}: each place is ten times the one to its right")


@family("digit_ratio_test", ["a", "b", "digit", "ratio"], "whether the digit's value in b is ratio times its value in a",
        {"digits": {"range": [4, 5]}, "digit": {"range": [1, 9]}, "ratio": {"values": [10, 100]}}, "digit_ratio_test")
class DigitRatioTest:
    def draw(r, digits=5):
        g = DigitRatio.draw(r, digits)
        g["ratio"] = r.choice([10, 10, 100])
        return g

    def solve(t):
        k = digit_ratio(t)
        return t.step("test.equal", [k, t.g("ratio")], f"the statement says {t.givens['ratio']} times; it is {k.value} times")


@family("regroup_units", ["count", "from_unit", "to_unit"], "count from_units expressed in to_units",
        {"count": {"values": [1, 10, 100]}, "from_unit": {"values": [1, 10, 100, 1000]}, "to_unit": {"values": [10, 100, 1000]}}, "regroup_units")
class RegroupUnits:
    def draw(r):
        return r.choice([{"count": 10, "from_unit": 10, "to_unit": 100}, {"count": 1, "from_unit": 1000, "to_unit": 100},
                         {"count": 10, "from_unit": 100, "to_unit": 1000}])

    def solve(t):
        v = t.step("pv.units_value", [t.g("count"), t.g("from_unit")], f"{t.givens['count']} groups of {t.givens['from_unit']:,} is {t.givens['count'] * t.givens['from_unit']:,}")
        return t.step("pv.units_in", [v, t.g("to_unit")], f"how many {t.givens['to_unit']:,}s make {v.value:,}")


@family("from_units", ["c1", "u1", "c2", "u2"], "the number made of c1 u1s and c2 u2s, in standard form",
        {"c1": {"range": [1, 9]}, "u1": {"values": [1000, 10000]}, "c2": {"range": [10, 99]}, "u2": {"values": [10, 100]}}, "from_units")
class FromUnits:
    def draw(r):
        c2 = 10 * r.randint(1, 9)
        return {"c1": r.randint(1, 9), "u1": 1000, "c2": c2, "u2": 10}

    def solve(t):
        a = t.step("pv.units_value", [t.g("c1"), t.g("u1")], f"{t.givens['c1']} groups of {t.givens['u1']:,}")
        b = t.step("pv.units_value", [t.g("c2"), t.g("u2")], f"{t.givens['c2']} groups of {t.givens['u2']}")
        return t.step("pv.combine", [a, b], f"put them together: {a.value:,} + {b.value:,}")


# ============================================================ factors
def factor_pairs(t, n):
    """Factor pairs, trying 1, 2, 3, … until the number tried times itself passes n."""
    first = t.step("fac.one", [n], f"1 is a factor of every number: 1 × {n.value} = {n.value}")
    out_lo, out_hi = [first[0]], [first[1]] if n.value != 1 else []
    K = first[0]
    while True:
        K = t.step("cnt.next", [K], f"try the next number, {K.value + 1}")
        k = K.value
        opts = (["try it", "stop"], "the number tried, times itself, is not more than the number")
        if k * k > n.value:
            t.step("fac.decide_stop", [K, n], f"{k} × {k} is more than {n.value}: every pair has been found", opts)
            break
        t.step("fac.decide_try", [K, n], f"{k} × {k} is not more than {n.value}, so {k} could still start a new pair", opts)
        d = t.step("test.divides", [n, K], f"does {k} divide {n.value} with nothing left?")
        if d.value:
            q = t.step("div.w100", [n, K], f"{n.value} ÷ {k} = {n.value // k}: {k} and {n.value // k} are a factor pair")
            out_lo.append(K)
            if q.value != k:
                out_hi.insert(0, q)
    return out_lo + out_hi


@family("factors", ["n"], "all the factors of n", {"n": {"range": [2, 100]}}, "factors")
class Factors:
    def draw(r):
        return {"n": r.randint(12, 60)}

    def solve(t):
        return ans(t, factor_pairs(t, t.g("n")), "the factors, smallest to largest")


@family("factor_test", ["n", "k"], "whether k is a factor of n", {"n": {"range": [10, 99]}, "k": {"range": [2, 12]}}, "factor_test")
class FactorTest:
    def draw(r):
        return {"n": r.randint(10, 99), "k": r.randint(2, 9)}

    def solve(t):
        return t.step("test.divides", [t.g("n"), t.g("k")], f"does {t.givens['k']} divide {t.givens['n']} with nothing left?")


@family("multiple_factor_test", ["m", "of", "b", "factor"], "whether m is a multiple of `of` and is (or is not) a factor of b",
        {"m": {"range": [2, 12]}, "of": {"range": [2, 9]}, "b": {"range": [12, 100]}, "factor": {"values": [True, False]}}, "multiple_factor_test")
class MultipleFactorTest:
    def draw(r):
        return {"m": r.choice([4, 6, 8, 9, 10, 12]), "of": r.choice([2, 3, 4]), "b": r.choice([24, 36, 40, 48, 60]), "factor": r.choice([True, False])}

    def solve(t):
        a = t.step("test.divides", [t.g("m"), t.g("of")], f"is {t.givens['m']} a multiple of {t.givens['of']}? does {t.givens['of']} divide it?")
        b = t.step("test.divides", [t.g("b"), t.g("m")], f"is {t.givens['m']} a factor of {t.givens['b']}? does it divide {t.givens['b']}?")
        rule = "logic.and" if t.givens["factor"] else "logic.and_not"
        return t.step(rule, [a, b], "both conditions must hold")


@family("prime_test", ["n"], "whether n is prime", {"n": {"range": [2, 100]}}, "prime_test")
class PrimeTest:
    def draw(r):
        return {"n": r.randint(11, 60)}

    def solve(t):
        fs = factor_pairs(t, t.g("n"))
        lst = ans(t, fs, "all its factors")
        return t.step("fac.is_prime", [lst], "prime means exactly two factors: 1 and itself")


# ============================================================ fractions
@family("equiv_numerator", ["a_n", "a_d", "D"], "the fraction equal to a_n/a_d with denominator D",
        {"a_d": {"values": [2, 3, 4, 5, 6, 8, 10, 12]}, "D": {"values": [6, 8, 10, 12, 100]}}, "equiv_numerator")
class EquivNumerator:
    def draw(r):
        ad = r.choice([2, 3, 4, 5, 6])
        D = ad * r.randint(2, 4)
        return {"a_n": r.randint(1, ad - 1), "a_d": ad, "D": D}

    def solve(t):
        k = t.step("div.w100", [t.g("D"), t.g("a_d")], f"{t.givens['D']} ÷ {t.givens['a_d']}: each part splits into {t.givens['D'] // t.givens['a_d']}")
        n = t.step("mul.fact", [t.g("a_n"), k], f"so {t.givens['a_n']} parts become {t.givens['a_n']} × {k.value}") if k.value <= 9 else \
            t.step("pv.times10", [t.g("a_n")], f"each tenth is ten hundredths: {t.givens['a_n']} × 10")
        return ans(t, [n, t.g("D")], f"{n.value}/{t.givens['D']}")


@family("equiv_denominator", ["a_n", "a_d", "c_n"], "the denominator that makes c_n/? equal to a_n/a_d",
        {"a_d": {"range": [2, 9]}, "c_n": {"range": [2, 27]}}, "equiv_denominator")
class EquivDenominator:
    def draw(r):
        ad = r.randint(3, 6)
        an = r.randint(1, ad - 1)
        return {"a_n": an, "a_d": ad, "c_n": an * r.randint(2, 3)}

    def solve(t):
        k = t.step("div.w100", [t.g("c_n"), t.g("a_n")], f"{t.givens['c_n']} ÷ {t.givens['a_n']}: the top was multiplied by {t.givens['c_n'] // t.givens['a_n']}")
        d = t.step("mul.fact", [t.g("a_d"), k], f"multiply the bottom by the same: {t.givens['a_d']} × {k.value}")
        return ans(t, [t.g("c_n"), d], f"{t.givens['c_n']}/{d.value}")


def frac_relation(t):
    n1, n2, D = common_scale(t, t.g("a_n"), t.g("a_d"), t.g("c_n"), t.g("c_d"))
    return t.step("cmp.whole", [n1, n2], f"same size parts, so compare how many: {n1.value} and {n2.value}")


@family("equiv_test", ["a_n", "a_d", "c_n", "c_d"], "whether c_n/c_d equals a_n/a_d", {"a_d": {"range": [2, 12]}, "c_d": {"range": [2, 12]}}, "equiv_test")
class EquivTest:
    def draw(r):
        ad = r.randint(2, 6)
        an = r.randint(1, ad - 1)
        k = r.randint(2, 3)
        return {"a_n": an, "a_d": ad, "c_n": an * k + r.choice([0, 0, 1]), "c_d": ad * k}

    def solve(t):
        rel = frac_relation(t)
        return t.step("test.is_equal", [rel], "equal fractions have the same number of same-size parts")


@family("frac_compare", ["a_n", "a_d", "c_n", "c_d"], "the relation between a_n/a_d and c_n/c_d", {"a_d": {"range": [2, 12]}, "c_d": {"range": [2, 12]}}, "frac_relation")
class FracCompare:
    def draw(r):
        ad, cd = r.randint(2, 9), r.randint(2, 9)
        return {"a_n": r.randint(1, ad - 1), "a_d": ad, "c_n": r.randint(1, cd - 1), "c_d": cd} if ad != cd else None

    def solve(t):
        return frac_relation(t)


@family("frac_compare_test", ["a_n", "a_d", "op", "c_n", "c_d"], "whether a_n/a_d op c_n/c_d is true",
        {"a_d": {"range": [2, 12]}, "c_d": {"range": [2, 12]}, "op": {"values": ["<", ">", "="]}}, "frac_relation_test")
class FracCompareTest:
    def draw(r):
        g = FracCompare.draw(r)
        if g:
            g["op"] = r.choice(["<", ">"])
        return g

    def solve(t):
        rel = frac_relation(t)
        return t.step("test.relation", [rel, t.g("op")], f"the statement says {t.givens['op']}; the fractions say {rel.value}")


@family("frac_compare_half", ["a_n", "a_d", "c_n", "c_d"], "the relation between two fractions, found by comparing each with 1/2",
        {"a_d": {"range": [2, 12]}, "c_d": {"range": [2, 12]}}, "frac_relation")
class FracCompareHalf:
    def draw(r):
        ad, cd = r.randint(3, 9), r.randint(3, 9)
        an, cn = r.randint(1, ad - 1), r.randint(1, cd - 1)
        return {"a_n": an, "a_d": ad, "c_n": cn, "c_d": cd} if (2 * an - ad) * (2 * cn - cd) < 0 else None

    def solve(t):
        rels = []
        for n, d, what in (("a_n", "a_d", "the first"), ("c_n", "c_d", "the second")):
            dbl = t.step("mul.double", [t.g(n)], f"half of the whole is half of the {t.givens[d]} parts; double the {t.givens[n]} to compare: {t.givens[n]} × 2")
            more = 2 * t.givens[n] > t.givens[d]
            rels.append(t.step("frac.decide_vs_half_more" if more else "frac.decide_vs_half_less", [dbl, t.g(d)],
                               f"{what} fraction is {'more' if more else 'less'} than one half ({dbl.value} {'>' if more else '<'} {t.givens[d]})",
                               ([">", "<", "="], "whether twice the numerator is more or less than the denominator")))
        return t.step("frac.via_benchmark", rels, "one is above one half and the other below, so that settles it")


@family("between_test", ["lo_w", "lo_n", "m_w", "m_n", "hi_w", "hi_n", "d"], "whether the middle mixed number is between the other two",
        {"d": {"range": [2, 12]}}, "between_test")
class BetweenTest:
    def draw(r):
        d = r.randint(3, 8)
        xs = sorted(r.sample(range(d, 6 * d), 3))
        if r.random() < 0.3:
            xs = [xs[1], xs[0], xs[2]]
        to = lambda x: divmod(x, d)
        (lw, ln), (mw, mn), (hw, hn) = to(xs[0]), to(xs[1]), to(xs[2])
        return {"lo_w": lw, "lo_n": ln, "m_w": mw, "m_n": mn, "hi_w": hw, "hi_n": hn, "d": d}

    def solve(t):
        d = t.g("d")
        lo = to_improper(t, t.g("lo_w"), t.g("lo_n"), d)
        m = to_improper(t, t.g("m_w"), t.g("m_n"), d)
        hi = to_improper(t, t.g("hi_w"), t.g("hi_n"), d)
        r1 = t.step("cmp.whole", [lo, m], f"compare {lo.value} and {m.value} parts")
        r2 = t.step("cmp.whole", [m, hi], f"compare {m.value} and {hi.value} parts")
        a = t.step("test.is_less", [r1], "is the lower one smaller?")
        b = t.step("test.is_less", [r2], "is the upper one larger?")
        return t.step("logic.and", [a, b], "between means both")


def add_like(t, nums, d):
    s = nums[0]
    for x in nums[1:]:
        s = t.step("add.w100", [s, x], f"same-size parts: add the counts, {s.value} + {x.value}")
    return s


@family("frac_add_like", ["nums", "d"], "the sum of fractions with the same denominator d", {"terms": {"range": [2, 4]}, "d": {"range": [2, 12]}}, "like_sum")
class FracAddLike:
    def draw(r, terms=2):
        d = r.randint(3, 12)
        return {"nums": [r.randint(1, d) for _ in range(terms)], "d": d}

    def solve(t):
        nums = [t.g("nums")[i] for i in range(len(t.givens["nums"]))]
        s = add_like(t, nums, t.g("d"))
        return ans(t, [s, t.g("d")], f"{s.value}/{t.givens['d']}")


@family("frac_sub_like", ["a_n", "c_n", "d"], "a_n/d − c_n/d", {"d": {"range": [2, 12]}}, "like_difference")
class FracSubLike:
    def draw(r):
        d = r.randint(3, 12)
        a = r.randint(2, d)
        return {"a_n": a, "c_n": r.randint(1, a - 1), "d": d}

    def solve(t):
        s = t.step("sub.w100", [t.g("a_n"), t.g("c_n")], f"same-size parts: take {t.givens['c_n']} away from {t.givens['a_n']}")
        return ans(t, [s, t.g("d")], f"{s.value}/{t.givens['d']}")


@family("frac_from_whole", ["nums", "d"], "what is left of one whole after taking away nums/d", {"terms": {"range": [1, 2]}, "d": {"range": [2, 12]}}, "from_whole")
class FracFromWhole:
    def draw(r, terms=1):
        d = r.randint(4, 12)
        nums = [r.randint(1, d // (terms + 1)) for _ in range(terms)]
        return {"nums": nums, "d": d}

    def solve(t):
        one = t.step("frac.whole_as", [t.g("d")], f"one whole is {t.givens['d']}/{t.givens['d']}")
        left = one[0]
        for i in range(len(t.givens["nums"])):
            left = t.step("sub.w100", [left, t.g("nums")[i]], f"take away {t.givens['nums'][i]} parts")
        return ans(t, [left, t.g("d")], f"{left.value}/{t.givens['d']} is left")


@family("frac_sum_test", ["nums", "d", "t_n"], "whether the sum of nums/d equals t_n/d", {"terms": {"range": [2, 6]}, "d": {"range": [2, 12]}}, "sum_test")
class FracSumTest:
    def draw(r, terms=3):
        d = r.randint(3, 10)
        nums = [r.randint(1, d) for _ in range(terms)]
        return {"nums": nums, "d": d, "t_n": sum(nums) + r.choice([0, 0, 1])}

    def solve(t):
        s = add_like(t, [t.g("nums")[i] for i in range(len(t.givens["nums"]))], t.g("d"))
        return t.step("test.equal", [s, t.g("t_n")], f"{s.value} parts compared with {t.givens['t_n']} parts")


@family("mixed_add", ["w1", "n1", "w2", "n2", "d"], "w1 n1/d + w2 n2/d as a mixed number", {"d": {"range": [2, 12]}, "w": {"range": [1, 9]}}, "mixed_sum")
class MixedAdd:
    def draw(r):
        d = r.randint(3, 10)
        return {"w1": r.randint(1, 9), "n1": r.randint(1, d - 1), "w2": r.randint(1, 9), "n2": r.randint(1, d - 1), "d": d}

    def solve(t):
        w = t.step("add.w100", [t.g("w1"), t.g("w2")], "add the wholes")
        n = t.step("add.w100", [t.g("n1"), t.g("n2")], "add the parts")
        if n.value >= t.givens["d"]:
            t.step("mix.decide_make_whole", [n, t.g("d")], f"{n.value} parts are at least {t.givens['d']}, enough for another whole",
                   (["make a whole", "keep the fraction"], "the parts make at least one whole"))
            return t.step("mix.carry_whole", [w, n, t.g("d")], f"{t.givens['d']} of the parts make one more whole")
        t.step("mix.decide_keep", [n, t.g("d")], f"{n.value} parts are less than a whole",
               (["make a whole", "keep the fraction"], "the parts make at least one whole"))
        return ans(t, [w, n, t.g("d")], f"{w.value} {n.value}/{t.givens['d']}")


def mixed_sub(t, w1, n1, w2, n2, d):
    if n1.value < n2.value:
        t.step("mix.decide_trade", [n1, n2], f"{n1.value} parts are fewer than {n2.value}, so trade a whole for parts",
               (["trade a whole", "subtract as is"], "the first fraction part is smaller than the second"))
        x = t.step("mix.trade_whole", [w1, n1, d], f"one whole is {d.value} parts: {w1.value} {n1.value}/{d.value} = {w1.value - 1} {n1.value + d.value}/{d.value}")
        w1, n1 = x[0], x[1]
    else:
        t.step("mix.decide_no_trade", [n1, n2], f"{n1.value} parts are enough to take {n2.value} away",
               (["trade a whole", "subtract as is"], "the first fraction part is smaller than the second"))
    w = t.step("sub.w100", [w1, w2], "subtract the wholes")
    n = t.step("sub.w100", [n1, n2], "subtract the parts")
    return w, n


@family("mixed_sub", ["w1", "n1", "w2", "n2", "d"], "w1 n1/d − w2 n2/d as a mixed number", {"d": {"range": [2, 12]}, "w": {"range": [1, 9]}}, "mixed_difference")
class MixedSub:
    def draw(r):
        d = r.randint(3, 10)
        a, b = r.randint(d + 1, 9 * d), r.randint(d + 1, 9 * d)
        a, b = max(a, b), min(a, b)
        return {"w1": a // d, "n1": a % d, "w2": b // d, "n2": b % d, "d": d} if a // d > b // d else None

    def solve(t):
        w, n = mixed_sub(t, t.g("w1"), t.g("n1"), t.g("w2"), t.g("n2"), t.g("d"))
        return ans(t, [w, n, t.g("d")], f"{w.value} {n.value}/{t.givens['d']}")


@family("mixed_missing", ["w1", "n1", "w2", "n2", "d"], "the number to add to w1 n1/d to make w2 n2/d", {"d": {"range": [2, 12]}}, "mixed_missing",
        fixed={"relation": "take_away"})
class MixedMissing:
    def draw(r):
        g = MixedSub.draw(r)
        return g and {"w1": g["w2"], "n1": g["n2"], "w2": g["w1"], "n2": g["n1"], "d": g["d"]}

    def solve(t):
        t.step("op.take_away", [_const_given(t, "relation", "take_away")], "the total minus the part you have is the part missing",
               (["+", "−", "×", "÷"], "a whole and one of its parts are known"))
        w, n = mixed_sub(t, t.g("w2"), t.g("n2"), t.g("w1"), t.g("n1"), t.g("d"))
        return ans(t, [w, n, t.g("d")], f"{w.value} {n.value}/{t.givens['d']}")


@family("mixed_from_model", ["shaded", "parts"], "the mixed number shown by equal shapes, each cut into `parts` equal parts",
        {"shapes": {"range": [2, 4]}, "parts": {"range": [2, 12]}}, "mixed_from_model")
class MixedFromModel:
    def draw(r, shapes=3):
        p = r.randint(3, 12)
        return {"shaded": [p] * (shapes - 1) + [r.randint(1, p - 1)], "parts": p}

    def solve(t):
        sh = t.g("shaded")
        wholes = []
        for i in range(len(t.givens["shaded"])):
            full = t.step("test.equal", [sh[i], t.g("parts")], f"shape {i + 1}: {t.givens['shaded'][i]} of {t.givens['parts']} parts shaded{', a whole' if t.givens['shaded'][i] == t.givens['parts'] else ''}")
            wholes.append(full)
        cnt = t.step("cnt.true", wholes, "count the whole shapes")
        k = cnt.value
        last = sh[len(t.givens["shaded"]) - 1]
        return ans(t, [cnt, last, t.g("parts")], f"{k} wholes and {t.givens['shaded'][-1]}/{t.givens['parts']}")


def whole_times(t, k, a_n):
    if k.value <= 9 and a_n.value <= 9:
        return t.step("mul.fact", [k, a_n], f"{k.value} groups of {a_n.value} parts: {k.value} × {a_n.value}")
    raise ValueError("whole × fraction outside facts")


@family("whole_times", ["k", "a_n", "a_d"], "k × a_n/a_d as a fraction", {"k": {"range": [2, 9]}, "a_d": {"range": [2, 12]}}, "whole_times")
class WholeTimes:
    def draw(r):
        d = r.randint(2, 12)
        return {"k": r.randint(2, 9), "a_n": r.randint(1, min(9, d - 1)), "a_d": d}

    def solve(t):
        n = whole_times(t, t.g("k"), t.g("a_n"))
        return ans(t, [n, t.g("a_d")], f"{n.value}/{t.givens['a_d']}: the size of the parts stays the same")


@family("whole_times_mixed", ["k", "a_n", "a_d"], "k × a_n/a_d as a mixed number", {"k": {"range": [2, 9]}, "a_d": {"range": [2, 9]}}, "whole_times_mixed")
class WholeTimesMixed:
    def draw(r):
        d = r.randint(3, 9)
        g = {"k": r.randint(2, 9), "a_n": r.randint(1, d - 1), "a_d": d}
        return g if g["k"] * g["a_n"] > d else None

    def solve(t):
        n = whole_times(t, t.g("k"), t.g("a_n"))
        w, rem = to_mixed(t, n, t.g("a_d"))
        return ans(t, [w, rem, t.g("a_d")], f"{w.value} {rem.value}/{t.givens['a_d']}")


@family("whole_times_test", ["k", "a_n", "a_d", "m", "c_n", "c_d"], "whether k × a_n/a_d equals m × c_n/c_d",
        {"k": {"range": [2, 9]}, "a_d": {"range": [2, 12]}, "m": {"range": [1, 81]}}, "whole_times_test")
class WholeTimesTest:
    def draw(r):
        d = r.randint(3, 12)
        k, a = r.randint(2, 9), r.randint(1, min(9, d - 1))
        if r.random() < 0.5:
            return {"k": k, "a_n": a, "a_d": d, "m": k * a + r.choice([0, 0, k - a]), "c_n": 1, "c_d": d}
        return {"k": k, "a_n": a, "a_d": d, "m": 1, "c_n": k * a + r.choice([0, 0, 1]), "c_d": d} if k * a > 1 else None

    def solve(t):
        # k × 1/d is k of the 1/d parts: the count is on display
        left = t.g("k") if t.givens["a_n"] == 1 else whole_times(t, t.g("k"), t.g("a_n"))
        # m × 1/d is m of the 1/d parts; 1 × c/d is c of them: the count is on display
        right = t.g("m") if t.givens["c_n"] == 1 else t.g("c_n")
        same = t.step("test.equal", [t.g("a_d"), t.g("c_d")], "are the parts the same size?")
        cnt = t.step("test.equal", [left, right], f"{left.value} parts and {right.value} parts")
        return t.step("logic.and", [same, cnt], "same size and same count")


@family("model_product", ["shaded", "parts"], "the product shown by equal shapes with the same fraction shaded", {"shapes": {"range": [2, 5]}, "parts": {"range": [2, 12]}}, "model_product")
class ModelProduct:
    def draw(r):
        p, s = r.randint(3, 8), r.randint(2, 4)
        k = r.randint(1, p - 1)
        return {"shaded": [k] * s, "parts": p}

    def solve(t):
        cnt = t.step("cnt.items", [t.g("shaded")], "count the shapes")
        t.step("test.equal", [t.g("shaded")[0], t.g("shaded")[1]], "each shape has the same part shaded")
        return ans(t, [cnt, t.g("shaded")[0], t.g("parts")], f"{len(t.givens['shaded'])} × {t.givens['shaded'][0]}/{t.givens['parts']}")


@family("sum_times", ["nums", "d", "days"], "days × (the sum of nums/d), as a mixed number", {"terms": {"range": [2, 3]}, "d": {"range": [2, 12]}, "days": {"range": [2, 7]}}, "sum_times",
        fixed={"relation": "equal_groups_total"})
class SumTimes:
    def draw(r):
        d = r.randint(4, 8)
        return {"nums": [r.randint(1, d - 1) for _ in range(3)], "d": d, "days": r.randint(2, 6)}

    def solve(t):
        s = add_like(t, [t.g("nums")[i] for i in range(len(t.givens["nums"]))], t.g("d"))
        t.step("op.equal_groups_total", [_const_given(t, "relation", "equal_groups_total")], "the same distance every day: multiply",
               (["+", "−", "×", "÷"], "equal amounts repeated; the total is unknown"))
        if s.value <= 9:
            n = t.step("mul.fact", [t.g("days"), s], f"{t.givens['days']} × {s.value} parts")
        else:
            S = split(t, s, "the parts in one day")
            n = compose(t, mul_by_digit(t, S, t.g("days")), "the parts in all")
        if n.value < 10 * t.givens["d"]:
            w, rem = to_mixed(t, n, t.g("d"))
        else:
            q, rem = long_div(t, n, t.g("d"))
            w = q
        return ans(t, [w, rem, t.g("d")], f"{w.value} {rem.value}/{t.givens['d']}")


# ============================================================ tenths and hundredths, decimals
@family("th_sum", ["a", "b"], "a/10 + b/100 as a number of hundredths", {"a": {"range": [1, 9]}, "b": {"range": [1, 99]}}, "th_sum")
class THSum:
    def draw(r):
        return {"a": r.randint(1, 9), "b": r.randint(1, 9)}

    def solve(t):
        h = t.step("pv.times10", [t.g("a")], f"each tenth is ten hundredths: {t.givens['a']} tenths = {t.givens['a'] * 10} hundredths")
        s = t.step("add.w100", [h, t.g("b")], f"add the hundredths: {h.value} + {t.givens['b']}")
        return s


@family("th_missing", ["b", "t"], "the tenths that make ?/10 + b/100 = t/100", {"b": {"range": [1, 9]}, "t": {"range": [11, 99]}}, "th_missing_tenths")
class THMissing:
    def draw(r, tenths=None):
        a, b = tenths or r.randint(1, 9), r.randint(1, 9)
        return {"b": b, "t": 10 * a + b}

    def solve(t):
        h = t.step("sub.w100", [t.g("t"), t.g("b")], f"take the {t.givens['b']} hundredths away: {t.givens['t']} − {t.givens['b']}")
        return t.step("pv.div10", [h], f"{h.value} hundredths is {h.value // 10} tenths")


@family("decimal_write", ["n", "d"], "n/d written as a decimal", {"d": {"values": [10, 100]}, "n": {"range": [1, 99]}}, "decimal")
class DecimalWrite:
    def draw(r, d=100):
        return {"n": r.randint(1, d - 1), "d": d}

    def solve(t):
        return t.step("dec.write", [t.g("n"), t.g("d")], f"{t.givens['n']} {'hundredths' if t.givens['d'] == 100 else 'tenths'} in decimal places")


@family("decimal_test", ["x", "n", "d"], "whether the decimal x equals n/d", {"d": {"values": [10, 100]}}, "decimal_test")
class DecimalTest:
    def draw(r):
        d = r.choice([10, 100])
        n = r.randint(1, d - 1)
        x = (f"0.{n:02d}" if d == 100 else f"0.{n}")
        return {"x": x if r.random() < 0.6 else (f"0.{n}" if d == 100 and n < 10 else x[:-1] + str((int(x[-1]) + 1) % 10)), "n": n, "d": d}

    def solve(t):
        h = t.step("dec.hundredths", [t.g("x")], f"{t.givens['x']} is how many hundredths?")
        if t.givens["d"] == 10:
            hn = t.step("pv.times10", [t.g("n")], f"{t.givens['n']} tenths = {t.givens['n'] * 10} hundredths")
        else:
            hn = t.g("n")
        return t.step("test.equal", [h, hn], f"{h.value} hundredths and {hn.value} hundredths")


def dec_rel(t):
    x = t.step("dec.hundredths", [t.g("x")], f"{t.givens['x']} is how many hundredths?")
    y = t.step("dec.hundredths", [t.g("y")], f"{t.givens['y']} is how many hundredths?")
    return t.step("cmp.whole", [x, y], f"compare {x.value} and {y.value} hundredths")


@family("dec_compare", ["x", "y"], "the relation between the decimals x and y", {"places": {"values": [1, 2]}}, "dec_relation")
class DecCompare:
    def draw(r):
        a, b = r.randint(1, 99), r.randint(1, 99)
        fmt = lambda v: f"0.{v // 10}" if v % 10 == 0 else f"0.{v:02d}"
        return {"x": fmt(a), "y": fmt(b)} if a != b else None

    def solve(t):
        return dec_rel(t)


@family("dec_compare_test", ["x", "op", "y"], "whether the statement x op y is true", {"op": {"values": ["<", ">", "="]}}, "dec_relation_test")
class DecCompareTest:
    def draw(r):
        g = DecCompare.draw(r)
        if g:
            g["op"] = r.choice(["<", ">", "="])
        return g

    def solve(t):
        rel = dec_rel(t)
        return t.step("test.relation", [rel, t.g("op")], f"the statement says {t.givens['op']}; the decimals say {rel.value}")


@family("dec_plot", ["x", "start", "step"], "the tick of a number line (from start, one tick per `step` hundredths) where x lies",
        {"step": {"values": [1, 10]}}, "tick")
class DecPlot:
    def draw(r):
        if r.random() < 0.5:
            v = r.randint(1, 9)
            return {"x": f"0.{v}", "start": "0", "step": 10}
        lo = r.randint(1, 8)
        v = r.randint(1, 9)
        return {"x": f"0.{lo}{v}", "start": f"0.{lo}", "step": 1}

    def solve(t):
        h = t.step("dec.hundredths", [t.g("x")], f"{t.givens['x']} is {''}how many hundredths?")
        s = t.step("dec.hundredths", [t.g("start")], f"the line starts at {t.givens['start']}")
        off = t.step("sub.w100", [h, s], f"{h.value} − {s.value} hundredths past the start")
        return t.step("div.w100", [off, t.g("step")], f"each tick is {t.givens['step']} hundredth{'s' if t.givens['step'] > 1 else ''}: tick {off.value // t.givens['step']}")


# ============================================================ measurement
@family("convert", ["q", "from", "to"], "q in the unit `from`, expressed in the smaller unit `to`",
        {"q": {"range": [2, 9]}, "from": {"values": ["L", "kg", "km", "m", "h"]}}, "converted")
class Convert:
    def draw(r):
        f, to = r.choice([("L", "mL"), ("kg", "g"), ("km", "m"), ("m", "cm"), ("h", "min")])
        return {"q": r.randint(2, 9), "from": f, "to": to}

    def solve(t):
        k = t.step("unit.factor", [t.g("from"), t.g("to")], f"how many {t.givens['to']} in one {t.givens['from']}?")
        if k.value in (10, 100, 1000):
            return t.step("pv.times_pow10", [t.g("q"), k], f"{t.givens['q']} × {k.value:,}")
        K = split(t, k, "the number in one unit")
        return compose(t, mul_by_digit(t, K, t.g("q")), "the amount in the smaller unit")


@family("order_units", ["units"], "metric length units from smallest to largest", {"units": {"values": [["km", "m", "cm", "mm"]]}}, "units_ascending")
class OrderUnits:
    def draw(r):
        u = ["km", "m", "cm", "mm"]
        r.shuffle(u)
        return {"units": u}

    def solve(t):
        U = t.g("units")
        placed = []
        for i in range(len(t.givens["units"])):
            x = U[i]
            j = len(placed)
            while j > 0:
                rel = t.step("unit.compare", [placed[j - 1], x], f"is a {placed[j - 1].value} shorter than a {x.value}?")
                if rel.value == "<":
                    break
                j -= 1
            placed.insert(j, x)
        return ans(t, placed, "smallest to largest")


def rect_area(t, l, w):
    t.step("op.area", [_const_given(t, "quantity", "area")], "the area of a rectangle is rows of unit squares: length × width",
           (["+", "−", "×", "÷"], "the area of a rectangle is asked for"))
    if l.value <= 9 and w.value <= 9:
        return t.step("mul.fact", [l, w], f"{l.value} × {w.value}")
    return mul_general(t, l, w)


def mul_general(t, a, b):
    if b.value <= 9:
        return compose(t, mul_by_digit(t, split(t, a, "the first number"), b), "the product")
    if a.value <= 9:
        return compose(t, mul_by_digit(t, split(t, b, "the second number"), a), "the product")
    return mul_2by2(t, a, b)


def rect_perim(t, l, w):
    t.step("op.perimeter", [_const_given(t, "quantity_p", "perimeter")], "the perimeter is the distance around: add all four sides",
           (["+", "−", "×", "÷"], "the perimeter is asked for"))
    s = l
    for x in (w, l, w):
        s = add_any(t, s, x)
    return s


def add_any(t, a, b):
    if a.value + b.value <= 100:
        return t.step("add.w100", [a, b], f"{a.value} + {b.value}")
    return compose(t, column_add(t, a, b), "the sum")


def sub_any(t, a, b):
    if a.value <= 100:
        return t.step("sub.w100", [a, b], f"{a.value} − {b.value}")
    return compose(t, column_sub(t, a, b), "the difference")


@family("rect_area", ["l", "w"], "the area of an l by w rectangle, in square units", {"l": {"range": [2, 30]}, "w": {"range": [2, 9]}}, "area",
        fixed={"quantity": "area"})
class RectArea:
    def draw(r):
        return {"l": r.randint(2, 12), "w": r.randint(2, 9)}

    def solve(t):
        return rect_area(t, t.g("l"), t.g("w"))


@family("rect_perimeter", ["l", "w"], "the perimeter of an l by w rectangle", {"l": {"range": [2, 50]}, "w": {"range": [2, 50]}}, "perimeter",
        fixed={"quantity_p": "perimeter"})
class RectPerimeter:
    def draw(r):
        return {"l": r.randint(3, 25), "w": r.randint(2, 20)}

    def solve(t):
        return rect_perim(t, t.g("l"), t.g("w"))


@family("side_from_area", ["A", "l"], "the width of a rectangle with area A and length l", {"A": {"range": [4, 100]}, "l": {"range": [2, 10]}}, "side_from_area",
        fixed={"relation": "how_many_groups"})
class SideFromArea:
    def draw(r):
        l, w = r.randint(2, 10), r.randint(2, 10)
        return {"A": l * w, "l": l}

    def solve(t):
        t.step("op.how_many_groups", [_const_given(t, "relation", "how_many_groups")], "area is length × width, so the width is area ÷ length",
               (["+", "−", "×", "÷"], "the area and one side are known"))
        return t.step("div.w100", [t.g("A"), t.g("l")], f"{t.givens['A']} ÷ {t.givens['l']}")


@family("square_side", ["P"], "the side of a square with perimeter P", {"P": {"range": [8, 400]}}, "square_side",
        fixed={"relation": "share_equally", "shape": "square"})
class SquareSide:
    def draw(r):
        return {"P": 4 * r.randint(3, 60)}

    def solve(t):
        t.step("op.share_equally", [_const_given(t, "relation", "share_equally")], "four equal sides share the perimeter: divide by 4",
               (["+", "−", "×", "÷"], "a total split into equal parts"))
        four = t.step("geo.side_count", [_const_given(t, "shape", "square")], "a square has 4 equal sides")
        if t.givens["P"] <= 100:
            return t.step("div.w100", [t.g("P"), four], f"{t.givens['P']} ÷ 4")
        q, rem = long_div(t, t.g("P"), four)
        return q


@family("area_perimeter", ["l", "w"], "the area and the perimeter of an l by w rectangle", {"l": {"range": [2, 12]}, "w": {"range": [2, 9]}}, "area_perimeter",
        fixed={"quantity": "area", "quantity_p": "perimeter"})
class AreaPerimeter:
    def draw(r):
        return {"l": r.randint(3, 12), "w": r.randint(2, 9)}

    def solve(t):
        a = rect_area(t, t.g("l"), t.g("w"))
        p = rect_perim(t, t.g("l"), t.g("w"))
        return ans(t, [a, p], "area and perimeter")


@family("larger_perimeter", ["A1", "s1", "A2", "s2"], "the perimeters of two rectangles given their areas and one side each, and which is larger",
        {"A": {"range": [4, 81]}, "s": {"range": [2, 9]}}, "larger_perimeter",
        fixed={"relation_A1": "how_many_groups", "relation_A2": "how_many_groups", "quantity_p": "perimeter"})
class LargerPerimeter:
    def draw(r):
        a, b, c, d = (r.randint(2, 9) for _ in range(4))
        return {"A1": a * b, "s1": a, "A2": c * d, "s2": c}

    def solve(t):
        out = []
        for A, s in (("A1", "s1"), ("A2", "s2")):
            t.step("op.how_many_groups", [_const_given(t, "relation_" + A, "how_many_groups")], "the other side is area ÷ the known side",
                   (["+", "−", "×", "÷"], "the area and one side are known"))
            o = t.step("div.w100", [t.g(A), t.g(s)], f"{t.givens[A]} ÷ {t.givens[s]}")
            out.append(rect_perim(t, t.g(s), o))
        rel = t.step("cmp.whole", out, f"compare {out[0].value} and {out[1].value}")
        return ans(t, [out[0], out[1], rel], "both perimeters and which is larger")


@family("angle_missing", ["whole", "known"], "the unknown part of an angle made of known parts", {"whole": {"range": [90, 360]}, "parts": {"range": [1, 2]}}, "angle_missing",
        fixed={"relation": "take_away"})
class AngleMissing:
    def draw(r, parts=1):
        whole = r.choice([90, 180, 360, 135, 120])
        known = [r.randint(10, whole // (parts + 1)) for _ in range(parts)]
        return {"whole": whole, "known": known}

    def solve(t):
        t.step("op.take_away", [_const_given(t, "relation", "take_away")], "the parts add up to the whole angle, so take the known parts away",
               (["+", "−", "×", "÷"], "a whole and some of its parts are known"))
        left = t.g("whole")
        K = t.g("known")
        for i in range(len(t.givens["known"])):
            left = sub_any(t, left, K[i])
        return left


@family("angle_sum", ["parts"], "the measure of an angle made of the given parts", {"parts": {"range": [2, 3]}}, "angle_sum",
        fixed={"relation": "join"})
class AngleSum:
    def draw(r, total=None, parts=2):
        if total is None:
            return {"parts": [r.randint(15, 95) for _ in range(parts)]}
        cuts = sorted(r.sample(range(10, total - 9), parts - 1))
        xs = [b - a for a, b in zip([0] + cuts, cuts + [total])]
        return {"parts": xs} if min(xs) >= 10 else None

    def solve(t):
        t.step("op.join", [_const_given(t, "relation", "join")], "the parts together make the whole angle: add",
               (["+", "−", "×", "÷"], "parts are known, the whole is not"))
        P = t.g("parts")
        s = P[0]
        for i in range(1, len(t.givens["parts"])):
            s = add_any(t, s, P[i])
        return s


@family("angle_measure", ["base", "ray"], "the measure of an angle on a protractor (one ray on 0 of a scale, the other where it crosses)",
        {"base": {"values": [0, 180]}, "ray": {"range": [0, 180]}}, "angle_measure")
class AngleMeasure:
    def draw(r):
        return {"base": r.choice([0, 180]), "ray": 5 * r.randint(2, 34)}

    def solve(t):
        b = t.g("base")
        if t.givens["base"] == 0:
            sc = t.step("ang.decide_inner", [b], "the ray along the base line passes through 0 on the inner scale",
                        (["inner scale", "outer scale"], "which scale reads 0 where the first ray lies"))
        else:
            sc = t.step("ang.decide_outer", [b], "the ray along the base line passes through 0 on the outer scale",
                        (["inner scale", "outer scale"], "which scale reads 0 where the first ray lies"))
        return t.step("ang.read_scale", [t.g("ray"), sc], "read that scale where the other ray crosses it")


@family("circle_fraction", ["deg"], "the fraction of a full turn that an angle of deg degrees turns through", {"deg": {"range": [1, 359]}}, "circle_fraction")
class CircleFraction:
    def draw(r):
        return {"deg": r.randint(1, 359)}

    def solve(t):
        return t.step("ang.circle_fraction", [t.g("deg")], "a full turn is 360 one-degree turns")


@family("turn_degrees", ["n", "d"], "the degrees in n/d of a full turn", {"d": {"values": [2, 3, 4, 6, 8, 12]}}, "turn_degrees")
class TurnDegrees:
    def draw(r):
        d = r.choice([2, 3, 4, 6, 8, 12])
        return {"n": r.randint(1, d - 1), "d": d}

    def solve(t):
        return t.step("ang.turn_degrees", [t.g("n"), t.g("d")], f"a full turn is 360 degrees; {t.givens['n']}/{t.givens['d']} of it")


@family("count_degrees", ["n"], "the measure of an angle that turns through n one-degree angles", {"n": {"range": [1, 360]}}, "count_degrees")
class CountDegrees:
    def draw(r):
        return {"n": r.randint(10, 180)}

    def solve(t):
        return t.step("ang.count_degrees", [t.g("n")], "each one-degree angle adds one degree")


@family("straight_test", ["dir1", "dir2"], "whether the angle between two rays (directions in degrees) is a straight angle", {"dir": {"range": [0, 359]}}, "straight_test")
class StraightTest:
    def draw(r):
        a = 10 * r.randint(0, 17)
        return {"dir1": a, "dir2": a + r.choice([180, 180, 90, 135, 170])}

    def solve(t):
        return t.step("ang.is_straight", [t.g("dir1"), t.g("dir2")], "a straight angle's rays point in opposite directions: 180 degrees")


@family("name_figure", ["rays", "common_endpoint"], "the name of a figure made of rays", {"rays": {"values": [2]}}, "figure_name")
class NameFigure:
    def draw(r):
        return {"rays": 2, "common_endpoint": True}

    def solve(t):
        return t.step("geo.name_angle", [t.g("rays"), t.g("common_endpoint")], "two rays from one shared endpoint make an angle")


# ============================================================ several steps
@family("mul_then_div", ["a", "b", "c"], "(a × b) ÷ c: groups of equal size, then shared equally",
        {"a": {"range": [2, 12]}, "b": {"range": [2, 99]}, "c": {"range": [2, 9]}}, "chain_mul_div",
        fixed={"relation1": "equal_groups_total", "relation2": "share_equally"})
class MulThenDiv:
    def draw(r):
        a, b, c = r.randint(2, 9), r.randint(6, 24), r.randint(2, 9)
        return {"a": a, "b": b, "c": c} if (a * b) % c == 0 else None

    def solve(t):
        t.step("op.equal_groups_total", [_const_given(t, "relation1", "equal_groups_total")], "equal groups, total unknown: multiply",
               (["+", "−", "×", "÷"], "equal groups; the total is unknown"))
        p = mul_general(t, t.g("a"), t.g("b"))
        t.step("op.share_equally", [_const_given(t, "relation2", "share_equally")], "shared equally: divide",
               (["+", "−", "×", "÷"], "a total split into equal parts"))
        if p.value <= 100:
            return t.step("div.w100", [p, t.g("c")], f"{p.value} ÷ {t.givens['c']}")
        q, rem = long_div(t, p, t.g("c"))
        return q


@family("mul_then_add", ["n", "p1", "p2"], "the total cost: n items at p1 each and n at p2 each",
        {"n": {"range": [2, 99]}, "p1": {"range": [1, 9]}, "p2": {"range": [1, 9]}}, "chain_mul_add",
        fixed={"relation_p1": "equal_groups_total", "relation_p2": "equal_groups_total", "relation_total": "join"})
class MulThenAdd:
    def draw(r):
        return {"n": r.randint(12, 90), "p1": r.randint(2, 9), "p2": r.randint(2, 9)}

    def solve(t):
        out = []
        for p in ("p1", "p2"):
            t.step("op.equal_groups_total", [_const_given(t, "relation_" + p, "equal_groups_total")], "the same price for each: multiply",
                   (["+", "−", "×", "÷"], "equal groups; the total is unknown"))
            out.append(mul_general(t, t.g("n"), t.g(p)))
        t.step("op.join", [_const_given(t, "relation_total", "join")], "both costs together: add",
               (["+", "−", "×", "÷"], "parts are known, the whole is not"))
        return add_any(t, out[0], out[1])


@family("mul_then_group", ["rows", "per_row", "size", "context"], "how many containers of `size` hold rows × per_row items (every item packed)",
        {"rows": {"range": [2, 12]}, "per_row": {"range": [2, 12]}, "size": {"range": [2, 9]}}, "chain_mul_group",
        fixed={"relation1": "equal_groups_total", "relation2": "how_many_groups", "context": "all_must_fit"})
class MulThenGroup:
    def draw(r):
        a, b, c = r.randint(6, 12), r.randint(6, 12), r.randint(4, 9)
        return {"rows": a, "per_row": b, "size": c, "context": "all_must_fit"} if (a * b) % c else None

    def solve(t):
        t.step("op.equal_groups_total", [_const_given(t, "relation1", "equal_groups_total")], "equal rows, total unknown: multiply",
               (["+", "−", "×", "÷"], "equal groups; the total is unknown"))
        n = mul_general(t, t.g("rows"), t.g("per_row"))
        t.step("op.how_many_groups", [_const_given(t, "relation2", "how_many_groups")], "how many groups of that size: divide",
               (["+", "−", "×", "÷"], "the total and the size of one group are known"))
        q, rem = long_div(t, n, t.g("size"))
        return interpret(t, q, rem)


@family("sub_then_div", ["total", "used", "size", "context"], "(total − used) ÷ size, the leftover read from the story",
        {"total": {"range": [100, 999]}, "size": {"range": [2, 9]}, "context": {"values": ["all_must_fit", "whole_groups_only"]}}, "chain_sub_div",
        fixed={"relation1": "take_away", "relation2": "how_many_groups"})
class SubThenDiv:
    def draw(r):
        tot, used, c = r.randint(200, 999), r.randint(20, 150), r.randint(3, 9)
        return {"total": tot, "used": used, "size": c, "context": r.choice(["all_must_fit", "whole_groups_only"])} if (tot - used) % c else None

    def solve(t):
        t.step("op.take_away", [_const_given(t, "relation1", "take_away")], "some are used first: subtract",
               (["+", "−", "×", "÷"], "a whole and one of its parts are known"))
        left = compose(t, column_sub(t, t.g("total"), t.g("used")), "what is left")
        t.step("op.how_many_groups", [_const_given(t, "relation2", "how_many_groups")], "how many groups of that size: divide",
               (["+", "−", "×", "÷"], "the total and the size of one group are known"))
        q, rem = long_div(t, left, t.g("size"))
        return interpret(t, q, rem)


@family("equation_div", ["total", "each"], "an equation for the number of items bought, and its solution",
        {"total": {"range": [6, 81]}, "each": {"range": [2, 9]}}, "equation_and_answer",
        fixed={"relation": "how_many_groups"})
class EquationDiv:
    def draw(r):
        e, n = r.randint(2, 9), r.randint(2, 9)
        return {"total": e * n, "each": e}

    def solve(t):
        op = t.step("op.how_many_groups", [_const_given(t, "relation", "how_many_groups")], "the total and the price of one are known: divide",
                    (["+", "−", "×", "÷"], "the total and the size of one group are known"))
        eq = t.step("eq.write", [t.g("total"), op, t.g("each")], "write the equation with a letter for the unknown")
        n = t.step("div.w100", [t.g("total"), t.g("each")], f"{t.givens['total']} ÷ {t.givens['each']}")
        return ans(t, [eq, n], "the equation and the number")


# ============================================================ added with the item mapping
@family("div_exact", ["a", "b"], "the quotient a ÷ b (it divides exactly)", {"a_digits": {"range": [3, 5]}, "b": {"range": [2, 9]}}, "quotient")
class DivExact:
    def draw(r, a_digits=4, b=None):
        b = b or r.randint(2, 9)
        q = r.randint(-(-10 ** (a_digits - 1) // b), (10 ** a_digits - 1) // b)
        return {"a": q * b, "b": b}

    def solve(t):
        q, rem = long_div(t, t.g("a"), t.g("b"))
        return q


@family("div_word", ["a", "b"], "a story: a items shared equally among b; how many each", {"a": {"range": [100, 999]}, "b": {"range": [2, 9]}}, "quotient",
        fixed={"relation": "share_equally"})
class DivWord:
    def draw(r):
        b = r.randint(2, 9)
        return {"a": b * r.randint(-(-100 // b), 999 // b), "b": b}

    def solve(t):
        t.step("op.share_equally", [_const_given(t, "relation", "share_equally")], "shared equally: divide",
               (["+", "−", "×", "÷"], "a total split into equal parts"))
        q, rem = long_div(t, t.g("a"), t.g("b"))
        return q


def from_words(t, w):
    per = t.step("name.periods", [w], "split the name at the word “thousand”")
    parts = []
    if per.value[0]:
        th = t.step("name.read", [per[0]], f"read the thousands: “{per.value[0]}”")
        parts.append(t.step("pv.times_pow10", [th, _const_given(t, "thousand", 1000)], f"{th.value} thousands is {th.value * 1000:,}"))
    if per.value[1]:
        parts.append(t.step("name.read", [per[1]], f"read the rest: “{per.value[1]}”"))
    return parts[0] if len(parts) == 1 else t.step("pv.combine", parts, "put the two parts together")


@family("from_words", ["words"], "the number named by `words`, in standard form", {"n": {"range": [1000, 999999]}}, "from_words",
        fixed={"thousand": 1000})
class FromWords:
    def draw(r, digits=5):
        n = ndig(r, digits)
        return {"words": P._words(n)}

    def solve(t):
        return from_words(t, t.g("words"))


@family("words_compare_test", ["words", "op", "b"], "whether the statement (number named by words) op b is true",
        {"n": {"range": [1000, 99999]}, "op": {"values": ["<", ">"]}}, "words_relation_test", fixed={"thousand": 1000})
class WordsCompareTest:
    def draw(r):
        b = ndig(r, 5)
        n = b + r.choice([1, -1]) * r.choice([7, 70, 700])
        return {"words": P._words(n), "b": b, "op": r.choice(["<", ">"])} if len(str(n)) == 5 else None

    def solve(t):
        n = from_words(t, t.g("words"))
        rel = compare_big(t, n, t.g("b"))
        return t.step("test.relation", [rel, t.g("op")], f"the statement says {t.givens['op']}; the numbers say {rel.value}")


@family("expanded_words_test", ["coefs", "units", "words"], "whether the expanded form (coefs[i] × units[i], summed) names the same number as `words`",
        {"n": {"range": [1000, 99999]}}, "expanded_words_test", fixed={"thousand": 1000})
class ExpandedWordsTest:
    def draw(r):
        n = ndig(r, 5)
        terms = [[int(c), 10 ** i] for i, c in reversed(list(enumerate(reversed(str(n))))) if c != "0"]
        m = n if r.random() < 0.5 else int(str(n)[1:]) if str(n)[1] != "0" else n
        return {"coefs": [c for c, u in terms], "units": [u for c, u in terms], "words": P._words(m)}

    def solve(t):
        C, U = t.g("coefs"), t.g("units")
        vals = []
        for i, (c, u) in enumerate(zip(t.givens["coefs"], t.givens["units"])):
            vals.append(t.step("pv.units_value", [C[i], U[i]], f"{c} × {u:,} = {c * u:,}"))
        a = vals[0] if len(vals) == 1 else t.step("pv.combine", vals, "add the terms: one digit per place")
        b = from_words(t, t.g("words"))
        return t.step("test.equal", [a, b], f"{a.value:,} and {b.value:,}")


@family("other_rectangle", ["A", "l"], "the side lengths of a different rectangle with the same area A as an l by A/l rectangle",
        {"A": {"range": [4, 100]}, "l": {"range": [2, 10]}}, "other_rectangle")
class OtherRectangle:
    def draw(r):
        l, w = r.randint(2, 10), r.randint(2, 10)
        return {"A": l * w, "l": l}

    def solve(t):
        pr = t.step("fac.one", [t.g("A")], f"1 × {t.givens['A']} = {t.givens['A']}, so a 1 by {t.givens['A']} rectangle has the same area")
        t.step("test.equal", [pr[0], t.g("l")], f"its sides are not {t.givens['l']} and {t.givens['A'] // t.givens['l']}, so it is a different rectangle")
        return ans(t, [pr[0], pr[1]], f"1 by {t.givens['A']}")


def hundredths(t, x):
    return t.step("dec.hundredths", [x], f"{x.value} is how many hundredths?")


@family("dec_between", ["x", "y"], "a decimal between x and y", {"places": {"values": [1, 2]}}, "dec_between", fixed={"hundred": 100})
class DecBetween:
    def draw(r):
        a, b = sorted(r.sample(range(1, 100), 2))
        f = lambda v: f"0.{v // 10}" if v % 10 == 0 else f"0.{v:02d}"
        return {"x": f(a), "y": f(b)} if b - a >= 2 else None

    def solve(t):
        x, y = hundredths(t, t.g("x")), hundredths(t, t.g("y"))
        n = t.step("cnt.next", [x], f"one hundredth more than {x.value} is {x.value + 1}, still less than {y.value}")
        return t.step("dec.write", [n, _const_given(t, "hundred", 100)], f"{n.value} hundredths as a decimal")


@family("dec_less", ["x"], "a decimal less than x (and more than 0)", {"x": {"range": [2, 99]}}, "dec_less", fixed={"hundred": 100})
class DecLess:
    def draw(r):
        v = r.randint(2, 99)
        return {"x": f"0.{v:02d}"}

    def solve(t):
        x = hundredths(t, t.g("x"))
        n = t.step("cnt.prev", [x], f"one hundredth less than {x.value} is {x.value - 1}")
        return t.step("dec.write", [n, _const_given(t, "hundred", 100)], f"{n.value} hundredths as a decimal")


@family("dec_closest", ["x", "cands"], "which of the candidate decimals is closest to x", {"cands": {"values": [3]}}, "dec_closest")
class DecClosest:
    def draw(r):
        xs = r.sample(range(1, 100), 4)
        f = lambda v: f"0.{v // 10}" if v % 10 == 0 else f"0.{v:02d}"
        d = [abs(v - xs[0]) for v in xs[1:]]
        return {"x": f(xs[0]), "cands": [f(v) for v in xs[1:]]} if len(set(d)) == 3 else None

    def solve(t):
        x = hundredths(t, t.g("x"))
        C = t.g("cands")
        best, bestd = None, None
        for i in range(len(t.givens["cands"])):
            c = hundredths(t, C[i])
            rel = t.step("cmp.whole", [c, x], f"is {c.value} above or below {x.value}?")
            dist = t.step("sub.w100", [c, x] if rel.value == ">" else [x, c], f"how far apart: the larger minus the smaller")
            if best is None:
                best, bestd = C[i], dist
            else:
                rr = t.step("cmp.whole", [dist, bestd], f"is {dist.value} closer than {bestd.value}?")
                if rr.value == "<":
                    best, bestd = C[i], dist
        return t.step("copy", [best], f"{best.value} is the closest")


@family("estimate_total", ["nums", "unit"], "about how many in all, rounding each number to the unit first",
        {"terms": {"range": [2, 3]}, "unit": {"values": [10, 100]}}, "estimate_total", fixed={"relation": "join"})
class EstimateTotal:
    def draw(r, terms=3):
        return {"nums": [r.randint(100, 999) for _ in range(terms)], "unit": 100}

    def solve(t):
        N = t.g("nums")
        rs = [round_to(t, N[i], t.g("unit")) for i in range(len(t.givens["nums"]))]
        t.step("op.join", [_const_given(t, "relation", "join")], "the amounts together: add",
               (["+", "−", "×", "÷"], "parts are known, the whole is not"))
        s = rs[0]
        for x in rs[1:]:
            s = add_any(t, s, x)
        return s


@family("scale_read", ["marks", "per_mark"], "the amount shown on a measuring scale: `marks` marks of `per_mark` each",
        {"marks": {"range": [1, 9]}, "per_mark": {"values": [1, 2, 5, 10]}}, "scale_read")
class ScaleRead:
    def draw(r):
        return {"marks": r.randint(2, 9), "per_mark": r.choice([1, 2, 5])}

    def solve(t):
        return mul_any(t, t.g("marks"), t.g("per_mark"))


@family("convert_compound", ["q", "from", "to", "extra"], "q `from` and `extra` `to`, all in `to`",
        {"q": {"range": [1, 9]}, "extra": {"range": [1, 59]}}, "converted", fixed={"relation": "join"})
class ConvertCompound:
    def draw(r):
        return {"q": r.randint(1, 9), "from": "h", "to": "min", "extra": r.randint(1, 59)}

    def solve(t):
        k = t.step("unit.factor", [t.g("from"), t.g("to")], f"how many {t.givens['to']} in one {t.givens['from']}?")
        m = mul_any(t, k, t.g("q"), "the number in one unit")
        t.step("op.join", [_const_given(t, "relation", "join")], "and the extra minutes on top: add",
               (["+", "−", "×", "÷"], "parts are known, the whole is not"))
        return add_any(t, m, t.g("extra"))


@family("between_units", ["q", "low"], "a mass in grams more than `low` grams and less than q kilograms",
        {"q": {"range": [2, 9]}, "low": {"range": [1000, 8999]}}, "between_units", fixed={"from": "kg", "to": "g"})
class BetweenUnits:
    def draw(r):
        q = r.randint(2, 9)
        return {"q": q, "low": q * 1000 - 100 * r.randint(1, 5)}

    def solve(t):
        k = t.step("unit.factor", [t.g("from"), t.g("to")], "how many grams in one kilogram?")
        hi = t.step("pv.times_pow10", [t.g("q"), k], f"{t.givens['q']} kg = {t.givens['q']} × 1,000 g")
        n = t.step("cnt.next", [t.g("low")], f"one gram more than {t.givens['low']:,} is still less than {hi.value:,}")
        return n


@family("round_cards", ["cards", "target", "unit", "want"], "the (greatest, least or any) number made of all the cards that rounds to target at the nearest unit",
        {"cards": {"values": [4]}, "unit": {"values": [100, 1000]}, "want": {"values": ["greatest", "least", "any"]}}, "rounds_to_with_cards")
class RoundCards:
    def draw(r, target=None, unit=None, want=None):
        import itertools
        cards = r.sample(range(10), 4)
        unit = unit or r.choice([100, 1000])
        nums = [int("".join(map(str, q))) for q in itertools.permutations(cards) if q[0]]
        if target is None:
            target = _round_(r.choice(nums), unit)
        elif not any(_round_(n, unit) == target for n in nums):
            return None
        return {"cards": cards, "target": target, "unit": unit, "want": want or r.choice(["greatest", "least", "any"])}

    def solve(t):
        lo = t.step("rnd.lowest", [t.g("target"), t.g("unit")], f"the least number that rounds to {t.givens['target']:,}")
        hi = t.step("rnd.highest", [t.g("target"), t.g("unit")], f"the greatest number that rounds to {t.givens['target']:,}")
        rule = "card.greatest" if t.givens["want"] == "greatest" else "card.least"
        picked = []
        for k in range(4):
            d = t.step(rule, [t.g("cards"), *picked, lo, hi],
                       f"the {'largest' if rule == 'card.greatest' else 'smallest'} card left for the {PLACE[3 - k]} that still lets the number land from {lo.value:,} to {hi.value:,}")
            picked.append(d)
        return compose(t, picked, "the number")


def _round_(n, u):
    return (n + u // 2) // u * u


@family("frac_plot", ["n", "d", "tpw"], "the tick (counting from 0, `tpw` ticks per whole) where n/d lies",
        {"d": {"values": [2, 3, 4, 6, 8]}, "tpw": {"values": [2, 3, 4, 6, 8, 12]}}, "plot_tick")
class FracPlot:
    def draw(r):
        d = r.choice([2, 3, 4, 6])
        tpw = d * r.choice([1, 2])
        return {"n": r.randint(d + 1, 3 * d - 1), "d": d, "tpw": tpw} if tpw <= 12 else None

    def solve(t):
        if t.givens["tpw"] == t.givens["d"]:
            return t.step("copy", [t.g("n")], f"each tick is one 1/{t.givens['d']}: count {t.givens['n']} ticks")
        k = t.step("div.w100", [t.g("tpw"), t.g("d")], f"each 1/{t.givens['d']} is {t.givens['tpw'] // t.givens['d']} ticks")
        return mul_any(t, t.g("n"), k)


@family("mixed_sum_test", ["wholes", "nums", "d", "t_w", "t_n"], "whether wholes + the sum of nums/d equals t_w t_n/d",
        {"d": {"range": [2, 12]}, "terms": {"range": [2, 6]}}, "mixed_sum_test")
class MixedSumTest:
    def draw(r):
        d = r.randint(3, 8)
        w = r.randint(0, 1)
        nums = [r.randint(1, d) for _ in range(r.randint(2, 4))]
        tot = w * d + sum(nums) + r.choice([0, 0, 1])
        return {"wholes": w, "nums": nums, "d": d, "t_w": tot // d, "t_n": tot % d}

    def solve(t):
        parts = []
        for i in range(t.givens["wholes"]):
            parts.append(t.step("frac.whole_as", [t.g("d")], f"a whole is {t.givens['d']}/{t.givens['d']}")[0])
        N = t.g("nums")
        parts += [N[i] for i in range(len(t.givens["nums"]))]
        s = add_like(t, parts, t.g("d"))
        tgt = to_improper(t, t.g("t_w"), t.g("t_n"), t.g("d")) if t.givens["t_w"] else t.g("t_n")
        return t.step("test.equal", [s, tgt], f"{s.value} parts and {tgt.value} parts")


@family("more_than_one", ["k", "a_n", "a_d"], "whether k × a_n/a_d is more than 1", {"k": {"range": [2, 9]}, "a_d": {"range": [2, 12]}}, "more_than_one")
class MoreThanOne:
    def draw(r):
        d = r.randint(2, 10)
        return {"k": r.randint(2, 9), "a_n": r.randint(1, min(9, d - 1)), "a_d": d}

    def solve(t):
        n = t.g("k") if t.givens["a_n"] == 1 else whole_times(t, t.g("k"), t.g("a_n"))
        rel = t.step("cmp.whole", [n, t.g("a_d")], f"{n.value} parts against the {t.givens['a_d']} parts in one whole")
        return t.step("test.is_greater", [rel], "more parts than a whole holds means more than 1")


@family("multiple_with_factor_test", ["m", "of", "k"], "whether m is a multiple of `of` and has k as a factor",
        {"m": {"range": [2, 100]}, "of": {"range": [2, 12]}, "k": {"range": [2, 12]}}, "multiple_with_factor")
class MultipleWithFactorTest:
    def draw(r):
        return {"m": r.choice([16, 18, 24, 32, 36, 48, 56]), "of": r.choice([4, 6, 8]), "k": r.choice([3, 5, 7])}

    def solve(t):
        a = t.step("test.divides", [t.g("m"), t.g("of")], f"is {t.givens['m']} a multiple of {t.givens['of']}?")
        b = t.step("test.divides", [t.g("m"), t.g("k")], f"is {t.givens['k']} a factor of {t.givens['m']}?")
        return t.step("logic.and", [a, b], "both must hold")


@family("sub_two", ["goal", "done1", "done2"], "how many are left of goal after done1 and then done2", {"goal": {"range": [100, 9999]}}, "two_differences",
        fixed={"relation": "take_away"})
class SubTwo:
    def draw(r):
        g = r.randint(300, 999)
        return {"goal": g, "done1": r.randint(50, g // 3), "done2": r.randint(50, g // 3)}

    def solve(t):
        t.step("op.take_away", [_const_given(t, "relation", "take_away")], "what is done comes off the goal: subtract",
               (["+", "−", "×", "÷"], "a whole and some of its parts are known"))
        left = sub_any(t, t.g("goal"), t.g("done1"))
        return sub_any(t, left, t.g("done2"))


@family("frac_from_model", ["shaded", "parts"], "the fraction shown by equal shapes, each cut into `parts` parts, as one fraction",
        {"shapes": {"range": [2, 4]}, "parts": {"range": [2, 12]}}, "model_sum")
class FracFromModel:
    def draw(r):
        p = r.randint(3, 8)
        return {"shaded": [p] * r.randint(1, 3) + [r.randint(1, p - 1)], "parts": p}

    def solve(t):
        S = t.g("shaded")
        s = add_like(t, [S[i] for i in range(len(t.givens["shaded"]))], t.g("parts"))
        return ans(t, [s, t.g("parts")], f"{s.value}/{t.givens['parts']}")


@family("div_place_test", ["a", "b", "c"], "whether a ÷ b = c, where a and b have the same digits and a has more zeros",
        {"a": {"range": [10, 900000]}}, "place_quotient_test")
class DivPlaceTest:
    def draw(r):
        d = r.randint(1, 9)
        i, j = sorted(r.sample(range(0, 5), 2))
        q = 10 ** (j - i)
        return {"a": d * 10 ** j, "b": d * 10 ** i, "c": r.choice([q, q, q * 10, q // 10 or 10])}

    def solve(t):
        k = t.step("pv.place_ratio", [t.g("a"), t.g("b")], f"{t.givens['a']:,} is {t.givens['b']:,} moved {len(str(t.givens['a'])) - len(str(t.givens['b']))} places left")
        return t.step("test.equal", [k, t.g("c")], f"the quotient is {k.value:,}; the equation says {t.givens['c']:,}")
