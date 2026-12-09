"""Eureka Math grade 4, Module 5: Fraction Equivalence, Ordering, and Operations (Teacher Edition, 2015), lessons
22-41 and the End-of-Module Assessment. See __init__.py for how each problem is written."""
from forms import form
from eureka4 import make

W = make(5)

form("whole_times_frac_mixed", "an expression k × x, k whole, x a fraction", "its value as a whole or mixed number")
form("labelled_differ_by", "a table of labelled amounts, one label, an amount d and a direction (more or less)",
     "the label whose amount is d more (or less) than that label's")
form("frac_estimate_sum", "fractions or mixed numbers x and y", "an estimate of x + y, from x and y rounded to benchmark numbers (wholes or halves)")
form("frac_estimate_difference", "fractions or mixed numbers x ≥ y", "an estimate of x − y, from x and y rounded to benchmark numbers (wholes or halves)")
form("estimate_closer", "an expression x − y (or x + y) in mixed numbers and two estimates of it", "which estimate is closer to its value")
form("to_next_group", "amounts to put together and a group size", "how much more makes the total reach the next whole number of groups")
form("repeated_sum_as_product", "a sum of k equal addends x", "a multiplication expression equal to it (k × x)")
form("containers_for_groups", "k equal groups of size x and a container size c", "the fewest containers that hold all k groups")
form("whole_times_mixed", "an expression k × m (or m × k), k whole, m a mixed number", "its value")
form("distribute_over_mixed", "an expression k × m, k whole, m = w + f a mixed number", "it written as (k × w) + (k × f)")
form("part_plus_times_overlap", "an amount a, a whole number k (a second amount is k times a) and an amount d taken from each when they are joined",
     "the length of the two joined")
form("part_plus_times_priced", "an amount a, a whole number k (a second amount is k times a) and a price per unit", "the cost of both amounts")
form("labelled_times", "a table of labelled amounts, an amount a and a whole number k", "the label whose amount is k times a")
form("total_less_by", "amounts (two or more) and an amount d", "the amount that is d less than their total")
form("frac_run_sum", "a denominator n", "the sum 0/n + 1/n + 2/n + ... + n/n")
form("whole_run_sum", "a whole number n (and a start, 0 or 1)", "the sum of every whole number from the start to n")
form("product_as_unit_times", "an expression k × x, k whole, x a fraction or mixed number", "it written as a whole number times a unit fraction, and its value")
form("equation_true_fix", "an equation in whole numbers, fractions and mixed numbers", "whether it is true, and if it is false a right side that makes it true")
form("equal_amounts_among", "a table of labelled amounts", "the labels whose amounts are equal")

# ------------------------------------------------------------------ Lesson 22 (TE pp. 305-317)
W("M5 L22 AP", "take_away", kind="solved", x="1", y="2/5", solution=[
    "number line from 0/5 to 5/5 in fifths; an arrow from 5/5 back 2/5 to 3/5",
    "1 = 5/5",
    "number bond: 5/5 split into 3/5 and 2/5",
    "1 − 2/5 = 3/5",
    "3/5 is left"])
W("M5 L22 CD P1", "frac_sum", xs=["2", "1/2"], solution=[
    "tape diagram: 2 ones, each split into 2 halves by dotted lines, extended by 1/2",
    "2 + 1/2 = 2 1/2"])
W("M5 L22 CD P1 repeat", "frac_sum", xs=["3", "2/3"], solution=[
    "3 + 2/3 = 3 2/3"])
W("M5 L22 CD P2 3-1/4", "frac_difference", x="3", y="1/4", solution=[
    "tape diagram: 3 ones; the last one split into 4 fourths and 1 fourth crossed off",
    "count what is left: 2 ones and 3 fourths",
    "3 − 1/4 = 2 3/4"])
W("M5 L22 CD P2 3-2/3", "frac_difference", x="3", y="2/3", solution=[
    "tape diagram: 3 ones; the last one split into thirds and 2 thirds crossed off",
    "3 − 2/3 = 2 1/3"])
W("M5 L22 CD P3", "fact_family", xs=["4", "4 4/5", "4/5"], solution=[
    "number bond: 4 4/5 split into 4 and 4/5",
    "4 4/5 = 4 + 4/5",
    "4 4/5 = 4/5 + 4",
    "4 4/5 − 4/5 = 4",
    "4 4/5 − 4 = 4/5"])
W("M5 L22 CD P4 5-1/4", "frac_difference", x="5", y="1/4", solution=[
    "number bond: 5 split into 4 and 4/4",
    "4 4/4 − 1/4",
    "number line from 4 to 5 in fourths; an arrow from 5 back 1/4",
    "5 − 1/4 = 4 3/4"])
W("M5 L22 CD P4 7-3/5", "frac_difference", x="7", y="3/5", solution=[
    "number line from 6 to 7 in fifths; an arrow from 7 back 3/5",
    "number bond: 7 split into 6 and 5/5",
    "5/5 − 3/5 = 2/5",
    "6 + 2/5 = 6 2/5",
    "7 − 3/5 = 6 2/5"])
W("M5 L22 CD P4 9-5/12", "frac_difference", x="9", y="5/12", solution=[
    "number bond: 9 split into 8 and 12/12",
    "12/12 − 5/12 = 7/12",
    "9 − 5/12 = 8 7/12"])
W("M5 L22 PS 1a", "frac_sum", kind="solved", xs=["3", "1/3"], solution=[
    "tape diagram: 3 ones, each split into thirds, and 1/3 more; 3 and 1/3 marked",
    "3 + 1/3 = 3 1/3"])
W("M5 L22 PS 1b", "frac_sum", kind="solved", xs=["4", "3/4"], solution=[
    "tape diagram: 4 ones, each split into fourths, and 3/4 more; 4 and 3/4 marked",
    "4 + 3/4 = 4 3/4"])
W("M5 L22 PS 1c", "frac_difference", kind="solved", x="3", y="1/4", solution=[
    "tape diagram: 3 ones; the last split into fourths and 1 fourth crossed off",
    "3 − 1/4 = 2 3/4"])
W("M5 L22 PS 1d", "frac_difference", kind="solved", x="5", y="2/5", solution=[
    "tape diagram: 5 ones; the last split into fifths and 2 fifths crossed off",
    "5 − 2/5 = 4 3/5"])
W("M5 L22 PS 2a", "fact_family", kind="solved", xs=["6", "6 3/8", "3/8"], solution=[
    "6 + 3/8 = 6 3/8",
    "3/8 + 6 = 6 3/8",
    "6 3/8 − 3/8 = 6",
    "6 3/8 − 6 = 3/8"])
W("M5 L22 PS 2b", "fact_family", kind="solved", xs=["4/7", "9", "8 3/7"], solution=[
    "8 3/7 + 4/7 = 9",
    "4/7 + 8 3/7 = 9",
    "9 − 8 3/7 = 4/7",
    "9 − 4/7 = 8 3/7"])
W("M5 L22 PS 3a", "frac_difference", x="4", y="1/3", solution=[
    "number bond: 4 split into 3 and 3/3",
    "4 − 1/3 = 3 2/3",
    "number line from 3 to 4 marked 3 1/3 and 3 2/3; an arrow from 4 back to 3 2/3"])
W("M5 L22 PS 3b", "frac_difference", kind="solved", x="5", y="2/3", solution=[
    "number bond: 5 split into 4 and 3/3",
    "5 − 2/3 = 4 1/3",
    "number line from 4 to 5 marked 4 1/3 and 4 2/3; an arrow from 5 back to 4 1/3"])
W("M5 L22 PS 3c", "frac_difference", kind="solved", x="7", y="3/8", solution=[
    "number bond: 7 split into 6 and 8/8",
    "7 − 3/8 = 6 5/8",
    "number line from 6 to 7 in eighths; an arrow from 7 back 3 eighths to 6 5/8"])
W("M5 L22 PS 3d", "frac_difference", kind="solved", x="10", y="4/10", solution=[
    "number bond: 10 split into 9 and 10/10",
    "10 − 4/10 = 9 6/10",
    "number line from 9 to 10 in tenths; an arrow from 10 back 4 tenths to 9 6/10"])
for _i, (_x, _y, _a, _b, _r) in enumerate([
        ("3", "1/10", "2", "10/10", "2 9/10"), ("5", "3/4", "4", "4/4", "4 1/4"),
        ("6", "5/8", "5", "8/8", "5 3/8"), ("7", "3/9", "6", "9/9", "6 6/9"),
        ("8", "6/10", "7", "10/10", "7 4/10"), ("29", "9/12", "28", "12/12", "28 3/12")]):
    W(f"M5 L22 PS 4{'abcdef'[_i]}", "frac_difference", kind="solved", x=_x, y=_y, solution=[
        f"number bond: {_x} split into {_a} and {_b}",
        f"{_x} − {_y} = {_r}"])

# ------------------------------------------------------------------ Lesson 23 (TE pp. 318-330)
W("M5 L23 AP", "groups_total", kind="solved", k=5, x="1/8", solution=[
    "tape diagram: 8 equal units, 5 of them shaded, marked 5/8",
    "number line from 0 to 1 in eighths, 5/8 marked",
    "1/8 + 1/8 + 1/8 + 1/8 + 1/8 = 5/8",
    "5 × 1/8 = 5/8"])
W("M5 L23 CD P1 6x2", "product", a=6, b=2, solution=[
    "2 + 2 + 2 + 2 + 2 + 2 = 12",
    "number line from 0 to 13: 6 jumps of 2 from 0 to 12",
    "6 × 2 = 12"])
W("M5 L23 CD P1 6x1/2", "whole_times_frac_mixed", k=6, x="1/2", solution=[
    "1/2 + 1/2 + 1/2 + 1/2 + 1/2 + 1/2 = 6/2",
    "number line in halves from 0/2: 6 jumps of 1/2 to 6/2",
    "1/2 + 1/2 = 1, so the halves are grouped in 3 groups of 2 halves",
    "6 × 1/2 = (1/2 + 1/2) + (1/2 + 1/2) + (1/2 + 1/2)",
    "6 × 1/2 = 3 × 2/2 = 3"])
W("M5 L23 CD P2 6x1/2", "whole_times_frac_mixed", k=6, x="1/2", solution=[
    "6 × 1/2 is 6 halves",
    "number line from 0 to 3 in halves: 3 jumps of 2 halves",
    "6 halves = (3 × 2) halves = 3 × (2 halves) = 3 × 2/2 = 3 × 1 = 3"])
W("M5 L23 CD P2 10x1/5", "whole_times_frac_mixed", k=10, x="1/5", solution=[
    "10 fifths = (2 × 5) fifths",
    "2 × (5 fifths) = 2 × 5/5 = 2 × 1 = 2",
    "number line from 0 to 2 in fifths: 2 jumps of 5/5",
    "10 × 1/5 = 2 × 5/5 = 2"])
W("M5 L23 CD P3 9x1/4", "whole_times_frac_mixed", k=9, x="1/4", solution=[
    "4 fourths make 1",
    "9 fourths hold 2 groups of 4 fourths, which make 8 fourths; 1 fourth is left",
    "9 × 1/4 = (2 × 4/4) + 1/4 = 2 + 1/4 = 2 1/4",
    "number line from 0 to 3 in fourths: 2 jumps of 4/4 to 2, then a jump of 1/4 to 2 1/4 (9/4)"])
W("M5 L23 CD P3 8x1/3", "whole_times_frac_mixed", k=8, x="1/3", solution=[
    "8 thirds hold 2 groups of 3 thirds; 2 thirds are left",
    "8 × 1/3 = (2 × 3/3) + 2/3 = 2 2/3"])
W("M5 L23 PS 3a", "whole_times_frac_mixed", kind="solved", k=6, x="1/3", solution=[
    "number line from 0 to 3 in thirds: jumps of 3 × 1/3 from 0 to 1 and from 1 to 2",
    "6 × 1/3 = 2 × 3/3 = 2"])
W("M5 L23 PS 3b", "whole_times_frac_mixed", kind="solved", k=6, x="1/2", solution=[
    "number line from 0 to 3 in halves: jumps of 2 × 1/2 from 0 to 1, 1 to 2 and 2 to 3",
    "6 × 1/2 = 3 × 2/2 = 3"])
W("M5 L23 PS 3c", "whole_times_frac_mixed", kind="solved", k=12, x="1/4", solution=[
    "number line from 0 to 3 in fourths: jumps of 4 × 1/4 from 0 to 1, 1 to 2 and 2 to 3",
    "12 × 1/4 = 3 × 4/4 = 3"])
W("M5 L23 PS 4a", "whole_times_frac_mixed", kind="solved", k=7, x="1/3", solution=[
    "number line from 0 to 3 in thirds: jumps of 3 × 1/3 to 1 and to 2, then a jump of 1/3",
    "7 × 1/3 = (2 × 3/3) + 1/3 = 2 + 1/3 = 2 1/3"])
W("M5 L23 PS 4b", "whole_times_frac_mixed", kind="solved", k=7, x="1/2", solution=[
    "number line from 0 to 4 in halves: jumps of 2 × 1/2 to 1, 2 and 3, then a jump of 1/2",
    "7 × 1/2 = (3 × 2/2) + 1/2 = 3 + 1/2 = 3 1/2"])
W("M5 L23 PS 4c", "whole_times_frac_mixed", kind="solved", k=10, x="1/4", solution=[
    "number line from 0 to 3 in fourths: jumps of 4 × 1/4 to 1 and to 2, then a jump of 2/4",
    "10 × 1/4 = (2 × 4/4) + 2/4 = 2 + 2/4 = 2 2/4"])
W("M5 L23 PS 4d", "whole_times_frac_mixed", kind="solved", k=14, x="1/3", solution=[
    "number line from 0 to 5 in thirds: jumps of 3 × 1/3 to 1, 2, 3 and 4, then a jump of 2/3",
    "14 × 1/3 = (4 × 3/3) + 2/3 = 4 + 2/3 = 4 2/3"])

# ------------------------------------------------------------------ Lesson 24 (TE pp. 330-341)
W("M5 L24 AP", "groups_total", kind="solved", k=9, x="1/2", solution=[
    "tape diagram: 9 units, the first marked 1/2, the whole marked ?",
    "9 × 1/2 = (4 × 2/2) + 1/2 = 4 1/2",
    "number line from 0 to 5 in halves: a jump of 4 × 2/2 from 0 to 4, then a jump of 1/2 to 4 1/2",
    "4 1/2"])
W("M5 L24 CD P1", "to_mixed", x="7/3", solution=[
    "3 thirds make 1; counting by 3 thirds: 3 thirds, 6 thirds, 9 thirds, past 7 thirds",
    "number bond: 7/3 split into 6/3 and 1/3",
    "7/3 = 6/3 + 1/3",
    "6/3 + 1/3 = 2 + 1/3",
    "7/3 = 2 1/3",
    "number line from 0 to 3 in thirds: a jump of 6/3 from 0 to 2, then a jump of 1/3"])
W("M5 L24 CD P2 7/3", "to_mixed", x="7/3", solution=[
    "7 thirds hold 2 groups of 3 thirds: 2 × 3/3",
    "1/3 remains",
    "7/3 = (2 × 3/3) + 1/3",
    "= 2 + 1/3",
    "= 2 1/3"])
W("M5 L24 CD P2 10/4", "to_mixed", x="10/4", solution=[
    "10/4 holds 2 groups of 4/4",
    "10/4 = (2 × 4/4) + 2/4 = 2 2/4",
    "the same written another way: 10/4 = (2 × 4)/4 + 2/4, since 2 × 4/4 = (2 × 4)/4 = 8/4"])
W("M5 L24 PS 1a", "to_mixed", kind="solved", x="11/3", solution=[
    "number bond: 11/3 split into 9/3 and 2/3",
    "11/3 = 9/3 + 2/3 = 3 + 2/3 = 3 2/3",
    "number line from 0 to 4 in thirds: a jump of 9/3 from 0 to 3, then a jump of 2/3 to 3 2/3"])
for _x, _a, _b, _w, _top in [("12/5", "10/5", "2/5", "2", "3"), ("13/2", "12/2", "1/2", "6", "7"),
                             ("15/4", "12/4", "3/4", "3", "4")]:
    _r = f"{_w} {_b.split('/')[0]}/{_b.split('/')[1]}"
    W(f"M5 L24 PS 1{ {'12/5': 'b', '13/2': 'c', '15/4': 'd'}[_x] }", "to_mixed", kind="solved", x=_x, solution=[
        f"{_x} = {_a} + {_b} = {_w} + {_b} = {_r}",
        f"number bond: {_x} split into {_a} and {_b}",
        f"number line from 0 to {_top}: a jump of {_a} from 0 to {_w}, then a jump of {_b} to {_r}"])
W("M5 L24 PS 2a", "to_mixed", kind="solved", x="11/3", solution=[
    "11/3 = (3 × 3)/3 + 2/3 = 3 + 2/3 = 3 2/3",
    "number line in thirds from 0/3: jumps of 3/3 to 3/3, 6/3 and 9/3 (1, 2, 3), then a jump of 2/3 to 11/3"])
W("M5 L24 PS 2b", "to_mixed", kind="solved", x="9/2", solution=[
    "9/2 = (4 × 2)/2 + 1/2 = 4 + 1/2 = 4 1/2",
    "number line in halves from 0/2: jumps of 2/2 to 2/2, 4/2, 6/2 and 8/2 (1, 2, 3, 4), then a jump of 1/2 to 9/2"])
W("M5 L24 PS 2c", "to_mixed", kind="solved", x="17/4", solution=[
    "17/4 = (4 × 4)/4 + 1/4 = 4 + 1/4 = 4 1/4",
    "number line in fourths from 0/4: jumps of 4/4 to 4/4, 8/4, 12/4 and 16/4 (1, 2, 3, 4), then a jump of 1/4 to 17/4"])
for _i, (_x, _k, _u, _r) in enumerate([("9/4", 2, "4/4", "1/4"), ("17/5", 3, "5/5", "2/5"), ("25/6", 4, "6/6", "1/6"),
                                       ("30/7", 4, "7/7", "2/7"), ("38/8", 4, "8/8", "6/8"), ("48/9", 5, "9/9", "3/9"),
                                       ("63/10", 6, "10/10", "3/10"), ("84/10", 8, "10/10", "4/10"),
                                       ("37/12", 3, "12/12", "1/12")]):
    W(f"M5 L24 PS 3{'abcdefghi'[_i]}", "to_mixed", kind="solved", x=_x, solution=[
        f"{_x} = ({_k} × {_u}) + {_r} = {_k} + {_r}",
        f"= {_k} {_r}"])

# ------------------------------------------------------------------ Lesson 25 (TE pp. 341-352)
W("M5 L25 AP", "collections_total_vs", kind="solved", pairs=[[13, "1/6"]], limit="2", solution=[
    "number bond: 13/6 split into 12/6 and 1/6",
    "13/6 = 12/6 + 1/6 = 2 1/6",
    "13/6 = (2 × 6/6) + 1/6 = 2 1/6",
    "number line from 0 to 3 in sixths: a jump of 12/6 from 0 to 2, then a jump of 1/6",
    "2 would be 12 of 1/6, and there are 13",
    "2 1/6 > 2: yes, the total is more than 2"])
W("M5 L25 CD P1 2 1/6", "mixed_to_fraction", x="2 1/6", solution=[
    "number bond: 2 1/6 split into 2 and 1/6; the 2 renamed 12/6",
    "12/6 + 1/6 = 13/6",
    "number line from 0 to 3 in sixths: jumps of 6/6 from 0 to 1 and from 1 to 2, then 1/6 to 2 1/6",
    "6/6 + 6/6 + 1/6 = 13/6",
    "2 1/6 = 12/6 + 1/6 = 13/6"])
W("M5 L25 CD P1 3 1/3", "mixed_to_fraction", x="3 1/3", solution=[
    "number bond: 3 1/3 split into 9/3 and 1/3",
    "3 1/3 = 9/3 + 1/3 = 10/3",
    "number line from 0 to 4 in thirds: jumps of 3/3 to 1, 2 and 3, then 1/3 to 3 1/3"])
W("M5 L25 CD P2 4 1/4", "mixed_to_fraction", x="4 1/4", solution=[
    "number bond: 4 1/4 split into 4 and 1/4",
    "1 one = 4 fourths, so 4 ones = 4 × (4 fourths)",
    "4 1/4 = 4 + 1/4 = (4 × 4/4) + 1/4 = 16/4 + 1/4 = 17/4"])
W("M5 L25 CD P2 2 2/3", "mixed_to_fraction", x="2 2/3", solution=[
    "2 2/3 = (2 × 3/3) + 2/3 = 6/3 + 2/3 = 8/3",
    "the same written another way: 2 2/3 = (2 × 3)/3 + 2/3 = 6/3 + 2/3 = 8/3"])
W("M5 L25 CD P3", "mixed_to_fraction", x="3 4/5", solution=[
    "3 4/5 is 3 ones and 4 fifths",
    "1 = 5/5, 2 = 10/5, 3 = 15/5",
    "15/5 + 4/5 = 19/5"])
for _x, _w, _n, _d, _top in [("3 1/4", 3, 1, 4, 4), ("2 4/5", 2, 4, 5, 3), ("3 5/8", 3, 5, 8, 4),
                             ("4 4/10", 4, 4, 10, 5), ("4 7/9", 4, 7, 9, 5)]:
    _p = "abcde"[["3 1/4", "2 4/5", "3 5/8", "4 4/10", "4 7/9"].index(_x)]
    W(f"M5 L25 PS 1{_p}", "mixed_to_fraction", kind="solved", x=_x, solution=[
        f"number line from 0 to {_top} in {_d}ths: a jump of {_w * _d}/{_d} from 0 to {_w}, then a jump of {_n}/{_d}",
        f"{_x} = {_w} + {_n}/{_d} = {_w * _d}/{_d} + {_n}/{_d} = {_w * _d + _n}/{_d}"])
for _p, (_w, _n, _d) in zip("abcd", [(3, 3, 4), (4, 1, 3), (4, 3, 5), (4, 6, 8)]):
    W(f"M5 L25 PS 2{_p}", "mixed_to_fraction", kind="solved", x=f"{_w} {_n}/{_d}", solution=[
        f"{_w} {_n}/{_d} = {_w} + {_n}/{_d} = ({_w} × {_d}/{_d}) + {_n}/{_d} = {_w * _d}/{_d} + {_n}/{_d} = {_w * _d + _n}/{_d}"])
for _p, (_w, _n, _d) in zip("abcdefghi", [(2, 3, 4), (2, 2, 5), (3, 3, 6), (3, 3, 8), (3, 1, 10), (4, 3, 8),
                                          (5, 2, 3), (6, 1, 2), (7, 3, 10)]):
    W(f"M5 L25 PS 3{_p}", "mixed_to_fraction", kind="solved", x=f"{_w} {_n}/{_d}", solution=[
        f"{_w} + {_n}/{_d} = {_w * _d}/{_d} + {_n}/{_d} = {_w * _d + _n}/{_d}"])

# ------------------------------------------------------------------ Lesson 26 (TE pp. 352-363)
W("M5 L26 AP", "count_unit_in", kind="solved", x="3 1/4", u="1/4", solution=[
    "number bond: 3 1/4 split into 12/4 and 1/4",
    "4/4 = 1, 8/4 = 2, 12/4 = 3",
    "12/4 + 1/4 = 13/4",
    "3 1/4 = 13/4",
    "13 fourths: 13"])
W("M5 L26 CD P1 9/2 vs 13/4", "frac_compare", x="9/2", y="13/4", note="13/4 = 3 1/4 was found in the Application Problem", solution=[
    "13/4 = 3 1/4: on a number line from 3 to 5, 13/4 is marked 1/4 past 3",
    "9/2 holds 4 groups of 2 halves: 4 ones and 1/2 more; 9/2 is marked 1/2 past 4",
    "9/2 has 4 ones and 13/4 only 3",
    "9/2 > 13/4"])
W("M5 L26 CD P1 3 6/8 vs 13/4", "frac_compare", x="3 6/8", y="13/4", note="13/4 = 3 1/4 was found in the Application Problem", solution=[
    "4/8 = 1/2, so 6/8 is 2/8 more than 1/2: 3 6/8 is between 3 1/2 and 4",
    "6/8 = 3/4, so 3 6/8 = 3 3/4; it is marked on the number line from 3 to 5",
    "3 6/8 is greater than 3 1/2; 13/4 is less than 3 1/2",
    "3 6/8 > 13/4"])
W("M5 L26 CD P2 29/7 vs 31/8", "frac_compare", x="29/7", y="31/8", solution=[
    "4 copies of 7/7 is 28/7: 29/7 = 28/7 + 1/7 = 4 1/7",
    "3 copies of 8/8 is 24/8: 31/8 = 24/8 + 7/8 = 3 7/8",
    "4 1/7 is a little more than 4; 3 7/8 is a little less than 4",
    "29/7 > 31/8"])
W("M5 L26 CD P2 5 7/8 vs 5 9/10", "frac_compare", x="5 7/8", y="5 9/10", solution=[
    "both have 5 ones, so compare 7/8 and 9/10",
    "7/8 is 1/8 from 6; 9/10 is 1/10 from 6",
    "1/10 < 1/8, so 5 9/10 is closer to 6 than 5 7/8",
    "5 7/8 < 5 9/10"])
W("M5 L26 CD P2 43/8 vs 35/6", "frac_compare", x="43/8", y="35/6", solution=[
    "43/8 = 5 3/8; 35/6 = 5 5/6",
    "both have 5 ones, so compare 3/8 and 5/6",
    "3/8 < 1/2 and 5/6 > 1/2",
    "5 3/8 < 5 5/6, so 43/8 < 35/6"])
W("M5 L26 PS 1a iii", "nl_locate", kind="solved", x="29/12", line={"from": "2", "to": "4", "parts": 2}, solution=[
    "29/12 = 2 5/12",
    "2 5/12 marked between 2 and 3, a little before halfway"])
W("M5 L26 PS 1b i", "frac_compare", kind="solved", x="29/12", y="2 7/8", note="the points were plotted in part a", solution=[
    "on the number line from 2 to 4: 29/12 = 2 5/12 is marked before halfway from 2 to 3, and 2 7/8 just before 3",
    "29/12 < 2 7/8"])
W("M5 L26 PS 1b ii", "frac_compare", kind="solved", x="29/12", y="3 1/6", note="the points were plotted in part a", solution=[
    "on the number line from 2 to 4: 29/12 = 2 5/12 is marked between 2 and 3, and 3 1/6 just after 3",
    "29/12 < 3 1/6"])
W("M5 L26 PS 2a i", "nl_locate", kind="solved", x="70/9", line={"from": "7", "to": "9", "parts": 2}, solution=[
    "70/9 = 7 7/9",
    "7 7/9 is close to 8: marked just before 8"])
W("M5 L26 PS 2a ii", "nl_locate", kind="solved", x="8 2/4", line={"from": "7", "to": "9", "parts": 2}, solution=[
    "8 2/4 = 8 1/2, exactly between 8 and 9",
    "marked halfway from 8 to 9"])
W("M5 L26 PS 2a iii", "nl_locate", kind="solved", x="25/3", line={"from": "7", "to": "9", "parts": 2}, solution=[
    "25/3 = 8 1/3",
    "8 1/3 is more than 8 but less than 8 1/2: marked between 8 and halfway to 9"])
W("M5 L26 PS 2b i", "frac_compare", kind="solved", x="8 2/4", y="25/3", note="the points were plotted in part a", solution=[
    "on the number line from 7 to 9: 25/3 = 8 1/3 is marked before 8 2/4 = 8 1/2",
    "8 2/4 > 25/3"])
W("M5 L26 PS 2b ii", "frac_compare", kind="solved", x="70/9", y="8 2/4", note="the points were plotted in part a", solution=[
    "on the number line from 7 to 9: 70/9 = 7 7/9 is marked before 8, and 8 2/4 after it",
    "70/9 < 8 2/4"])
for _p, _x, _y, _sol in [
        ("a", "5 1/3", "4 3/4", ["5 is greater than 4", "so 5 1/3 > 4 3/4"]),
        ("b", "12/6", "25/12", ["12/6 = 2", "25/12 is more than 2", "12/6 < 25/12"]),
        ("c", "18/7", "17/5", ["17/5 is more than 3", "21/7 make 3, so 18/7 is less than 3", "18/7 < 17/5"]),
        ("d", "5 2/5", "5 5/8", ["5 2/5 is less than 5 1/2", "5 5/8 is more than 5 1/2", "5 2/5 < 5 5/8"]),
        ("e", "6 2/3", "6 3/7", ["6 3/7 is less than 6 1/2", "6 2/3 is more than 6 1/2", "6 2/3 > 6 3/7"]),
        ("f", "31/7", "32/8", ["32/8 = 4", "28/7 make 4, so 31/7 is more than 4", "31/7 > 32/8"]),
        ("g", "31/10", "25/8", ["31/10 = 3 1/10; 25/8 = 3 1/8", "1/8 > 1/10", "31/10 < 25/8"]),
        ("h", "39/12", "19/6", ["39/12 = 3 3/12; 19/6 = 3 1/6", "both are close to 3; 3 3/12 is the same as 3 1/4",
                                "3 3/12 > 3 1/6, so 39/12 > 19/6"]),
        ("i", "49/50", "3 90/100", ["49/50 is less than 1", "3 90/100 = 3 + 90/100 is more than 3", "49/50 < 3 90/100"]),
        ("j", "5 5/12", "5 51/100", ["both have 5 ones", "5/12 is less than 1/2; 51/100 is greater than 1/2",
                                     "5 5/12 < 5 51/100"])]:
    W(f"M5 L26 PS 3{_p}", "frac_compare", kind="solved", x=_x, y=_y, solution=_sol)

# ------------------------------------------------------------------ Lesson 27 (TE pp. 363-374)
W("M5 L27 AP", "collections_compare", kind="solved", a=[[27, "1/8"]], b=[[15, "1/4"]], solution=[
    "27/8 = (3 × 8)/8 + 3/8 = 3 3/8",
    "15/4 = (3 × 4)/4 + 3/4 = 3 3/4",
    "tape diagrams of the same length: 3 3/8 and 3 3/4",
    "3/8 < 1/2 and 3/4 > 1/2, so 3/8 < 3/4 (also: 3/8 < 3/4 because fourths are larger than eighths)",
    "3 3/8 < 3 3/4, so 27/8 < 15/4",
    "the second is greater"])
W("M5 L27 CD P1 3 3/8 vs 3 3/4", "frac_compare", x="3 3/8", y="3 3/4", solution=[
    "tape diagrams: one of 4 fourths with 3 shaded, each fourth split into 2 eighths; one of 8 eighths with 3 shaded",
    "3/4 = 6/8",
    "6/8 > 3/8",
    "3 3/8 < 3 3/4"])
W("M5 L27 CD P1 2 2/6 vs 2 3/12", "frac_compare", x="2 2/6", y="2 3/12", solution=[
    "tape diagrams: one of 6 sixths with 2 shaded, each sixth split into 2 twelfths; one of 12 twelfths with 3 shaded",
    "2/6 = 4/12",
    "2 2/6 > 2 3/12"])
W("M5 L27 CD P2 4 3/4 vs 23/5", "frac_compare", x="4 3/4", y="23/5", solution=[
    ["23/5 = 4 3/5",
     "both have 4 ones and the numerators are the same; fourths are bigger than fifths, so 3/4 > 3/5",
     "4 3/4 > 4 3/5 = 23/5"],
    ["23/5 = 4 3/5",
     "area models: a square cut into fourths by vertical lines, fifths drawn across it horizontally; a square cut into fifths, fourths drawn across it: twentieths",
     "3/4 = 15/20 and 3/5 = 12/20",
     "15/20 > 12/20",
     "4 3/4 > 4 3/5 = 23/5"],
])
W("M5 L27 CD P2 2 2/3 vs 2 3/5", "frac_compare", x="2 2/3", y="2 3/5", solution=[
    "area models: thirds crossed with fifths make fifteenths",
    "2/3 = 10/15",
    "3/5 = 9/15"])
W("M5 L27 CD P3 A", "frac_compare", x="3 7/10", y="18/5", solution=[
    "30/10 = 3",
    "30/10 + 7/10 = 37/10",
    "fifths and tenths are related: 18/5 = (18 × 2)/(5 × 2) = 36/10",
    "37/10 > 36/10",
    "3 7/10 > 18/5"])
W("M5 L27 CD P3 B", "frac_compare", x="3 7/10", y="18/5", solution=[
    "18/5 holds 3 copies of 5/5: 15/5 + 3/5 = 18/5, so 18/5 = 3 3/5",
    "(3 × 2)/(5 × 2) = 6/10, so 3 3/5 = 3 6/10",
    "3 7/10 > 3 6/10",
    "3 7/10 > 18/5"])
W("M5 L27 CD P3 7 3/5 vs 7 4/6 denominators", "frac_compare", x="7 3/5", y="7 4/6", solution=[
    "5 × 6 = 30, a multiple of both 5 and 6",
    "7 3/5 = 7 + (3 × 6)/(5 × 6) = 7 18/30",
    "7 4/6 = 7 + (4 × 5)/(6 × 5) = 7 20/30",
    "7 18/30 < 7 20/30, so 7 3/5 < 7 4/6"])
W("M5 L27 CD P3 7 3/5 vs 7 4/6 numerators", "frac_compare", x="7 3/5", y="7 4/6", solution=[
    "7 3/5 = 7 + (3 × 4)/(5 × 4) = 7 12/20",
    "7 4/6 = 7 + (4 × 3)/(6 × 3) = 7 12/18",
    "eighteenths are larger units than twentieths: 7 12/20 < 7 12/18",
    "7 3/5 < 7 4/6"])
for _p, _x, _y, _sol in [
        ("1a", "3 2/3", "3 5/6", ["tape diagrams of the same length: thirds with 2 shaded, each split in two; sixths with 5 shaded",
                                  "3 2/3 < 3 5/6"]),
        ("1b", "3 2/5", "3 6/10", ["tape diagrams of the same length: fifths with 2 shaded; fifths each split into 2 tenths, 6 tenths shaded",
                                   "3 2/5 < 3 6/10"]),
        ("1c", "4 3/6", "4 1/3", ["tape diagrams of the same length: thirds with 1 shaded; thirds each split into 2 sixths, 3 sixths shaded",
                                  "4 3/6 > 4 1/3"]),
        ("1d", "4 5/8", "19/4", ["number bond: 19/4 split into 16/4 and 3/4: 19/4 = 4 3/4",
                                 "tape diagrams of the same length: fourths with 3 shaded, each split into 2 eighths; eighths with 5 shaded",
                                 "4 5/8 < 19/4"]),
        ("2a", "2 3/5", "18/7", ["number bond: 18/7 split into 14/7 and 4/7: 18/7 = 2 4/7",
                                 "area models: fifths crossed with sevenths make thirty-fifths",
                                 "3/5 = 21/35; 4/7 = 20/35", "2 3/5 > 18/7"]),
        ("2b", "2 3/8", "2 1/3", ["area models: eighths crossed with thirds make twenty-fourths",
                                  "3/8 = 9/24; 1/3 = 8/24", "2 3/8 > 2 1/3"]),
        ("3a", "5 3/4", "5 3/8", ["the numerators are the same; fourths are greater than eighths",
                                  "so 3/4 > 3/8", "5 3/4 > 5 3/8"]),
        ("3b", "5 2/5", "5 8/10", ["2/5 is less than 1/2", "8/10 is greater than 1/2", "5 2/5 < 5 8/10"]),
        ("3c", "5 6/10", "27/5", ["number bond: 27/5 split into 25/5 and 2/5: 27/5 = 5 2/5",
                                  "(2 × 2)/(5 × 2) = 4/10", "6/10 > 4/10", "5 6/10 > 27/5"]),
        ("3d", "5 2/3", "5 9/15", ["(2 × 5)/(3 × 5) = 10/15", "10/15 > 9/15", "5 2/3 > 5 9/15"]),
        ("3e", "7/2", "7/3", ["1/2 > 1/3", "so 7/2 > 7/3"]),
        ("3f", "12/3", "15/4", ["(12 ÷ 3)/(3 ÷ 3) = 4/1 = 4", "15/4 < 4", "12/3 > 15/4"]),
        ("3g", "22/5", "4 2/7", ["number bond: 22/5 split into 20/5 and 2/5: 22/5 = 4 2/5",
                                 "1/5 > 1/7, so 2/5 > 2/7", "22/5 > 4 2/7"]),
        ("3h", "21/4", "5 2/5", ["number bond: 21/4 split into 20/4 and 1/4: 21/4 = 5 1/4",
                                 "area models: fourths crossed with fifths make twentieths",
                                 "1/4 = 5/20; 2/5 = 8/20", "21/4 < 5 2/5"]),
        ("3i", "29/8", "11/3", ["number bond: 29/8 split into 24/8 and 5/8: 29/8 = 3 5/8",
                                "number bond: 11/3 split into 9/3 and 2/3: 11/3 = 3 2/3",
                                "area models: eighths crossed with thirds make twenty-fourths",
                                "5/8 = 15/24; 2/3 = 16/24", "29/8 < 11/3"]),
        ("3j", "3 3/4", "3 4/7", ["area models: fourths crossed with sevenths make twenty-eighths",
                                  "3/4 = 21/28; 4/7 = 16/28", "3 3/4 > 3 4/7"])]:
    W(f"M5 L27 PS {_p}", "frac_compare", kind="solved", x=_x, y=_y, solution=_sol)

# ------------------------------------------------------------------ Lesson 28 (TE pp. 375-385)
_L28 = {"A": "2 1/2", "B": "1 3/4", "C": "2 1/8", "D": "1 5/8", "E": "2 5/8", "F": "2 1/4", "G": "2 2/4",
        "H": "5/8", "I": "2 2/8", "J": "2 4/8"}
W("M5 L28 CD P1", "line_plot_make", data=list(_L28.values()), solution=[
    "the greatest is 2 5/8 and the least 5/8, so the line runs from 0 to 3",
    "the smallest unit in the table is 1/8",
    "a line from 0 to 3 with a mark every 1/8, evenly spaced, the whole numbers labelled; key: X = 1",
    "fourths and halves renamed as eighths: 1 3/4 = 1 6/8, 2 1/4 = 2 2/8, 2 1/2 = 2 4/8, 2 2/4 = 2 4/8",
    "an X above each amount, each marked point labelled in eighths: one X at 5/8, 1 5/8, 1 6/8, 2 1/8 and 2 5/8; two at 2 2/8; three at 2 4/8"])
W("M5 L28 PS 2a", "labelled_differ_by", kind="solved", table=_L28, label="H", d="1", direction="more", solution=[
    "5/8 + 1 = 1 5/8",
    "D"])
W("M5 L28 PS 2b", "labelled_differ_by", kind="solved", table=_L28, label="E", d="1", direction="less", solution=[
    "2 5/8 − 1 = 1 5/8",
    "D"])
W("M5 L28 PS 2c count", "count_unit_in", kind="solved", x="2 1/4", u="1/4", solution=[
    "2 1/4 = 9/4",
    "9 fourths"])
W("M5 L28 PS 2d", "data_range", kind="solved", data=list(_L28.values()), solution=[
    "2 5/8 − 5/8 = 2",
    "2"])
W("M5 L28 PS 2e", "frac_compare", kind="solved", x="1 3/4", y="1 5/8", solution=[
    "1 3/4 = 1 6/8",
    "1 3/4 > 1 5/8"])
W("M5 L28 PS 2f", "times_as_many", kind="solved", a="5/8", k=2, solution=[
    "2 × 5/8 = 10/8 = 1 2/8"])
W("M5 L28 PS 2g", "frac_compare", kind="solved", x="1 3/10", y="1 2/8", note="y is the result of part f", solution=[
    "3/10 = (3 × 4)/(10 × 4) = 12/40",
    "2/8 = (2 × 5)/(8 × 5) = 10/40",
    "1 3/10 > 1 2/8"])
W("M5 L28 PS 3", "missing_part", kind="solved", whole="3", part="2 5/8", solution=[
    "5/8 + 3/8 makes 1",
    "3/8"])

# ------------------------------------------------------------------ Lesson 29 (TE pp. 387-398)
W("M5 L29 CD P1 sum", "frac_estimate_sum", x="3 1/5", y="4 8/9", solution=[
    "3 1/5 is 1/5 more than 3: round down to 3",
    "4 8/9 is 1/9 less than 5: round up to 5",
    "number line from 3 to 5 with 3 1/5 and 4 8/9 marked",
    "3 + 5 = 8"])
W("M5 L29 CD P1 difference", "frac_estimate_difference", x="4 8/9", y="3 1/5", solution=[
    "round to 5 and 3",
    "5 − 3 = 2",
    "the number line shows 3 1/5 and 4 8/9 less than 2 apart, so the difference is a little less than 2"])
W("M5 L29 CD P2", "frac_estimate_sum", x="8 9/10", y="2 4/8", solution=[
    "8 9/10 rounded to the nearest one: 9",
    "2 4/8 = 2 1/2, kept as it is",
    "number line: from 9 a jump of 2 to 11, then 1/2 to 11 1/2",
    "9 + 2 1/2 = 11 + 1/2 = 11 1/2",
    "8 9/10 was rounded up by 1/10, so the actual sum is 1/10 less than the estimate"])
W("M5 L29 CD P3", "frac_estimate_difference", x="15/4", y="22/7", solution=[
    ["15/4 = (3 × 4/4) + 3/4 = 3 3/4; 22/7 = (3 × 7/7) + 1/7 = 3 1/7",
     "to the nearest one: 3 1/7 rounds to 3 and 3 3/4 to 4; 4 − 3 = 1"],
    ["15/4 = (3 × 4/4) + 3/4 = 3 3/4; 22/7 = (3 × 7/7) + 1/7 = 3 1/7",
     "to the nearest half: 3 3/4 rounds to 3 1/2 and 3 1/7 to 3; the estimated difference is 1/2"],
])
W("M5 L29 CD P4 sum", "frac_estimate_sum", x="18 7/12", y="17 3/8", solution=[
    "18 7/12 is close to 18 1/2; 17 3/8 is close to 17 1/2",
    "18 1/2 + 17 1/2 = 35 + (1/2 + 1/2) = 36"])
W("M5 L29 CD P4 difference", "frac_estimate_difference", x="18 7/12", y="17 3/8", solution=[
    "rounding to 19 and 17 rounds one up and one down, which makes the difference bigger",
    "count up from 17 1/2 to 18 1/2: two halves, which make 1"])
for _p, _op, _x, _y, _sol in [
        ("1a", "sum", "2 1/12", "1 7/8", ["2 1/12 and 1 7/8 are both close to 2", "2 + 2 = 4"]),
        ("1b", "sum", "1 11/12", "5 3/4", ["1 11/12 is a little less than 2", "5 3/4 is a little less than 6", "2 + 6 = 8"]),
        ("1c", "difference", "8 7/8", "2 1/9", ["number line from 0 to 9: 2 1/9 rounded to 2 and 8 7/8 to 9, the estimated difference bracketed",
                                              "9 − 2 = 7"]),
        ("1d", "difference", "6 1/8", "2 1/12", ["number line from 0 to 7: 2 1/12 rounded to 2 and 6 1/8 to 6, the estimated difference bracketed",
                                                "6 − 2 = 4"]),
        ("1e", "sum", "3 3/8", "5 1/9", ["3 3/8 is close to 3 1/2", "5 1/9 is close to 5", "3 1/2 + 5 = 8 1/2"]),
        ("2a", "sum", "16/5", "11/4", ["16/5 = (3 × 5/5) + 1/5 = 3 1/5", "11/4 = (2 × 4/4) + 3/4 = 2 3/4",
                                       "each rounded to the nearest whole: 3 + 3 = 6"]),
        ("2b", "difference", "17/3", "15/7", ["17/3 = (5 × 3/3) + 2/3 = 5 2/3", "15/7 = (2 × 7/7) + 1/7 = 2 1/7",
                                              "5 1/2 − 2 = 3 1/2",
                                              "number line from 0 to 6: from 2 to 5 1/2 bracketed as 3 1/2"]),
        ("2c", "sum", "59/10", "26/10", ["59/10 is close to 60/10; 60/10 = 6", "26/10 = 10/10 + 10/10 + 6/10 = 2 6/10",
                                         "2 6/10 is close to 2 1/2", "6 + 2 1/2 = 8 1/2"]),
        ("4a", "sum", "14 3/4", "29 11/12", ["15 + 30 = 45"]),
        ("4b", "sum", "3 5/12", "54 5/8", ["3 1/2 + 54 1/2 = 57 + 1 = 58"]),
        ("4c", "difference", "17 4/5", "8 7/12", ["18 − 8 1/2 = 9 1/2", "counting up: 8 1/2 + 1/2 → 9, + 9 → 18"]),
        ("4d", "difference", "65/8", "37/6", ["65/8 ≈ 64/8; 64/8 = 8", "37/6 ≈ 36/6; 36/6 = 6", "8 − 6 = 2"])]:
    W(f"M5 L29 PS {_p}", f"frac_estimate_{_op}", kind="solved", x=_x, y=_y, solution=_sol)
W("M5 L29 PS 3", "estimate_closer", kind="solved", expr="8 5/8 − 2 1/3", estimates=["7", "6 1/2"], solution=[
    "number line from 0 to 9 with 2 1/3 and 8 5/8 marked; 2 to 9 bracketed for the first estimate, 2 to 8 1/2 for the second",
    "the first estimate is 9 − 2 = 7: one number rounded up and the other down, which makes a greater difference",
    "the second: 8 5/8 is close to 8 1/2; 8 1/2 − 2 = 6 1/2",
    "the second is closer, since both numbers were rounded down just a little"])

# ------------------------------------------------------------------ Lesson 30 (TE pp. 399-412)
W("M5 L30 AP A", "mixed_sum", kind="solved", unit="mixed", xs=["2 m 70 cm", "87 cm"], solution=[
    "tape diagram: parts 2 m 70 cm and 87 cm, the whole marked L",
    "87 cm split into 30 cm and 57 cm",
    "2 m 70 cm + 87 cm = 2 m 100 cm + 57 cm = 3 m 57 cm"])
W("M5 L30 AP B", "mixed_sum", kind="solved", unit="mixed", xs=["2 m 70 cm", "87 cm"], solution=[
    "2 m 70 cm + 87 cm = 2 m + 157 cm",
    "157 cm split into 100 cm and 57 cm",
    "2 m + 157 cm = 3 m 57 cm"])
W("M5 L30 CD P1 2 3/8+3/8", "frac_sum", xs=["2 3/8", "3/8"], solution=[
    "in unit form: 2 ones 3 eighths + 3 eighths; add like units",
    "2 ones 3 eighths + 3 eighths = 2 ones 6 eighths",
    "2 6/8",
    "number line from 2 to 3 in eighths: from 2 3/8 a jump of 3/8 to 2 6/8"])
W("M5 L30 CD P1 2 3/8+5/8", "frac_sum", xs=["2 3/8", "5/8"], solution=[
    "2 ones and 8 eighths",
    "number line from 2 to 3 in eighths: from 2 3/8 a jump of 5/8 to 3",
    "3/8 + 5/8 = 8/8 = 1",
    "3"])
W("M5 L30 CD P2 1/4", "frac_missing_addend", a="1/4", s="1", solution=[
    "4 fourths make 1",
    "1 fourth + 3 fourths = 4 fourths",
    "3/4"])
W("M5 L30 CD P2 3/8", "frac_missing_addend", a="3/8", s="1", solution=[
    "3 + ? = 8: 5",
    "5/8"])
W("M5 L30 CD P2 3 1/8", "frac_missing_addend", a="3 1/8", s="4", solution=[
    "1/8 + 7/8 = 8/8",
    "3 + 8/8 = 4",
    "7/8",
    "number line from 3 to 4 in eighths: from 3 1/8 a jump of 7/8 to 4"])
W("M5 L30 CD P3", "frac_sum", xs=["5 2/4", "3/4"], solution=[
    "the ones: 5; the fourths: 5/4",
    "number bond: 5/4 split into 4/4 and 1/4",
    "5 2/4 + 3/4 = 5 + 5/4 = 5 + 4/4 + 1/4 = 6 1/4"])
W("M5 L30 CD P4", "frac_sum", xs=["5 2/4", "3/4"], solution=[
    "2/4 more makes 5 2/4 the next whole number",
    "number bond: 3/4 split into 2/4 and 1/4",
    "5 2/4 + 2/4 = 6",
    "6 + 1/4 = 6 1/4",
    "arrows: 5 2/4 → (+2/4) 6 → (+1/4) 6 1/4"])
W("M5 L30 PS 1a", "frac_sum", kind="solved", xs=["3 1/4", "1/4"], solution=["3 1/4 + 1/4 = 3 2/4"])
W("M5 L30 PS 1b", "frac_sum", kind="solved", xs=["7 3/4", "1/4"], solution=["7 3/4 + 1/4 = 7 4/4 = 8"])
W("M5 L30 PS 1c", "frac_sum", kind="solved", xs=["3/8", "5 2/8"], solution=["3/8 + 5 2/8 = 5 5/8"])
W("M5 L30 PS 1d", "frac_sum", kind="solved", xs=["1/8", "6 7/8"], solution=["1/8 + 6 7/8 = 6 8/8 = 7"])
for _p, _a, _s, _r in [("a", "4 7/8", "5", "1/8"), ("b", "7 2/5", "8", "3/5"), ("c", "2 1/6", "3", "5/6"),
                       ("d", "11 1/12", "12", "11/12")]:
    W(f"M5 L30 PS 2{_p}", "frac_missing_addend", kind="solved", a=_a, s=_s, solution=[
        f"arrow: {_a} → (+{_r}) {_s}",
        _r])
W("M5 L30 PS 3a", "frac_sum", kind="solved", xs=["2 3/4", "2/4"], solution=[
    "number bond: 2/4 split into 1/4 and 1/4",
    "arrows: 2 3/4 → (+1/4) 3 → (+1/4) 3 1/4"])
W("M5 L30 PS 3b", "frac_sum", kind="solved", xs=["3 3/5", "3/5"], solution=[
    "number bond: 3/5 split into 2/5 and 1/5",
    "arrows: 3 3/5 → (+2/5) 4 → (+1/5) 4 1/5"])
for _p, _xs, _sol in [
        ("a", ["4 2/3", "2/3"], ["4 2/3 + 2/3 = 4 4/3", "number bond: 4/3 split into 1 and 1/3", "4 4/3 = 5 1/3"]),
        ("b", ["3 3/5", "4/5"], ["number bond: 4/5 split into 2/5 and 2/5", "3 3/5 + 4/5 = 4 + 2/5 = 4 2/5"]),
        ("c", ["5 4/6", "5/6"], ["number bond: 5/6 split into 2/6 and 3/6", "5 4/6 + 5/6 = 6 + 3/6 = 6 3/6 = 6 1/2"]),
        ("d", ["7/8", "6 4/8"], ["number bond: 7/8 split into 3/8 and 4/8", "7/8 + 6 4/8 = 7 + 3/8 = 7 3/8"]),
        ("e", ["7/10", "7 9/10"], ["number bond: 7/10 split into 6/10 and 1/10",
                                   "7/10 + 7 9/10 = 8 + 6/10 = 8 6/10 = 8 3/5"]),
        ("f", ["9 7/12", "11/12"], ["number bond: 11/12 split into 5/12 and 6/12",
                                    "9 7/12 + 11/12 = 10 + 6/12 = 10 6/12 = 10 1/2"]),
        ("g", ["2 70/100", "87/100"], ["number bond: 87/100 split into 30/100 and 57/100",
                                       "2 70/100 + 87/100 = 3 57/100"]),
        ("h", ["50/100", "16 78/100"], ["number bond: 78/100 split into 50/100 and 28/100",
                                        "50/100 + 16 78/100 = 17 + 28/100 = 17 28/100"])]:
    W(f"M5 L30 PS 4{_p}", "frac_sum", kind="solved", xs=_xs, solution=_sol)

# ------------------------------------------------------------------ Lesson 31 (TE pp. 413-426)
W("M5 L31 AP A", "mixed_sum", kind="solved", unit="mixed", xs=["2 m 80 cm", "3 m 87 cm"], solution=[
    "tape diagram: parts 2 m 80 cm and 3 m 87 cm, the whole marked L",
    "3 m 87 cm split into 20 cm and 3 m 67 cm",
    "2 m 80 cm + 3 m 87 cm = 3 m + 3 m 67 cm = 6 m 67 cm"])
W("M5 L31 AP B", "mixed_sum", kind="solved", unit="mixed", xs=["2 m 80 cm", "3 m 87 cm"], solution=[
    "2 m 80 cm + 3 m 87 cm = 5 m + 167 cm",
    "167 cm split into 100 cm and 67 cm",
    "= 6 m 67 cm"])
W("M5 L31 CD P1 2 1/8+1 5/8", "frac_sum", xs=["2 1/8", "1 5/8"], solution=[
    "in unit form: 2 ones 1 eighth + 1 one 5 eighths; add like units",
    "3 ones",
    "6 eighths",
    "3 6/8"])
W("M5 L31 CD P1 2 3/4+3 1/4", "frac_sum", xs=["2 3/4", "3 1/4"], solution=[
    "2 3/4 + 3 1/4 = 2 + 3 + 3/4 + 1/4 = 5 + 4/4 = 5 + 1 = 6",
    "shorter: 2 3/4 + 3 1/4 = 5 4/4 = 6"])
W("M5 L31 CD P2", "frac_sum", xs=["2 5/8", "3 5/8"], solution=[
    "the ones: 5; the eighths: 10/8",
    "number bond: 10/8 split into 8/8 and 2/8",
    "2 5/8 + 3 5/8 = 5 + 10/8 = 5 + 8/8 + 2/8 = 6 2/8",
    "number line from 0 to 7: jumps of 2 and 3 to 5, then 5/8 and 5/8 to 6 2/8",
    "another number line from 2 to 7: from 2 5/8 a jump of 3, then a jump of 10/8 to 6 2/8"])
W("M5 L31 CD P3 5 5/8+6 5/8", "frac_sum", xs=["5 5/8", "6 5/8"], solution=[
    "5 + 6 = 11",
    "5 5/8 + 6 5/8 = 11 5/8 + 5/8",
    "11 5/8 needs 3/8 to make 12; number bond: 5/8 split into 3/8 and 2/8",
    "arrows: 11 5/8 → (+3/8) 12 → (+2/8) 12 2/8",
    "= 11 5/8 + 3/8 + 2/8 = 12 2/8"])
W("M5 L31 CD P3 three addends", "frac_sum", xs=["4 2/3", "3 1/3", "5 2/3"], solution=[
    "the ones: 12; the thirds: 5/3",
    "4 2/3 + 3 1/3 + 5 2/3 = 12 + 5/3 = 13 2/3"])
W("M5 L31 CD P4 A", "frac_sum", xs=["4 7/12", "16 9/12"], solution=[
    "4 7/12 + 16 9/12 = 21 4/12"])
W("M5 L31 CD P4 B", "frac_sum", xs=["4 7/12", "16 9/12"], solution=[
    "4 7/12 + 16 9/12 = 20 + 16/12",
    "= 20 + 1 + 4/12",
    "= 21 4/12"])
W("M5 L31 CD P4 C", "frac_sum", xs=["4 7/12", "16 9/12"], solution=[
    "4 7/12 + 16 9/12 = 20 7/12 + 9/12",
    "number bond: 9/12 split into 5/12 and 4/12",
    "= 21 4/12"])
for _p, _xs, _sol in [
        ("1a", ["3 1/3", "2 2/3"], ["number bonds: 3 1/3 split into 3 and 1/3; 2 2/3 into 2 and 2/3",
                                    "3 1/3 + 2 2/3 = 5 + 3/3 = 5 + 1 = 6"]),
        ("1b", ["4 1/4", "3 2/4"], ["number bonds: 4 1/4 split into 4 and 1/4; 3 2/4 into 3 and 2/4",
                                    "4 1/4 + 3 2/4 = 7 + 3/4 = 7 3/4"]),
        ("1c", ["2 2/6", "6 4/6"], ["number bonds: 2 2/6 split into 2 and 2/6; 6 4/6 into 6 and 4/6",
                                    "2 2/6 + 6 4/6 = 8 + 6/6 = 8 + 1 = 9"]),
        ("2a", ["2 4/5", "1 2/5"], ["2 4/5 + 1 2/5 = 3 + 6/5", "number bond: 6/5 split into 5/5 and 1/5",
                                    "number line from 2 to 5 in fifths: from 3 a jump of 5/5 to 4, then 1/5", "= 4 1/5"]),
        ("2b", ["1 3/4", "3 3/4"], ["1 3/4 + 3 3/4 = 4 + 6/4", "number bond: 6/4 split into 4/4 and 2/4",
                                    "number line from 1 to 6: from 4 a jump of 4/4 to 5, then 2/4", "= 5 2/4"]),
        ("2c", ["3 3/8", "2 6/8"], ["3 3/8 + 2 6/8 = 5 + 9/8", "number bond: 9/8 split into 8/8 and 1/8",
                                    "number line from 3 to 7: from 5 a jump of 8/8 to 6, then 1/8", "= 6 1/8"]),
        ("3a", ["2 4/6", "1 5/6"], ["2 4/6 + 1 5/6 = 3 4/6 + 5/6", "number bond: 5/6 split into 2/6 and 3/6",
                                    "arrows: 3 4/6 → (+2/6) 4 → (+3/6) 4 3/6"]),
        ("3b", ["1 3/4", "3 3/4"], ["1 3/4 + 3 3/4 = 4 3/4 + 3/4", "number bond: 3/4 split into 1/4 and 2/4",
                                    "arrows: 4 3/4 → (+1/4) 5 → (+2/4) 5 2/4"]),
        ("3c", ["3 3/8", "2 6/8"], ["3 3/8 + 2 6/8 = 5 3/8 + 6/8", "number bond: 6/8 split into 5/8 and 1/8",
                                    "arrows: 5 3/8 → (+5/8) 6 → (+1/8) 6 1/8"]),
        ("4a", ["1 3/5", "3 4/5"], ["number bonds: 1 3/5 split into 1 and 3/5; 3 4/5 into 3 and 4/5",
                                    "1 3/5 + 3 4/5 = 4 + 7/5 = 4 + 1 2/5 = 5 2/5"]),
        ("4b", ["2 6/8", "3 7/8"], ["number bonds: 2 6/8 split into 2 and 6/8; 3 7/8 into 3 and 7/8",
                                    "2 6/8 + 3 7/8 = 5 + 13/8 = 5 + 1 5/8 = 6 5/8"]),
        ("4c", ["3 8/12", "2 7/12"], ["3 8/12 + 2 7/12 = 5 8/12 + 7/12", "number bond: 7/12 split into 4/12 and 3/12",
                                      "arrows: 5 8/12 → (+4/12) 6 → (+3/12) 6 3/12"])]:
    W(f"M5 L31 PS {_p}", "frac_sum", kind="solved", xs=_xs, solution=_sol)

# ------------------------------------------------------------------ Lesson 32 (TE pp. 426-437)
W("M5 L32 AP A", "mixed_difference", kind="solved", unit="mixed", a="2 m 65 cm", b="87 cm", solution=[
    "tape diagram: the whole 2 m 65 cm, parts R and 87 cm",
    "87 cm split into 65 cm and 22 cm",
    "2 m 65 cm − 87 cm = 2 m − 22 cm = 1 m 78 cm"])
W("M5 L32 AP B", "mixed_difference", kind="solved", unit="mixed", a="2 m 65 cm", b="87 cm", solution=[
    "2 m 65 cm split into 200 cm and 65 cm",
    "2 m 65 cm − 87 cm = 265 cm − 87 cm = 178 cm",
    "178 cm split into 1 m and 78 cm: 1 m 78 cm"])
W("M5 L32 AP C", "mixed_difference", kind="solved", unit="mixed", a="2 m 65 cm", b="87 cm", solution=[
    "2 m 65 cm split into 1 m 65 cm and 1 m",
    "1 m − 87 cm = 13 cm",
    "1 m 65 cm + 13 cm = 1 m 78 cm"])
W("M5 L32 CD P1 3 4/5-3/5", "frac_difference", x="3 4/5", y="3/5", solution=[
    "number bond: 3 4/5 split into 3 and 4/5",
    "3/5 is taken from 4/5",
    "3 4/5 − 3/5 = 3 1/5",
    "number line from 3 to 4 in fifths: from 3 4/5 back 3/5 to 3 1/5"])
W("M5 L32 CD P1 4 9/10-3/10", "frac_difference", x="4 9/10", y="3/10", solution=[
    "number line from 4 to 5 in tenths: from 4 9/10 back 1/10 three times to 4 6/10",
    "9 tenths − 3 tenths = 6 tenths",
    "4 9/10 − 3/10 = 4 6/10"])
W("M5 L32 CD P1 4 1/5-2/5", "frac_difference", x="4 1/5", y="2/5", solution=[
    "number line from 3 to 5 in fifths: from 4 1/5 back 1/5 to 4, then back 1/5 to 3 4/5",
    "arrows: 4 1/5 → (−1/5) 4 → (−1/5) 3 4/5",
    "4 1/5 − 2/5 = 3 4/5"])
W("M5 L32 CD P2 4 1/5-3/5", "frac_difference", x="4 1/5", y="3/5", solution=[
    "number bond: 3/5 split into 1/5 and 2/5",
    "number line from 3 to 5 in fifths: from 4 1/5 back 1/5 to 4",
    "3 5/5 − 2/5 = 3 3/5: 1 − 2/5 is 3/5, so 4 − 2/5 is 3 3/5",
    "arrows: 4 1/5 → (−1/5) 4 → (−2/5) 3 3/5",
    "4 1/5 − 3/5 = 3 3/5"])
W("M5 L32 CD P2 3 3/5-4/5", "frac_difference", x="3 3/5", y="4/5", solution=[
    "number bond: 4/5 split into 3/5 and 1/5",
    "3 3/5 − 3/5 = 3",
    "3 − 1/5 = 2 4/5",
    "number line from 2 to 4 in fifths: from 3 3/5 back 3/5 to 3, then back 1/5 to 2 4/5",
    "arrows: 3 3/5 → (−3/5) 3 → (−1/5) 2 4/5"])
W("M5 L32 CD P3", "frac_difference", x="3 1/5", y="3/5", solution=[
    "not enough fifths to take 3/5 from 1/5",
    "number bond: 3 1/5 split into 2 1/5 and 1",
    "1 − 3/5 = 2/5",
    "3 1/5 − 3/5 = 2 1/5 + 2/5 = 2 3/5",
    "arrows: 1 → (−3/5) 2/5 → (+2 1/5) 2 3/5"])
W("M5 L32 Debrief", "frac_difference", x="3 1/5", y="3/5", solution=[
    "add 2/5 to both the total and the part subtracted",
    "3 1/5 − 3/5 = 3 3/5 − 1",
    "3 3/5 − 1 = 2 3/5"])
for _p, _x, _y, _sol in [
        ("1a", "3 3/4", "1/4", ["3 3/4 − 1/4 = 3 2/4", "number line from 3 to 4 in fourths: from 3 3/4 back 1/4 to 3 2/4"]),
        ("1b", "4 7/10", "3/10", ["4 7/10 − 3/10 = 4 4/10",
                                  "number line from 4 to 5 in tenths: from 4 7/10 back 1/10 three times to 4 4/10"]),
        ("1c", "5 1/3", "2/3", ["arrows: 5 1/3 → (−1/3) 5 → (−1/3) 4 2/3", "5 1/3 − 2/3 = 4 2/3"]),
        ("1d", "9 3/5", "4/5", ["arrows: 9 3/5 → (−3/5) 9 → (−1/5) 8 4/5", "9 3/5 − 4/5 = 8 4/5"]),
        ("2a", "5 3/5", "4/5", ["number bond: 4/5 split into 3/5 and 1/5",
                                "arrows: 5 3/5 → (−3/5) 5 → (−1/5) 4 4/5", "5 3/5 − 4/5 = 4 4/5"]),
        ("2b", "4 1/4", "2/4", ["number bond: 2/4 split into 1/4 and 1/4",
                                "arrows: 4 1/4 → (−1/4) 4 → (−1/4) 3 3/4", "4 1/4 − 2/4 = 3 3/4"]),
        ("2c", "5 1/3", "2/3", ["number bond: 2/3 split into 1/3 and 1/3",
                                "number line from 4 to 6 in thirds: from 5 1/3 back 1/3 to 5, then back 1/3 to 4 2/3",
                                "5 1/3 − 2/3 = 4 2/3"]),
        ("2d", "2 3/8", "5/8", ["number bond: 5/8 split into 3/8 and 2/8",
                                "number line from 1 to 3 in eighths: from 2 3/8 back 3/8 to 2, then back 2/8 to 1 6/8",
                                "2 3/8 − 5/8 = 1 6/8"])]:
    W(f"M5 L32 PS {_p}", "frac_difference", kind="solved", x=_x, y=_y, solution=_sol)
W("M5 L32 PS 3a", "frac_difference", x="3 1/8", y="3/8", solution=[
    "number bond: 3 1/8 split into 2 1/8 and 1",
    "3 1/8 − 3/8 = 2 1/8 + 5/8 = 2 6/8"])
for _p, (_w, _n, _y, _d) in zip("bcdefghij", [(5, 1, 7, 8), (5, 3, 4, 5), (5, 4, 5, 6), (6, 4, 7, 12), (9, 1, 5, 8),
                                               (7, 1, 5, 6), (8, 3, 4, 10), (12, 3, 4, 5), (11, 2, 5, 6)]):
    W(f"M5 L32 PS 3{_p}", "frac_difference", kind="solved", x=f"{_w} {_n}/{_d}", y=f"{_y}/{_d}", solution=[
        f"number bond: {_w} {_n}/{_d} split into {_w - 1} {_n}/{_d} and 1",
        f"{_w} {_n}/{_d} − {_y}/{_d} = {_w - 1} {_n}/{_d} + {_d - _y}/{_d} = {_w - 1} {_n + _d - _y}/{_d}"])

# ------------------------------------------------------------------ Lesson 33 (TE pp. 438-450)
W("M5 L33 AP A", "mixed_difference", kind="solved", unit="any", a="4 kg 125 g", b="3 kg 250 g", solution=[
    "tape diagrams: 3 kg 250 g and 4 kg 125 g, the difference marked m",
    "4 kg 125 g − 3 kg 250 g = m",
    "arrows: 3 kg 250 g → (+750 g) 4 kg → (+125 g) 4 kg 125 g",
    "750 g + 125 g = 875 g"])
W("M5 L33 AP B", "mixed_difference", kind="solved", unit="any", a="4 kg 125 g", b="3 kg 250 g", solution=[
    "4 kg 125 g split into 3 kg and 1,125 g",
    "4 kg 125 g − 3 kg 250 g = 1,125 g − 250 g = 875 g"])
W("M5 L33 CD P1", "frac_difference", x="4 3/8", y="2 5/8", solution=[
    "count up from 2 5/8: 2 5/8 + 3/8 = 3",
    "3 + 1 = 4",
    "4 + 3/8 = 4 3/8",
    "number line from 2 to 5 in eighths: jumps +3/8, +1, +3/8",
    "arrows: 2 5/8 → (+3/8) 3 → (+1) 4 → (+3/8) 4 3/8",
    "3/8 + 1 + 3/8 = 1 6/8"])
W("M5 L33 CD P2", "frac_difference", x="11 1/5", y="2 3/5", solution=[
    "subtract the ones first: 11 1/5 − 2 3/5 = 9 1/5 − 3/5",
    "number bond: 3/5 split into 1/5 and 2/5",
    "arrows: 9 1/5 → (−1/5) 9 → (−2/5) 8 3/5",
    "9 1/5 − 3/5 = 9 − 2/5 = 8 3/5",
    "number line from 8 to 12 in fifths: from 11 1/5 back 2 to 9 1/5, then back 3/5 to 8 3/5"])
W("M5 L33 CD P3", "frac_difference", x="11 1/5", y="2 3/5", solution=[
    "11 1/5 − 2 3/5 = 9 1/5 − 3/5",
    "number bond: 9 1/5 split into 8 1/5 and 1",
    "1 − 3/5 = 2/5",
    "8 1/5 + 2/5 = 8 3/5"])
W("M5 L33 PS 1a", "frac_difference", kind="solved", x="3 1/3", y="1 2/3", solution=[
    "related addition: 1 2/3 + ? = 3 1/3",
    "number line from 1 to 4 in thirds: from 1 2/3 jumps +1/3 to 2, +1 to 3, +1/3 to 3 1/3",
    "1 2/3 + 1 2/3 = 3 1/3",
    "3 1/3 − 1 2/3 = 1 2/3"])
W("M5 L33 PS 1b", "frac_difference", kind="solved", x="5 1/4", y="2 3/4", solution=[
    "arrows: 2 3/4 → (+1/4) 3 → (+2) 5 → (+1/4) 5 1/4",
    "2 3/4 + 2 2/4 = 5 1/4",
    "5 1/4 − 2 3/4 = 2 2/4"])
for _p, _x, _y, _a, _b, _c, _d, _r, _top in [
        ("a", "3 1/4", "1 3/4", "2 1/4", "3/4", "1/4", "2/4", "1 2/4", 4),
        ("b", "4 1/5", "2 4/5", "2 1/5", "4/5", "1/5", "3/5", "1 2/5", 5),
        ("c", "5 3/7", "3 6/7", "2 3/7", "6/7", "3/7", "3/7", "1 4/7", 6)]:
    _wy = _y.split()[0]
    W(f"M5 L33 PS 2{_p}", "frac_difference", kind="solved", x=_x, y=_y, solution=[
        f"{_x} − {_y} = {_a} − {_b} = {_r}",
        f"number bond: {_b} split into {_c} and {_d}",
        f"number line from 1 to {_top}: from {_x} back {_wy} to {_a}, back {_c} to {_a.split()[0]}, back {_d} to {_r}"])
for _p, _x, _y, _m, _f, _rest, _sol in [
        ("a", "5 3/5", "2 4/5", "3 3/5", "4/5", "2 3/5", "2 3/5 + 1/5 = 2 4/5"),
        ("b", "4 3/6", "3 5/6", "1 3/6", "5/6", "3/6", "3/6 + 1/6 = 4/6"),
        ("c", "8 3/10", "2 7/10", "6 3/10", "7/10", "5 3/10", "5 3/10 + 3/10 = 5 6/10")]:
    W(f"M5 L33 PS 3{_p}", "frac_difference", kind="solved", x=_x, y=_y, solution=[
        f"{_x} − {_y} = {_m} − {_f}",
        f"number bond: {_m} split into {_rest} and 1",
        f"= {_sol}"])
W("M5 L33 PS 4a", "frac_difference", kind="solved", x="6 1/4", y="3 3/4", solution=[
    "arrows: 3 3/4 → (+1/4) 4 → (+2) 6 → (+1/4) 6 1/4",
    "6 1/4 − 3 3/4 = 2 2/4"])
W("M5 L33 PS 4b", "frac_difference", kind="solved", x="5 1/8", y="2 7/8", solution=[
    "arrows: 2 7/8 → (+1/8) 3 → (+2) 5 → (+1/8) 5 1/8",
    "5 1/8 − 2 7/8 = 2 2/8"])
W("M5 L33 PS 4c", "frac_difference", kind="solved", x="8 3/12", y="3 8/12", solution=[
    "8 3/12 − 3 8/12 = 5 3/12 − 8/12",
    "number bond: 5 3/12 split into 4 3/12 and 1",
    "= 4 3/12 + 4/12 = 4 7/12"])
W("M5 L33 PS 4d", "frac_difference", kind="solved", x="5 1/100", y="2 97/100", solution=[
    "arrows: 2 97/100 → (+3/100) 3 → (+2) 5 → (+1/100) 5 1/100",
    "5 1/100 − 2 97/100 = 2 4/100"])

# ------------------------------------------------------------------ Lesson 34 (TE pp. 450-461)
W("M5 L34 AP A", "frac_difference", kind="solved", x="4 1/8", y="2/8", solution=[
    "tape diagram: the whole 4 1/8, parts ? and 2/8",
    "arrows: 4 1/8 → (−1/8) 4 → (−1/8) 3 7/8"])
W("M5 L34 AP B", "frac_difference", kind="solved", x="4 1/8", y="2/8", solution=[
    "number bond: 2/8 split into 1/8 and 1/8",
    "4 1/8 − 2/8 = 4 − 1/8 = 3 7/8"])
W("M5 L34 AP C", "frac_difference", kind="solved", x="4 1/8", y="2/8", solution=[
    "number bond: 4 1/8 split into 3 1/8 and 1",
    "4 1/8 − 2/8 = 3 1/8 + 6/8 = 3 7/8"])
W("M5 L34 CD P1", "frac_difference", x="8 1/10", y="8/10", solution=[
    "not enough tenths to take 8 tenths",
    "number bond: 8 1/10 split into 7 and 11/10 (7 ones 11 tenths)",
    "8 1/10 − 8/10 = 7 11/10 − 8/10 = 7 3/10",
    "number line from 7 to 9 in tenths: 8 1/10 renamed 7 11/10, one jump back 8/10 to 7 3/10"])
W("M5 L34 CD P2", "frac_difference", x="11 1/5", y="2 3/5", solution=[
    "subtract the ones: 11 1/5 − 2 3/5 = 9 1/5 − 3/5",
    "number bond: 9 1/5 split into 8 and 6/5 (8 ones 6 fifths)",
    "8 6/5 − 3/5 = 8 3/5",
    "number line from 8 to 12 in fifths: from 11 1/5 back 2 to 9 1/5 (= 8 6/5), then back 3/5 to 8 3/5"])
W("M5 L34 CD P3", "frac_difference", x="4 1/5", y="2 4/5", solution=[
    "subtract the ones: 4 1/5 − 2 4/5 = 2 1/5 − 4/5",
    "rename 2 1/5 as 1 6/5 and subtract 4/5",
    "arrows: 4 1/5 → (−2) 2 1/5 → (−4/5) 1 2/5"])
W("M5 L34 Debrief 3c", "frac_difference", x="8 3/12", y="3 8/12", solution=[
    "add 4/12 to the total and to the part subtracted",
    "8 3/12 − 3 8/12 = 8 7/12 − 4 = 4 7/12"])
for _p, _x, _y, _w, _f, _r in [("1a", "4 1/3", "2/3", "3", "4/3", "3 2/3"), ("1b", "5 2/4", "3/4", "4", "6/4", "4 3/4"),
                               ("1c", "8 3/5", "4/5", "7", "8/5", "7 4/5")]:
    W(f"M5 L34 PS {_p}", "frac_difference", kind="solved", x=_x, y=_y, solution=[
        f"number bond: {_x} split into {_w} and {_f}",
        f"{_x} − {_y} = {_w} {_f} − {_y} = {_r}"])
W("M5 L34 PS 2a", "frac_difference", x="3 1/4", y="1 3/4", solution=[
    "subtract the ones: 3 1/4 − 1 3/4 = 2 1/4 − 3/4",
    "number bond: 2 1/4 split into 1 and 5/4",
    "= 1 2/4"])
for _p, _x, _y, _m, _w, _f, _fy, _r in [
        ("b", "4 2/5", "1 3/5", "3 2/5", "2", "7/5", "3/5", "2 4/5"),
        ("c", "5 2/6", "3 5/6", "2 2/6", "1", "8/6", "5/6", "1 3/6"),
        ("d", "9 3/5", "2 4/5", "7 3/5", "6", "8/5", "4/5", "6 4/5")]:
    W(f"M5 L34 PS 2{_p}", "frac_difference", kind="solved", x=_x, y=_y, solution=[
        f"subtract the ones: {_x} − {_y} = {_m} − {_fy}",
        f"number bond: {_m} split into {_w} and {_f}",
        f"= {_r}"])
W("M5 L34 PS 3a", "frac_difference", kind="solved", x="7 3/8", y="2 5/8", solution=[
    "arrows: 7 3/8 → (−2) 5 3/8 → (−5/8) 4 6/8",
    "7 3/8 − 2 5/8 = 4 6/8"])
for _p, _x, _y, _a, _w, _f, _yy, _r in [
        ("b", "6 4/10", "3 8/10", "5 14/10", "5", "14/10", "3 8/10", "2 6/10"),
        ("c", "8 3/12", "3 8/12", "5 3/12", "4", "15/12", "8/12", "4 7/12"),
        ("d", "14 2/50", "6 43/50", "13 52/50", "13", "52/50", "6 43/50", "7 9/50")]:
    _bond = _x if _p in "bd" else _a
    W(f"M5 L34 PS 3{_p}", "frac_difference", kind="solved", x=_x, y=_y, solution=[
        f"number bond: {_bond} split into {_w} and {_f}",
        f"{_x} − {_y} = {_a} − {_yy} = {_r}"])

# ------------------------------------------------------------------ Lesson 35 (TE pp. 465-476)
W("M5 L35 AP scarves", "full_groups_of_total", kind="solved", xs=["54 cm", "54 cm", "54 cm"], size="1 m", solution=[
    "tape diagram: 3 units of 54 cm, the whole marked ?",
    "3 × (54 cm) = (3 × 54) cm = 162 cm = 1 m 62 cm",
    "1"])
W("M5 L35 AP more", "to_next_group", kind="solved", xs=["54 cm", "54 cm", "54 cm"], size="1 m", solution=[
    "3 × (54 cm) = (3 × 54) cm = 162 cm = 1 m 62 cm",
    "62 + ? = 100",
    "38 cm"])
W("M5 L35 CD P1 cm", "groups_total", k=4, x="3 cm", solution=[
    "4 × (3 cm) = (4 × 3) cm = 12 cm"])
W("M5 L35 CD P1 fifths", "whole_times_frac", k=4, x="3/5", solution=[
    "in unit form: 4 × (3 fifths) = (4 × 3) fifths = 12 fifths",
    "tape diagram: 12 units of 1/5, bracketed in 4 groups of 3 fifths"])
W("M5 L35 CD P2 4x3/5", "whole_times_frac", k=4, x="3/5", solution=[
    "4 × 3 fifths = 12 fifths",
    "4 × (3 × 1/5) = (4 × 3) × 1/5 = 12/5",
    "4 × 3/5 = 12/5"])
W("M5 L35 CD P2 5x3/4", "whole_times_frac", k=5, x="3/4", solution=[
    "5 × (3 fourths) = (5 × 3) fourths",
    "5 × 3/4 = (5 × 3)/4 = 15/4"])
W("M5 L35 PS 1a", "times_model_make", kind="solved", expr="4 × 2/5", solution=[
    "tape diagram: 8 units of 1/5, bracketed in 4 groups each labelled 2 fifths",
    "8 fifths = 4 × (2 fifths) = (4 × 2) fifths"])
W("M5 L35 PS 1b", "times_model_make", kind="solved", expr="5 × 2/6", solution=[
    "tape diagram: 10 units of 1/6, bracketed in 5 groups each labelled 2 sixths",
    "10 sixths = 5 × (2 sixths) = (5 × 2) sixths"])
for _p, _k, _n, _d, _u in [("a", 7, 2, 3, "thirds"), ("b", 4, 2, 4, "fourths"), ("c", 16, 3, 8, "eighths"),
                           ("d", 6, 5, 8, "eighths")]:
    W(f"M5 L35 PS 2{_p}", "whole_times_frac", kind="solved", k=_k, x=f"{_n}/{_d}", solution=[
        f"{_k} × {_n} {_u} = {_k * _n} {_u}",
        f"{_k} × {_n}/{_d} = {_k * _n}/{_d}"])
for _p, _k, _n, _d in [("a", 7, 4, 9), ("b", 6, 3, 5), ("c", 8, 3, 4), ("d", 16, 3, 8), ("e", 12, 7, 10),
                       ("f", 3, 54, 100)]:
    W(f"M5 L35 PS 3{_p}", "whole_times_frac", kind="solved", k=_k, x=f"{_n}/{_d}", solution=[
        f"{_k} × {_n}/{_d} = ({_k} × {_n})/{_d} = {_k * _n}/{_d}"])
W("M5 L35 PS 4", "groups_total", kind="solved", k=6, x="3/5", solution=[
    "tape diagram: 6 units, the first labelled 3/5, the whole marked ?",
    "6 × 3/5 = (6 × 3)/5 = 18/5"])

# ------------------------------------------------------------------ Lesson 36 (TE pp. 476-486)
W("M5 L36 AP", "groups_total", kind="solved", k=5, x="5/6", solution=[
    "tape diagram: 5 units of 5/6, the whole marked ?",
    "5 × 5/6 = 25/6",
    "number bond: 25/6 split into 24/6 and 1/6",
    "= 4 1/6"])
W("M5 L36 CD P1", "frac_sum", xs=["5/6"] * 5, solution=[
    "5/6 + 5/6 + 5/6 + 5/6 + 5/6 = 25/6",
    "as multiplication: 5 × 5/6 = 25/6",
    "5 × 5/6 = (5 × 5)/6 = 25/6: 5 × 5 sixths is 25 sixths"])
W("M5 L36 CD P2", "whole_times_frac_mixed", k=6, x="3/8", solution=[
    "in unit form: 6 × (3 eighths) = (6 × 3) eighths",
    "tape diagram: 6 units of 3/8, the whole marked ?",
    "6 × 3/8 = (6 × 3)/8 = 18/8",
    "18/8 = 16/8 + 2/8 = 2 2/8"])
W("M5 L36 CD P3", "containers_for_groups", k=27, x="2/3", c=16, solution=[
    "27 × 2/3 = (27 × 2)/3 = 54/3",
    "how many groups of 3/3 are in 54/3: 3 × ? = 54, so 54 ÷ 3 = ?",
    "54 ÷ 3 = 18: 18 cups",
    "1 container holds 16 and 18 are needed: 2"])
W("M5 L36 PS 1", "repeated_sum_as_product", kind="solved", xs=["3/4"] * 4, solution=[
    "tape diagram: 4 units of 3/4",
    "4 × 3/4"])
W("M5 L36 PS 2", "repeated_sum_as_product", kind="solved", xs=["7/12"] * 3, solution=[
    "tape diagram: 3 units of 7/12",
    "3 × 7/12"])
for _p, _k, _n, _d, _r in [("a", 4, 7, 5, "5 3/5"), ("b", 3, 9, 10, "2 7/10"), ("c", 5, 11, 12, "4 7/12")]:
    W(f"M5 L36 PS 3{_p}", "frac_sum", kind="solved", xs=[f"{_n}/{_d}"] * _k, solution=[
        f"{' + '.join([f'{_n}/{_d}'] * _k)} = {_k} × {_n}/{_d} = ({_k} × {_n})/{_d} = {_k * _n}/{_d} = {_r}"])
W("M5 L36 PS 4a", "whole_times_frac_mixed", kind="solved", k=8, x="2/3", solution=[
    "tape diagram: 8 units of 2/3, the whole marked ?",
    "(8 × 2)/3 = 16/3 = 5 1/3"])
W("M5 L36 PS 4b", "whole_times_frac_mixed", kind="solved", k=12, x="3/4", solution=[
    "12 × 3/4 = (12 × 3)/4 = 36/4 = 9"])
W("M5 L36 PS 4c", "whole_times_frac_mixed", kind="solved", k=50, x="4/5", solution=[
    "50 × 4/5 = (50 × 4)/5 = 200/5 = 40"])
W("M5 L36 PS 4d", "whole_times_frac_mixed", kind="solved", k=26, x="7/8", solution=[
    "26 × 7/8 = (26 × 7)/8",
    "26 × 7 = 182 (written vertically)",
    "182 ÷ 8 by long division: 22 with remainder 6",
    "182/8 = 22 6/8"])
W("M5 L36 PS 5", "groups_total", kind="solved", k=6, x="9/10", solution=[
    "tape diagram: 6 units of 9/10, the whole marked ?",
    "6 × 9/10 = (6 × 9)/10 = 54/10 = 5 4/10"])
W("M5 L36 PS 6", "groups_total", kind="solved", k=14, x="3/4", solution=[
    "tape diagram: 14 units of 3/4, the whole marked ?",
    "14 × 3/4 = (14 × 3)/4 = 42/4 = 10 2/4"])
W("M5 L36 PS 7", "groups_total", kind="solved", k=120, x="3/8", solution=[
    "120 × 3/8 = (120 × 3)/8 = 360/8",
    "360 ÷ 8 by long division: 45",
    "= 45"])
W("M5 L36 Debrief 4b", "whole_times_frac_mixed", k=12, x="3/4", solution=[
    "12 × 3/4 = (12 × 3)/4; 12 and 4 are each divided by 4: (3 × 3)/1",
    "= 9/1 = 9"])

# ------------------------------------------------------------------ Lesson 37 (TE pp. 486-496)
W("M5 L37 AP 1", "groups_total", kind="solved", k=7, x="5/8", solution=[
    "tape diagram: 7 units of 5/8, the whole marked R",
    "R = 7 × 5/8 = 7 × 5 × 1/8",
    "= 35 × 1/8",
    "= 35/8",
    "= 4 3/8"])
W("M5 L37 AP 2", "groups_total", kind="solved", k=7, x="5/8", solution=[
    "R = 7 × 5/8 = (7 × 5)/8",
    "= 35/8",
    "= 4 3/8"])
W("M5 L37 AP 3", "groups_total", kind="solved", k=7, x="5/8", solution=[
    "R = 7 × 5 eighths = 35 eighths",
    "= 35/8",
    "= 4 3/8"])
W("M5 L37 CD P1", "whole_times_mixed", expr="2 × 3 1/5", solution=[
    "tape diagram: 3 1/5 in two parts, 3 and 1/5; a second copy of 3 and 1/5 on the same tape",
    "the same tape redrawn with the threes on the left and the fifths on the right: 3, 3, 1/5, 1/5",
    "2 × 3 1/5 = (2 × 3) + (2 × 1/5)",
    "= 6 + 2/5 = 6 2/5"])
W("M5 L37 CD P2 4x5 2/10", "whole_times_mixed", expr="4 × 5 2/10", solution=[
    "tape diagrams: 4 units of 5 2/10; the same redrawn as 4 fives and 4 of 2/10",
    "5 2/10 = 5 + 2/10",
    "4 × 5 2/10 = 4 × (5 + 2/10) = (4 × 5) + (4 × 2/10)",
    "4 × 5 = 20; 4 × 2/10 = 8/10",
    "= 20 + 8/10 = 20 8/10"])
W("M5 L37 CD P2 3x7 3/4", "whole_times_mixed", expr="3 × 7 3/4", solution=[
    "3 × 7 3/4 = (3 × 7) + (3 × 3/4)",
    "21 and 9/4",
    "9/4 = 2 1/4",
    "21 + 2 1/4 = 23 1/4"])
W("M5 L37 CD P2 5x3 2/3", "whole_times_mixed", expr="5 × 3 2/3", solution=[
    "5 × 3 2/3 = 15 + 10/3 = 18 1/3"])
W("M5 L37 CD P3 1", "times_as_many", a="6 55/100", k=4, solution=[
    "tape diagrams: 4 units of 6 55/100; the same redrawn as 4 sixes and 4 of 55/100",
    "4 × 6 55/100 = 4 × (6 + 55/100)",
    "= (4 × 6) + (4 × 55/100)",
    "= 24 + 220/100",
    "= 26 20/100"])
W("M5 L37 CD P3 2", "times_as_many", a="6 55/100", k=4, solution=[
    "4 × 6 55/100 = 24 + 220/100",
    "= 26 20/100"])
W("M5 L37 PS 1", "times_model_make", kind="solved", expr="2 × 4 2/3", solution=[
    "tape diagram: 2 units of 4 2/3",
    "tape diagram of the same length: 4, 4, 2/3, 2/3",
    "the first is 2 × 4 2/3; the second is (2 × 4) + (2 × 2/3)"])
W("M5 L37 PS 2a", "whole_times_mixed", expr="3 × 6 4/5", solution=[
    "3 × 6 4/5 = 3 × (6 + 4/5)",
    "= (3 × 6) + (3 × 4/5)",
    "= 18 + 12/5",
    "= 18 + 2 2/5",
    "= 20 2/5"])
for _p, _e, _k, _w, _f, _lines in [
        ("b", "2 × 4 2/3", 2, 4, "2/3", ["= (2 × 4) + (2 × 2/3)", "= 8 + 4/3", "= 8 + 1 1/3", "= 9 1/3"]),
        ("c", "3 × 2 5/8", 3, 2, "5/8", ["= 6 + 15/8", "= 6 + 1 7/8", "= 7 7/8"]),
        ("d", "2 × 4 7/10", 2, 4, "7/10", ["= 8 + 14/10", "= 8 + 1 4/10", "= 9 4/10"]),
        ("e", "3 × 7 3/4", 3, 7, "3/4", ["= 21 + 9/4", "= 21 + 2 1/4", "= 23 1/4"]),
        ("f", "6 × 3 1/2", 6, 3, "1/2", ["= 18 + 6/2", "= 18 + 3", "= 21"]),
        ("g", "4 × 9 1/5", 4, 9, "1/5", ["= 36 + 4/5", "= 36 4/5"]),
        ("h", "5 6/8 × 4", 4, 5, "6/8", ["= 20 + 24/8", "= 20 + 3", "= 23"])]:
    W(f"M5 L37 PS 2{_p}", "whole_times_mixed", kind="solved", expr=_e, solution=[
        f"{_e} = {_k} × ({_w} + {_f})"] + _lines)
W("M5 L37 PS 3", "groups_total", kind="solved", k=5, x="4 2/3", solution=[
    "tape diagram: 5 units of 4 2/3, the whole marked ?",
    "4 2/3 × 5 = 5 × (4 + 2/3)",
    "= 20 + 10/3",
    "= 20 + 3 1/3",
    "= 23 1/3"])

# ------------------------------------------------------------------ Lesson 38 (TE pp. 497-507)
W("M5 L38 AP 1", "groups_total", kind="solved", k=8, x="1 3/4", solution=[
    "tape diagram: 8 units of 1 3/4, the whole marked R",
    "8 × 1 3/4 = 8 + 24/4",
    "= 14"])
W("M5 L38 AP 2", "groups_total", kind="solved", k=8, x="1 3/4", solution=[
    "8 × 1 3/4 = 8 × 7/4",
    "= 56/4",
    "= 14"])
W("M5 L38 CD P1", "distribute_over_mixed", expr="5 × 8 1/5", solution=[
    "a tape diagram of 5 units of 8 1/5 shows 5 eights and 5 one-fifths: both parts are multiplied by 5",
    "5 × 8 1/5 = (5 × 8) + (5 × 1/5)"])
W("M5 L38 CD P2", "whole_times_mixed", expr="4 × 9 3/4", solution=[
    "tape diagram: 4 units of 9 3/4, drawn as 9, 3/4, 9, 3/4, ...",
    "four groups of 9 and four groups of 3/4",
    "4 × 9 3/4 = 36 + 12/4",
    "= 36 + 3",
    "= 39"])
W("M5 L38 CD P3 1", "groups_total", k=5, x="3 1/2", solution=[
    "tape diagram: 5 units of 3 1/2, drawn as 3, 1/2, 3, 1/2, ...; each two halves bracketed as 1",
    "(3 × 5) + 1 + 1 + 1/2 = 17 1/2"])
W("M5 L38 CD P3 2", "groups_total", k=5, x="3 1/2", solution=[
    "5 × 3 1/2 = 15 + 5/2 = 15 + 2 1/2 = 17 1/2"])
W("M5 L38 PS 2a", "whole_times_mixed", kind="solved", expr="7 × 8 2/5", solution=[
    "tape diagram: 7 units of 8 2/5, drawn as 8, 2/5, 8, 2/5, ...",
    "7 × 8 2/5 = 56 + 14/5",
    "= 56 + 2 4/5",
    "= 58 4/5"])
W("M5 L38 PS 2b", "whole_times_mixed", kind="solved", expr="4 5/6 × 9", solution=[
    "4 5/6 × 9 = 36 + 45/6",
    "= 36 + 7 3/6",
    "= 43 3/6"])
W("M5 L38 PS 2c", "whole_times_mixed", kind="solved", expr="3 × 8 11/12", solution=[
    "tape diagram: 3 units of 8 11/12, drawn as 8, 11/12, 8, 11/12, 8, 11/12",
    "3 × 8 11/12 = 24 + 33/12",
    "= 24 + 2 9/12",
    "= 26 9/12"])
W("M5 L38 PS 2d", "whole_times_mixed", kind="solved", expr="5 × 20 8/10", solution=[
    "5 × 20 8/10 = 100 + 40/10",
    "= 100 + 4",
    "= 104"])
W("M5 L38 PS 2e", "whole_times_mixed", kind="solved", expr="25 4/100 × 4", solution=[
    "tape diagram: 4 units of 25 4/100, drawn as 25, 4/100, ...",
    "25 4/100 × 4 = 100 + 16/100",
    "= 100 16/100"])
W("M5 L38 PS 3", "groups_total", kind="solved", k=3, x="2 5/10", solution=[
    "tape diagram: 3 units of 2 5/10, drawn as 2, 5/10, 2, 5/10, 2, 5/10",
    "3 × 2 5/10 = 6 + 15/10",
    "= 6 + 1 5/10",
    "= 7 5/10"])
W("M5 L38 PS 4", "groups_total", kind="solved", k=7, x="4 3/4", solution=[
    "7 × 4 3/4 = 28 + 21/4",
    "= 28 + 5 1/4",
    "= 33 1/4"])

# ------------------------------------------------------------------ Lesson 39 (TE pp. 507-519)
# The Concept Development works Problem Set 1-4 with sample solutions; the sample Problem Set repeats them.
W("M5 L39 CD P1 1", "times_as_many", a="2 5/8", k=2, solution=[
    "tape diagrams: 2 5/8 drawn as 2 and 5/8; the other as two copies of 2 and 5/8, its whole marked ?",
    "2 × 2 5/8 = 2 × (2 + 5/8)",
    "= (2 × 2) + (2 × 5/8)",
    "= 4 + 10/8",
    "= 4 + 1 2/8",
    "= 5 2/8"])
W("M5 L39 CD P1 2", "times_as_many", a="2 5/8", k=2, solution=[
    "2 5/8 + 2 5/8; number bonds split each into 2 and 5/8",
    "= 4 + 10/8",
    "= 4 + 1 2/8",
    "= 5 2/8"])
W("M5 L39 CD P2 1", "times_as_many_more_than", a="5 3/16", k=4, solution=[
    "tape diagrams: 5 3/16 drawn as 5 and 3/16; the other as 4 copies; the difference marked ?",
    "4 × 5 3/16 = 4 × (5 + 3/16)",
    "= (4 × 5) + (4 × 3/16)",
    "= 20 + 12/16",
    "= 20 12/16",
    "20 12/16 − 5 3/16 = 15 12/16 − 3/16; number bond: 15 12/16 split into 15 and 12/16",
    "= 15 9/16"])
W("M5 L39 CD P2 2", "times_as_many_more_than", a="5 3/16", k=4, solution=[
    "the tapes differ by 3 units of 5 3/16",
    "3 × 5 3/16 = 3 × (5 + 3/16)",
    "= (3 × 5) + (3 × 3/16)",
    "= 15 + 9/16",
    "= 15 9/16"])
W("M5 L39 CD P3 1", "part_plus_times", a="1 5/8", k=3, solution=[
    "tape diagrams: 1 5/8 drawn as 1 and 5/8; the other as 3 copies; both together marked ?",
    "3 × 1 5/8 = (3 × 1) + (3 × 5/8)",
    "= 3 + 15/8",
    "= 3 + 1 7/8",
    "= 4 7/8",
    "4 7/8 + 1 5/8 = 5 7/8 + 5/8; number bond: 5/8 split into 1/8 and 4/8",
    "= 6 4/8"])
W("M5 L39 CD P3 2", "part_plus_times", a="1 5/8", k=3, solution=[
    "the two tapes hold 4 units of 1 5/8",
    "4 × 1 5/8 = 4 × (1 + 5/8)",
    "= (4 × 1) + (4 × 5/8)",
    "= 4 + 20/8",
    "= 4 + 2 4/8",
    "= 6 4/8"])
W("M5 L39 CD P4 1", "part_plus_times_overlap", a="5 2/3", k=5, d="1/3", solution=[
    "tape diagrams: 5 2/3 drawn as 5 and 2/3; the other as 5 copies; both together marked y",
    "6 × 5 2/3 = (6 × 5) + (6 × 2/3)",
    "= 30 + 12/3",
    "= 34",
    "1/3 from each: 2/3 in all",
    "34 − 2/3: number bond: 34 split into 33 and 1",
    "= 33 + 1/3 = 33 1/3"])
W("M5 L39 CD P4 2", "part_plus_times_overlap", a="5 2/3", k=5, d="1/3", solution=[
    "2/3 in all is taken away: the 2/3 of the first amount",
    "5 × 5 2/3 = (5 × 5) + (5 × 2/3)",
    "= 25 + 10/3",
    "= 28 1/3",
    "28 1/3 + 5 = 33 1/3"])
W("M5 L39 PS 5", "part_plus_times", kind="solved", a="35 2/10", k=5, solution=[
    "tape diagrams: 35 2/10 drawn as 35 and 2/10; the other as 5 copies; both together marked ?",
    "35 × 6 = 210 (written vertically)",
    "6 × 35 2/10 = (6 × 35) + (6 × 2/10)",
    "= 210 + 12/10; number bond: 12/10 split into 10/10 and 2/10",
    "= 211 2/10"])
W("M5 L39 PS 6", "part_plus_times_priced", kind="solved", a="5 5/10", k=5, price=3, solution=[
    "tape diagrams: 5 5/10 drawn as 5 and 5/10; the other as 5 copies; both together marked ?",
    "6 × 5 5/10 = (6 × 5) + (6 × 5/10)",
    "= 30 + 30/10",
    "= 33",
    "33 × 3 = 99 (written vertically)",
    "99"])

# ------------------------------------------------------------------ Lesson 40 (TE pp. 519-531)
# The Concept Development works Problem Set 1-4 with sample solutions; the sample Problem Set repeats them.
_L40 = {"A": "6 1/4", "B": "5 7/8", "C": "6 1/2", "D": "6 1/4", "E": "6 2/8", "F": "5 7/8", "G": "6 1/8",
        "H": "6 5/8", "I": "5 6/8", "J": "6 1/8"}
W("M5 L40 CD P1a", "line_plot_make", data=list(_L40.values()), solution=[
    "a line from 5 to 7 with a mark every 1/8, 5, 6 and 7 labelled; key: X = 1",
    "an X above each height: one at 5 6/8, two at 5 7/8, two at 6 1/8, three at 6 2/8 (6 1/4, 6 1/4, 6 2/8), one at 6 4/8 and one at 6 5/8"])
W("M5 L40 CD P1b A", "data_range", data=list(_L40.values()), solution=[
    "tallest 6 5/8, shortest 5 6/8",
    "tape diagrams: 6 5/8 and 5 6/8, the difference marked ?",
    "6 5/8 − 5 6/8 = 1 5/8 − 6/8 = 13/8 − 6/8 = 7/8"])
W("M5 L40 CD P1b B", "data_range", data=list(_L40.values()), solution=[
    "tallest 6 5/8, shortest 5 6/8",
    "number bond: 6 5/8 split into 5 and 13/8",
    "6 5/8 − 5 6/8 = 5 13/8 − 5 6/8 = 7/8"])
W("M5 L40 CD P1b C", "data_range", data=list(_L40.values()), solution=[
    "tallest 6 5/8, shortest 5 6/8",
    "arrows: 5 6/8 → (+2/8) 6 → (+5/8) 6 5/8",
    "2/8 + 5/8 = 7/8"])
for _v, _sol in [("A", ["5 7/8 + 5 6/8 = 10 13/8; number bond: 13/8 split into 8/8 and 5/8", "= 11 5/8",
                        "11 5/8 − 1 1/8 = 10 4/8"]),
                 ("B", ["5 7/8 + 5 6/8; number bond: 6/8 split into 1/8 and 5/8", "= 11 5/8", "11 5/8 − 1 1/8 = 10 4/8"]),
                 ("C", ["5 6/8 − 1 1/8 = 4 5/8", "4 5/8 + 5 7/8; number bond: 5/8 split into 1/8 and 4/8", "= 10 4/8"])]:
    W(f"M5 L40 CD P1c {_v}", "total_less_by", xs=["5 6/8", "5 7/8"], d="1 1/8", solution=[
        "tape diagrams: 5 7/8 and 5 6/8 together; below, ? and 1 1/8 making the same length"] + _sol)
W("M5 L40 CD P2 A", "labelled_times", table=_L40, a="1 5/8", k=4, solution=[
    "tape diagrams: 1 5/8; 4 units of 1 5/8",
    "4 × 1 5/8 = 4 × (1 + 5/8)",
    "= (4 × 1) + (4 × 5/8)",
    "= 4 + (4 × 5)/8",
    "= 4 + 20/8; number bond: 20/8 split into 16/8 and 4/8",
    "= 6 4/8",
    "C"])
W("M5 L40 CD P2 B", "labelled_times", table=_L40, a="1 5/8", k=4, solution=[
    "4 × 1 5/8 = 4 + 20/8",
    "= 6 4/8",
    "6 4/8 = 6 1/2: a tape of 8 eighths with 4 shaded",
    "C"])
W("M5 L40 CD P3 A", "groups_total", k=6, x="3 3/4", solution=[
    "6 × 3 3/4 = (6 × 3) + (6 × 3/4) = 18 + 18/4; number bond: 18/4 split into 16/4 and 2/4",
    "= 22 2/4"])
W("M5 L40 CD P3 B", "groups_total", k=6, x="3 3/4", solution=[
    "tape diagram: 6 units of 3 3/4",
    "6 × 3 3/4 = 18 + 18/4 = 22 2/4; number bond: 18/4 split into 4 and 2/4"])
W("M5 L40 CD P3 C", "groups_total", k=6, x="3 3/4", solution=[
    "6 × 15/4 = (6 × 15)/4 = 90/4"])
W("M5 L40 CD P4 A", "groups_total", k=9, x="3 7/10", solution=[
    "9 × 3 7/10 = (9 × 3) + (9 × 7/10) = 27 + (9 × 7)/10 = 27 + 63/10",
    "number bond: 63/10 split into 6 and 3/10",
    "= 33 3/10"])
W("M5 L40 CD P4 B", "groups_total", k=9, x="3 7/10", solution=[
    "tape diagram: 9 units of 3 7/10",
    "9 × 3 7/10 = 27 + 63/10 = 33 3/10; number bond: 63/10 split into 6 and 3/10"])
W("M5 L40 CD P4 C", "groups_total", k=9, x="3 7/10", solution=[
    "9 × 37/10 = (9 × 37)/10 = 333/10",
    "37 × 9 = 333 (written vertically)"])

# ------------------------------------------------------------------ Lesson 41 (TE pp. 532-543)
W("M5 L41 AP", "part_plus_times", kind="solved", a="2 75/100", k=5, solution=[
    "tape diagrams: 2 75/100; 5 units of the same; both together marked ?",
    "6 × 2 75/100 = 12 + 450/100; number bond: 450/100 split into 4 and 50/100",
    "= 16 50/100",
    "= 16 1/2"])
W("M5 L41 CD P1 sixths", "frac_run_sum", n=6, solution=[
    ["the fractions in order: 0/6, 1/6, 2/6, 3/6, 4/6, 5/6, 6/6",
     "0/6 + 1/6 + 2/6 + 3/6 + 4/6 + 5/6 + 6/6 = 21/6; number bond: 21/6 split into 18/6 and 3/6",
     "= 3 3/6"],
    ["the fractions in order: 0/6, 1/6, 2/6, 3/6, 4/6, 5/6, 6/6",
     "in pairs that make 1: 0/6 with 6/6, 1/6 with 5/6, 2/6 with 4/6, and 3/6 left",
     "3 × 6/6 + 3/6 = 3 1/2"],
])
W("M5 L41 CD P1 fourths", "frac_run_sum", n=4, solution=[
    "(0/4 + 4/4) + (1/4 + 3/4) + 2/4 = 2 2/4"])
W("M5 L41 CD P1 fifths", "frac_run_sum", n=5, solution=[
    "in pairs that make 1: 5/5 + 0/5, 4/5 + 1/5, 3/5 + 2/5 (tapes of 5 fifths, each shaded as the pair)",
    "3 × 5/5 = 3"])
for _p, _n in zip("abcdef", [3, 4, 5, 6, 7, 8]):
    _pairs = [f"({_i}/{_n} + {_n - _i}/{_n})" for _i in range((_n + 1) // 2)]
    _mid = [f"{_n // 2}/{_n}"] if _n % 2 == 0 else []
    _ans = f"{(_n + 1) // 2}" if _n % 2 else f"{_n // 2} 1/2"
    W(f"M5 L41 PS 1{_p}", "frac_run_sum", kind="solved", n=_n, solution=[
        "pairs that make 1 bracketed, from the outside in" + ("; the middle fraction is 1/2" if _n % 2 == 0 else ""),
        " + ".join(_pairs + _mid),
        _ans])
W("M5 L41 PS 3", "frac_sum", kind="solved", xs=["1/5", "2/5", "3/5", "4/5", "5/5"], solution=[
    "1/5 with 4/5 and 2/5 with 3/5 bracketed as pairs that make 1; 5/5 marked 1",
    "= 3"])
W("M5 L41 PS 4d", "frac_run_sum", kind="solved", n=25, solution=[
    "26 fractions are added; each pairs with another to make 1",
    "13 pairs: 13"])
W("M5 L41 PS 4e", "frac_run_sum", kind="solved", n=50, solution=[
    "the fractions pair to make 1, but the fraction equal to 1/2 has no pair",
    "25 25/50"])
W("M5 L41 PS 4f", "frac_run_sum", kind="solved", n=100, solution=[
    "the fractions pair to make 1, but the fraction equal to 1/2 has no pair",
    "50 50/100"])
W("M5 L41 PS 6", "whole_run_sum", kind="solved", n=100, start=0, solution=[
    "pair the numbers to make sums of 100: 50 pairs",
    "50 × 100 = 5,000",
    "the middle number 50 has no pair",
    "5,000 + 50 = 5,050"])
W("M5 L41 Debrief array", "whole_run_sum", n=10, start=1, solution=[
    "1, 2, ..., 10 written above 10, 9, ..., 1: each column makes 11",
    "(10 × 11)/2",
    "array: rows 1 and 10, 2 and 9, 3 and 8, 4 and 7, 5 and 6, each row 11 marks",
    "5 × 11"])
W("M5 L41 Debrief note", "whole_run_sum", n=100, start=1, solution=[
    "1, 2, ..., 100 paired with 100, 99, ..., 1: 100 pairs, each with sum 101",
    "that is double the sum, so divide by 2",
    "(100 × 101) ÷ 2 = 10,100/2 = 5,050"])

# ------------------------------------------------------------------ End-of-Module Assessment (TE pp. 543-557)
W("M5 EMA 1a tape", "times_model_make", kind="solved", expr="5 × 2/3", solution=[
    "the tape from 0 to 4 cut by dotted lines into thirds; 5 groups of 2 thirds bracketed, each labelled 2/3"])
W("M5 EMA 1a line", "times_model_make", kind="solved", expr="10 × 1/3", solution=[
    "number line from 0 to 4 cut into thirds; 10 jumps of 1/3 from 0, each labelled 1/3"])
W("M5 EMA 1b", "expr_compare", kind="solved", x="5 × 2/3", y="10 × 1/3", solution=[
    "the models: the 5 brackets of 2/3 on the tape and the 10 jumps of 1/3 on the line end at the same point",
    "a piece of double the size needs half as many to make the same length"])
W("M5 EMA 2a", "frac_compare", kind="solved", x="7", y="43/6", solution=[
    "43/6 = 7 × 6/6 + 1/6 = 7 1/6",
    "7 < 43/6"])
W("M5 EMA 2b", "frac_compare", kind="solved", x="11 1/3", y="34/3", solution=[
    "34/3 = 11 × 3/3 + 1/3 = 11 1/3",
    "11 1/3 = 34/3"])
W("M5 EMA 2c", "frac_compare", kind="solved", x="13/6", y="38/12", solution=[
    "(13 × 2)/(6 × 2) = 26/12",
    "26/12 < 38/12",
    "13/6 < 38/12"])
W("M5 EMA 4a", "frac_sum", kind="solved", xs=["6 4/10", "7 7/10"], solution=[
    "6 + 7 = 13",
    "4/10 + 7/10 = 11/10 = 1 1/10",
    "13 + 1 1/10 = 14 1/10"])
W("M5 EMA 4b", "frac_sum", kind="solved", xs=["3 3/8", "6 5/8", "1 7/8"], solution=[
    "3 + 6 + 1 = 10",
    "3/8 + 5/8 + 7/8 = 15/8 = 1 7/8",
    "10 + 1 7/8 = 11 7/8"])
W("M5 EMA 4c", "frac_difference", kind="solved", x="1 9/12", y="1 4/12", solution=[
    "1 − 1 = 0",
    "9/12 − 4/12 = 5/12",
    "5/12"])
W("M5 EMA 4d", "frac_difference", kind="solved", x="5 2/5", y="1 3/5", solution=[
    "5 2/5 = 4 7/5",
    "4 − 1 = 3",
    "7/5 − 3/5 = 4/5",
    "3 4/5"])
W("M5 EMA 5a", "product_as_unit_times", kind="solved", expr="3 × 6/8", solution=[
    "3 × 6/8 = 18 × 1/8",
    "= 18/8 = 8/8 + 8/8 + 2/8 = 1 + 1 + 2/8 = 2 2/8"])
W("M5 EMA 5b", "product_as_unit_times", kind="solved", expr="4 × 6 2/3", solution=[
    "number bond: 6 2/3 split into 18/3 and 2/3",
    "4 × 6 2/3 = 4 × 20/3 = (4 × 20)/3 = 80 × 1/3",
    "= 80/3 = 26 2/3"])
W("M5 EMA 6a", "equation_true_fix", kind="solved", eq="7 1/3 = 7 + 1/3", solution=[
    "7 + 1/3 = 7 1/3",
    "true"])
W("M5 EMA 6b", "equation_true_fix", kind="solved", eq="5/3 = 3/3 + 2/3", solution=[
    "tape diagram: 5/3 as 5 thirds, bracketed as 3/3 and 2/3",
    "true"])
W("M5 EMA 6c", "equation_true_fix", kind="solved", eq="13/6 − 5/6 = (13 − 5)/6", solution=[
    "(13 − 5)/6 is the same as 13/6 − 5/6",
    "true"])
W("M5 EMA 6d", "equation_true_fix", kind="solved", eq="11/3 = 11 + 1/3", solution=[
    "11 + 1/3 = 11 1/3",
    "11/3 ≠ 11 1/3: false",
    "11/3 = 11 × 1/3"])
W("M5 EMA 6e", "equation_true_fix", kind="solved", eq="7/8 + 7/8 + 7/8 + 7/8 = 4 × 7/8", solution=[
    "7/8 + 7/8 + 7/8 + 7/8 = 28/8",
    "4 × 7/8 = 28/8",
    "true"])
W("M5 EMA 6f", "equation_true_fix", kind="solved", eq="5 × 3 3/4 = 15 + 3/4", solution=[
    "5 × 15/4 = 75 × 1/4 = 75/4 = 18 3/4",
    "18 3/4 ≠ 15 3/4: false",
    "5 × 3 3/4 = 5 × (3 + 3/4)"])
_EMA7 = {"A": "3 7/8", "B": "2 5/8", "C": "2 1/2", "D": "2 6/8", "E": "3 3/8", "F": "2 2/8", "G": "3 2/4",
         "H": "2 3/8", "I": "3 1/2", "J": "3 4/8"}
W("M5 EMA 7b", "data_range", kind="solved", data=list(_EMA7.values()), solution=[
    "widest 3 7/8, narrowest 2 2/8",
    "3 − 2 = 1",
    "7/8 − 2/8 = 5/8",
    "3 7/8 − 2 2/8 = 1 5/8"])
W("M5 EMA 7c", "equal_amounts_among", kind="solved", table=_EMA7, solution=[
    "(1 × 2)/(2 × 2) = (2 × 2)/(4 × 2) = 4/8",
    "3 2/4 = 3 1/2 = 3 4/8",
    "G, I and J"])
W("M5 EMA 7d", "sum_vs", kind="solved", xs=["3 3/8", "2 6/8"], limit="6", solution=[
    "3 3/8 + 2 6/8 = 5 9/8; number bond: 9/8 split into 8/8 and 1/8",
    "= 6 1/8",
    "6 1/8 is greater than 6"])
W("M5 EMA 7e", "frac_compare", kind="solved", x="2 5/8", y="2 1/2", solution=[
    "(1 × 4)/(2 × 4) = 4/8",
    "2 1/2 = 2 4/8",
    "2 5/8 > 2 1/2"])
W("M5 EMA 7f", "times_as_many", kind="solved", a="2 3/8", k=5, solution=[
    "5 × 2 3/8 = (5 × 2) + (5 × 3/8)",
    "= 10 + (5 × 3)/8 = 10 + 15/8; number bond: 15/8 split into 8/8 and 7/8",
    "= 11 7/8"])
