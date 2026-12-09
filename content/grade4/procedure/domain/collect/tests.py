"""Problems from the released items of two state grade 4 mathematics tests (P step 1).

Sources (sources.csv in the folder above): MCAS grade 4, 2018 and 2019 as released by Rhode Island (RICAS) and
2021-2026 as released by Massachusetts; NYSTP grade 4, 2023-2026 released items. Neither grants reproduction, so
no item text is kept: each problem is what the item gives and asks, in our own words and as the things themselves
(P "A source's story is presentation"). No answer format is kept: where a question is well defined without its
options (a value, a measure, an equation's unknown), the options are dropped; where it asks which of the options
meet a condition, the options are the list the problem gives.

ref: "<year> <item>[ <part>]". kind: "solved" where the release prints a full solution (MCAS: the top-score samples
in Sample Student Work and Scoring Guides, doe.mass.edu/mcas/student/<year>/grade4/math.html; NYSTP: the exemplary
response and full-credit guide papers in the Scoring Leader Materials), its lines in our own words over the values;
"exercise" otherwise. A further full-score solution by a different method is its own place, "<ref> sample <n>".
UNRELEASED: operational items whose release gives only a description. They show that the test sets that kind
of problem, but no problem was released, so there is nothing to collect and none is written in its place.
"""
import math

from figures import arc, drawing, img, poly, regular, star

PROBLEMS, COVERAGE, UNRELEASED = [], {}, {}


def P(source, ref, form, solution=None, **givens):
    """solution: the lines of a sample response the release prints that shows the full solution (kind "solved")."""
    PROBLEMS.append({"source": source, "ref": ref, "form": form, "kind": "solved" if solution else "exercise",
                     "givens": givens, "solution": solution})


def C(source, ref, why):
    COVERAGE[f"{source} {ref}"] = why


def U(source, year, items):
    for n, description in items.items():
        UNRELEASED[f"{source} {year} {n}"] = description


def M(parts, shaded, wholes=1):
    return {"wholes": wholes, "parts": parts, "shaded": shaded}


# ============================================================= MCAS 2018 (RICAS release)
S = "MCAS"
P(S, "2018 1", "count_right_angles", shape=[(0, 15), (9, 6), (9, 0), (2.5, 0), (0, 2.5)])
P(S, "2018 4", "frac_among_range", xs=["6/12", "5/8", "4/6", "2/5"], below="1/2")
P(S, "2018 5", "frac_sum", xs=["7/100", "4/10"])
P(S, "2018 7a", "words_number", words="two hundred sixteen thousand, forty-five")
P(S, "2018 7b", "expanded", n=210634)
P(S, "2018 7c", "clued_number_compare", digits=[2, 1, 0, 6, 3, 4], lo=215000, hi=216045, m=210634)
P(S, "2018 14", "first_differing_place", a="14.56", b="14.58")
P(S, "2018 16", "missing_divisor", a=3032, q=8)
P(S, "2018 20", "expr_among_equal", x="8/2", exprs=["2 + 1/8", "2 × 1/8", "8 + 1/2", "8 × 1/2"])
P(S, "2018 21", "dec_equal_among", x="0.30", xs=["0.003", "0.03", "0.3", "3.0"])
P(S, "2018 22", "lists_of_multiples", k=7, lists=[[1, 7, 14, 21], [7, 17, 27, 37], [7, 14, 21, 28], [14, 21, 28, 36]])
P(S, "2018 26", "convert", q=3, unit="L", to="mL")
P(S, "2018 28", "angle_missing_part", whole=108, known=[40, 20], n=1)
P(S, "2018 29a", "rule_pattern_terms", rule=["− 2", "+ 8"], terms=[114, 112, 120, 118, 126], k=4)
C(S, "2018 29b", "an explanation")
P(S, "2018 29c", "rule_meeting_condition", terms=[150, 160], condition={"term": 7, "less_than_term": 1})
C(S, "2018 29d", "continues the learner's own rule from part c")
P(S, "2018 30", "whole_times_frac", k=7, x="1/12", order="x × k")
P(S, "2018 31", "data_range", plot={"1/4": 1, "1/2": 2, "3/4": 3, "1": 5, "1 1/4": 2, "1 1/2": 3, "2": 3, "2 1/4": 2, "2 1/2": 4, "2 3/4": 1, "3": 2})
P(S, "2018 32", "equiv_model_among", x="6/10", models=[M(5, 3), M(10, 3), M(8, 6), M(6, 2)])
WAVY = [(x / 2, round(4 + 0.3 * math.sin(math.pi * x / 2), 2)) for x in range(0, 9)] + [(x / 2, round(0.3 * math.sin(math.pi * x / 2), 2)) for x in range(8, -1, -1)]
P(S, "2018 33", "shapes_with_attributes", shapes={"A": poly(star(6, 30, 17.3)), "B": poly([(6, 0), (6, 4), (2, 4), (2, 2.6), (1, 2.6), (1, 3.2), (0, 2), (1, 0.8), (1, 1.4), (2, 1.4), (2, 0)]),
  "C": poly([(1, 0), (2, 1), (1.5, 1), (1.5, 5), (2, 5), (1, 6), (0, 5), (0.5, 5), (0.5, 1), (0, 1)]), "D": poly(WAVY)}, of={"symmetry_lines": 1})
P(S, "2018 34", "dec_equal_among", x="38/100", xs=["0.038", "0.38", "38.0", "380"])
P(S, "2018 37", "digit_value_ratio", a=48624, b=56273, g=6)
P(S, "2018 38", "turn_fraction_angle", f="1/4")
P(S, "2018 39", "shapes_with_attributes", shapes={"A": poly([(0, 0), (3, 0), (4, 2), (1, 2)]), "B": poly([(0, 0), (2, 0), (3, 1.25), (2, 2.5), (0, 2.5)]),
  "C": poly([(0, 0), (4, 0), (3, 2), (1, 2)]), "D": poly([(0, 0), (2.5, 0), (2.5, 3), (0, 1.2)])}, of={"sides": 4, "right_angles": 2, "parallel_pairs": [">=", 1]})
P(S, "2018 40", "times_as_many", a=360, k=7)
U(S, 2018, {2: "missing addend: three-digit addend, four-digit sum", 3: "relationship between digits in multi-digit numbers",
            6: "money in dollars and cents", 8: "fraction equal to a decimal", 9: "four-digit times one-digit",
            10: "angles on protractors greater than a measure", 11: "end time from a start time on a clock and a duration",
            12: "add like fractions; compare fractions with like numerators", 13: "a multiple of a whole number",
            15: "shape with more than one line of symmetry", 17: "add three four-digit numbers, then add and subtract",
            18: "order fractions", 19: "four-digit minus four-digit", 23: "divide in a multiplicative comparison",
            24: "name for an angle", 25: "measure a rectangle's sides with a ruler, then its area",
            27: "fraction with denominator 100 equal to a given fraction", 35: "greatest of fractions with different denominators; fractions equal to one",
            36: "equation for a multiplicative comparison"})

# ============================================================= MCAS 2019 (RICAS release)
P(S, "2019 1", "common_factor_among", ns=[16, 32, 24, 20, 12], candidates=[3, 4, 6, 8])
P(S, "2019 2", "frac_sum", xs=["6/100", "3/10"])
TRAILS = ["1.6", "0.6", "1.65", "0.8", "1.58"]
P(S, "2019 3a", "greatest_least", xs=TRAILS, which="least")
P(S, "2019 3b", "dec_order", xs=TRAILS, order="ascending")
P(S, "2019 3c", "nearest_among", x="1.6", xs=["0.6", "1.65", "0.8", "1.58"])
P(S, "2019 4", "expr_among_unequal", x="1 + 1 + 1/4 + 2/4", exprs=["3/4 + 2", "3/4 + 2 + 1/4", "1 + 1 + 2/4 + 1/4", "1 + 1 + 1/4 + 1/4 + 1/4"])
P(S, "2019 5", "nl_locate", x="0.27", line={"from": "0", "to": "1", "parts": 10})
P(S, "2019 6ab", "times_as_many", a=18, k=5)
P(S, "2019 6c", "sum_then_times", a=90, b=18, k=2, note="a is the result of part b")
def MS(shape, size, parts, shaded):
    """A shaded model whose whole is drawn at a size: a rectangle [width, height] or a circle [radius]."""
    return {"wholes": 1, "parts": parts, "shaded": shaded, "shape": shape, "size": size}


P(S, "2019 7", "model_comparisons_correct", x="3/5", y="2/3", pairs=[
    {"left": MS("rect", [4, 2.5], 5, 3), "sign": ">", "right": MS("rect", [2.6, 2.5], 3, 2)},
    {"left": MS("circle", [1], 5, 3), "sign": "<", "right": MS("circle", [1], 3, 2)},
    {"left": MS("rect", [2.2, 2], 6, 3), "sign": "<", "right": MS("rect", [2.2, 2], 3, 2)},
    {"left": MS("circle", [1], 5, 3), "sign": ">", "right": MS("circle", [0.6], 3, 2)},
    {"left": MS("rect", [2.4, 1.8], 5, 3), "sign": "<", "right": MS("rect", [2.4, 1.8], 3, 2)},
    {"left": MS("circle", [1], 6, 3), "sign": ">", "right": MS("circle", [1], 3, 2)}])
P(S, "2019 8", "data_sum_at", plot={"9": 1, "9 1/8": 2, "9 1/4": 1, "9 3/8": 3, "9 1/2": 3}, v="9 3/8")
P(S, "2019 9a", "shapes_with_attributes", shapes={"A": poly(regular(5, 30, -90)), "B": poly([(0, 0), (77, 0), (77, 43), (0, 43)]), "C": poly([(0, 0), (57, 0), (28.5, 50)]),
  "D": poly([(0, 0), (68, 0), (55, 36), (10, 36)]), "E": poly([(0, 0), (45, 0), (45, 45), (0, 45)])}, of={"obtuse_angles": [">=", 1]})
P(S, "2019 9b", "shapes_of_kind", shapes={"A": poly(img([(88, 52), (60, 92), (115, 92)])), "B": poly(img([(125, 52), (170, 52), (125, 75)])),
  "C": poly(img([(210, 62), (310, 62), (255, 80)]))}, of="right_triangle")
P(S, "2019 10", "convert", q=5, unit="yd", to="ft")
P(S, "2019 11", "place_value_ratio", n=24473, places=["thousands", "hundreds"])
P(S, "2019 12", "words_number", words="fourteen thousand, two hundred five")
STAR4 = star(4, 86.4, 19.7, 90)
P(S, "2019 13a", "symmetry_line_test", figure=poly(STAR4), line=[[-50, 50], [50, -50]])
P(S, "2019 13b", "symmetry_lines", figure=poly(STAR4))
P(S, "2019 14", "angle_missing_part", whole=167, known=[47, 41], n=1)
P(S, "2019 15", "full_groups_of_total", xs=[16, 17], size=4)
for u in [10, 100, 1000]:
    P(S, f"2019 16 {u}", "round", n=32974, u=u)
P(S, "2019 17 A", "protractor_read", rays=[(0, 180), (140, 40)])
P(S, "2019 17 B", "protractor_read", rays=[(180, 0), (120, 60)])
P(S, "2019 18", "groups_total", k=5, x="2/3")
P(S, "2019 19", "difference", a=25000, b=13476)
P(S, "2019 20", "rect_area_lw", l=12, w=10)
U(S, 2019, {21: "subtract a fraction from one whole", 22: "identify an acute angle", 23: "figure with three or more lines of symmetry",
            24: "feature of a shape pattern", 25: "compare numbers given in words and in digits", 26: "five-digit plus four-digit",
            27: "angle turning through part of a circle", 28: "four-digit divided by one-digit", 29: "model of a whole number times a unit fraction",
            30: "multiples of a number", 31: "equal fractions in a picture", 32: "two-by-one, two-by-two and four-by-one digit products",
            33: "expression equal to a fraction", 34: "hundredths fraction as a decimal", 35: "measure to the nearest centimeter; multiply, add and convert meters to centimeters",
            36: "fraction equal to one shown in a picture", 37: "decimal greater than a model's and less than 1",
            38: "equation for a comparison and comparison for an equation", 39: "further terms of a pattern",
            40: "whether segments and angles are in a figure"})

# ============================================================= MCAS 2021
P(S, "2021 1", "frac_sum_model", xs=["1/10", "7/10"])
P(S, "2021 2", "times_as_many", a=4, k=2)
P(S, "2021 3", "model_decimal_among", model={"grid": 100, "shaded": 80}, xs=["0.80", "8.0", "0.08", "80.0", "0.8"])
P(S, "2021 4", "groups_total", k=5, x="1/4")
P(S, "2021 5", "primes_among", xs=[27, 43, 52, 67, 95])
P(S, "2021 6a", "words_number", words="one hundred sixty-eight thousand, twenty-one")
P(S, "2021 6b", "expanded", n=168201)
P(S, "2021 6c", "whole_compare", a=168021, b=168201, solution=[
    "the two numbers have the same digits in every place but the hundreds",
    "hundreds digit: 0 in 168,021, 2 in 168,201",
    "168,021 < 168,201",
])
P(S, "2021 6d", "more_by", n=169201, d=1000, solution=[
    "9,201 + 1,000 = 10,201",
    "so 169,201 + 1,000 = 170,201",
])
P(S, "2021 6d sample 2", "more_by", n=169201, d=1000, solution=[
    "one more thousand: 9 thousands + 1 thousand = 10 thousands",
    "the thousands digit becomes 0 and the ten thousands digit goes up by 1",
    "the other digits stay: 170,201",
])
P(S, "2021 7", "square_area", s=6)
P(S, "2021 8", "shapes_with_attributes", shapes={"A": poly([(0, 0), (50, 0), (31, 50), (19, 50)]), "B": poly([(0, 0), (61, 0), (78, 68), (17, 68)]),
  "C": poly([(0, 0), (69, 0), (69, 43), (0, 43)]), "D": poly([(0, 0), (51, 0), (51, 51), (0, 51)]), "E": poly([(0, 0), (0, 49), (61, 49), (61, 21)])}, of={"symmetry_lines": [">=", 1]})
P(S, "2021 9", "line_plot_make", data=["2 1/4", "1 1/2", "2", "2 3/4", "1 1/2", "3/4", "2 3/4", "1 1/4"])
P(S, "2021 10", "missing_addend", a=147, s=325)
P(S, "2021 11", "rule_pattern_term", start=2, rule="× 3", n=5)
P(S, "2021 12", "equiv_with_denominator", x="7/10", d=100)
P(S, "2021 13", "shapes_with_attributes", shapes={"A": poly(img([(98, 518), (57, 545), (147, 590)])), "B": poly(img([(238, 545), (311, 516), (430, 545)])),
  "C": poly(img([(58, 672), (83, 623), (108, 672)])), "D": poly(img([(243, 622), (329, 622), (285, 666)])), "E": poly(img([(58, 703), (82, 785), (166, 798)]))},
  of={"obtuse_angles": [">=", 1]})
P(S, "2021 14a", "clock_read", clock={"hour_hand_at": 7.08, "minute_hand_at": 1}, period="a.m.")
P(S, "2021 14b", "time_after", t="7:05 a.m.", d=["1 h", "15 min"], solution=[
    "7:05 + 1:15 = 8:20",
    "8:20 a.m.",
])
P(S, "2021 14c", "time_before", t="3:40", d="4 hours", solution=[
    "3:40 − 4 hours = 11:40",
])
P(S, "2021 14c sample 2", "time_before", t="3:40", d="4 hours", solution=[
    "4:00 − 4 hours = 12:00",
    "12:00 − 20 minutes = 11:40",
    "11:40 a.m.",
])
P(S, "2021 14d", "time_before", t="5:30", d="45 minutes", solution=[
    "5:30 − 45 minutes = 4:45",
])
P(S, "2021 15a", "part_plus_times", a=8, k=3)
P(S, "2021 15b", "packages_needed", k=5, n=32, note="n is the result of part a")
P(S, "2021 16a", "to_decimal", x="54/100")
P(S, "2021 16b", "nl_locate", x="0.62", line={"from": "0.5", "to": "0.7", "parts": 20})
P(S, "2021 17", "equiv_model_among", x="1 2/3", models=[M(6, 11, 2), M(6, 6, 2), M(9, 12, 2), M(12, 20, 2)])
P(S, "2021 18", "round_among", xs=[34124, 35021, 37826, 32788, 36249], u=10000, t=30000)
P(S, "2021 19", "angle_missing_part", whole=87, known=[64], n=1)
P(S, "2021 20", "frac_compare", x="3/6", y="4/12")
U(S, 2021, {21: "angle of a triangle on a protractor", 22: "two-digit by two-digit product", 23: "statement for a comparison equation",
            24: "compare fractions with different denominators; wholes of different size", 25: "expressions for a rectangle's perimeter",
            26: "statements about multiples; three factor pairs", 27: "compare two decimals to hundredths", 28: "equation for a comparison",
            29: "model equal to a hundredths fraction", 30: "multiplicative comparison", 31: "statements about patterns from a start and rule",
            32: "angle turning through part of a circle", 33: "four-digit times one-digit", 34: "sum of two mixed numbers",
            35: "right and obtuse triangles; figures with perpendicular sides", 36: "relationship between digits",
            37: "compare tenths and hundredths decimals", 38: "four-digit minus four-digit", 39: "four-digit divided by one-digit",
            40: "minutes in a time in hours with a fraction"})

# ============================================================= MCAS 2022
P(S, "2022 1", "models_sum", models=[M(8, 3), M(8, 2)])
P(S, "2022 2", "difference", a=3012, b=176)
P(S, "2022 3", "figure_parts_among", figure=drawing(points=dict(zip("PSRQ", img([(155, 45), (240, 45), (278, 103), (155, 103)]))),
  segments=[["P", "S"], ["S", "R"], ["R", "Q"], ["Q", "P"]]),
  candidates=[["segment", "P", "R"], ["segment", "P", "Q"], ["segment", "Q", "S"], ["angle", "S", "P", "Q"], ["angle", "S", "Q", "R"], ["angle", "Q", "S", "R"]])
P(S, "2022 4", "digit_ratio_among", m=9176, g=7, xs=[2473, 3724, 4327, 7432], r=10)
P(S, "2022 5", "dec_compare", x="0.29", y="0.8")
P(S, "2022 6", "symmetry_lines", figure=poly([(0, 0), (96, 0), (48, 48)], angle_labels={0: 45, 1: 45}, right=[2]))
for i, eq in enumerate(["36 ÷ p = 4", "s ÷ 7 = 5", "72 ÷ 12 = a"]):
    P(S, f"2022 7 {i+1}", "related_mult_fact", eq=eq)
P(S, "2022 8a", "rect_area_lw", l=8, w=4)
P(S, "2022 8b", "rect_side_from_area", A=35, side=5, solution=[
    "area = length × width, so the width is the area divided by the length",
    "35 ÷ 5 = 7",
    "width: 7",
])
P(S, "2022 8c", "perimeters_compare", r1=(8, 4), r2=(5, 7), note="r2's width is the result of part b", solution=[
    "8 + 4 + 8 + 4 = 24",
    "7 + 5 + 7 + 5 = 24",
    "the perimeters are equal",
])
P(S, "2022 8d", "rect_same_perimeter_less_area", r1=(5, 7), r2=(8, 4), solution=[
    "11 by 1: 11 + 1 + 11 + 1 = 24, the same perimeter",
    "11 × 1 = 11, less than 32",
])
P(S, "2022 9", "groups_total", k=4, x="2/5")
P(S, "2022 10", "full_groups_of_total", total="8 × 10", size=3)
P(S, "2022 11a 1", "convert", q=3, unit="min", to="s")
P(S, "2022 11a 2", "convert_compound", q="4 min 39 s", to="s")
P(S, "2022 11a 3", "convert_compound", q="10 min 17 s", to="s")
P(S, "2022 11b", "measure_order", xs=["120 in", "3 yd", "8 ft", "100 in"], order="ascending")
P(S, "2022 12", "product", a=4, b=700, known="4 × 7 = 28")
P(S, "2022 13", "protractor_read", rays=[(0, 180), (45, 135)])
P(S, "2022 14", "equiv_with_numerator", x="4/6", n=8)
P(S, "2022 15a", "pattern_term", start=2, step=2, n=4)
P(S, "2022 15b", "pattern_term", start=1, step=1, n=6, solution=[
    "step 1 has 1, step 2 has 2, step 3 has 3",
    "so step 6 has 6",
])
P(S, "2022 15b sample 2", "pattern_term", start=1, step=1, n=6, solution=[
    "one is added each step: 6 × 1 = 6",
])
P(S, "2022 15c", "pattern_term", start=2, step=2, n=9, solution=[
    "step 1 has 2, step 2 has 4",
    "9 × 2 = 18",
])
P(S, "2022 15d", "pattern_contains", start=2, step=2, v=64, solution=[
    "each term is 2 times its step number",
    "64 ÷ 2 = 32: step 32",
])
P(S, "2022 15d sample 2", "pattern_contains", start=2, step=2, v=64, solution=[
    "32 × 2 = 64: step 32",
])
P(S, "2022 15d squares", "pattern_term", start=1, step=1, n=32, note="step 32 is the result of the part before", solution=[
    "one is added each step: 32 × 1 = 32",
])
for u in [1000, 10000, 100000]:
    P(S, f"2022 16 {u}", "round", n=142839, u=u)
P(S, "2022 17", "equiv_pair_among", xs=["4/1", "40/1", "4/10", "4/100", "40/100"])
P(S, "2022 18", "shapes_with_attributes", shapes={"A": poly(img([(57, 67), (110, 67), (135, 125), (57, 125)])), "B": poly(img([(285, 67), (347, 67), (322, 108), (260, 108)])),
  "C": poly(img([(57, 157), (126, 157), (126, 225), (57, 225)])), "D": poly(img([(260, 182), (325, 157), (345, 207), (280, 232)])),
  "E": poly(img([(76, 265), (118, 265), (135, 326), (57, 326)]))}, of={"parallel_pairs": [">=", 1], "perpendicular_pairs": [">=", 1]})
P(S, "2022 19", "dec_equal_among", x="0.3", xs=["1/3", "1/30", "3/10", "3/100"])
P(S, "2022 20", "times_model_make", expr="4 × 1/3")
U(S, 2022, {21: "all obtuse angles in a figure", 22: "word, expanded and standard forms; compare; critique an estimate",
            23: "sum of two mixed numbers", 24: "statements for a multiplication equation", 25: "point on a decimal number line for a fraction",
            26: "add tenths and hundredths", 27: "comparisons of fractions with unlike denominators", 28: "figure with a given angle measure",
            29: "division with a remainder to interpret", 30: "equation for a comparison word problem", 31: "five-digit plus four-digit",
            32: "greatest decimal; compare; a decimal between two; the closest decimal", 33: "figure with three or more lines of symmetry",
            34: "unknown angle from two angles and the whole", 35: "fraction making a comparison true", 36: "composite numbers",
            37: "comparison problem and its equation", 38: "line plot for fraction data", 39: "express a larger metric unit as a smaller one in a word problem", 40: "name for an angle"})

# ============================================================= MCAS 2023
P(S, "2023 1", "times_as_many_find_small_array", rows=4, columns=6, k=2)
P(S, "2023 2", "pattern_contains", start=10, step=5, v=35)
P(S, "2023 3", "shapes_with_attributes", shapes={"A": poly([(0, 0), (78, 17), (0, 35)]), "B": drawing(curves=[arc(0, 0, 33, 0, 180)], segments=[[(-33, 0), (33, 0)]]),
  "C": poly(img([(77, 633), (128, 633), (108, 668), (57, 668)])), "D": {"circle": {"r": 33}}}, of={"symmetry_lines": [">", 1]})
P(S, "2023 4a", "frac_compare", x="7/8", y="5/6", solution=[
    "7/8 > 5/6",
    "in twenty-fourths: 21/24 > 20/24",
])
P(S, "2023 4a sample 2", "frac_compare", x="7/8", y="5/6", solution=[
    "7/8 > 5/6",
    "1/8 < 1/6",
    "7/8 is 1/8 short of a whole and 5/6 is 1/6 short, so 7/8 is nearer the whole",
])
P(S, "2023 4b", "frac_compare", x="5/6", y="1/2", solution=[
    "1/2 = 3/6",
    "5/6 > 3/6",
    "5/6 > 1/2",
])
P(S, "2023 4c", "same_fraction_different_wholes", x="5/6", wholes=["larger", "smaller"], solution=[
    "the fraction is the same, 5/6, but the larger whole is bigger",
    "so 5/6 of the larger whole is more: not the same amount",
])
P(S, "2023 4d", "frac_less_than", b="1/2", solution=[
    "1/2 = 3/6",
    "2/6 < 3/6",
    "so 2/6 < 1/2",
])
P(S, "2023 5", "count_angle_kind", shape=poly(img([(173, 35), (263, 95), (193, 95)])), kind="acute")
P(S, "2023 6", "nl_locate", x="91/100", line={"from": "0.8", "to": "1", "parts": 20})
P(S, "2023 7", "shapes_with_attributes", shapes={"A": poly(img([(75, 343), (170, 343), (150, 401), (57, 401)])), "B": poly(img([(244, 343), (323, 343), (323, 422), (244, 422)])),
  "C": poly(img([(97, 453), (138, 493), (138, 607), (56, 607), (56, 493)])), "D": poly(img([(290, 453), (333, 508), (290, 630), (246, 508)]))},
  of={"sides": 4, "perpendicular_pairs": [">=", 1]})
P(S, "2023 8", "data_sum_greatest", plot={"1/4": 3, "2/4": 4, "3/4": 2, "1": 1}, k=3)
P(S, "2023 9", "difference", a=372068, b=8329)
P(S, "2023 10", "turn_fraction_angle", f="1/3")
P(S, "2023 11", "comparison_sets_true", sets=[["0.54 > 0.65", "0.6 < 0.52", "0.76 > 0.78"], ["0.54 > 0.52", "0.6 < 0.78", "0.76 > 0.65"],
                                              ["0.54 > 0.52", "0.6 < 0.65", "0.76 > 0.78"], ["0.54 > 0.78", "0.6 < 0.52", "0.76 > 0.65"]])
P(S, "2023 12", "angle_whole_from_parts", parts=[41, 54, 29])
P(S, "2023 13a", "groups_total", k=5, x=19, solution=[
    "19 × 5 = 95",
])
P(S, "2023 13b", "groups_total", k=48, x=95, note="x is the result of part a", solution=[
    "95 × 48 = 4,560",
])
P(S, "2023 13c", "groups_total", k=7, x=4560, note="x is the result of part b", solution=[
    "4,560 × 7 = 31,920",
])
P(S, "2023 14", "convert", q=5, unit="kg", to="g")
P(S, "2023 15", "rect_perimeter", l=4, w=5)
for u in [100, 1000, 10000]:
    P(S, f"2023 16 {u}", "round", n=44285, u=u)
P(S, "2023 17", "divides_among", k=7, ns=[62, 84, 93, 97])
P(S, "2023 18a", "comparison_to_equation", a=14, k=7, b=2)
P(S, "2023 18b", "equation_to_comparison", eq="30 = 6 × 5")
P(S, "2023 19", "take_away_model", whole=1, parts=["2/8", "1/8"])
P(S, "2023 20", "groups_total", k=8, x="3/4")
U(S, 2023, {21: "obtuse angle among pictures", 22: "four-digit divided by one-digit", 23: "model equal to a hundredths fraction",
            24: "angles on a protractor", 25: "compare two decimals to hundredths", 26: "addition expressions equal to a mixed-number sum",
            27: "multi-step: add, multiply, divide; write and solve an equation", 28: "expression equal to a fraction times a whole number",
            29: "expanded form to words; compare word form with standard form", 30: "statement for a comparison equation",
            31: "equal fraction from a picture", 32: "shapes with right angles", 33: "relationship between digits",
            34: "hundredths fraction as a decimal", 35: "measure to the nearest centimeter; multiply, add and convert meters to centimeters",
            36: "name for a definition", 37: "fraction equal to a hundredths fraction", 38: "order four six-digit numbers",
            39: "factor pairs of a two-digit number", 40: "tenths and hundredths models as an addition expression"})

# ============================================================= MCAS 2024: no items released (descriptions of the computer-based form only)
U(S, 2024, {1: "decimal equal to a hundredths fraction", 2: "equation for a comparison statement", 3: "four-digit divided by one-digit with remainder",
            4: "unknown angle from two angles and the whole", 5: "missing addends with tenths and hundredths", 6: "difference of like fractions shown by models",
            7: "word, expanded and standard forms; compare; critique an estimate", 8: "four-digit and one-digit factors of a product",
            9: "five-digit number rounding to a given ten thousand", 10: "every name for a shape", 11: "whole number times a fraction less than one",
            12: "rectangle area and perimeter; width from area; same area, different perimeter", 13: "line plot for fraction and mixed-number data",
            14: "figure with a line of symmetry", 15: "model of an equal fraction with a given denominator", 16: "four-digit minus four-digit",
            17: "figure with an obtuse angle and perpendicular sides; parallel sides", 18: "liters to milliliters", 19: "features of patterns from start and rule",
            20: "angle of 180 degrees", 21: "right triangle", 22: "model of an equal fraction", 23: "figures with more than one line of symmetry",
            24: "comparison word problems and equations", 25: "compare two models with different denominators", 26: "angle on a protractor",
            27: "add and subtract fractions from a line plot", 28: "greatest decimal; compare; between; closest", 29: "plot a decimal on a zoomed number line",
            30: "factors of a number", 31: "true comparison of unlike fractions", 32: "multi-step multiply and divide", 33: "five-digit plus six-digit",
            34: "add and subtract mixed numbers", 35: "feature of a shape pattern", 36: "four-digit divided by one-digit", 37: "convert larger to smaller unit; add and multiply",
            38: "relationships between digit values", 39: "expression equal to a whole number times a fraction", 40: "multi-step addition and estimation"})

# ============================================================= MCAS 2025
P(S, "2025 1", "frac_among_range", xs=["4/2", "10/4", "3/5", "21/6"], above="5/2")
P(S, "2025 2", "primes_among", xs=[4, 7, 18, 25, 43])
P(S, "2025 3a", "frac_sum", xs=["5/8", "1/8"])
P(S, "2025 3b", "take_away_many", x="1", ys=["5/8", "1/8"], solution=[
    "1/8 + 5/8 = 6/8",
    "8/8 − 6/8 = 2/8",
])
P(S, "2025 3c", "expr_compare", left="3/4 + 1/6", right="4/10", solution=[
    "3/4 × 6/6 = 18/24",
    "1/6 × 4/4 = 4/24",
    "18/24 + 4/24 = 22/24",
    "22/24 is not 4/10: not equal",
])
P(S, "2025 3c sample 2", "expr_compare", left="3/4 + 1/6", right="4/10", solution=[
    "3/4 alone is greater than 4/10, and adding to it cannot give 4/10: not equal",
])
P(S, "2025 3d", "frac_difference", x="6 1/8", y="2 3/8", solution=[
    "6 1/8 = 5 9/8 (one whole renamed as 8/8)",
    "9/8 − 3/8 = 6/8",
    "5 − 2 = 3",
    "3 6/8",
])
P(S, "2025 4", "rect_perimeter", l=15, w=12)
P(S, "2025 5", "shapes_with_attributes", shapes={"A": poly(img([(55, 253), (90, 232), (90, 292), (55, 292)])), "B": poly(img([(248, 240), (280, 232), (278, 290), (258, 290)])),
  "C": poly(img([(55, 322), (97, 322), (110, 352), (55, 378)])), "D": poly(img([(248, 322), (280, 338), (280, 370), (248, 358)])),
  "E": poly(img([(75, 413), (103, 413), (123, 462), (55, 462)]))}, of={"parallel_pairs": [">=", 1]})
P(S, "2025 6", "round", n=231198, u=1000)
P(S, "2025 7a", "forms_match_among", pairs=[("(6 × 10,000) + (3 × 100) + (8 × 10) + (1 × 1)", "sixty thousand, three hundred eighty-one"),
                                            ("(6 × 10,000) + (3 × 100) + (8 × 10) + (1 × 1)", "sixty-three thousand, eight hundred one"),
                                            ("60,000 + 3,000 + 800 + 1", "six thousand, three hundred eighty-one"),
                                            ("60,000 + 3,000 + 800 + 1", "sixty-three thousand, eight hundred one"),
                                            ("(6 × 1,000) + (3 × 100) + (8 × 10) + (1 × 1)", "six thousand, three hundred eighty-one"),
                                            ("(6 × 1,000) + (3 × 100) + (8 × 10) + (1 × 1)", "sixty thousand, three hundred eighty-one")])
for i, w in enumerate(["thirteen thousand, eight hundred thirty-one", "thirteen thousand, seven", "thirteen thousand, one hundred six"]):
    P(S, f"2025 7b {i+1}", "words_compare", words=w, n=13084)
P(S, "2025 8", "equations_for_relation_among", relation={"a": 36, "k": 4, "b": "y"}, eqs=["36 ÷ 4 = y", "4 × y = 36", "y ÷ 4 = 36", "36 × y = 4", "36 ÷ y = 4"])
P(S, "2025 9", "turn_fraction_angle", f="1/4")
P(S, "2025 10", "symmetry_lines_among", figures={"A": drawing(polygon=[(0, 10), (8, 18), (24, 18), (32, 10), (16, 0)], line=[(16, -6), (16, 24)]),
  "B": drawing(polygon=[(0, 0), (40, 0), (0, 75)], line=[(-30, 37), (70, 37)]), "C": drawing(polygon=[(0, 0), (70, 0), (55, 22), (15, 22)], line=[(-10, 11), (80, 11)]),
  "D": drawing(polygon=[(0, 11), (30, 22), (92, 11), (30, 0)], line=[(30, -10), (30, 32)]), "E": drawing(polygon=[(0, 12), (12, 24), (80, 24), (92, 12), (80, 0), (12, 0)], line=[(-8, 12), (100, 12)])})
P(S, "2025 11", "groups_total", k=5, x="3/4")
P(S, "2025 12", "difference", a=70368, b=2419)
P(S, "2025 13", "model_decimal_less", model={"grid": 100, "shaded": 9})
P(S, "2025 14a", "scale_read", labels={5: 5, 10: 10, 15: 15, 20: 20}, marks_every=1, unit="L", level=13)
P(S, "2025 14b", "convert", q=2, unit="L", to="mL", solution=[
    "1 L = 1,000 mL",
    "1,000 × 2 = 2,000 mL",
])
P(S, "2025 14c", "convert_compound", q="3 h 45 min", to="min", solution=[
    "1 h = 60 min",
    "60 × 3 = 180",
    "180 + 45 = 225 min",
])
P(S, "2025 14d", "measure_between", a="8 kg", b="7,900 g", unit="g", solution=[
    "8 kg = 8,000 g",
    "7,950 g: 7,900, 7,950, 8,000 go up in steps of 50",
])
P(S, "2025 15 PLM", "protractor_read", rays=[(180, 0), (110, 70)])
P(S, "2025 15 KLP", "protractor_read", rays=[(180, 0), (35, 145)])
P(S, "2025 16", "common_factor_among", ns=[64], candidates=[6, 8, 16, 24, 64, 128])
P(S, "2025 17", "dec_equal_among", x="0.49", xs=["49/1", "4/9", "49/10", "49/100"])
P(S, "2025 18", "quotient", a=4527, b=3)
P(S, "2025 19", "pattern_next_from_terms", terms=[234, 225, 216, 207])
for i, (a, b, c) in enumerate([(257, 5, 1235), (384, 9, 3456), (601, 7, 4207)]):
    P(S, f"2025 20 {i+1}", "expr_compare", left=f"{a} × {b}", right=str(c))
U(S, 2025, {21: "fractions with denominators 10 and 100", 22: "missing addend: three-digit addend, four-digit sum", 23: "equation for an unknown angle",
            24: "next shape in a pattern", 25: "two-digit by two-digit product", 26: "compare tenths and hundredths decimals",
            27: "division equations by place value", 28: "expression equal to a sum of tenths and hundredths", 29: "multi-step: add, multiply, divide; write an equation",
            30: "model of a whole number times a unit fraction", 31: "add fractions from a dot plot", 32: "statements for a multiplication equation",
            33: "classify figures by sides and angles; justify a name", 34: "equation for a comparison word problem", 35: "six-digit numbers rounding to a hundred thousand",
            36: "mixed numbers between two mixed numbers", 37: "weight word problem", 38: "model of an equal fraction; equal fractions greater than 1",
            39: "equation for adding like fractions past one", 40: "part of a circle an angle turns through"})

# ============================================================= MCAS 2026
P(S, "2026 1", "line_plot_make", data={"1 1/2": 2, "1 3/4": 1, "2": 4, "2 1/2": 3})
P(S, "2026 2", "shape_kind_from_attributes", attributes={"right_angles": 0, "parallel_pairs": 1}, kinds=["rectangle", "rhombus", "square", "trapezoid"])
P(S, "2026 3", "models_as_hundredths_sum", tenths=4, hundredths=8)
P(S, "2026 4", "expr_among_equal", x="1 7/8", exprs=["1 + 3/8 + 3/8", "1 + 4/8 + 3/8", "1 + 8/8 + 3/8", "1/8 + 6/8 + 1/8", "2/8 + 6/8 + 1/8", "8/8 + 6/8 + 1/8"])
P(S, "2026 5ab", "times_as_many", a=3, k=7, solution=[
    "7 × 3 = g",
    "g = 21",
])
P(S, "2026 5c", "times_as_many_find_k", a=4, b=36, solution=[
    "4 × 9 = 36",
    "9 times as many",
])
P(S, "2026 5c sample 2", "times_as_many_find_k", a=4, b=36, solution=[
    "count by 4s up to 36",
    "9 numbers counted: 9 times as many",
])
P(S, "2026 5d", "times_as_many", a=11, k=5, solution=[
    "5 × 11 = 55",
])
P(S, "2026 6", "nl_locate", x="5/3", line={"from": "0", "to": "2", "parts": 12})
P(S, "2026 7", "angle_whole_from_parts", parts=[87, 38, 17])
P(S, "2026 8", "expr_among_equal", x="9 × 5/12", exprs=["5 × 1/12", "5 × 9/12", "9 × 1/12", "45 × 1/12", "45 × 5/12"])
P(S, "2026 9a", "pattern_term", start=4, step=4, n=5)
P(S, "2026 9b", "pattern_term", start=4, step=4, n=9)
P(S, "2026 10", "angles_of_kind_among", figure=drawing(points=dict(zip("ABCDEFGH", img([(140, 57), (262, 40), (330, 145), (240, 145), (250, 112), (196, 124), (207, 145), (140, 145)]))),
  polygon_names="ABCDEFGH"), angles=["BAH", "ABC", "BCD", "AHG"], kind="right")
for i, (x, y) in enumerate([("1.32", "1.23"), ("2.33", "2.3"), ("4.03", "4.03"), ("5.89", "5.99"), ("7.92", "7.98"), ("8.9", "8.09")]):
    P(S, f"2026 11 {i+1}", "dec_compare", x=x, y=y)
P(S, "2026 12a", "digits_number_rounding", digits=[2, 8, 4, 0], u=1000, t=4000, which="any")
P(S, "2026 12b", "digits_number_rounding", digits=[9, 3, 8, 5], u=1000, t=4000, which="greatest")
P(S, "2026 12c", "digits_number_rounding", digits=[5, 9, 3, 4], u=100, t=3500, which="least", solution=[
    "the only numbers from these digits that round to 3,500 are 3,459 and 3,549",
    "3,459 < 3,549",
    "least: 3,459",
])
P(S, "2026 12d", "digits_number_rounding", digits=list(range(10)), u=100, t=9700, which="any", choose=4, solution=[
    "9,687",
    "it is more than 9,649 and less than 9,750, so it rounds to 9,700",
])
P(S, "2026 12d sample 2", "digits_number_rounding", digits=list(range(10)), u=100, t=9700, which="any", choose=4, solution=[
    "9,687",
    "the tens digit, 8, is more than 5, so it rounds up to 9,700",
])
P(S, "2026 13", "measure_order", xs=["7 m", "7 km", "7 mm", "7 cm"], order="ascending")
P(S, "2026 14", "sum", a=68713, b=4529)
P(S, "2026 15", "protractor_read", rays=[(0, 180), (22, 158)])
HALF_RING = arc(0, 0, 40, 180, 360) + arc(0, 0, 24, 360, 180)
P(S, "2026 16", "shapes_with_attributes", shapes={"A": poly([(0, 10), (50, 10), (50, 0), (80, 25), (50, 50), (50, 40), (0, 40)]), "B": poly([(0, 0), (0, 39), (84, 39), (84, 24)]),
  "C": poly([(0, 20), (15, 40), (65, 40), (80, 20), (65, 0), (15, 0)]), "D": drawing(curves=[HALF_RING + [HALF_RING[0]]])}, of={"symmetry_lines": 2})
P(S, "2026 17", "quotient_remainder", a=1327, b=3)
P(S, "2026 18", "frac_difference", x="8 2/4", y="2 3/4")
P(S, "2026 19", "missing_tenths_numerator", a=19, s=39)
P(S, "2026 20", "groups_total", k=4, x="2/3")
U(S, 2026, {21: "rectangle area and its units", 22: "angle of a number of one-degree angles", 23: "digit worth 10 times a digit in a given number",
            24: "fractions from models; compare unlike fractions", 25: "subtract then divide; interpret a remainder", 26: "shapes with parallel and perpendicular sides",
            27: "six-digit minus four-digit", 28: "figure with a line of symmetry", 29: "order four six-digit numbers", 30: "three-digit divided by one-digit",
            31: "expression for a four-digit times one-digit product", 32: "multi-step multiply and add", 33: "feature of a pattern from start and rule",
            34: "model of an equal fraction", 35: "measure to the nearest centimeter; multiply, add, convert meters to centimeters",
            36: "plotted point for a decimal", 37: "prime numbers", 38: "add and subtract mixed numbers", 39: "figure with only obtuse angles",
            40: "statement for a comparison equation"})

# ============================================================= NYSTP 2023
S = "NYSTP"
P(S, "2023 1", "from_expanded", terms=[700000, 5000, 200, 10, 9])
P(S, "2023 2", "times_as_many", a=8, k=2)
P(S, "2023 5", "product", a=432, b=6)
P(S, "2023 6", "shape_angle_classify", shape="acute_triangle")
P(S, "2023 9", "measure_with_ruler", length="4 1/4", unit="in", marks="1/4")
P(S, "2023 10", "to_mixed", x="13/3")
P(S, "2023 13", "data_range", plot={"5": 3, "6": 2, "6 1/2": 4, "7 1/2": 1})
P(S, "2023 17", "pattern_rule_from_terms", terms=[64, 32, 16, 8])
P(S, "2023 19", "times_missing_whole", x="3/6", p="15 × 1/6")
P(S, "2023 20", "times_as_many_find_small", b=20, k=5)
P(S, "2023 23", "shapes_with_attributes", shapes={"A": poly([(0, 0), (112, 0), (112, 71), (0, 71)]), "B": poly(regular(6, 30, 0)), "C": poly(regular(5, 30, 90)),
  "D": poly([(0, 0), (80, 0), (80, 80), (0, 80)])}, of={"symmetry_lines": 2})
P(S, "2023 25", "angle_of_measure_among", angles={"A": 6, "B": 90, "C": 120, "D": 60}, d=60)
P(S, "2023 29", "model_equiv_among", model=M(4, 2), xs=["4/2", "2/1", "1/2", "1/4"])
P(S, "2023 30", "quotient_remainder", a=7225, b=6)
P(S, "2023 31", "symmetry_lines_among", figures={"A": drawing(polygon=img([(62, 68), (138, 45), (138, 87)]), line=img([(92, 94), (147, 38)])),
  "B": drawing(polygon=[(63, -155), (118, -155), (90.5, -107.4)], line=[(60, -120), (135, -165)]),
  "C": drawing(polygon=img([(255, 98), (328, 25), (328, 98)]), line=img([(255, 63), (345, 63)])),
  "D": drawing(polygon=img([(255, 152), (378, 110), (360, 152)]), line=img([(323, 115), (367, 162)]))})
for i, (x, y) in enumerate([("1/4", "2/8"), ("1/3", "3/6"), ("3/6", "5/8"), ("2/3", "4/6")]):
    P(S, f"2023 32 {'ABCD'[i]}", "frac_compare", x=x, y=y)
for k in ("acute", "obtuse"):
    P(S, f"2023 33 {k}", "count_angle_kind", shape=poly(img([(75, 375), (152, 300), (152, 375)])), kind=k)
P(S, "2023 33 parallel", "has_parallel", shape=poly(img([(75, 375), (152, 300), (152, 375)])))
P(S, "2023 33 perpendicular", "has_perpendicular", shape=poly(img([(75, 375), (152, 300), (152, 375)])))
P(S, "2023 34", "equations_for_groups_among", k=3, x=12, equations=["12 × n = 3", "3 × 12 = n", "3 ÷ n = 12", "12 ÷ 3 = n"])
P(S, "2023 35", "product", a=24, b=11)
P(S, "2023 36", "frac_sum", xs=["1 3/4", "3/4"], solution=[
    "model: a whole fully shaded and a whole with 3 of its 4 parts shaded, plus a whole with 3 of its 4 parts shaded",
    "together: 2 2/4",
])
P(S, "2023 37", "round", n=88678, u=1000)
P(S, "2023 38", "angles_fill_turn", d=1)
P(S, "2023 39", "shapes_of_kind", shapes={"A": poly(img([(40, 518), (78, 500), (116, 518), (78, 536)])), "B": poly(img([(130, 536), (152, 500), (213, 500), (191, 536)])),
  "C": poly(img([(228, 500), (267, 500), (267, 536), (228, 536)])), "D": poly(img([(283, 500), (318, 500), (352, 536), (283, 536)])),
  "E": poly(img([(362, 500), (420, 500), (420, 536), (362, 536)]))}, of="rectangle", solution=[
    "C and E each have 4 right angles (4 angles of 90°)",
    "so C and E are rectangles",
])
C(S, "2023 39 explain", "an explanation")
P(S, "2023 40 area A", "rect_area_lw", l=8, w=5, solution=[
    "8 × 5 = 40",
])
P(S, "2023 40 area B", "rect_area_lw", l=10, w=4, solution=[
    "10 × 4 = 40",
])
P(S, "2023 40 perimeters", "perimeters_compare", r1=(8, 5), r2=(10, 4), solution=[
    "8 + 5 + 8 + 5 = 26",
    "10 + 4 + 10 + 4 = 28",
    "26 and 28: the perimeters differ",
])
P(S, "2023 40 perimeters sample 2", "perimeters_compare", r1=(8, 5), r2=(10, 4), solution=[
    "2 × (8 + 5) = 26",
    "2 × (10 + 4) = 28",
    "28 − 26 = 2: the perimeters differ",
])
P(S, "2023 40 perimeters sample 3", "perimeters_compare", r1=(8, 5), r2=(10, 4), solution=[
    "20 + 8 = 28",
    "16 + 10 = 26",
    "28 and 26: the perimeters differ",
])
P(S, "2023 41", "frac_missing_addend", a="2/12 + 7/12", s="1", solution=[
    "2/12 + 7/12 = 9/12",
    "9/12 + 3/12 = 12/12",
    "3/12",
])
P(S, "2023 41 sample 2", "frac_missing_addend", a="2/12 + 7/12", s="1", solution=[
    "9/12 + 1/12 + 1/12 + 1/12 = 12/12",
    "3/12",
])
P(S, "2023 42", "times_as_many_find_small", b=36, k=4, solution=[
    "36 ÷ 4 = 9",
])
P(S, "2023 42 sample 2", "times_as_many_find_small", b=36, k=4, solution=[
    "4 × 9 = 36",
    "9",
])
P(S, "2023 42 sample 3", "times_as_many_find_small", b=36, k=4, solution=[
    "tape diagram: 4 equal units n make 36; the other amount is 1 unit n",
    "4 × 9 = 36",
    "n = 9",
])
P(S, "2023 42 sample 4", "times_as_many_find_small", b=36, k=4, solution=[
    "count by 4s: 4, 8, 12, 16, 20, 24, 28, 32, 36",
    "9 fours make 36",
    "36 ÷ 4 = 9",
])
P(S, "2023 43", "count_affordable", money=110, price=9, solution=[
    "110 ÷ 9 = 12 r 2",
    "12",
])
P(S, "2023 43 sample 2", "count_affordable", money=110, price=9, solution=[
    "9 × 12 = 108",
    "9 × 13 = 117",
    "12",
])
P(S, "2023 43 sample 3", "count_affordable", money=110, price=9, solution=[
    "count by 9s: 9, 18, 27, 36, 45, 54, 63, 72, 81, 90, 99, 108, 117",
    "108 is the 12th: 12",
])
P(S, "2023 43 sample 4", "count_affordable", money=110, price=9, solution=[
    "110 − 9 = 101",
    "101 − 9 = 92",
    "92 − 9 = 83",
    "83 − 9 = 74",
    "74 − 9 = 65",
    "65 − 9 = 56",
    "56 − 9 = 47",
    "47 − 9 = 38",
    "38 − 9 = 29",
    "29 − 9 = 20",
    "20 − 9 = 11",
    "11 − 9 = 2",
    "9 taken away 12 times: 12",
])
P(S, "2023 44", "left_after_groups", start=4, k=9, x="1/4", solution=[
    "9 × 1/4 = 2 1/4",
    "4 − 2 1/4 = 1 3/4",
])
P(S, "2023 44 sample 2", "left_after_groups", start=4, k=9, x="1/4", solution=[
    "16/4 − 9/4 = 7/4",
])

# ============================================================= NYSTP 2024
P(S, "2024 1", "times_as_many", a=9, k=3)
P(S, "2024 2", "equiv_with_numerator", x="3/4", n=9)
P(S, "2024 7", "angle_missing_part", whole=180, known=[70], n=1)
CROSS = drawing(points={"A": (-3, 0), "B": (3, 0), "C": (0, 3), "D": (0, -3), "E": (-2, 2), "F": (2, -2)}, lines=[["A", "B"], ["C", "D"], ["E", "F"]])
P(S, "2024 10 AB-CD", "lines_relation", figure=CROSS, lines=["AB", "CD"])
P(S, "2024 10 EF-CD", "lines_relation", figure=CROSS, lines=["EF", "CD"])
P(S, "2024 11", "frac_missing_addend", a="4/12", s="1")
P(S, "2024 12", "round_among", xs=[16129, 16921, 17538, 17853], u=1000, t=17000)
P(S, "2024 15", "groups_total", k=7, x="8/10")
P(S, "2024 16", "quotient", a=102, b=6)
P(S, "2024 22", "frac_difference", x="4 1/4", y="2 2/4")
P(S, "2024 23", "units_in", n=1000, u=100)
for k, (a, b) in {"A": ("5 × 3/4", "15/20"), "B": ("4 × 2/5", "8 × 1/5"), "C": ("3 × 5/6", "15/6"), "D": ("2 × 4/8", "8 × 1/8")}.items():
    P(S, f"2024 24 {k}", "frac_expr_greater", a=a, b=b)
P(S, "2024 26", "shapes_of_kind", shapes={"A": poly(img([(62, 302), (130, 302), (162, 352), (62, 352)])), "B": poly(img([(62, 372), (110, 372), (110, 420), (62, 420)])),
  "C": poly(img([(255, 302), (300, 302), (330, 350), (285, 350)])), "D": poly(img([(275, 372), (325, 372), (350, 418), (255, 418)]))}, of="rectangle")
P(S, "2024 29", "product", a=3, b=2470)
P(S, "2024 30", "square_side_from_perimeter", p=120)
P(S, "2024 31", "symmetry_lines", figure=poly(regular(6, 30, 0)))
P(S, "2024 32", "per_each_total", n=80, each=[3, 2])
for k, (x, y) in {"A": ("1/3", "3/4"), "B": ("4/5", "1/3"), "D": ("3/4", "4/5")}.items():
    P(S, f"2024 33 {k}", "frac_compare", x=x, y=y)
P(S, "2024 34", "area_model_read", side=[30, 5], parts=[40, 3])
P(S, "2024 35", "expr_among_equal", x="2 4/6", exprs=["1 + 1 + 2/3 + 2/3", "6/6 + 6/6 + 2/6 + 1/6 + 1/6", "1 + 1 + 3/3 + 1/3", "6/6 + 6/6 + 1/6 + 1/6 + 1/6"])
P(S, "2024 36", "angle_measure_drawn", d=73)
P(S, "2024 37", "factors", n=21)
P(S, "2024 38", "shape_cut_kind", shape=drawing(polygon=[(0, 0), (1, 0), (1, 1), (0, 1)], segments=[[(0, 0), (1, 1)]]))
P(S, "2024 39", "count_affordable", money=170, price=9, solution=[
    "170 ÷ 9 = 18 r 8",
    "the 8 left is less than 9, not enough for one more",
    "18",
])
for n in (4699, 4780):
    P(S, f"2024 40 {n}", "expanded", n=n)
P(S, "2024 40 compare", "whole_compare", a=4699, b=4780, solution=[
    "4,699 = 4,000 + 600 + 90 + 9 and 4,780 = 4,000 + 700 + 80 + 0",
    "the thousands are the same; 700 > 600",
    "4,699 < 4,780",
])
C(S, "2024 40 explain", "an explanation")
P(S, "2024 41", "data_total", plot={"3/4": 1, "1 2/4": 2, "2": 1}, solution=[
    "3/4 + 1 2/4 + 1 2/4 + 2",
    "= 3/4 + 6/4 + 6/4 + 8/4",
    "= 23/4",
    "= 5 3/4",
])
P(S, "2024 41 sample 2", "data_total", plot={"3/4": 1, "1 2/4": 2, "2": 1}, solution=[
    "wholes: 2 + 1 + 1 = 4",
    "fractions: 3/4 + 1/2 + 1/2 = 1 3/4",
    "4 + 1 3/4 = 5 3/4",
])
P(S, "2024 41 sample 3", "data_total", plot={"3/4": 1, "1 2/4": 2, "2": 1}, solution=[
    "1 1/2 + 1 1/2 = 3",
    "3 + 2 = 5",
    "5 + 3/4 = 5 3/4",
])
P(S, "2024 42 A value", "whole_times_frac", k=2, x="1/4", order="x × k", solution=[
    "1/4 × 2 = 2/4",
])
P(S, "2024 42 A value sample 2", "whole_times_frac", k=2, x="1/4", order="x × k", solution=[
    "1/4 + 1/4 = 2/4 = 1/2",
])
P(S, "2024 42 A vs 1", "frac_vs_benchmark", x="1/4 × 2", b=1, solution=[
    "1/4 × 2 = 2/4 = 1/2",
    "1/2 < 1",
])
P(S, "2024 42 B value", "whole_times_frac", k=5, x="1/2", order="x × k", solution=[
    "1/2 × 5 = 5/2",
])
P(S, "2024 42 B value sample 2", "whole_times_frac", k=5, x="1/2", order="x × k", solution=[
    "1/2 + 1/2 + 1/2 + 1/2 + 1/2 = 5/2",
])
P(S, "2024 42 B vs 1", "frac_vs_benchmark", x="1/2 × 5", b=1, solution=[
    "1/2 × 5 = 5/2 = 2 1/2",
    "2 1/2 > 1",
])
P(S, "2024 42 B vs 1 sample 2", "frac_vs_benchmark", x="1/2 × 5", b=1, solution=[
    "1/2 + 1/2 + 1/2 + 1/2 + 1/2 = 5/2",
    "2/2 = 1, so 5/2 > 1",
])
P(S, "2024 43", "side_pair_describe", shape=drawing(points=dict(zip("ADCB", img([(207, 645), (287, 645), (255, 712), (175, 712)]))), polygon_names="ABCD"), solution=[
    "AD is parallel to BC (or AB to DC)",
    "extended, the two lines would never meet",
])
C(S, "2024 43 explain", "an explanation")
P(S, "2024 44", "containers_needed", a=11, b=12, k=9, solution=[
    "11 × 12 = 132",
    "132 ÷ 9 = 14 r 6",
    "the 6 left over still need one: 15",
])
P(S, "2024 44 sample 2", "containers_needed", a=11, b=12, k=9, solution=[
    "132 drawn as squares, counted",
    "count by 9s: 9, 18, 27, 36, 45, 54, 63, 72, 81, 90, 99, 108, 117, 126, 135",
    "132 is not reached exactly, so 14 is not enough: 15",
])

# ============================================================= NYSTP 2025
P(S, "2025 2", "expr_among_equal", x="28/6", exprs=["14 × 1/2", "14 × 1/6", "28 × 1/2", "28 × 1/6"])
P(S, "2025 5", "product", a=542, b=9)
P(S, "2025 13", "expr_among_equal", x="13/10", exprs=["8/5 + 5/5", "8/5 + 2/5 + 3/10", "8/10 + 5/5", "8/10 + 2/10 + 3/10"])
P(S, "2025 14", "round_among", xs=[213690, 224830, 227310, 230150], u=10000, t=220000)
P(S, "2025 17", "equations_for_steps_among", situation={"groups": 4, "size": 12, "shared_among": 3, "unknown": "c"},
  sets=[["12 + 4 = 16", "16 × 3 = c"], ["12 × 4 = 48", "48 × 3 = c"], ["12 + 4 = 16", "16 ÷ 3 = c"], ["12 × 4 = 48", "48 ÷ 3 = c"]])
P(S, "2025 18", "expr_among_equal", x="8 × 3/5", exprs=["11 × 1/5", "11 × 3/5", "24 × 1/5", "24 × 3/5"])
P(S, "2025 19", "digit_ratio_among", m=27325, g=7, xs=[95724, 87615, 74538, 62479], r=10)
P(S, "2025 22", "rect_side_from_area", area=24, side=6)
for k, (x, y) in {"A": ("1/3", "4/6"), "B": ("2/5", "4/10"), "C": ("3/4", "7/8"), "D": ("5/10", "3/6")}.items():
    P(S, f"2025 24 {k}", "frac_compare", x=x, y=y)
P(S, "2025 25", "equations_for_relation_among", relation={"a": 6, "k": 2, "b": "f"}, eqs=["6 ÷ 2 = f", "6 − 2 = f", "6 + 2 = f", "6 × 2 = f"])
P(S, "2025 27", "frac_missing_addend", a="3 2/4", s="4 1/4")
P(S, "2025 28", "quotient_remainder", a=4523, b=4)
P(S, "2025 29", "numbers_meeting_among", xs=[16, 18, 32, 48], multiple_of=8, factor=3)
P(S, "2025 30", "equiv_with_denominator", x="3/4", d=12)
P(S, "2025 31", "shapes_of_kind", shapes={"A": poly(img([(76, 928), (118, 928), (118, 968), (76, 968)])), "B": poly(img([(180, 908), (202, 930), (180, 953), (158, 930)])),
  "C": poly(img([(243, 885), (287, 885), (287, 968), (243, 968)])), "D": poly(img([(325, 928), (400, 928), (383, 968), (307, 968)]))}, of="rectangle")
P(S, "2025 32", "product", a=87, b=36)
P(S, "2025 33", "rects_same_area_other_perimeter_among", r=(4, 3), rects={"A": (5, 2), "B": (12, 1), "C": (6, 3), "D": (7, 2)})
P(S, "2025 34", "quotient", a=570, b=6)
P(S, "2025 35", "comparison_totals_more", amounts=[126, 174], times=[2, 3])
P(S, "2025 36", "is_angle", figure=drawing(rays=[img([(302, 1245), (178, 1173)]), img([(302, 1245), (157, 1245)])]))
P(S, "2025 37", "comparison_to_equation", a=36, k=4, b=9)
P(S, "2025 38", "triangle_kind_by_angles", angles=[36, 72, 72])
P(S, "2025 39 3/5 vs 1/2", "frac_vs_benchmark", x="3/5", b="1/2", solution=[
    "1/2 = 3/6",
    "a sixth is smaller than a fifth, so 3/5 > 3/6",
    "3/5 > 1/2",
])
P(S, "2025 39 3/5 vs 1/2 sample 2", "frac_vs_benchmark", x="3/5", b="1/2", solution=[
    "1/2 = 5/10 and 3/5 = 6/10",
    "5/10 < 6/10, so 3/5 > 1/2",
])
P(S, "2025 39 4/10 vs 1/2", "frac_vs_benchmark", x="4/10", b="1/2", solution=[
    "1/2 = 5/10",
    "4/10 < 5/10, so 4/10 < 1/2",
])
P(S, "2025 39 compare", "frac_compare", x="3/5", y="4/10", solution=[
    "3/5 > 1/2 and 4/10 < 1/2",
    "3/5 > 4/10",
])
P(S, "2025 39 compare sample 2", "frac_compare", x="3/5", y="4/10", solution=[
    "number lines in fifths and in tenths, with 1/2 marked across both",
    "3/5 is past 1/2 and 4/10 is before it",
    "3/5 > 4/10",
])
P(S, "2025 40", "from_unit_counts", counts={1000: 4, 10: 30}, solution=[
    "4 thousands = 4,000",
    "30 tens = 300",
    "together: 4 in the thousands, 3 in the hundreds, 0 in the tens, 0 in the ones: 4,300",
])
P(S, "2025 40 sample 2", "from_unit_counts", counts={1000: 4, 10: 30}, solution=[
    "10 tens make 1 hundred, so 30 ÷ 10 = 3 hundreds",
    "3 × 100 = 300",
    "4 thousands = 4,000: 4,300",
])
P(S, "2025 40 sample 3", "from_unit_counts", counts={1000: 4, 10: 30}, solution=[
    "4 × 1,000 = 4,000",
    "30 × 10 = 300",
    "4,000 + 300 = 4,300",
])
P(S, "2025 41", "symmetry_lines_of_kind", shape="square", solution=[
    "folded top to bottom, the halves match",
    "folded left to right, the halves match",
    "folded along each diagonal, corner to corner, the halves match",
    "4 lines of symmetry",
])
C(S, "2025 41 explain", "an explanation")
P(S, "2025 42", "pattern_term_parity", terms=[1, 4, 7], n=10, solution=[
    "the rule is add 3",
    "1, 4, 7, 10, 13, 16, 19, 22, 25, 28",
    "the 10th is 28, divisible by 2: even",
])
P(S, "2025 42 sample 2", "pattern_term_parity", terms=[1, 4, 7], n=10, solution=[
    "the 2nd term, 4, is even; the 4th is 4 + 6 = 10, even",
    "every second term adds 6, which is even, and even + even is even",
    "so the 10th term is even",
])
P(S, "2025 42 sample 3", "pattern_term_parity", terms=[1, 4, 7], n=10, solution=[
    "7 + 6 = 13 is the 5th term",
    "5 more steps of 3: 13 + 15 = 28, the 10th term",
    "28 is even",
])
P(S, "2025 43", "angle_missing_part", whole=135, known=[90], n=1, solution=[
    "135 − 90 = 45",
])
P(S, "2025 43 sample 2", "angle_missing_part", whole=135, known=[90], n=1, solution=[
    "90 + ? = 135",
    "90 + 45 = 135",
    "? = 45",
])
P(S, "2025 44", "per_each_total", n=5, each=["7/8", "5/8", "3/8"], solution=[
    "5 × 7/8 = 35/8",
    "5 × 5/8 = 25/8",
    "5 × 3/8 = 15/8",
    "35/8 + 25/8 + 15/8 = 75/8 = 9 3/8",
])
P(S, "2025 44 sample 2", "per_each_total", n=5, each=["7/8", "5/8", "3/8"], solution=[
    "7/8 + 5/8 + 3/8 = 15/8",
    "5 × 15/8 = 75/8 = 9 3/8",
])
P(S, "2025 44 sample 3", "per_each_total", n=5, each=["7/8", "5/8", "3/8"], solution=[
    "7/8 + 5/8 + 3/8 = 15/8 = 1 7/8",
    "1 7/8 × 5 = 5 35/8 = 9 3/8",
])

# ============================================================= NYSTP 2026
P(S, "2026 1", "expanded", n=860327)
P(S, "2026 2", "take_away_many", x=1, ys=["3/8", "4/8"])
P(S, "2026 3", "shapes_of_kind", shapes={"A": poly(img([(75, 162), (75, 208), (160, 208)])), "B": poly(img([(110, 105), (190, 152), (135, 152)])),
  "C": poly(img([(212, 180), (187, 225), (238, 225)])), "D": poly(img([(212, 110), (270, 110), (270, 168)])), "E": poly(img([(292, 127), (345, 127), (318, 213)]))}, of="right_triangle")
P(S, "2026 4", "product", a=35, b=12)
P(S, "2026 5", "frac_among_range", xs=["2/4", "3/4", "5/12", "7/12"], below="4/8")
P(S, "2026 6", "numbers_meeting_among", xs=[4, 8, 9, 12], multiple_of=4, not_factor_of=36)
P(S, "2026 7", "data_total", plot={"1 2/4": 2, "1 3/4": 1, "2 1/4": 1, "3": 1})
for k, x in {"A": 367832, "B": 369254, "C": 358468, "D": 359684}.items():
    P(S, f"2026 9 {k}", "whole_compare", a=x, b=368459)
P(S, "2026 10", "equiv_model_among", x="2/3", models={"A": M(3, 1), "B": M(4, 3), "C": M(5, 2), "D": M(12, 8)})
P(S, "2026 11", "patterns_same_rule_among", terms=[81, 27, 9], patterns=[[64, 16, 4], [54, 18, 6], [32, 28, 24], [22, 19, 16]])
P(S, "2026 12", "shapes_of_kind", shapes={"X": poly(img([(75, 278), (133, 278), (133, 336), (75, 336)])), "Y": poly(img([(163, 278), (279, 278), (279, 336), (163, 336)])),
  "Z": poly(img([(335, 278), (365, 278), (337, 336), (307, 336)]))}, of="parallelogram")
P(S, "2026 13", "quotient_remainder", a=3642, b=4)
P(S, "2026 15", "times_as_many", a=15, k=3)
P(S, "2026 16", "comparison_missing_numerator", x="4/6", sign=">", d=3)
P(S, "2026 17", "units_value", k=10, u=10)
P(S, "2026 18", "angle_turn_fraction", d=23)
P(S, "2026 19", "nearest_among", x="750 − 252 − 155", xs=[250, 300, 350, 400])
P(S, "2026 20", "shapes_of_kind", shapes={"J": poly(img([(65, 525), (85, 505), (125, 545), (105, 565)])), "K": poly(img([(150, 505), (205, 505), (205, 560), (150, 560)])),
  "L": poly(img([(235, 478), (265, 478), (265, 550), (235, 560)])), "M": poly(img([(310, 525), (385, 478), (392.4, 489.9), (317.4, 536.9)]))}, of="rectangle")
P(S, "2026 21", "expr_among_equal", x="9 × 5/12", exprs=["14 × 1/12", "14 × 5/12", "45 × 1/12", "45 × 5/12"])
P(S, "2026 23", "times_as_many_find_small", b=12, k=4)
P(S, "2026 24", "models_sum", models=[M(5, 4), M(5, 4)])
P(S, "2026 25", "product", a=10317, b=3)
P(S, "2026 26", "frac_difference", x="8 3/10", y="3 7/10")
P(S, "2026 28", "angles_of_kind_among", figure=drawing(points=dict(zip("ABCDE", img([(103, 183), (230, 183), (357, 183), (140, 93), (230, 63)]))),
  rays=[["B", "A"], ["B", "C"], ["B", "D"], ["B", "E"]]), angles=["ABD", "ABE", "DBE", "DBC"], kind="obtuse")
P(S, "2026 29", "quotient_remainder", a=2913, b=8)
P(S, "2026 30", "models_sum", models=[M(8, 8), M(8, 8), M(8, 8), M(8, 3)])
P(S, "2026 31", "equiv_among", x="3/5", xs=["2/5", "6/5", "3/10", "6/10"])
P(S, "2026 32", "area_model_parts", side=[10, 8], parts=[50, 4], areas=[[500, 40], [None, 32]], n="54 × 18")
P(S, "2026 33", "equation_to_comparison", eq="28 = 4 × 7")
ARROW = drawing(points={"A": (0, 56), "G": (73, 56), "F": (73, 81), "E": (133, 28), "D": (73, -25), "C": (73, 0), "B": (0, 0)}, polygon_names="AGFEDCB")
for pair in (("AG", "BC"), ("FG", "EF"), ("BC", "CD"), ("CD", "FG")):
    P(S, f"2026 34 {pair[0]}-{pair[1]}", "lines_relation", figure=ARROW, lines=list(pair))
P(S, "2026 35", "quotient", a=26908, b=7)
P(S, "2026 37", "frac_model_read", model=M(12, 29, wholes=3), solution=[
    "2 wholes fully shaded: 2",
    "the third whole has 5 of its 12 parts shaded",
    "2 5/12",
])
P(S, "2026 38", "angle_measure_drawn", d=129)
P(S, "2026 40", "symmetry_lines", figure=poly([(40, 0), (80, 0), (80, 40), (120, 40), (120, 80), (80, 80), (80, 120), (40, 120), (40, 80), (0, 80), (0, 40), (40, 40)]), solution=[
    "a line of symmetry splits the figure into two halves that match when folded",
    "folded down the middle and across the middle: 2 lines",
    "folded along each diagonal: 2 more",
    "4 lines of symmetry",
])
C(S, "2026 40 explain", "an explanation")
P(S, "2026 41", "missing_factor", a=3, p=27, solution=[
    "27 ÷ 3 = b",
    "b = 9",
])
P(S, "2026 41 sample 2", "missing_factor", a=3, p=27, solution=[
    "3 × b = 27",
    "b = 9",
])
P(S, "2026 41 sample 3", "missing_factor", a=3, p=27, solution=[
    "27 ÷ 3 = b",
    "count by 3s: 3, 6, 9, 12, 15, 18, 21, 24, 27",
    "b = 9",
])
P(S, "2026 42", "groups_total", k=7, x="5/6", solution=[
    "7 × 5/6 = 35/6",
    "35/6 = 5 5/6",
])
P(S, "2026 43", "digit_value_ratio", a=3451, b=3526, g=5, solution=[
    "the 5 in 3,451 is worth 50",
    "the 5 in 3,526 is worth 500",
    "50 × 10 = 500 (500 ÷ 50 = 10)",
])
P(S, "2026 43 sample 2", "digit_value_ratio", a=3451, b=3526, g=5, solution=[
    "50 is 5 tens and 500 is 5 hundreds",
    "1 hundred = 10 tens, so 500 = 50 tens",
    "500 = 10 × 50",
])
P(S, "2026 43 sample 3", "digit_value_ratio", a=3451, b=3526, g=5, solution=[
    "50 × 10 = 500",
    "each place to the left is worth 10 times as much",
])
P(S, "2026 44 A side", "rect_side_from_area", area=32, side=4, solution=[
    "32 ÷ 4 = 8",
])
P(S, "2026 44 A side sample 2", "rect_side_from_area", area=32, side=4, solution=[
    "4 × 8 = 32",
])
P(S, "2026 44 B side", "rect_side_from_area", area=25, side=5, solution=[
    "25 ÷ 5 = 5",
])
P(S, "2026 44 B side sample 2", "rect_side_from_area", area=25, side=5, solution=[
    "5 × 5 = 25",
])
P(S, "2026 44 perimeters", "perimeters_compare", r1=(8, 4), r2=(5, 5), note="the unknown sides are the results of the two parts before", solution=[
    "2 × (4 + 8) = 2 × 12 = 24",
    "2 × (5 + 5) = 2 × 10 = 20",
    "24 > 20",
])
P(S, "2026 44 perimeters sample 2", "perimeters_compare", r1=(8, 4), r2=(5, 5), note="the unknown sides are the results of the two parts before", solution=[
    "4 + 8 + 4 + 8 = 24",
    "5 + 5 + 5 + 5 = 20",
    "24 > 20",
])
