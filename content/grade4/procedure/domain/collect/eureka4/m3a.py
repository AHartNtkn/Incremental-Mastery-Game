"""Eureka Math grade 4, Module 3: Multi-Digit Multiplication and Division (Teacher Edition, 2015), Lessons 1-19
and the Mid-Module Assessment. See __init__.py for how each problem is written."""
from forms import form
from eureka4 import make

W = make(3)

_PLACES = ["ones", "tens", "hundreds", "thousands", "ten thousands"]
_PLACE1 = ["one", "ten", "hundred", "thousand", "ten thousand"]


def _std(n, d):
    """The line for the standard algorithm n × d as the edition writes it: the regrouped units written on the
    line and crossed out once added, then the product."""
    out, c, k = [], 0, 0
    for k, g in enumerate(reversed(str(n))):
        c = int(g) * d + c
        c //= 10
        if c and k + 1 < len(str(n)):
            out.append(f"{c} {(_PLACE1 if c == 1 else _PLACES)[k + 1]}")
    each = "each " if len(out) > 1 else ""
    reg = f"; the regrouped {' and '.join(out)} written on the line, {each}crossed out once added" if out else ""
    return f"standard algorithm: {n:,} × {d}{reg}; {n * d:,}"


form("rect_sides_from_area_perimeter", "a rectangle's area and perimeter (whole-number sides)",
     "its length and width")
form("rect_perimeter_from_area_side", "a rectangle's area and one side length", "its perimeter")
form("rect_areas_sum", "several rectangles' lengths and widths", "their total area")
form("rect_scaled_ratio", "a rectangle's length and width, a whole number k (a second rectangle has each side k "
     "times as long) and a measure (perimeter or area)",
     "how many times the first rectangle's measure the second's is")
form("rect_scaled_perimeter", "a rectangle's length and perimeter, and a whole number k",
     "the perimeter of a rectangle whose length and width are each k times as long")
form("rect_area_left", "a rectangle's width w and a whole number k (its length is k times w), and a smaller "
     "rectangle's length and width", "the area of the larger rectangle not covered by the smaller")
form("rect_side_from_area_times", "an area A, a whole number k (A is k times a rectangle's area) and one side of "
     "that rectangle", "the rectangle's other side")
form("times_as_many_difference", "an amount a and whole numbers k1 < k2",
     "how much more k2 times a is than k1 times a")
form("count_times_total_cost", "a price p, a count n, and a whole number k (a second count is k times n)",
     "the cost of both counts together")
form("times_as_many_in_unit", "an amount a in a unit, a whole number k, and how many of a smaller unit make "
     "one of that unit", "k times a, in the smaller unit")
form("times_as_many_less", "an amount a, a whole number k and an amount d", "the amount d less than k times a")
form("groups_total_less_many", "k equal groups of size x, and amounts taken away from their total",
     "how much is left")
form("times_plus_then_part_plus_times", "an amount a, whole numbers k1 and k2 and an amount d: b is k1 times a, "
     "c is d more than b, and e is k2 times c", "c and e together")
form("missing_part_groups", "a total t, k equal parts of size x, and other known parts", "the one unknown part")
form("times_as_many_then_less_total", "an amount a, a whole number k and an amount d: b is k times a, c is d "
     "less than b", "a, b and c together")
form("array_part_plus_times", "r rows of c, and a whole number k: a second amount is k times r × c",
     "the two amounts together")
form("rect_scaled_sides", "a rectangle's length and width, and whole numbers k_l and k_w",
     "the sides of a rectangle k_l times as long and k_w times as wide")
form("rect_perimeters_difference", "two rectangles' lengths and widths",
     "how much greater the second's perimeter is than the first's")
form("groups_scaled_total", "a count of groups g and a group size x, and whole numbers k_g and k_x",
     "the total of k_g times as many groups, each k_x times as large")
form("times_as_many_chain_total", "an amount a and whole numbers k1, k2: b is k1 times a, c is k2 times b",
     "a, b and c together")
form("groups_of_size", "a total t and a group size x", "how many groups of x, and how many are left over")
form("full_groups_count", "a total t and a group size x", "how many full groups of x the total makes before "
     "what is left is less than x")
form("groups_of_size_units", "an amount in a unit, a group size in a smaller unit, and how many of the smaller "
     "unit make one of the larger", "how many groups, and how much is left over")
form("groups_of_size_used", "a total t and a group size x", "how much of t the full groups of x use, and how "
     "much is left")
form("division_claim_check", "a division a ÷ b and a claimed quotient and remainder",
     "whether the claim is right, and if not, what is wrong and the right quotient and remainder")
form("division_needs_regroup", "a division a ÷ b of a two-digit whole number",
     "whether a ten has to be changed for ones to divide it equally")
form("rect_area_from_perimeter_ratio", "a rectangle's perimeter P and a whole number k (its length is k times "
     "its width)", "its area")

def _ld(n, d):
    """Long division n ÷ d as the edition records it: for each place from the largest, the units divided,
    the units distributed (quotient digit × d) and what is left, carried down with the next place."""
    digits, out, r, started = str(n), [], 0, False
    for k, g in enumerate(digits):
        place = _PLACES[len(digits) - 1 - k]
        cur = r * 10 + int(g)
        q = cur // d
        if not started and q == 0 and k < len(digits) - 1:
            r = cur
            continue
        started = True
        if out and cur >= 10 and cur // 10:
            pr = (_PLACE1 if cur // 10 == 1 else _PLACES)[len(digits) - k]
            out.append(f"the {cur // 10} {pr} left changed for {cur // 10 * 10} {place}, with the {g} {place}: "
                       f"{cur} {place}")
        r = cur - q * d
        unit = (_PLACE1 if q == 1 else _PLACES)[len(digits) - 1 - k]
        out.append(f"{cur} {place} ÷ {d} = {q} {unit}; {q} × {d} = {q * d}; {cur} − {q * d} = {r}")
    tail = f" R{r}" if r else ""
    return "long division: " + "; then ".join(out) + f"; {n // d}{tail}"


def _check(n, d):
    q, r = divmod(n, d)
    return f"check: {q} × {d} = {q * d}" + (f"; {q * d} + {r} = {n}" if r else "")


# ------------------------------------------------------------------ Lesson 1 (TE pp. 17-31)
W("M3 L1 CD P1 area", "rect_area_lw", l=7, w=4, solution=[
    "a 4 by 7 rectangle drawn on grid paper",
    "the squares inside can be counted, or length times width: 4 × 7 = 28",
    "area: 28 square units"])
W("M3 L1 CD P1 perimeter", "rect_perimeter", l=7, w=4, solution=[
    "a 4 by 7 rectangle drawn on grid paper",
    "count the unit lengths while tracing around the outside: 22",
    "perimeter: 22 units"])
W("M3 L1 CD P2 3 by 9", "rect_perimeter", l=9, w=3, solution=[
    ["3 + 9 + 3 + 9 = 24 (or 3 + 3 + 9 + 9 = 24; the order of adding does not matter)",
     "perimeter: 24 units"],
    ["one width and one length together: 3 + 9 = 12, half the way around",
     "P = 2 × (l + w): 12 × 2 = 24",
     "perimeter: 24 units"],
])
W("M3 L1 CD P2 2 by 4", "rect_perimeter", l=4, w=2, solution=[
    "2 + 4 = 6",
    "6 × 2 = 12",
    "check by another formula: double 2 is 4, double 4 is 8, 4 + 8 = 12",
    "perimeter: 12 units"])
W("M3 L1 CD P2 unknown length", "rect_side_from_perimeter", P=26, l=5, solution=[
    ["sketch: width labelled 5, length labelled x",
     "the opposite side is also 5: 26 − 10 = 16 for the two lengths",
     "the two lengths are equal: 8 + 8 = 16, so x = 8"],
    ["sketch: width labelled 5, length labelled x",
     "length + width is half the perimeter: 26 ÷ 2 = 13",
     "x + 5 = 13, or 13 − 5 = x, so x = 8"],
])
W("M3 L1 CD P3 area", "rect_area_lw", l=9, w=3, solution=[
    ["3 by 9 rectangle on grid paper: count every square, 1 to 27",
     "area: 27 square units"],
    ["3 by 9 rectangle on grid paper: skip-count the rows of 3: 3, 6, 9, ..., 27",
     "area: 27 square units"],
    ["3 by 9 rectangle on grid paper: 9 rows of 3 is an array, 9 × 3 = 27",
     "area: 27 square units"],
])
W("M3 L1 CD P3 width", "rect_side_from_area", A=50, side=10, solution=[
    ["sketch: area labelled 50 sq cm, length 10 cm, width w",
     "A = l × w: 50 = 10 × w",
     "10 × 5 = 50, so the width is 5 cm"],
    ["sketch: area labelled 50 sq cm, length 10 cm, width w",
     "A = l × w: 50 = 10 × w",
     "divide: 50 ÷ 10 = 5, so w = 5 cm"],
])
W("M3 L1 CD P4 3 by 8", "rect_perimeter", l=8, w=3, solution=[
    "sketch: 3 by 8 rectangle",
    "P = 2 × (3 + 8)",
    "P = 2 × 11",
    "P = 22 units"])
W("M3 L1 CD P4 4 by 6", "rect_perimeter", l=6, w=4, solution=[
    "sketch: 4 by 6 rectangle",
    "P = 2 × (4 + 6)",
    "P = 20 units"])
W("M3 L1 PS 1 A perimeter", "rect_perimeter", kind="solved", l=7, w=9, solution=[
    "P = 2 × (l + w)",
    "P = 2 × 16",
    "16 + 16 = 32",
    "P = 32 units"])
W("M3 L1 PS 1 A area", "rect_area_lw", kind="solved", l=7, w=9, solution=[
    "A = l × w",
    "A = 7 × 9",
    "A = 63 square units"])
W("M3 L1 PS 1 B perimeter", "rect_perimeter", kind="solved", l=9, w=6, solution=[
    "P = 2 × (l + w)",
    "P = 2 × 15",
    "15 + 15 = 30",
    "P = 30 units"])
W("M3 L1 PS 1 B area", "rect_area_lw", kind="solved", l=9, w=6, solution=[
    "A = l × w",
    "A = 9 × 6",
    "A = 54 square units"])
W("M3 L1 PS 2a perimeter", "rect_perimeter", kind="solved", l=6, w=5, solution=[
    "P = 2 × (l + w)",
    "P = 2 × 11",
    "P = 22 cm"])
W("M3 L1 PS 2a area", "rect_area_lw", kind="solved", l=6, w=5, solution=[
    "A = l × w",
    "A = 6 × 5 = 30",
    "A = 30 sq cm"])
W("M3 L1 PS 2b perimeter", "rect_perimeter", kind="solved", l=8, w=3, solution=[
    "P = 2 × (l + w)",
    "P = 2 × 11",
    "P = 22 cm"])
W("M3 L1 PS 2b area", "rect_area_lw", kind="solved", l=8, w=3, solution=[
    "A = l × w",
    "A = 3 × 8 = 24",
    "A = 24 sq cm"])
W("M3 L1 PS 3a", "rect_perimeter", kind="solved", l=166, w=99, solution=[
    "166 + 99 = 265, added in columns",
    "265 + 265 = 530, added in columns",
    "P = 2 × (l + w)",
    "P = 2 × 265 = 530",
    "P = 530 m"])
W("M3 L1 PS 3b", "rect_perimeter", kind="solved", l="1 m 50 cm", w="75 cm", solution=[
    "150 cm + 75 cm = 225 cm, added in columns",
    "225 + 225 = 450, added in columns",
    "P = 2 × (l + w)",
    "P = 2 × 225",
    "P = 450",
    "P = 450 cm, or 4 m 50 cm"])
W("M3 L1 PS 4a", "rect_side_from_area", kind="solved", A=80, side=8, solution=[
    "A = l × w",
    "A = 8 × w",
    "80 = 8 × x",
    "x = 10"])
W("M3 L1 PS 4b", "rect_side_from_area", kind="solved", A=49, side=7, solution=[
    "A = l × w",
    "A = 7 × w",
    "49 = 7 × x",
    "x = 7"])
W("M3 L1 PS 5a", "rect_side_from_perimeter", kind="solved", P=120, l=20, solution=[
    "P = 2l + 2w",
    "2l = 20 + 20 = 40",
    "120 = 40 + 2w",
    "120 − 40 = 80",
    "80 = 2w",
    "80 ÷ 2 = w",
    "40 = w",
    "x = 40 cm"])
W("M3 L1 PS 5b", "rect_side_from_perimeter", kind="solved", P=1000, l=250, solution=[
    "P = 2l + 2w",
    "2w = 250 + 250 = 500",
    "1,000 = 2l + 500",
    "1,000 − 500 = 500",
    "500 = 2l",
    "500 ÷ 2 = l",
    "250 = l",
    "x = 250 m"])
for _part, _P, _l, _w in (("a", 20, 6, 4), ("b", 28, 2, 12)):
    W(f"M3 L1 PS 6{_part}", "rect_sides_from_area_perimeter", kind="solved", A=24, P=_P, solution=[
        "A = 24 = l × w",
        "table of whole-number widths and lengths with product 24: 1 and 24, 2 and 12, 3 and 8, 4 and 6",
        "1 and 24: P = 2 × (l + w) = 2 × 25 = 50",
        "2 and 12: P = 2 × (l + w) = 2 × 14 = 28",
        "3 and 8: P = 2 × (l + w) = 2 × 11 = 22",
        "4 and 6: P = 2 × (l + w) = 2 × 10 = 20",
        f"the pair whose perimeter is {_P}: l = {_l}, w = {_w}"])

# ------------------------------------------------------------------ Lesson 2 (TE pp. 32-48)
W("M3 L2 AP area", "rect_area_lw", kind="solved", l=4, w=3, solution=[
    "sketch: rectangle 4 ft by 3 ft",
    "A = 3 ft × 4 ft",
    "A = 12 square ft"])
W("M3 L2 AP perimeter", "rect_perimeter", kind="solved", l=4, w=3, solution=[
    "P = 2 × (4 + 3)",
    "P = 2 × 7 ft",
    "P = 14 ft"])
W("M3 L2 AP extension", "rect_areas_sum", kind="solved", rects=[[4, 3], [8, 6]], solution=[
    "sketch: rectangle 8 ft by 6 ft",
    "A = 6 × 8",
    "A = 48 square ft",
    "48 + 12 = 60 (12 square ft the area of the 4 ft by 3 ft rectangle)",
    "together: 60 square feet"])
W("M3 L2 CD P1", "times_as_many", a=1, k=3, solution=[
    "3 square-inch tiles in a row: the width is 1 inch, the length 3 inches"])
W("M3 L2 CD P1 three times 3", "times_as_many", a=3, k=3, solution=[
    "3 more tiles: 2 times as long, 6 inches",
    "3 more tiles: 3 times as long, 9 inches",
    "3 times as long as 3 inches is 3 × 3 inches"])
W("M3 L2 CD P1 repeat", "times_as_many", a=3, k=3, solution=[
    "tiles: 3 rows of 9 square-inch tiles",
    "w = 3 in",
    "l = 3 × 3 in = 9 in"])
W("M3 L2 CD P2 length", "times_as_many", a=2, k=3, solution=[
    "a vertical segment 2 m",
    "a 2 m by 2 m square on it; then 2 such segments along the length; then 3",
    "3 segments of 2 m: 3 × 2 m = 6 m"])
W("M3 L2 CD P2 perimeter", "rect_perimeter", l=6, w=2, note="length 6 m from CD P2 length", solution=[
    "double the sum of 6 m and 2 m: 16 m"])
W("M3 L2 CD P2 area", "rect_area_lw", l=6, w=2, note="length 6 m from CD P2 length", solution=[
    "6 m × 2 m = 12 square m"])
W("M3 L2 CD P3 width", "rect_side_from_area", A=18, side=6, solution=[
    "sketch: side 6 m, area 18 square m",
    "A = l × w or A ÷ l = w",
    "18 ÷ 6 = 3",
    "the width is 3 m"])
W("M3 L2 CD P3 new width", "times_as_many", a=3, k=4, note="width 3 m from CD P3 width", solution=[
    "sketch: side 6 m, 4 copies of the 6 m by 3 m rectangle side by side",
    "3 m × 4 = 12 m"])
W("M3 L2 CD P3 perimeter", "rect_perimeter", l=12, w=6, note="sides 6 m and 12 m from CD P3", solution=[
    "P = 2 × (l + w)",
    "2 × (6 + 12)",
    "2 × 18 = 36 meters",
    "the perimeter is 36 m"])
W("M3 L2 CD P4 width", "rect_side_from_area", A=8, side=4, solution=[
    "8 ÷ 4 = 2",
    "the width is 2 m"])
W("M3 L2 CD P4 perimeter 4 by 2", "rect_perimeter", l=4, w=2, solution=[
    "sketch: 4 m by 2 m, 8 sq m",
    "P = 2 × (l + w)",
    "= 2 × 6 m",
    "= 12 meters"])
W("M3 L2 CD P4 perimeter 8 by 4", "rect_perimeter", l=8, w=4, note="sides twice 4 m and 2 m", solution=[
    "sketch: 8 m by 4 m, split by dashed lines into 4 copies of the 4 m by 2 m rectangle",
    "P = 2 × (l + w)",
    "= 2 × 12 m",
    "= 24 meters"])
W("M3 L2 CD P4 perimeter ratio", "rect_scaled_ratio", l=4, w=2, k=2, measure="perimeter", solution=[
    "perimeters 12 m and 24 m",
    "the length doubled and the width doubled, so the perimeter doubled: 12 m × 2 = 24 m"])
W("M3 L2 CD P4 perimeter 12 by 6", "rect_perimeter", l=12, w=6, note="sides 3 times 4 m and 2 m", solution=[
    "sketch: 12 m by 6 m, split by dashed lines into 9 copies of the 4 m by 2 m rectangle",
    "P = 2 × (12 + 6)",
    "= 2 × 18 m",
    "= 36 meters",
    "12 meters × 3 = 36 meters"])
W("M3 L2 CD P4 area 8 by 4", "rect_area_lw", l=8, w=4, solution=[
    "A = 8 m × 4 m",
    "A = 32 square meters"])
W("M3 L2 CD P4 area 12 by 6", "rect_area_lw", l=12, w=6, solution=[
    "A = 12 m × 6 m",
    "A = 72 square meters"])
W("M3 L2 CD P4 area ratio 2", "rect_scaled_ratio", l=4, w=2, k=2, measure="area", solution=[
    "areas 8 sq m and 32 sq m",
    "the length is doubled and the width is doubled: 2 × 2 = 4, so the area is 4 times as large",
    "the smaller rectangle fits inside the larger 4 times: 8 sq m × 4 = 32 sq m"])
W("M3 L2 CD P4 area ratio 3", "rect_scaled_ratio", l=4, w=2, k=3, measure="area", solution=[
    "areas 8 sq m and 72 sq m",
    "the length and width tripled, and 3 × 3 = 9",
    "the area is 9 times as large"])
W("M3 L2 PS 1a", "times_as_many", kind="solved", a=4, k=3, solution=[
    "diagram: width 4 ft; the length marked as 3 parts of 4 ft, braced 12 ft"])
W("M3 L2 PS 1b", "rect_perimeter", kind="solved", l=12, w=4, note="length 12 ft from 1a", solution=[
    "P = 2 × (l + w)",
    "= 2 × (12 + 4)",
    "= 2 × 16",
    "= 32",
    "P = 32 feet"])
W("M3 L2 PS 2a", "times_as_many", kind="solved", a=5, k=6, solution=[
    "diagram: width 5 in; the length drawn as 6 parts of 5 in, braced 30 in"])
W("M3 L2 PS 2b perimeter", "rect_perimeter", kind="solved", l=30, w=5, note="length 30 in from 2a", solution=[
    "P = 2 × (l + w)",
    "= 2 × (30 + 5)",
    "= 2 × 35",
    "= 70",
    "P = 70 in"])
W("M3 L2 PS 2b area", "rect_area_lw", kind="solved", l=30, w=5, note="length 30 in from 2a", solution=[
    "A = l × w",
    "= 30 × 5",
    "= 3 tens × 5",
    "= 15 tens",
    "= 150",
    "A = 150 square in"])
W("M3 L2 PS 3a", "rect_side_from_area", kind="solved", A=42, side=7, solution=[
    "sketch: area 42 sq cm, side 7 cm, other side w",
    "A = l × w",
    "A ÷ l = w",
    "42 ÷ 7 = 6",
    "w = 6 cm"])
W("M3 L2 PS 3b", "times_as_many", kind="solved", a=6, k=3, note="width 6 cm from 3a", solution=[
    "diagram: side 7 cm; the other side drawn as 3 parts of 6 cm, braced 18 cm"])
W("M3 L2 PS 3c", "rect_perimeter", kind="solved", l=18, w=7, note="sides 7 cm and 18 cm from 3b", solution=[
    "P = 2 × (l + w)",
    "= 2 × (7 + 18)",
    "= 2 × 25",
    "P = 50 cm"])
W("M3 L2 PS 4a", "rect_perimeter_from_area_side", kind="solved", A=20, side=5, solution=[
    "diagram: side 5 ft, area 20 sq ft",
    "A ÷ l = w",
    "20 ÷ 5 = 4",
    "w = 4 ft",
    "P = 2 × (l + w)",
    "= 2 × (5 + 4)",
    "= 2 × 9",
    "= 18",
    "P = 18 ft"])
W("M3 L2 PS 4b", "rect_perimeter", kind="solved", l=10, w=8, note="sides twice 5 ft and 4 ft (4a)", solution=[
    "diagram: 10 ft by 8 ft, split by dashed lines into 4 copies of the 5 ft by 4 ft rectangle",
    "P = 2 × (l + w)",
    "= 2 × (10 + 8)",
    "= 2 × 18",
    "= 36",
    "P = 36 ft"])
W("M3 L2 PS 4d", "rect_area_lw", kind="solved", l=10, w=8, note="sides from 4b", solution=[
    "A = l × w",
    "A = 10 × 8",
    "= 80",
    "A = 80 sq ft"])
W("M3 L2 PS 4e", "times_as_many_find_k", kind="solved", a=20, b=80, note="areas of the two rectangles, 4a and 4d",
  solution=[
    "areas: 20 sq ft and 80 sq ft",
    "picture: the larger rectangle holds 4 copies of the smaller",
    "80 sq ft is 4 times 20 sq ft"])

# ------------------------------------------------------------------ Lesson 3 (TE pp. 49-63)
W("M3 L3 CD P1", "rect_scaled_perimeter", l=4, P=14, k=5, solution=[
    "the smaller rectangle: length 4 ft, P = 14 ft",
    "14 − 4 − 4 = 6",
    "6 ÷ 2 = 3",
    "width = 3 ft",
    "the larger rectangle: length marked as 5 parts of 4, 5 × 4 = 20; width as 5 parts of 3, 5 × 3 = 15",
    "P = 2 × (15 + 20)",
    "P = 2 × (35)",
    "P = 70 ft"])
W("M3 L3 CD P2", "rect_area_left", w=5, k=2, inner=[6, 3], solution=[
    "diagram: width 5 ft, length 2 parts of 5 ft, 10 ft; the 6 ft by 3 ft rectangle drawn inside it",
    "10 ft × 5 ft = 50 square ft",
    "6 ft × 3 ft = 18 square ft",
    "50 − 18 = 32",
    "32 square feet left"])
W("M3 L3 CD P3", "rect_side_from_area_times", A=90, k=9, side=2, solution=[
    "90 square ft ÷ 9 = 10 square ft",
    "sketch: rectangle of 10 square ft, side 2 ft, other side 5 ft",
    "10 square ft ÷ 2 ft = 5 ft",
    "the length is 5 feet"])
W("M3 L3 CD P4", "rect_area_from_perimeter_ratio", P=30, k=4, solution=[
    "diagram: length 4 times the width; around the rectangle 10 equal parts, P = 30 ft",
    "P = 2 × (l + w); width = 1 unit, length = 4 units, together 5 units",
    "P = 2 × 5 = 10 units",
    "10 × a = 30 feet",
    "a = 3 feet per unit (30 ft ÷ 10 = 3 ft)",
    "w = 3 ft",
    "l = 3 ft × 4 = 12 ft",
    "A = 12 ft × 3 ft",
    "A = 36 square feet"])
W("M3 L3 PS 1", "rect_scaled_perimeter", kind="solved", l=4, P=14, k=5, solution=[
    "the smaller rectangle: 4 ft by 3 ft, P = 14 ft",
    "14 − 4 − 4 = 6",
    "6 ÷ 2 = 3",
    "w = 3",
    "the larger rectangle: length marked as 5 parts of 4, braced 20 ft; width as 5 parts of 3, braced 15 ft",
    "P = 2 × (l + w)",
    "= 2 × (20 + 15)",
    "= 2 × 35",
    "= 70",
    "P = 70 ft"])
W("M3 L3 PS 2", "rect_area_left", kind="solved", w=5, k=2, inner=[6, 3], solution=[
    "diagram: width 5 ft, length 2 parts of 5 ft braced 10 ft; a 6 ft by 3 ft rectangle drawn inside it",
    "A = l × w = 10 × 5 = 50; A = 50 square ft",
    "A = l × w = 6 × 3 = 18; A = 18 square ft",
    "50 − 18 = 32, in columns, 5 tens 0 ones renamed as 4 tens 10 ones",
    "32 square feet"])
W("M3 L3 PS 3", "rect_side_from_area_times", kind="solved", A=90, k=9, side=2, solution=[
    "diagram: a rectangle of 90 square ft split by dashed lines into 9 equal parts",
    "area of the smaller × 9 = area of the larger",
    "area of the smaller × 9 = 90",
    "90 ÷ 9 = 10",
    "area of the smaller = 10 square ft",
    "sketch: rectangle of 10 square ft, side 2 ft, other side ?",
    "A = l × w",
    "10 = l × 2",
    "l = 5",
    "the length is 5 feet"])
W("M3 L3 PS 4", "rect_area_from_perimeter_ratio", kind="solved", P=30, k=4, solution=[
    "diagram: width 1 unit, length 4 units braced, P = 30 ft",
    "P = 2 × (l + w)",
    "= 2 × (4 + 1)",
    "= 2 × 5",
    "= 10 units",
    "10 units = 30 ft",
    "1 unit = 3 ft",
    "w = 3 ft",
    "l = 12 ft",
    "A = 12 ft × 3 ft",
    "= 36 square feet"])

# ------------------------------------------------------------------ Lesson 4 (TE pp. 64-75)
W("M3 L4 AP", "sum_then_times", kind="solved", a=3, b=30, k=4, solution=[
    "tape diagram: 4 units of 3, total 12; 3 × 4 = 12",
    "tape diagram: 4 units of 30, total 120; 30 × 4 = 120",
    "120 + 12 = 132"])
W("M3 L4 CD P1 3 x 10", "product", a=3, b=10, solution=[
    "3 ones drawn as disks in the ones column",
    "each disk moved one place left, an arrow labelled × 10: 3 ones × 10 = 3 tens"])
W("M3 L4 CD P1 3 x 100", "product", a=3, b=100, solution=[
    "3 ones drawn as disks in the ones column",
    "× 10 moves them to the tens, × 10 again to the hundreds: 3 ones × 10 × 10 = 3 hundreds",
    "10 × 10 is 100: 3 × (10 × 10) = 3 × 100",
    "one arrow labelled × 100 from the ones to the hundreds: 3 × 100 = 300"])
W("M3 L4 CD P1 3 x 1000", "product", a=3, b=1000, solution=[
    ["3 ones × 10 = 3 tens; × 10 again, 3 hundreds; × 10 again, 3 thousands",
     "3 ones × 10 × 10 × 10 = 3 thousands, drawn as three arrows labelled × 10",
     "3 × 1,000 = 3,000"],
    ["one arrow labelled × 1,000 from the ones to the thousands: 3 ones become 3 thousands",
     "3 × 1,000 = 3,000"],
])
W("M3 L4 CD P2 15 x 10", "product", a=15, b=10, solution=[
    "15 drawn as 1 ten and 5 ones",
    "an arrow labelled × 10 from each unit to the next column",
    "1 ten × 10 = 1 hundred",
    "5 ones × 10 = 5 tens",
    "15 × 10 = 150"])
W("M3 L4 CD P2 22 x 100", "product", a=22, b=100, solution=[
    ["22 drawn as 2 tens and 2 ones",
     "× 10, then × 10 again: 22 × 10 × 10; the 2 tens move to the thousands and the 2 ones to the hundreds",
     "22 × 100 = 2,200"],
    ["22 drawn as 2 tens and 2 ones",
     "one arrow labelled × 100 from each unit, two places to the left: the 2 tens move to the thousands and the 2 ones to the hundreds",
     "22 × 100 = 2,200"],
])
W("M3 L4 CD P3 4 x 20", "product", a=4, b=20, solution=[
    "4 × 20 = 4 × 2 tens = 4 × 2 × 10 = 8 × 10",
    "4 × 2 = 8",
    "8 × 10 = 80",
    "chart: 4 × 2 is 8 ones; an arrow labelled × 10 moves them to 8 tens",
    "4 × 20 = (4 × 2) × 10"])
W("M3 L4 CD P3 6 x 400", "product", a=6, b=400, solution=[
    "6 × 400 = 6 × 4 hundreds = (6 × 4) × 100 = 24 × 100",
    "6 × 400 = 24 hundreds = 2,400"])
W("M3 L4 CD P3 4 x 500", "product", a=4, b=500, solution=[
    "4 × 500 = 4 × 5 hundreds = (4 × 5) × 100 = 20 × 100",
    "= (2 × 10) × 100 = 2 × 10 × 100 = 2 × 1,000",
    "4 × 500 = 2 thousands = 20 hundreds = 2,000"])
W("M3 L4 PS 1", "product", kind="solved", a=5, b=100, solution=[
    "chart: 5 ones as disks; an arrow labelled × 10 to 5 tens; another labelled × 10 to 5 hundreds",
    "5 × 10 × 10 = 500",
    "5 ones × 100 = 5 hundreds",
    "5 × 100 = 500"])
W("M3 L4 PS 2", "product", kind="solved", a=5, b=1000, solution=[
    "chart: 5 ones as disks; arrows labelled × 10 to 5 tens, to 5 hundreds, to 5 thousands",
    "5 × 10 × 10 × 10 = 5,000",
    "5 ones × 1,000 = 5 thousands",
    "5 × 1,000 = 5,000"])
W("M3 L4 PS 4", "product", kind="solved", a=12, b=10, solution=[
    "chart: 1 ten and 2 ones as disks; an arrow labelled × 10 from each to the next column: 1 hundred, 2 tens",
    "(1 ten 2 ones) × 10 = 12 tens",
    "12 × 10 = 120"])
W("M3 L4 PS 5", "product", kind="solved", a=18, b=100, solution=[
    "chart: 1 ten and 8 ones as disks; arrows labelled × 10 to 1 hundred and 8 tens, then × 10 again to 1 thousand "
    "and 8 hundreds",
    "18 × 10 × 10 = 1,800",
    "(1 ten 8 ones) × 100 = 18 hundreds",
    "18 × 100 = 1,800"])
W("M3 L4 PS 6", "product", kind="solved", a=25, b=1000, solution=[
    "chart: 2 tens and 5 ones as disks; three arrows labelled × 10 for each unit, ending at 2 ten thousands and "
    "5 thousands",
    "25 × 10 × 10 × 10 = 25,000",
    "(2 tens 5 ones) × 1,000 = 25 thousands",
    "25 × 1,000 = 25,000"])
W("M3 L4 PS 7", "product", kind="solved", a=3, b=40, solution=[
    "3 × 40 = 3 × 4 × 10",
    "= 12 × 10",
    "= 120"])
W("M3 L4 PS 8", "product", kind="solved", a=3, b=200, solution=[
    "3 × 200 = 3 × 2 × 100",
    "= 6 × 100",
    "= 600"])
W("M3 L4 PS 9", "product", kind="solved", a=4, b=4000, solution=[
    "4 × 4,000 = 4 × 4 × 1,000",
    "= 16 × 1,000",
    "= 16,000"])
W("M3 L4 PS 10", "product", kind="solved", a=5, b=4000, solution=[
    "5 × 4,000 = 5 × 4 × 1,000",
    "= 20 × 1,000",
    "= 20,000"])

# ------------------------------------------------------------------ Lesson 5 (TE pp. 76-87)
W("M3 L5 CD P1 2 x 4", "product", a=2, b=4, solution=[
    "chart: 4 groups of 2 one-disks in the ones column, each group circled",
    "2 ones × 4 = 8 ones"])
W("M3 L5 CD P1 20 x 4", "product", a=20, b=4, solution=[
    "chart: 4 groups of 2 ten-disks in the tens column, each group circled",
    "2 tens × 4 = 8 tens = 80"])
W("M3 L5 CD P1 200 x 4", "product", a=200, b=4, solution=[
    "chart: 4 groups of 2 hundred-disks in the hundreds column, each group circled",
    "the same number of disks as for 2 tens × 4, each worth 1 hundred",
    "2 hundreds × 4 = 8 hundreds = 800"])
W("M3 L5 CD P1 2000 x 4", "product", a=2000, b=4, solution=[
    "the same picture as for 2 hundreds × 4, with disks of 1,000 in the thousands column",
    "2 × 4 in the thousands column: 8 thousands"])
W("M3 L5 CD P2 8 x 2", "product", a=8, b=2, solution=[
    "8 × 2 ones = 16 ones"])
W("M3 L5 CD P2 8 x 20", "product", a=8, b=20, solution=[
    "8 × 2 tens = 16 tens"])
W("M3 L5 CD P2 8 x 200", "product", a=8, b=200, solution=[
    ["8 × 2 hundreds = 16 hundreds",
     "chart: 8 groups of 2 hundred-disks"],
    ["8 hundreds × 2: chart, 2 groups of 8 hundred-disks",
     "8 × (2 × 100) and (8 × 100) × 2 are equal: 16 hundreds"],
])
W("M3 L5 CD P2 8 x 2000", "product", a=8, b=2000, solution=[
    "8 × 2 thousands = 16 thousands"])
W("M3 L5 CD P3 part 1", "product", a=7, b=60, solution=[
    "tape diagram: 7 units of 60, the whole ?",
    "= 7 × 60",
    "= 7 × 6 × 10",
    "= 42 × 10",
    "= 420"])
W("M3 L5 CD P3 part 2", "product", a=7, b=200, solution=[
    "tape diagram: 7 units of 200, the whole ?",
    "= 7 × 200",
    "= 7 × 2 × 100",
    "= 14 × 100",
    "= 1,400"])
W("M3 L5 CD P3 part 3", "sum", a=1400, b=420, note="the products of parts 1 and 2", solution=[
    "1,400 + 420 = 1,820, added in columns"])
W("M3 L5 CD P4", "times_as_many_find_small", b=5000, k=1000, solution=[
    ["5,000 = p × 1,000",
     "chart: 5 one-disks, arrows × 10, × 10, × 10 to 5 thousand-disks",
     "so p × 1,000 = 5,000 when p = 5"],
    ["5,000 = p × 1,000",
     "chart: 5 thousand-disks moved by ÷ 1,000 to 5 one-disks",
     "5,000 ÷ 1,000 = 5"],
])
for _i, (_a, _b, _u, _c) in enumerate([(2, 3, "ones", 6), (2, 30, "tens", 6), (2, 300, "hundreds", 6),
                                         (2, 3000, "thousands", 6)], 1):
    W(f"M3 L5 PS {_i}", "product", kind="solved", a=_a, b=_b, solution=[
        f"chart: 2 groups of 3 disks in the {_u} column, each group circled",
        f"2 × 3 {_u} = 6 {_u}",
        f"in columns: {_b:,} × 2 = {2 * _b:,}"])
for _p, _a, _b, _line in [
        ("a", 20, 7, "2 tens × 7 = 14 tens"), ("b", 3, 60, "3 × 6 tens = 18 tens"),
        ("c", 3, 400, "3 × 4 hundreds = 12 hundreds"), ("d", 2, 800, "2 × 8 hundreds = 16 hundreds"),
        ("e", 7, 30, "7 × 3 tens = 21 tens"), ("f", 60, 6, "6 tens × 6 = 36 tens"),
        ("g", 400, 4, "4 hundreds × 4 = 16 hundreds"), ("h", 4, 8000, "4 × 8 thousands = 32 thousands"),
        ("i", 5, 30, "5 × 3 tens = 15 tens"), ("j", 5, 60, "5 × 6 tens = 30 tens"),
        ("k", 5, 400, "5 × 4 hundreds = 20 hundreds"), ("l", 8000, 5, "8 thousands × 5 = 40 thousands")]:
    W(f"M3 L5 PS 5{_p}", "product", kind="solved", a=_a, b=_b, solution=[_line, f"= {_a * _b:,}"])
W("M3 L5 PS 6", "product", kind="solved", a=3, b=60, solution=[
    "tape diagram: 3 units of 60, the whole B",
    "B = 3 × 60",
    "= 3 × 6 × 10",
    "= 18 × 10",
    "= 180"])
W("M3 L5 PS 7", "times_as_many", kind="solved", a=9, k=20, solution=[
    "tape diagram: 20 units of 9, the whole J",
    "J = 20 × 9",
    "= 2 × 9 × 10",
    "= 18 × 10",
    "= 180"])
W("M3 L5 PS 8", "times_as_many_find_small", kind="solved", b=90, k=30, solution=[
    "? × 30 = 90",
    "? × 3 tens = 9 tens",
    "? = 3"])

# ------------------------------------------------------------------ Lesson 6 (TE pp. 88-101)
W("M3 L6 AP a", "part_plus_times", kind="solved", a=400, k=4, solution=[
    "tape diagram: 1 unit of 400; below it 4 units of 400; both braced ?",
    "1 unit = 400",
    "5 units = 2,000"])
W("M3 L6 AP b", "times_as_many_difference", kind="solved", a=400, k1=4, k2=5, solution=[
    "tape diagrams: 4 units of 400, and 5 units of 400",
    "the 5-unit tape is 1 unit longer: 1 unit = 400",
    "400 more"])
W("M3 L6 CD P1", "product", a=30, b=20, solution=[
    "30 × 20 = 3 tens × 2 tens = 10 × 20 × 3 = 10 × 30 × 2 = 2 × 30 × 10 = 3 × 20 × 10",
    "10 × 20 × 3 on the chart: 2 tens, arrow labelled × 10, 2 hundreds; 10 × 20 = 200",
    "3 groups of 2 hundreds: 200 × 3 = 3 × 2 hundreds = 600",
    "10 × 20 × 3 = 600",
    "charts for 10 × 30 × 2, 2 × 30 × 10 and 3 × 20 × 10: each gives 6 hundreds"])
W("M3 L6 CD P2", "product", a=40, b=20, solution=[
    ["40 × 20 = 4 tens × 20 = 80 tens = 800"],
    ["20 = 2 tens; 4 tens × 2 tens = 4 × 2 × 10 tens",
     "area model: a 40 by 20 rectangle, one side cut into 4 tens and the other into 2 tens",
     "each square is 10 × 10 = 100",
     "4 × 2 = 8 squares",
     "4 tens × 2 tens = 8 hundreds"],
])
W("M3 L6 CD P3", "product", a=50, b=40, solution=[
    "50 × 40 = 5 tens × 4 tens",
    "area model: one side 5 tens, the other 4 tens; 5 tens × 4 tens = 20 hundreds",
    "10 × 10 = 100; 5 × 4 = 20, and 20 = 2 tens",
    "2 tens × 100 = 2,000",
    "chart: 2 ten-disks, × 10 to 2 hundreds, × 10 to 2 thousands: 2 tens × 100 = 2 tens × 10 × 10 = 2,000",
    "50 × 40 = 2,000"])
W("M3 L6 CD P3 70 x 80", "product", a=70, b=80, solution=[
    "7 tens × 8 tens: 7 × 8 = 56 of some unit",
    "10 × 10 = 100, so the unit is hundreds",
    "56 hundreds = 5,600"])
W("M3 L6 PS 1", "product", kind="solved", a=20, b=40, solution=[
    "chart: 4 groups of 2 ten-disks; an arrow labelled × 10 to 4 groups of 2 hundred-disks",
    "(2 tens × 4) × 10 = 800",
    "20 × (4 × 10) = 800",
    "20 × 40 = 800"])
for _i, (_a, _b) in ((2, (20, 40)), (3, (30, 40)), (4, (20, 50))):
    W(f"M3 L6 PS {_i}", "product", kind="solved", a=_a, b=_b, solution=[
        f"area model: a rectangle with sides {_a} and {_b}, inside: {_a} × {_b}",
        f"{_a // 10} tens × {_b // 10} tens = {_a * _b // 100} hundreds",
        f"{_a} × {_b} = {_a * _b:,}"])
for _i, (_a, _b) in ((5, (20, 20)), (6, (60, 20)), (7, (70, 20)), (8, (70, 30))):
    W(f"M3 L6 PS {_i}", "product", kind="solved", a=_a, b=_b, solution=[
        f"{_a // 10} tens × {_b // 10} tens = {_a * _b // 100} hundreds",
        f"{_a} × {_b} = {_a * _b:,}"])
W("M3 L6 PS 9", "product", kind="solved", a=90, b=40, solution=[
    "area model: a rectangle with sides 90 and 40, inside: 90 × 40, 9 tens × 4 tens, 36 hundreds",
    "9 tens × 4 tens = 36 hundreds",
    "= 3,600"])
W("M3 L6 PS 10", "product", kind="solved", a=80, b=50, solution=[
    "80 × 50",
    "8 tens × 5 tens = 40 hundreds",
    "= 4,000"])

# ------------------------------------------------------------------ Lesson 7 (TE pp. 102-114)
W("M3 L7 AP", "count_times_total_cost", kind="solved", p=9, n=4, k=5, solution=[
    "tape diagram: the first count 1 unit (9 × 4); the second 5 units, 5 times as much; both braced m",
    "9 × 4 = 36",
    "second count: 5 × 4 = 20",
    "9 × 20 = 180",
    "180 + 36 = 216"])
W("M3 L7 CD P1", "product", a=2, b=23, solution=[
    "chart: 23 as 2 tens 3 ones; 1 more group of 2 tens 3 ones drawn",
    "ones: 2 × 3 ones = 6 ones = 6",
    "tens: 2 × 2 tens = 4 tens = 40",
    "vertically: 23 × 2; 6 (2 × 3 ones); + 40 (2 × 2 tens); 46",
    "2 × 2 tens + 2 × 3 ones = 4 tens + 6 ones = 46"])
W("M3 L7 CD P2", "product", a=4, b=54, solution=[
    "54 = 5 tens 4 ones; chart: 4 groups of 5 tens 4 ones",
    "ones: 4 × 4 ones = 16 ones",
    "tens: 4 × 5 tens = 20 tens",
    "vertically: 54 × 4; 16 (4 × 4 ones); + 200 (4 × 5 tens); 216",
    "chart: 10 ones changed for 1 ten; 10 tens for 1 hundred, twice",
    "20 tens + 16 ones = 2 hundreds + 1 ten + 6 ones = 216"])
W("M3 L7 PS 1b", "product", kind="solved", a=2, b=43, solution=[
    "chart: 2 rows of 4 ten-disks and 3 one-disks",
    "2 × 4 tens + 2 × 3 ones",
    "8 tens + 6 ones = 86",
    "vertically: 43 × 2; 6 (2 × 3 ones); + 80 (2 × 4 tens); 86"])
W("M3 L7 PS 1c", "product", kind="solved", a=3, b=43, solution=[
    "chart: 3 rows of 4 ten-disks and 3 one-disks; 10 ten-disks circled and changed for 1 hundred-disk",
    "3 × 4 tens + 3 × 3 ones",
    "1 hundred + 2 tens + 9 ones = 129",
    "vertically: 43 × 3; 9 (3 × 3 ones); + 120 (3 × 4 tens); 129"])
W("M3 L7 PS 1d", "product", kind="solved", a=4, b=43, solution=[
    "chart: 4 rows of 4 ten-disks and 3 one-disks; 10 ten-disks circled and changed for 1 hundred-disk; "
    "10 one-disks circled and changed for 1 ten-disk",
    "4 × 4 tens + 4 × 3 ones",
    "1 hundred + 7 tens + 2 ones = 172",
    "vertically: 43 × 4; 12 (4 × 3 ones); + 160 (4 × 4 tens); 172"])
W("M3 L7 PS 2a", "product", kind="solved", a=2, b=36, solution=[
    "chart: 2 rows of 3 ten-disks and 6 one-disks; 10 one-disks circled and changed for 1 ten-disk",
    "vertically: 36 × 2; 12 (2 × 6 ones); + 60 (2 × 3 tens); 72"])
W("M3 L7 PS 2b", "product", kind="solved", a=3, b=61, solution=[
    "chart: 3 rows of 6 ten-disks and 1 one-disk; 10 ten-disks circled and changed for 1 hundred-disk",
    "vertically: 61 × 3; 3 (3 × 1 one); + 180 (3 × 6 tens); 183"])
W("M3 L7 PS 2c", "product", kind="solved", a=4, b=84, solution=[
    "chart: 4 rows of 8 ten-disks and 4 one-disks; 10 one-disks changed for 1 ten-disk; three groups of 10 "
    "ten-disks changed for 3 hundred-disks",
    "vertically: 84 × 4; 16 (4 × 4 ones); + 320 (4 × 8 tens); 336"])

# ------------------------------------------------------------------ Lesson 8 (TE pp. 115-130)
W("M3 L8 AP", "part_plus_times", kind="solved", a=46, k=5, solution=[
    ["tape diagram: 1 unit of 46; below it 5 units; both braced C",
     "46 × 5 in columns: 30 + 200 = 230",
     "230 + 46 = 276",
     "C = 276"],
    ["tape diagram: 1 unit of 46; below it 5 units; both braced C",
     "1 unit = 46, 6 units = 276; 46 × 6 in columns: 36 + 240 = 276",
     "C = 276"],
])
W("M3 L8 CD P1", "product", a=2, b=324, solution=[
    "chart: 2 rows of 3 hundreds 2 tens 4 ones as disks",
    "ones: 2 × 4 ones = 8 ones = 8",
    "tens: 2 × 2 tens = 4 tens = 40",
    "hundreds: 2 × 3 hundreds = 6 hundreds = 600",
    "2 × 3 hundreds + 2 × 2 tens + 2 × 4 ones = 6 hundreds + 4 tens + 8 ones = 648",
    "vertically: 324 × 2; 8 (2 × 4 ones); 40 (2 × 2 tens); + 600 (2 × 3 hundreds); 648"])
W("M3 L8 CD P2", "product", a=4, b=605, solution=[
    "chart: 4 rows of 6 hundreds 5 ones as disks",
    "ones: 4 × 5 ones = 20 ones; tens: 4 × 0 tens = 0 tens; hundreds: 4 × 6 hundreds = 24 hundreds",
    "10 ones changed for 1 ten, twice; 10 hundreds changed for 1 thousand, twice",
    "4 × 6 hundreds + 4 × 5 ones = 24 hundreds + 20 ones = 2 thousands + 4 hundreds + 2 tens = 2,420",
    "vertically: 605 × 4; 20 (4 × 5 ones); + 2,400 (4 × 6 hundreds); 2,420"])
W("M3 L8 CD P3", "product", a=3, b=851, solution=[
    "3 × 1 one = 3 ones, drawn at the top of the ones place",
    "3 × 5 tens = 15 tens, drawn a row lower as 1 hundred 5 tens",
    "3 × 8 hundreds = 24 hundreds, drawn a row lower as 2 thousands 4 hundreds",
    "vertically: 851 × 3; 3; 150; + 2,400",
    "chart totals by column: 2 thousands, 5 hundreds, 5 tens, 3 ones",
    "2,553"])
W("M3 L8 CD P4", "product", a=4, b=6379, solution=[
    "4 × 9 ones = 36 ones = 3 tens 6 ones, drawn at the top",
    "4 × 7 tens = 28 tens = 2 hundreds 8 tens, drawn a row lower",
    "4 × 3 hundreds = 12 hundreds = 1 thousand 2 hundreds, a row lower",
    "4 × 6 thousands = 24 thousands = 2 ten thousands 4 thousands, a row lower",
    "vertically: 6,379 × 4; 36; 280; 1,200; + 24,000",
    "the partial products added, regrouping in the chart: 2 ten thousands, 5 thousands, 5 hundreds, 1 ten, "
    "6 ones",
    "25,516"])
W("M3 L8 PS 1b", "product", kind="solved", a=2, b=213, solution=[
    "chart: 2 rows of 2 hundreds 1 ten 3 ones as disks",
    "2 × 2 hundreds + 2 × 1 ten + 2 × 3 ones",
    "4 hundreds + 2 tens + 6 ones = 426",
    "vertically: 213 × 2; 6 (2 × 3 ones); 20 (2 × 1 ten); + 400 (2 × 2 hundreds); 426"])
W("M3 L8 PS 1c", "product", kind="solved", a=3, b=214, solution=[
    "chart: 3 rows of 2 hundreds 1 ten 4 ones as disks; 10 one-disks circled and changed for 1 ten-disk",
    "3 × 2 hundreds + 3 × 1 ten + 3 × 4 ones",
    "6 hundreds + 4 tens + 2 ones = 642",
    "vertically: 214 × 3; 12 (3 × 4 ones); 30 (3 × 1 ten); + 600 (3 × 2 hundreds); 642"])
W("M3 L8 PS 1d", "product", kind="solved", a=3, b=1254, solution=[
    "chart: 3 rows of 1 thousand 2 hundreds 5 tens 4 ones as disks; 10 ten-disks circled and changed for 1 "
    "hundred-disk; 10 one-disks circled and changed for 1 ten-disk",
    "3 × 1 thousand + 3 × 2 hundreds + 3 × 5 tens + 3 × 4 ones",
    "3 thousands + 7 hundreds + 6 tens + 2 ones = 3,762",
    "vertically: 1,254 × 3; 12; 150; 600; + 3,000; 3,762"])
for _p, _a, _b, _rows, _pp in [
        ("2a", 3, 212, "6 ones; 3 tens; 6 hundreds", "6; 30; + 600"),
        ("2b", 2, 4036, "1 ten 2 ones; 6 tens; 8 thousands", "12; 60; 000; + 8,000"),
        ("2c", 3, 2546, "1 ten 8 ones; 1 hundred 2 tens; 1 thousand 5 hundreds; 6 thousands",
         "18; 120; 1,500; + 6,000"),
        ("2d", 3, 1407, "2 tens 1 one; 1 thousand 2 hundreds; 3 thousands", "21; 00; 1,200; + 3,000"),
        ("3", 5, 144, "2 tens; 2 hundreds; 5 hundreds", "20; 200; + 500")]:
    _n = _a * _b
    W(f"M3 L8 PS {_p}", "product", kind="solved", a=_a, b=_b, solution=[
        f"chart, one row per partial product: {_rows}",
        f"the columns totalled under the chart: {' '.join(str(_n))}",
        f"vertically: {_b:,} × {_a}; {_pp}; {_n:,}"])

# ------------------------------------------------------------------ Lesson 9 (TE pp. 131-143)
W("M3 L9 AP", "product", kind="solved", a=3, b=236, solution=[
    "tape diagram: 3 units of 236, the whole m",
    "chart: 3 rows of 2 hundreds 3 tens 6 ones; 10 ones changed for 1 ten; 10 tens changed for 1 hundred",
    "7 hundreds 0 tens 8 ones",
    "708"])
W("M3 L9 CD P1", "product", a=6, b=162, solution=[
    "chart: 6 rows of 1 hundred 6 tens 2 ones: 6 hundreds, 36 tens, 12 ones",
    "10 ones changed for 1 ten; 30 tens changed for 3 hundreds: 9 hundreds 7 tens 2 ones",
    "vertically: 6 × 2 ones = 12 ones: 1 ten written on the line under the tens, 2 in the ones place",
    "6 × 6 tens = 36 tens, + the 1 ten on the line = 37 tens: 3 hundreds written on the line under the hundreds, "
    "7 in the tens place; the 1 crossed out",
    "6 × 1 hundred = 6 hundreds, + the 3 hundreds = 9 hundreds, written in the hundreds place; the 3 crossed out",
    "972"])
W("M3 L9 CD P2", "product", a=5, b=237, solution=[
    ["partial products: 237 × 5; 35; 150; + 1,000; 1,185"],
    ["standard algorithm: 5 × 7 ones = 35 ones: 3 tens on the line under the tens, 5 in the ones place",
     "5 × 3 tens = 15 tens, + 3 tens = 18 tens = 1 hundred 8 tens: 1 on the line under the hundreds, 8 in the tens place; the 3 crossed out",
     "5 × 2 hundreds = 10 hundreds, + 1 hundred = 11 hundreds, written in the product; the 1 crossed out",
     "1,185"],
])
W("M3 L9 CD P3", "part_plus_times", a=457, k=3, solution=[
    "tape diagram: 1 unit of 457; below it 3 units of 457; both braced ?",
    "4 units: 4 × 457",
    "4 × 7 ones = 28 ones: 2 on the line under the tens, 8 in the ones",
    "4 × 5 tens = 20 tens, + 2 tens = 22 tens: 2 on the line under the hundreds, 2 in the tens; the 2 crossed out",
    "4 × 4 hundreds = 16 hundreds, + 2 hundreds = 18 hundreds, written in the product; the 2 crossed out",
    "1,828"])
W("M3 L9 PS 1a", "product", kind="solved", a=4, b=34, solution=[
    ["partial products: 34 × 4; 16; + 120; 136"],
    ["standard algorithm: 34 × 4; the regrouped 1 ten written on the line, crossed out once added; 136"],
])
W("M3 L9 PS 1b", "product", kind="solved", a=3, b=224, solution=[
    ["partial products: 224 × 3; 12; 60; + 600; 672"],
    ["standard algorithm: 224 × 3; the regrouped 1 ten written on the line, crossed out once added; 672"],
])
for _p, _n, _d in (("a", 251, 3), ("b", 135, 6), ("c", 304, 9), ("d", 405, 4), ("e", 316, 5), ("f", 392, 6)):
    W(f"M3 L9 PS 2{_p}", "product", kind="solved", a=_d, b=_n, solution=[_std(_n, _d)])
W("M3 L9 PS 3", "product", kind="solved", a=7, b=86, solution=[_std(86, 7)])
W("M3 L9 PS 4", "times_as_many", kind="solved", a=457, k=9, solution=[_std(457, 9)])
W("M3 L9 PS 5", "product", kind="solved", a=5, b=18, solution=[
    _std(18, 5),
    "tape diagram: 5 units of 18, the whole w; w = 90"])
W("M3 L9 PS 6", "product", kind="solved", a=4, b=238, solution=[
    _std(238, 4),
    "tape diagram: 4 units of 238, the whole c; c = 952"])
W("M3 L9 PS 7", "groups_of_groups_total", kind="solved", a=7, b=3, x=48, solution=[
    "tape diagrams: 1 unit of 48; 3 units of 48, braced 144",
    _std(48, 3),
    "tape diagram: 7 units of 144",
    _std(144, 7)])

# ------------------------------------------------------------------ Lesson 10 (TE pp. 144-153)
W("M3 L10 AP", "product", kind="solved", a=8, b=859, solution=[
    "tape diagram: 8 units of 859, the whole ?",
    "1 unit = 859",
    "8 units = 859 × 8",
    _std(859, 8)])
W("M3 L10 CD P1", "product", a=5, b=2374, solution=[
    ["partial products: 2,374 × 5; 20; 350; 1,500; + 10,000; 11,870",
     "chart, one row per partial product: 2 tens; 3 hundreds 5 tens; 1 thousand 5 hundreds; 1 ten thousand",
     "10,000 + 1,000 + 800 + 70 + 0 = 11,870"],
    ["standard algorithm: 4 ones × 5 = 20 ones = 2 tens: 2 on the line under the tens, 0 in the ones",
     "7 tens × 5 = 35 tens, + 2 tens = 37 tens = 3 hundreds 7 tens: 3 on the line under the hundreds, 7 in the tens; the 2 crossed out",
     "3 hundreds × 5 = 15 hundreds, + 3 hundreds = 18 hundreds: 1 on the line under the thousands, 8 in the hundreds; the 3 crossed out",
     "2 thousands × 5 = 10 thousands, + 1 thousand = 11 thousands",
     "11,870"],
])
W("M3 L10 CD P2", "product", a=6, b=3817, solution=[_std(3817, 6)])
W("M3 L10 CD P3", "product", a=4, b=5280, solution=[
    "5,280 × 4 = 21,120"])
for _p, _n, _d in (("a", 42, 3), ("b", 42, 6), ("c", 431, 6), ("d", 431, 3), ("e", 6212, 3), ("f", 3106, 3),
                   ("g", 4309, 4), ("h", 8618, 4)):
    W(f"M3 L10 PS 1{_p}", "product", kind="solved", a=_d, b=_n, solution=[_std(_n, _d)])
W("M3 L10 PS 2", "product", kind="solved", a=3, b=365, solution=[_std(365, 3)])
W("M3 L10 PS 3", "perimeter_of_kind", kind="solved", shape="square", side=462, solution=[
    _std(462, 4),
    "sketch: a square, each side labelled 462 m"])
W("M3 L10 PS 4", "times_as_many_in_unit", kind="solved", a=2, unit="mi", k=4, per=5280, to="ft", solution=[
    "tape diagrams: 1 unit of 2; 4 units of 2, braced 8",
    "tape diagram: 8 units of 5,280, the whole ?",
    _std(5280, 8)])

# ------------------------------------------------------------------ Lesson 11 (TE pp. 154-166)
W("M3 L11 AP 30", "rect_area_lw", kind="solved", l=30, w=8, solution=[
    "A = 8 × 30",
    "A = 240"])
W("M3 L11 AP 4", "rect_area_lw", kind="solved", l=4, w=8, solution=[
    "A = 8 × 4",
    "A = 32"])
W("M3 L11 AP sum", "rect_areas_sum", kind="solved", rects=[[30, 8], [4, 8]], solution=[
    "A = 8 × 30 = 240; A = 8 × 4 = 32",
    "240 + 32 = 272"])
W("M3 L11 AP extension", "rect_area_lw", kind="solved", l=34, w=8, note="the two rectangles side by side",
  solution=[
    "A = 8 × (30 + 4)",
    "A = 8 × 34",
    _std(34, 8)])
W("M3 L11 CD P1", "product", a=8, b=234, solution=[
    "area model: width 8, length 200, area 8 × 200 = 1,600",
    "the rectangles 8 by 30 and 8 by 4 joined to it: length 200 + 30 + 4",
    "(8 × 200) + (8 × 30) + (8 × 4) = 8 × (200 + 30 + 4)",
    "8 × 200 = 1,600; 8 × 30 = 240; 8 × 4 = 32, each written in its part and as a partial product",
    "partial products: 234 × 8; 1,600; 240; + 32; 1,872",
    "or beginning with the ones: 32; 240; + 1,600; 1,872: the order of the addends does not matter"])
W("M3 L11 CD P2", "product", a=4, b=316, solution=[
    ["316 = 3 hundreds 1 ten 6 ones; area model: length 3 hundreds, 1 ten, 6 ones; width 4",
     "4 × (300 + 10 + 6) = (4 × 300) + (4 × 10) + (4 × 6)",
     "4 × 3 hundreds = 12 hundreds; 4 × 1 ten = 4 tens; 4 × 6 ones = 24 ones",
     "parts 1,200, 40, 24"],
    ["partial products: 316 × 4; 1,200; 40; + 24; 1,264"],
    ["standard algorithm: 316 × 4; the regrouped 2 tens written on the line, crossed out once added; 1,264"],
])
W("M3 L11 CD P3", "product", a=5, b=4408, solution=[
    ["area model: length 4 thousands, 4 hundreds, 8 ones; width 5; parts 20,000, 2,000, 40",
     "5 × (4,000 + 400 + 8) = (5 × 4,000) + (5 × 400) + (5 × 8)",
     "partial products: 4,408 × 5; 40; 2,000; + 20,000; 22,040"],
    ["standard algorithm: 4,408 × 5; the regrouped 4 tens and 2 thousands written on the line, each crossed out once added; 22,040"],
])
for _p, _n, _d in (("a", 425, 4), ("b", 534, 7), ("c", 209, 8)):
    _parts = [int(g) * 10 ** i for i, g in enumerate(reversed(str(_n))) if g != "0"][::-1]
    _pp = [_d * x for x in _parts]
    _two = [["partial products: " + f"{_n} × {_d}; " + "; ".join(f"{x:,}" for x in _pp[::-1]) + f"; {_n * _d:,}"],
            [_std(_n, _d)]]
    W(f"M3 L11 PS 1{_p}", "product", kind="solved", a=_d, b=_n, solution=(_two if _p != "c" else _two[::-1]) + [[
        "area model: length " + ", ".join(str(x) for x in _parts) + f"; width {_d}; parts "
        + ", ".join(f"{x:,}" for x in _pp),
        f"{_d} × (" + " + ".join(str(x) for x in _parts) + ") = "
        + " + ".join(f"({_d} × {x})" for x in _parts)]])
W("M3 L11 PS 2", "times_as_many", kind="solved", a=258, k=3, solution=[
    "tape diagrams: 1 unit of 258; 3 units, braced ?",
    "partial products: 258 × 3; 24; 150; + 600; 774"])
W("M3 L11 PS 3", "times_as_many", kind="solved", a=467, k=4, solution=[
    "tape diagram: 4 units of 467, the whole ?",
    _std(467, 4)])
W("M3 L11 PS 4", "product", kind="solved", a=5131, b=7, solution=[_std(5131, 7)])
W("M3 L11 PS 5", "times_as_many", kind="solved", a=2805, k=3, solution=[
    "area model: length 2,000, 800, 5; width 3; parts 6,000, 2,400, 15",
    "(3 × 2,000) + (3 × 800) + (3 × 5)",
    "6,000 + 2,400 + 15 = 8,415"])
W("M3 L11 PS 6", "sum_then_times", kind="solved", a=1725, b=925, k=9, solution=[
    "1,725 + 925 = 2,650, added in columns with regrouping",
    "area model: length 2,000, 600, 50; width 9; parts 18,000, 5,400, 450",
    "(9 × 2,000) + (9 × 600) + (9 × 50)",
    "18,000 + 5,400 + 450 = 23,850"])

# ------------------------------------------------------------------ Lesson 12 (TE pp. 167-179)
W("M3 L12 CD P1", "per_each_total", n=9, amounts=[26, 14, 33], solution=[
    "tape diagram: 1 unit of 26, 14 and 33, braced 73",
    "26 + 14 + 33: 40 + 33 = 73",
    "tape diagram: 9 units of 73, the whole P",
    _std(73, 9),
    "P = 657"])
W("M3 L12 CD P2", "groups_of_groups_total", a=7, b=3, x=548, note="a = 7, the number of the smaller time unit in the larger (7 days in a week), which the solver supplies",
  solution=[
    "tape diagrams: 1 unit of 548; 3 units, the whole H",
    _std(548, 3),
    _std(1644, 7),
    "H = 11,508"])
W("M3 L12 CD P3", "times_as_many_less", a=347, k=4, d=799, solution=[
    "tape diagrams: 1 unit of 347; 4 units, braced 1,388; a third tape m, 799 shorter",
    _std(347, 4),
    "1,388 − 800 = 588",
    "588 + 1 = 589",
    "m = 589"])
W("M3 L12 CD P4b A", "times_as_many_less", a=1167, k=3, d=239, solution=[
    "tape diagrams: 3 units of 1,167, braced 3,501; a second tape B, 239 shorter",
    _std(1167, 3),
    "3,501 − 239 = 3,262, in columns, renaming 1 hundred as 10 tens and 1 ten as 10 ones",
    "B = 3,262"])
W("M3 L12 CD P4b B", "times_as_many_less", a=1167, k=3, d=239, solution=[
    _std(1167, 3),
    "count up from 239 to 3,501: + 61 to 300, + 200 to 500, + 3,000 to 3,500, + 1 to 3,501",
    "3,000 + 200 + 62 = 3,262"])
W("M3 L12 PS 1", "per_each_total", kind="solved", n=9, amounts=[26, 14, 33], solution=[
    "tape diagram: 1 unit of 26, 14 and 33, braced 73",
    "26 + 14 + 33 = 73, added in columns",
    "tape diagram: 9 units of 73",
    _std(73, 9)])
W("M3 L12 PS 2", "groups_of_groups_total", kind="solved", a=7, b=3, x=548,
  note="a = 7, the number of the smaller time unit in the larger (7 days in a week), which the solver supplies", solution=[
    "tape diagrams: 1 unit of 548; 3 units, the whole H",
    _std(548, 3),
    "1,644",
    "tape diagram: 7 units of 1,644, the whole W",
    _std(1644, 7)])
W("M3 L12 PS 3", "times_as_many_less", kind="solved", a=347, k=4, d=799, solution=[
    "tape diagrams: 1 unit of 347; 4 units, braced 1,388; a third tape m, 799 shorter",
    _std(347, 4),
    "1,388 − 799 in columns: 1,388 renamed as 12 hundreds 17 tens 18 ones",
    "= 589"])
W("M3 L12 PS 4b", "times_as_many_less", kind="solved", a=1167, k=3, d=239, solution=[
    "tape diagrams: 3 units of 1,167, braced 3,501; a second tape R, 239 shorter",
    _std(1167, 3),
    "3,501 − 239 = 3,262, in columns with renaming"])

# ------------------------------------------------------------------ Lesson 13 (TE pp. 179-190)
W("M3 L13 CD P1", "groups_total_less_many", k=7, x=180, taken=[375, 137], solution=[
    "tape diagram: the whole 7 × 180; parts 375, 137 and m",
    _std(180, 7),
    "1,260 − 375 = 885, in columns with renaming",
    "885 − 137 = 748, in columns with renaming",
    "m = 748"])
W("M3 L13 CD P2", "times_plus_then_part_plus_times", a=8, k1=3, d=12, k2=5, solution=[
    "tape diagrams: 1 unit, parts 24 and 12, braced 36; 5 such units; both braced W",
    "36 × 6, standard algorithm, 3 tens regrouped: 216",
    "W = 216"])
W("M3 L13 CD P3", "missing_part_groups", t=2000, k=3, x=128, other=[254], solution=[
    ["tape diagrams: 3 units of 128; 254; A; all braced 2,000",
     "standard algorithm: 128 × 3; the regrouped 2 tens written on the line, crossed out once added; 384",
     "384 + 254 = 638",
     "2,000 − 638 = 1,362, in columns, renaming across the zeros",
     "A = 1,362"],
    ["tape diagrams: 3 units of 128; 254; A; all braced 2,000",
     "standard algorithm: 128 × 3; the regrouped 2 tens written on the line, crossed out once added; 384",
     "384 + 254 = 638",
     "count up from 638 to 2,000: 638 + 62 = 700, 700 + 1,300 = 2,000; 1,300 + 62 = 1,362",
     "A = 1,362"],
])
W("M3 L13 CD P4 A", "times_as_many_then_less_total", a=814, k=4, d=143, solution=[
    "tape diagrams: 1 unit of 814; 4 units; 4 units less 143; all braced P",
    _std(814, 4),
    "3,256 − 143 = 3,113",
    "3,256 + 3,113 + 814 = 7,183",
    "P = 7,183"])
W("M3 L13 CD P4 B", "times_as_many_then_less_total", a=814, k=4, d=143, solution=[
    "tape diagrams: 1 unit of 814; 4 units; 4 units less 143: 9 units of 814 in all, less 143",
    _std(814, 9),
    "7,326 − 143 = 7,183, in columns with renaming"])
W("M3 L13 PS 1", "groups_total_less_many", kind="solved", k=7, x=180, taken=[375, 137], solution=[
    "tape diagram: the whole 7 × 180; parts ?, 375 and 137; 375 and 137 braced 512",
    _std(180, 7),
    "375 + 137 = 512, added in columns",
    "1,260 − 512 = 748, in columns with renaming"])
W("M3 L13 PS 2", "times_plus_then_part_plus_times", kind="solved", a=8, k1=3, d=12, k2=5, solution=[
    "tape diagrams: 1 unit of 8, 8, 8 and 12, braced 36; 5 units; both braced w",
    "1 unit and 5 units",
    _std(36, 6)])
W("M3 L13 PS 3", "missing_part_groups", kind="solved", t=2000, k=3, x=128, other=[254], solution=[
    "tape diagrams: 3 units of 128, braced 384; 254; ?; all braced 2,000",
    _std(128, 3),
    "384 + 254 = 638, added in columns",
    "2,000 − 638 = 1,362, in columns, renaming across the zeros"])
W("M3 L13 PS 4", "times_as_many_then_less_total", kind="solved", a=814, k=4, d=143, solution=[
    "tape diagrams: 1 unit of 814; 4 units; 4 units less 143; all braced ?",
    _std(814, 4),
    "3,256 − 143 = 3,113",
    "814 + 3,256 + 3,113 = 7,183, added in columns"])

# ------------------------------------------------------------------ Mid-Module Assessment (TE pp. 191-201)
W("M3 MMA 1a", "product", kind="solved", a=30, b=60, solution=[
    "area model: sides 30 and 60; inside: 30 × 60 = 3 tens × 6 tens = 18 hundreds",
    "30 × 60 = 1,800"])
W("M3 MMA 1b", "product", kind="solved", a=3, b=269, solution=[
    "area model: length 200, 60, 9; width 3; parts 600, 180, 27",
    "(3 × 200) + (3 × 60) + (3 × 9), each written as a partial product",
    "partial products: 269 × 3; 27; 180; + 600; 807"])
for _p, _d, _n, _pp in (("2a", 3, 68, "24; + 180"), ("2b", 4, 371, "4; 280; + 1,200"),
                         ("2c", 7, 1305, "35; 2,100; + 7,000"), ("2d", 5, 6034, "20; 150; + 30,000")):
    W(f"M3 MMA {_p}", "product", kind="solved", a=_d, b=_n, solution=[
        f"partial products: {_n:,} × {_d}; {_pp}; {_n * _d:,}"])
W("M3 MMA 3", "array_part_plus_times", kind="solved", r=9, c=18, k=3, solution=[
    "tape diagrams: 1 unit, 9 × 18 = 162; 3 units of 162; both braced S",
    _std(18, 9),
    _std(162, 3),
    "486 + 162 = 648, added in columns"])
W("M3 MMA 4", "collections_total", kind="solved", pairs=[[9, 52], [6, 104]], solution=[
    "tape diagrams: 9 units of 52, braced 9 × 52; 6 units of 104, braced 6 × 104; both braced B",
    "estimate: 10 × 52 = 520; 6 × 100 = 600; 600 + 520 = 1,120",
    _std(52, 9),
    _std(104, 6),
    "624 + 468 = 1,092, added in columns",
    "1,092 is close to the estimate 1,120, so it is reasonable"])
W("M3 MMA 5a length", "rect_side_from_area", kind="solved", A=20, side=5, solution=[
    "A = l × w",
    "20 = l × 5",
    "20 = 4 × 5",
    "the length is 4 m"])
W("M3 MMA 5a new sides", "rect_scaled_sides", kind="solved", l=4, w=5, k_l=3, k_w=2,
  note="length 4 m from 5a", solution=[
    "5 m × 2 = 10 m",
    "4 m × 3 = 12 m",
    "a rectangle drawn with width 10 m and length 12 m"])
W("M3 MMA 5b", "rect_area_lw", kind="solved", l=12, w=10, note="sides from 5a", solution=[
    "A = l × w",
    "= 12 × 10",
    "= 120",
    "120 square meters"])
W("M3 MMA 5c", "rect_perimeters_difference", kind="solved", rects=[[4, 5], [12, 10]], note="sides from 5a",
  solution=[
    "sketch: 4 by 5 rectangle, every side labelled",
    "P = 2 × (l + w) = 2 × (4 + 5) = 2 × 9 = 18",
    "sketch: 12 by 10 rectangle, every side labelled",
    "P = 2 × (12 + 10) = 2 × 22 = 44",
    "44 − 18 = 26, in columns, renaming 1 ten as 10 ones",
    "26 meters more"])
W("M3 MMA 5d", "groups_scaled_total", kind="solved", g=4, x=13, k_g=2, k_x=2, solution=[
    "sketch: a 4 by 13 rectangle; a rectangle 8 by 26",
    "estimate: 8 × 26 ≈ 8 × 25 = 200",
    _std(26, 8),
    "208 is very close to the estimate 200, so it is reasonable"])

# ------------------------------------------------------------------ Lesson 14 (TE pp. 205-217)
W("M3 L14 AP", "times_as_many_chain_total", kind="solved", a=23, k1=3, k2=4, solution=[
    "tape diagrams: 1 unit of 23; 3 units; 3 × 4 units; all braced a",
    _std(23, 3),
    _std(69, 4),
    "23 + 69 + 276 = 368, added in columns",
    "a = 368"])
W("M3 L14 CD P1 size", "share_equally", t=12, k=4, solution=[
    "array: 12 dots in 4 circled groups of 3",
    "12 ÷ 4 = 3",
    "check: 3 × 4 = 12"])
W("M3 L14 CD P1 groups", "groups_of_size", t=12, x=3, solution=[
    "the same array: 4 circled groups of 3",
    "12 ÷ 3 = 4",
    "check: 4 × 3 = 12"])
W("M3 L14 CD P2 size", "share_equally", t=13, k=4, solution=[
    "array: 4 circled groups of 3, and 1 dot outside",
    "4 groups of 3 make 12, 1 left over",
    "13 ÷ 4: the quotient is 3, the remainder is 1",
    "check: 4 × 3 = 12, 12 + 1 = 13"])
W("M3 L14 CD P2 groups", "groups_of_size", t=13, x=3, solution=[
    "13 ÷ 3: 4 groups of 3 with 1 remaining",
    "the quotient is 4, the remainder is 1",
    "number bond: 13 is 12 and 1; 4 × 3 = 12, 12 + 1 = 13"])
W("M3 L14 CD P3 groups", "groups_of_size", t=13, x=6, solution=[
    "array: 2 circled groups of 6, and 1 dot outside",
    "6 + 6 = 12; 13 is odd, so 13 is not made of sixes: 1 is left over",
    "13 ÷ 6: the quotient is 2, the remainder is 1",
    "number bond: 13 is 12 (2 × 6) and 1; 2 × 6 = 12, 12 + 1 = 13"])
W("M3 L14 CD P3 size", "share_equally", t=13, k=2, solution=[
    "the same array: 2 groups of 6, 1 left over",
    "13 ÷ 2: 6 in each group, 1 left over",
    "tape diagram: 13 as 2 parts of 6 and a small shaded part, the remainder of 1",
    "check: 2 × 6 = 12, 12 + 1 = 13"])
W("M3 L14 CD P3 4 groups", "share_equally", t=13, k=4, solution=[
    "tape diagram: 13 as 4 parts of 3 and a shaded fifth part, the remainder of 1",
    "the quotient is 3, the remainder is 1",
    "number bond: 13 is 12 (4 × 3) and 1; 4 × 3 = 12, 12 + 1 = 13"])
W("M3 L14 CD P4", "full_groups_count", t=22, x=3, solution=[
    "tape diagram: 22, one part of 3 labelled, the number of parts ?, and a shaded remainder",
    "22 ÷ 3: the quotient is 7, the remainder is 1",
    "array: 7 circled groups of 3 and 1 dot",
    "7 full groups; the 1 left is less than a group of 3 (2 more would be needed for an eighth)",
    "after 7"])
W("M3 L14 PS 1", "groups_of_size", kind="solved", t=19, x=2, solution=[
    "19 ÷ 2",
    "array: 9 circled pairs and 1 dot",
    "the quotient is 9, the remainder is 1"])
W("M3 L14 PS 2", "groups_of_size_units", kind="solved", amount=3, unit="ft", x=8, to="in", per=12, solution=[
    "3 feet = 36 inches",
    "36 ÷ 8",
    "array: 4 circled rows of 8 dots and 4 dots",
    "the quotient is 4, the remainder is 4",
    "4 groups, 4 inches left over"])
W("M3 L14 PS 3", "share_equally", kind="solved", t=27, k=5, solution=[
    "array: 5 circled groups of 5 dots and 2 dots",
    "27 ÷ 5",
    "the quotient is 5, the remainder is 2"])
W("M3 L14 PS 4", "full_groups_count", kind="solved", t=42, x=8, solution=[
    "tape diagram: 42, one part of 8, the number of parts ?, a shaded remainder of 2",
    "counting by eights: 8, 16, 24, 32, 40, 48; 40 the last not over 42",
    "42 ÷ 8: the quotient is 5, the remainder is 2",
    "after 5"])
W("M3 L14 PS 5", "groups_of_size_used", kind="solved", t=76, x=8, solution=[
    "tape diagram: 76, one part of 8, the number of parts ?, a shaded remainder of 4",
    "counting by eights: 8, 16, 24, 32, 40, 48, 56, 72; 72 the last not over 76",
    "76 ÷ 8: the quotient is 9, the remainder is 4",
    "72 used, 4 left"])
W("M3 L14 PS 6", "packages_needed", kind="solved", k=7, n=45, solution=[
    "tape diagram: 45, one part of 7, the number of parts ?, a shaded remainder of 3",
    "counting by sevens: 7, 14, 21, 28, 35, 42, 49; 42 the last not over 45",
    "45 ÷ 7: the quotient is 6, the remainder is 3",
    "the remaining 3 need 1 more: 7"])

# ------------------------------------------------------------------ Lesson 15 (TE pp. 218-228)
W("M3 L15 AP", "packages_needed", kind="solved", k=4, n=38, solution=[
    "tape diagram: 38, one part of 4, the number of parts ?, a shaded remainder of 2",
    "array: 9 circled groups of 4 and 2 dots",
    "38 ÷ 4: Q = 9, R = 2",
    "9 × 4 = 36; 36 + 2 = 38",
    "9 groups hold 36, so 1 more holds the remaining 2: 10"])
W("M3 L15 CD P1 10 / 2", "quotient", a=10, b=2, solution=[
    "array: 2 circled rows of 5 dots: 10 ÷ 2 = 5",
    "area model on grid paper: a rectangle of area 10 with one side 2; mark off twos up to 10: the other side 5",
    "2 × 5 = 10; the side length 5 is the quotient: Q = 5"])
for _a, _b in ((11, 2), (16, 3), (23, 4)):
    _q, _r = divmod(_a, _b)
    W(f"M3 L15 CD P1 {_a} / {_b}", "quotient_remainder", a=_a, b=_b, solution=[
        f"area model on grid paper: side {_b}, lengthened by columns of {_b} while the area stays at most {_a}: "
        f"length {_q}, area {_b * _q}",
        f"{_b} × {_q + 1} = {_b * (_q + 1)} is more than {_a}",
        f"{_r} more square unit{'s' if _r > 1 else ''} drawn outside the rectangle",
        f"Q = {_q}, R = {_r}"])
W("M3 L15 CD P2", "quotient_remainder", a=38, b=4, solution=[
    "array: 9 circled groups of 4 and 2 dots",
    "area model on grid paper: side 4, length 9, and 2 more square units, half a column",
    "area model drawn without a grid: sides 4 and 9, area 36, and a half column of 2 square units",
    "Q = 9, R = 2"])
for _i, (_a, _b) in enumerate(((18, 6), (19, 6), (29, 3), (22, 5), (43, 4), (59, 7)), 1):
    _q, _r = divmod(_a, _b)
    _f = "quotient" if _r == 0 else "quotient_remainder"
    _rest = f" and {_r} dot{'s' if _r > 1 else ''} outside" if _r else ""
    W(f"M3 L15 PS {_i}a", _f, kind="solved", a=_a, b=_b, solution=[
        f"array: {_q} circled groups of {_b}{_rest}",
        f"quotient {_q}, remainder {_r}"])
    _sq = f", and {_r} more square unit{'s' if _r > 1 else ''} outlined beside it" if _r else ""
    _lab = f", area {_b * _q} labelled" if _i <= 2 else ""
    W(f"M3 L15 PS {_i}b", _f, kind="solved", a=_a, b=_b, solution=[
        f"area model: a rectangle with sides {_b} and {_q}{_lab}{_sq}"])

# ------------------------------------------------------------------ Lesson 16 (TE pp. 229-243)
W("M3 L16 CD P1 6 / 3", "quotient", a=6, b=3, solution=[
    "chart: 6 one-disks; 3 groups drawn below",
    "the ones dealt one at a time into the 3 groups, each crossed off: 2 ones in each group, none left",
    "6 ones ÷ 3 = 2 ones",
    _ld(6, 3),
    "3 groups of 2: 3 × 2 = 6"])
W("M3 L16 CD P1 36 / 3", "quotient", a=36, b=3, solution=[
    "chart: 3 ten-disks and 6 one-disks; 3 groups below",
    "3 tens ÷ 3 = 1 ten: the tens dealt into the groups and crossed off, none left",
    "6 ones ÷ 3 = 2 ones: the ones dealt into the groups and crossed off, none left",
    "each group: 1 ten 2 ones; 36 ÷ 3 = 12",
    "long division: 3 tens ÷ 3 = 1 ten; 1 ten × 3 = 3 tens; 3 tens − 3 tens = 0 tens; 6 ones written beside "
    "the 0 tens; 6 ones ÷ 3 = 2 ones; 2 ones × 3 = 6 ones; 6 ones − 6 ones = 0 ones; 12",
    "3 groups of 12: 3 × 12 = 36"])
W("M3 L16 CD P2 5 / 4", "quotient_remainder", a=5, b=4, solution=[
    "chart: 5 one-disks; 4 groups below",
    "1 one dealt into each group, crossed off; 1 one left, circled",
    _ld(5, 4)])
W("M3 L16 CD P2 45 / 4", "quotient_remainder", a=45, b=4, solution=[
    "chart: 4 ten-disks and 5 one-disks; 4 groups below",
    "4 tens ÷ 4 = 1 ten: 1 ten dealt into each group",
    "1 ten × 4 = 4 tens; 4 tens − 4 tens = 0 tens; the 5 ones written beside the 0",
    "5 ones ÷ 4 = 1 one: 1 one dealt into each group; 1 one × 4 = 4 ones; 5 ones − 4 ones = 1 one",
    "the 1 one left circled: the remainder",
    "45 ÷ 4 = 11 R1"])
W("M3 L16 CD P3 8 / 3", "quotient_remainder", a=8, b=3, solution=[
    "chart: 8 one-disks; 2 ones dealt into each of 3 groups; 2 ones left, circled",
    _ld(8, 3),
    _check(8, 3)])
W("M3 L16 CD P3 68 / 3", "quotient_remainder", a=68, b=3, solution=[
    "chart: 6 ten-disks and 8 one-disks; 2 tens and 2 ones dealt into each of 3 groups; 2 ones left, circled",
    _ld(68, 3),
    _check(68, 3)])
for _i, (_n, _d) in enumerate(((7, 2), (27, 2), (8, 3), (38, 3), (6, 4), (86, 4)), 1):
    _q, _r = divmod(_n, _d)
    _t, _o = divmod(_q, 10)
    _each = (f"{_t} ten{'s' if _t > 1 else ''} {_o} one{'s' if _o != 1 else ''}" if _t
             else f"{_o} one{'s' if _o != 1 else ''}")
    W(f"M3 L16 PS {_i}", "quotient_remainder", kind="solved", a=_n, b=_d, solution=[
        f"chart: {_n} as disks, dealt into {_d} groups and crossed off: {_each} in each group; {_r} "
        f"one{'s' if _r > 1 else ''} left, circled",
        _ld(_n, _d),
        _check(_n, _d)])

# ------------------------------------------------------------------ Lesson 17 (TE pp. 244-257)
W("M3 L17 AP method 1", "share_equally", kind="solved", t=98, k=2, note="98 given as 9 tens and 8 ones",
  solution=[
    "disks: 4 tens and 4 ones in each of 2 groups, a five-disk added to each",
    "all the ones shared, then the tens; 1 ten left, changed for 2 fives, 1 five to each group",
    "each: 4 tens 4 ones and 5"])
W("M3 L17 AP method 2", "share_equally", kind="solved", t=98, k=2, note="98 given as 9 tens and 8 ones",
  solution=[
    "tape diagram: 8 ones as 2 parts of 4",
    "tape diagram: 9 tens as 2 parts of 4 tens and a shaded part of 1 ten",
    "each: 4 tens, 4 ones and 5 more: 49"])
W("M3 L17 AP method 3", "share_equally", kind="solved", t=98, k=2, solution=[
    "50 + 50 = 100",
    "49 + 49 = 98",
    "each: 49"])
W("M3 L17 AP method 4", "share_equally", kind="solved", t=98, k=2, note="98 given as 9 tens and 8 ones",
  solution=[
    "number bond: 9 tens = 90, as 80 and 10",
    "8 ÷ 2 = 4",
    "80 ÷ 2 = 40",
    "10 ÷ 2 = 5",
    "4 + 40 + 5 = 49"])
W("M3 L17 CD P1 3 / 2", "quotient_remainder", a=3, b=2, solution=[
    "chart: 3 one-disks; 1 one in each of 2 groups; 1 one left, circled",
    _ld(3, 2)])
W("M3 L17 CD P1 30 / 2", "quotient", a=30, b=2, solution=[
    "mentally: 30 ÷ 2 = 15",
    "chart: 3 ten-disks; 1 ten dealt into each of 2 groups; 1 ten left",
    "the 1 ten changed for 10 ones, dealt into the 2 groups: 5 ones in each",
    "each group: 1 ten 5 ones, 15",
    _ld(30, 2)])
W("M3 L17 CD P2 4 / 3", "quotient_remainder", a=4, b=3, solution=[
    "chart: 4 one-disks; 1 one in each of 3 groups; 1 one left, circled",
    _ld(4, 3)])
W("M3 L17 CD P2 42 / 3", "quotient", a=42, b=3, solution=[
    "chart: 4 ten-disks and 2 one-disks; 1 ten dealt into each of 3 groups; 1 ten left",
    "an arrow shows the 1 ten changed for 10 ones: 10 ones + 2 ones = 12 ones",
    "12 ones dealt into the 3 groups: 4 ones in each",
    _ld(42, 3),
    "each group: 1 ten 4 ones, 14"])
W("M3 L17 CD P3", "quotient", a=84, b=3, solution=[
    "chart: 8 ten-disks and 4 one-disks; 2 tens dealt into each of 3 groups; 2 tens left",
    "the 2 tens changed for 20 ones: 24 ones, dealt into the groups: 8 ones in each",
    _ld(84, 3),
    "check: 28 × 3 = 84, standard algorithm"])
for _i, (_n, _d) in enumerate(((5, 2), (50, 2), (7, 2), (75, 3), (9, 4), (92, 4)), 1):
    _q, _r = divmod(_n, _d)
    _t, _o = divmod(_q, 10)
    _each = (f"{_t} ten{'s' if _t > 1 else ''} {_o} one{'s' if _o != 1 else ''}" if _t
             else f"{_o} one{'s' if _o != 1 else ''}")
    _ch = "; the tens left changed for ones and dealt" if _t and _n // 10 % _d else ""
    _left = f"; {_r} one{'s' if _r > 1 else ''} left, circled" if _r else ""
    W(f"M3 L17 PS {_i}", "quotient_remainder" if _r else "quotient", kind="solved", a=_n, b=_d, solution=[
        f"chart: {_n} as disks, dealt into {_d} groups and crossed off{_ch}: {_each} in each group{_left}",
        _ld(_n, _d),
        _check(_n, _d)])

# ------------------------------------------------------------------ Lesson 18 (TE pp. 257-267)
W("M3 L18 AP", "quotient", kind="solved", a=87, b=3, solution=[
    "tape diagram: 87 as 3 equal units, one unit c",
    _ld(87, 3)])
W("M3 L18 CD P1", "quotient", a=57, b=3, solution=[
    "57 = 5 tens 7 ones; the tens are divided first, since tens may have to be changed for ones",
    "chart: 1 ten in each of 3 groups; 2 tens left, unbundled as 20 ones; 20 ones + 7 ones = 27 ones",
    "27 ones ÷ 3 = 9 ones in each group",
    _ld(57, 3),
    "check: 19 × 3 = 57"])
W("M3 L18 CD P2", "quotient_remainder", a=86, b=5, solution=[
    "chart: 8 tens into 5 groups: 1 ten in each, 3 tens left; unbundled as 30 ones: 36 ones",
    "36 ones into 5 groups: 7 ones in each, 1 one left",
    _ld(86, 5),
    "check: 17 × 5, then 1 more"])
W("M3 L18 CD P3", "quotient_remainder", a=74, b=8, solution=[
    "7 tens cannot be divided into 8 groups",
    "the eights fact nearest 74: 8 × 9 = 72",
    "number bond: 74 is 72 and 2",
    "74 ÷ 8 = 9 R2"])
for _i, (_n, _d) in enumerate(((46, 2), (96, 3), (85, 5), (52, 4), (53, 3), (95, 4), (89, 6), (96, 6),
                                (60, 3), (60, 4), (95, 8), (95, 7)), 1):
    _r = _n % _d
    W(f"M3 L18 PS {_i}", "quotient_remainder" if _r else "quotient", kind="solved", a=_n, b=_d, solution=[
        _ld(_n, _d),
        _check(_n, _d)])

# ------------------------------------------------------------------ Lesson 19 (TE pp. 267-281)
W("M3 L19 AP", "share_equally", kind="solved", t=38, k=2, solution=[
    _ld(38, 2),
    "each: 19, as 1 ten, 1 five and 4 ones"])
W("M3 L19 CD P1", "quotient_remainder", a=41, b=3, solution=[
    "chart: 4 ten-disks and 1 one-disk; 3 groups below",
    "4 tens shared into 3 groups: 1 ten in each, 1 ten left",
    "the 1 ten unbundled: an arrow to 10 ones in the ones place; 11 ones",
    "11 ones dealt 1 to each group: 8 left; again: 5 left; again: 2 left, fewer than 3",
    "each group: 1 ten 3 ones; 2 ones left",
    "41 ÷ 3 = 13 R2",
    "check: (13 × 3) + 2 = 41"])
W("M3 L19 CD P2", "share_equally", t=64, k=4, note="64 given as 6 tens and 4 ones", solution=[
    "chart: 6 ten-disks and 4 one-disks; 4 groups below",
    "6 tens shared into 4 groups: 1 ten in each, 2 tens left",
    "the 2 tens changed for 20 ones: 24 ones, dealt into the 4 groups until none can be dealt equally: 6 in each, "
    "none left",
    "each: 1 ten 6 ones, 16",
    "check: 16 × 4 = 64"])
W("M3 L19 PS 1", "quotient_remainder", kind="solved", a=94, b=3, solution=[
    "chart: 9 ten-disks and 4 one-disks, dealt into 3 groups and crossed off: 3 tens 1 one in each group",
    "the 1 one left circled: the remainder"])
W("M3 L19 PS 2", "division_claim_check", kind="solved", a=94, b=3, q=30, r=4, solution=[
    "the remainder 4 is greater than the divisor 3, so the division can go on",
    "31 groups instead of 30",
    "94 ÷ 3 = 31 R1",
    "(3 × 31) + 1 = 94"])
W("M3 L19 PS 3", "quotient", kind="solved", a=72, b=3, solution=[
    "chart: 7 ten-disks and 2 one-disks; 2 tens in each of 3 groups, crossed off; 1 ten left",
    "the 1 ten decomposed into 10 ones: an arrow to 10 ones in the ones column, 12 ones",
    "12 ones dealt into the 3 groups: 4 ones in each, crossed off",
    "each group: 2 tens 4 ones = 24"])
W("M3 L19 PS 4a", "division_needs_regroup", kind="solved", a=56, b=2, solution=[
    "chart: 5 ten-disks and 6 one-disks; 2 tens in each of 2 groups; 1 ten left",
    "the 1 ten changed for 10 ones: an arrow to 10 ones, 16 ones, 8 in each group",
    "each group: 2 tens 8 ones = 28",
    "yes: the 1 ten left must be changed for 10 ones to be shared"])
W("M3 L19 PS 4b", "share_equally", kind="solved", t=56, k=2, note="56 given as 5 tens and 6 ones", solution=[
    "from the chart in 4a: each gets 2 tens and 8 ones"])
W("M3 L19 PS 5", "quotient", kind="solved", a=45, b=3, solution=[
    "the tens divided first: 1 ten in each of the 3 groups, 1 ten left",
    "the 1 ten decomposed into 10 ones: 15 ones",
    "15 ones distributed equally into the 3 groups: 5 ones in each",
    "45 ÷ 3 = 1 ten 5 ones = 15",
    "chart: 4 ten-disks crossed off, an arrow from the last to 10 ones; each group 1 ten 5 ones = 15"])
