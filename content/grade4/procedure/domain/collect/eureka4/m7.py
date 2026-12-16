"""Eureka Math grade 4, Module 7: Exploring Measurement with Multiplication (Teacher Edition, 2015), lessons 1-18
and the End-of-Module Assessment. See __init__.py for how each problem is written."""
from forms import form
from eureka4 import make

W = make(7)

form("conversion_table", "a larger unit and a smaller unit of the same kind, and a list of counts of the larger unit",
     "each count in the smaller unit (a two-column table), and the rule that converts them")
form("relations_find", "named amounts: some given, each other one given by a relation to the others (k times one, or one "
     "plus or minus an amount, maybe in another unit); an expression in the names; and the unit to give it in (two units, "
     "such as 'ft in', for an amount in both; 'any' when no unit is named)", "the expression's value in that unit")
form("to_whole_larger_unit", "an amount in a larger unit and a smaller unit (such as 2 gal 3 qt), and a unit to answer in",
     "the least amount that added to it makes a whole number of the larger unit, in that unit")
form("enough_for", "an amount, a count n and the amount each of the n needs (maybe in another unit)",
     "whether the amount is enough for all n")
form("last_side_from_perimeter", "a polygon's perimeter and the total length of all its sides but one",
     "the length of that side")
form("pieces_from_part", "an amount p that is 1/k of a whole amount, and a piece size s",
     "how many pieces of size s make the whole amount")
form("groups_pieces", "a count k and an amount x (k amounts of x in all), and a piece size s",
     "how many pieces of size s make the k amounts together")
form("packages_for_amount", "a package size and a needed amount (maybe in different units)",
     "the least number of packages holding at least the needed amount")
form("measure_relation_true", "two amounts of the same kind, each in its own unit, and a relation between them (<, > or =)",
     "whether the relation holds, and why")
form("conversion_scale_claim", "an amount a in a unit, a whole number k, and a smaller unit",
     "whether k times a's amount in the smaller unit gives k × a in the smaller unit, and why")
form("rect_area_less_rects", "a rectangle's length and width, and the lengths and widths of smaller rectangles placed "
     "inside it without overlapping", "the area of the rest")
form("notched_rect_design_area", "a figure drawn with no lengths, its shape described (such as a rectangle with a "
     "rectangular notch cut into the middle of one long side)", "side lengths that fit together, and the figure's area")
form("border_area", "a rectangle's length and width, the width of a border all around it, and the lengths and widths "
     "of any smaller rectangles placed in the border", "the area of the border they leave uncovered")
form("elapsed_time", "a start time and an end time, and a unit of time",
     "how long it is from the start to the end, in that unit")

# ------------------------------------------------------------------ Lesson 1 (TE pp. 13-25)
W("M7 L1 CD P1 1 lb", "unit_ratio", a="lb", b="oz", solution=[
    "a 1-pound weight on one pan of a balance, 1-ounce weights added to the other pan until it balances",
    "16 one-ounce weights balance it: 1 lb = 16 oz"])
W("M7 L1 CD P1 table", "conversion_table", big="lb", small="oz", counts=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], solution=[
    "1 lb = 16 oz",
    "2 lb: double 16 oz, 16 oz × 2 = 32 oz",
    "table: 1 → 16, 2 → 32, 3 → 48, 4 → 64, 5 → 80, 6 → 96, 7 → 112, 8 → 128, 9 → 144, 10 → 160",
    "rule: multiply the number of pounds by 16 (each row adds 16)"])
W("M7 L1 CD P1 15 lb times 16", "convert", q=15, unit="lb", to="oz", solution=[
    "15 lb × 16 = 240 oz"])
W("M7 L1 CD P1 15 lb 10 + 5", "convert", q=15, unit="lb", to="oz", solution=[
    "ounces in 10 lb + ounces in 5 lb, from the table",
    "15 lb = 240 oz"])
W("M7 L1 CD P1 15 lb 3 × 5", "convert", q=15, unit="lb", to="oz", solution=[
    "ounces in 5 lb, from the table, multiplied by 3",
    "15 lb = 240 oz"])
W("M7 L1 CD P1 12 lb 10 oz", "convert_compound", q="12 lb 10 oz", to="oz", solution=[
    ["convert the pounds to ounces, then add 10 oz",
     "12 × 16 oz = 192 oz",
     "192 oz + 10 oz = 202 oz"],
    ["convert the pounds to ounces, then add 10 oz",
     "from the table: 10 lb = 160 oz and 2 lb = 32 oz; 160 oz + 32 oz = 192 oz",
     "192 oz + 10 oz = 202 oz"],
])
W("M7 L1 CD P2 1 yd", "unit_ratio", a="yd", b="ft", solution=[
    "a yardstick is 36 in, a foot ruler 12 in",
    "3 foot rulers equal 1 yardstick: 1 yd = 3 ft"])
W("M7 L1 CD P2 37 yd 2 ft times 3", "convert_compound", q="37 yd 2 ft", to="ft", solution=[
    "37 × 3 = 111 ft",
    "111 ft + 2 ft = 113 ft"])
W("M7 L1 CD P2 37 yd 2 ft distributive", "convert_compound", q="37 yd 2 ft", to="ft", solution=[
    "37 yd = 30 yd + 7 yd",
    "= (30 × 3) ft + (7 × 3) ft = 90 ft + 21 ft = 111 ft",
    "111 ft + 2 ft = 113 ft"])
W("M7 L1 CD P3 1 ft", "unit_ratio", a="ft", b="in", solution=[
    "on the ruler, 12 inches make 1 foot: 1 ft = 12 in"])
W("M7 L1 CD P3 20 ft doubling", "convert", q=20, unit="ft", to="in", solution=[
    "10 ft = 120 in",
    "20 ft is double 10 ft: 120 in doubled = 240 in"])
W("M7 L1 CD P3 20 ft times 12", "convert", q=20, unit="ft", to="in", solution=[
    "1 ft = 12 in, so 20 × 12 = 240 in"])
W("M7 L1 PS 1", "convert", kind="solved", q=2, unit="lb", to="oz", solution=[
    "tape diagram: the whole 2 lb, cut into units of 1 oz, how many units ?",
    "1 lb = 16 oz",
    "2 lb = 32 oz",
    "32 one-ounce units"])
W("M7 L1 PS 2", "measure_difference", kind="solved", a="3 lb", b="35 oz", solution=[
    "tape diagram: a bar of 3 lb; a shorter bar of 35 oz with a dotted part ? making it as long",
    "1 lb = 16 oz",
    "3 lb = 48 oz",
    "48 oz − 35 oz = 13 oz"])
W("M7 L1 PS 3", "convert_compound", kind="solved", q="5 lb 4 oz", to="oz", solution=[
    "tape diagram: 5 units of 16 oz and a small unit of 4 oz, the whole 5 lb 4 oz = T oz",
    "1 unit = 16 oz",
    "5 units = 80 oz",
    "T = 80 oz + 4 oz = 84 oz"])
W("M7 L1 PS 4a", "conversion_table", kind="solved", big="lb", small="oz", counts=[1, 3, 7, 10, 17], solution=[
    "table: 1 → 16, 3 → 48, 7 → 112, 10 → 160, 17 → 272",
    "rule: multiply the number of pounds by 16"])
W("M7 L1 PS 4b", "conversion_table", kind="solved", big="ft", small="in", counts=[1, 2, 5, 10, 15], solution=[
    "table: 1 → 12, 2 → 24, 5 → 60, 10 → 120, 15 → 180",
    "rule: multiply the number of feet by 12"])
W("M7 L1 PS 4c", "conversion_table", kind="solved", big="yd", small="ft", counts=[1, 2, 4, 10, 14], solution=[
    "table: 1 → 3, 2 → 6, 4 → 12, 10 → 30, 14 → 42",
    "rule: multiply the number of yards by 3"])

# ------------------------------------------------------------------ Lesson 2 (TE pp. 26-42)
W("M7 L2 CD P1 1 gal", "unit_ratio", a="gal", b="qt", solution=[
    "a 1-gallon container filled with a 1-quart measure",
    "4 quarts fill it: 1 gal = 4 qt"])
W("M7 L2 CD P1 table", "conversion_table", big="gal", small="qt", counts=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], solution=[
    "1 gal = 4 qt",
    "rule: multiply the number of gallons by 4",
    "table: 1 → 4, 2 → 8, 3 → 12, 4 → 16, 5 → 20, 6 → 24, 7 → 28, 8 → 32, 9 → 36, 10 → 40"])
W("M7 L2 CD P1 13 gal", "convert", q=13, unit="gal", to="qt", solution=[
    "multiply the number of gallons by 4: 13 × 4 = 52",
    "13 gal = 52 qt"])
W("M7 L2 CD P2 1 qt", "unit_ratio", a="qt", b="pt", solution=[
    "a 1-quart container filled with a 1-pint measure",
    "2 pints fill it: 1 qt = 2 pt"])
W("M7 L2 CD P2 table", "conversion_table", big="qt", small="pt", counts=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], solution=[
    "1 qt = 2 pt",
    "rule: multiply the number of quarts by 2",
    "table: 1 → 2, 2 → 4, 3 → 6, 4 → 8, 5 → 10, 6 → 12, 7 → 14, 8 → 16, 9 → 18, 10 → 20"])
W("M7 L2 CD P2 13 qt 1 pt", "convert_compound", q="13 qt 1 pt", to="pt", solution=[
    "13 qt = 26 pt",
    "26 pt + 1 pt = 27 pt"])
W("M7 L2 CD P2 13 qt 1 pt by table", "convert_compound", q="13 qt 1 pt", to="pt", solution=[
    "10 qt = 20 pt and 3 qt = 6 pt",
    "20 pt + 6 pt = 26 pt",
    "26 pt + 1 pt = 27 pt"])
W("M7 L2 CD P2 1 gal", "unit_ratio", a="gal", b="pt", solution=[
    "the table's row for 4 qt: 4 qt = 8 pt",
    "4 qt = 1 gal",
    "so 1 gal = 8 pt (confirmed by pouring 8 pints into a gallon)"])
W("M7 L2 CD P2 2 gal 3 qt", "convert_compound", q="2 gal 3 qt", to="pt", solution=[
    "2 gal = 16 pt",
    "3 qt = 6 pt",
    "16 pt + 6 pt = 22 pt"])
W("M7 L2 CD P3 1 pt", "unit_ratio", a="pt", b="c", solution=[
    "a 1-pint container filled with a 1-cup measure",
    "2 cups fill it: 1 pt = 2 c"])
W("M7 L2 CD P3 1 qt", "unit_ratio", a="qt", b="c", solution=[
    "the table's row for 2 pt: 2 pt = 4 c",
    "2 pt = 1 qt",
    "so 1 qt = 4 c (confirmed by pouring 4 cups into a quart); rule: multiply the number of quarts by 4"])
W("M7 L2 CD P3 3 qt 1 pt", "convert_compound", q="3 qt 1 pt", to="c", solution=[
    "1 qt = 4 c, so 3 qt = 12 c",
    "1 pt = 2 c",
    "12 c + 2 c = 14 c"])
W("M7 L2 CD P3 1 gal", "unit_ratio", a="gal", b="c", solution=[
    "1 qt = 4 c",
    "4 qt = 1 gal",
    "so 1 gal = 4 × 4 c = 16 c"])
W("M7 L2 CD P4 A", "convert", q=5, unit="gal", to="c", solution=[
    "tape diagram: the whole 5 gal, 5 units of 4 qt, each unit 1 gal",
    "5 × 4 qt = 20 qt",
    "20 × 4 c = 80 c"])
W("M7 L2 CD P4 B", "convert", q=5, unit="gal", to="c", solution=[
    "tape diagram: the whole 1 gal, 4 units of 4 c, each unit 1 qt",
    "4 × 4 c = 16 c",
    "5 × 16 c = 80 c"])
W("M7 L2 PS 1", "convert", kind="solved", q=3, unit="qt", to="pt", solution=[
    "tape diagram: the whole 3 qt, 3 units of 2 pt",
    "1 unit = 2 pt",
    "3 units = 6 pt"])
W("M7 L2 PS 2", "measure_difference", kind="solved", a="3 gal 2 qt", b="8 qt", solution=[
    "tape diagram: a bar of 3 units of 1 gal and a unit of 2 qt, the whole 3 gal 2 qt; "
    "a bar of 8 qt with a dotted part w making it as long",
    "3 gal 2 qt = 14 qt",
    "14 qt − 8 qt = 6 qt"])
W("M7 L2 PS 3", "convert", kind="solved", q=4, unit="L", to="mL", solution=[
    "tape diagram: the whole 4 L, 4 units of 1,000 mL",
    "1 L = 1,000 mL",
    "4 L = 4,000 mL"])
W("M7 L2 PS 4a", "conversion_table", kind="solved", big="gal", small="qt", counts=[1, 3, 5, 10, 13], solution=[
    "table: 1 → 4, 3 → 12, 5 → 20, 10 → 40, 13 → 52",
    "rule: multiply the number of gallons by 4"])
W("M7 L2 PS 4b", "conversion_table", kind="solved", big="qt", small="pt", counts=[1, 2, 6, 10, 16], solution=[
    "table: 1 → 2, 2 → 4, 6 → 12, 10 → 20, 16 → 32",
    "rule: multiply the number of quarts by 2"])
W("M7 L2 PS 7", "how_many_fit", kind="solved", A="5 L", s="2 mL", solution=[
    "tape diagram: the whole 5 L, cut into units of 2 mL, how many units ?",
    "1 L = 1,000 mL",
    "5 L = 5,000 mL",
    "5,000 ÷ 2 = 2,500"])
W("M7 L2 PS 8", "measure_compare", kind="solved", a="16 gal", b="44 qt", solution=[
    "tape diagram: a bar of 16 gal, a shorter bar of 44 qt",
    "1 gal = 4 qt",
    "16 gal = 64 qt",
    "64 qt is greater than 44 qt, so 16 gal is greater"])
W("M7 L2 PS 9", "convert", kind="solved", q=9, unit="gal", to="c", solution=[
    "tape diagram: the whole 9 gal, cut into units of 1 c, how many units ?",
    "1 gal = 16 c",
    "9 gal = 144 c"])

# ------------------------------------------------------------------ Lesson 3 (TE pp. 43-53)
W("M7 L3 CD P1 table", "conversion_table", big="min", small="s", counts=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], solution=[
    "1 min = 60 s",
    "rule: multiply by 60",
    "table: 1 → 60, 2 → 120, 3 → 180, 4 → 240, 5 → 300, 6 → 360, 7 → 420, 8 → 480, 9 → 540, 10 → 600"])
W("M7 L3 CD P1 16 min by table", "convert", q=16, unit="min", to="s", solution=[
    "10 min = 600 s",
    "6 min = 360 s",
    "600 + 360 = 960",
    "16 min = 960 s"])
W("M7 L3 CD P1 16 min times 60", "convert", q=16, unit="min", to="s", solution=[
    "16 × 60 = 960",
    "16 min = 960 s"])
W("M7 L3 CD P2 1 h", "unit_ratio", a="h", b="min", solution=[
    "the clock face unwrapped as a number line from 0 to 12, each interval 5 min",
    "12 groups of 5 min: 1 h = 60 min"])
W("M7 L3 CD P2 table", "conversion_table", big="h", small="min", counts=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], solution=[
    "1 h = 60 min",
    "table: 1 → 60, 2 → 120, 3 → 180, 4 → 240, 5 → 300, 6 → 360, 7 → 420, 8 → 480, 9 → 540, 10 → 600",
    "rule: multiply by 60"])
W("M7 L3 CD P2 18 h by table", "convert", q=18, unit="h", to="min", solution=[
    "10 h = 600 min and 8 h = 480 min",
    "600 + 480 = 1,080",
    "18 h = 1,080 min"])
W("M7 L3 CD P2 18 h times 60", "convert", q=18, unit="h", to="min", solution=[
    "18 × 60 = 1,080",
    "18 h = 1,080 min"])
W("M7 L3 CD P2 18 min", "convert", q=18, unit="min", to="s", solution=[
    "the rule is multiply by 60, as for hours to minutes: 18 h = 1,080 min",
    "so 18 min = 1,080 s"])
W("M7 L3 CD P3 1 day", "unit_ratio", a="day", b="h", solution=[
    "the clock's number line shows 12 hours, half a day (12:00 a.m. to 12:00 p.m.)",
    "a full day is another 12 hours: 12 doubled, 1 day = 24 h"])
W("M7 L3 CD P3 14 days by table", "convert", q=14, unit="day", to="h", solution=[
    "10 days = 240 h and 4 days = 96 h",
    "240 h + 96 h = 336 h"])
W("M7 L3 CD P3 14 days times 24", "convert", q=14, unit="day", to="h", solution=[
    "14 × 24 = 336",
    "14 days = 336 h"])
W("M7 L3 CD P4 A", "convert_compound", q="12 day 14 h", to="h", solution=[
    "tape diagram: the whole 12 days 14 h, parts 10 days (240 h), 2 days (48 h) and 14 h",
    "12 days = 10 days + 2 days",
    "(10 × 24) + (2 × 24) = 240 + 48 = 288",
    "288 + 14 = 302 h"])
W("M7 L3 CD P4 B", "convert_compound", q="12 day 14 h", to="h", solution=[
    "tape diagram: the whole 12 days 14 h, 12 units of 24 h and a small part of 14 h",
    "12 × 24 = 288 (vertically: 48 + 240 = 288)",
    "288 + 14 = 302 h"])
W("M7 L3 CD P4 C", "convert_compound", q="12 day 14 h", to="h", solution=[
    "tape diagram: the whole 13 days, made of 12 days 14 h and 10 h more",
    "13 × 24 = 312 (vertically: 52 + 260 = 312)",
    "312 h − 10 h = 302 h"])
W("M7 L3 PS 1", "elapsed_time", kind="solved", start="6:00 a.m.", end="8:00 a.m.", unit="min", solution=[
    "number line from 0 to 12 with points at 6 and 8: 2 h between them",
    "1 h = 60 min",
    "2 h = 120 min"])
W("M7 L3 PS 2", "convert", kind="solved", q=6, unit="h", to="min", solution=[
    "tape diagram: the whole 6 h, 6 units, one marked 60 min",
    "1 h = 60 min",
    "6 h = 360 min"])
W("M7 L3 PS 3a", "conversion_table", kind="solved", big="h", small="min", counts=[1, 3, 6, 10, 15], solution=[
    "table: 1 → 60, 3 → 180, 6 → 360, 10 → 600, 15 → 900",
    "rule: multiply the number of hours by 60"])
W("M7 L3 PS 3b", "conversion_table", kind="solved", big="day", small="h", counts=[1, 2, 5, 7, 10], solution=[
    "table: 1 → 24, 2 → 48, 5 → 120, 7 → 168, 10 → 240",
    "rule: multiply the number of days by 24"])
W("M7 L3 PS 4f and 5", "convert_compound", kind="solved", q="23 h 5 min", to="min", solution=[
    "each hour is 60 min, so 60 min × 23, then add the last 5 min",
    "23 h 5 min = 1,385 min"])
W("M7 L3 PS 6", "convert_compound", kind="solved", q="14 min 43 s", to="s", solution=[
    "tape diagram: the whole 14 min 43 s, 14 units of 60 s and a small part of 43 s",
    "1 min = 60 s",
    "14 × 60 = 840: 14 min = 840 s",
    "840 + 43 = 883 s"])
W("M7 L3 PS 7", "convert_compound", kind="solved", q="4 week 3 day", to="h", solution=[
    "tape diagram: the whole 4 weeks 3 days, 4 units of 1 week (168 h) and a small part of 3 days (72 h)",
    "1 day = 24 h",
    "3 days = 72 h",
    "7 days = 168 h (24 × 7 = 168)",
    "4 weeks = 672 h (168 × 4 = 672)",
    "672 + 72 = 744 h"])

# ------------------------------------------------------------------ Lesson 4 (TE pp. 54-66)
W("M7 L4 CD P1 A", "relations_find", given={"A": "2 h"}, relations=["B = 2 × A"], find="B", unit="min", solution=[
    "tape diagram: A one unit of 2 h; B two such units, the whole ?",
    "2 × 60 min = 120 min",
    "2 × 120 min = 240 min"])
W("M7 L4 CD P1 B", "relations_find", given={"A": "2 h"}, relations=["B = 2 × A"], find="B", unit="min", solution=[
    "tape diagram: A one unit of 2 h; B two such units, the whole ?",
    "the 2 units are 4 h",
    "4 × 60 min = 240 min"])
W("M7 L4 CD P2 A", "relations_find", given={"A": "63 lb"}, relations=["A = 9 × B"], find="B", unit="oz", solution=[
    "tape diagram: A 9 units, the whole 63 lb; B one unit, ?",
    "63 lb ÷ 9 = 7 lb",
    "7 × 16 oz = 112 oz"])
W("M7 L4 CD P2 B", "relations_find", given={"A": "63 lb"}, relations=["A = 9 × B"], find="B", unit="oz", solution=[
    "tape diagram: A 9 units, the whole 63 lb; B one unit, ?",
    "63 × 16 oz = 1,008 oz (vertically: 378 + 630 = 1,008)",
    "1,008 oz ÷ 9 = 112 oz (long division)"])
W("M7 L4 CD P3 A", "relations_find", given={"A": "4 yd"}, relations=["B = 4 × A"], find="B − A", unit="ft", solution=[
    "tape diagram: A one unit of 4 yd; B four such units, the 3 units beyond A marked ?",
    "4 × 3 ft = 12 ft",
    "3 × 12 ft = 36 ft"])
W("M7 L4 CD P3 B", "relations_find", given={"A": "4 yd"}, relations=["B = 4 × A"], find="B − A", unit="ft", solution=[
    "tape diagram: A one unit of 4 yd; B four such units, the 3 units beyond A marked ?",
    "4 × 4 yd = 16 yd",
    "16 − 4 = 12",
    "12 × 3 ft = 36 ft"])
W("M7 L4 CD P4 A", "relations_find", given={"A": "11 L"}, relations=["B = 5 × A"], find="A + B", unit="mL", solution=[
    "tape diagram: A one unit of 11 L; B five such units; both together ?",
    "5 × 11 L = 55 L",
    "55 L + 11 L = 66 L",
    "66 × 1,000 mL = 66,000 mL"])
W("M7 L4 CD P4 B", "relations_find", given={"A": "11 L"}, relations=["B = 5 × A"], find="A + B", unit="mL", solution=[
    "tape diagram: A one unit of 11 L; B five such units; both together ?",
    "6 × 11 L = 66 L",
    "66 × 1,000 mL = 66,000 mL"])
W("M7 L4 CD P4 C", "relations_find", given={"A": "11 L"}, relations=["B = 5 × A"], find="A + B", unit="mL", solution=[
    "tape diagram: A one unit of 11 L; B five such units; both together ?",
    "11 L = 11,000 mL",
    "11,000 mL × 6 = 66,000 mL"])
W("M7 L4 CD P5 A", "relations_find", given={"A": "2 lb"}, relations=["B = 3 × A", "C = B − 10 oz"], find="C",
  unit="oz", solution=[
    "tape diagram: A one unit of 2 lb; B three such units; C as long as B less a dotted part of 10 oz, C marked ?",
    "B: 3 × 2 lb = 6 lb",
    "6 × 16 oz = 96 oz",
    "96 − 10 = 86 oz"])
W("M7 L4 CD P5 B", "relations_find", given={"A": "2 lb"}, relations=["B = 3 × A", "C = B − 10 oz"], find="C",
  unit="oz", solution=[
    "tape diagram: A one unit of 2 lb; B three such units; C as long as B less a dotted part of 10 oz, C marked ?",
    "A: 2 × 16 oz = 32 oz",
    "B: 3 × 32 oz = 96 oz",
    "C: 96 − 10 = 86 oz"])
W("M7 L4 PS 4", "relations_find", kind="solved", given={"A": "11 L"}, relations=["B = 5 × A"], find="A + B",
  unit="mL", solution=[
    "tape diagram: A one unit of 11 L; B five such units; both together ?",
    "11 L = 11,000 mL",
    "11,000 mL × 6 = 66,000 mL"])
W("M7 L4 PS 5", "relations_find", kind="solved", given={"A": "2 lb"}, relations=["B = 3 × A", "C = B − 10 oz"],
  find="C", unit="oz", solution=[
    "tape diagram: A one unit of 2 lb; B three such units; C as long as B less a dotted part of 10 oz, C marked ?",
    "A: 2 × 16 oz = 32 oz",
    "B: 3 × 32 oz = 96 oz",
    "C: 96 − 10 = 86 oz"])

# ------------------------------------------------------------------ Lesson 5 (TE pp. 67-78)
W("M7 L5 CD P1 A", "relations_find", given={"A": "5 ft"}, relations=["B = 2 × A"], find="A + B", unit="in", solution=[
    "2 × 5 ft = 10 ft",
    "10 + 5 = 15",
    "15 × 12 in = 180 in (vertically: 30 + 150 = 180)"])
W("M7 L5 CD P1 B", "relations_find", given={"A": "5 ft"}, relations=["B = 2 × A"], find="A + B", unit="in", solution=[
    "5 ft × 3 = 15 ft",
    "15 × 12 in = 180 in (vertically: 30 + 150 = 180)"])
W("M7 L5 CD P1 6 gal A", "relations_find", given={"A": "6 gal"}, relations=["B = 3 × A", "C = A + 2 qt"],
  find="A + B + C", unit="qt", solution=[
    "A: 6 gal",
    "B: 3 × 6 gal = 18 gal",
    "C: 6 gal 2 qt",
    "6 gal + 18 gal + 6 gal = 30 gal",
    "30 × 4 qt = 120 qt",
    "120 qt + 2 qt = 122 qt"])
W("M7 L5 CD P1 6 gal B", "relations_find", given={"A": "6 gal"}, relations=["B = 3 × A", "C = A + 2 qt"],
  find="A + B + C", unit="qt", solution=[
    "6 × 4 qt = 24 qt",
    "3 × 24 qt = 72 qt",
    "24 qt + 2 qt = 26 qt",
    "24 qt + 72 qt + 26 qt = 122 qt"])
W("M7 L5 CD P2 PS 1a", "relations_find", kind="solved", given={"A": "3 ft"}, relations=["B = 2 × A", "C = B − 5 in"],
  find="B + C", unit="ft in", solution=[
    "tape diagram: A one unit of 3 ft; B two units of 3 ft; C as long as B less 5 in; B and C together ?",
    "? = (3 ft × 2) + (6 ft − 5 in)",
    "C: 6 ft = 72 in, 72 in − 5 in = 67 in; or 6 ft − 5 in = 5 ft 7 in",
    "? = 6 ft + 5 ft 7 in = 11 ft 7 in"])
W("M7 L5 CD P2 PS 2", "relations_find", kind="solved", given={"A": "4 lb"}, relations=["B = 4 × A", "C = 2 × A + 30 oz"],
  find="A + B + C", unit="lb oz", solution=[
    "tape diagram: A one unit of 4 lb; B four units of 4 lb, 16 lb; C two units of 4 lb and a part of 30 oz; "
    "all three together ?",
    "30 oz = 1 lb 14 oz",
    "? = 4 lb + 16 lb + 9 lb 14 oz",
    "? = 29 lb 14 oz"])
W("M7 L5 PS 1a", "relations_find", kind="solved", given={"A": "3 ft"}, relations=["B = 2 × A", "C = B − 5 in"],
  find="B + C", unit="ft in", solution=[
    "tape diagram: A one unit of 3 ft; B two units of 3 ft; C as long as B less 5 in, labelled 5 ft 7 in; "
    "B and C together ?",
    "6 ft − 5 in: 6 ft decomposed as 5 ft 12 in, 6 ft − 5 in = 5 ft 7 in",
    "5 ft 7 in + 6 ft = 11 ft 7 in"])
W("M7 L5 PS 2", "relations_find", kind="solved", given={"A": "4 lb"}, relations=["B = 4 × A", "C = 2 × A + 30 oz"],
  find="A + B + C", unit="lb oz", solution=[
    "tape diagram: A one unit of 4 lb; B four units of 4 lb; C two units of 4 lb and a part of 30 oz; "
    "all three together ?",
    "4 lb × 7 = 28 lb",
    "30 oz decomposed as 1 lb 14 oz",
    "28 lb + 30 oz = 29 lb 14 oz"])

# ------------------------------------------------------------------ Lesson 6 (TE pp. 82-92)
W("M7 L6 CD P1 A", "mixed_sum", unit="mixed", xs=["2 qt", "3 qt"], solution=[
    "count on: 2 qt + 2 qt → 1 gal, + 1 qt → 1 gal 1 qt"])
W("M7 L6 CD P1 B", "mixed_sum", unit="mixed", xs=["2 qt", "3 qt"], solution=[
    "2 qt + 3 qt = 5 qt",
    "5 qt decomposed as 4 qt and 1 qt: 5 qt = 1 gal 1 qt"])
W("M7 L6 CD P1 C", "mixed_sum", unit="mixed", xs=["5 gal 2 qt", "3 qt"], solution=[
    "count on: 5 gal 2 qt + 2 qt → 6 gal, + 1 qt → 6 gal 1 qt"])
W("M7 L6 CD P1 D", "mixed_sum", unit="mixed", xs=["5 gal 2 qt", "3 qt"], solution=[
    "5 gal 2 qt + 3 qt = 5 gal 5 qt",
    "5 qt decomposed as 1 gal and 1 qt: 5 gal 5 qt = 6 gal 1 qt"])
W("M7 L6 CD P1 E", "mixed_sum", unit="mixed", xs=["5 gal 2 qt", "4 gal 3 qt"], solution=[
    "count on: 5 gal 2 qt + 4 gal → 9 gal 2 qt, + 2 qt → 10 gal, + 1 qt → 10 gal 1 qt"])
W("M7 L6 CD P1 F", "mixed_sum", unit="mixed", xs=["5 gal 2 qt", "4 gal 3 qt"], solution=[
    "add like units: 5 gal 2 qt + 4 gal 3 qt = 9 gal 5 qt",
    "5 qt decomposed as 1 gal and 1 qt: 9 gal 5 qt = 10 gal 1 qt"])
W("M7 L6 CD P2 1 qt − 3 c", "mixed_difference", unit="any", a="1 qt", b="3 c", solution=[
    "change 1 qt for 4 c",
    "4 c − 3 c = 1 c"])
W("M7 L6 CD P2 8 qt − 3 c", "mixed_difference", unit="any", a="8 qt", b="3 c", solution=[
    "8 qt decomposed as 7 qt and 4 c",
    "8 qt − 3 c = 7 qt 1 c"])
W("M7 L6 CD P2 8 qt 1 c − 3 c", "mixed_difference", unit="any", a="8 qt 1 c", b="3 c", solution=[
    "8 qt 1 c decomposed as 7 qt and 5 c: 1 qt taken out as 4 c, 4 c + 1 c = 5 c",
    "then subtract 3 c from the 5 c"])
W("M7 L6 CD P2 8 qt 1 c − 6 qt 3 c", "mixed_difference", unit="any", a="8 qt 1 c", b="6 qt 3 c", solution=[
    "8 qt 1 c decomposed as 7 qt and 5 c",
    "subtract like units: 7 qt − 6 qt = 1 qt",
    "5 c − 3 c = 2 c",
    "1 qt 2 c"])
W("M7 L6 CD P2 compensation", "mixed_difference", unit="any", a="8 qt 1 c", b="6 qt 3 c", solution=[
    "add 1 c to both: 8 qt 1 c − 6 qt 3 c = 8 qt 2 c − 7 qt"])
W("M7 L6 CD P2 counting up", "mixed_difference", unit="any", a="8 qt 1 c", b="6 qt 3 c", solution=[
    "count up from 6 qt 3 c: + 1 c → 7 qt, + 1 qt 1 c → 8 qt 1 c"])
W("M7 L6 PS 1a", "measure_sum", kind="solved", xs=["3 qt", "1 qt"], unit="gal", solution=[
    "3 qt + 1 qt: 4 qt = 1 gal"])
W("M7 L6 PS 1b", "measure_sum", kind="solved", xs=["2 gal 1 qt", "3 qt"], unit="gal", solution=[
    "1 qt + 3 qt: 4 qt = 1 gal",
    "2 gal 1 qt + 3 qt = 3 gal"])
W("M7 L6 PS 1c", "measure_difference", kind="solved", a="1 gal", b="1 qt", solution=[
    "1 gal renamed as 4 qt",
    "1 gal − 1 qt = 3 qt"])
W("M7 L6 PS 1d", "mixed_difference", kind="solved", unit="mixed", a="5 gal", b="1 qt", solution=[
    "5 gal decomposed as 4 gal and 4 qt",
    "5 gal − 1 qt = 4 gal 3 qt"])
W("M7 L6 PS 1e", "measure_sum", kind="solved", xs=["2 c", "2 c"], unit="qt", solution=[
    "each 2 c renamed as 1 pt",
    "2 c + 2 c = 1 qt"])
W("M7 L6 PS 1f", "measure_sum", kind="solved", xs=["1 qt 1 pt", "3 pt"], unit="qt", solution=[
    "1 pt + 3 pt: 4 pt = 2 qt",
    "1 qt 1 pt + 3 pt = 3 qt"])
W("M7 L6 PS 1g", "measure_difference", kind="solved", a="2 qt", b="3 pt", solution=[
    "2 qt renamed as 4 pt",
    "2 qt − 3 pt = 1 pt"])
W("M7 L6 PS 1h", "mixed_difference", kind="solved", unit="mixed", a="5 qt", b="3 c", solution=[
    "5 qt decomposed as 4 qt and 4 c",
    "5 qt − 3 c = 4 qt 1 c"])
W("M7 L6 PS 2a", "mixed_sum", kind="solved", unit="mixed", xs=["6 gal 3 qt", "3 qt"], solution=[
    "3 qt + 3 qt: 6 qt = 1 gal 2 qt",
    "6 gal 3 qt + 3 qt = 7 gal 2 qt"])
W("M7 L6 PS 2b", "mixed_sum", kind="solved", unit="mixed", xs=["10 gal 3 qt", "3 gal 3 qt"], solution=[
    "add like units: 13 gal 6 qt",
    "6 qt decomposed as 1 gal 2 qt",
    "14 gal 2 qt"])
W("M7 L6 PS 2c", "mixed_difference", kind="solved", unit="mixed", a="9 gal 1 pt", b="2 pt", solution=[
    "9 gal 1 pt renamed as 8 gal 9 pt",
    "8 gal 9 pt − 2 pt = 8 gal 7 pt"])
W("M7 L6 PS 2d", "mixed_difference", kind="solved", unit="mixed", a="7 gal 1 pt", b="2 gal 7 pt", solution=[
    "7 gal 1 pt renamed as 6 gal 9 pt",
    "6 gal 9 pt − 2 gal 7 pt = 4 gal 2 pt"])
W("M7 L6 PS 2e", "mixed_sum", kind="solved", unit="mixed", xs=["16 qt 2 c", "4 c"], solution=[
    "4 c renamed as 1 qt",
    "16 qt 2 c + 4 c = 17 qt 2 c"])
W("M7 L6 PS 2f", "mixed_sum", kind="solved", unit="mixed", xs=["6 gal 5 pt", "3 gal 3 pt"], solution=[
    "5 pt + 3 pt: 8 pt = 1 gal",
    "6 gal 5 pt + 3 gal 3 pt = 10 gal 0 pt"])
W("M7 L6 PS 3", "missing_part", kind="solved", whole="3 qt", part="1 qt 3 c", solution=[
    "tape diagram: the whole 3 qt, parts 1 qt 3 c and ?",
    "3 qt decomposed as 2 qt 4 c",
    "3 qt − 1 qt 3 c = 1 qt 1 c"])
W("M7 L6 PS 4a", "mixed_sum", kind="solved", unit="any", xs=["5 pt", "2 c", "1 gal 1 qt", "3 qt"], solution=[
    "each amount in pints: 2 c = 1 pt, 1 gal 1 qt = 10 pt, 3 qt = 6 pt",
    "tape diagram: parts 5 pt, 1 pt, 10 pt and 6 pt, the whole ?",
    "5 pt + 1 pt + 10 pt + 6 pt = 22 pt",
    "22 pt decomposed as 2 gal and 6 pt = 3 qt: 22 pt = 2 gal 3 qt"])
W("M7 L6 PS 4b", "to_whole_larger_unit", kind="solved", q="2 gal 3 qt", unit="c", note="the total found in 4a",
  solution=[
    "tape diagram: the whole 3 gal, parts 2 gal 3 qt and ?",
    "count up: 2 gal 3 qt + 1 qt → 3 gal",
    "1 qt = 4 c"])

# ------------------------------------------------------------------ Lesson 7 (TE pp. 93-104)
W("M7 L7 AP a", "mixed_sum", kind="solved", unit="any", xs=["1 gal 2 qt", "3 qt", "1 gal 3 qt"], solution=[
    "tape diagram: bars of 1 gal 2 qt, 3 qt and 1 gal 3 qt, together P",
    "P = 1 gal 2 qt + 3 qt + 1 gal 3 qt = 2 gal 8 qt",
    "8 qt decomposed as 4 qt and 4 qt; 4 qt = 1 gal",
    "P = 4 gal"])
W("M7 L7 AP b", "enough_for", kind="solved", amount="4 gal", n=26, each="2 c", note="the total found in part a",
  solution=[
    "1 gal = 16 c",
    "4 gal = 64 c",
    "needed: 26 × 2 = 52 c",
    "64 c is more than the 52 c needed, so it is enough"])
W("M7 L7 CD P1 8 in + 7 in A", "mixed_sum", unit="mixed", xs=["8 in", "7 in"], solution=[
    "count on: 8 in + 4 in → 1 ft, + 3 in → 1 ft 3 in"])
W("M7 L7 CD P1 8 in + 7 in B", "mixed_sum", unit="mixed", xs=["8 in", "7 in"], solution=[
    "8 in + 7 in = 15 in",
    "15 in decomposed as 12 in and 3 in: 15 in = 1 ft 3 in"])
W("M7 L7 CD P1 9 ft 8 in + 7 in A", "mixed_sum", unit="mixed", xs=["9 ft 8 in", "7 in"], solution=[
    "7 in broken apart as 4 in and 3 in",
    "count on: 9 ft 8 in + 4 in → 10 ft, + 3 in → 10 ft 3 in"])
W("M7 L7 CD P1 9 ft 8 in + 7 in B", "mixed_sum", unit="mixed", xs=["9 ft 8 in", "7 in"], solution=[
    "add like units: 9 ft 8 in + 7 in = 9 ft 15 in",
    "15 in decomposed as 1 ft 3 in",
    "9 ft 15 in = 10 ft 3 in"])
W("M7 L7 CD P1 9 ft 8 in + 6 ft 7 in A", "mixed_sum", unit="mixed", xs=["9 ft 8 in", "6 ft 7 in"], solution=[
    "count on: 9 ft 8 in + 6 ft → 15 ft 8 in, + 7 in → 16 ft 3 in"])
W("M7 L7 CD P1 9 ft 8 in + 6 ft 7 in B", "mixed_sum", unit="mixed", xs=["9 ft 8 in", "6 ft 7 in"], solution=[
    "add like units: 9 ft 8 in + 6 ft 7 in = 15 ft 15 in",
    "15 in decomposed as 1 ft 3 in",
    "15 ft 15 in = 16 ft 3 in"])
W("M7 L7 CD P1 3 yd 2 ft + 2 yd 2 ft A", "mixed_sum", unit="mixed", xs=["3 yd 2 ft", "2 yd 2 ft"], solution=[
    "count on: 3 yd 2 ft + 2 yd → 5 yd 2 ft",
    "2 ft broken apart to complete a yard: + 1 ft → 6 yd",
    "+ 1 ft left → 6 yd 1 ft"])
W("M7 L7 CD P1 3 yd 2 ft + 2 yd 2 ft B", "mixed_sum", unit="mixed", xs=["3 yd 2 ft", "2 yd 2 ft"], solution=[
    "add like units: 3 yd 2 ft + 2 yd 2 ft = 5 yd 4 ft",
    "4 ft decomposed as 3 ft (1 yd) and 1 ft",
    "5 yd 4 ft = 6 yd 1 ft"])
W("M7 L7 CD P2 1 ft − 9 in", "mixed_difference", unit="any", a="1 ft", b="9 in", solution=[
    "convert the foot to inches: 1 ft − 9 in = 12 in − 9 in = 3 in"])
W("M7 L7 CD P2 7 ft − 9 in", "mixed_difference", unit="any", a="7 ft", b="9 in", solution=[
    "convert only one of the feet: 7 ft decomposed as 6 ft and 12 in",
    "7 ft − 9 in = 6 ft 3 in"])
W("M7 L7 CD P2 7 ft 4 in − 9 in", "mixed_difference", unit="any", a="7 ft 4 in", b="9 in", solution=[
    "decompose 1 ft into 12 in: 7 ft 4 in = 6 ft 16 in",
    "7 ft 4 in − 9 in = 6 ft 7 in"])
W("M7 L7 CD P2 7 ft 4 in − 5 ft 9 in", "mixed_difference", unit="any", a="7 ft 4 in", b="5 ft 9 in", solution=[
    "decompose 1 ft into 12 in: 7 ft 4 in = 6 ft 16 in",
    "subtract feet from feet and inches from inches: 7 ft 4 in − 5 ft 9 in = 1 ft 7 in"])
W("M7 L7 CD P2 7 yd 1 ft − 2 yd 2 ft", "mixed_difference", unit="any", a="7 yd 1 ft", b="2 yd 2 ft", solution=[
    "decompose 1 yd into 3 ft: 7 yd 1 ft = 6 yd 4 ft",
    "6 yd − 2 yd = 4 yd",
    "4 ft − 2 ft = 2 ft",
    "7 yd 1 ft − 2 yd 2 ft = 4 yd 2 ft"])
W("M7 L7 CD P2 compensation", "mixed_difference", unit="any", a="7 ft 4 in", b="5 ft 9 in", solution=[
    "add 3 in to both: 7 ft 4 in − 5 ft 9 in = 7 ft 7 in − 6 ft"])
W("M7 L7 CD P2 counting up", "mixed_difference", unit="any", a="7 ft 4 in", b="5 ft 9 in", solution=[
    "count up from 5 ft 9 in: + 3 in → 6 ft, + 1 ft 4 in → 7 ft 4 in"])
W("M7 L7 PS 1a", "measure_sum", kind="solved", xs=["1 ft", "2 ft"], unit="yd", solution=[
    "1 ft + 2 ft: 3 ft",
    "1 ft + 2 ft = 1 yd"])
W("M7 L7 PS 1b", "measure_sum", kind="solved", xs=["3 yd 1 ft", "2 ft"], unit="yd", solution=[
    "1 ft + 2 ft: 3 ft",
    "3 yd 1 ft + 2 ft = 4 yd"])
W("M7 L7 PS 1c", "measure_difference", kind="solved", a="1 yd", b="1 ft", solution=[
    "1 yd renamed as 3 ft",
    "1 yd − 1 ft = 2 ft"])
W("M7 L7 PS 1d", "mixed_difference", kind="solved", unit="mixed", a="8 yd", b="1 ft", solution=[
    "8 yd decomposed as 7 yd and 3 ft",
    "8 yd − 1 ft = 7 yd 2 ft"])
W("M7 L7 PS 1e", "measure_sum", kind="solved", xs=["3 in", "9 in"], unit="ft", solution=[
    "3 in + 9 in: 12 in",
    "3 in + 9 in = 1 ft"])
W("M7 L7 PS 1f", "mixed_sum", kind="solved", unit="mixed", xs=["6 in", "9 in"], solution=[
    "6 in + 9 in: 15 in",
    "6 in + 9 in = 1 ft 3 in"])
W("M7 L7 PS 1g", "measure_difference", kind="solved", a="1 ft", b="8 in", solution=[
    "1 ft renamed as 12 in",
    "1 ft − 8 in = 4 in"])
W("M7 L7 PS 1h", "mixed_difference", kind="solved", unit="mixed", a="5 ft", b="8 in", solution=[
    "5 ft decomposed as 4 ft and 12 in",
    "5 ft − 8 in = 4 ft 4 in"])
W("M7 L7 PS 2a", "mixed_sum", kind="solved", unit="mixed", xs=["5 yd 2 ft", "2 ft"], solution=[
    "2 ft + 2 ft: 4 ft, decomposed as 1 yd 1 ft",
    "5 yd 2 ft + 2 ft = 6 yd 1 ft"])
W("M7 L7 PS 2b", "mixed_sum", kind="solved", unit="mixed", xs=["7 yd 2 ft", "2 yd 2 ft"], solution=[
    "the second 2 ft broken apart as 1 ft and 1 ft",
    "2 ft + 1 ft = 1 yd",
    "7 yd 2 ft + 2 yd 2 ft = 10 yd 1 ft"])
W("M7 L7 PS 2c", "mixed_difference", kind="solved", unit="mixed", a="4 yd 1 ft", b="2 ft", solution=[
    "4 yd 1 ft renamed as 3 yd 4 ft",
    "4 yd 1 ft − 2 ft = 3 yd 2 ft"])
W("M7 L7 PS 2d", "mixed_difference", kind="solved", unit="mixed", a="6 yd 1 ft", b="2 yd 2 ft", solution=[
    "6 yd 1 ft renamed as 5 yd 4 ft",
    "6 yd 1 ft − 2 yd 2 ft = 3 yd 2 ft"])
W("M7 L7 PS 2e", "mixed_sum", kind="solved", unit="mixed", xs=["6 ft 9 in", "4 in"], solution=[
    "9 in + 4 in: 13 in, decomposed as 1 ft 1 in",
    "6 ft 9 in + 4 in = 7 ft 1 in"])
W("M7 L7 PS 2f", "mixed_sum", kind="solved", unit="mixed", xs=["4 ft 4 in", "3 ft 11 in"], solution=[
    "4 in broken apart as 3 in and 1 in",
    "1 in + 11 in = 1 ft",
    "4 ft 4 in + 3 ft 11 in = 8 ft 3 in"])
W("M7 L7 PS 2g", "mixed_difference", kind="solved", unit="mixed", a="34 ft 4 in", b="8 in", solution=[
    "34 ft 4 in renamed as 33 ft 16 in",
    "34 ft 4 in − 8 in = 33 ft 8 in"])
W("M7 L7 PS 2h", "mixed_difference", kind="solved", unit="mixed", a="7 ft 1 in", b="5 ft 10 in", solution=[
    "7 ft 1 in renamed as 6 ft 13 in",
    "7 ft 1 in − 5 ft 10 in = 1 ft 3 in"])
W("M7 L7 PS 3", "compare_difference", kind="solved", a="6 ft 2 in", b="3 ft 6 in", solution=[
    "tape diagram: a bar of 6 ft 2 in; a shorter bar of 3 ft 6 in with a dotted part ? making it as long",
    "6 ft 2 in renamed as 5 ft 14 in",
    "6 ft 2 in − 3 ft 6 in = 2 ft 8 in"])
W("M7 L7 PS 4", "mixed_sum", kind="solved", unit="any", xs=["10 ft 4 in", "3 ft 9 in"], solution=[
    "tape diagram: parts 10 ft 4 in and 3 ft 9 in, the whole ?",
    "count on: 3 ft 9 in + 10 ft → 13 ft 9 in, + 3 in → 14 ft, + 1 in → 14 ft 1 in"])
W("M7 L7 PS 5a", "last_side_from_perimeter", kind="solved", perimeter="18 ft 2 in", others="12 ft 4 in", solution=[
    "tape diagram: the whole 18 ft 2 in, four parts, three of them together 12 ft 4 in, the fourth ?",
    "count up: 12 ft 4 in + 8 in → 13 ft, + 5 ft → 18 ft, + 2 in → 18 ft 2 in",
    "8 in + 5 ft + 2 in = 5 ft 10 in"])
W("M7 L7 PS 5b", "perimeter_of_kind", kind="solved", shape="equilateral triangle", side="5 ft 10 in",
  note="the side found in 5a", solution=[
    "tape diagram: 3 units of 5 ft 10 in, the whole ?",
    "3 × 5 ft 10 in = (3 × 5 ft) + (3 × 10 in) = 15 ft 30 in",
    "30 in decomposed as 24 in and 6 in; 24 in = 2 ft",
    "= 17 ft 6 in"])

# ------------------------------------------------------------------ Lesson 8 (TE pp. 105-115)
W("M7 L8 CD P1 4 lb 11 oz + 15 oz A", "mixed_sum", unit="any", xs=["4 lb 11 oz", "15 oz"], solution=[
    "count on: 4 lb 11 oz + 5 oz → 5 lb, + 10 oz → 5 lb 10 oz"])
W("M7 L8 CD P1 4 lb 11 oz + 15 oz B", "mixed_sum", unit="any", xs=["4 lb 11 oz", "15 oz"], solution=[
    "add a pound, then take away an ounce: 4 lb 11 oz + 1 lb → 5 lb 11 oz, − 1 oz → 5 lb 10 oz"])
W("M7 L8 CD P1 4 lb 11 oz + 15 oz C", "mixed_sum", unit="any", xs=["4 lb 11 oz", "15 oz"], solution=[
    "add like units: 4 lb 11 oz + 15 oz = 4 lb 26 oz",
    "26 oz decomposed as 16 oz and 10 oz",
    "4 lb 26 oz = 5 lb 10 oz"])
W("M7 L8 CD P1 24 lb 8 oz + 9 lb 13 oz A", "mixed_sum", unit="any", xs=["24 lb 8 oz", "9 lb 13 oz"], solution=[
    "add like units: 24 lb 8 oz + 9 lb 13 oz = 33 lb 21 oz",
    "21 oz decomposed as 16 oz and 5 oz",
    "33 lb 21 oz = 34 lb 5 oz"])
W("M7 L8 CD P1 24 lb 8 oz + 9 lb 13 oz B", "mixed_sum", unit="any", xs=["24 lb 8 oz", "9 lb 13 oz"], solution=[
    "count on: 24 lb 8 oz + 9 lb → 33 lb 8 oz, + 13 oz → 33 lb 21 oz",
    "21 oz decomposed as 1 lb 5 oz",
    "33 lb 21 oz = 34 lb 5 oz"])
W("M7 L8 CD P1 24 lb 8 oz + 9 lb 13 oz C", "mixed_sum", unit="any", xs=["24 lb 8 oz", "9 lb 13 oz"], solution=[
    "9 lb 13 oz is 3 oz less than 10 lb",
    "24 lb 8 oz + 10 lb → 34 lb 8 oz, − 3 oz → 34 lb 5 oz"])
W("M7 L8 CD P2 6 lb 7 oz − 12 oz A", "mixed_difference", unit="any", a="6 lb 7 oz", b="12 oz", solution=[
    "6 lb 7 oz decomposed as 5 lb 23 oz",
    "6 lb 7 oz − 12 oz = 5 lb 11 oz"])
W("M7 L8 CD P2 6 lb 7 oz − 12 oz B", "mixed_difference", unit="any", a="6 lb 7 oz", b="12 oz", solution=[
    "add 4 oz to both: 6 lb 7 oz − 12 oz = 6 lb 11 oz − 1 lb",
    "= 5 lb 11 oz"])
W("M7 L8 CD P2 6 lb 7 oz − 12 oz C", "mixed_difference", unit="any", a="6 lb 7 oz", b="12 oz", solution=[
    "count down: 6 lb 7 oz − 7 oz → 6 lb, − 5 oz → 5 lb 11 oz"])
W("M7 L8 CD P2 6 lb 7 oz − 12 oz D", "mixed_difference", unit="any", a="6 lb 7 oz", b="12 oz", solution=[
    "6 lb 7 oz decomposed as 5 lb 7 oz and 16 oz",
    "12 oz taken from the 16 oz: 16 oz − 12 oz = 4 oz",
    "6 lb 7 oz − 12 oz = 5 lb 7 oz + 4 oz = 5 lb 11 oz"])
W("M7 L8 CD P2 5 lb 9 oz − 2 lb 14 oz compensation", "mixed_difference", unit="any", a="5 lb 9 oz",
  b="2 lb 14 oz", solution=[
    "14 oz is 2 oz less than 1 lb: add 2 oz to both",
    "5 lb 9 oz − 2 lb 14 oz = 5 lb 11 oz − 3 lb"])
W("M7 L8 CD P2 5 lb 9 oz − 2 lb 14 oz take from a pound", "mixed_difference", unit="any", a="5 lb 9 oz",
  b="2 lb 14 oz", solution=[
    "subtract the 2 lb first",
    "then subtract the 14 oz from 16 oz (a pound)"])
W("M7 L8 CD P2 5 lb 9 oz − 2 lb 14 oz rename", "mixed_difference", unit="any", a="5 lb 9 oz", b="2 lb 14 oz",
  solution=[
    "rename 5 lb 9 oz as 4 lb 25 oz",
    "subtract like units"])
W("M7 L8 CD P2 5 lb 9 oz − 2 lb 14 oz count up", "mixed_difference", unit="any", a="5 lb 9 oz", b="2 lb 14 oz",
  solution=[
    "count up from 2 lb 14 oz: + 2 oz → 3 lb, + 2 lb → 5 lb, + 9 oz → 5 lb 9 oz"])
W("M7 L8 PS 1a", "measure_sum", kind="solved", xs=["7 oz", "9 oz"], unit="lb", solution=[
    "7 oz + 9 oz: 16 oz",
    "7 oz + 9 oz = 1 lb"])
W("M7 L8 PS 1b", "measure_sum", kind="solved", xs=["1 lb 5 oz", "11 oz"], unit="lb", solution=[
    "5 oz + 11 oz: 16 oz",
    "1 lb 5 oz + 11 oz = 2 lb"])
W("M7 L8 PS 1c", "measure_difference", kind="solved", a="1 lb", b="13 oz", solution=[
    "16 oz − 13 oz",
    "1 lb − 13 oz = 3 oz"])
W("M7 L8 PS 1d", "mixed_difference", kind="solved", unit="mixed", a="12 lb", b="4 oz", solution=[
    "12 lb decomposed as 11 lb and 16 oz",
    "12 lb − 4 oz = 11 lb 12 oz"])
W("M7 L8 PS 1e", "mixed_sum", kind="solved", unit="mixed", xs=["3 lb 9 oz", "9 oz"], solution=[
    "= 3 lb 18 oz",
    "18 oz decomposed as 16 oz and 2 oz",
    "3 lb 9 oz + 9 oz = 4 lb 2 oz"])
W("M7 L8 PS 1f", "mixed_sum", kind="solved", unit="mixed", xs=["30 lb 9 oz", "9 lb 9 oz"], solution=[
    "= 39 lb 18 oz",
    "18 oz decomposed as 16 oz and 2 oz",
    "30 lb 9 oz + 9 lb 9 oz = 40 lb 2 oz"])
W("M7 L8 PS 1g", "mixed_difference", kind="solved", unit="mixed", a="25 lb 2 oz", b="14 oz", solution=[
    "25 lb 2 oz renamed as 24 lb 18 oz",
    "25 lb 2 oz − 14 oz = 24 lb 4 oz"])
W("M7 L8 PS 1h", "mixed_difference", kind="solved", unit="mixed", a="125 lb 2 oz", b="12 lb 3 oz", solution=[
    "125 lb 2 oz renamed as 124 lb 18 oz",
    "125 lb 2 oz − 12 lb 3 oz = 112 lb 15 oz"])
W("M7 L8 PS 2", "missing_part", kind="solved", whole="27 lb", part="15 lb 9 oz", solution=[
    "tape diagram: the whole 27 lb, parts 15 lb 9 oz and A",
    "count up: 15 lb 9 oz + 7 oz → 16 lb, + 11 lb → 27 lb",
    "A = 11 lb 7 oz"])
W("M7 L8 PS 3", "relations_find", kind="solved", given={"A": "3 oz"}, relations=["B = A + 3 oz", "C = 3 × B"],
  find="C", unit="lb oz", solution=[
    "tape diagram: A one unit of 3 oz; B two such units; C three times B, six units, marked C",
    "6 × 3 oz = 18 oz",
    "C = 1 lb 2 oz"])
W("M7 L8 PS 4a", "mixed_sum", kind="solved", unit="any", xs=["5 lb 12 oz", "1 lb", "2 lb 14 oz"], solution=[
    "tape diagram: parts 5 lb 12 oz, 2 lb 14 oz and 1 lb, the whole B",
    "6 lb 12 oz + 2 lb 14 oz = 8 lb 26 oz",
    "26 oz decomposed as 16 oz and 10 oz",
    "B = 9 lb 10 oz"])
W("M7 L8 PS 4b", "sums_compare", kind="solved",
  xs=["5 lb 12 oz", "1 lb", "11 oz", "11 oz", "3 lb 8 oz", "3 lb 8 oz", "2 lb 14 oz"],
  ys=["2 lb 5 oz", "1 lb", "2 lb 14 oz"], solution=[
    "tape diagram: the first bar of 5 lb 12 oz, 7 lb (2 × 3 lb 8 oz) and 22 oz (2 × 11 oz); the second bar 2 lb 5 oz "
    "and a difference w (the amounts in both lists left out)",
    "5 lb 12 oz + 7 lb + 22 oz = 12 lb 34 oz",
    "34 oz decomposed as 16 oz, 16 oz and 2 oz: = 14 lb 2 oz",
    "14 lb 2 oz renamed as 13 lb 18 oz",
    "14 lb 2 oz − 2 lb 5 oz = 11 lb 13 oz",
    "w = 11 lb 13 oz: the second list's total is less by 11 lb 13 oz"])

# ------------------------------------------------------------------ Lesson 9 (TE pp. 116-126)
W("M7 L9 CD P1 2 h 45 min + 50 min A", "mixed_sum", unit="any", xs=["2 h 45 min", "50 min"], solution=[
    "50 min decomposed to complete an hour: 2 h 45 min + 15 min → 3 h, + 35 min → 3 h 35 min"])
W("M7 L9 CD P1 2 h 45 min + 50 min B", "mixed_sum", unit="any", xs=["2 h 45 min", "50 min"], solution=[
    "50 min is 10 min less than 1 h",
    "2 h 45 min + 1 h → 3 h 45 min, − 10 min → 3 h 35 min"])
W("M7 L9 CD P1 2 h 45 min + 50 min C", "mixed_sum", unit="any", xs=["2 h 45 min", "50 min"], solution=[
    "add the minutes: 2 h 45 min + 50 min = 2 h 95 min",
    "95 min decomposed as 60 min and 35 min",
    "2 h 95 min = 3 h 35 min"])
W("M7 L9 CD P1 3 days 12 h + 9 days 20 h A", "mixed_sum", unit="any", xs=["3 day 12 h", "9 day 20 h"], solution=[
    "count on: 3 days 12 h + 9 days → 12 days 12 h, + 12 h → 13 days, + 8 h → 13 days 8 h"])
W("M7 L9 CD P1 3 days 12 h + 9 days 20 h B", "mixed_sum", unit="any", xs=["3 day 12 h", "9 day 20 h"], solution=[
    "add like units: 3 days 12 h + 9 days 20 h = 12 days 32 h",
    "32 h decomposed as 1 day 8 h",
    "12 days 32 h = 13 days 8 h"])
W("M7 L9 CD P1 3 days 12 h + 9 days 20 h C", "mixed_sum", unit="any", xs=["3 day 12 h", "9 day 20 h"], solution=[
    "9 days 20 h is 4 h less than 10 days",
    "3 days 12 h + 10 days → 13 days 12 h, − 4 h → 13 days 8 h"])
W("M7 L9 CD P2 7 h 15 min − 38 min A", "mixed_difference", unit="any", a="7 h 15 min", b="38 min", solution=[
    "count down: 7 h 15 min − 15 min → 7 h, − 23 min → 6 h 37 min"])
W("M7 L9 CD P2 7 h 15 min − 38 min B", "mixed_difference", unit="any", a="7 h 15 min", b="38 min", solution=[
    "rename an hour as 60 min: 7 h 15 min = 6 h 75 min",
    "75 min − 38 min: 7 h 15 min − 38 min = 6 h 37 min"])
W("M7 L9 CD P2 7 h 15 min − 38 min C", "mixed_difference", unit="any", a="7 h 15 min", b="38 min", solution=[
    "7 h 15 min decomposed as 6 h 15 min and 60 min",
    "60 min − 38 min = 22 min",
    "6 h 15 min + 22 min = 6 h 37 min"])
W("M7 L9 CD P2 7 h 15 min − 38 min D", "mixed_difference", unit="any", a="7 h 15 min", b="38 min", solution=[
    "add 22 min to both: 7 h 15 min − 38 min = 7 h 37 min − 1 h",
    "= 6 h 37 min"])
W("M7 L9 CD P2 25 min 8 s − 12 min 46 s A", "mixed_difference", unit="any", a="25 min 8 s", b="12 min 46 s",
  solution=[
    "count down: 25 min 8 s − 12 min → 13 min 8 s, − 8 s → 13 min, − 38 s → 12 min 22 s"])
W("M7 L9 CD P2 25 min 8 s − 12 min 46 s B", "mixed_difference", unit="any", a="25 min 8 s", b="12 min 46 s",
  solution=[
    "rename 25 min 8 s as 24 min 68 s",
    "subtract minutes from minutes and seconds from seconds: 25 min 8 s − 12 min 46 s = 12 min 22 s"])
W("M7 L9 CD P2 25 min 8 s − 12 min 46 s C", "mixed_difference", unit="any", a="25 min 8 s", b="12 min 46 s",
  solution=[
    "add 14 s to both: 25 min 8 s − 12 min 46 s = 25 min 22 s − 13 min",
    "= 12 min 22 s"])
W("M7 L9 PS 1a", "measure_sum", kind="solved", xs=["23 min", "37 min"], unit="h", solution=[
    "37 min decomposed as 7 min and 30 min",
    "23 min + 7 min = 30 min",
    "30 min + 30 min = 60 min",
    "23 min + 37 min = 1 h"])
W("M7 L9 PS 1b", "measure_sum", kind="solved", xs=["1 h 11 min", "49 min"], unit="h", solution=[
    "11 min decomposed as 10 min and 1 min",
    "1 min + 49 min = 50 min",
    "50 min + 10 min = 60 min",
    "1 h 11 min + 49 min = 2 h"])
W("M7 L9 PS 1c", "measure_difference", kind="solved", a="1 h", b="12 min", solution=[
    "1 h = 60 min",
    "60 min − 12 min",
    "1 h − 12 min = 48 min"])
W("M7 L9 PS 1d", "mixed_difference", kind="solved", unit="mixed", a="4 h", b="12 min", solution=[
    "4 h decomposed as 3 h and 60 min",
    "60 min − 12 min = 48 min",
    "4 h − 12 min = 3 h 48 min"])
W("M7 L9 PS 1e", "measure_sum", kind="solved", xs=["22 s", "38 s"], unit="min", solution=[
    "38 s decomposed as 8 s and 30 s",
    "22 s + 8 s + 30 s = 60 s",
    "22 s + 38 s = 1 min"])
W("M7 L9 PS 1f", "mixed_difference", kind="solved", unit="mixed", a="3 min", b="45 s", solution=[
    "3 min decomposed as 2 min and 60 s",
    "60 s − 45 s = 15 s",
    "3 min − 45 s = 2 min 15 s"])
W("M7 L9 PS 2a", "mixed_sum", kind="solved", unit="mixed", xs=["3 h 45 min", "25 min"], solution=[
    "25 min decomposed as 15 min and 10 min",
    "3 h + 60 min + 10 min",
    "3 h 45 min + 25 min = 4 h 10 min"])
W("M7 L9 PS 2b", "mixed_sum", kind="solved", unit="mixed", xs=["2 h 45 min", "6 h 25 min"], solution=[
    "25 min decomposed as 15 min and 10 min",
    "2 h 60 min + 6 h 10 min",
    "2 h 45 min + 6 h 25 min = 9 h 10 min"])
W("M7 L9 PS 2c", "mixed_difference", kind="solved", unit="mixed", a="3 h 7 min", b="42 min", solution=[
    "3 h 7 min decomposed as 2 h 67 min",
    "67 − 42 = 25",
    "3 h 7 min − 42 min = 2 h 25 min"])
W("M7 L9 PS 2d", "mixed_difference", kind="solved", unit="mixed", a="5 h 7 min", b="2 h 13 min", solution=[
    "5 h 7 min decomposed as 4 h 67 min",
    "67 − 13 = 54",
    "5 h 7 min − 2 h 13 min = 2 h 54 min"])
W("M7 L9 PS 2e", "mixed_sum", kind="solved", unit="mixed", xs=["5 min 40 s", "27 s"], solution=[
    "27 s decomposed as 20 s and 7 s",
    "5 min 60 s + 7 s",
    "5 min 40 s + 27 s = 6 min 7 s"])
W("M7 L9 PS 2f", "mixed_difference", kind="solved", unit="mixed", a="22 min 48 s", b="5 min 58 s", solution=[
    "22 min 48 s decomposed as 21 min 108 s",
    "108 − 58 = 50",
    "21 − 5 = 16",
    "22 min 48 s − 5 min 58 s = 16 min 50 s"])
W("M7 L9 PS 3", "amount_more_by", kind="solved", a="1 min 52 s", d="31 s", solution=[
    "tape diagram: a bar of 1 min 52 s; a second bar as long and 31 s more, the whole t",
    "31 s decomposed as 8 s and 23 s",
    "1 min 52 s + 31 s = 1 min 60 s + 23 s",
    "t = 2 min 23 s"])
W("M7 L9 PS 4a", "sum_vs", kind="solved", xs=["1 h 22 min", "2 h 12 min", "1 h 57 min"], limit="5 h", solution=[
    "tape diagram: bars of 1 h and 22 min; 1 h, 1 h and 12 min; 1 h and 57 min; together t",
    "22 min + 12 min = 34 min",
    "57 min is 3 min less than the next hour: 34 min − 3 min = 31 min",
    "t = 5 h 31 min",
    "the diagram has 4 units of 1 h and a unit of 57 min, 3 min short of the next hour; t is more than 5 h, so not enough"])
W("M7 L9 PS 4b", "take_away_many", kind="solved", x="5 h", ys=["2 h 12 min", "30 min", "1 h 57 min"], solution=[
    "tape diagram: the whole 5 h, parts 2 h 12 min, 30 min, 1 h 57 min and t",
    "12 min decomposed as 9 min and 3 min",
    "2 h 12 min + 1 h 57 min = 4 h 9 min",
    "4 h 9 min + 30 min = 4 h 39 min",
    "5 h decomposed as 4 h 60 min",
    "5 h − 4 h 39 min: t = 21 min"])

# ------------------------------------------------------------------ Lesson 10 (TE pp. 127-139)
L10_P1 = dict(given={"A": "1 h 25 min", "C": "4 h 50 min"}, relations=["B = A + 5 h"], find="A + B + C", unit="any")
L10_P2 = dict(given={"A": "7 gal 3 qt"}, relations=["B = 2 × A"], find="A + B", unit="any")
L10_P3 = dict(given={"A": "7 lb 12 oz", "B": "10 lb 4 oz"}, relations=["C = B + 2 lb 9 oz"], find="A + B + C", unit="any")
L10_P4 = dict(given={"A": "6 ft 4 in"}, relations=["B = A − 3 ft 8 in", "C = B + 9 in"], find="A − C", unit="in")
W("M7 L10 CD P1 A", "relations_find", **L10_P1, solution=[
    "tape diagram: A a bar of 1 h 25 min; B as long as A and 5 h more; C a bar of 4 h 50 min; all three together R",
    "R = 1 h 25 min + 6 h 25 min + 4 h 50 min = 11 h 100 min",
    "100 min decomposed as 60 min and 40 min",
    "R = 12 h 40 min"])
W("M7 L10 CD P1 B", "relations_find", **L10_P1, solution=[
    "tape diagram: A a bar of 1 h 25 min; B as long as A and 5 h more; C a bar of 4 h 50 min; all three together R",
    "count on: 1 h 25 min + 1 h 25 min → 2 h 50 min, + 5 h → 7 h 50 min",
    "7 h 50 min + 4 h → 11 h 50 min, + 10 min → 12 h, + 40 min → 12 h 40 min",
    "R = 12 h 40 min"])
W("M7 L10 CD P2 A", "relations_find", **L10_P2, solution=[
    "tape diagram: A one unit of 7 gal 3 qt; B two such units; together G",
    "1 gal = 4 qt",
    "7 gal = 28 qt",
    "28 qt + 3 qt = 31 qt",
    "1 unit = 31 qt; 3 units = 31 × 3 = 93 qt",
    "G = 93 qt"])
W("M7 L10 CD P2 B", "relations_find", **L10_P2, solution=[
    "tape diagram: A one unit of 7 gal 3 qt; B two such units; together G",
    "3 × 7 gal = 21 gal",
    "3 × 3 qt = 9 qt = 2 gal 1 qt (9 qt decomposed as 4 qt, 4 qt and 1 qt)",
    "21 gal + 2 gal 1 qt = 23 gal 1 qt",
    "G = 23 gal 1 qt"])
W("M7 L10 CD P2 C", "relations_find", **L10_P2, solution=[
    "tape diagram: A one unit of 7 gal 3 qt; B two such units; together G",
    "each unit rounded up by 1 qt to 8 gal: 8 gal × 3 = 24 gal",
    "take back 1 qt for each of the 3 units: 24 gal − 3 qt, 24 gal decomposed as 23 gal 4 qt",
    "24 gal − 3 qt = 23 gal 1 qt"])
W("M7 L10 CD P3 A", "relations_find", **L10_P3, solution=[
    "tape diagram: A a bar of 7 lb 12 oz; B a bar of 10 lb 4 oz; C as long as B and 2 lb 9 oz more; together W",
    "C: 10 lb 4 oz + 2 lb 9 oz → 12 lb 13 oz",
    "count on: 7 lb 12 oz + 10 lb 4 oz → 18 lb, + 12 lb 13 oz → 30 lb 13 oz",
    "W = 30 lb 13 oz"])
W("M7 L10 CD P3 B", "relations_find", **L10_P3, solution=[
    "tape diagram: A a bar of 7 lb 12 oz; B a bar of 10 lb 4 oz; C as long as B and 2 lb 9 oz more; together W",
    "C: 10 lb 4 oz + 2 lb 9 oz = 12 lb 13 oz",
    "W = 7 lb 12 oz + 10 lb 4 oz + 12 lb 13 oz = 29 lb 29 oz",
    "29 oz decomposed as 16 oz and 13 oz",
    "W = 30 lb 13 oz"])
W("M7 L10 CD P3 C", "relations_find", **L10_P3, solution=[
    "tape diagram: A a bar of 7 lb 12 oz; B a bar of 10 lb 4 oz; C as long as B and 2 lb 9 oz more; together W",
    "2 × (10 lb 4 oz) = 2 × (10 lb + 4 oz) = (2 × 10 lb) + (2 × 4 oz) = 20 lb + 8 oz",
    "20 lb 8 oz + 2 lb 9 oz = 22 lb 17 oz; 17 oz decomposed as 16 oz and 1 oz: = 23 lb 1 oz",
    "23 lb 1 oz + 7 lb 12 oz = 30 lb 13 oz",
    "W = 30 lb 13 oz"])
W("M7 L10 CD P4 A", "relations_find", **L10_P4, solution=[
    "tape diagram: A a bar of 6 ft 4 in; B shorter than A by 3 ft 8 in; C as long as B and 9 in more; "
    "the part of A beyond C marked H",
    "H = 3 ft 8 in − 9 in; 3 ft 8 in decomposed as 2 ft 12 in and 8 in",
    "2 ft 20 in − 9 in = 2 ft 11 in",
    "H = 2 ft 11 in = 24 in + 11 in = 35 in"])
W("M7 L10 CD P4 B", "relations_find", **L10_P4, solution=[
    "tape diagram: A a bar of 6 ft 4 in; B shorter than A by 3 ft 8 in; C as long as B and 9 in more; "
    "the part of A beyond C marked H",
    "B: 6 ft 4 in − 3 ft 8 in, 6 ft decomposed as 5 ft 12 in: 5 ft 16 in − 3 ft 8 in = 2 ft 8 in",
    "C: 2 ft 8 in + 9 in = 2 ft 17 in; 17 in decomposed as 12 in and 5 in: = 3 ft 5 in",
    "6 ft 4 in − 3 ft 5 in (6 ft decomposed as 5 ft 12 in) = 2 ft 11 in",
    "H = 2 ft 11 in = 24 in + 11 in = 35 in"])
W("M7 L10 PS 3", "relations_find", kind="solved", **L10_P3, solution=[
    "tape diagram: A a bar of 7 lb 12 oz; B a bar of 10 lb 4 oz; C as long as B and 2 lb 9 oz more; together W",
    "W = 7 lb 12 oz + 10 lb 4 oz + 10 lb 4 oz + 2 lb 9 oz = 29 lb 29 oz",
    "29 oz decomposed as 16 oz and 13 oz",
    "W = 30 lb 13 oz"])
W("M7 L10 PS 4", "relations_find", kind="solved", **L10_P4, solution=[
    "tape diagram: A a bar of 6 ft 4 in; B shorter by 3 ft 8 in; C as long as B and 9 in more; the rest of A marked H",
    "H = 3 ft 8 in − 9 in; 3 ft decomposed as 2 ft 12 in",
    "= 2 ft 20 in − 9 in = 2 ft 11 in",
    "= 24 in + 11 in = 35 in"])

# ------------------------------------------------------------------ Lesson 11 (TE pp. 140-152)
L11_P1 = dict(given={"A": "2 h 20 min"}, relations=["B = A + 1 h 15 min", "C = B + 35 min"], find="C", unit="any")
L11_P2 = dict(p="8 lb 4 oz", k=3, s="4 oz")
L11_P3 = dict(k=6, x="1 h 17 min", s="3 min")
L11_P4 = dict(amount="3 × 16 gal", n=350, each="2 c")
W("M7 L11 CD P1 A", "relations_find", **L11_P1, solution=[
    "tape diagram: A a bar of 2 h 20 min; B as long as A and 1 h 15 min more; C as long as B and 35 min more, marked C",
    "B: 2 h 20 min + 1 h 15 min = 3 h 35 min",
    "C = 3 h 35 min + 35 min; 35 min decomposed as 25 min and 10 min",
    "C = 4 h 10 min"])
W("M7 L11 CD P1 B", "relations_find", **L11_P1, solution=[
    "tape diagram: A a bar of 2 h 20 min; B as long as A and 1 h 15 min more; C as long as B and 35 min more, marked C",
    "count on: 2 h 20 min + 1 h → 3 h 20 min, + 15 min → 3 h 35 min, + 25 min → 4 h, + 10 min → 4 h 10 min"])
W("M7 L11 CD P2 A", "pieces_from_part", **L11_P2, solution=[
    "tape diagram: a unit of 8 lb 4 oz; the whole, 3 such units",
    "8 lb × 3 = 24 lb",
    "4 oz × 3 = 12 oz",
    "1 lb = 4 × 4 oz: 1 lb makes 4 pieces",
    "12 oz = 3 × 4 oz: 12 oz makes 3 pieces",
    "(24 × 4) + 3 = 96 + 3 = 99"])
W("M7 L11 CD P2 B", "pieces_from_part", **L11_P2, solution=[
    "tape diagram: a unit of 8 lb 4 oz; the whole, 3 such units",
    "8 lb 4 oz = 132 oz (16 × 8 = 128, 128 + 4 = 132)",
    "tape diagram: 132 oz cut into pieces of 4 oz, how many ?",
    "132 ÷ 4 = 33 (long division)",
    "tape diagram: 3 units of 33, the whole the total",
    "33 + 33 + 33 = 99"])
W("M7 L11 CD P3 A", "groups_pieces", **L11_P3, solution=[
    "tape diagram: 6 units of 77 min, the whole ?",
    "1 h 17 min = 60 min + 17 min = 77 min",
    "77 × 6 = 462: 462 min in all",
    "462 ÷ 3 = 154 (long division)"])
W("M7 L11 CD P3 B", "groups_pieces", **L11_P3, solution=[
    "tape diagram: 6 units of 1 h 17 min, the whole ?",
    "(1 h × 6) + (17 min × 6) = 6 h 102 min; 102 min decomposed as 60 min and 42 min: = 7 h 42 min",
    "3 min → 1 piece; 60 min → 20 pieces; 7 h → 140 pieces; 42 min → 14 pieces",
    "140 + 14 = 154"])
W("M7 L11 CD P4 A", "enough_for", **L11_P4, solution=[
    "tape diagram: 3 units of 16 gal, total 48 gal",
    "16 c = 1 gal",
    "16 c × 48 = 768 c (vertically: 288 + 480 = 768)",
    "needed: 350 × 2 c = 700 c",
    "700 c < 768 c: enough"])
W("M7 L11 CD P4 B", "enough_for", **L11_P4, solution=[
    "16 gal = 64 qt (16 × 4 = 64) = 256 c (64 × 4 = 256)",
    "tape diagram: 3 units of 256 c, total 768 c (256 × 3 = 768)",
    "768 ÷ 2 = 384 (long division): enough for 384 portions of 2 c",
    "384 is more than 350: enough"])
W("M7 L11 PS 3", "groups_pieces", kind="solved", **L11_P3, solution=[
    "tape diagram: 6 units of 1 h 17 min, the whole ?",
    "1 h 17 min = 77 min",
    "77 × 6 = 462: 462 min in all",
    "462 ÷ 3 = 154 (long division)"])
W("M7 L11 PS 4", "enough_for", kind="solved", **L11_P4, solution=[
    "tape diagram: 3 units of 16 gal, total 48 gal",
    "1 gal = 16 c",
    "48 gal = 48 × 16 c = 768 c (vertically: 288 + 480 = 768), the amount there is",
    "350 × 2 c = 700 c, the amount needed",
    "so it is enough"])

# ------------------------------------------------------------------ Lesson 12 (TE pp. 155-166)
W("M7 L12 AP A", "rect_perimeter", kind="solved", l="2 ft", w="1 ft 6 in", solution=[
    "P = 1 ft 6 in + 1 ft 6 in + 2 ft + 2 ft",
    "= 2 ft 12 in + 4 ft",
    "= 7 ft"])
W("M7 L12 AP B", "rect_perimeter", kind="solved", l="2 ft", w="1 ft 6 in", solution=[
    "P = 2 × (1 ft 6 in) + 2 × (2 ft)",
    "= 2 ft 12 in + 4 ft",
    "= 7 ft"])
W("M7 L12 CD P1 1/3 yd", "convert", q="1/3", unit="yd", to="ft", solution=[
    "1 yd = 3 ft: tape diagram of 1 yd cut into 3 units of 1 ft",
    "3 units make 1 (1/3 + 1/3 + 1/3 = 1), so 1 unit is 1/3 yd",
    "1/3 yd = 1 ft"])
W("M7 L12 CD P1 1 2/3 yd from 2 yd", "convert", q="1 2/3", unit="yd", to="ft", solution=[
    "tape diagram: 2 yd = 6 ft",
    "1 2/3 yd is 1 third of a yard less, so 1 ft less",
    "1 2/3 yd = 5 ft"])
W("M7 L12 CD P1 1 2/3 yd as 1 and 2/3", "convert", q="1 2/3", unit="yd", to="ft", solution=[
    "1 yd = 3 ft and 2/3 yd = 2 ft",
    "3 ft + 2 ft = 5 ft"])
W("M7 L12 CD P2 1/4 gal", "convert", q="1/4", unit="gal", to="qt", solution=[
    "4 qt make 1 gal: the gallon as 4 units",
    "1 out of 4 units is 1/4",
    "1/4 gal = 1 qt"])
W("M7 L12 CD P3 1/12 ft", "convert", q="1/12", unit="ft", to="in", solution=[
    "1 ft = 12 in: tape diagram of 1 ft as 12 units of 1 in",
    "1 unit is 1/12 ft",
    "1/12 ft = 1 in"])
W("M7 L12 CD P3 1/2 ft tape", "convert", q="1/2", unit="ft", to="in", solution=[
    "tape diagram of 1 ft as 12 units of 1 in, half of it shaded",
    "1/2 ft = 6 in"])
W("M7 L12 CD P3 1/2 ft fractions", "convert", q="1/2", unit="ft", to="in", solution=[
    "2 × 6 = 12, so multiply the numerator by 6 too: (1 × 6)/(2 × 6) = 6/12",
    "1/2 ft = 6/12 ft = 6 in"])
W("M7 L12 CD P3 1/4 ft tape", "convert", q="1/4", unit="ft", to="in", solution=[
    "1/2 ft = 6 in on the tape diagram",
    "cut the half in half: 1/4 ft = 3 in"])
W("M7 L12 CD P3 1/4 ft fractions", "convert", q="1/4", unit="ft", to="in", solution=[
    "1/4 = ?/12: 4 × 3 = 12, so the numerator is 1 × 3 = 3",
    "1/4 ft = 3/12 ft = 3 in"])
W("M7 L12 CD P3 4 1/2 ft", "convert", q="4 1/2", unit="ft", to="in", solution=[
    "4 × 12 = 48: 4 ft = 48 in",
    "1/2 ft = 6 in",
    "48 + 6 = 54: 4 1/2 ft = 54 in"])
W("M7 L12 CD P3 4 1/2 ft tape", "convert", q="4 1/2", unit="ft", to="in", solution=[
    "tape diagram: 5 equal units of 1 ft, the last one cut in half",
    "4 1/2 ft = 54 in"])
for i, n in (("a", 1), ("b", 2), ("c", 3)):
    W(f"M7 L12 PS 1{i}", "convert", kind="solved", q=f"{n}/3", unit="yd", to="ft", solution=[
        "tape diagram: 1 yd cut into 3 equal units, 1 unit = 1 ft",
        f"{n}/3 yd = {n} ft"])
W("M7 L12 PS 2", "convert", kind="solved", q="2 2/3", unit="yd", to="ft", solution=[
    "tape diagram: 1 yd, 1 yd and 2/3 yd shaded, each yard cut into 3 units",
    "the 8 shaded units: 2 2/3 yd = 8 ft"])
W("M7 L12 PS 3", "convert", kind="solved", q="3/4", unit="gal", to="qt", solution=[
    "tape diagram: 1 gal cut into 4 units, 3 of them shaded, each 1 qt",
    "3/4 gal = 3 qt"])
W("M7 L12 PS 4", "convert", kind="solved", q="3 3/4", unit="gal", to="qt", solution=[
    "tape diagram: 1 gal, 1 gal, 1 gal and 3/4 gal shaded, each gallon cut into 4 units of 1 qt",
    "the 15 shaded units: 3 3/4 gal = 15 qt"])
for i, f, t, n in (("b", "1/2", "6/12", 6), ("c", "1/4", "3/12", 3), ("d", "3/4", "9/12", 9),
                   ("e", "1/3", "4/12", 4), ("f", "2/3", "8/12", 8)):
    W(f"M7 L12 PS 5{i}", "convert", kind="solved", q=f, unit="ft", to="in", solution=[
        f"{f} ft = {t} ft",
        f"{t} ft = {n} in"])
for i, q, u, to, a, b in (("a", "1 1/3", "yd", "ft", "3 ft", "1 ft"), ("b", "4 2/3", "yd", "ft", "12 ft", "2 ft"),
                          ("c", "2 1/2", "gal", "qt", "8 qt", "2 qt"), ("d", "7 3/4", "gal", "qt", "28 qt", "3 qt"),
                          ("e", "1 1/2", "ft", "in", "12 in", "6 in"), ("f", "6 1/2", "ft", "in", "72 in", "6 in"),
                          ("g", "1 1/4", "ft", "in", "12 in", "3 in"), ("h", "6 1/4", "ft", "in", "72 in", "3 in")):
    s = int(a.split()[0]) + int(b.split()[0])
    W(f"M7 L12 PS 6{i}", "convert", kind="solved", q=q, unit=u, to=to, solution=[
        f"number bond: {q} {u} as {a} and {b}",
        f"{q} {u} = {s} {to}"])

# ------------------------------------------------------------------ Lesson 13 (TE pp. 167-176)
L13_AP = dict(given={"A": "3 3/4 gal"}, relations=["B = 3 × A"], find="B", unit="qt")
W("M7 L13 AP A", "relations_find", kind="solved", **L13_AP, solution=[
    "tape diagram: A one unit of 3 3/4 gal; B three such units, the whole ?",
    "3 3/4 gal × 3 = 9 9/4 gal = 11 1/4 gal",
    "1 gal = 4 qt; 11 gal = 44 qt; 1/4 gal = 1 qt",
    "44 qt + 1 qt = 45 qt"])
W("M7 L13 AP B", "relations_find", kind="solved", **L13_AP, solution=[
    "tape diagram: A one unit of 3 3/4 gal; B three such units, the whole ?",
    "1 gal = 4 qt; 3 gal = 12 qt; 1/4 gal = 1 qt; 3/4 gal = 3 qt",
    "3 3/4 gal = 3 gal + 3/4 gal = 12 qt + 3 qt = 15 qt",
    "15 qt × 3 = 45 qt"])
W("M7 L13 CD P1 1/16 lb", "convert", q="1/16", unit="lb", to="oz", solution=[
    "1 lb = 16 oz: tape diagram of 1 lb as 16 units of 1 oz",
    "1/16 lb = 1 oz"])
W("M7 L13 CD P1 1/2 lb equal fractions", "convert", q="1/2", unit="lb", to="oz", solution=[
    "1/2 = 8/16",
    "1/2 lb = 8 oz"])
W("M7 L13 CD P1 1/2 lb tape", "convert", q="1/2", unit="lb", to="oz", solution=[
    "tape diagram of 1 lb as 16 units of 1 oz: half of it shaded is 8 units",
    "1/2 lb = 8 oz"])
W("M7 L13 CD P1 1/2 lb multiply", "convert", q="1/2", unit="lb", to="oz", solution=[
    "(1 × 8)/(2 × 8) = 8/16",
    "1/2 lb = 8 oz"])
W("M7 L13 CD P2 1/2 h clock", "convert", q="1/2", unit="h", to="min", solution=[
    "the minute hand halfway around the clock: 30 minutes",
    "1/2 h = 30 min"])
W("M7 L13 CD P2 1/2 h multiply", "convert", q="1/2", unit="h", to="min", solution=[
    "1/2 = (1 × 30)/(2 × 30) = 30/60",
    "1/2 h = 30 min"])
W("M7 L13 CD P2 1/4 h halve", "convert", q="1/4", unit="h", to="min", solution=[
    "1/2 h = 30 min",
    "half of 30 min is 15 min: 1/4 h = 15 min"])
W("M7 L13 CD P2 1/4 h clock", "convert", q="1/4", unit="h", to="min", solution=[
    "the minute hand a quarter of the way around the clock: 15 minutes",
    "1/4 h = 15 min"])
W("M7 L13 CD P2 1/4 h multiply", "convert", q="1/4", unit="h", to="min", solution=[
    "1/4 = (1 × 15)/(4 × 15) = 15/60",
    "1/4 h = 15 min"])
for i, f, t, n in (("b", "1/2", "8/16", 8), ("c", "1/4", "4/16", 4), ("d", "3/4", "12/16", 12),
                   ("e", "1/8", "2/16", 2), ("f", "3/8", "6/16", 6)):
    W(f"M7 L13 PS 1{i}", "convert", kind="solved", q=f, unit="lb", to="oz", solution=[
        f"{f} lb = {t} lb",
        f"{t} lb = {n} oz"])
W("M7 L13 PS 2", "convert", kind="solved", q="2 1/2", unit="lb", to="oz", solution=[
    "tape diagram: 1 lb, 1 lb and 1/2 lb, labelled 16 oz, 16 oz and 8 oz",
    "16 oz + 16 oz + 8 oz = 40 oz"])
for i, f, t, n in (("b", "1/2", "30/60", 30), ("c", "1/4", "15/60", 15)):
    W(f"M7 L13 PS 3{i}", "convert", kind="solved", q=f, unit="h", to="min", solution=[
        f"{f} h = {t} h",
        f"{t} h = {n} min"])
W("M7 L13 PS 4", "convert", kind="solved", q="1 1/2", unit="h", to="min", solution=[
    "tape diagram: 1 h as 30 min and 30 min, and 1/2 h as 30 min, the whole 90 min",
    "1 h = 60 min",
    "1/2 h = 30 min",
    "1 1/2 h = 60 min + 30 min = 90 min"])
L13_PS5 = (("a", "1 1/8", "lb", "oz", 16, 2, ["1/8 = 2/16"]),
           ("b", "3 3/8", "lb", "oz", 48, 6, ["3/8 = 6/16", "16 × 3 = 48"]),
           ("c", "5 3/4", "lb", "oz", 80, 12, ["3/4 = 12/16", "16 × 5 = 80"]),
           ("d", "5 1/2", "lb", "oz", 80, 8, ["16 × 5 = 80"]),
           ("e", "1 1/4", "h", "min", 60, 15, ["tape diagram: 60 min as 4 units of 15 min"]),
           ("f", "3 1/2", "h", "min", 180, 30, []),
           ("g", "2 1/4", "h", "min", 120, 15, []),
           ("h", "5 1/2", "h", "min", 300, 30, []),
           ("i", "3 1/3", "yd", "ft", 9, 1, []),
           ("j", "7 2/3", "yd", "ft", 21, 2, []),
           ("k", "4 1/2", "gal", "qt", 16, 2, []),
           ("l", "6 3/4", "gal", "qt", 24, 3, []),
           ("m", "5 3/4", "ft", "in", 60, 9, []),
           ("n", "8 1/3", "ft", "in", 96, 4, ["12 × 8 = 96", "tape diagram: 12 as 3 units of 4"]))
for i, q, u, to, a, b, side in L13_PS5:
    W(f"M7 L13 PS 5{i}", "convert", kind="solved", q=q, unit=u, to=to, solution=[
        f"number bond: {q} {u} as {a} {to} and {b} {to}", *side,
        f"{q} {u} = {a + b} {to}"])

# ------------------------------------------------------------------ Lesson 14 (TE pp. 177-188)
L14_P1 = dict(given={"A": "1/2 h"}, relations=["B = 6 × A"], find="A + B", unit="min")
L14_P2 = dict(given={"A": "7 1/6 ft"}, relations=["A = B + 17 in"], find="B", unit="in")
L14_P3 = dict(given={"A": "4 gal 2 qt"}, relations=["B = A + 1 3/4 gal"], find="A + B", unit="any")
L14_P4 = dict(given={"A": "3 1/3 ft"}, relations=["B = 3 × A"], find="B − A", unit="in")
W("M7 L14 CD P1 A", "relations_find", **L14_P1, solution=[
    "tape diagram: A one unit of 1/2 h; B six such units; A and B together ?",
    "1/2 = 30/60",
    "30 min × 7 = 210 min"])
W("M7 L14 CD P1 B", "relations_find", **L14_P1, solution=[
    "tape diagram: A one unit of 1/2 h; B six such units; A and B together ?",
    "1/2 × 7 = 7/2 = 3 1/2 (7/2 as 6/2 and 1/2)",
    "3 1/2 h",
    "(3 × 60) + 30 = 210: 210 min"])
W("M7 L14 CD P1 C", "relations_find", **L14_P1, solution=[
    "tape diagram: A one unit of 1/2 h; B six such units; A and B together ?",
    "1 unit = 1/2 h",
    "7 units = 7 × 1/2 h = 7/2 h = 3 1/2 h",
    "1/2 h = 30 min",
    "3 h = 180 min",
    "3 1/2 h = 180 min + 30 min = 210 min"])
W("M7 L14 CD P2 A", "relations_find", **L14_P2, solution=[
    "tape diagram: A 7 1/6 ft; B shorter by 17 in; B = 7 1/6 ft − 17 in",
    "7 1/6 ft = 7 2/12 ft = 7 ft 2 in",
    "7 ft 2 in = (7 × 12 in) + 2 in = 86 in",
    "86 in − 17 in = 69 in"])
W("M7 L14 CD P2 B", "relations_find", **L14_P2, solution=[
    "tape diagram: A 7 1/6 ft; B shorter by 17 in; B = 7 1/6 ft − 17 in",
    "7 1/6 ft = 7 ft 2 in",
    "7 ft 2 in as 6 ft 14 in: take away 14 in → 6 ft; take away 3 in → 5 ft 9 in",
    "5 ft 9 in = (5 × 12 in) + 9 in = 69 in"])
W("M7 L14 CD P2 C", "relations_find", **L14_P2, solution=[
    "tape diagram: A 7 1/6 ft; B shorter by 17 in; B = 7 1/6 ft − 17 in",
    "17 in = 1 ft 5 in (17 in as 12 in and 5 in)",
    "7 ft 2 in − 1 ft 5 in = 5 ft 9 in (7 ft as 6 ft and 1 ft)",
    "(5 × 12 in) + 9 in = 69 in"])
W("M7 L14 CD P2 D", "relations_find", **L14_P2, solution=[
    "tape diagram: A 7 1/6 ft; B shorter by 17 in; B = 7 1/6 ft − 17 in",
    "7 2/12 − 1 5/12 = 5 2/12 + 7/12 = 5 9/12 (7 as 6 and 1)",
    "(5 × 12) + 9 = 69",
    "B = 69 in"])
W("M7 L14 CD P3 A", "relations_find", **L14_P3, solution=[
    "tape diagram: A 4 gal 2 qt; B as long as A and 1 3/4 gal more; together ?",
    "4 gal 2 qt = 16 qt + 2 qt = 18 qt",
    "1 3/4 gal = 4 qt + 3 qt = 7 qt",
    "together = 18 qt + (18 qt + 7 qt)",
    "together = 43 qt"])
W("M7 L14 CD P3 B", "relations_find", **L14_P3, solution=[
    "tape diagram: A 4 gal 2 qt; B as long as A and 1 3/4 gal more; together ?",
    "together = 4 gal 2 qt + 4 gal 2 qt + 1 gal 3 qt",
    "2 qt + 2 qt as 1 gal: 10 gal 3 qt"])
W("M7 L14 CD P4 A", "relations_find", **L14_P4, solution=[
    "tape diagram: A one unit of 3 1/3 ft; B three such units; the 2 units beyond A marked ?",
    "1 ft = 12 in; 3 ft = 36 in; 1/3 ft = 4 in; 3 1/3 ft = 40 in",
    "1 unit = 40 in; 3 units = 120 in",
    "120 in − 40 in = 80 in"])
W("M7 L14 CD P4 B", "relations_find", **L14_P4, solution=[
    "tape diagram: A one unit of 3 1/3 ft; B three such units; the 2 units beyond A marked ?",
    "1 unit = 3 1/3 ft",
    "2 units = 2 × 3 1/3 ft = (2 × 3 ft) + (2 × 1/3 ft) = 6 2/3 ft",
    "6 ft = 6 × 12 in = 72 in",
    "2/3 ft = (2 × 4)/(3 × 4) ft = 8/12 ft = 8 in",
    "72 in + 8 in = 80 in"])
W("M7 L14 CD P4 C", "relations_find", **L14_P4, solution=[
    "tape diagram: A one unit of 3 1/3 ft; B three such units; the 2 units beyond A marked ?",
    "1 unit = 3 1/3 ft = 3 4/12 ft = 3 ft 4 in",
    "2 units = 2 × 3 ft 4 in = (2 × 3 ft) + (2 × 4 in) = 6 ft 8 in",
    "(6 × 12 in) + 8 in = 80 in"])
W("M7 L14 PS 1", "relations_find", kind="solved", **L14_P1, solution=[
    "tape diagram: A one unit of 1/2 h; B six such units; together ?",
    "7 × 30 min = 210 min"])
W("M7 L14 PS 2", "relations_find", kind="solved", **L14_P2, solution=[
    "tape diagram: B ?, A 17 in longer, A 7 1/6 ft",
    "7 1/6 ft − 17 in (7 1/6 ft as 84 in + 2 in)",
    "86 in − 17 in = 69 in"])
W("M7 L14 PS 3", "relations_find", kind="solved", **L14_P3, solution=[
    "tape diagram: A 4 gal 2 qt; B as long as A and 1 3/4 gal more; together ?",
    "8 gal 4 qt + 1 gal 3 qt = 9 gal 7 qt",
    "7 qt as 4 qt and 3 qt: = 10 gal 3 qt"])
W("M7 L14 PS 4", "relations_find", kind="solved", **L14_P4, solution=[
    "tape diagram: A one unit of 3 1/3 ft; B three such units; the 2 units beyond A marked ?",
    "3 1/3 ft + 3 1/3 ft = 3 ft 4 in + 3 ft 4 in = 6 ft 8 in",
    "6 × 12 in = 72 in",
    "72 + 8 = 80: 80 in"])
W("M7 L14 PS 5", "how_many_fit", kind="solved", A="22 3/4 lb", s="5 oz", solution=[
    "22 3/4 lb as 352 oz + 12 oz = 364 oz (22 × 16 = 352, vertically: 132 + 220)",
    "tape diagram: 364 oz in units of 5 oz, how many units ?, a remainder",
    "364 ÷ 5 = 72 R 4 (long division)",
    "72 pieces"])
W("M7 L14 PS 6a", "groups_rescale", kind="solved", t="15 oz", n=20, m=120, solution=[
    "tape diagram: 20 groups take 15 oz; 120 groups as 6 units of 15 oz",
    "6 × 15 oz = 90 oz"])
W("M7 L14 PS 6b", "packages_for_amount", kind="solved", note="the amount needed was found in part a",
  size="2 1/2 lb", amount="90 oz", solution=[
    "2 1/2 lb as 32 oz + 8 oz = 40 oz",
    "40 oz × 2 = 80 oz",
    "2 packages hold only 80 oz, less than 90 oz, so 3 are needed"])

# ------------------------------------------------------------------ End-of-Module Assessment (TE pp. 189-197)
W("M7 EMA 1a", "convert", kind="solved", q=1, unit="gal", to="qt", solution=[
    "tape diagram: 1 gal cut into 4 units, 1 unit = 1 qt",
    "1 gal = 4 qt"])
W("M7 EMA 1b", "convert_compound", kind="solved", q="3 qt 1 pt", to="pt", solution=[
    "tape diagram: 4 qt, each quart cut into 2 units of 1 pt; 3 qt 1 pt shaded",
    "7 shaded units: 3 qt 1 pt = 7 pt"])
W("M7 EMA 2a", "conversion_table", kind="solved", big="lb", small="oz", counts=[1, 2, 6, 10, 13], solution=[
    "table: 1 → 16, 2 → 32, 6 → 96, 10 → 160, 13 → 208",
    "rule: multiply the number of pounds by 16"])
W("M7 EMA 2b", "conversion_table", kind="solved", big="h", small="min", counts=[1, 3, 7, 10, 14], solution=[
    "table: 1 → 60, 3 → 180, 7 → 420, 10 → 600, 14 → 840",
    "rule: multiply the number of hours by 60"])
W("M7 EMA 3a", "measure_relation_true", kind="solved", a="68 oz", rel="<", b="4 lb", solution=[
    "1 lb = 16 oz",
    "4 lb = 64 oz",
    "68 oz > 64 oz: false"])
W("M7 EMA 3b", "measure_relation_true", kind="solved", a="920 min", rel=">", b="17 h", solution=[
    "1 h = 60 min",
    "17 h = 1,020 min",
    "920 min < 1,020 min: false"])
W("M7 EMA 3c", "measure_relation_true", kind="solved", a="38 in", rel="=", b="3 ft 2 in", solution=[
    "1 ft = 12 in",
    "3 ft = 36 in",
    "36 in + 2 in = 38 in",
    "38 in = 38 in: true"])
W("M7 EMA 5a", "mixed_sum", kind="solved", unit="mixed", xs=["4 gal 2 qt", "5 gal 3 qt"], solution=[
    "2 qt decomposed as 1 qt and 1 qt",
    "4 gal 2 qt + 5 gal 3 qt = 10 gal 1 qt"])
W("M7 EMA 5b", "mixed_difference", kind="solved", unit="mixed", a="6 ft 2 in", b="9 in", solution=[
    "6 ft 2 in decomposed as 5 ft and 14 in",
    "6 ft 2 in − 9 in = 5 ft 5 in"])
W("M7 EMA 5c", "mixed_sum", kind="solved", unit="mixed", xs=["3 min 34 s", "7 min 46 s"], solution=[
    "34 s decomposed as 20 s and 14 s",
    "3 min 34 s + 7 min 46 s = 11 min 20 s"])
W("M7 EMA 5d", "mixed_difference", kind="solved", unit="mixed", a="24 lb 9 oz", b="3 lb 11 oz", solution=[
    "24 lb 9 oz decomposed as 23 lb and 25 oz",
    "24 lb 9 oz − 3 lb 11 oz = 20 lb 14 oz"])
W("M7 EMA 6ab", "conversion_table", kind="solved", big="yd", small="in", counts=[1, 2, 3, 4, 5, 10], solution=[
    "table: 1 → 36, 2 → 72, 3 → 108, 4 → 144, 5 → 180, 10 → 360",
    "rule: multiply the number of yards by 36"])
W("M7 EMA 6c", "convert", kind="solved", q=15, unit="yd", to="in", solution=[
    "5 yd = 180 in",
    "10 yd = 360 in",
    "180 in + 360 in = 540 in"])
W("M7 EMA 6d", "conversion_scale_claim", kind="solved", a="5 yd", k=3, to="in", solution=[
    "yes: 15 yd is 5 yd × 3, so the inches in 5 yd can be multiplied by 3",
    "5 × 36 in = 180 in",
    "180 in × 3 = 540 in"])
W("M7 EMA 6e", "relations_find", kind="solved", given={"A": "6 yd"}, relations=["A = 3 × B", "C = B − 2 ft 7 in"],
  find="A − C", unit="ft in", solution=[
    "tape diagram: A 6 yd as 3 units; B one unit; C shorter than B by 2 ft 7 in; A − C marked ?",
    "B: 2 yd = 6 ft",
    "6 ft − 2 ft 7 in = 3 ft 5 in (6 ft as 5 ft 12 in): C",
    "A: 6 yd = 18 ft",
    "18 ft − 3 ft 5 in = 14 ft 7 in (18 ft as 17 ft 12 in)"])

# ------------------------------------------------------------------ Lesson 15 (TE pp. 199-213)
W("M7 L15 AP", "rect_area_lw", kind="solved", l="11 ft", w="12 ft", solution=[
    "diagram: a rectangle labelled 11 ft and 12 ft",
    "A = l × w",
    "A = 11 × 12 (vertically: 22 + 110 = 132)",
    "A = 132: 132 ft²"])
L15_P1 = dict(rects=[["11 ft", "12 ft"], ["4 ft", "5 ft"]])
L15_P1_A = [
    "diagram: the 11 ft by 12 ft rectangle with the 4 ft by 5 ft rectangle against one side",
    "A = (11 × 12) + (4 × 5)",
    "= 132 + 20",
    "= 152: 152 ft²"]
W("M7 L15 CD P1 A", "rect_areas_sum", **L15_P1, solution=L15_P1_A)
W("M7 L15 CD P1 B", "rect_areas_sum", **L15_P1, solution=[
    "diagram: the 4 ft by 5 ft rectangle below the 11 ft by 12 ft one, making a 16 ft by 11 ft rectangle less a 4 ft by 6 ft gap",
    "A = (16 × 11) − (4 × 6)",
    "= 176 − 24",
    "= 152: 152 ft²"])
L15_P2 = dict(l="11 ft", w="12 ft", cuts=[["6 ft", "3 ft"]])
L15_P2_A = [
    "diagram: the 11 ft by 12 ft rectangle with a 3 ft by 6 ft corner marked off",
    "3 ft × 6 ft = 18 ft²",
    "132 ft² − 18 ft² = 114 ft² (vertically, renaming a ten)"]
W("M7 L15 CD P2 A", "rect_area_less_rects", **L15_P2, solution=L15_P2_A)
W("M7 L15 CD P2 B", "rect_area_less_rects", **L15_P2, solution=[
    "diagram: the 3 ft by 6 ft corner at the bottom, the rest split into a 9 ft by 11 ft rectangle and a 3 ft by 5 ft one",
    "A = (9 × 11) + (3 × 5)",
    "= 99 + 15",
    "= 114: 114 ft²"])
L15_P3 = dict(sides=["20 ft", "5 ft", "12 ft", "?", "12 ft", "5 ft", "20 ft", "15 ft"], unit="ft²",
              turns=["right", "right", "left", "left", "right", "right", "right", "right"],
              note="sides in order around the figure: a 20 ft by 15 ft rectangle with a 12 ft by 5 ft notch cut into the "
                   "middle of its right side; the notch's inner side is not labelled")
W("M7 L15 CD P3 A", "rectilinear_area", **L15_P3, solution=[
    "the whole 20 ft by 15 ft rectangle, less the 12 ft by 5 ft gap",
    "A = (15 × 20) − (5 × 12)",
    "= 300 − 60",
    "= 240: 240 ft²"])
W("M7 L15 CD P3 B", "rectilinear_area", **L15_P3, solution=[
    "cut across: a 5 ft by 20 ft rectangle at top and at bottom, and an 8 ft wide piece between them, 5 ft tall",
    "A = (5 × 20) + (5 × 20) + (5 × 8)",
    "= 100 + 100 + 40",
    "= 240: 240 ft²"])
W("M7 L15 CD P3 C", "rectilinear_area", **L15_P3, solution=[
    "cut down: an 8 ft by 15 ft rectangle, and two 12 ft by 5 ft arms",
    "A = (8 × 15) + (12 × 5) + (12 × 5)",
    "= 120 + 60 + 60",
    "= 240: 240 ft²"])
L15_P4 = dict(figure="a rectangle with a rectangular notch cut into the middle of one long side")
W("M7 L15 CD P4 A", "notched_rect_design_area", **L15_P4, solution=[
    "lengths: bottom 15 m, height 4 m, top pieces 5 m and 5 m, notch 2 m deep (and 5 m wide)",
    "A = (15 × 4) − (2 × 5)",
    "= 60 − 10",
    "= 50: 50 m²"])
W("M7 L15 CD P4 B", "notched_rect_design_area", **L15_P4, solution=[
    "lengths: bottom 18 m, height 5 m, top pieces 6 m and 6 m, notch 2 1/2 m deep (and 6 m wide)",
    "A = (5 × 18) − (6 × 2 1/2)",
    "= 90 − (12 + 6/2)",
    "= 90 − 15",
    "= 75: 75 m²"])
W("M7 L15 CD P4 C", "notched_rect_design_area", **L15_P4, solution=[
    "lengths: bottom 30 ft, height 8 ft, top pieces 10 ft and 10 ft, notch 4 ft deep and 10 ft wide",
    "cut down into an 8 ft by 10 ft rectangle, a 4 ft by 10 ft one under the notch, and another 8 ft by 10 ft one",
    "A = (8 × 10) + (4 × 10) + (8 × 10)",
    "= 80 + 40 + 80",
    "= 200: 200 ft²"])
W("M7 L15 CD P4 D", "notched_rect_design_area", **L15_P4, solution=[
    "lengths: bottom 24 cm, height 7 cm, top pieces 8 cm and 8 cm, notch 3 1/2 cm deep",
    "cut across at the notch's floor: two 8 cm by 3 1/2 cm rectangles above, a 24 cm by 3 1/2 cm one below",
    "A = (8 × 3 1/2) + (8 × 3 1/2) + (24 × 3 1/2)",
    "= (24 + 8/2) + (24 + 8/2) + (72 + 24/2)",
    "= 28 + 28 + 84",
    "= 140: 140 cm²"])
W("M7 L15 CD P5 A", "border_area", l="12 ft", w="12 ft", width="3 1/2 ft", cuts=[], solution=[
    "diagram: the 12 ft square inside a larger square, 3 1/2 ft between them all around",
    "side of the larger square: 3 1/2 + 12 + 3 1/2 = 19: 19 ft",
    "A = (19 × 19) − (12 × 12)",
    "= 361 − 144",
    "= 217: 217 ft²"])
W("M7 L15 CD P5 B", "border_area", l="12 ft", w="12 ft", width="3 1/2 ft", cuts=[], solution=[
    "diagram: the border cut into two 3 1/2 ft by 12 ft pieces and two 3 1/2 ft by 19 ft pieces",
    "A = 2 × (3 1/2 × 12) + 2 × (3 1/2 × 19)",
    "= 2 × (36 + 12/2) + 2 × (57 + 19/2)",
    "= (2 × 42) + (2 × 66 1/2)",
    "= 84 + 133",
    "= 217: 217 ft²"])
W("M7 L15 CD P6", "packages_for_amount", size="9 ft²", amount="217 ft²", note="217 ft² is the area found in Problem 5",
  solution=[
    "tape diagram: 217 in units of 9, how many units ?, a remainder",
    "217 ÷ 9 = 24 R 1 (long division)",
    "24 packages cover only 216 ft², so 25 are needed"])
W("M7 L15 PS 1", "rect_areas_sum", kind="solved", **L15_P1, solution=L15_P1_A)
W("M7 L15 PS 2", "rect_area_less_rects", kind="solved", **L15_P2, solution=L15_P2_A)

# ------------------------------------------------------------------ Lesson 16 (TE pp. 214-224)
L16_P1 = dict(l="26 cm", w="15 cm", cuts=[["9 cm", "6 cm"], ["7 cm", "2 cm"], ["4 cm", "2 cm"]])
W("M7 L16 CD P1 A", "rect_area_less_rects", **L16_P1, solution=[
    "plan: the 26 cm by 15 cm rectangle with the 9 cm by 6 cm, 7 cm by 2 cm and 4 cm by 2 cm rectangles drawn apart inside it",
    "T = 15 × 26 = 390 (vertically: 130 + 260): 390 cm²",
    "9 × 6 = 54: 54 cm²",
    "2 × 4 = 8: 8 cm²",
    "2 × 7 = 14: 14 cm²",
    "A = 390 − (54 + 8 + 14)",
    "= 390 − 76",
    "= 314: 314 cm²"])
W("M7 L16 CD P1 B", "rect_area_less_rects", **L16_P1, solution=[
    "plan: the three smaller rectangles drawn side by side in an 11 cm by 8 cm block, leaving a 2 cm by 6 cm gap in it",
    "F = (11 × 8) − (2 × 6)",
    "= 88 − 12",
    "= 76: the smaller rectangles cover 76 cm²",
    "A = (15 × 26) − 76",
    "= 390 − 76",
    "= 314: 314 cm²"])
L16_P2 = dict(l="15 cm", w="10 cm", width="5 cm", cuts=[["3 cm", "5 cm"]])
W("M7 L16 CD P2 A", "border_area", **L16_P2, solution=[
    "plan: the 15 cm by 10 cm rectangle, 5 cm all around it, making a 25 cm by 20 cm rectangle, the 3 cm by 5 cm one in a corner",
    "F = (3 × 5) + (10 × 15)",
    "= 15 + 150",
    "= 165: the inner and small rectangles cover 165 cm²",
    "A = (25 × 20) − 165",
    "= 500 − 165",
    "= 335: 335 cm²"])
W("M7 L16 CD P2 B", "border_area", **L16_P2, solution=[
    "plan: the border cut into two 20 cm by 5 cm pieces and two 5 cm by 15 cm pieces",
    "C = 2 × (20 × 5) + 2 × (5 × 15)",
    "= (2 × 100) + (2 × 75)",
    "= 200 + 150",
    "= 350",
    "A = 350 − (3 × 5)",
    "= 350 − 15",
    "= 335: 335 cm²"])
