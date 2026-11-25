"""The solver: worked solutions written step by step, as a careful teacher
writes them for a 4th grader (note 15 §7.3: "the solver can be a program").

A `Trace` records each step with its inputs (references), the one
registered production it applies, its result (computed by running the
production, so a step can never state a result its rule does not give)
and its reason in the learner's terms. The methods below are the methods
taught in grade 4 for each kind of problem; a family's solution composes
them. Multiplication and division use the grade 4 place-value strategies
(partial products, partial quotients: 4.NBT.5, 4.NBT.6), addition and
subtraction the column methods (4.NBT.4). Every choice a method makes on
the way is a decision step with its options and the feature that settles
it (§7.16 rule 10). Revised after the first trace review
(content/grade4/reviews/trace-review-1.md).
"""
import importlib.util, pathlib

_spec = importlib.util.spec_from_file_location("productions", pathlib.Path(__file__).resolve().parents[1] / "productions.py")
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

PLACE = ["ones", "tens", "hundreds", "thousands", "ten-thousands", "hundred-thousands", "millions"]
TERM = {1: "pv.term_tens", 2: "pv.term_hundreds", 3: "pv.term_thousands", 4: "pv.term_ten_thousands", 5: "pv.term_hundred_thousands"}
OPS = (["+", "−", "×", "÷"], "what the sentence asks for")


class Ref:
    """A reference to a value on the display, with the value it holds."""
    def __init__(self, ref, value):
        self.ref, self.value = ref, value

    def __getitem__(self, k):
        assert "#" not in self.ref, self.ref
        return Ref(f"{self.ref}#{k}", self.value[k])

    def __repr__(self):
        return f"{self.ref}={self.value}"


class Trace:
    def __init__(self, givens):
        self.givens = givens
        self.steps = []
        self.charts = {}   # number ref -> its place-value chart (cells, lowest place first)
        self.wholes = {}   # number ref -> the chart as one displayed value (the split step)
        self.places = {}   # number ref -> the step that counted its places

    def g(self, name):
        return Ref(f"given:{name}", self.givens[name])

    def step(self, rule, inputs, reason, decision=None, result=None):
        prod = P.PRODUCTIONS[rule]
        vals = [i.value for i in inputs]
        if "in_bounds" in prod and not prod["in_bounds"](vals):
            raise ValueError(f"{rule} out of bounds on {vals}")
        if "run" in prod:
            result = prod["run"](vals)
        elif not prod["check"](vals, result):
            raise ValueError(f"{rule} does not accept {result} on {vals}")
        sid = f"s{len(self.steps) + 1}"
        st = {"id": sid, "rule": rule, "inputs": [i.ref for i in inputs], "result": result, "reason": reason}
        if prod.get("role") == "choose":
            assert decision is not None, rule
            options, feature = decision
            if prod.get("picks") is not None and result != prod["picks"]:
                raise ValueError(f"{rule} picks {prod['picks']} but the feature settles {result}")
            if result not in options:
                raise ValueError(f"{rule}: {result} is not among {options}")
            st["kind"] = "decision"
            st["options"] = list(options)
            st["feature"] = feature
        self.steps.append(st)
        return Ref(f"step:{sid}", result)


def ans(t, refs, reason="write the answer"):
    return t.step("ans.state", refs, reason)


def op(t, sentence, tag, reason):
    """Read what a sentence of the story asks for: the operation (a decision keyed by the option picked)."""
    return t.step(f"op.{tag}", [sentence], reason, OPS)


# ------------------------------------------------------------------ place value
def chart(t, n, what="the number"):
    """The number written in the place-value chart, once per value; later uses read the same chart.
    A list is already a chart (cells, lowest place first)."""
    if isinstance(n, list):
        return n
    if n.ref not in t.charts:
        c = t.step("pv.split", [n], f"write {what}, {n.value:,}, in the place-value chart, one digit per place")
        t.wholes[n.ref] = c
        t.charts[n.ref] = [c[k] for k in range(len(c.value))]
    return t.charts[n.ref]


def compose(t, digits, what):
    """digits: highest place first. Read the number off the chart."""
    if len(digits) == 1:
        return digits[0]
    n = t.step("pv.compose", digits, f"read {what} off the chart: {''.join(str(d.value) for d in digits)}")
    t.charts[n.ref] = list(reversed(digits))   # its digits are already in the chart: later work uses them there
    return n


def as_number(t, cells, what):
    """A chart (lowest place first) read as one number; empty places above the highest digit are not written."""
    cells = list(cells)
    while len(cells) > 1 and cells[-1].value == 0:
        cells.pop()
    return compose(t, list(reversed(cells)), what)


def term(t, digit, k, reason=None):
    """A digit (or a count of units) in place k, written as a number."""
    if k == 0:
        return digit
    return t.step(TERM[k], [digit], reason or f"{digit.value} {PLACE[k]} is {digit.value * 10 ** k:,}")


def expanded(t, n, what="the number"):
    """The nonzero terms, highest first, with the decision at each place. Returns [(place, digit, term)]."""
    N = chart(t, n, what)
    terms = []
    opts = (["write a term", "no term"], "the digit in this place is not 0")
    for k in reversed(range(len(N))):
        if N[k].value == 0:
            t.step("pv.decide_no_term", [N[k]], f"0 {PLACE[k]}: nothing to write for this place", opts)
            continue
        t.step("pv.decide_term", [N[k]], f"{N[k].value} in the {PLACE[k]}: write its value", opts)
        terms.append((k, N[k], term(t, N[k], k)))
    return terms


def count_places(t, n, what):
    if n.ref not in t.wholes:
        c = t.step("pv.split", [n], f"write {what}, {n.value:,}, in the place-value chart, one digit per place")
        t.wholes[n.ref] = c
        t.charts[n.ref] = [c[k] for k in range(len(c.value))]
    if n.ref not in t.places:
        t.places[n.ref] = t.step("pv.count_places", [t.wholes[n.ref]], f"count the places of {what}: {len(str(n.value))}")
    return t.places[n.ref]


# ------------------------------------------------------------------ addition and subtraction (4.NBT.4)
def _bring_down(t, cell, place):
    """A cell carried into the answer row unchanged."""
    if "#" in cell.ref:
        return t.step("copy", [cell], f"nothing to add in the {place}: bring the {cell.value} down")
    return cell


def column_add(t, a, b, wa="the first number", wb="the second number"):
    """Column addition. a, b: numbers (Refs) or charts. Returns the sum's chart (lowest place first)."""
    A, B = chart(t, a, wa), chart(t, b, wb)
    n = max(len(A), len(B))
    out, carry = [], None
    opts = (["carry", "no carry"], "the sum in this column is 10 or more")
    for k in range(n):
        place = PLACE[k]
        da = A[k] if k < len(A) else None
        db = B[k] if k < len(B) else None
        if da is not None and db is not None:
            s = t.step("add.fact", [da, db], f"add the {place}: {da.value} + {db.value}")
            added = True
        else:
            s, added = (da if da is not None else db), False
        if carry is not None:
            s = t.step("add.fact", [s, carry], f"and the 1 carried into the {place}: {s.value} + 1")
            added = True
        if not added:
            out.append(_bring_down(t, s, place))
            carry = None
            continue
        if s.value >= 10:
            t.step("add.decide_carry", [s], f"{s.value} is 10 or more: carry a ten to the {PLACE[k + 1]}", opts)
            out.append(t.step("pv.ones", [s], f"keep the {s.value % 10} in the {place}"))
            carry = t.step("pv.tens", [s], f"the ten of {s.value} goes to the {PLACE[k + 1]} as 1")
        else:
            t.step("add.decide_no_carry", [s], f"{s.value} is less than 10: it stays in the {place}", opts)
            out.append(s)
            carry = None
    if carry is not None:
        out.append(t.step("copy", [carry], f"write the carried 1 in the {PLACE[n]}"))
    return out


def column_sub(t, a, b, wa="the larger number", wb="the number taken away"):
    """Column subtraction with regrouping. Returns the difference's chart (lowest place first, all places kept)."""
    A, B = chart(t, a, wa), chart(t, b, wb)
    top = list(A)
    out = []
    opts = (["regroup", "no regroup"], "the top digit is smaller than the digit taken away")
    lopts = (["look further left", "take one here"], "the next place holds 0")
    for k in range(len(top)):
        place = PLACE[k]
        db = B[k] if k < len(B) else None
        if db is None:
            out.append(top[k] if "#" not in top[k].ref else t.step("copy", [top[k]], f"nothing to take from the {place}: bring the {top[k].value} down"))
            continue
        if top[k].value < db.value:
            t.step("sub.decide_regroup", [top[k], db], f"{top[k].value} is less than {db.value}, so take a ten from the next place", opts)
            j = k + 1
            while top[j].value == 0:
                t.step("sub.decide_look_further", [top[j]], f"the {PLACE[j]} hold 0: look further left", lopts)
                j += 1
            t.step("sub.decide_lend_here", [top[j]], f"the {PLACE[j]} hold {top[j].value}: take one here", lopts)
            top[j] = t.step("sub.lend", [top[j]], f"take one from the {PLACE[j]}: {top[j].value} becomes {top[j].value - 1}")
            for i in range(j - 1, k, -1):
                ten = t.step("pv.add_ten", [top[i]], f"that one is ten {PLACE[i]}: {top[i].value} becomes {top[i].value + 10}")
                top[i] = t.step("sub.lend", [ten], f"lend one of them on to the {PLACE[i - 1]}: {ten.value} becomes {ten.value - 1}")
            top[k] = t.step("pv.add_ten", [top[k]], f"the ten you took joins the {place}: {top[k].value} becomes {top[k].value + 10}")
        else:
            t.step("sub.decide_no_regroup", [top[k], db], f"{top[k].value} is at least {db.value}, so subtract the {place} as they are", opts)
        out.append(t.step("sub.fact", [top[k], db], f"subtract the {place}: {top[k].value} − {db.value}"))
    return out


def _add_fact(a, b):
    return min(a, b) <= 9 and max(a, b) <= 18 and a + b <= 19


def add_any(t, a, b, wa="the first number", wb="the second number"):
    if _add_fact(a.value, b.value):
        return t.step("add.fact", [a, b], f"{a.value} + {b.value}")
    return as_number(t, column_add(t, a, b, wa, wb), "the sum")


def sub_any(t, a, b, wa="the larger number", wb="the number taken away"):
    if a.value <= 19 and b.value <= 9 and a.value - b.value <= 9:
        return t.step("sub.fact", [a, b], f"{a.value} − {b.value}")
    return as_number(t, column_sub(t, a, b, wa, wb), "the difference")


def add_many(t, refs, what="the parts"):
    s = refs[0]
    for x in refs[1:]:
        s = add_any(t, s, x, "the total so far", f"the next of {what}")
    return s


# ------------------------------------------------------------------ multiplication: partial products (4.NBT.5)
def multiply(t, a, b, wa="the first factor", wb="the second factor"):
    """a × b by partial products: each place of one factor times each place of the other, then add."""
    if a.value <= 9 and b.value <= 9:
        return t.step("mul.fact", [a, b], f"{a.value} × {b.value}")
    if b.value > 9 and a.value <= 9:
        a, b, wa, wb = b, a, wb, wa
    ta = expanded(t, a, wa)
    tb = [(0, b, b)] if b.value <= 9 else expanded(t, b, wb)
    parts = []
    for ka, da, va in ta:
        for kb, db, vb in tb:
            p = t.step("mul.fact", [da, db], f"{va.value:,} × {vb.value:,}: first {da.value} × {db.value}")
            k = ka + kb
            if k:
                p = term(t, p, k, f"{da.value} × {db.value} = {p.value}, and these are {PLACE[k]}: {va.value:,} × {vb.value:,} = {p.value * 10 ** k:,}")
            parts.append(p)
    return add_many(t, parts, "the partial products") if len(parts) > 1 else parts[0]


# ------------------------------------------------------------------ division: partial quotients (4.NBT.6)
def divide(t, a, b, what="the number being divided"):
    """a ÷ b (b one digit), place by place from the highest: how many groups of b of each place's units
    fit, what they use up, what is left. Returns (quotient, remainder)."""
    if a.value < 10 * b.value:
        q = t.step("div.qdigit", [a, b], f"how many {b.value}s fit in {a.value}? {a.value // b.value}")
        used = t.step("mul.fact", [q, b], f"{q.value} groups of {b.value} use up {q.value * b.value}")
        return q, sub_any(t, a, used, "what there is", "what is used")
    R = chart(t, a, what)            # what is left, in the chart (lowest place first)
    qdigits = []
    opts = (["divide", "zero in this place"], "the number of these units is less than the divisor")
    for k in range(len(R) - 1, -1, -1):
        high = list(reversed(R[k:]))
        while len(high) > 1 and high[0].value == 0:
            high.pop(0)
        part = high[0] if len(high) == 1 else t.step("pv.count_units", high, f"what is left has {int(''.join(str(d.value) for d in high))} {PLACE[k]}")
        if part.value < b.value:
            t.step("div.decide_zero", [part, b], f"{part.value} {PLACE[k]} is less than {b.value}: no group of {b.value} {PLACE[k]}", opts)
            if qdigits:
                qdigits.append(t.step("div.qdigit", [part, b], f"so 0 in the {PLACE[k]} of the quotient"))
            continue
        t.step("div.decide_divide", [part, b], f"{part.value} {PLACE[k]} is at least {b.value}: make groups of {b.value}", opts)
        q = t.step("div.qdigit", [part, b], f"how many {b.value}s fit in {part.value}? {part.value // b.value}, so {part.value // b.value * 10 ** k:,} in each group")
        qdigits.append(q)
        used = t.step("mul.fact", [q, b], f"{q.value} × {b.value} = {q.value * b.value}")
        if k:
            used = term(t, used, k, f"{used.value} {PLACE[k]} are used up: {q.value * 10 ** k:,} × {b.value} = {used.value * 10 ** k:,}")
        R = column_sub(t, R, used, "what is left", "what is used")
    q = compose(t, qdigits, "the quotient: the groups from each place")
    return q, as_number(t, R, "what is left over")


def quotient(t, a, b, what="the number being divided"):
    """An exact quotient: a fact when it is one, otherwise by partial quotients."""
    if b.value <= 10 and a.value <= 10 * b.value and a.value % b.value == 0:
        return t.step("div.fact", [a, b], f"{a.value} ÷ {b.value}: {b.value} × {a.value // b.value} = {a.value}")
    q, r = divide(t, a, b, what)
    if r.value:
        raise ValueError(f"{a.value} ÷ {b.value} is not exact")
    return q


def divides(t, n, k, what="the number"):
    """Whether k divides n: a fact when n is in the facts, otherwise divide and look at what is left."""
    if 1 <= k.value <= 10 and n.value <= 10 * k.value:
        return t.step("test.divides", [n, k], f"is {n.value} in the {k.value}s facts? does {k.value} divide it with nothing left?")
    q, r = divide(t, n, k, what)
    return t.step("test.zero", [r], f"{r.value} left over: {'nothing left, so it divides' if r.value == 0 else 'it does not divide'}")


# ------------------------------------------------------------------ factors (4.OA.4)
def factor_pairs(t, n):
    """Factor pairs: 1 and n, then 2, 3, … each divided into n, until the number tried passes its quotient.
    Returns (factors smallest first, the booleans 'it divides' for the numbers tried after 1)."""
    first = t.step("fac.one", [n], f"1 is a factor of every number: 1 × {n.value} = {n.value}")
    lo, hi = [first[0]], ([first[1]] if n.value != 1 else [])
    tests = []
    K = first[0]
    opts = (["try it", "stop"], "the number tried is not more than its quotient")
    while True:
        K = t.step("cnt.next", [K], f"try the next number, {K.value + 1}")
        k = K.value
        q, r = divide(t, n, K, "the number")
        if k > q.value:
            t.step("fac.decide_stop", [K, q], f"{k} is more than the quotient {q.value}: any pair from here on was already found", opts)
            break
        t.step("fac.decide_try", [K, q], f"{k} is not more than the quotient {q.value}, so it could start a new pair", opts)
        d = t.step("test.zero", [r], f"{r.value} left over: {'so ' + str(k) + ' × ' + str(q.value) + ' = ' + str(n.value) if r.value == 0 else 'not a factor'}")
        tests.append(d)
        if d.value:
            lo.append(K)
            if q.value != k:
                hi.insert(0, q)
    return lo + hi, tests


# ------------------------------------------------------------------ comparing and rounding (4.NBT.2, 4.NBT.3)
def compare_big(t, a, b, wa="the first number", wb="the second number"):
    """Compare two whole numbers: first how many places, then place by place from the highest."""
    na, nb = count_places(t, a, wa), count_places(t, b, wb)
    A, B = chart(t, a, wa), chart(t, b, wb)
    rel = t.step("cmp.digits", [na, nb], f"{len(A)} places and {len(B)} places")
    opts = (["compare the next place", "settled"], "the digits compared so far are equal")
    if rel.value != "=":
        t.step("cmp.decide_settled", [rel], "the number with more places is the larger", opts)
        return rel
    t.step("cmp.decide_next_place", [rel], "the same number of places: compare from the highest place", opts)
    for k in reversed(range(len(A))):
        rel = t.step("cmp.digits", [A[k], B[k]], f"compare the {PLACE[k]}: {A[k].value} and {B[k].value}")
        if rel.value != "=" or k == 0:
            t.step("cmp.decide_settled", [rel], f"the {PLACE[k]} {'differ' if rel.value != '=' else 'are equal and no places are left'}, so that settles it", opts)
            return rel
        t.step("cmp.decide_next_place", [rel], f"the {PLACE[k]} are equal: go to the next place", opts)
    return rel


def round_to(t, n, unit, what="the number"):
    """Round n to the place of unit: decide from the next digit to the right, change the rounding digit
    (carrying a 10 on), zeros in the places after it."""
    N = chart(t, n, what)
    k = len(str(unit.value)) - 1
    d = N[k - 1]
    digits = list(N)
    opts = (["round up", "round down"], "the digit to the right of the rounding place is 5 or more")
    if d.value >= 5:
        t.step("rnd.decide_up", [d], f"the digit after the {PLACE[k]} is {d.value}, 5 or more: round up", opts)
        j = k
        while True:
            up = t.step("pv.digit_up", [digits[j]], f"one more in the {PLACE[j]}: {digits[j].value} becomes {digits[j].value + 1}")
            if up.value < 10:
                digits[j] = up
                break
            digits[j] = t.step("pv.ones", [up], f"10 {PLACE[j]}: write 0 in the {PLACE[j]}, the ten goes on to the {PLACE[j + 1]}")
            if j + 1 == len(digits):
                digits.append(t.step("pv.tens", [up], f"the ten becomes 1 in the new {PLACE[j + 1]} place"))
                break
            j += 1
    else:
        t.step("rnd.decide_down", [d], f"the digit after the {PLACE[k]} is {d.value}, less than 5: round down, the {PLACE[k]} stay", opts)
    for i in range(k):
        digits[i] = t.step("pv.zero_out", [N[i]], f"0 in the {PLACE[i]}")
    for i in range(k, len(digits)):
        if "#" in digits[i].ref:
            digits[i] = t.step("copy", [digits[i]], f"the {PLACE[i]} stay {digits[i].value}")
    return as_number(t, digits, "the rounded number")


# ------------------------------------------------------------------ fractions (4.NF.1, 4.NF.2)
def common_scale(t, a_n, a_d, c_n, c_d):
    """Two fractions over one denominator. Returns (num1, num2, den)."""
    opts = (["already the same", "scale one fraction", "use the product of the denominators"],
            "the denominators are equal, or one is a multiple of the other")
    if a_d.value == c_d.value:
        t.step("frac.decide_same", [a_d, c_d], f"both are {a_d.value}ths of the same whole: the parts are already the same size", opts)
        return a_n, c_n, a_d
    if c_d.value % a_d.value == 0 or a_d.value % c_d.value == 0:
        big, small = (c_d, a_d) if c_d.value % a_d.value == 0 else (a_d, c_d)
        t.step("frac.decide_scale_one", [a_d, c_d], f"{big.value} is a multiple of {small.value}: rewrite the fraction in {small.value}ths as {big.value}ths", opts)
        k = quotient(t, big, small)
        if big is c_d:
            return multiply(t, a_n, k, "the numerator", "the scale"), c_n, c_d
        return a_n, multiply(t, c_n, k, "the numerator", "the scale"), a_d
    t.step("frac.decide_scale_both", [a_d, c_d], f"neither {a_d.value} nor {c_d.value} is a multiple of the other: use {a_d.value} × {c_d.value}", opts)
    D = multiply(t, a_d, c_d, "the first denominator", "the second denominator")
    n1 = multiply(t, a_n, c_d, "the first numerator", "the second denominator")
    n2 = multiply(t, c_n, a_d, "the second numerator", "the first denominator")
    return n1, n2, D


def frac_compare(t, a_n, a_d, c_n, c_d):
    n1, n2, D = common_scale(t, a_n, a_d, c_n, c_d)
    return t.step("cmp.whole", [n1, n2], f"same-size parts, so compare how many: {n1.value} and {n2.value}")


def to_improper(t, w, n, d):
    a = multiply(t, w, d, "the wholes", "the parts in one whole")
    return add_any(t, a, n, "the parts in the wholes", "the extra parts")


def compare_mixed(t, x, y):
    """x, y: (whole, numerator, denominator) Refs. Compare the wholes first, then the fractions."""
    r = t.step("cmp.whole", [x[0], y[0]], f"compare the wholes: {x[0].value} and {y[0].value}")
    opts = (["compare the next place", "settled"], "the wholes are equal")
    if r.value != "=":
        t.step("cmp.decide_settled", [r], "the wholes differ, so that settles it", opts)
        return r
    t.step("cmp.decide_next_place", [r], "the wholes are equal: compare the fractions", opts)
    return frac_compare(t, x[1], x[2], y[1], y[2])


def mixed_add(t, w1, n1, w2, n2, d):
    w = add_any(t, w1, w2, "the first wholes", "the second wholes")
    n = add_any(t, n1, n2, "the first parts", "the second parts")
    opts = (["make a whole", "keep the fraction"], "the parts make at least one whole")
    if n.value >= d.value:
        t.step("mix.decide_make_whole", [n, d], f"{n.value} parts are at least {d.value}: they make another whole", opts)
        n = sub_any(t, n, d, "the parts", "one whole's parts")
        w = t.step("cnt.next", [w], f"one more whole: {w.value} + 1")
    else:
        t.step("mix.decide_keep", [n, d], f"{n.value} parts are less than a whole: keep them as a fraction", opts)
    return w, n


def mixed_sub(t, w1, n1, w2, n2, d):
    opts = (["trade a whole", "subtract as is"], "the first fraction's parts are fewer than the second's")
    if n1.value < n2.value:
        t.step("mix.decide_trade", [n1, n2], f"{n1.value} parts are fewer than {n2.value}: trade one whole for parts", opts)
        w1 = t.step("cnt.prev", [w1], f"one whole fewer: {w1.value} − 1")
        n1 = add_any(t, n1, d, "the parts", "one whole's parts")
    else:
        t.step("mix.decide_no_trade", [n1, n2], f"{n1.value} parts are enough to take {n2.value} away", opts)
    w = sub_any(t, w1, w2, "the wholes", "the wholes taken away")
    n = sub_any(t, n1, n2, "the parts", "the parts taken away")
    return w, n


def mixed_answer(t, w, n, d):
    if w.value == 0:
        return ans(t, [n, d], f"no wholes: {n.value}/{d.value}")
    return ans(t, [w, n, d], f"{w.value} {n.value}/{d.value}")


# ------------------------------------------------------------------ decimals (4.NF.5–7)
def read_dec(t, x):
    """A decimal read as a count of its last place's unit: '0.37' is 37 hundredths."""
    r = t.step("dec.read", [x], f"{x.value}: {P._dec_read(x.value)[0]} {'hundredths' if P._dec_read(x.value)[1] == 100 else 'tenths'}")
    return r[0], r[1]
