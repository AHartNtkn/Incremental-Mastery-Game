"""Problems from the released items of two state grade 4 mathematics tests (P step 1).

Sources (sources.csv in the folder above): MCAS grade 4, 2018 and 2019 as released by Rhode Island (RICAS) and
2021-2026 as released by Massachusetts; NYSTP grade 4, 2023-2026 released items. Neither grants reproduction, so
no item text is kept: each problem is what the item gives and asks, in our own words and as the things themselves
(P "A source's story is presentation"). No answer format is kept: where a question is well defined without its
options (a value, a measure, an equation's unknown), the options are dropped; where it asks which of the options
meet a condition, the options are the list the problem gives.

ref: "<year> <item>[ <part>]". kind: "exercise" for every test item.
UNRELEASED: operational items whose release gives only a description. They show that the test sets that kind
of problem, but no problem was released, so there is nothing to collect and none is written in its place.
"""
PROBLEMS, COVERAGE, UNRELEASED = [], {}, {}


def P(source, ref, form, **givens):
    PROBLEMS.append({"source": source, "ref": ref, "form": form, "kind": "exercise", "givens": givens})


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
P(S, "2018 29c", "rule_meeting_condition", terms=[150, 160], condition="the 7th term is less than the 1st")
C(S, "2018 29d", "continues the learner's own rule from part c")
P(S, "2018 30", "whole_times_frac", k=7, x="1/12", order="x × k")
P(S, "2018 31", "data_range", plot={"1/4": 1, "1/2": 2, "3/4": 3, "1": 5, "1 1/4": 2, "1 1/2": 3, "2": 3, "2 1/4": 2, "2 1/2": 4, "2 3/4": 1, "3": 2})
P(S, "2018 32", "equiv_model_among", x="6/10", models=[M(5, 3), M(10, 3), M(8, 6), M(6, 2)])
P(S, "2018 33", "shapes_of_kind", shapes={"A": "six-pointed star", "B": "square with an arrow point on one side, centred", "C": "double-headed arrow", "D": "rectangle with wavy top and bottom"}, of="exactly one line of symmetry")
P(S, "2018 34", "dec_equal_among", x="38/100", xs=["0.038", "0.38", "38.0", "380"])
P(S, "2018 37", "digit_value_ratio", a=48624, b=56273, g=6)
P(S, "2018 38", "turn_fraction_angle", f="1/4")
P(S, "2018 39", "shapes_of_kind", shapes={"A": "parallelogram, no right angles", "B": "pentagon with two right angles", "C": "trapezoid, no right angles",
                                          "D": "quadrilateral with two right angles and one pair of parallel sides"},
  of=["quadrilateral", "two right angles", "a pair of parallel sides"])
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
P(S, "2019 3b", "dec_order", xs=TRAILS, direction="least to greatest")
P(S, "2019 3c", "nearest_among", x="1.6", xs=["0.6", "1.65", "0.8", "1.58"])
P(S, "2019 4", "expr_among_unequal", x="1 + 1 + 1/4 + 2/4", exprs=["3/4 + 2", "3/4 + 2 + 1/4", "1 + 1 + 2/4 + 1/4", "1 + 1 + 1/4 + 1/4 + 1/4"])
P(S, "2019 5", "nl_locate", x="0.27", line={"from": "0", "to": "1", "parts": 10})
P(S, "2019 6ab", "times_as_many", a=18, k=5)
P(S, "2019 6c", "sum_then_times", a=90, b=18, k=2, note="a is the result of part b")
P(S, "2019 7", "model_comparisons_correct", x="3/5", y="2/3", pairs=[
    {"left": "rectangle in 5 parts, 3 shaded", "sign": ">", "right": "narrower rectangle in 3 parts, 2 shaded"},
    {"left": M(5, 3), "sign": "<", "right": M(3, 2), "same_size": True},
    {"left": "rectangle in 6 parts, 3 shaded", "sign": "<", "right": M(3, 2)},
    {"left": M(5, 3), "sign": ">", "right": "smaller circle in 3 parts, 2 shaded"},
    {"left": M(5, 3), "sign": "<", "right": M(3, 2), "same_size": True},
    {"left": M(6, 3), "sign": ">", "right": M(3, 2), "same_size": True}])
P(S, "2019 8", "data_sum_at", plot={"9": 1, "9 1/8": 2, "9 1/4": 1, "9 3/8": 3, "9 1/2": 3}, v="9 3/8")
P(S, "2019 9a", "shapes_of_kind", shapes={"A": "regular pentagon", "B": "rectangle", "C": "triangle with three acute angles", "D": "trapezoid with two obtuse angles", "E": "square"}, of="at least one obtuse angle")
P(S, "2019 9b", "shapes_of_kind", shapes={"Yay": "triangle with three acute angles", "Great": "triangle with one right angle", "Hooray": "triangle with one obtuse angle"}, of="right triangle")
P(S, "2019 10", "convert", q=5, unit="yd", to="ft")
P(S, "2019 11", "place_value_ratio", n=24473, places=["thousands", "hundreds"])
P(S, "2019 12", "words_number", words="fourteen thousand, two hundred five")
STAR4 = "four-pointed star, its points equal and at right angles"
P(S, "2019 13a", "symmetry_line_test", figure=STAR4, line="through the two opposite inner corners between the points")
P(S, "2019 13b", "symmetry_lines", figure=STAR4)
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
