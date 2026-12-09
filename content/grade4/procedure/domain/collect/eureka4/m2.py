"""Eureka Math grade 4, Module 2: Unit Conversions and Problem Solving with Metric Measurement (Teacher Edition,
2015). See __init__.py for how each problem is written."""
from forms import form
from eureka4 import make

W = make(2)

form("convert_to_mixed", "an amount in a unit and a larger unit of the same kind",
     "the amount as a whole count of the larger unit and the rest in the smaller (such as 2 km 500 m)")
form("mixed_sum", "amounts of the same kind, each in one unit or two (such as 1 km 734 m), and how the answer is asked: "
     "`unit` 'any' (no unit named) or 'mixed' (a count of the larger unit and the rest in the smaller)", "their total")
form("mixed_difference", "amounts a ≥ b of the same kind, each in one unit or two (such as 1 m 15 cm), and `unit` "
     "'any' or 'mixed' as in mixed_sum", "a − b")
form("amount_more_by", "an amount a and an amount d of the same kind, each in one unit or two, and maybe the unit asked",
     "the amount d more than a")
form("missing_part_via_rate", "a whole in one unit (such as 3 L), how much of a second unit one of the first is "
     "(such as 1 L is 1 kg), and one part in the second unit", "the other part")
form("gain_losses_missing", "a start amount, an amount gained, a first amount lost, and the end amount",
     "the second amount lost")
form("total_with_less_and_more", "an amount b, an amount d1 and an amount d2: a second amount is d1 less than b, "
     "a third is d2 more than b", "the three amounts together")
form("less_by_chain", "an amount a and amounts d1, d2, ...: the second amount is d1 less than a, the third d2 less "
     "than the second, and so on", "the last amount")
form("convert_check", "an amount in a unit, a smaller unit of the same kind, and a claimed amount in the smaller unit",
     "whether the claim is right, and if not the right amount")
form("start_from_losses", "an end amount, the amounts lost on the way to it, and the unit asked", "the start amount")
form("more_than_least", "an amount a and other amounts of the same kind, each in one unit or two",
     "how much more a is than the least of the others")

# ------------------------------------------------------------------ Lesson 1 (TE pp. 10-23)
W("M2 L1 AP A", "take_away_many", kind="solved", x="10,000 m", ys=["3,206 m", "2,094 m"], solution=[
    "tape diagram: a whole of 10,000 m, parts 3,206 m, 2,094 m and ?",
    "3,206 + 2,094 = 5,300 (added in columns, with regrouping)",
    "10,000 − 5,300 = 4,700 (subtracted in columns, 10,000 renamed as 9 thousands 10 hundreds)",
    "4,700 m"])
W("M2 L1 AP B", "take_away_many", kind="solved", x="10,000 m", ys=["3,206 m", "2,094 m"], solution=[
    "tape diagram: a whole of 10,000 m, parts 3,206 m, 2,094 m and ?",
    "3,206 + 2,094: 3,206 split as 3,000 and 206, 2,094 split as 2,000 and 94; 3,206 + 2,094 = 5,300",
    "10,000 − 5,300: 10,000 split as 4,000 and 6,000; 6,000 − 5,300 = 700",
    "4,000 + 700 = 4,700",
    "4,700 m"])
for q in (2, 3, 7, 70):
    W(f"M2 L1 CD P2 {q} km", "convert", q=q, unit="km", to="m", solution=[
        "1 km = 1,000 m",
        f"{q} km = {q * 1000:,} m"])
W("M2 L1 CD P2 2,000 m", "convert_up", q=2000, unit="m", to="km", solution=[
    "1,000 m = 1 km",
    "2,000 m = 2 km"])
W("M2 L1 CD P2 1 km 500 m", "convert_compound", q="1 km 500 m", to="m", solution=[
    "1 km = 1,000 m",
    "1,000 m + 500 m = 1,500 m"])
W("M2 L1 CD P2 2,500 m", "convert_to_mixed", q=2500, unit="m", to="km", solution=[
    "two groups of 1,000 m make 2 km, and 500 m are left",
    "2,500 m = 2 km 500 m"])
W("M2 L1 CD P3 5 km + 2,500 m", "mixed_sum", unit="any", xs=["5 km", "2,500 m"], solution=[
    ["the units must be the same to add",
     "2,500 m = 2 km 500 m; 5 km + 2 km 500 m = 7 km 500 m"],
    ["the units must be the same to add",
     "5 km = 5,000 m; 5,000 m + 2,500 m = 7,500 m = 7 km 500 m"],
])
W("M2 L1 CD P3 A", "mixed_sum", unit="any", xs=["1 km 734 m", "4 km 396 m"], solution=[
    "added in columns, km under km and m under m: 1 km + 4 km = 5 km, 734 m + 396 m = 1,130 m",
    "5 km 1,130 m; 1,130 m split as 1 km and 130 m",
    "6 km 130 m"])
W("M2 L1 CD P3 B", "mixed_sum", unit="any", xs=["1 km 734 m", "4 km 396 m"], solution=[
    "1 km 734 m = 1,734 m and 4 km 396 m = 4,396 m",
    "1,734 m + 4,396 m = 6,130 m (added in columns, with regrouping)",
    "6,130 m = 6 km 130 m"])
W("M2 L1 CD P3 C", "mixed_sum", unit="any", xs=["1 km 734 m", "4 km 396 m"], solution=[
    "1 km + 4 km = 5 km",
    "734 + 396: 734 split as 730 and 4; 4 + 396 = 400; 730 + 400 = 1,130",
    "5 km + 1 km 130 m = 6 km 130 m"])
W("M2 L1 CD P3 D", "mixed_sum", unit="any", xs=["1 km 734 m", "4 km 396 m"], solution=[
    "734 + 396: 734 split as 700 and 34, 396 split as 300 and 96; 734 + 396 = 1,130",
    "1,130 m = 1 km 130 m",
    "5 km + 1 km 130 m = 6 km 130 m"])
W("M2 L1 CD P4 A", "mixed_difference", unit="any", a="10 km", b="3 km 140 m", solution=[
    "10 km = 10,000 m and 3 km 140 m = 3,140 m",
    "10,000 − 3,140 in columns: 10,000 renamed as 9 thousands 9 hundreds 10 tens",
    "10,000 m − 3,140 m = 6,860 m"])
W("M2 L1 CD P4 B", "mixed_difference", unit="any", a="10 km", b="3 km 140 m", solution=[
    "1 km renamed as 1,000 m: 10 km = 9 km 1,000 m",
    "9 km 1,000 m − 3 km 140 m in columns: 9 km − 3 km = 6 km, 1,000 m − 140 m = 860 m",
    "6 km 860 m"])
W("M2 L1 CD P4 C", "mixed_difference", unit="any", a="10 km", b="3 km 140 m", solution=[
    "10 km − 3 km = 7 km",
    "7 km − 140 m: 7 km split as 6 km and 1,000 m; 1,000 m − 140 m = 860 m",
    "7 km − 140 m = 6 km 860 m",
    "1,000 − 140: 1,000 − 100 = 900; 900 − 40 = 860"])
W("M2 L1 CD P4 D", "mixed_difference", unit="any", a="10 km", b="3 km 140 m", solution=[
    "number line counting up, km above and m below: 3 km 140 m (3,140 m) to 4 km (4,000 m) is +860 m; "
    "4 km to 10 km (4,000 m to 10,000 m) is +6 km (+6,000 m)",
    "860 m + 6 km = 6 km 860 m",
    "860 m + 6,000 m = 6,860 m"])
W("M2 L1 CD P4 E", "mixed_difference", unit="any", a="10 km", b="3 km 140 m", solution=[
    "counting up: 3 km 140 m + 860 m = 4 km; 4 km + 6 km = 10 km",
    "860 m + 6 km = 6 km 860 m"])
W("M2 L1 CD P5 A", "compare_difference", a="1 m 47 cm", b="98 cm", solution=[
    "tape diagram: a tape of 1 m 47 cm above a shorter tape of 98 cm, the difference marked ?",
    "1 m = 100 cm, so 1 m 47 cm = 147 cm",
    "147 cm − 98 cm in columns, 147 renamed as 13 tens 17 ones: 49 cm"])
W("M2 L1 CD P5 B", "compare_difference", a="1 m 47 cm", b="98 cm", solution=[
    "tape diagram: a tape of 1 m 47 cm above a shorter tape of 98 cm, the difference marked ?",
    "1 m 47 cm − 98 cm: 1 m = 100 cm; 100 cm − 98 cm = 2 cm",
    "47 cm + 2 cm = 49 cm"])
W("M2 L1 CD P5 C", "compare_difference", a="1 m 47 cm", b="98 cm", solution=[
    "tape diagram: a tape of 1 m 47 cm above a shorter tape of 98 cm, the difference marked ?",
    "147 cm − 98 cm: 147 split as 100 and 47; 100 − 98 = 2",
    "2 cm + 47 cm = 49 cm"])
W("M2 L1 CD P5 D", "compare_difference", a="1 m 47 cm", b="98 cm", solution=[
    "tape diagram: a tape of 1 m 47 cm above a shorter tape of 98 cm, the difference marked ?",
    "counting up: 98 cm + 2 cm = 1 m; 1 m + 47 cm = 1 m 47 cm",
    "2 cm + 47 cm = 49 cm"])
W("M2 L1 PS 3a", "mixed_difference", kind="solved", unit="any", a="4 km", b="280 m", solution=[
    "counting up on a number line: 280 m + 20 m = 300 m; 300 m + 700 m = 1 km; 1 km + 3 km = 4 km",
    "3 km 720 m"])
W("M2 L1 PS 3b", "mixed_difference", kind="solved", unit="any", a="1 m 15 cm", b="34 cm", solution=[
    "1 m 15 cm written as 115 cm",
    "115 cm − 34 cm in columns, 115 renamed as 11 tens 5 ones: 81 cm"])
W("M2 L1 PS 3c", "measure_sum", kind="solved", xs=["1 km 431 m", "13 km 169 m"], unit="m", solution=[
    "1 km 431 m = 1,431 m and 13 km 169 m = 13,169 m",
    "1,431 m + 13,169 m = 14,600 m (added in columns, with regrouping)"])
W("M2 L1 PS 3d", "measure_difference", kind="solved", a="231 m 31 cm", b="14 m 48 cm", solution=[
    "231 m 31 cm = 23,131 cm and 14 m 48 cm = 1,448 cm",
    "23,131 cm − 1,448 cm in columns, with renaming in the tens, hundreds and thousands: 21,683 cm"])
W("M2 L1 PS 3e", "mixed_sum", kind="solved", unit="any", xs=["67 km 230 m", "11 km 879 m"], solution=[
    "added in columns, km under km and m under m: 78 km 1,109 m",
    "1,109 m split as 1,000 m and 109 m",
    "79 km 109 m"])
W("M2 L1 PS 3f", "mixed_difference", kind="solved", unit="any", a="67 km 230 m", b="11 km 879 m", solution=[
    "1 km renamed as 1,000 m: 67 km 230 m = 66 km 1,230 m",
    "subtracted in columns, with renaming in the meters: 66 km − 11 km = 55 km; 1,230 m − 879 m = 351 m",
    "55 km 351 m"])
W("M2 L1 PS 4", "amount_more_by", kind="solved", a="12 m 38 cm", d="4 m 99 cm", solution=[
    "tape diagram: 12 m 38 cm and 4 m 99 cm joined, the whole marked ?",
    "added in columns, m under m and cm under cm: 16 m 137 cm",
    "137 cm split as 100 cm and 37 cm",
    "17 m 37 cm"])
W("M2 L1 PS 5", "missing_part", kind="solved", whole="5 km", part="2 km 309 m", solution=[
    "tape diagram: a whole of 5 km, parts 2 km 309 m and ?",
    "counting up: 2 km 309 m + 91 m = 2 km 400 m; + 600 m = 3 km; + 2 km = 5 km",
    "the jumps, 91 m, 600 m and 2 km, make 2 km 691 m"])
W("M2 L1 PS 6", "missing_part", kind="solved", whole="5 m 32 cm", part="249 cm", unit="cm", solution=[
    "tape diagram: a whole of 5 m 32 cm, parts 249 cm and ?",
    "5 m 32 cm = 532 cm",
    "532 cm − 249 cm in columns, 532 renamed as 4 hundreds 12 tens 12 ones: 283 cm"])
W("M2 L1 PS 7", "amount_more_by", kind="solved", a="1 km 850 m", d="529 m", unit="m", solution=[
    "tape diagram: a tape of 1 km 850 m, and a tape as long with 529 m more, the whole marked ?",
    "1 km 850 m = 1,850 m",
    "1,850 m + 529 m = 2,379 m (added in columns, with regrouping)"])

# ------------------------------------------------------------------ Lesson 2 (TE pp. 24-37)
W("M2 L2 AP algorithm", "mixed_sum", kind="solved", unit="any", xs=["3 km 469 m", "4 km 301 m"], solution=[
    "tape diagram: parts 3 km 469 m and 4 km 301 m, the whole marked ?",
    "3,469 m + 4,301 m = 7,770 m (added in columns, with regrouping)",
    "7,770 m"])
W("M2 L2 AP simplifying", "mixed_sum", kind="solved", unit="any", xs=["3 km 469 m", "4 km 301 m"], solution=[
    "tape diagram: parts 3 km 469 m and 4 km 301 m, the whole marked ?",
    "469 m + 301 m: 301 split as 1 and 300; 469 m + 301 m = 470 m + 300 m = 770 m",
    "3 km + 4 km = 7 km",
    "7 km 770 m"])
W("M2 L2 CD P1 2 kg", "convert", q=2, unit="kg", to="g", solution=[
    "1 kg = 1,000 g",
    "2 kg = 2,000 g"])
W("M2 L2 CD P1 3,000 g", "convert_up", q=3000, unit="g", to="kg", solution=[
    "1,000 g = 1 kg",
    "3,000 g = 3 kg"])
W("M2 L2 CD P1 1 kg 500 g", "convert_compound", q="1 kg 500 g", to="g", solution=[
    "1 kg = 1,000 g",
    "1,000 g + 500 g = 1,500 g"])
W("M2 L2 CD P1 2,500 g", "convert_to_mixed", q=2500, unit="g", to="kg", solution=[
    "two groups of 1,000 g make 2 kg, and 500 g are left",
    "2,500 g = 2 kg 500 g"])
W("M2 L2 CD P2 8 kg + 8,200 g", "mixed_sum", unit="any", xs=["8 kg", "8,200 g"], solution=[
    ["the units must be the same to add",
     "8,200 g = 8 kg 200 g; 8 kg + 8 kg 200 g = 16 kg 200 g"],
    ["the units must be the same to add",
     "8 kg = 8,000 g; 8,000 g + 8,200 g = 16,200 g = 16 kg 200 g"],
])
W("M2 L2 CD P2 A", "mixed_sum", unit="any", xs=["25 kg 537 g", "5 kg 723 g"], solution=[
    "added in columns, kg under kg and g under g: 30 kg 1,260 g",
    "1,260 g split as 1 kg and 260 g",
    "31 kg 260 g"])
W("M2 L2 CD P2 B", "mixed_sum", unit="any", xs=["25 kg 537 g", "5 kg 723 g"], solution=[
    "25,537 g + 5,723 g = 31,260 g (added in columns, with regrouping)"])
W("M2 L2 CD P2 C", "mixed_sum", unit="any", xs=["25 kg 537 g", "5 kg 723 g"], solution=[
    "25 kg + 5 kg = 30 kg",
    "537 g + 723 g: 537 split as 530 and 7; 537 g + 723 g = 530 g + 730 g = 1,260 g",
    "1,260 g = 1 kg 260 g",
    "30 kg + 1 kg + 260 g = 31 kg 260 g"])
W("M2 L2 CD P2 D", "mixed_sum", unit="any", xs=["25 kg 537 g", "5 kg 723 g"], solution=[
    "537 split as 500 and 37, 723 split as 700 and 23: 537 g + 723 g = 1,200 g + 60 g = 1,260 g",
    "1,260 g split as 1,000 g and 260 g",
    "25 kg + 5 kg + 1 kg + 260 g = 31 kg 260 g"])
W("M2 L2 CD P3 A", "mixed_difference", unit="any", a="10 kg", b="2 kg 250 g", solution=[
    "10 kg renamed as 9 kg 1,000 g, the grams renamed for subtracting in columns",
    "9 kg − 2 kg = 7 kg; 1,000 g − 250 g = 750 g",
    "7 kg 750 g"])
W("M2 L2 CD P3 B", "mixed_difference", unit="any", a="10 kg", b="2 kg 250 g", solution=[
    "10 kg = 10,000 g and 2 kg 250 g = 2,250 g",
    "10,000 g − 2,250 g in columns, 10,000 renamed as 9 thousands 9 hundreds 10 tens: 7,750 g",
    "7,750 g = 7 kg 750 g"])
W("M2 L2 CD P3 C", "mixed_difference", unit="any", a="10 kg", b="2 kg 250 g", solution=[
    "10 kg − 2 kg = 8 kg",
    "8 kg − 250 g: 8 kg split as 7 kg and 1,000 g; 1,000 g − 250 g = 750 g",
    "8 kg − 250 g = 7 kg 750 g",
    "1,000 − 250: 1,000 − 200 = 800; 800 − 50 = 750"])
W("M2 L2 CD P3 D", "mixed_difference", unit="any", a="10 kg", b="2 kg 250 g", solution=[
    "number line counting up, kg above and g below: 2 kg 250 g (2,250 g) to 3 kg (3,000 g) is +750 g; "
    "3 kg to 10 kg (3,000 g to 10,000 g) is +7 kg (+7,000 g)",
    "750 g + 7 kg = 7 kg 750 g",
    "750 g + 7,000 g = 7,750 g"])
W("M2 L2 CD P3 E", "mixed_difference", unit="any", a="10 kg", b="2 kg 250 g", solution=[
    "counting up: 2 kg 250 g + 750 g = 3 kg; 3 kg + 7 kg = 10 kg",
    "750 g + 7 kg = 7 kg 750 g"])
W("M2 L2 CD P3 32 kg 205 g mixed", "mixed_difference", unit="any", a="32 kg 205 g", b="5 kg 316 g", solution=[
    "subtracted in columns, kg under kg and g under g: 32 kg 205 g renamed as 31 kg 1,205 g, "
    "the grams renamed as 11 hundreds 9 tens 15 ones",
    "31 kg − 5 kg = 26 kg; 1,205 g − 316 g = 889 g",
    "26 kg 889 g"])
W("M2 L2 CD P3 32 kg 205 g grams", "mixed_difference", unit="any", a="32 kg 205 g", b="5 kg 316 g", solution=[
    "32 kg 205 g = 32,205 g and 5 kg 316 g = 5,316 g",
    "32,205 g − 5,316 g in columns, with renaming: 26,889 g"])
W("M2 L2 CD P4 A", "missing_part", whole="23 kg", part="18 kg 705 g", unit="g", solution=[
    "tape diagram: a whole of 23 kg, parts 18 kg 705 g and ?",
    "23 kg renamed as 22 kg 1,000 g, the grams renamed for subtracting in columns",
    "22 kg − 18 kg = 4 kg; 1,000 g − 705 g = 295 g: 4 kg 295 g",
    "4 kg 295 g = 4,295 g"])
W("M2 L2 CD P4 B", "missing_part", whole="23 kg", part="18 kg 705 g", unit="g", solution=[
    "tape diagram: a whole of 23 kg, parts 18 kg 705 g and ?",
    "23,000 g − 18,705 g in columns, 23,000 renamed as 22 thousands 9 hundreds 9 tens 10 ones: 4,295 g"])
W("M2 L2 CD P4 C", "missing_part", whole="23 kg", part="18 kg 705 g", unit="g", solution=[
    "tape diagram: a whole of 23 kg, parts 18 kg 705 g and ?",
    "counting up: 18 kg 705 g + 295 g = 19 kg; 19 kg + 4 kg = 23 kg",
    "295 g + 4 kg = 4 kg 295 g = 4,295 g"])
W("M2 L2 PS 3a", "mixed_difference", kind="solved", unit="any", a="3,715 g", b="1,500 g", solution=[
    "counting up: 1,500 + 500 = 2,000; 2,000 + 1,715 = 3,715",
    "the jumps, 500 and 1,715, make 2,215: 2,215 g"])
W("M2 L2 PS 3b", "mixed_difference", kind="solved", unit="any", a="1 kg", b="237 g", solution=[
    "counting up: 237 + 3 = 240; 240 + 60 = 300; 300 + 700 = 1,000",
    "the jumps, 3, 60 and 700, make 763: 763 g"])
W("M2 L2 PS 3c", "measure_sum", kind="solved", xs=["25 kg 9 g", "24 kg 991 g"], unit="g", solution=[
    "25 kg 9 g = 25,009 g and 24 kg 991 g = 24,991 g",
    "25,009 g + 24,991 g = 50,000 g (added in columns, with regrouping)"])
W("M2 L2 PS 3d", "measure_difference", kind="solved", a="27 kg 650 g", b="20 kg 990 g", solution=[
    "27 kg 650 g = 27,650 g and 20 kg 990 g = 20,990 g",
    "27,650 g − 20,990 g in columns, 27,650 renamed as 26 thousands 15 hundreds 15 tens: 6,660 g"])
W("M2 L2 PS 3e", "mixed_difference", kind="solved", unit="mixed", a="14 kg 505 g", b="4,288 g", solution=[
    "4,288 g = 4 kg 288 g",
    "subtracted in columns, kg under kg and g under g, 505 g renamed as 4 hundreds 9 tens 15 ones",
    "14 kg − 4 kg = 10 kg; 505 g − 288 g = 217 g: 10 kg 217 g"])
W("M2 L2 PS 3f", "mixed_sum", kind="solved", unit="mixed", xs=["5 kg 658 g", "57,481 g"], solution=[
    "57,481 g = 57 kg 481 g",
    "added in columns, kg under kg and g under g: 62 kg 1,139 g",
    "1,139 g split as 1,000 g and 139 g",
    "63 kg 139 g"])
W("M2 L2 PS 4", "mixed_sum", kind="solved", unit="any", xs=["2 kg 485 g", "5 kg 959 g"], solution=[
    "tape diagram: parts 2 kg 485 g and 5 kg 959 g, the whole marked ?",
    "added in columns, kg under kg and g under g: 7 kg 1,444 g",
    "1,444 g split as 1,000 g and 444 g",
    "8 kg 444 g"])
W("M2 L2 PS 5", "missing_part", kind="solved", whole="6 kg 230 g", part="1 kg 255 g", solution=[
    "tape diagram: a whole of 6 kg 230 g, parts 1 kg 255 g and ?",
    "subtracted in columns, kg under kg and g under g: 6 kg 230 g renamed as 5 kg 1,230 g, the grams renamed as "
    "11 hundreds 12 tens 10 ones",
    "5 kg − 1 kg = 4 kg; 1,230 g − 255 g = 975 g: 4 kg 975 g"])
W("M2 L2 PS 6", "amount_more_by", kind="solved", a="24 kg 175 g", d="3,902 g", solution=[
    "tape diagram: a tape of 24 kg 175 g, and a tape as long with 3,902 g more, the whole marked ?",
    "3,902 g written as 3 kg 902 g; added in columns, kg under kg and g under g: 27 kg 1,077 g",
    "1,077 g split as 1,000 g and 77 g",
    "28 kg 77 g"])
W("M2 L2 PS 7", "more_than_least", kind="solved", a="35 kg", others=["29 kg 38 g", "29,238 g"], solution=[
    "29 kg 38 g = 29,038 g, less than 29,238 g: the least is 29 kg 38 g",
    "tape diagram: a tape of 35 kg above a shorter tape of 29 kg 38 g, the difference marked ?",
    "counting up: 29 kg 38 g + 62 g = 29 kg 100 g; + 900 g = 30 kg; + 5 kg = 35 kg",
    "the jumps, 62 g, 900 g and 5 kg, make 5 kg 962 g"])

# ------------------------------------------------------------------ Lesson 3 (TE pp. 38-50)
for tag, lines in (
        ("algorithm mixed", ["3 kg renamed as 2 kg 1,000 g, the grams renamed for subtracting in columns",
                             "3 kg − 290 g = 2 kg 710 g"]),
        ("algorithm grams", ["3,000 g − 290 g in columns, 3,000 renamed as 2 thousands 9 hundreds 10 tens: 2,710 g"]),
        ("counting up", ["counting up: 290 g + 10 g = 300 g; 300 g + 700 g = 1 kg; 1 kg + 2 kg = 3 kg",
                         "10 g + 700 g + 2 kg = 2 kg 710 g"]),
        ("split", ["3 kg − 290 g: 3 kg split as 2 kg and 1,000 g; 1,000 g − 290 g = 710 g",
                   "3 kg − 290 g = 2 kg 710 g"])):
    W(f"M2 L3 AP {tag}", "missing_part_via_rate", kind="solved", whole="3 L", rate="1 L = 1 kg", part="290 g",
      solution=["tape diagram: a whole of 3 kg, parts 290 g and ?"] + lines)
W("M2 L3 CD P2 A", "mixed_sum", unit="any", xs=["32 L 420 mL", "13 L 585 mL"], solution=[
    "32 L 420 mL = 32,420 mL and 13 L 585 mL = 13,585 mL",
    "32,420 mL + 13,585 mL = 46,005 mL (added in columns, with regrouping)",
    "1,000 mL = 1 L, so 46,005 mL = 46 L 5 mL"])
W("M2 L3 CD P2 B", "mixed_sum", unit="any", xs=["32 L 420 mL", "13 L 585 mL"], solution=[
    "added in columns, L under L and mL under mL: 32 L + 13 L = 45 L, 420 mL + 585 mL = 1,005 mL",
    "1,005 mL split as 1 L and 5 mL",
    "45 L + 1 L 5 mL = 46 L 5 mL"])
W("M2 L3 CD P2 C", "mixed_sum", unit="any", xs=["32 L 420 mL", "13 L 585 mL"], solution=[
    "32 L + 13 L = 45 L",
    "420 split as 405 and 15: 420 mL + 585 mL = 405 mL + 600 mL = 1,005 mL",
    "45 L + 1 L + 5 mL = 46 L 5 mL"])
W("M2 L3 CD P2 split three", "mixed_sum", unit="any", xs=["32 L 420 mL", "13 L 585 mL"], solution=[
    "420 mL split as 15 mL, 5 mL and 400 mL",
    "585 mL + 15 mL = 600 mL; 600 mL + 400 mL = 1 L; 1 L + 5 mL = 1 L 5 mL",
    "32 L + 13 L = 45 L; 45 L + 1 L 5 mL = 46 L 5 mL"])
W("M2 L3 CD P2 counting up", "mixed_sum", unit="any", xs=["32 L 420 mL", "13 L 585 mL"], solution=[
    "32 L 420 mL + 580 mL = 33 L",
    "33 L + 13 L = 46 L",
    "46 L + 5 mL = 46 L 5 mL"])
W("M2 L3 CD P3 A", "mixed_difference", unit="any", a="12 L 215 mL", b="8 L 600 mL", solution=[
    "12 L 215 mL renamed as 11 L 1,215 mL, the milliliters renamed as 0 thousands 12 hundreds",
    "subtracted in columns: 11 L − 8 L = 3 L; 1,215 mL − 600 mL = 615 mL",
    "3 L 615 mL"])
W("M2 L3 CD P3 B", "mixed_difference", unit="any", a="12 L 215 mL", b="8 L 600 mL", solution=[
    "12 L 215 mL = 12,215 mL and 8 L 600 mL = 8,600 mL",
    "12,215 mL − 8,600 mL in columns, 12,215 renamed as 11 thousands 12 hundreds 1 ten 5 ones: 3,615 mL",
    "3,615 mL = 3 L 615 mL"])
W("M2 L3 CD P3 C", "mixed_difference", unit="any", a="12 L 215 mL", b="8 L 600 mL", solution=[
    "12 L − 8 L = 4 L",
    "4 L 215 mL = 4,215 mL; 4,215 mL split as 3,000 mL and 1,215 mL",
    "1,215 mL − 600 mL = 615 mL",
    "4,215 mL − 600 mL = 3 L 615 mL"])
W("M2 L3 CD P3 D", "mixed_difference", unit="any", a="12 L 215 mL", b="8 L 600 mL", solution=[
    "counting up: 8 L 600 mL + 400 mL = 9 L; 9 L + 215 mL = 9 L 215 mL; 9 L 215 mL + 3 L = 12 L 215 mL",
    "400 mL + 215 mL + 3 L = 3 L 615 mL"])
W("M2 L3 CD P3 E", "mixed_difference", unit="any", a="12 L 215 mL", b="8 L 600 mL", solution=[
    "number line counting up, L above and mL below: 8 L 600 mL (8,600 mL) to 9 L (9,000 mL) is +400 mL; "
    "9 L to 12 L (9,000 mL to 12,000 mL) is +3 L (+3,000 mL); 12 L to 12 L 215 mL (12,000 mL to 12,215 mL) is +215 mL",
    "400 mL + 3 L + 215 mL = 3 L 615 mL",
    "400 mL + 3,000 mL + 215 mL = 3,615 mL"])
W("M2 L3 CD P4", "missing_part", whole="2,170 mL", part="1 L 300 mL", solution=[
    "tape diagram: a whole of 2 L 170 mL, parts 1 L 300 mL and ?",
    "300 mL + 700 mL = 1,000 mL: 1 L 300 mL + 700 mL = 2 L",
    "2 L + 170 mL = 2 L 170 mL",
    "700 mL + 170 mL = 870 mL"])
W("M2 L3 PS 3a", "mixed_sum", kind="solved", unit="any", xs=["1,760 mL", "40 L"], solution=[
    "1,760 mL split as 1 L and 760 mL",
    "1 L 760 mL + 40 L = 41 L 760 mL"])
W("M2 L3 PS 3b", "mixed_difference", kind="solved", unit="any", a="7 L", b="3,400 mL", solution=[
    "counting up: 3,400 mL + 600 mL = 4,000 mL; 4,000 mL + 3 L = 7 L",
    "600 mL + 3 L = 3 L 600 mL"])
W("M2 L3 PS 3c", "measure_sum", kind="solved", xs=["25 L 478 mL", "3 L 812 mL"], unit="mL", solution=[
    "added in columns, L under L and mL under mL: 28 L 1,290 mL",
    "28 L 1,290 mL = 29,290 mL"])
W("M2 L3 PS 3d", "measure_difference", kind="solved", a="21 L", b="2 L 8 mL", solution=[
    "21 L = 21,000 mL and 2 L 8 mL = 2,008 mL",
    "21,000 mL − 2,008 mL in columns, 21,000 renamed as 20 thousands 9 hundreds 9 tens 10 ones: 18,992 mL"])
W("M2 L3 PS 3e", "mixed_difference", kind="solved", unit="mixed", a="7 L 425 mL", b="547 mL", solution=[
    "7 L 425 mL renamed as 6 L 1,425 mL, the milliliters renamed as 13 hundreds 11 tens 15 ones",
    "subtracted in columns: 1,425 mL − 547 mL = 878 mL",
    "6 L 878 mL"])
W("M2 L3 PS 3f", "mixed_difference", kind="solved", unit="mixed", a="31 L 433 mL", b="12 L 876 mL", solution=[
    "31 L 433 mL renamed as 30 L 1,433 mL, the milliliters renamed as 13 hundreds 12 tens 13 ones",
    "subtracted in columns: 30 L − 12 L = 18 L; 1,433 mL − 876 mL = 557 mL",
    "18 L 557 mL"])
W("M2 L3 PS 4a", "measure_order", kind="solved", xs=["3,500 mL", "3 L 95 mL", "1 L 600 mL"], order="ascending",
  solution=[
    "3,500 mL = 3 L 500 mL",
    "listed with the least at the bottom: 3 L 500 mL, 3 L 95 mL, 1 L 600 mL",
    "least to greatest: 1 L 600 mL, 3 L 95 mL, 3 L 500 mL"])
W("M2 L3 PS 4b", "mixed_sum", kind="solved", unit="any", xs=["3,500 mL", "3 L 95 mL", "1 L 600 mL"], solution=[
    "tape diagram: parts 3 L 500 mL, 3 L 95 mL and 1 L 600 mL, the whole marked ?",
    "added in columns, L under L and mL under mL: 7 L 1,195 mL",
    "1,195 mL split as 1 L and 195 mL",
    "8 L 195 mL"])
W("M2 L3 PS 5", "missing_part", kind="solved", whole="3 L", part="1 L 210 mL", solution=[
    "tape diagram: a whole of 3 L, parts 1 L 210 mL and ?",
    "counting up: 1 L 210 mL + 790 mL = 2 L; 2 L + 1 L = 3 L",
    "the jumps, 790 mL and 1 L, make 1 L 790 mL"])
W("M2 L3 PS 6", "missing_part", kind="solved", whole="12 L 455 mL", part="9 L 578 mL", unit="mL", solution=[
    "tape diagram: a whole of 12 L 455 mL, parts 9 L 578 mL and ?",
    "12,455 mL − 9,578 mL in columns, 12,455 renamed as 11 thousands 13 hundreds 14 tens 15 ones: 2,877 mL"])

# ------------------------------------------------------------------ Lesson 4 (TE pp. 53-66)
W("M2 L4 AP A", "missing_part", kind="solved", whole="1 L 460 mL", part="979 mL", solution=[
    "tape diagram: a whole of 1 L 460 mL, parts 979 mL and ?",
    "1 L 460 mL = 1,460 mL",
    "1,460 mL − 979 mL in columns, 1,460 renamed as 13 hundreds 15 tens 10 ones: 481 mL"])
W("M2 L4 AP B", "missing_part", kind="solved", whole="1 L 460 mL", part="979 mL", solution=[
    "tape diagram: a whole of 1 L 460 mL, parts 979 mL and ?",
    "1,460 mL − 979 mL: 1,460 mL split as 1,000 mL and 460 mL",
    "1,000 mL − 979 mL = 21 mL",
    "21 mL + 460 mL = 481 mL"])
W("M2 L4 AP C", "missing_part", kind="solved", whole="1 L 460 mL", part="979 mL", solution=[
    "tape diagram: a whole of 1 L 460 mL, parts 979 mL and ?",
    "counting up: 979 mL + 21 mL = 1,000 mL; 1,000 mL + 460 mL = 1,460 mL",
    "21 mL + 460 mL = 481 mL"])
W("M2 L4 CD P2 1,200 mL", "convert_to_mixed", q=1200, unit="mL", to="L", solution=[
    "1 L = 1,000 mL, as 1 thousand = 1,000 ones",
    "1,200 is 1 thousand 200 ones (place value chart: 1 in the thousands, 2 in the hundreds)",
    "1,200 mL = 1 L 200 mL"])
W("M2 L4 CD P3 compare chart", "measure_compare", a="724,706 mL", b="72 L 760 mL", solution=[
    "both written in a place value chart headed 100 L, 10 L, 1 L (100,000 mL, 10,000 mL, 1,000 mL), 100 mL, 10 mL, 1 mL",
    "724,706 mL = 724 L 706 mL",
    "724 > 72, so 724,706 mL > 72 L 760 mL"])
W("M2 L4 CD P3 compare mL", "measure_compare", a="724,706 mL", b="72 L 760 mL", solution=[
    "72 L = 72,000 mL",
    "724 thousand > 72 thousand, so 724,706 mL > 72 L 760 mL"])
W("M2 L4 CD P3 km to cm", "convert", q=1, unit="km", to="cm", solution=[
    "1 m = 100 cm and 1 km = 1,000 m",
    "1 thousand × 1 hundred = 100 thousand: 1 km = 100,000 cm"])
W("M2 L4 CD P3 km to cm by tens", "convert", q=1, unit="km", to="cm", solution=[
    "2 m = 200 cm, so 10 m = 1,000 cm",
    "100 m is ten of those: 10,000 cm",
    "1,000 m is ten of those: 100,000 cm"])
W("M2 L4 CD P3 order", "measure_order", xs=["7,256 m", "7 km 246 m", "725,900 cm"], order="ascending", solution=[
    "number line: marks at 7,230 m, 7,240 m, 7,250 m, 7,260 m, also labelled 7 km 230 m, 7 km 240 m, 7 km 250 m, 7 km 260 m",
    "100 cm = 1 m; 725,900 has 7,259 hundreds, so 725,900 cm = 7,259 m",
    "7,256 m is between 7,250 m and 7,260 m, and less than 7,259 m",
    "7 km 246 m is between 7 km 240 m (7,240 m) and 7 km 250 m (7,250 m)",
    "all have 7 km: 246 < 256 < 259",
    "7 km 246 m < 7,256 m < 725,900 cm"])
W("M2 L4 PS 5a", "measure_compare", kind="solved", a="893,503 mL", b="89 L 353 mL", solution=[
    "893,503 mL split as 893 L 503 mL",
    "893,503 mL > 89 L 353 mL"])
W("M2 L4 PS 5b", "measure_compare", kind="solved", a="410 km 3 m", b="4,103 m", solution=[
    "4,103 m split as 4 km 103 m",
    "410 km 3 m > 4,103 m"])
W("M2 L4 PS 5c", "measure_compare", kind="solved", a="5,339 m", b="533,900 cm", solution=[
    "5,339 m written in centimeters: 533,900 cm",
    "5,339 m = 533,900 cm"])
NL6 = {"ticks": 5, "labels": {"0": "2,300 m", "1": "2,350 m", "2": "2,400 m", "3": "2,450 m", "4": "2,500 m"}}
for x, m, where in (("2 km 415 m", "2,415 m", "between 2,400 m and 2,450 m, nearer 2,400 m"),
                    ("2 km 305 m", "2,305 m", "just after 2,300 m"),
                    ("245,500 cm", "2,455 m", "just after 2,450 m")):
    W(f"M2 L4 PS 6 {x}", "nl_locate", kind="solved", x=x, line=NL6, solution=[
        f"{x} = {m}",
        f"marked {where}"])
NL7 = {"ticks": 5, "labels": {"0": "0 kg", "4": "4 kg"}}
for x, m, where in (("3,500 g", "3 kg 500 g", "halfway between 3 kg and 4 kg"),
                    ("2,900 g", "2 kg 900 g", "just before 3 kg")):
    W(f"M2 L4 PS 7 {x}", "nl_locate", kind="solved", x=x, line=NL7, solution=[
        "the marks between labelled 1 kg, 2 kg, 3 kg",
        f"{x} = {m}",
        f"marked {where}"])

# ------------------------------------------------------------------ Lesson 5 (TE pp. 67-81)
P1_TAPE = "tape diagram: a tape of 3 kg 420 g, below it a tape 1,050 g shorter, both together marked ?"
P1_SOL1 = [
    P1_TAPE,
    "3 kg 420 g renamed as 2 kg 1,420 g, the grams renamed as 1 thousand 3 hundreds 12 tens",
    "2 kg 1,420 g − 1,050 g = 2 kg 370 g, the second amount (subtracted in columns)",
    "3 kg 420 g + 2 kg 370 g = 5 kg 790 g (added in columns)",
    "5 kg 790 g"]
W("M2 L5 CD P1 solution 1", "part_plus_less", a="3 kg 420 g", d="1,050 g", solution=P1_SOL1)
W("M2 L5 CD P1 solution 2", "part_plus_less", a="3 kg 420 g", d="1,050 g", solution=[
    P1_TAPE,
    "3,420 − 1,050: 3,420 split as 2,320 and 1,100; 1,100 − 1,050 = 50; 3,420 − 1,050 = 2,370",
    "2,370 + 3,420: 2,370 split as 2,000 and 370, 3,420 split as 3,000 and 420; 2,370 + 3,420 = 5,790",
    "5 kg 790 g"])
W("M2 L5 PS 1", "part_plus_less", kind="solved", a="3 kg 420 g", d="1,050 g", solution=P1_SOL1)
P2_TAPE = "tape diagram: a tape of 18 m 46 cm and 13 m 78 cm, below it a tape 590 cm shorter, marked ?"
W("M2 L5 CD P2 solution 1", "start_gain_loss", start="18 m 46 cm", gain="13 m 78 cm", loss="590 cm", solution=[
    P2_TAPE,
    "18 m 46 cm + 13 m 78 cm in columns: 31 m 124 cm; 124 cm split as 1 m and 24 cm: 32 m 24 cm",
    "32 m 24 cm = 3,224 cm",
    "3,224 cm − 590 cm in columns, 3,224 renamed as 2 thousands 11 hundreds 12 tens 4 ones: 2,634 cm",
    "2,634 cm split as 26 m 34 cm"])
W("M2 L5 CD P2 solution 2", "start_gain_loss", start="18 m 46 cm", gain="13 m 78 cm", loss="590 cm", solution=[
    "18 m 46 cm + 13 m 78 cm = 31 m 46 cm + 78 cm",
    "46 split as 30 and 16, 78 split as 70 and 8: 31 m 124 cm",
    "31 m 124 cm = 32 m 24 cm",
    "32 m 24 cm − 590 cm = 3,224 cm − 590 cm",
    "3,224 split as 2,224 and 1,000; 1,000 − 590 = 410",
    "2,224 + 410 = 2,634",
    "26 m 34 cm"])
W("M2 L5 PS 2", "start_gain_loss", kind="solved", start="18 m 46 cm", gain="13 m 78 cm", loss="590 cm", solution=[
    P2_TAPE,
    "18 m 46 cm + 13 m 78 cm in columns: 31 m 124 cm; 124 cm split as 1 m and 24 cm",
    "32 m 24 cm = 3,224 cm",
    "3,224 cm − 590 cm in columns, with renaming: 2,634 cm",
    "2,634 cm split as 26 m 34 cm"])
P3_SOL1 = [
    "tape diagram: a tape of 6 L 775 mL and 1 L 118 mL; below it a tape 2 L 125 mL shorter; below that a tape of "
    "1,769 mL, the rest of the one above marked ?",
    "6 L 775 mL + 1 L 118 mL = 7 L 893 mL (added in columns)",
    "7 L 893 mL − 2 L 125 mL = 5 L 768 mL (subtracted in columns, 893 renamed as 8 hundreds 8 tens 13 ones)",
    "5 L 768 mL = 5,768 mL",
    "5,768 mL − 1,769 mL in columns, 5,768 renamed as 4 thousands 16 hundreds 15 tens 18 ones: 3,999 mL"]
G3 = dict(start="6 L 775 mL", gain="1 L 118 mL", loss="2 L 125 mL", end="1,769 mL")
W("M2 L5 CD P3 solution 1", "gain_losses_missing", solution=P3_SOL1, **G3)
W("M2 L5 CD P3 solution 2", "gain_losses_missing", solution=[
    "6,775 − 2,125 = 4,650",
    "4,650 + 1,118 = 5,768",
    "5,768 − 1,769: 5,768 split as 3,768 and 2,000; 2,000 − 1,769 = 231",
    "5,768 − 1,769 = 3,999",
    "3 L 999 mL"], **G3)
W("M2 L5 PS 3", "gain_losses_missing", kind="solved", solution=P3_SOL1, **G3)
P4_SOL1 = [
    "tape diagram: a tape of 12 kg 240 g; a tape 2 kg 180 g shorter; a tape of 12 kg 240 g and 1,888 g; all together marked ?",
    "12 kg 240 g − 2 kg 180 g = 10 kg 60 g, the smaller amount (subtracted in columns)",
    "12 kg 240 g = 12,240 g",
    "12,240 g + 1,888 g = 14,128 g, the larger amount (added in columns)",
    "10,060 g + 12,240 g + 14,128 g = 36,428 g (added in columns)",
    "36,428 g split as 36 kg 428 g"]
G4 = dict(b="12 kg 240 g", d1="2 kg 180 g", d2="1,888 g")
W("M2 L5 CD P4 solution 1", "total_with_less_and_more", solution=P4_SOL1, **G4)
W("M2 L5 CD P4 solution 2", "total_with_less_and_more", solution=[
    "3 units of 12 kg 240 g = 36 kg 720 g",
    "2 kg 180 g − 1 kg 888 g: 2 kg split as 1 kg and 1,000 g; 1,000 g − 888 g = 112 g",
    "2 kg 180 g − 1 kg 888 g = 292 g",
    "36 kg 720 g − 292 g: 720 split as 420 and 300; 300 − 292 = 8",
    "36 kg 720 g − 292 g = 36 kg 428 g"], **G4)
W("M2 L5 PS 4", "total_with_less_and_more", kind="solved", solution=P4_SOL1, **G4)
W("M2 L5 PS 5", "take_away_many", kind="solved", x="60 L", ys=["23 L 825 mL", "2,050 mL"], solution=[
    "tape diagram: a whole of 60 L, parts 2,050 mL, 23 L 825 mL and ?",
    "23 L 825 mL = 23,825 mL",
    "23,825 mL + 2,050 mL = 25,875 mL (added in columns)",
    "60 L = 60,000 mL",
    "60,000 mL − 25,875 mL in columns, 60,000 renamed as 5 ten thousands 9 thousands 9 hundreds 9 tens 10 ones: 34,125 mL"])
W("M2 L5 PS 6", "less_by_chain", kind="solved", a="5 m 20 cm", ds=["1 m 77 cm", "1 m 58 cm"], solution=[
    "tape diagram: a tape of 5 m 20 cm; a tape 1 m 77 cm shorter; a tape 1 m 58 cm shorter than that, marked ?",
    "5 m 20 cm renamed as 4 m 120 cm, the centimeters renamed as 11 tens 10 ones",
    "4 m 120 cm − 1 m 77 cm = 3 m 43 cm (subtracted in columns)",
    "3 m 43 cm renamed as 2 m 143 cm, the centimeters renamed as 13 tens 13 ones",
    "2 m 143 cm − 1 m 58 cm = 1 m 85 cm (subtracted in columns)"])

# ------------------------------------------------------------------ End-of-Module Assessment (TE pp. 82-88)
for part, q, unit, to, claim, k in (("a", 24, "km", "m", 24000, "km"), ("b", 16, "L", "mL", 16000, "L")):
    W(f"M2 EMA 2{part}", "convert_check", kind="solved", q=q, unit=unit, to=to, claim=claim, solution=[
        f"1 {unit} = 1,000 {to}",
        f"{q} {unit} = {q * 1000:,} {to}",
        f"right: there are 1,000 {to} in 1 {k}"])
W("M2 EMA 2c", "convert_check", kind="solved", q=38, unit="kg", to="g", claim=3800, solution=[
    "1 kg = 1,000 g",
    "38 kg = 38,000 g",
    "wrong: 38 kg is 38,000 g"])
W("M2 EMA 3a", "mixed_sum", kind="solved", unit="any", xs=["493 km 43 m", "17 km 57 m"], solution=[
    "added in columns, km under km and m under m, with regrouping: 510 km 100 m"])
W("M2 EMA 3b", "mixed_difference", kind="solved", unit="any", a="25 kg 32 g", b="23 kg 83 g", solution=[
    "25 kg 32 g = 25,032 g and 23 kg 83 g = 23,083 g",
    "25,032 g − 23,083 g in columns, 25,032 renamed as 2 ten thousands 4 thousands 9 hundreds 12 tens 12 ones: 1,949 g"])
W("M2 EMA 3c", "mixed_sum", kind="solved", unit="any", xs=["100 L 99 mL", "2,999 mL"], solution=[
    "100 L 99 mL = 100,099 mL",
    "100,099 mL + 2,999 mL = 103,098 mL (added in columns, with regrouping)"])
W("M2 EMA 4a", "measure_sum", kind="solved", xs=["5 km", "6,000 m"], unit="m", solution=[
    "tape diagram: parts 5 km and 6,000 m, the whole marked ?",
    "5 km = 5,000 m",
    "5,000 m + 6,000 m = 11,000 m"])
W("M2 EMA 4b", "missing_part", kind="solved", whole="4 L 255 mL", part="2 L 755 mL", unit="mL", solution=[
    "tape diagram: a whole of 4 L 255 mL, parts 2 L 755 mL and ?",
    "4 L 255 mL = 4,255 mL and 2 L 755 mL = 2,755 mL",
    "4,255 − 2,755 in columns, 4,255 renamed as 3 thousands 12 hundreds 5 tens 5 ones: 1,500",
    "1,500 mL"])
W("M2 EMA 4c", "start_from_losses", kind="solved", end="61 kg 760 g", losses=["2 kg 530 g", "1 kg 855 g", "1 kg 855 g"],
  unit="g", solution=[
    "tape diagram: a whole marked ?, parts 61 kg 760 g, 2 kg 530 g, 1 kg 855 g and 1 kg 855 g",
    "2,530 g + 1,855 g + 1,855 g = 6,240 g (added in columns)",
    "61,760 g + 6,240 g = 68,000 g (added in columns)",
    "what was lost is added to the end amount, since the start was more"])
