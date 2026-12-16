"""Eureka Math grade 4, Module 3: Multi-Digit Multiplication and Division (Teacher Edition, 2015), Lessons 20-38 and
the End-of-Module Assessment (Lessons 1-19 are in m3a.py). See __init__.py for how each problem is written."""
from forms import form
from eureka4 import make

W = make(3)

form("area_model_divide", "an area diagram: a rectangle with one side w, its area split into parts of the given areas "
     "and an area left over that makes no part (0 if none); the other side's parts are labelled with their lengths, or "
     "not (lengths None)",
     "the other side of each part and of the whole rectangle")

form("all_claim_test", "a statement that every whole number of some kind (in a range, if one is given) has a "
     "property", "whether it is true, and a number that shows it false if not")
form("factor_regroup", "a whole number n = a × q (a may be left for the learner to find: None), and a factor d of a",
     "n written as c × (d × q) with a = c × d, showing c and d are factors of n too")
form("multiple_ones_digits", "a whole number k", "every digit the ones place of a multiple of k can have")
form("primes_upto", "a limit n", "every prime number from 1 to n")
form("groups_rescale", "the total t of n equal groups, and a count m", "the total of m such groups")
form("two_kinds_from_parts", "a total count T of parts, each item having p parts, and items of two kinds, one kind k "
     "times as many as the other", "how many items of the fewer kind")
form("digit_for_no_remainder", "a whole number n, a place in it and a divisor b",
     "the digits that place could hold so that b divides n with no remainder")
form("share_left_over", "a total t shared equally into k groups, as many as possible in each", "how many are left over")
form("share_then_take", "a total t shared equally into n groups, as many as possible in each, and a count m",
     "the total in m of the groups, and how many are left over")
form("groups_area_expression", "k equal rectangles, each r by c, joined along their sides of length c",
     "an area model of them and an expression for the total area")
form("partial_products_check", "a product a × b and a worked solution of it: the partial products written and their sum",
     "whether the solution is right, and which partial products are wrong and why")
form("greatest_multiple_below", "a whole number k and a bound n", "the greatest multiple of k less than n")
form("share_of_groups", "g groups of size x, shared equally among k", "how many each gets")
form("ordered_factor_pairs", "a whole number n", "every ordered pair of whole numbers whose product is n")

UNITS = ["ones", "tens", "hundreds", "thousands", "ten thousands"]


def ld(a, b):
    """The long division of a by b as the edition writes it: from the first partial dividend at least b, each step's
    quotient digit, the product subtracted and what is left, then the next digit brought down."""
    ds = [int(c) for c in str(a)]
    n, i, part = len(ds), 0, ds[0]
    while part < b and i < n - 1:
        i += 1
        part = part * 10 + ds[i]
    steps, q = [], ""
    while True:
        d = part // b
        q += str(d)
        steps.append(f"{part} {UNITS[n - 1 - i]}: {d} written, {d * b} subtracted, {part - d * b} left")
        part -= d * b
        i += 1
        if i == n:
            break
        part = part * 10 + ds[i]
    r = f" R{part}" if part else ""
    return f"long division {a:,} ÷ {b}: " + "; ".join(steps) + f"; quotient {int(q):,}{r}"


def disks(a, b):
    """Place value disks for a, shared into b equal groups one unit at a time from the largest, as the edition draws
    them: units left over are changed for 10 of the next smaller unit each."""
    ds = [int(c) for c in str(a)]
    n = len(ds)
    lines = [f"{a:,} drawn as disks: " + ", ".join(cu(d, UNITS[n - 1 - i]) for i, d in enumerate(ds)),
             f"{b} groups drawn below"]
    left, got = 0, []
    for i, d in enumerate(ds):
        u = UNITS[n - 1 - i]
        total = left * 10 + d
        if left:
            lines.append(f"{cu(left, UNITS[n - i])} changed for {left * 10} {u}: {cu(total, u)}")
        q, left = divmod(total, b)
        if q:
            lines.append(f"{cu(total, u)} shared into {b} groups: {cu(q, u)} in each" + (f", {left} left" if left else ""))
            got.append(cu(q, u))
        elif total:
            lines.append(f"{cu(total, u)}: too few to share into {b} groups")
    lines.append("each group: " + ", ".join(got) + f" = {a // b:,}" + (f", {left} left over" if left else ""))
    return lines


def chk(a, b):
    """The check by multiplying (and adding the remainder) that the edition writes after a division."""
    q, r = divmod(a, b)
    return f"check: {q:,} × {b} = {q * b:,}" + (f"; {q * b:,} + {r} = {a:,}" if r else "")


def tens_area(a, b):
    """The edition's area model for a multiple of ten a times a two-digit b: b split into tens and ones, each part's
    area written as a product, in unit form and as a number."""
    k, t, o = a // 10, b // 10, b % 10
    return (f"area model: side {a}, other side {t * 10} + {o}; {a} × {t * 10}: {k} tens × {t} tens = {k * t} hundreds "
            f"= {a * t * 10:,}; {a} × {o}: {k} tens × {o} = {k * o} tens = {a * o:,}")


def tens_vertical(a, b):
    """The vertical record of a multiple of ten a times a two-digit b: the ones' partial product, then the tens'."""
    return f"vertically: {b} × {a}; partial products {a * (b % 10):,} and {a * (b // 10) * 10:,}; sum {a * b:,}"


def four_area(a, b):
    """The edition's area model for two-digit a times two-digit b: a's tens and ones down the side, b's across."""
    at, ao, bt, bo = a // 10 * 10, a % 10, b // 10 * 10, b % 10
    return (f"area model: side {ao} + {at} (ones row on top), other side {bt} + {bo}; parts {ao} × {bt} = {ao * bt}, "
            f"{ao} × {bo} = {ao * bo}, {at} × {bt} = {at * bt:,}, {at} × {bo} = {at * bo}")


def four_vertical(a, b):
    """Four partial products recorded vertically for a × b, as the edition orders them: ones by ones, ones by tens,
    tens by ones, tens by tens."""
    at, ao, bt, bo = a // 10 * 10, a % 10, b // 10 * 10, b % 10
    pp = [ao * bo, ao * bt, at * bo, at * bt]
    return (f"vertically: {b} × {a}; partial products " + ", ".join(f"{x:,}" for x in pp) + f"; sum {sum(pp):,}")


def two_vertical(a, b):
    """Two partial products recorded vertically for a × b: a's ones times b, then a's tens times b, each worked aside."""
    ao, at = a % 10, a // 10 * 10
    bo, bt = b % 10, b // 10 * 10
    return [f"vertically: {b} × {a}",
            f"{ao} × {b} = {ao * b:,} (worked aside: {b} × {ao})",
            f"{at} × {b} = {at * b:,} (worked aside: {b} × {at}, partial products {at * bo:,} and {at * bt:,})",
            f"{ao * b:,} + {at * b:,} = {a * b:,}"]


def std_mult(a, b):
    """The standard algorithm for a × b (a two-digit, written below b): each partial product found digit by digit
    with the regrouped units written and crossed off, then the sum."""
    ao, at = a % 10, a // 10
    bo, bt = b % 10, b // 10
    lines = [f"vertically: {b} × {a}"]
    for d, low, high in [(ao, "ones", "tens"), (at, "tens", "hundreds")]:
        p1 = d * bo
        c = p1 // 10
        p2 = d * bt + c
        name = "ones" if low == "ones" else "tens"
        step = f"{d} {name} × {bo} ones = {p1} {low}" + (f": {c} written small in the {high} place" if c else "")
        step += f"; {d} {name} × {bt} tens = {d * bt} {high}" + (f", plus the {c} regrouped = {p2} {high}, the small "
                                                                 f"{c} crossed off" if c else "")
        lines.append(step + f"; partial product {d * b * (1 if low == 'ones' else 10):,}")
    lines.append(f"{ao * b:,} + {at * 10 * b:,} = {a * b:,}")
    return lines


def cu(k, unit):
    """A count of a unit: 1 hundred, 3 hundreds."""
    return f"{k} {unit[:-1] if k == 1 else unit}"


# ------------------------------------------------------------------ Lesson 20 (TE pp. 281-292)
W("M3 L20 AP a", "area_model_divide", kind="solved", side=4, areas=[40, 8], left=0, lengths=None, solution=[
    "(40 ÷ 4) + (8 ÷ 4)",
    "10 + 2 = 12",
    "12"])
W("M3 L20 AP b", "area_model_divide", kind="solved", side=4, areas=[80, 16], left=0, lengths=None, solution=[
    "(80 ÷ 4) + (16 ÷ 4)",
    "20 + 4 = 24",
    "24"])
W("M3 L20 CD P1", "quotient", a=48, b=4, solution=[
    "a rectangle of area 48 with side 4, its other side 12 unknown",
    "the same area drawn split into rectangles of area 40 and 8, side 4",
    "number bond: 48 is 40 and 8",
    "(40 ÷ 4) + (8 ÷ 4) = 10 + 2 = 12",
    "48 ÷ 4 = 12: the unknown side is 12"])
W("M3 L20 CD P1 20 20 8", "quotient", a=48, b=4, solution=[
    "the rectangle of area 48, side 4, split into areas 20, 20 and 8; lengths 5, 5, 2",
    "number bond: 48 is 20, 20 and 8",
    "(20 ÷ 4) + (20 ÷ 4) + (8 ÷ 4) = 5 + 5 + 2 = 12"])
W("M3 L20 CD P2", "quotient", a=96, b=4, solution=[
    "a rectangle of area 96 with side 4, the other side unknown",
    "the same area drawn split into rectangles of area 80 and 16, side 4",
    "number bond: 96 is 80 and 16",
    "(80 ÷ 4) + (16 ÷ 4) = 20 + 4 = 24"])
W("M3 L20 CD P2 40 40 16", "quotient", a=96, b=4, solution=[
    "number bond: 96 is 40, 40 and 16",
    "(40 ÷ 4) + (40 ÷ 4) + (16 ÷ 4) = 10 + 10 + 4 = 24"])
W("M3 L20 CD P3", "quotient", a=96, b=4, solution=[
    "a rectangle with side 4; 96 ÷ 4 written in long division form",
    "4 × ? tens is as close as possible to 9 tens: 2 tens; 2 written in the tens place and 2 tens labelled on the "
    "length",
    "4 × 2 tens = 8 tens: 8 written below the 9 tens; 80 square units written in the rectangle",
    "9 tens − 8 tens = 1 ten remains",
    "1 ten and 6 ones make 16 ones: 16 square units left to divide",
    "4 × ? ones is as close as possible to 16: 4 ones; 4 ones labelled on the length, 16 square units in the "
    "rectangle",
    "16 − 16 = 0: no area left to divide",
    "the quotient 24 is the unknown side length",
    "(80 ÷ 4) + (16 ÷ 4) = 20 + 4 = 24"])
W("M3 L20 PS 1b", "area_model_divide", kind="solved", side=4, areas=[40, 32], left=0, lengths=[10, 8], solution=[
    "number bond: 72 is 40 and 32",
    "(40 ÷ 4) + (32 ÷ 4)",
    "= 10 + 8",
    "= 18"])
W("M3 L20 PS 2", "quotient", kind="solved", a=45, b=3, solution=[
    "area model: side 3, length 10 + 5, parts 30 and 15",
    "number bond: 45 is 30 and 15",
    "(30 ÷ 3) + (15 ÷ 3)",
    "= 10 + 5",
    "= 15"])
W("M3 L20 PS 3", "quotient", kind="solved", a=64, b=4, solution=[
    "area model: side 4, length 10 + 6, parts 40 and 24",
    "number bond: 64 is 40 and 24",
    "(40 ÷ 4) + (24 ÷ 4) = 10 + 6 = 16",
    "long division: 4 into 64; 1 written, 4 subtracted; 24 brought down; 6 written, 24 subtracted, 0 left; quotient "
    "16"])
W("M3 L20 PS 4", "quotient", kind="solved", a=92, b=4, solution=[
    "area model: side 4, length 20 + 3, parts 80 and 12",
    "(80 ÷ 4) + (12 ÷ 4)",
    "= 20 + 3",
    "= 23"])
W("M3 L20 PS 5", "quotient", kind="solved", a=72, b=6, solution=[
    "area model: side 6, length 10 + 2, parts 60 and 12",
    "long division: 6 into 72; 1 written, 6 subtracted, 1 left; 12; 2 written, 12 subtracted, 0 left; quotient 12",
    "arrows link the 10 and 2 of the length to the digits of the quotient 12"])

# ------------------------------------------------------------------ Lesson 21 (TE pp. 293-310)
W("M3 L21 AP", "rect_side_from_area", kind="solved", area=36, side=2, solution=[
    ["a rectangle of area 36 with side 2, the other side ?",
     "the same rectangle split into areas 20 and 16, lengths 10 and 8",
     "number bond: 36 is 20 and 16",
     "(20 ÷ 2) + (16 ÷ 2) = 10 + 8 = 18",
     "the unknown side is 18"],
    ["a rectangle of area 36 with side 2, the other side ?",
     "long division: 2 into 36; 1 written, 2 subtracted; 16; 8 written, 16 subtracted, 0 left; quotient 18",
     "the unknown side is 18"],
])
W("M3 L21 CD P1", "quotient_remainder", a=37, b=2, solution=[
    "on grid paper: side 2 and length 18 make 36 square units; side 2 and length 19 make 38 square units",
    "so no rectangle of side 2 has area 37; build up as close to 37 as possible, place by place",
    "2 × ? tens is as close as possible to 3 tens: 1 ten; 1 written in the tens place, length 1 ten",
    "1 ten × 2 = 2 tens: 20 square units in the rectangle; 3 tens − 2 tens = 1 ten remains",
    "1 ten and 7 ones make 17 ones",
    "2 × ? ones is as close as possible to 17: 8 ones; the rectangle extended by length 8 ones",
    "8 ones × 2 = 16 ones: 16 square units; 17 − 16 = 1 one remains",
    "1 square unit is too little to make another unit of length (that needs 2): drawn as 1 square unit remaining",
    "long division: 18 remainder 1",
    "(20 ÷ 2) + (16 ÷ 2) = 10 + 8 = 18",
    "(18 × 2) + 1 = 37",
    "the unknown side is 18, with 1 square unit left over"])
W("M3 L21 CD P2", "quotient_remainder", a=76, b=3, solution=[
    "a rectangle of area 76 with side 3",
    "3 × ? tens is as close as possible to 7 tens: 2 tens; 2 written in the tens place, length 2 tens",
    "2 tens × 3 = 6 tens: 60 square units; 7 tens − 6 tens = 1 ten remains",
    "1 ten and 6 ones make 16 ones: 16 square units to make into a rectangle of side 3",
    "3 × ? ones is as close as possible to 16: 5 ones; length 5 ones, 15 square units",
    "16 − 15 = 1 square unit remaining; it does not fit in the rectangle",
    "long division: 25 remainder 1",
    "the unknown side is 25, with 1 square unit left over",
    "(60 ÷ 3) + (15 ÷ 3) = 20 + 5 = 25",
    "(25 × 3) + 1 = 76"])
W("M3 L21 SD 76 by 3 length", "rect_side_from_area", area=76, side=3, solution=[
    "area model: side 3, length 2 tens and 5 ones, areas 60 and 15, with 1 square unit remaining",
    "the remaining square unit cut into 3 equal parts by vertical lines; each part is 1/3 unit long",
    "the 3 parts stacked to make a piece of side 3 and length 1/3 unit",
    "the total length is 25 1/3 units"])
W("M3 L21 PS 1", "quotient_remainder", kind="solved", a=37, b=2, solution=[
    "area model: side 2, length 1 ten and 8 ones, areas 20 and 16 square units, 1 square unit remaining",
    "long division: 2 into 37; 1 written, 2 subtracted; 17; 8 written, 16 subtracted; 1 left; 18 R1",
    "(20 ÷ 2) + (16 ÷ 2) = 10 + 8 = 18",
    "(18 × 2) + 1 = 37"])
W("M3 L21 PS 2", "quotient_remainder", kind="solved", a=76, b=3, solution=[
    "area model: side 3, length 2 tens and 5 ones, areas 60 and 15 square units, 1 square unit remaining",
    "long division: 3 into 76; 2 written, 6 subtracted; 16; 5 written, 15 subtracted; 1 left; 25 R1",
    "(60 ÷ 3) + (15 ÷ 3) = 20 + 5 = 25",
    "(25 × 3) + 1 = 76"])
W("M3 L21 PS 3b", "area_model_divide", kind="solved", side=4, areas=[40, 12], left=1, lengths=[10, 3], solution=[
    "(40 ÷ 4) + (12 ÷ 4)",
    "= 10 + 3",
    "= 13",
    "(13 × 4) + 1 = 53"])
W("M3 L21 PS 4", "quotient", kind="solved", a=48, b=3, solution=[
    "area model: side 3, length 1 ten and 6 ones, areas 30 and 18 square units",
    "(30 ÷ 3) + (18 ÷ 3) = 10 + 6 = 16"])
W("M3 L21 PS 5", "quotient_remainder", kind="solved", a=49, b=3, solution=[
    "area model: side 3, length 1 ten and 6 ones, areas 30 and 18 square units, 1 square unit remaining",
    "long division: 3 into 49; 1 written, 3 subtracted; 19; 6 written, 18 subtracted; 1 left; 16 R1"])
W("M3 L21 PS 6", "quotient", kind="solved", a=56, b=4, solution=[
    "area model: side 4, length 1 ten and 4 ones, areas 40 and 16 square units",
    "(40 ÷ 4) + (16 ÷ 4) = 10 + 4 = 14"])
W("M3 L21 PS 7", "quotient_remainder", kind="solved", a=58, b=4, solution=[
    "area model: side 4, length 1 ten and 4 ones, areas 40 and 16 square units, 2 square units remaining",
    "long division: 4 into 58; 1 written, 4 subtracted; 18; 4 written, 16 subtracted; 2 left; 14 R2"])
W("M3 L21 PS 8", "quotient_remainder", kind="solved", a=66, b=5, solution=[
    "area model: side 5, length 1 ten and 3 ones, areas 50 and 15 square units, 1 square unit remaining",
    "(50 ÷ 5) + (15 ÷ 5) = 10 + 3 = 13",
    "(13 × 5) + 1 = 66"])
W("M3 L21 PS 9", "quotient_remainder", kind="solved", a=79, b=3, solution=[
    "area model: side 3, length 2 tens and 6 ones, areas 60 and 18 square units, 1 square unit remaining",
    "long division: 3 into 79; 2 written, 6 subtracted; 19; 6 written, 18 subtracted; 1 left; 26 R1"])
W("M3 L21 PS 10", "quotient_remainder", kind="solved", a=73, b=6, solution=[
    "area model: side 6, length 1 ten and 2 ones, areas 60 and 12 square units, 1 square unit remaining",
    "(60 ÷ 6) + (12 ÷ 6) = 10 + 2 = 12",
    "(12 × 6) + 1 = 73",
    "long division: 6 into 73; 1 written, 6 subtracted; 13; 2 written, 12 subtracted; 1 left; 12 R1",
    "12 groups of 6, and 1 not in a group of 6"])

# ------------------------------------------------------------------ Lesson 22 (TE pp. 311-322)
W("M3 L22 AP", "missing_factor", kind="solved", a=8, p=96, solution=[
    "area model: side 8, length 10 + 2, areas 80 and 16",
    "number bond: 96 ÷ 8 is 80 ÷ 8 and 16 ÷ 8",
    "= 10 + 2",
    "= 12",
    "the unknown factor is 12"])
W("M3 L22 CD P1 8", "factors", n=8, solution=[
    "an array of 1 row of 8: 1 × 8 = 8; an array of 2 rows of 4: 2 × 4 = 8",
    "1 and 8, and 2 and 4, are factors with product 8: 1, 2, 4 and 8 are factors of 8",
    "1, 2, 4, 8 with the factor pairs joined by arrows: 1 with 8, 2 with 4",
    "3 is not a factor of 8, so all the factors of 8 are found"])
W("M3 L22 CD P1 18", "factors", n=18, solution=[
    "arrays: 1 row of 18, 1 × 18 = 18; 2 rows of 9, 2 × 9 = 18",
    "factors so far, least to greatest: 1, 2, 9, 18",
    "another array: 3 rows of 6, 3 × 6 = 18; new factors 3 and 6",
    "factors of 18: 1, 2, 3, 6, 9, 18",
    "the factor pairs joined by arrows: 1 with 18, 2 with 9, 3 with 6",
    "3 and 6 are the middle pair: every number up to 3 is checked, and no counting number between 3 and 6 is a "
    "factor of 18, so all the pairs are found"])
W("M3 L22 CD P2 16", "factors", n=16, solution=[
    "2 × 8 = 16: factors 2 and 8",
    "other products of 16: 1 × 16 = 16, 4 × 4 = 16",
    "factors of 16: 1, 2, 4, 8, 16",
    "listed in order, 8 already has its partner 2 (2 × 8 = 16), and 8 is half of 16, so there are no more"])
W("M3 L22 CD P2 7", "factor_pairs", n=7, solution=[
    "1 × 7 = 7: factors 1 and 7",
    "7 × 1 has the same factors; 2, 3, 4, 5 and 6 are not factors of 7",
    "1 and 7 is the only factor pair"])
W("M3 L22 CD P2 6", "prime_test", n=6, solution=[
    "1 and 6 are factors of 6, and 2 and 3 are also factors",
    "6 has more than two factors: composite"])
W("M3 L22 CD P3 35 pairs", "factor_pairs", n=35, solution=[
    "table of factor pairs of 35: 1 and 35; 5 and 7"])
W("M3 L22 CD P3 35", "prime_test", n=35, solution=[
    "factor pairs of 35: 1 and 35, 5 and 7",
    "more than one factor pair: composite"])
W("M3 L22 CD P3 23", "prime_test", n=23, solution=[
    "every possible factor other than 1, up to 11, is tried, and none is a factor of 23",
    "11 is the whole number nearest half of 23; past half, the factor pairs only repeat",
    "so 23 is prime"])
W("M3 L22 CD P3 48", "prime_test", n=48, solution=[
    "6 and 8 are factors of 48, and so are 4 and 12",
    "48 has more than two factors (10 factors): composite"])
W("M3 L22 PS 1a factors", "factors", kind="worked", n=4, solution=[
    "1 × 4 = 4; 2 × 2 = 4",
    "factors of 4: 1, 2, 4"])
W("M3 L22 PS 1a P or C", "prime_test", kind="worked", n=4, solution=[
    "1 × 4 = 4; 2 × 2 = 4",
    "factors of 4: 1, 2, 4",
    "composite"])
W("M3 L22 PS 1b factors", "factors", kind="solved", n=6, solution=[
    "1 × 6 = 6; 2 × 3 = 6",
    "factors of 6: 1, 2, 3, 6"])
W("M3 L22 PS 1b P or C", "prime_test", kind="solved", n=6, solution=[
    "1 × 6 = 6; 2 × 3 = 6",
    "factors of 6: 1, 2, 3, 6",
    "composite"])
W("M3 L22 PS 1c factors", "factors", kind="solved", n=7, solution=[
    "1 × 7 = 7",
    "factors of 7: 1, 7"])
W("M3 L22 PS 1c P or C", "prime_test", kind="solved", n=7, solution=[
    "1 × 7 = 7",
    "factors of 7: 1, 7",
    "prime"])
W("M3 L22 PS 1d factors", "factors", kind="solved", n=9, solution=[
    "1 × 9 = 9; 3 × 3 = 9",
    "factors of 9: 1, 3, 9"])
W("M3 L22 PS 1d P or C", "prime_test", kind="solved", n=9, solution=[
    "1 × 9 = 9; 3 × 3 = 9",
    "factors of 9: 1, 3, 9",
    "composite"])
W("M3 L22 PS 1e factors", "factors", kind="solved", n=12, solution=[
    "1 × 12 = 12; 2 × 6 = 12; 3 × 4 = 12",
    "factors of 12: 1, 2, 3, 4, 6, 12"])
W("M3 L22 PS 1e P or C", "prime_test", kind="solved", n=12, solution=[
    "1 × 12 = 12; 2 × 6 = 12; 3 × 4 = 12",
    "factors of 12: 1, 2, 3, 4, 6, 12",
    "composite"])
W("M3 L22 PS 1f factors", "factors", kind="solved", n=13, solution=[
    "1 × 13 = 13",
    "factors of 13: 1, 13"])
W("M3 L22 PS 1f P or C", "prime_test", kind="solved", n=13, solution=[
    "1 × 13 = 13",
    "factors of 13: 1, 13",
    "prime"])
W("M3 L22 PS 1g factors", "factors", kind="solved", n=15, solution=[
    "1 × 15 = 15; 3 × 5 = 15",
    "factors of 15: 1, 3, 5, 15"])
W("M3 L22 PS 1g P or C", "prime_test", kind="solved", n=15, solution=[
    "1 × 15 = 15; 3 × 5 = 15",
    "factors of 15: 1, 3, 5, 15",
    "composite"])
W("M3 L22 PS 1h factors", "factors", kind="solved", n=16, solution=[
    "1 × 16 = 16; 2 × 8 = 16; 4 × 4 = 16",
    "factors of 16: 1, 2, 4, 8, 16"])
W("M3 L22 PS 1h P or C", "prime_test", kind="solved", n=16, solution=[
    "1 × 16 = 16; 2 × 8 = 16; 4 × 4 = 16",
    "factors of 16: 1, 2, 4, 8, 16",
    "composite"])
W("M3 L22 PS 1i factors", "factors", kind="solved", n=18, solution=[
    "1 × 18 = 18; 2 × 9 = 18; 3 × 6 = 18",
    "factors of 18: 1, 2, 3, 6, 9, 18"])
W("M3 L22 PS 1i P or C", "prime_test", kind="solved", n=18, solution=[
    "1 × 18 = 18; 2 × 9 = 18; 3 × 6 = 18",
    "factors of 18: 1, 2, 3, 6, 9, 18",
    "composite"])
W("M3 L22 PS 1j factors", "factors", kind="solved", n=19, solution=[
    "1 × 19 = 19",
    "factors of 19: 1, 19"])
W("M3 L22 PS 1j P or C", "prime_test", kind="solved", n=19, solution=[
    "1 × 19 = 19",
    "factors of 19: 1, 19",
    "prime"])
W("M3 L22 PS 1k factors", "factors", kind="solved", n=21, solution=[
    "1 × 21 = 21; 3 × 7 = 21",
    "factors of 21: 1, 3, 7, 21"])
W("M3 L22 PS 1k P or C", "prime_test", kind="solved", n=21, solution=[
    "1 × 21 = 21; 3 × 7 = 21",
    "factors of 21: 1, 3, 7, 21",
    "composite"])
W("M3 L22 PS 1l factors", "factors", kind="solved", n=24, solution=[
    "1 × 24 = 24; 2 × 12 = 24; 3 × 8 = 24; 4 × 6 = 24",
    "factors of 24: 1, 2, 3, 4, 6, 8, 12, 24"])
W("M3 L22 PS 1l P or C", "prime_test", kind="solved", n=24, solution=[
    "1 × 24 = 24; 2 × 12 = 24; 3 × 8 = 24; 4 × 6 = 24",
    "factors of 24: 1, 2, 3, 4, 6, 8, 12, 24",
    "composite"])
W("M3 L22 PS 2 25 pairs", "factor_pairs", kind="solved", n=25, solution=[
    "table of factor pairs of 25: 1 and 25; 5 and 5"])
W("M3 L22 PS 2 25", "prime_test", kind="solved", n=25, solution=[
    "factor pairs of 25: 1 and 25; 5 and 5",
    "composite: more than 2 factors"])
W("M3 L22 PS 2 28 pairs", "factor_pairs", kind="solved", n=28, solution=[
    "table of factor pairs of 28: 1 and 28; 2 and 14; 4 and 7"])
W("M3 L22 PS 2 28", "prime_test", kind="solved", n=28, solution=[
    "factor pairs of 28: 1 and 28; 2 and 14; 4 and 7",
    "composite: more than 2 factors"])
W("M3 L22 PS 2 29 pairs", "factor_pairs", kind="solved", n=29, solution=[
    "table of factor pairs of 29: 1 and 29"])
W("M3 L22 PS 2 29", "prime_test", kind="solved", n=29, solution=[
    "factor pairs of 29: 1 and 29",
    "prime: only 2 factors, 1 and 29 itself"])
W("M3 L22 PS 3b", "all_claim_test", kind="solved", claim="every prime number less than 20 is odd",
  note="the primes less than 20 are listed in 3a", solution=[
    "primes less than 20: 2, 3, 5, 7, 11, 13, 17, 19",
    "the claim is false: 2 is a prime number and is even"])
W("M3 L22 PS 4", "divides_test", kind="solved", k=3, n=28, solution=[
    "3 is not a factor of 28",
    "3 is a factor of 27: 3 × 9 = 27",
    "27 + 1 = 28: 9 in each of 3 groups, and 1 left over"])

# ------------------------------------------------------------------ Lesson 23 (TE pp. 323-333)
W("M3 L23 AP", "primes_among", kind="solved", xs=[20, 21, 22, 23, 24, 25, 26, 27, 28, 29], solution=[
    "20 = 2 × 10, 21 = 3 × 7, 22 = 2 × 11, 23 = 1 × 23 (prime), 24 = 3 × 8, 25 = 5 × 5, 26 = 2 × 13, "
    "27 = 3 × 9, 28 = 4 × 7, 29 = 1 × 29 (prime)",
    "every number from 20 to 29 has a factor pair other than 1 and itself except 23 and 29; the number's whole "
    "value counts, not just its tens digit",
    "23 and 29 are prime"])
W("M3 L23 CD P1 28", "missing_factor", a=7, p=28, solution=[
    "28 ÷ 7 = 4 (a fours fact)",
    "28 = 7 × 4"])
W("M3 L23 CD P1 10 of 28", "divides_test", k=10, n=28, solution=[
    "2 × 10 = 20 and 3 × 10 = 30",
    "28 ÷ 10 leaves a remainder, so 10 is not a factor of 28"])
W("M3 L23 CD P1 3 of 54", "divides_test", k=3, n=54, solution=[
    "54 ÷ 3 in long division: 1 written, 3 subtracted; 24; 8 written, 24 subtracted, 0 left; 18",
    "no remainder: 54 = 3 × 18, so 3 is a factor of 54"])
W("M3 L23 CD P1 2 of 54", "divides_test", k=2, n=54, solution=[
    ["54 ÷ 2 in long division: 2 written, 4 subtracted; 14; 7 written, 14 subtracted, 0 left; 27",
     "2 is a factor of 54"],
    ["2 is a factor of every even number, and 54 is even",
     "2 is a factor of 54"],
])
W("M3 L23 CD P2 5 of 54", "divides_test", k=5, n=54, solution=[
    "counting by fives, every number ends in 5 or 0",
    "54 does not end in 0 or 5, so 5 is not a factor of 54"])
W("M3 L23 CD P2 6 of 54", "divides_test", k=6, n=54, solution=[
    "6 × 9 = 54, so 6 is a factor of 54"])
W("M3 L23 CD P2 54", "factor_regroup", n=54, a=6, q=9, d=3, solution=[
    "54 = 6 × 9",
    "= (2 × 3) × 9",
    "= 2 × (3 × 9)",
    "= 2 × 27",
    "= 54: 2 and 3 are both factors of 54"])
W("M3 L23 CD P2 42", "factor_regroup", n=42, a=6, q=7, d=3, solution=[
    "42 = 6 × 7",
    "= (2 × 3) × 7",
    "= 2 × (3 × 7)",
    "= 2 × 21",
    "= 42"])
W("M3 L23 CD P3", "factor_regroup", n=72, a=6, q=12, d=3, solution=[
    "6 × 12 = 72",
    "72 = 6 × 12 = (2 × 3) × 12 = 2 × (3 × 12) = 2 × 36 = 72",
    "2 and 3 are factors of 72 because 6 is"])
# The lesson's second way tests 2 and 3 as factors of 72 one at a time, without regrouping: two divides_test problems.
W("M3 L23 CD P3 2 of 72", "divides_test", k=2, n=72, solution=[
    "72 is even, so 2 is a factor"])
W("M3 L23 CD P3 3 of 72", "divides_test", k=3, n=72, solution=[
    "long division 72 ÷ 3: 2 written, 6 subtracted; 12; 4 written, 12 subtracted, 0 left; 24; check 24 × 3 = 72",
    "so 3 is a factor"])
W("M3 L23 PS 1a", "divides_test", kind="solved", k=2, n=84, solution=[
    "84 is even, and 2 is a factor of every even number: yes"])
W("M3 L23 PS 1b", "divides_test", kind="solved", k=2, n=83, solution=[
    "83 is odd, and 2 is not a factor of odd numbers: no"])
W("M3 L23 PS 1c", "divides_test", kind="solved", k=3, n=84, solution=[
    "long division 84 ÷ 3: 2 written, 6 subtracted; 24; 8 written, 24 subtracted, 0 left; 28",
    "yes"])
W("M3 L23 PS 1d", "divides_test", kind="solved", k=2, n=92, solution=[
    "92 is even: yes"])
W("M3 L23 PS 1e", "divides_test", kind="solved", k=6, n=84, solution=[
    "long division 84 ÷ 6: 1 written, 6 subtracted; 24; 4 written, 24 subtracted, 0 left; 14",
    "yes"])
W("M3 L23 PS 1f", "divides_test", kind="solved", k=4, n=92, solution=[
    "long division 92 ÷ 4: 2 written, 8 subtracted; 12; 3 written, 12 subtracted, 0 left; 23",
    "yes"])
W("M3 L23 PS 1g", "divides_test", kind="solved", k=5, n=84, solution=[
    "84 does not have 5 or 0 in the ones place, and every number with 5 as a factor does: no"])
W("M3 L23 PS 1h", "divides_test", kind="solved", k=8, n=92, solution=[
    "long division 92 ÷ 8: 1 written, 8 subtracted; 12; 1 written, 8 subtracted, 4 left; 11 R4",
    "no"])
W("M3 L23 PS 2a", "factor_regroup", kind="solved", n=24, a=12, q=2, d=3, solution=[
    "24 = 12 × 2",
    "= (4 × 3) × 2",
    "= 4 × (3 × 2)",
    "= 4 × 6",
    "= 24"])
W("M3 L23 PS 2b", "factor_regroup", kind="solved", n=36, a=None, q=4, d=3, solution=[
    "36 = 9 × 4",
    "= (3 × 3) × 4",
    "= 3 × (3 × 4)",
    "= 3 × 12",
    "= 36"])
W("M3 L23 PS 3 56", "factor_regroup", kind="solved", n=56, a=8, q=7, d=2, solution=[
    "56 = 8 × 7",
    "= (4 × 2) × 7",
    "= 4 × (2 × 7)",
    "= 4 × 14",
    "= 56"])
W("M3 L23 PS 3 72", "factor_regroup", kind="solved", n=72, a=8, q=9, d=2, solution=[
    "72 = 8 × 9",
    "= (4 × 2) × 9",
    "= 4 × (2 × 9)",
    "= 4 × 18",
    "= 72"])
W("M3 L23 PS 3 80", "factor_regroup", kind="solved", n=80, a=8, q=10, d=2, solution=[
    "80 = 8 × 10",
    "= (4 × 2) × 10",
    "= 4 × (2 × 10)",
    "= 4 × 20",
    "= 80"])
W("M3 L23 PS 4 first", "all_claim_test", kind="solved", claim="every whole number with factors 2 and 4 has factor 8",
  solution=[
    "28 ÷ 2: long division gives 14, 0 left; 2 × 14 = 28",
    "28 ÷ 4: long division gives 7, 0 left; 4 × 7 = 28",
    "28 ÷ 8: long division gives 3, 24 subtracted, 4 left; 3 R4",
    "28 has 2 and 4 as factors but not 8: false"])
W("M3 L23 PS 4 second", "all_claim_test", kind="solved", claim="every whole number with factor 8 has factors 2 and 4",
  solution=[
    "8 = 2 × 4, so any number that 8 divides exactly, 2 and 4 divide too",
    "example: 8 × 5 = 40 and (4 × 2) × 5 = 40",
    "true"])

# ------------------------------------------------------------------ Lesson 24 (TE pp. 334-345)
W("M3 L24 AP", "rect_side_from_area", kind="solved", area=96, side=4, solution=[
    "long division 96 ÷ 4: 2 written, 8 subtracted; 16; 4 written, 16 subtracted, 0 left; 24",
    "the unknown side is 24",
    "drawn: a 4 by 24 rectangle of area 96 beside the 8 by 12 rectangle of area 96"])
W("M3 L24 AP note", "factor_regroup", n=96, a=8, q=12, d=2, solution=[
    "96 = 8 × 12",
    "= (4 × 2) × 12",
    "= 4 × (2 × 12)",
    "= 4 × 24",
    "= 96: as 8 is split in two, 12 doubles"])
W("M3 L24 CD P1", "multiple_ones_digits", k=4, solution=[
    "counting by fours: 0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, ..., 96, 100, 104, ..., 140",
    "every multiple of 4 is even; the ones digits go 0, 4, 8, 2, 6 over and over",
    "the pattern goes on because each multiple is 4 more than the last, and 4 × 25 = 100, so it repeats in every "
    "hundred"])
W("M3 L24 CD P2 24 of 4", "divides_test", k=4, n=24, solution=[
    "counting by fours reaches 24: 4 × 6 = 24",
    "4 is a factor of 24, so 24 is a multiple of 4"])
W("M3 L24 CD P2 24 of 5", "divides_test", k=5, n=24, solution=[
    "counting by fives does not reach 24; 24 ÷ 5 leaves a remainder; 5 is not a factor of 24",
    "24 is not a multiple of 5"])
W("M3 L24 CD P2 24 of 8", "divides_test", k=8, n=24, solution=[
    "8 × 3 = 24: 8 is a factor of 24, so 24 is a multiple of 8"])
W("M3 L24 CD P2 96 of 3", "divides_test", k=3, n=96, solution=[
    ["long division 96 ÷ 3: 3 written, 9 subtracted; 6; 2 written, 6 subtracted, 0 left; 32",
     "no remainder: 3 is a factor of 96, so 96 is a multiple of 3 (and of 32, its partner)"],
    ["96 = 12 × 8 = (3 × 4) × 8 = 3 × (4 × 8) = 3 × 32 = 96",
     "3 is a factor of 96, so 96 is a multiple of 3 (and of 32, its partner)"],
    ["96 = 24 × 4 = (3 × 8) × 4 = 3 × (8 × 4) = 3 × 32 = 96",
     "3 is a factor of 96, so 96 is a multiple of 3 (and of 32, its partner)"],
])
W("M3 L24 CD P3", "factor_regroup", n=60, a=6, q=10, d=3, solution=[
    "60 = 10 × 6",
    "= 10 × (2 × 3)",
    "= (10 × 2) × 3 = 20 × 3: 60 is a multiple of 3 (counting by 3 twenty times reaches 60)",
    "= (10 × 3) × 2 = 30 × 2: 60 is a multiple of 2 (counting by 2 thirty times reaches 60)"])
W("M3 L24 PS 5a", "multiple_ones_digits", kind="solved", k=2, solution=[
    "the multiples of 2 from 1 to 100 circled on a hundreds chart",
    "ones digits: 2, 4, 6, 8, 0"])
W("M3 L24 PS 5c", "multiple_ones_digits", kind="solved", k=5, solution=[
    "the multiples of 5 from 1 to 100 circled on a hundreds chart",
    "ones digits: 5 and 0"])
W("M3 L24 PS 5d", "multiple_ones_digits", kind="solved", k=10, solution=[
    "the multiples of 10 from 1 to 100 crossed out on a hundreds chart",
    "they all have 0 in the ones place"])

# ------------------------------------------------------------------ Lesson 25 (TE pp. 346-357)
W("M3 L25 CD", "primes_upto", n=100, solution=[
    "a chart of 1 to 100; 1 shaded",
    "the first unmarked number is circled, and every other multiple of it crossed off (skipping those already "
    "crossed off); repeat until every number is circled or crossed off",
    "2, 3, 5 and 7 are circled and their multiples crossed off; multiples of 4, 6, 8, 9 and 10 were already crossed "
    "off with those of 2 and 3",
    "the next circled number is 11: counting by elevens, 11, 22, ..., 99 is 9 elevens, and 2 × 11 up to 9 × 11 are "
    "already crossed off",
    "13: 7 × 13 = 91 is the greatest multiple of 13 below 100, and 2 × 13 up to 7 × 13 are already crossed off "
    "(91 as a multiple of 7)",
    "17: 5 × 17 = 85 is the greatest multiple on the chart, and 2 × 17 up to 5 × 17 are already crossed off; "
    "greater numbers have even fewer multiples, all crossed off already",
    "the circled numbers are the primes"])
W("M3 L25 CD 99", "multiple_index", b=11, v=99, solution=[
    "counting by elevens on the chart: 11, 22, 33, 44, 55, ..., 99",
    "99 is 9 elevens"])
W("M3 L25 CD 13", "count_multiples_upto", k=13, n=100, solution=[
    "9 × 11 = 99 and 9 × 13 is more than 100, so there are fewer groups of 13 than of 11 in 100",
    "counting by 13 (or multiplying): 7 multiples of 13 are less than 100",
    "7 × 13 = 91"])
W("M3 L25 PS 1", "primes_upto", kind="solved", n=100, solution=[
    "1 shaded red",
    "2 circled and every other multiple of 2 crossed off; then 3, 5 and 7 circled and their multiples crossed off",
    "the rest of the unmarked numbers circled: 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, "
    "79, 83, 89, 97",
    "crossed-off numbers shaded orange",
    "circled numbers: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97"])

# ------------------------------------------------------------------ Lesson 26 (TE pp. 358-372)
W("M3 L26 AP", "collections_total", kind="solved", pairs=[[30, 8], [400, 8], [5000, 8]], solution=[
    "8 × 30 = 8 × (3 × 10) = (8 × 3) × 10 = 24 × 10 = 240",
    "8 × 400 = 8 × (4 × 100) = (8 × 4) × 100 = 32 × 100 = 3,200",
    "8 × 5,000 = 8 × (5 × 1,000) = (8 × 5) × 1,000 = 40 × 1,000 = 40,000",
    "40,000 + 3,200 + 240 = 43,440"])
W("M3 L26 CD P1 9", "quotient", a=9, b=3, solution=[
    "9 ones disks drawn in the ones column of a place value chart, split into 3 groups of 3",
    "9 ones ÷ 3 = 3 ones"])
W("M3 L26 CD P1 90", "quotient", a=90, b=3, solution=[
    "9 tens disks drawn in the tens column of a place value chart, split into 3 groups of 3",
    "9 tens ÷ 3 = 3 tens"])
W("M3 L26 CD P1 900", "quotient", a=900, b=3, solution=[
    "9 hundreds disks drawn in the hundreds column of a place value chart, split into 3 groups of 3",
    "9 hundreds ÷ 3 = 3 hundreds"])
W("M3 L26 CD P1 9,000", "quotient", a=9000, b=3, solution=[
    "9 thousands disks drawn in the thousands column of a place value chart, split into 3 groups of 3",
    "9 thousands ÷ 3 = 3 thousands"])
W("M3 L26 CD P2 500", "quotient", a=500, b=5, solution=[
    "5 hundreds disks drawn, split into 5 groups of 1",
    "500 ÷ 5 = 5 hundreds ÷ 5 = 1 hundred = 100, using the fact 5 ÷ 5 = 1"])
W("M3 L26 CD P2 350", "quotient", a=350, b=5, solution=[
    "3 hundreds cannot be divided by 5, so 3 hundreds 5 tens is renamed as 35 tens",
    "35 tens ÷ 5 = 7 tens",
    "350 ÷ 5 = 70",
    "on the place value chart: each of the 3 hundreds disks changed for 10 tens; 5 tens + 10 tens + 10 tens + 10 "
    "tens = 35 tens, split into 5 groups of 7 tens"])
W("M3 L26 CD P2 3,000", "quotient", a=3000, b=5, solution=[
    "3 thousands are not enough to divide by 5, so 3,000 is decomposed into 30 hundreds",
    "on the chart: each thousands disk changed for 10 hundreds; 30 hundreds split into 5 groups of 6 hundreds",
    "30 ÷ 5 = 6, so 30 hundreds ÷ 5 = 6 hundreds = 600"])
W("M3 L26 CD P3", "times_as_many_find_small", b=480, k=6, solution=[
    "tape diagram: the larger amount 6 units, together 480; the smaller amount 1 unit, ?",
    "1 unit is 480 ÷ 6",
    "480 ÷ 6 = 48 tens ÷ 6 = 8 tens = 80",
    "the smaller amount is 80"])
W("M3 L26 PS 1a", "quotient", kind="solved", a=6, b=2, solution=[
    "6 ones disks drawn in 2 groups of 3",
    "6 ones ÷ 2 = 3 ones",
    "6 ÷ 2 = 3"])
W("M3 L26 PS 1b", "quotient", kind="solved", a=60, b=2, solution=[
    "6 tens disks drawn in 2 groups of 3",
    "6 tens ÷ 2 = 3 tens",
    "60 ÷ 2 = 30"])
W("M3 L26 PS 1c", "quotient", kind="solved", a=600, b=2, solution=[
    "6 hundreds disks drawn in 2 groups of 3",
    "6 hundreds ÷ 2 = 3 hundreds",
    "600 ÷ 2 = 300"])
W("M3 L26 PS 1d", "quotient", kind="solved", a=6000, b=2, solution=[
    "6 thousands disks drawn in 2 groups of 3",
    "6 thousands ÷ 2 = 3 thousands",
    "6,000 ÷ 2 = 3,000"])
W("M3 L26 PS 2a", "quotient", kind="solved", a=12, b=3, solution=[
    "12 ones disks drawn in 3 groups of 4",
    "12 ones ÷ 3 = 4 ones",
    "12 ÷ 3 = 4"])
W("M3 L26 PS 2b", "quotient", kind="solved", a=120, b=3, solution=[
    "12 tens disks drawn in 3 groups of 4",
    "12 tens ÷ 3 = 4 tens",
    "120 ÷ 3 = 40"])
W("M3 L26 PS 2c", "quotient", kind="solved", a=1200, b=3, solution=[
    "12 hundreds disks drawn in 3 groups of 4",
    "12 hundreds ÷ 3 = 4 hundreds",
    "1,200 ÷ 3 = 400"])
W("M3 L26 PS 3a", "quotient", kind="worked", a=800, b=2, solution=[
    "8 hundreds ÷ 2 = 4 hundreds",
    "800 ÷ 2 = 400"])
W("M3 L26 PS 3b", "quotient", kind="solved", a=600, b=2, solution=[
    "6 hundreds ÷ 2 = 3 hundreds"])
W("M3 L26 PS 3c", "quotient", kind="solved", a=800, b=4, solution=[
    "8 hundreds ÷ 4 = 2 hundreds"])
W("M3 L26 PS 3d", "quotient", kind="solved", a=900, b=3, solution=[
    "9 hundreds ÷ 3 = 3 hundreds"])
W("M3 L26 PS 3e", "quotient", kind="solved", a=300, b=6, solution=[
    "30 tens ÷ 6 = 5 tens"])
W("M3 L26 PS 3f", "quotient", kind="solved", a=240, b=4, solution=[
    "24 tens ÷ 4 = 6 tens"])
W("M3 L26 PS 3g", "quotient", kind="solved", a=450, b=5, solution=[
    "45 tens ÷ 5 = 9 tens"])
W("M3 L26 PS 3h", "quotient", kind="solved", a=200, b=5, solution=[
    "20 tens ÷ 5 = 4 tens"])
W("M3 L26 PS 3i", "quotient", kind="solved", a=3600, b=4, solution=[
    "36 hundreds ÷ 4 = 9 hundreds"])
W("M3 L26 PS 3j", "quotient", kind="solved", a=2400, b=4, solution=[
    "24 hundreds ÷ 4 = 6 hundreds"])
W("M3 L26 PS 3k", "quotient", kind="solved", a=2400, b=3, solution=[
    "24 hundreds ÷ 3 = 8 hundreds"])
W("M3 L26 PS 3l", "quotient", kind="solved", a=4000, b=5, solution=[
    "40 hundreds ÷ 5 = 8 hundreds"])
W("M3 L26 PS 4", "quotient", kind="solved", a=2800, b=4, solution=[
    "tape diagram: 2,800 in 4 equal units, one unit ?",
    "28 hundreds ÷ 4 = 7 hundreds",
    "700 in each"])
W("M3 L26 PS 5", "times_as_many_find_small", kind="solved", b=350, k=5, solution=[
    "tape diagram: the larger amount 5 units, together 350; the smaller amount 1 unit, ?",
    "35 tens ÷ 5 = 7 tens",
    "the smaller amount is 70"])
W("M3 L26 PS 6", "times_as_many_find_small", kind="solved", b=1600, k=4, solution=[
    "tape diagram: the larger amount 4 units, together 1,600; the smaller amount 1 unit, ?",
    "16 hundreds ÷ 4 = 4 hundreds",
    "the smaller amount is 400"])

# ------------------------------------------------------------------ Lesson 27 (TE pp. 373-388)
W("M3 L27 AP", "share_equally", kind="solved", t=57, k=4, solution=[
    "tape diagram: 57 in 4 equal units, one unit ?, and a remainder",
    "disks: 5 tens 7 ones; 4 tens shared into 4 groups, 1 ten left changed for 10 ones; 17 ones shared into 4 groups "
    "of 4 ones",
    "each group: 1 ten 4 ones = 14; 1 left over"])
W("M3 L27 CD P1", "quotient", a=423, b=3, solution=[
    "423 on the place value chart, 3 groups drawn below",
    "4 hundreds ÷ 3: 1 hundred in each group, 1 hundred left",
    "the 1 hundred changed for 10 tens; 10 tens and 2 tens make 12 tens",
    "12 tens ÷ 3: 4 tens in each group, none left",
    "3 ones ÷ 3: 1 one in each group",
    "each group: 1 hundred 4 tens 1 one = 141",
    "423 ÷ 3 = 141"])
W("M3 L27 CD P2", "quotient", a=783, b=3, solution=[
    "783 on the place value chart beside long division",
    "7 hundreds ÷ 3 = 2 hundreds, 1 hundred left: 2 written in the hundreds place",
    "2 hundreds × 3 = 6 hundreds: 6 recorded; 7 hundreds − 6 hundreds = 1 hundred",
    "8 tens brought down beside the 1 hundred; the hundred changed for 10 tens: 18 tens",
    "18 tens ÷ 3 = 6 tens: 6 written in the tens place",
    "6 tens × 3 = 18 tens; 18 tens − 18 tens = 0 tens",
    "3 ones brought down: 3 ones ÷ 3 = 1 one; 1 one × 3 = 3 ones; 3 ones − 3 ones = 0",
    "each group: 2 hundreds 6 tens 1 one = 261"])
W("M3 L27 CD P3", "quotient", a=546, b=3, solution=[
    "disks: 5 hundreds shared into 3 groups, 1 hundred in each, 2 hundreds left changed for 20 tens: 24 tens",
    "24 tens shared: 8 tens in each; 6 ones shared: 2 ones in each",
    "each group: 1 hundred 8 tens 2 ones = 182",
    ld(546, 3),
    "check: 182 × 3 = 546"])
W("M3 L27 PS 1a", "quotient", kind="solved", a=324, b=2, solution=disks(324, 2))
W("M3 L27 PS 1b", "quotient", kind="solved", a=344, b=2, solution=disks(344, 2))
W("M3 L27 PS 1c", "quotient", kind="solved", a=483, b=3, solution=disks(483, 3))
W("M3 L27 PS 1d", "quotient", kind="solved", a=549, b=3, solution=disks(549, 3))
W("M3 L27 PS 2a", "quotient", kind="solved", a=655, b=5, solution=disks(655, 5) + [ld(655, 5)])
W("M3 L27 PS 2b", "quotient", kind="solved", a=726, b=3, solution=disks(726, 3) + [ld(726, 3)])
W("M3 L27 PS 2c", "quotient", kind="solved", a=688, b=4, solution=disks(688, 4) + [ld(688, 4)])

# ------------------------------------------------------------------ Lesson 28 (TE pp. 389-403)
W("M3 L28 AP", "quotient", kind="solved", a=846, b=2, solution=[
    "tape diagram: 846 in 2 equal parts, one part ?",
    "disks: 8 hundreds, 4 tens, 6 ones shared into 2 groups: 4 hundreds, 2 tens, 3 ones in each: 423",
    ld(846, 2)])
W("M3 L28 CD P1", "quotient_remainder", a=297, b=4, solution=[
    "297 on the place value chart; long division 4 into 297",
    "2 hundreds cannot be shared into 4 groups: changed for 20 tens; 20 tens + 9 tens = 29 tens",
    "29 tens ÷ 4 = 7 tens, written above the 9 (the tens place)",
    "7 tens × 4 = 28 tens; 29 tens − 28 tens = 1 ten",
    "the ten changed for 10 ones; with 7 ones, 17 ones; 17 ÷ 4 = 4, 16 subtracted, 1 left",
    "quotient 74, remainder 1",
    "check: 74 × 4 = 296; 296 + 1 = 297"])
W("M3 L28 CD P2", "convert_up", q=1, unit="year", to="week", solution=[
    "1 year = 365 days; 1 week = 7 days",
    "tape diagram: 365 split into units of 7, how many ?",
    "disks: 3 hundreds changed for 30 tens; 36 tens shared into 7 groups: 5 tens in each, 1 ten left; changed for "
    "10 ones: 15 ones; 2 ones in each, 1 left",
    "the 5 is 5 tens, so it is written above the tens place",
    "long division 7 into 365: 5 written, 35 subtracted; 15; 2 written, 14 subtracted, 1 left; 52 R1",
    "check: 52 × 7 = 364; 364 + 1 = 365",
    "the remainder is 1 day: 52 weeks and 1 day"])
W("M3 L28 PS 1a", "quotient", kind="solved", a=574, b=2, solution=[ld(574, 2), chk(574, 2)])
W("M3 L28 PS 1b", "quotient", kind="solved", a=861, b=3, solution=disks(861, 3) + [chk(861, 3)])
W("M3 L28 PS 1c", "quotient", kind="solved", a=354, b=2, solution=disks(354, 2) + [chk(354, 2)])
W("M3 L28 PS 1d", "quotient", kind="solved", a=354, b=3, solution=[ld(354, 3), chk(354, 3)])
W("M3 L28 PS 1e", "quotient_remainder", kind="solved", a=873, b=4, solution=[ld(873, 4), chk(873, 4)])
W("M3 L28 PS 1f", "quotient_remainder", kind="solved", a=591, b=5, solution=[ld(591, 5), chk(591, 5)])
W("M3 L28 PS 1g", "quotient_remainder", kind="solved", a=275, b=3, solution=[ld(275, 3), chk(275, 3)])
W("M3 L28 PS 1h", "quotient_remainder", kind="solved", a=459, b=5, solution=[ld(459, 5), chk(459, 5)])
W("M3 L28 PS 1i", "quotient_remainder", kind="solved", a=678, b=4, solution=[ld(678, 4), chk(678, 4)])
W("M3 L28 PS 1j", "quotient_remainder", kind="solved", a=955, b=4, solution=[ld(955, 4), chk(955, 4)])
W("M3 L28 PS 2", "share_equally", kind="solved", t=581, k=4, solution=[
    ld(581, 4),
    "145 in each, 1 left over"])

# ------------------------------------------------------------------ Lesson 29 (TE pp. 404-417)
W("M3 L29 AP", "quotient_remainder", kind="solved", a=225, b=4, solution=[
    "tape diagram: 225 split into units of 4, how many ?, a remainder shaded",
    ld(225, 4),
    "56 groups of 4, and 1 left over"])
W("M3 L29 CD P1 4,325", "quotient_remainder", a=4325, b=3, solution=[
    "4 thousands ÷ 3 = 1 thousand: 1 recorded",
    "1 thousand × 3 = 3 thousands: 3 recorded; 4 thousands − 3 thousands = 1 thousand",
    "the 1 thousand decomposed into 10 hundreds; with the 3 hundreds, 13 hundreds",
    "13 hundreds ÷ 3 = 4 hundreds: 4 recorded",
    ld(4325, 3),
    "4,325 ÷ 3 = 1,441 R2",
    chk(4325, 3)])
W("M3 L29 CD P1 2,254", "quotient_remainder", a=2254, b=3, solution=[
    "2 thousands cannot be shared by 3: the first step is 22 hundreds ÷ 3",
    ld(2254, 3),
    chk(2254, 3)])
W("M3 L29 CD P2", "groups_rescale", t=1254, n=2, m=3, solution=[
    "method A: tape diagram of 2 equal units, together 1,254, and a third equal unit; the 3 units marked ?",
    "method B: a tape of 2 equal units, together 1,254, and below it a tape of 3 such units, marked ?",
    "1 unit = 1,254 ÷ 2: " + ld(1254, 2),
    "3 units = 627 × 3 = 1,881"])
W("M3 L29 PS 1a", "quotient", kind="solved", a=1672, b=4, solution=[ld(1672, 4), chk(1672, 4)])
W("M3 L29 PS 1b", "quotient_remainder", kind="solved", a=1578, b=4, solution=[ld(1578, 4), chk(1578, 4)])
W("M3 L29 PS 1c", "quotient", kind="solved", a=6948, b=2, solution=[ld(6948, 2), chk(6948, 2)])
W("M3 L29 PS 1d", "quotient_remainder", kind="solved", a=8949, b=4, solution=[ld(8949, 4), chk(8949, 4)])
W("M3 L29 PS 1e", "quotient_remainder", kind="solved", a=7569, b=2, solution=[ld(7569, 2), chk(7569, 2)])
W("M3 L29 PS 1f", "quotient", kind="solved", a=7569, b=3, solution=[ld(7569, 3), chk(7569, 3)])
W("M3 L29 PS 1g", "quotient", kind="solved", a=7955, b=5, solution=[ld(7955, 5), chk(7955, 5)])
W("M3 L29 PS 1h", "quotient_remainder", kind="solved", a=7574, b=5, solution=[ld(7574, 5), chk(7574, 5)])
W("M3 L29 PS 1i", "quotient_remainder", kind="solved", a=7469, b=3, solution=[ld(7469, 3), chk(7469, 3)])
W("M3 L29 PS 1j", "quotient", kind="solved", a=9956, b=4, solution=[ld(9956, 4), chk(9956, 4)])
W("M3 L29 PS 2", "two_kinds_from_parts", kind="solved", T=1116, p=4, k=2, solution=[
    ld(1116, 4) + ": 279 items",
    chk(1116, 4),
    "tape diagram: the larger kind 2 units, the fewer kind 1 unit, together 279",
    ld(279, 3),
    "93 of the fewer kind"])

# ------------------------------------------------------------------ Lesson 30 (TE pp. 418-429)
W("M3 L30 AP a", "quotient_remainder", kind="solved", a=1455, b=4, solution=[
    "tape diagram: 1,455 split into units of 4, how many ?, a remainder shaded",
    ld(1455, 4),
    "363 complete groups of 4"])
W("M3 L30 AP b", "packages_spare", kind="solved", k=4, n=1455, solution=[
    ld(1455, 4),
    "3 left over: 1 more makes another group of 4"])
W("M3 L30 CD P1", "quotient", a=804, b=4, solution=[
    "8 hundreds ÷ 4 = 2 hundreds; 2 hundreds × 4 = 8 hundreds; 8 hundreds − 8 hundreds = 0 hundreds",
    "skipping the tens would give 21, but 21 × 4 = 84, not 804: each place must be divided",
    "0 hundreds renamed as tens is 0 tens; 0 tens ÷ 4 = 0 tens; 0 tens × 4 = 0 tens; 0 tens − 0 tens = 0 tens",
    "4 ones ÷ 4 = 1 one",
    ld(804, 4),
    "804 ÷ 4 = 201",
    chk(804, 4)])
W("M3 L30 CD P2", "quotient", a=4218, b=3, solution=[
    "4 thousands ÷ 3 = 1 thousand, 1 thousand left; 13 hundreds ÷ 3 = 4 hundreds, none left",
    "1 ten cannot be shared into 3 groups: 0 tens in each, 0 recorded in the quotient's tens place; 1 ten and 8 ones "
    "remain",
    "1 ten changed for 10 ones: 18 ones ÷ 3 = 6 ones",
    ld(4218, 3),
    "the zero holds the tens place"])
W("M3 L30 PS 1", "quotient", kind="solved", a=204, b=4, solution=disks(204, 4) + [chk(204, 4)])
W("M3 L30 PS 2", "quotient_remainder", kind="solved", a=704, b=3, solution=[ld(704, 3), chk(704, 3)])
W("M3 L30 PS 3", "quotient", kind="solved", a=627, b=3, solution=[ld(627, 3), chk(627, 3)])
W("M3 L30 PS 4", "quotient_remainder", kind="solved", a=407, b=2, solution=disks(407, 2) + [chk(407, 2)])
W("M3 L30 PS 5", "quotient", kind="solved", a=760, b=4, solution=[ld(760, 4), chk(760, 4)])
W("M3 L30 PS 6", "quotient", kind="solved", a=5120, b=4, solution=[ld(5120, 4), chk(5120, 4)])
W("M3 L30 PS 7", "quotient", kind="solved", a=3070, b=5, solution=[ld(3070, 5), chk(3070, 5)])
W("M3 L30 PS 8", "quotient_remainder", kind="solved", a=6706, b=5, solution=[ld(6706, 5), chk(6706, 5)])
W("M3 L30 PS 9", "quotient_remainder", kind="solved", a=8313, b=4, solution=[ld(8313, 4), chk(8313, 4)])
W("M3 L30 PS 10", "quotient_remainder", kind="solved", a=9008, b=3, solution=[ld(9008, 3), chk(9008, 3)])
W("M3 L30 PS 11a", "quotient_remainder", kind="solved", a=3131, b=3, solution=[ld(3131, 3), chk(3131, 3)])
W("M3 L30 PS 11b", "digit_for_no_remainder", kind="solved", n=3131, place="ones", b=3,
  note="3,131 ÷ 3 is divided in 11a", solution=[
    "with ones digit 2, the last step would be 12 ÷ 3 = 4: no remainder",
    "5 or 8 also work: 15 ÷ 3 = 5, 18 ÷ 3 = 6"])

# ------------------------------------------------------------------ Lesson 31 (TE pp. 430-442)
W("M3 L31 AP", "share_equally", kind="solved", t=1624, k=4, solution=[
    "tape diagram: 1,624 in 4 equal units, one unit ?",
    ld(1624, 4),
    "406 in each group"])
W("M3 L31 CD P1", "share_equally", t=1868, k=4, solution=[
    "tape diagram: 1,868 in 4 equal parts, one part ?: the size of each group is unknown, the number of groups (4) "
    "known",
    ld(1868, 4),
    "467 in each"])
W("M3 L31 CD P3", "groups_count", t=232, x=4, solution=[
    "tape diagram: 232 as units of 4, how many units ?: the size of each group (4) is known, the number of groups "
    "unknown",
    ld(232, 4),
    "58 groups"])
W("M3 L31 PS 1", "groups_count", kind="solved", t=312, x=4, solution=[
    "tape diagram: 312 as units of 4, how many ?",
    ld(312, 4),
    "78 groups; the number of groups is unknown"])
W("M3 L31 PS 2", "share_equally", kind="solved", t=2365, k=5, solution=[
    "tape diagram: 2,365 in 5 equal units, one unit ?",
    ld(2365, 5),
    "473 in each; the group size is unknown"])
W("M3 L31 PS 4", "groups_rescale", kind="solved", t=2400, n=5, m=4, solution=[
    "tape diagram: 2,400 in 5 equal units; 4 of the units marked ?",
    ld(2400, 5),
    "480 × 4 = 1,920",
    "1,920 in 4 groups; the group size is unknown"])
W("M3 L31 PS 5", "groups_rescale", kind="solved", t=1005, n=5, m=3, solution=[
    "tape diagram: 1,005 in 5 equal units; 3 of the units marked ?",
    ld(1005, 5),
    "201 × 3 = 603",
    "603 in 3 groups; the group size is unknown"])

# ------------------------------------------------------------------ Lesson 32 (TE pp. 442-453)
W("M3 L32 AP", "groups_count", kind="solved", t=4194, x=3, solution=[
    "tape diagram: 4,194 as units of 3, how many ?",
    ld(4194, 3),
    "1,398 groups of 3"])
W("M3 L32 CD P1", "groups_count", t=259, x=7, solution=[
    ["tape diagram: 259 as units of 7, how many ?",
     "25 tens ÷ 7 = 3 tens, 4 tens left",
     "long division 259 ÷ 7: 25 tens: 3 written, 21 subtracted, 4 left; 49 ones: 7 written, 49 subtracted, 0 left; quotient 37",
     "37 groups of 7"],
    ["tape diagram: 259 as units of 7, how many ?",
     "10 sevens = 70, 20 sevens = 140, 30 sevens = 210, 40 sevens too big: 30 sevens, 49 left",
     "long division 259 ÷ 7: 25 tens: 3 written, 21 subtracted, 4 left; 49 ones: 7 written, 49 subtracted, 0 left; quotient 37",
     "37 groups of 7"],
])
W("M3 L32 CD P2", "share_equally", t=249, k=8, solution=[
    "tape diagram: 249 in 8 equal units, one unit ?",
    ld(249, 8),
    "8 × 3 tens = 24 tens",
    "31 in each, 1 left over; the tape diagram redrawn with a small shaded part at the end for the remainder of 1"])
W("M3 L32 CD P3", "quotient_remainder", a=155, b=9, solution=[
    "tape diagram: 155 as units of 9, how many ?",
    "9 × 10 = 90: 65 left",
    "9 × 7 = 63: 2 left",
    "(9 × 10) + (9 × 7) = 90 + 63 = 153",
    "10 + 7 = 17 groups of 9, 2 left over",
    ld(155, 9),
    "the tape diagram redrawn with a shaded remainder of 2"])
W("M3 L32 PS 1", "share_equally", kind="solved", t=248, k=8, solution=[
    "tape diagram: 248 in 8 equal units, one unit ?",
    ld(248, 8),
    "31 in each"])
W("M3 L32 PS 2", "share_left_over", kind="solved", t=719, k=9, solution=[
    "tape diagram: 719 in 9 equal units, one unit ?, a remainder shaded",
    ld(719, 9),
    "8 left over"])
W("M3 L32 PS 3", "quotient_remainder", kind="solved", a=614, b=7, solution=[
    "tape diagram: 614 as units of 7, how many ?, a remainder shaded",
    ld(614, 7),
    "87 groups of 7, 5 left over"])
W("M3 L32 PS 4", "quotient_remainder", kind="solved", a=904, b=6, solution=[
    "tape diagram: 904 as units of 6, how many ?, a remainder shaded",
    ld(904, 6),
    "150 groups of 6, 4 left over"])
W("M3 L32 PS 5", "share_then_take", kind="solved", t=1188, n=7, m=6, solution=[
    "tape diagram: 1,188 in 7 equal units, one unit ?, a remainder shaded",
    ld(1188, 7),
    "169 × 6 = 1,014",
    "1,014 in 6 of the groups; 5 left over"])

# ------------------------------------------------------------------ Lesson 33 (TE pp. 454-467)
W("M3 L33 AP", "area_model_divide", kind="solved", side=3, areas=[600, 72], left=0, lengths=None, solution=[
    "(600 ÷ 3) + (72 ÷ 3)",
    "= 200 + 24",
    "= 224",
    ld(72, 3)])
W("M3 L33 CD P1 672", "quotient", a=672, b=3, solution=[
    "a rectangle of area 672 with side 3, the other side ?",
    "the same area split into 600, 30, 30 and 12",
    "number bond: 672 is 600, 30, 30 and 12",
    "(600 ÷ 3) + (30 ÷ 3) + (30 ÷ 3) + (12 ÷ 3) = 200 + 10 + 10 + 4 = 224"])
W("M3 L33 CD P1 672 300 300 60 12", "quotient", a=672, b=3, solution=[
    "the rectangle of area 672, side 3, split into 300, 300, 60 and 12",
    "number bond: 672 is 300, 300, 60 and 12",
    "(300 ÷ 3) + (300 ÷ 3) + (60 ÷ 3) + (12 ÷ 3) = 100 + 100 + 20 + 4 = 224"])
W("M3 L33 CD P1 1,344", "quotient", a=1344, b=6, solution=[
    "a rectangle of area 1,344 with side 6, the other side ?",
    "split into 1,200, 120 and 24: (1,200 ÷ 6) + (120 ÷ 6) + (24 ÷ 6) = 200 + 20 + 4 = 224"])
W("M3 L33 CD P1 1,344 600 600 60 60 24", "quotient", a=1344, b=6, solution=[
    "the rectangle of area 1,344, side 6, split into 600, 600, 60, 60 and 24",
    "(600 ÷ 6) + (600 ÷ 6) + (60 ÷ 6) + (60 ÷ 6) + (24 ÷ 6) = 100 + 100 + 10 + 10 + 4 = 224"])
W("M3 L33 CD P2", "quotient", a=672, b=3, solution=[
    "a rectangle with side 3; 672 ÷ 3 in long division form",
    "3 × ? hundreds is as close as possible to 6 hundreds: 2 hundreds; 2 written in the hundreds place, length 2 "
    "hundreds",
    "3 × 2 hundreds = 6 hundreds: 600 square units; 6 hundreds − 6 hundreds = 0 hundreds",
    "0 hundreds and 7 tens: 7 tens; 3 × ? tens is as close as possible to 7 tens: 2 tens",
    "3 × 2 tens = 6 tens: 60 square units; 7 tens − 6 tens = 1 ten",
    "1 ten and 2 ones: 12 square units; 3 × 4 ones = 12 ones: length 4 ones, 12 square units",
    "no area remains: the unknown side is 224"])
W("M3 L33 PS 1b", "area_model_divide", kind="solved", side=4, areas=[400, 400, 80, 12], left=0,
  lengths=[100, 100, 20, 3], solution=[
    "number bond: 892 is 400, 400, 80 and 12",
    "(400 ÷ 4) + (400 ÷ 4) + (80 ÷ 4) + (12 ÷ 4)",
    "= 100 + 100 + 20 + 3",
    "= 223"])
W("M3 L33 PS 2a", "quotient", kind="solved", a=960, b=4, solution=[
    "area model: side 4, length 200 and 40, areas 800 and 160",
    "960 ÷ 4 = 240"])
W("M3 L33 PS 2b", "quotient", kind="solved", a=960, b=4, solution=[
    "number bond: 960 is 800 and 160",
    "(800 ÷ 4) + (160 ÷ 4) = 200 + 40 = 240",
    ld(960, 4)])
W("M3 L33 PS 3a", "quotient", kind="solved", a=774, b=3, solution=[
    "area model: side 3, length 200, 50 and 8, areas 600, 150 and 24",
    "774 ÷ 3 = 258"])
W("M3 L33 PS 3b", "quotient", kind="solved", a=774, b=3, solution=[
    "number bond: 774 is 600, 150 and 24",
    "(600 ÷ 3) + (150 ÷ 3) + (24 ÷ 3) = 200 + 50 + 8 = 258"])
W("M3 L33 PS 3c", "quotient", kind="solved", a=774, b=3, solution=[ld(774, 3)])
W("M3 L33 PS 4a", "quotient", kind="solved", a=1584, b=2, solution=[
    "area model: side 2, length 700, 90 and 2, areas 1,400, 180 and 4",
    "1,584 ÷ 2 = 792"])
W("M3 L33 PS 4b", "quotient", kind="solved", a=1584, b=2, solution=[
    "number bond: 1,584 is 1,400, 180 and 4",
    "(1,400 ÷ 2) + (180 ÷ 2) + (4 ÷ 2) = 700 + 90 + 2 = 792"])
W("M3 L33 PS 4c", "quotient", kind="solved", a=1584, b=2, solution=[ld(1584, 2)])

# ------------------------------------------------------------------ Lesson 34 (TE pp. 468-479)
W("M3 L34 AP", "groups_area_expression", kind="solved", k=4, r=10, c=22, solution=[
    "area model: 4 rectangles of 10 by 22 stacked, the side lengths 10, 10, 10, 10 together 40, the other side 22",
    "(4 × 10) × 22"])
W("M3 L34 CD P1", "expr_compare", x="(4 × 10) × 22", y="40 × 22", solution=[
    "the area model has 4 rectangles of 10 by 22; the whole side is 4 × 10 = 40, the other 22",
    "the whole area is (4 × 10) × 22, and it is also 40 × 22",
    "they are equal: 40 × 22 = 4 × 10 × 22 = 10 × 4 × 22"])
W("M3 L34 CD P2", "product", a=40, b=22, solution=[
    "40 × 22 = (4 × 10) × 22 = 4 × (10 × 22)",
    "22 drawn as disks: 2 tens, 2 ones; 10 times as many, arrows to 2 hundreds and 2 tens",
    "4 times as many: 3 more groups of 2 hundreds 2 tens drawn: 8 hundreds 8 tens",
    "4 × (10 × 22) = 880"])
W("M3 L34 CD P2 4 first", "product", a=40, b=22, solution=[
    "40 × 22 = (10 × 4) × 22 = 10 × (4 × 22)",
    "22 drawn as disks: 2 tens, 2 ones; 4 times as many: 8 tens, 8 ones",
    "10 times as many: arrows to 8 hundreds and 8 tens",
    "880"])
W("M3 L34 CD P2 at once", "product", a=40, b=22, solution=[
    "22 drawn as disks: 2 tens, 2 ones; × 40, arrows from 2 tens to 8 hundreds and from 2 ones to 8 tens",
    "880"])
W("M3 L34 CD P3", "product", a=50, b=31, solution=[
    ["50 = 5 × 10: 50 × 31 = 5 × (10 × 31)",
     "31 drawn as disks: 3 tens, 1 one; 10 times as many: 3 hundreds, 1 ten",
     "5 times as many: 4 more groups of 3 hundreds 1 ten: 15 hundreds, 5 tens",
     "10 hundreds changed for 1 thousand: 1 thousand, 5 hundreds, 5 tens = 1,550"],
    ["50 × 31 = 10 × (5 × 31) = 1,550"],
    ["50 × 31 at once: 3 tens to 15 hundreds, 1 one to 5 tens",
     "15 hundreds 5 tens = 1,550"],
])
W("M3 L34 CD P4", "product", a=50, b=31, solution=[
    "50 × 31 = 50 × (30 + 1) = 50 × 30 + 50 × 1",
    "5 tens × 3 tens = 15 hundreds",
    "5 tens × 1 one = 5 tens",
    "15 hundreds + 5 tens = 1,550"])
W("M3 L34 PS 1a", "product", kind="solved", a=30, b=24, solution=[
    "30 × 24 = (3 × 10) × 24",
    "= 3 × (10 × 24)",
    "disks: 24 drawn as 2 tens, 4 ones; arrows × 10 to 2 hundreds, 4 tens; 3 groups of these "
    "circled",
    "= 720"])
W("M3 L34 PS 1b", "product", kind="solved", a=40, b=43, solution=[
    "40 × 43 = (4 × 10) × 43",
    "= 4 × (10 × 43)",
    "disks: 43 drawn as 4 tens, 3 ones; arrows × 10 to 4 hundreds, 3 tens; 4 groups of these "
    "circled",
    "= 1,720"])
W("M3 L34 PS 1c", "product", kind="solved", a=30, b=37, solution=[
    "30 × 37 = (3 × 10) × 37",
    "= 3 × (10 × 37)",
    "disks: 37 drawn as 3 tens, 7 ones; arrows × 10 to 3 hundreds, 7 tens; 3 groups of these "
    "circled",
    "= 1,110"])
W("M3 L34 PS 2a", "product", kind="solved", a=20, b=27, solution=[
    "20 × 27 = (2 × 10) × 27",
    "= 2 × (10 × 27)",
    "disks: 27 drawn as 2 tens, 7 ones; arrows × 10 to 2 hundreds, 7 tens; 2 groups of these "
    "circled",
    "= 540"])
W("M3 L34 PS 2b", "product", kind="solved", a=40, b=31, solution=[
    "40 × 31 = (4 × 10) × 31",
    "= 4 × (10 × 31)",
    "disks: 31 drawn as 3 tens, 1 ones; arrows × 10 to 3 hundreds, 1 tens; 4 groups of these "
    "circled",
    "= 1,240"])
W("M3 L34 PS 3a", "product", kind="solved", a=40, b=34, solution=[
    "= (4 × 10) × 34",
    "= 4 × (10 × 34)",
    "340 × 4 = 1,360 (written vertically)",
    "= 1,360"])
W("M3 L34 PS 3b", "product", kind="solved", a=50, b=43, solution=[
    "= (5 × 10) × 43",
    "= 5 × (10 × 43)",
    "430 × 5 = 2,150 (written vertically)",
    "= 2,150"])
W("M3 L34 PS 4a", "product", kind="solved", a=40, b=34, solution=[
    "= (40 × 30) + (40 × 4)",
    "= 1,200 + 160",
    "= 1,360"])
W("M3 L34 PS 4b", "product", kind="solved", a=60, b=25, solution=[
    "= (60 × 20) + (60 × 5)",
    "= 1,200 + 300",
    "= 1,500"])

# ------------------------------------------------------------------ Lesson 35 (TE pp. 480-491)
W("M3 L35 AP", "product", kind="solved", a=30, b=25, solution=[
    "(3 × 25) × 10",
    "25 drawn as disks: 2 tens, 5 ones; 3 groups: 6 tens, 15 ones",
    "× 10: arrows to 6 hundreds and 15 tens; 10 tens changed for 1 hundred: 7 hundreds, 5 tens",
    "750"])
W("M3 L35 CD P1", "product", a=30, b=25, solution=[
    "30 × 25 = 10 × (3 × 25)",
    "area model 3 by 20 + 5: 3 × 2 tens = 6 tens, 3 × 5 ones = 15 ones; 60 + 15 = 75",
    "the 3 changed to 3 tens: area model 30 by 20 + 5",
    "30 × 5: 3 tens × 5 = 15 tens = 150",
    "30 × 20: 3 tens × 2 tens = 6 hundreds = 600",
    "600 + 150 = 750: 10 times 75"])
W("M3 L35 CD P2", "product", a=60, b=34, solution=[
    tens_area(60, 34),
    "vertically: 34 × 60; partial products 240 (6 tens × 4, the smaller rectangle) and 1,800 (6 tens × 3 tens)",
    "240 + 1,800 = 2,040"])
W("M3 L35 CD P3", "product", a=90, b=34, solution=[
    "area model imagined: 90 by 30 + 4, parts 2,700 and 360",
    "vertically: 34 × 90; 9 tens × 4 = 360; 9 tens × 3 tens = 2,700",
    "360 + 2,700 = 3,060"])
W("M3 L35 PS 1", "product", kind="solved", a=20, b=22, solution=[tens_area(20, 22), tens_vertical(20, 22)])
W("M3 L35 PS 2", "product", kind="solved", a=50, b=41, solution=[tens_area(50, 41), tens_vertical(50, 41)])
W("M3 L35 PS 3", "product", kind="solved", a=60, b=73, solution=[tens_area(60, 73), tens_vertical(60, 73)])
W("M3 L35 PS 4", "product", kind="solved", a=80, b=32, solution=[tens_area(80, 32), tens_vertical(80, 32)])
W("M3 L35 PS 5", "product", kind="solved", a=70, b=54, solution=[tens_area(70, 54), tens_vertical(70, 54)])
W("M3 L35 PS 6", "product", kind="solved", a=30, b=68, solution=[tens_vertical(30, 68)])
W("M3 L35 PS 7", "product", kind="solved", a=60, b=34, solution=[tens_vertical(60, 34)])
W("M3 L35 PS 8", "product", kind="solved", a=40, b=55, solution=[tens_vertical(40, 55)])
W("M3 L35 PS 9", "product", kind="solved", a=80, b=55, solution=[tens_vertical(80, 55)])

# ------------------------------------------------------------------ Lesson 36 (TE pp. 491-502)
W("M3 L36 AP", "product", kind="solved", a=30, b=35, solution=[
    "area model: 30 by 30 + 5; 30 × 30: 3 tens × 3 tens = 9 hundreds; 30 × 5: 3 tens × 5 ones = 15 tens",
    "vertically: 35 × 30; partial products 150 and 900; sum 1,050"])
W("M3 L36 CD P1", "product", a=34, b=35, solution=[
    "area model: side 4 + 30, other side 30 + 5; parts 4 × 30 (4 ones × 3 tens), 4 × 5 (4 ones × 5 ones), "
    "30 × 30 (3 tens × 3 tens), 30 × 5 (3 tens × 5 ones)",
    "34 × 35 = (4 × 5) + (4 × 30) + (30 × 5) + (30 × 30)",
    "= 20 ones + 12 tens + 15 tens + 9 hundreds",
    "= 20 + 120 + 150 + 900",
    "= 1,190"])
W("M3 L36 CD P2", "product", a=23, b=31, solution=[
    "area model: side 3 + 20, other side 30 + 1; parts 3 × 30 = 9 tens, 3 × 1 = 3 ones, 20 × 30 = 6 hundreds, "
    "20 × 1 = 2 tens",
    "23 × 31 = (3 × 1) + (3 × 30) + (20 × 1) + (20 × 30)",
    "vertically: 31 × 23; partial products 3, 90, 20, 600, each joined by an arrow to its rectangle",
    "3 + 90 + 20 + 600 = 713"])
W("M3 L36 CD P3", "product", a=26, b=34, solution=[
    "area model: side 6 + 20, other side 30 + 4",
    "6 ones × 4 ones = 24 ones; 6 ones × 3 tens = 18 tens; 2 tens × 4 ones = 8 tens; 2 tens × 3 tens = 6 hundreds; "
    "each recorded under 34 × 26 and in its rectangle",
    "24 + 180 + 80 + 600 = 884"])
W("M3 L36 CD P4", "product", a=26, b=34, solution=[
    "the area model pictured in the mind: 6 by 30 is 180, 6 by 4 is 24, 20 by 30 is 600, 20 by 4 is 80",
    "vertically: 34 × 26",
    "6 ones × 4 ones = 24 ones",
    "6 ones × 3 tens = 18 tens = 180",
    "2 tens × 4 ones = 8 tens",
    "2 tens × 3 tens = 6 hundreds",
    "24 + 180 + 80 + 600 = 884"])
W("M3 L36 PS 2a", "product", kind="solved", a=14, b=22, solution=[four_area(14, 22), four_vertical(14, 22)])
W("M3 L36 PS 3", "product", kind="solved", a=25, b=32, solution=[four_area(25, 32), four_vertical(25, 32)])
W("M3 L36 PS 4", "product", kind="solved", a=35, b=42, solution=[four_area(35, 42), four_vertical(35, 42)])
W("M3 L36 PS 5", "product", kind="solved", a=42, b=11, solution=[four_vertical(42, 11)])
W("M3 L36 PS 6", "product", kind="solved", a=46, b=11, solution=[four_vertical(46, 11)])

# ------------------------------------------------------------------ Lesson 37 (TE pp. 503-514)
W("M3 L37 AP", "partial_products_check", kind="solved", a=24, b=56, parts=[24, 200, 12, 100], total=336, solution=[
    "the area model (side 4 + 20, other side 50 + 6) is drawn correctly",
    "20 × 6 is written as 12; it should be 120, since 2 tens × 6 = 12 tens = 120",
    "20 × 50 is written as 100; it should be 1,000, since 2 tens × 5 tens = 10 hundreds = 1 thousand",
    "so 336 is not correct"])
W("M3 L37 CD P1", "product", a=26, b=35, solution=[
    "area model: side 6 + 20, other side 30 + 5; parts 180, 30, 600, 100",
    four_vertical(26, 35) + ", each joined by an arrow to its rectangle",
    "the top row (the 6 row) shaded: 30 + 180 = 210, and 6 × 35 = 210 (worked aside)",
    "the bottom row: 100 + 600 = 700, and 20 × 35 = 700 (worked aside: partial products 100 and 600)",
    "area model with two parts: 6 × 35 = 210 and 20 × 35 = 700",
    "210 + 700 = 910"])
W("M3 L37 CD P2", "product", a=43, b=67, solution=[
    "area model: side 3 + 40, other side 67; parts 3 × 67 = 201 and 40 × 67 = 2,680",
    "vertically: 67 × 43; partial products 201 and 2,680, joined by arrows to their rectangles",
    "worked aside: 67 × 3 = 201; 67 × 40 with partial products 280 and 2,400, 2,680",
    "201 + 2,680 = 2,881"])
W("M3 L37 CD P3", "product", a=24, b=36, solution=[
    "area model: side 4 + 20, other side 36; parts 4 × 36 and 20 × 36"] + two_vertical(24, 36))
W("M3 L37 CD P4", "product", a=37, b=49, solution=[
    "area model pictured in the mind: side 7 + 30, other side 49"] + two_vertical(37, 49))
W("M3 L37 PS 1", "product", kind="solved", a=14, b=12, solution=[
    ["area model: side 4 + 10, other side 10 + 2; parts 4 ones × 1 ten, 4 ones × 2 ones, 1 ten × 1 ten, 1 ten × 2 ones",
     "vertically: 12 × 14; partial products 8, 40, 20, 100; sum 168"],
    ["area model: side 4 + 10, other side 12; parts 4 × 12 and 10 × 12",
     "vertically: 12 × 14; partial products 48 (4 ones × 12 ones) and 120 (1 ten × 12 ones); sum 168"],
])
W("M3 L37 PS 2", "product", kind="solved", a=32, b=43, solution=[
    ["area model: side 2 + 30, other side 40 + 3; parts 2 ones × 4 tens, 2 ones × 3 ones, 3 tens × 4 tens, 3 tens × 3 ones",
     "vertically: 43 × 32; partial products 6, 80, 90, 1,200; sum 1,376"],
    ["area model: side 2 + 30, other side 43; parts 2 × 43 and 30 × 43",
     "vertically: 43 × 32; partial products 86 (2 ones × 43 ones) and 1,290 (3 tens × 43 ones; worked aside: 43 × 30, partial products 90 and 1,200); sum 1,376"],
])
W("M3 L37 PS 3", "product", kind="solved", a=57, b=15, solution=[
    "area model: side 7 + 50, other side 15; parts 7 × 15 and 50 × 15, joined by arrows to the partial products"]
  + two_vertical(57, 15))
W("M3 L37 PS 4a", "product", kind="solved", a=46, b=25, solution=two_vertical(46, 25))
W("M3 L37 PS 4b", "product", kind="solved", a=62, b=18, solution=two_vertical(62, 18))
W("M3 L37 PS 4c", "product", kind="solved", a=46, b=39, solution=two_vertical(46, 39))
W("M3 L37 PS 4d", "product", kind="solved", a=23, b=78, solution=two_vertical(23, 78))

# ------------------------------------------------------------------ Lesson 38 (TE pp. 515-527)
W("M3 L38 AP", "product", kind="solved", a=22, b=42, solution=[
    "area model: side 2 + 20, other side 42; parts 2 × 42 and 20 × 42",
    "vertically: 42 × 22; partial products 84 and 840; sum 924"])
W("M3 L38 CD P1", "product", a=22, b=42, solution=[
    "vertically: 42 × 22",
    "first partial product 2 × 42: 2 ones × 2 ones = 4 ones; 2 ones × 4 tens = 8 tens: 84, arrow to the 2 by 42 "
    "rectangle",
    "second partial product 2 tens × 4 tens 2 ones: 2 tens × 2 ones = 4 tens, written 40; 2 tens × 4 tens = "
    "8 hundreds: 840, arrow to the 20 by 42 rectangle",
    "84 + 840 = 924"])
W("M3 L38 CD P2", "product", a=29, b=62, solution=[
    "vertically: 62 × 29",
    "9 sixty-twos: 9 ones × 2 ones = 18 ones; 1 ten written on the line under the tens place, 8 in the ones place",
    "9 ones × 6 tens = 54 tens; 54 tens + 1 ten = 55 tens; the regrouped 1 crossed off: 558",
    "20 sixty-twos: 2 tens × 2 ones = 4 tens, written 40; 2 tens × 6 tens = 12 hundreds: 1,240",
    "558 + 1,240 = 1,798"])
W("M3 L38 CD P3", "product", a=46, b=63, solution=[
    "vertically: 63 × 46",
    "6 × 63: 6 ones × 3 ones = 18 ones; 1 ten written on the line, 8 in the ones place",
    "6 ones × 6 tens = 36 tens; with the 1 ten, 37 tens; the 1 crossed off: 378",
    "40 × 63: 4 tens × 3 ones = 12 tens = 1 hundred 2 tens; 1 written in the hundreds column, 2 tens as 20",
    "4 tens × 6 tens = 24 hundreds; with the 1 hundred, 25 hundreds; the 1 crossed off: 2,520",
    "378 + 2,520 = 2,898"])
W("M3 L38 PS 1", "product", kind="solved", a=23, b=54, solution=[
    "area model: side 3 + 20, other side 54; parts 3 × 54 and 20 × 54",
    "23 × 54 = (3 × 54) + (20 × 54)"] + two_vertical(23, 54))
W("M3 L38 PS 2", "product", kind="solved", a=46, b=54, solution=[
    "area model: side 6 + 40, other side 54; parts 6 × 54 and 40 × 54",
    "46 × 54 = (6 × 54) + (40 × 54)"] + two_vertical(46, 54))
W("M3 L38 PS 3", "product", kind="solved", a=55, b=47, solution=[
    "area model: side 5 + 50, other side 47; parts 5 × 47 and 50 × 47",
    "55 × 47 = (5 × 47) + (50 × 47)"] + two_vertical(55, 47))
W("M3 L38 PS 4", "product", kind="solved", a=45, b=58, solution=two_vertical(45, 58))
W("M3 L38 PS 5", "product", kind="solved", a=55, b=82, solution=std_mult(55, 82))
W("M3 L38 PS 6", "product", kind="solved", a=53, b=63, solution=std_mult(53, 63))
W("M3 L38 PS 7", "product", kind="solved", a=84, b=73, solution=std_mult(84, 73))

# ------------------------------------------------------------------ End-of-Module Assessment (TE pp. 527-538)
W("M3 EMA 1", "greatest_multiple_below", kind="solved", k=7, n=60, solution=[
    "multiples of 7: 7, 14, 21, 28, 35, 42, 49, 56, 63",
    "56 is the greatest less than 60"])
W("M3 EMA 3a", "quotient", kind="solved", a=3600, b=9, solution=[
    "36 hundreds ÷ 9 = 4 hundreds",
    "= 400"])
W("M3 EMA 3b", "share_of_groups", kind="solved", g=3, x=96, k=4, solution=[
    "tape diagram: 3 × 96 in 4 equal units, one unit ?",
    "96 × 3 = 288",
    "area model: side 4, length 70 + 2, areas 280 and 8",
    "long division 288 ÷ 4: 70 written, 280 subtracted, 8 left; 2 written, 8 subtracted, 0 left",
    "70 + 2 = 72 each"])
W("M3 EMA 4a", "quotient_remainder", kind="solved", a=427, b=3, solution=disks(427, 3))
W("M3 EMA 4b", "quotient_remainder", kind="solved", a=427, b=3, solution=[ld(427, 3), chk(427, 3)])
W("M3 EMA 5a", "quotient", kind="solved", a=5316, b=3, solution=[ld(5316, 3), chk(5316, 3)])
W("M3 EMA 5b", "quotient_remainder", kind="solved", a=3809, b=5, solution=[ld(3809, 5), chk(3809, 5)])
W("M3 EMA 5c", "product", kind="solved", a=29, b=56, solution=[four_area(29, 56), four_vertical(29, 56)])
W("M3 EMA 5d", "product", kind="solved", a=17, b=43, solution=[four_area(17, 43), four_vertical(17, 43)])
W("M3 EMA 6a", "rect_area_lw", kind="solved", l=42, w=39, solution=[
    four_area(39, 42),
    four_vertical(39, 42),
    "1,638 square meters",
    "estimate: 42 × 39 ≈ 40 × 40 = 1,600; 1,638 is close to 1,600, so it is reasonable"])
W("M3 EMA 6b", "times_as_many_more_than", kind="solved", a=48, k=12, solution=[
    "tape diagram: the smaller amount 1 unit of 48; the larger 12 units, 12 × 48; the 11 units beyond the first "
    "marked p",
    four_area(12, 48),
    four_vertical(12, 48),
    "576 − 48 = 528",
    "p = 528"])
W("M3 EMA 6c", "containers_needed", kind="solved", a=127, b=3, k=8, solution=[
    "tape diagram: 127 × 3 as units of 8, how many ?, a remainder shaded",
    "127 × 3 = 381",
    ld(381, 8),
    chk(381, 8),
    "47 full containers hold only 376; 5 more are left, so 48 are needed"])
W("M3 EMA 6d", "ordered_factor_pairs", kind="solved", n=28, solution=[
    "28 = 1 × 28",
    "28 = 28 × 1",
    "28 = 2 × 14",
    "28 = 14 × 2",
    "28 = 4 × 7",
    "28 = 7 × 4",
    "the ordered pairs: (1, 28), (28, 1), (2, 14), (14, 2), (4, 7), (7, 4)"])
