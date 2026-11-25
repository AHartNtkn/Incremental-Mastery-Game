"""The solver: worked solutions written step by step, as a careful teacher
writes them for a 4th grader (note 15 §7.3: "the solver can be a program").

A `Trace` records each step with its inputs (references), the one
registered production it applies, its result (computed by running the
production, so a step can never state a result its rule does not give)
and its reason in the learner's terms. The methods below are the methods
taught for each kind of problem; a family's solution composes them.
"""
import importlib.util, pathlib

_spec = importlib.util.spec_from_file_location("productions", pathlib.Path(__file__).resolve().parents[1] / "productions.py")
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

PLACE = ["ones", "tens", "hundreds", "thousands", "ten-thousands", "hundred-thousands", "millions"]
TERM = {1: "pv.term_tens", 2: "pv.term_hundreds", 3: "pv.term_thousands", 4: "pv.term_ten_thousands", 5: "pv.term_hundred_thousands"}


class Ref:
    """A reference to a value on the display, with the value it holds."""
    def __init__(self, ref, value):
        self.ref, self.value = ref, value

    def __getitem__(self, k):
        assert "#" not in self.ref
        return Ref(f"{self.ref}#{k}", self.value[k])

    def __repr__(self):
        return f"{self.ref}={self.value}"


class Trace:
    def __init__(self, givens):
        self.givens = givens
        self.steps = []

    def g(self, name):
        return Ref(f"given:{name}", self.givens[name])

    def step(self, rule, inputs, reason, decision=None):
        prod = P.PRODUCTIONS[rule]
        vals = [i.value for i in inputs]
        if "in_bounds" in prod and not prod["in_bounds"](vals):
            raise ValueError(f"{rule} out of bounds on {vals}")
        result = prod["run"](vals)
        sid = f"s{len(self.steps) + 1}"
        st = {"id": sid, "rule": rule, "inputs": [i.ref for i in inputs], "result": result, "reason": reason}
        if prod.get("role") == "choose":
            assert decision is not None, rule
            options, feature = decision
            if result != prod["picks"]:
                raise ValueError(f"{rule} picks {prod['picks']} but the feature settles {result}")
            st["kind"] = "decision"
            st["options"] = options
            st["feature"] = feature
        self.steps.append(st)
        return Ref(f"step:{sid}", result)


# ------------------------------------------------------------------ whole numbers
def split(t, n, what):
    return t.step("pv.split", [n], f"write {what} in the place-value chart, one digit per place")


def compose(t, digits, what):
    return t.step("pv.compose", digits, f"read {what} off the chart")


def column_add(t, a, b, wa="the first number", wb="the second number"):
    """Add two whole numbers in columns. Returns the digits of the sum, highest place first."""
    A, B = split(t, a, wa), split(t, b, wb)
    n = max(len(A.value), len(B.value))
    out, carry = [], None
    for k in range(n):
        da = A[k] if k < len(A.value) else None
        db = B[k] if k < len(B.value) else None
        place = PLACE[k]
        if da is not None and db is not None:
            s = t.step("add.w100", [da, db], f"add the {place}: {da.value} + {db.value}")
        else:
            s = da or db
        if carry is not None:
            if da is None or db is None:
                s = t.step("add.w100", [s, carry], f"add the carried {carry.value} to the {place}")
            else:
                s = t.step("add.w100", [s, carry], f"add the {carry.value} carried into the {place}")
        if s.value >= 10:
            out.append(t.step("pv.ones", [s], f"{s.value} is too big for one place: keep its ones digit in the {place}"))
            carry = t.step("pv.tens", [s], f"carry the ten of {s.value} to the {PLACE[k + 1]}")
        else:
            out.append(s if s.ref.startswith("step:") and "#" not in s.ref else t.step("copy", [s], f"nothing to add in the {place}: bring the {s.value} down"))
            carry = None
    if carry is not None:
        out.append(t.step("copy", [carry], f"write the carried {carry.value} in the {PLACE[n]}"))
    return list(reversed(out))


def column_sub(t, a, b, wa="the larger number", wb="the number taken away"):
    """Subtract b from a in columns, regrouping where needed. Returns digits highest first."""
    A, B = split(t, a, wa), split(t, b, wb)
    top = [A[k] for k in range(len(A.value))]
    out = []
    for k in range(len(top)):
        place = PLACE[k]
        db = B[k] if k < len(B.value) else None
        if db is None:
            out.append(top[k] if "#" not in top[k].ref else t.step("copy", [top[k]], f"nothing to take from the {place}: bring the {top[k].value} down"))
            continue
        if top[k].value < db.value:
            t.step("sub.decide_regroup", [top[k], db], f"{top[k].value} is less than {db.value}, so take a ten from the next place",
                   (["regroup", "no regroup"], "the top digit is smaller than the digit taken away"))
            j = k + 1
            while top[j].value == 0:
                j += 1
            top[j] = t.step("sub.lend", [top[j]], f"take one from the {PLACE[j]}: {top[j].value} becomes {top[j].value - 1}")
            for i in range(j - 1, k, -1):
                ten = t.step("pv.add_ten", [top[i]], f"that one is ten {PLACE[i]}: {top[i].value} becomes {top[i].value + 10}")
                top[i] = t.step("sub.lend", [ten], f"lend one of them on to the {PLACE[i - 1]}")
            top[k] = t.step("pv.add_ten", [top[k]], f"the ten you took joins the {place}: {top[k].value} becomes {top[k].value + 10}")
        else:
            t.step("sub.decide_no_regroup", [top[k], db], f"{top[k].value} is at least {db.value}, so subtract the {place} as they are",
                   (["regroup", "no regroup"], "the top digit is smaller than the digit taken away"))
        out.append(t.step("sub.w100", [top[k], db], f"subtract the {place}: {top[k].value} − {db.value}"))
    while len(out) > 1 and out[-1].value == 0:
        out.pop()
    return list(reversed(out))


def mul_by_digit(t, A, d, place_note=""):
    """Multiply the chart digits A (Ref to a split) by the digit d. Returns product digits highest first."""
    out, carry = [], None
    n = len(A.value)
    for k in range(n):
        place = PLACE[k]
        p = t.step("mul.fact", [A[k], d], f"multiply the {place}{place_note}: {A[k].value} × {d.value}")
        if carry is not None:
            p = t.step("add.w100", [p, carry], f"add the {carry.value} carried from the {PLACE[k - 1]}")
        if k < n - 1:
            if p.value >= 10:
                out.append(t.step("pv.ones", [p], f"keep the ones digit of {p.value} in the {place}"))
                carry = t.step("pv.tens", [p], f"carry the {p.value // 10} to the {PLACE[k + 1]}")
            else:
                out.append(p)
                carry = None
        else:
            if p.value >= 10:
                out.append(t.step("pv.ones", [p], f"write the ones digit of {p.value} in the {place}"))
                out.append(t.step("pv.tens", [p], f"and its tens digit in the {PLACE[k + 1]}"))
            else:
                out.append(p)
    return list(reversed(out))


def long_div(t, a, b):
    """Long division by a one-digit divisor. Returns (quotient Ref, remainder Ref)."""
    A = split(t, a, "the number being divided")
    digits = [A[k] for k in reversed(range(len(A.value)))]
    qd, i = [], 0
    part = digits[0]
    while part.value < b.value and i + 1 < len(digits):
        t.step("div.decide_take_next", [part, b], f"{part.value} is less than {b.value}, so take the next digit too",
               (["take the next digit too", "divide"], "the part being divided is smaller than the divisor"))
        i += 1
        part = t.step("pv.compose", [part, digits[i]], f"bring the next digit in: {part.value}{digits[i].value}") if part.value else digits[i]
    while True:
        if part.value >= b.value:
            t.step("div.decide_divide", [part, b], f"{part.value} is at least {b.value}, so divide it",
                   (["take the next digit too", "divide"], "the part being divided is smaller than the divisor"))
        q = t.step("div.qdigit", [part, b], f"how many {b.value}s fit in {part.value}? {part.value // b.value}")
        qd.append(q)
        m = t.step("mul.fact", [q, b], f"{q.value} × {b.value} = {q.value * b.value} is used up")
        r = t.step("sub.w100", [part, m], f"what is left: {part.value} − {m.value}")
        i += 1
        if i >= len(digits):
            break
        part = t.step("pv.compose", [r, digits[i]], f"bring down the next digit: {r.value} and {digits[i].value} make {r.value * 10 + digits[i].value}")
    while len(qd) > 1 and qd[0].value == 0:
        qd.pop(0)
    q = compose(t, qd, "the quotient") if len(qd) > 1 else qd[0]
    return q, r


def mul_any(t, a, b, wa="the first number", wb="the second number"):
    """A product where at least one factor is one digit."""
    if a.value <= 9 and b.value <= 9:
        return t.step("mul.fact", [a, b], f"{a.value} × {b.value}")
    if b.value <= 9:
        return compose(t, mul_by_digit(t, split(t, a, wa), b), "the product")
    if a.value <= 9:
        return compose(t, mul_by_digit(t, split(t, b, wb), a), "the product")
    raise ValueError("mul_any: neither factor is one digit")


def compare_big(t, a, b):
    """Compare two whole numbers with the same number of digits, from the highest place."""
    A, B = split(t, a, "the first number"), split(t, b, "the second number")
    rel = None
    for k in reversed(range(len(A.value))):
        rel = t.step("cmp.digits", [A[k], B[k]], f"compare the {PLACE[k]}: {A[k].value} and {B[k].value}")
        if rel.value != "=":
            break
    return rel


def expanded(t, n, what="the number"):
    N = split(t, n, what)
    terms = []
    for k in reversed(range(len(N.value))):
        if N.value[k] == 0:
            continue
        if k == 0:
            terms.append(N[0])
        else:
            terms.append(t.step(TERM[k], [N[k]], f"{N.value[k]} in the {PLACE[k]} is worth {N.value[k] * 10 ** k}"))
    return terms


def round_to(t, n, unit):
    N = split(t, n, "the number")
    k = len(str(unit.value)) - 1
    d = N[k - 1]
    if d.value >= 5:
        t.step("rnd.decide_up", [d], f"the digit after the {PLACE[k]} is {d.value}, 5 or more, so round up",
               (["round up", "round down"], "the digit to the right of the rounding place is 5 or more"))
        return t.step("rnd.up", [n, unit], f"go up to the next {unit.value:,}: keep the higher places, add one {PLACE[k][:-1]}, zeros after")
    t.step("rnd.decide_down", [d], f"the digit after the {PLACE[k]} is {d.value}, less than 5, so round down",
           (["round up", "round down"], "the digit to the right of the rounding place is 5 or more"))
    return t.step("rnd.down", [n, unit], f"keep the {PLACE[k]} as it is and put zeros after it")


# ------------------------------------------------------------------ fractions
def common_scale(t, a_n, a_d, c_n, c_d):
    """Rewrite two fractions over a common denominator. Returns (num1, num2, den)."""
    if c_d.value % a_d.value == 0 or a_d.value % c_d.value == 0:
        t.step("frac.decide_scale_one", [a_d, c_d], f"{max(a_d.value, c_d.value)} is a multiple of {min(a_d.value, c_d.value)}, so rewrite one fraction",
               (["scale one fraction", "use the product of the denominators"], "one denominator is a multiple of the other"))
        if a_d.value == c_d.value:
            return a_n, c_n, a_d
        if c_d.value % a_d.value == 0:
            k = t.step("div.w100", [c_d, a_d], f"{c_d.value} ÷ {a_d.value}: each part splits into {c_d.value // a_d.value}")
            n1 = mul_any(t, a_n, k, "the numerator", "the split")
            return n1, c_n, c_d
        k = t.step("div.w100", [a_d, c_d], f"{a_d.value} ÷ {c_d.value}: each part splits into {a_d.value // c_d.value}")
        n2 = mul_any(t, c_n, k, "the numerator", "the split")
        return a_n, n2, a_d
    t.step("frac.decide_scale_both", [a_d, c_d], f"neither {a_d.value} nor {c_d.value} is a multiple of the other, so use {a_d.value} × {c_d.value}",
           (["scale one fraction", "use the product of the denominators"], "one denominator is a multiple of the other"))
    D = mul_any(t, a_d, c_d, "the first denominator", "the second denominator")
    n1 = mul_any(t, a_n, c_d, "the first numerator", "the second denominator")
    n2 = mul_any(t, c_n, a_d, "the second numerator", "the first denominator")
    return n1, n2, D


def to_mixed(t, n, d):
    """An improper fraction n/d as a mixed number: (whole, numerator)."""
    w = t.step("div.qdigit", [n, d], f"how many wholes ({d.value} parts each) are in {n.value} parts? {n.value // d.value}")
    used = t.step("mul.fact", [w, d], f"{w.value} wholes use {w.value * d.value} parts")
    r = t.step("sub.w100", [n, used], f"parts left over: {n.value} − {used.value}")
    return w, r


def to_improper(t, w, n, d):
    a = t.step("mul.fact", [w, d], f"{w.value} wholes are {w.value} × {d.value} parts")
    return t.step("add.w100", [a, n], f"with the {n.value} parts: {a.value} + {n.value}")
