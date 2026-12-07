"""Host problems: the problem writer's scratch work for finding each skill's problems (P, "A skill's problems";
procedure/tasks.md row 6: "any tool may help the writer").

Every grade 4 skill is one step posed alone (dag.json), and every one of its problems is the step on
inputs written for it. Where those inputs come from is the writer's business; this tool supplies them in
the forms the steps take by running the taught methods (catalog.py, teacher.py) on host problems the
writer draws here, over the ranges below, and collecting every step the worked solutions take. Nothing
here is posed: a host is never shown to a player, and the problems the game poses are the ones written in
problems/<node>.json and looked at there.

    python3 tools/hosts.py        writes ../hosts/occurrences.json: per step type, its occurrences
                                  (inputs, result, and the page each was taken on)

The ranges are the writer's choice of what a grade 4 player works with (numbers to 1,000,000, column work
to six places, one-digit divisors and multipliers with two-by-two products, the denominators 2, 3, 4, 5, 6,
8, 10, 12 and 100, tenths and hundredths). They read no sampled problem and no source (procedure/tasks.md
row 6); the problems tool refuses any sampled problem by digest regardless.
"""
import json
import pathlib
import random
import sys
import traceback

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(HERE))
import catalog as C  # noqa: E402
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import construct as K  # noqa: E402

OUT = PROC / "hosts"      # scratch, not committed (.gitignore)
R = random.Random(20261207)
DENS = [2, 3, 4, 5, 6, 8, 10, 12]
OPS = ["<", ">", "="]


def ri(a, b):
    return R.randint(a, b)


def digits(k):
    """A k-digit whole number."""
    return ri(10 ** (k - 1), 10 ** k - 1)


def num(lo=2, hi=6):
    return digits(ri(lo, hi))


def frac(proper=True, dens=DENS):
    d = R.choice(dens)
    return ri(1, d - 1 if proper else 2 * d), d


def dec():
    """A decimal in tenths or hundredths, as the string displayed."""
    if R.random() < 0.5:
        n = ri(1, 99)
        w, f = divmod(n, 10)
        return f"{w}.{f}" if R.random() < 0.3 else f"0.{f}" if f else f"0.{ri(1, 9)}"
    n = ri(1, 199)
    w, f = divmod(n, 100)
    return f"{w}.{f:02d}"


def share_like(lo=10, hi=9999, divs=range(2, 10), exact=None):
    b = R.choice(list(divs))
    if exact:
        q = ri(max(1, lo // b), max(2, hi // b))
        return q * b, b
    return ri(lo, hi), b


def words_of(n):
    ones = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
    tens = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

    def u99(x):
        if x < 20:
            return ones[x]
        return tens[x // 10] + ("-" + ones[x % 10] if x % 10 else "")

    def u999(x):
        h, r = divmod(x, 100)
        out = []
        if h:
            out.append(ones[h] + " hundred")
        if r:
            out.append(u99(r))
        return " ".join(out)
    th, r = divmod(n, 1000)
    parts = []
    if th:
        parts.append(u999(th) + " thousand")
    if r:
        parts.append(u999(r))
    return " ".join(parts)


def mixed():
    d = R.choice(DENS)
    return ri(1, 9), ri(0, d - 1), d


# ---- one draw per family, in the family's givens (catalog.py's statement of each)
def _mixed_pair(sub=False):
    d = R.choice(DENS)
    w1, n1, w2, n2 = ri(1, 9), ri(0, d - 1), ri(0, 8), ri(0, d - 1)
    if sub:
        if (w1, n1) < (w2, n2):
            w1, n1, w2, n2 = w2, n2, w1, n1
        if (w1, n1) == (w2, n2):
            w1 += 1
    return dict(w1=w1, n1=n1, w2=w2, n2=n2, d=d)


def _model(d=None):
    d = d or R.choice(DENS)
    return [d, ri(0, d)]


def _figure():
    return R.choice([{"rays": 0, "endpoints": 1}, {"rays": 0, "endpoints": 0}, {"rays": 0, "endpoints": 2},
                     {"rays": 1, "endpoints": 1}, {"rays": 2, "common_endpoint": True}])


def _ordered_decs(k):
    out = set()
    while len(out) < k:
        out.add(dec())
    return list(out)


def _cards(k):
    return [ri(0, 9) for _ in range(k)]


DRAW = {
    "add_multi": lambda: dict(a=num(2, 6), b=num(2, 6)),
    "sub_multi": lambda: (lambda a: dict(a=a, b=ri(1, a)))(num(2, 6)),
    "add_missing": lambda: (lambda s: dict(a=ri(1, s - 1), s=s))(num(3, 6)),
    "mul_1digit": lambda: dict(a=num(2, 4), b=ri(2, 9)),
    "mul_2by2": lambda: dict(a=digits(2), b=digits(2)),
    "mul_area_model": lambda: dict(a=R.choice([digits(2), digits(3), digits(4)]), b=ri(2, 9)),
    "mul_tens_by_ones": lambda: dict(x=ri(1, 9) * R.choice([10, 100, 1000]), y=ri(2, 9)),
    "mul_test": lambda: (lambda a, b: dict(a=a, b=b, c=a * b + R.choice([0, 0, 10, -10, 1, 100])))(num(2, 3), ri(2, 9)),
    "div_1digit": lambda: (lambda a, b: dict(a=a, b=b))(*share_like(10, 9999)),
    "div_exact": lambda: (lambda a, b: dict(a=a, b=b))(*share_like(10, 9999, exact=True)),
    "div_word": lambda: (lambda a, b: dict(a=a, b=b))(*share_like(20, 999, exact=True)),
    "div_in_context": lambda: (lambda a, b: dict(a=a, b=b, leftover=R.choice(["must_fit", "drop"])))(*share_like(20, 999)),
    "round": lambda: dict(n=num(3, 6), unit=R.choice([10, 100, 1000, 10000, 100000])),
    "round_test": lambda: (lambda n, u: dict(n=n, unit=u, target=(n + u // 2) // u * u + R.choice([0, 0, u, -u])))(num(3, 6), R.choice([10, 100, 1000, 10000])),
    "expanded": lambda: dict(n=num(2, 6)),
    "compare_whole_test": lambda: dict(a=num(2, 6), op=R.choice(OPS), b=num(2, 6)),
    "order_whole": lambda: dict(zip("abcd", R.sample(range(100, 999999), 4))),
    "forms_compare": lambda: dict(a=num(3, 6), b=num(3, 6)),
    "digit_ratio": lambda: (lambda d, k1, k2: dict(a=d * 10 ** k1, b=d * 10 ** k2, digit=d))(ri(1, 9), ri(0, 2), ri(3, 5)),
    "digit_ratio_test": lambda: (lambda d, k1, k2: dict(a=d * 10 ** k1, b=d * 10 ** k2, digit=d, ratio=R.choice([10 ** (k2 - k1), 10 ** (k2 - k1 + 1)])))(ri(1, 9), ri(0, 2), ri(3, 5)),
    "regroup_units": lambda: (lambda f, to: dict(count=ri(1, 90), from_unit=f, to_unit=to))(*R.choice([(1000, 10), (1000, 100), (100, 10), (10, 100), (10, 1000)])),
    "from_units": lambda: dict(c1=ri(1, 99), u1=1000, c2=ri(1, 9), u2=10),
    "factors": lambda: dict(n=ri(2, 100)),
    "factors_story": lambda: dict(n=ri(6, 60)),
    "factor_test": lambda: dict(n=ri(2, 100), k=ri(2, 12)),
    "multiple_factor_test": lambda: dict(m=ri(2, 60), of=ri(2, 9), b=ri(10, 100), factor=R.random() < 0.5),
    "multiple_with_factor_test": lambda: dict(m=ri(2, 100), of=ri(2, 9), k=ri(2, 9)),
    "prime_test": lambda: dict(n=ri(2, 100)),
    "equiv_numerator": lambda: (lambda n, d, k: dict(a_n=n, a_d=d, D=d * k))(*frac(), ri(2, 5)),
    "equiv_denominator": lambda: (lambda n, d, k: dict(a_n=n, a_d=d, c_n=n * k))(*frac(), ri(2, 5)),
    "equiv_numerator_model": lambda: (lambda n, d, k: dict(a_n=n, a_d=d, model=[d * k, 0]) if d * k <= 12 else None)(*frac(dens=[2, 3, 4, 6]), ri(2, 4)),
    "equiv_test_model": lambda: (lambda n, d, k: dict(a_n=n, a_d=d, model=[d * k, n * k + R.choice([0, 0, 1, -1])]) if d * k <= 12 and 0 <= n * k + 1 <= d * k else None)(*frac(dens=[2, 3, 4, 6]), ri(1, 3)),
    "equiv_test": lambda: (lambda n, d, k: dict(a_n=n, a_d=d, c_n=n * k + R.choice([0, 0, 1]), c_d=d * k))(*frac(), ri(2, 5)),
    "frac_compare_model": lambda: (lambda d: dict(models=[_model(d), _model(d)]))(R.choice(DENS)),
    "fracs_from_models": lambda: (lambda d: dict(models=[_model(d), _model(R.choice(DENS))]))(R.choice(DENS)),
    "frac_compare_test": lambda: (lambda a, c: dict(a_n=a[0], a_d=a[1], op=R.choice(OPS), c_n=c[0], c_d=c[1]))(frac(), frac()),
    "frac_compare_half": lambda: (lambda a, c: dict(a_n=a[0], a_d=a[1], c_n=c[0], c_d=c[1]))(frac(), frac()),
    "between_test": lambda: dict(lo=list(mixed()), mid=list(mixed()), hi=list(mixed())),
    "frac_add_like": lambda: (lambda d: dict(nums=[ri(1, d - 1) for _ in range(ri(2, 3))], d=d))(R.choice(DENS)),
    "frac_sub_like": lambda: (lambda d: (lambda a, c: dict(models=[[d, max(a, c)], [d, min(a, c)]]))(ri(1, d), ri(0, d)))(R.choice(DENS)),
    "frac_add_equation": lambda: (lambda d: (lambda a: dict(nums=[a, ri(d - a + 1, d - 1) if d - a + 1 <= d - 1 else d - 1], d=d))(ri(2, d - 1)))(R.choice([3, 4, 5, 6, 8, 10, 12])),
    "frac_from_whole_story": lambda: (lambda d: (lambda a: dict(nums=[a, ri(1, d - a - 1)], d=d) if d - a - 1 >= 1 else None)(ri(1, d - 2)))(R.choice([4, 5, 6, 8, 10, 12])),
    "frac_from_whole": lambda: (lambda d: (lambda a: dict(nums=[a], d=d))(ri(1, d - 1)))(R.choice(DENS)),
    "frac_sum_test": lambda: (lambda d: (lambda ns: dict(nums=ns, d=d, t_n=sum(ns) + R.choice([0, 0, 1])))([ri(1, d - 1) for _ in range(ri(2, 3))]))(R.choice(DENS)),
    "mixed_add_sub": lambda: (lambda d: (lambda w1, n1, w2, n2: (lambda tot: (lambda w3, n3: dict(w1=w1, n1=n1, w2=w2, n2=n2, w3=w3, n3=n3, d=d) if (w3 * d + n3) < tot else None)(ri(0, w1 + w2), ri(0, d - 1)))((w1 + w2) * d + n1 + n2))(ri(1, 6), ri(0, d - 1), ri(1, 6), ri(0, d - 1)))(R.choice(DENS)),
    "mixed_sub": lambda: _mixed_pair(True),
    "mixed_missing": lambda: (lambda g: {**g, "w1": g["w2"], "n1": g["n2"], "w2": g["w1"], "n2": g["n1"]})(_mixed_pair(True)),
    "mixed_missing_eq": lambda: (lambda g: {**g, "w1": g["w2"], "n1": g["n2"], "w2": g["w1"], "n2": g["n1"]})(_mixed_pair(True)),
    "to_whole": lambda: (lambda d: dict(n=ri(1, d - 1), d=d))(R.choice(DENS)),
    "mixed_from_model": lambda: (lambda d, w: dict(shapes=[[d, d]] * w + [[d, ri(1, d - 1)]]))(R.choice([2, 3, 4, 6, 8]), ri(1, 3)),
    "whole_times": lambda: (lambda n, d: dict(k=ri(2, 9), a_n=n, a_d=d))(*frac()),
    "whole_times_mixed": lambda: (lambda n, d: dict(k=ri(2, 9), a_n=n, a_d=d) if ri(2, 9) * n > d else None)(*frac()),
    "whole_times_story": lambda: (lambda n, d: dict(k=ri(2, 9), a_n=n, a_d=d))(*frac()),
    "whole_times_test": lambda: (lambda n, d, k: dict(k=k, a_n=n, a_d=d, m=R.choice([1, k]), c_n=n * R.choice([k, 1]) + R.choice([0, 1]), c_d=d))(*frac(), ri(2, 6)),
    "more_than_one": lambda: (lambda n, d: dict(k=ri(2, 9), a_n=n, a_d=d))(*frac()),
    "model_product": lambda: (lambda d, k: (lambda s: dict(shapes=[[d, s]] * k))(ri(1, d - 1)))(R.choice([2, 3, 4, 5, 6, 8]), ri(2, 5)),
    "model_product_test": lambda: (lambda d, k: (lambda s: dict(k=k + R.choice([0, 0, 1]), a_n=s + R.choice([0, 1]), a_d=d, shapes=[[d, s]] * k))(ri(1, d - 2)))(R.choice([3, 4, 5, 6, 8]), ri(2, 5)),
    "frac_from_model": lambda: (lambda d, k: dict(shapes=[[d, ri(0, d)] for _ in range(k)]))(R.choice([2, 3, 4, 5, 6, 8]), ri(2, 3)),
    "sum_times": lambda: (lambda d: dict(nums=[ri(1, d - 1), ri(1, d - 1)], d=d, days=ri(2, 7)))(R.choice([2, 3, 4, 5, 6, 8, 10])),
    "mixed_sum_test": lambda: (lambda d: (lambda ns: dict(wholes=ri(0, 3), nums=ns, d=d, t_w=ri(0, 5), t_n=ri(0, d - 1)))([ri(1, d) for _ in range(ri(2, 3))]))(R.choice(DENS)),
    "th_expr": lambda: dict(a=ri(1, 9), b=ri(1, 99)),
    "th_expr_model": lambda: dict(models=[[10, ri(1, 9)], [100, ri(1, 99)]]),
    "th_missing": lambda: (lambda a, b: dict(b=b, t=10 * a + b))(ri(1, 9), ri(1, 9)),
    "decimal_write": lambda: (lambda d: dict(n=ri(1, d - 1) if R.random() < 0.8 else ri(d + 1, 2 * d - 1), d=d))(R.choice([10, 100])),
    "decimal_test": lambda: (lambda d: (lambda n: dict(x=(f"{n // 10}.{n % 10}" if d == 10 else f"{n // 100}.{n % 100:02d}"), n=n + R.choice([0, 0, 1]) * (1 if d == 10 else 10), d=d if R.random() < 0.6 else (100 if d == 10 else 10)))(ri(1, d - 1)))(R.choice([10, 100])),
    "dec_compare": lambda: dict(x=dec(), y=dec()),
    "dec_compare_test": lambda: dict(x=dec(), op=R.choice(OPS), y=dec()),
    "dec_plot": None,
    "frac_plot": lambda: (lambda d, k: dict(n=ri(1, d - 1), d=d, line={"intervals": d * k}))(R.choice([2, 3, 4, 5, 6, 8, 10]), R.choice([1, 1, 2])),
    "dec_between": lambda: (lambda a, b: dict(x=a, y=b))(*sorted(_ordered_decs(2), key=float)),
    "dec_less_model": lambda: dict(model=R.choice([[10, ri(2, 10)], [100, ri(2, 100)]])),
    "dec_closest": lambda: dict(x=dec(), cands=_ordered_decs(ri(3, 4))),
    "convert": lambda: (lambda f, to: dict(q=ri(2, 99), **{"from": f, "to": to}))(*R.choice([("L", "mL"), ("kg", "g"), ("km", "m"), ("m", "cm"), ("cm", "mm"), ("h", "min"), ("min", "s"), ("ft", "in"), ("yd", "ft"), ("lb", "oz")])),
    "convert_compound": lambda: (lambda f, to: dict(q=ri(1, 9), extra=ri(1, 59), **{"from": f, "to": to}))(*R.choice([("h", "min"), ("min", "s")])),
    "between_units": lambda: (lambda q: dict(q=q, low=ri(100, q * 1000 - 100)))(ri(1, 9)),
    "order_units": lambda: dict(units=R.sample(["mm", "cm", "m", "km"], ri(3, 4))),
    "rect_area_units": lambda: dict(l=ri(2, 12), w=ri(2, 12), unit=R.choice(["cm", "m", "in", "ft", "yd"])),
    "rect_perimeter_units": lambda: dict(l=ri(2, 30), w=ri(2, 30), unit=R.choice(["cm", "m", "in", "ft", "yd"])),
    "area_perimeter": lambda: dict(l=ri(2, 12), w=ri(2, 12)),
    "side_from_area": lambda: (lambda l, w: dict(A=l * w, l=l))(ri(2, 12), ri(2, 12)),
    "square_side": lambda: dict(P=4 * ri(2, 25)),
    "larger_perimeter": lambda: (lambda s1, o1, sq: dict(A1=s1 * o1, s1=s1, A2=sq * sq))(ri(2, 10), ri(2, 10), ri(2, 10)),
    "other_rectangle": lambda: (lambda l, w: dict(A=l * w, l=l))(ri(2, 10), ri(2, 10)),
    "angle_missing": lambda: (lambda whole: (lambda k: dict(whole=whole, known=k) if sum(k) < whole else None)([ri(10, whole // 2) for _ in range(ri(1, 2))]))(ri(40, 180)),
    "angle_equation": lambda: (lambda whole: dict(whole=whole, known=[ri(5, whole - 5)], letter=R.choice("xyna")))(ri(30, 180)),
    "angle_equation_solve": lambda: (lambda whole: dict(whole=whole, known=[ri(5, whole - 5)], letter=R.choice("xyna")))(ri(30, 180)),
    "angle_equation_straight": lambda: dict(known=[ri(10, 170)], letter=R.choice("xyna")),
    "angle_sum": lambda: dict(parts=[ri(5, 90) for _ in range(ri(2, 3))]),
    "angle_measure": lambda: (lambda a: dict(base=R.choice(["right", "left"]), ray=[a, 180 - a]))(ri(5, 175)),
    "circle_fraction": lambda: dict(deg=ri(1, 359)),
    "turn_degrees": lambda: (lambda d: dict(n=ri(1, d - 1), d=d))(R.choice([2, 3, 4, 5, 6, 8, 10, 12])),
    "circle_degrees": lambda: dict(),
    "count_degrees": lambda: dict(n=ri(1, 180)),
    "straight_test": lambda: (lambda a: dict(figure=[a, (a + R.choice([180, 180, 90, 120])) % 360]))(ri(0, 359)),
    "name_figure": lambda: dict(figure=_figure()),
    "mul_then_div": lambda: (lambda c, k: (lambda a: dict(a=a, b=c * k // __import__("math").gcd(a, c * k) if False else None))(ri(2, 9)))(ri(2, 9), ri(2, 9)),
    "equations_mul_div": None,
    "mul_then_add": lambda: dict(n=ri(2, 9), p1=ri(2, 20), p2=ri(2, 20)),
    "mul_then_group": lambda: dict(rows=ri(2, 12), per_row=ri(2, 12), size=ri(2, 9), leftover=R.choice(["must_fit", "drop"])),
    "sub_then_div": lambda: (lambda tot: dict(total=tot, used=ri(1, tot - 10), size=ri(2, 9), leftover=R.choice(["must_fit", "drop"])))(ri(30, 999)),
    "equation_div": lambda: (lambda e, k: dict(total=e * k, each=e, letter=R.choice("xyna")))(ri(2, 12), ri(2, 12)),
    "estimate_total": lambda: dict(nums=[ri(100, 999) for _ in range(ri(2, 3))], unit=100),
    "closest_left": lambda: (lambda goal: (lambda d1, d2: (lambda left: dict(goal=goal, done1=d1, done2=d2, cands=sorted({left + R.choice([-30, -10, 0, 5, 20, 40]) for _ in range(5)})[:4])) (goal - d1 - d2) if goal - d1 - d2 > 50 else None)(ri(50, goal // 3), ri(50, goal // 3)))(ri(300, 1000)),
    "from_words": lambda: dict(words=words_of(num(2, 6))),
    "words_compare_test": lambda: (lambda n: dict(words=words_of(n), op=R.choice(OPS), b=n + R.choice([0, 1, -1, 10, 1000, -100])))(num(3, 6)),
    "expanded_words_test": lambda: (lambda n: (lambda cs: dict(coefs=[c for c, u in cs], units=[u for c, u in cs], words=words_of(n + R.choice([0, 0, 10, 100]))))([(int(ch), 10 ** (len(str(n)) - 1 - i)) for i, ch in enumerate(str(n)) if ch != "0"]))(num(3, 6)),
    "scale_read": lambda: (lambda k: dict(scale={"intervals": k, "level": ri(1, k)}, label=k * R.choice([1, 2, 5, 10, 25, 50, 100])))(ri(2, 10)),
    "round_cards": None,
    "div_place_test": lambda: (lambda d, b, k: dict(a=d * b * 10 ** k, b=b, c=d * 10 ** k * R.choice([1, 1, 10])))(ri(2, 9), ri(2, 9), ri(1, 3)),
    "compare_whole": lambda: dict(a=num(2, 6), b=num(2, 6)),
    "compare_sum_group": lambda: dict(a=ri(2, 40), k=ri(2, 5), size=ri(2, 9)),
    "add_then_div": lambda: dict(a=ri(10, 400), b=ri(10, 400), size=ri(2, 9), leftover=R.choice(["must_fit", "drop"])),
    "add_sub_story": lambda: (lambda ns: dict(nums=ns, used=ri(1, sum(ns) - 1)))([num(2, 4) for _ in range(3)]),
    "to_improper": lambda: (lambda d: dict(w=ri(1, 9), n=ri(1, d - 1), d=d))(R.choice(DENS)),
    "to_mixed": lambda: (lambda d: dict(n=ri(d + 1, 5 * d), d=d))(R.choice(DENS)),
    "mixed_add": lambda: _mixed_pair(),
    "mixed_add_story": lambda: _mixed_pair(),
    "hours_fraction": lambda: (lambda d: dict(w=ri(0, 5), n=ri(1, d - 1), d=d))(R.choice([2, 3, 4, 5, 6, 10, 12])),
    "order_lengths": lambda: dict(qs=[ri(1, 40) for _ in range(3)], units=R.sample(["in", "ft", "yd"], 3)),
    "dec_order": lambda: dict(xs=_ordered_decs(ri(3, 4))),
    "order_fractions": lambda: dict(f1=list(frac()), f2=list(frac()), f3=list(frac())),
    "from_expanded": lambda: (lambda n: dict(terms=[int(ch) * 10 ** (len(str(n)) - 1 - i) for i, ch in enumerate(str(n)) if ch != "0"]))(num(3, 6)),
    "whole_times_missing": lambda: (lambda d, k, a: dict(a_n=a, d=d, m=1, c_n=a * k))(R.choice(DENS), ri(2, 6), ri(1, 3)),
    "equation_product": lambda: dict(k=ri(2, 9), each=ri(2, 12), letter=R.choice("xyna")),
    "whole_minus_times": lambda: (lambda n, d: (lambda k: dict(whole=ri(k * n // d + 1, k * n // d + 4), a_n=n, a_d=d, k=k))(ri(2, 9)))(*frac()),
}


def _mul_then_div():
    c = ri(2, 9)
    a, b = ri(2, 12), ri(2, 12)
    while (a * b) % c:
        a, b = ri(2, 12), ri(2, 12)
    return dict(a=a, b=b, c=c)


def _dec_plot():
    d = R.choice([10, 100])
    if d == 10:
        s = ri(0, 8)
        k = ri(2, 10 - s)
        x = ri(s + 1, s + k - 1) if k > 1 else s + 1
        f = lambda v: "0" if v == 0 else f"{v // 10}.{v % 10}" if v >= 10 else f"0.{v}"
        return dict(x=f(x), start=f(s), end=f(s + k), line={"intervals": k})
    s = ri(0, 9) * 10
    k = R.choice([2, 5, 10])
    span = 10
    x = ri(s + 1, s + span - 1)
    f = lambda v: "0" if v == 0 else f"0.{v:02d}".rstrip("0") if v % 10 == 0 else f"0.{v:02d}"
    return dict(x=f"0.{x:02d}", start=f(s), end=f(s + span) if s + span < 100 else "1", line={"intervals": k if span % k == 0 else 10})


def _round_cards():
    if R.random() < 0.15:
        # the cards make fewer places than the greatest number that rounds to the target: 3 cards, all
        # making numbers from 950, rounding to 1,000 at the nearest hundred
        cards = [9, ri(5, 9), ri(0, 9)]
        R.shuffle(cards)
        cards = sorted(cards, reverse=True) if cards[0] != 9 else cards
        return dict(cards=cards, target=1000, unit=100, want=R.choice(["greatest", "least", "any"]))
    k = ri(3, 4)
    cards = R.sample(range(10), k)
    if cards[0] == 0:
        cards[0] = ri(1, 9)
    import itertools
    unit = R.choice([10, 100, 1000][: k - 1])
    nums = [int("".join(map(str, q))) for q in itertools.permutations(cards) if q[0]]
    n = R.choice(nums)
    return dict(cards=cards, target=(n + unit // 2) // unit * unit, unit=unit, want=R.choice(["greatest", "least", "any"]))


DRAW["mul_then_div"] = _mul_then_div
DRAW["equations_mul_div"] = lambda: {**_mul_then_div(), "letter": R.choice("xyna")}
DRAW["dec_plot"] = _dec_plot
DRAW["round_cards"] = _round_cards


def run(n_per=60):
    occ, fails, done, hosts, where = {}, {}, {}, [], {}
    for fid, cls in sorted(C.FAMILIES.items()):
        draw = DRAW.get(fid)
        if draw is None:
            fails[fid] = ["no draw"]
            continue
        ok, tries, seen = 0, 0, set()
        while ok < n_per and tries < n_per * 8:
            tries += 1
            try:
                g = draw()
            except Exception as e:
                fails.setdefault(fid, []).append(f"draw: {e!r}")
                continue
            if g is None:
                continue
            k = json.dumps(g, sort_keys=True)
            if k in seen:
                continue
            seen.add(k)
            try:
                full = cls.finish(g)
                runs = cls.solve_all(full)
            except Exception as e:
                fails.setdefault(fid, []).append(f"{json.dumps(g)[:120]}: {type(e).__name__}: {e}"[:300])
                continue
            ok += 1
            hosts.append({"family": fid, "givens": g})
            for method, t in runs:
                nth = {}
                for i, s_ in enumerate(t.steps):
                    for key in K.aux_keys(s_):
                        where.setdefault(key, []).append({"host": len(hosts) - 1, "method": method, "at": nth.get(key, 0)})
                        nth[key] = nth.get(key, 0) + 1
                res = {s["id"]: s["result"] for s in t.steps}
                for s in t.steps:
                    vals = []
                    for ref in s["inputs"]:
                        r, _, comp = ref.partition("#")
                        kind, _, name = r.partition(":")
                        if kind == "place":
                            vals.append(int(name))
                            continue
                        v = t.givens[name] if kind == "given" else res[name]
                        vals.append(v[int(comp)] if comp else v)
                    occ.setdefault(s["rule"], []).append({"inputs": vals, "result": s["result"], "family": fid,
                                                         "method": method, "step": s["id"],
                                                         **({"aux": s["aux"]} if "aux" in s else {}),
                                                         **({k_: s[k_] for k_ in ("options", "feature") if k_ in s})})
        done[fid] = ok
    return occ, fails, done, hosts, where


if __name__ == "__main__":
    occ, fails, done, hosts, where = run(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
    OUT.mkdir(exist_ok=True)
    (OUT / "occurrences.json").write_text(json.dumps(occ, ensure_ascii=False, default=str) + "\n")
    (OUT / "hosts.json").write_text(json.dumps(hosts, ensure_ascii=False, default=str) + "\n")
    (OUT / "where.json").write_text(json.dumps(where, ensure_ascii=False) + "\n")
    for f, n in sorted(done.items()):
        if n < 10:
            print(f"{f}: {n} hosts", (fails.get(f) or [""])[:2])
    for f in sorted(set(fails) - set(done)):
        print(f"{f}: {fails[f][:2]}")
    print(f"{sum(done.values())} hosts; {len(occ)} step types")
