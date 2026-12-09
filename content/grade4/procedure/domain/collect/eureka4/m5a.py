"""Eureka Math grade 4, Module 5: Fraction Equivalence, Ordering, and Operations (Teacher Edition, 2015), lessons
1-21 and the Mid-Module Assessment. See __init__.py for how each problem is written.

A tape diagram is given as {"whole": d, "groups": [g1, g2, ...]}: equal parts, d of them making 1, with brackets
under runs of g1, g2, ... consecutive parts from the left (parts beyond the last bracket are not counted).
A shaded model is {"wholes", "parts", "shaded"} as in forms.py; a number line {"ticks", "labels", "point(s)"}."""
from forms import form
from figures import drawing
from eureka4 import make

W = make(5)

form("unit_frac_sum", "a fraction x (1 written as x = 1) and a denominator d with x a whole number of d-ths",
     "x as a sum of unit fractions 1/d")
form("tape_sentence", "a tape diagram of equal parts, d of them making 1, with brackets grouping runs of parts",
     "the fraction each bracket shows and the number sentence writing their total as the sum of the brackets")
form("frac_as_sums", "a fraction or mixed number x, a denominator d and a count m",
     "m different ways of writing x as a sum of fractions (or whole numbers) with denominator d")
form("tape_from_sentence", "a number sentence x = y1 + y2 + ... in fractions with one denominator d",
     "a tape diagram of it: equal parts of 1/d, with brackets for the total and for each addend")
form("tape_as_whole_times_unit", "a tape diagram of equal parts, d of them making 1, n of them shaded",
     "the shaded fraction as a sum of unit fractions and as a whole number times a unit fraction")
form("tape_products", "a tape diagram of equal parts, d of them making 1, with brackets grouping runs of parts",
     "the total as a sum with each bracket written as a whole number times the unit fraction")
form("one_plus_products", "a fraction n/d greater than 1",
     "n/d written as d × 1/d plus a whole number times 1/d")
form("part_of_groups", "k equal groups and a count j ≤ k", "the fraction of the whole that j of the groups are")
form("smaller_unit_sums", "a fraction x and a count m",
     "m ways of writing x as a sum of unit fractions smaller than its unit, each way with one unit")
form("equiv_show", "fractions x and y that are equal", "a demonstration that x = y")
form("area_rows_equiv", "an area model: a rectangle cut into d equal columns with n shaded, and a count r of equal rows",
     "the shaded area with the rows drawn: as a fraction in (d × r)-ths, as a sum of unit fractions and as a whole number times a unit fraction")
form("equiv_all", "a list of fractions", "whether they are all equal")
form("equiv_fix", "a statement x = y between two fractions",
     "whether it is true, and if not, a right-hand side that makes it true")
form("equiv_larger_unit", "a fraction x", "an equal fraction in larger units (a smaller denominator)")
form("same_unit_fraction", "two fractions that are equal to one unit fraction", "that unit fraction, found by composing each")
form("equiv_largest_unit", "a fraction x", "x renamed in the largest units possible (numerator and denominator divided by their greatest common factor)")
form("rest_in_unit", "a fraction x of a whole and a denominator d", "the rest of the whole, as a fraction with denominator d")
form("equiv_into_parts", "a fraction n/d and a count p of equal parts (a multiple of n)",
     "the equal fraction made by cutting n/d into p equal parts")
form("benchmark_nearest", "a fraction x between 0 and 1", "where x lies relative to 0, 1/2 and 1, and which of them it is nearest")
form("nl_plot_benchmarks", "fractions between whole numbers w and w + 1, and a number line with only w, w + 1/2 and w + 1 marked",
     "a point for each fraction")
form("unit_form_sum", "counts a and b of one fractional unit (such as 2 fourths and 1 fourth)", "a + b of that unit, in unit form")
form("unit_form_difference", "counts a ≥ b of one fractional unit (such as 3 fifths and 1 fifth)", "a − b of that unit, in unit form")
form("fact_family", "three numbers, one the sum of the other two", "the two addition and two subtraction sentences relating them")
form("diagonal_quarters", "a rectangle that is not a square, cut along both its diagonals",
     "whether the 4 pieces are fourths of it (equal in area)")


def T(whole, *groups):
    return {"whole": whole, "groups": list(groups)}


# ------------------------------------------------------------------ Lesson 1 (TE pp. 18-30)
W("M5 L1 AP b", "diagonal_quarters", kind="solved",
  rect=drawing(polygon=[[0, 0], [5, 0], [5, 3], [0, 3]], segments=[[[0, 0], [5, 3]], [[0, 3], [5, 0]]]), solution=[
    "the rectangle cut on both diagonals: 4 triangles, 2 on the long sides and 2 on the short sides",
    "a long-side triangle cut in half along the line through the centre parallel to the short sides",
    "the two halves put side by side make a triangle that exactly covers a short-side triangle",
    "so the 4 triangles have equal area: each is 1 fourth of the rectangle"])
W("M5 L1 CD P1 1", "unit_frac_sum", x="1", d=3, solution=[
    "the whole, 1, folded into 3 equal parts: each part is 1 third",
    "number bond: 1 with parts 1/3, 1/3, 1/3",
    "1 = 1/3 + 1/3 + 1/3"])
W("M5 L1 CD P1 2/3 + 1/3", "tape_sentence", tape=T(3, 2, 1), solution=[
    "2 of the 3 thirds shaded; 1 = (1/3 + 1/3) + 1/3",
    "1 = 2/3 + 1/3"])
W("M5 L1 CD P1 5/6", "unit_frac_sum", x="5/6", d=6, solution=[
    "number bond: 5/6 with 5 parts of 1/6",
    "5/6 = 1/6 + 1/6 + 1/6 + 1/6 + 1/6"])
W("M5 L1 CD P1 3/6 + 2/6", "tape_sentence", tape=T(6, 3, 2), solution=[
    "the strip folded into 6 equal parts, 5 sixths shaded",
    "5/6 = (1/6 + 1/6 + 1/6) + (1/6 + 1/6)",
    "number bond: 5/6 with parts 3/6 and 2/6",
    "5/6 = 3/6 + 2/6"])
W("M5 L1 CD P2", "to_mixed", x="7/4", solution=[
    "two strips each folded into 4 equal parts: all 4 parts of the first shaded, 3 of the second",
    "the first shows 4/4, the second 3/4: 7/4 = 4/4 + 3/4",
    "4/4 = 1",
    "number bond: 1 3/4 with parts 1 and 3/4; 1 3/4 = 1 + 3/4",
    "7/4 = 1 3/4"])
W("M5 L1 CD P3 2/5", "tape_sentence", tape=T(5, 1, 1), solution=[
    "the tape, 1, is cut into 5 equal parts: the unit is 1/5",
    "2 units shaded, each 1/5: 2/5",
    "2/5 = 1/5 + 1/5"])
W("M5 L1 CD P3 4/5", "tape_sentence", tape=T(5, 1, 1, 2), solution=[
    "the unit is 1/5",
    "the brackets hold 1, 1 and 2 units: 4/5 = 1/5 + 1/5 + 2/5"])
W("M5 L1 CD P3 6/5", "tape_sentence", tape=T(5, 2, 2, 2), solution=[
    "5 equal parts make 1 and there is one more part after them: the unit is 1/5, not 1/6",
    "6 units of 1/5: 6/5 = 1 1/5",
    "the brackets hold 2 units each: 1 1/5 = 2/5 + 2/5 + 2/5"])
W("M5 L1 CD P4", "tape_from_sentence", sentence="6/6 = 1/6 + 2/6 + 3/6", solution=[
    "the sum is 6/6, which is 1",
    "the unit fraction is 1/6, so the tape is cut into 6 equal parts",
    "brackets label the sum, 1, and the addends 1/6, 2/6 and 3/6"])


# ------------------------------------------------------------------ Lesson 2 (TE pp. 31-42)
W("M5 L2 AP", "tape_sentence", kind="solved", tape=T(6, 1, 1, 1, 1, 2), solution=[
    "tape diagram: 6 equal parts, 4 shares of 1 part and a fifth share of 2 parts",
    "number bond: 6/6 with parts 1/6, 1/6, 1/6, 1/6 and 2/6",
    "4 shares are 1/6 each; 1 share is 2/6",
    "6/6 = 1/6 + 1/6 + 1/6 + 1/6 + 2/6"])
W("M5 L2 CD P1 1", "unit_frac_sum", x="1", d=4, solution=[
    "number bond: 1 is the whole, the parts are four 1/4s; 4 fourths make 1",
    "1 = 1/4 + 1/4 + 1/4 + 1/4"])
W("M5 L2 CD P1 more", "frac_as_sums", x="1", d=4, m=3, solution=[
    "a strip folded into fourths; number bonds of 1 drawn",
    "1 = 3/4 + 1/4",
    "1 = 2/4 + 2/4",
    "1 = 1/4 + 1/4 + 2/4"])
W("M5 L2 CD P2 unit", "unit_frac_sum", x="7/8", d=8, solution=[
    "a strip folded into 8 equal parts, 7 shaded",
    "7/8 = 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8"])
W("M5 L2 CD P2 more", "frac_as_sums", x="7/8", d=8, m=3, solution=[
    "7/8 = 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8",
    "grouped in two parts: 7/8 = (1/8 + 1/8 + 1/8) + (1/8 + 1/8 + 1/8 + 1/8) = 3/8 + 4/8",
    "7/8 = 7/8 + 0",
    "7/8 = 2/8 + 2/8 + 3/8"])
W("M5 L2 CD P3 5/6", "frac_as_sums", x="5/6", d=6, m=5, solution=[
    "number bonds of 5/6",
    "5/6 = 2/6 + 3/6",
    "5/6 = 4/6 + 1/6",
    "5/6 = 3/6 + 1/6 + 1/6",
    "5/6 = 1/6 + 1/6 + 1/6 + 1/6 + 1/6",
    "5/6 = 2/6 + 1/6 + 1/6 + 1/6"])
W("M5 L2 CD P3 5/4", "frac_as_sums", x="5/4", d=4, m=3, solution=[
    "tape diagram: 5 parts of 1/4, the first 4 bracketed as 1",
    "each part labelled 1/4: 5/4 = 1/4 + 1/4 + 1/4 + 1/4 + 1/4",
    "parts bracketed 2, 1, 2: 5/4 = 2/4 + 1/4 + 2/4",
    "the first 4 parts bracketed as 4/4, the last as 1/4: 5/4 = 1 + 1/4"])
W("M5 L2 PS 1b", "frac_as_sums", kind="solved", x="9/10", d=10, m=3, solution=['tape diagram: 10 equal parts make 1, 9 shaded', '9/10 = 1/10 + 1/10 + 1/10 + 1/10 + 1/10 + 1/10 + 1/10 + 1/10 + 1/10', '9/10 = 4/10 + 5/10', '9/10 = 2/10 + 2/10 + 2/10 + 3/10'])
W("M5 L2 PS 1c", "frac_as_sums", kind="solved", x="3/2", d=2, m=3, solution=['tape diagram: 3 halves shaded, the first 2 bracketed as 1', '3/2 = 1/2 + 1/2 + 1/2', '3/2 = 2/2 + 1/2', '3/2 = 1 + 1/2'])
W("M5 L2 PS 2a", "frac_as_sums", kind="solved", x="7/8", d=8, m=3, solution=['tape diagram: 8 equal parts make 1, 7 shaded', '7/8 = 1/8 + 1/8 + 2/8 + 3/8', '7/8 = 5/8 + 2/8', '7/8 = 4/8 + 3/8'])
W("M5 L2 PS 2b", "frac_as_sums", kind="solved", x="5/3", d=3, m=3, solution=['tape diagram: 5 thirds shaded, the first 3 bracketed as 1', '5/3 = 1/3 + 1/3 + 1/3 + 1/3 + 1/3', '5/3 = 2/3 + 3/3', '5/3 = 1/3 + 1/3 + 3/3'])
W("M5 L2 PS 2c", "frac_as_sums", kind="solved", x="7/5", d=5, m=3, solution=['tape diagram: 7 fifths shaded, the first 5 bracketed as 1', '7/5 = 5/5 + 2/5', '7/5 = 3/5 + 4/5', '7/5 = 1 + 2/5'])
W("M5 L2 PS 2d", "frac_as_sums", kind="solved", x="1 1/3", d=3, m=3, solution=['tape diagram: 4 thirds shaded, the first 3 bracketed as 1', '1 1/3 = 1/3 + 1/3 + 1/3 + 1/3', '1 1/3 = 3/3 + 1/3', '1 1/3 = 2/3 + 2/3'])


# ------------------------------------------------------------------ Lesson 3 (TE pp. 42-53)
W("M5 L3 AP ab", "groups_total", kind="solved", k=4, x=6, solution=[
    "tape diagram: 4 units of 6, the whole marked ?",
    "6 + 6 + 6 + 6 = 24",
    "4 × 6 = 24",
    "multiplication is repeated addition: both sentences mean 4 groups of 6"])
W("M5 L3 AP c", "part_of_groups", kind="solved", k=4, j=3, solution=[
    "tape diagram of 4 equal units, the whole 24; 3 units shaded",
    "the 3 shaded units are 3/4 of the tape"])
W("M5 L3 CD P1", "as_whole_times_unit", x="3/4", solution=[
    "tape diagram of 4 equal parts, 3 shaded: 3/4",
    "3/4 = 1/4 + 1/4 + 1/4",
    "there are 3 fourths in 3/4: 3 groups of 1/4",
    "3/4 = 3 × 1/4"])
W("M5 L3 CD P2", "tape_as_whole_times_unit", tape={"whole": 8, "shaded": 10}, solution=[
    "1 is bracketed: it is cut into 8 units, so the unit is 1/8",
    "there are 10 eighths in all: 10/8",
    "10/8 = 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8",
    "10/8 = 10 × 1/8"])
W("M5 L3 CD P3 10/8", "tape_products", tape=T(8, 8, 2), solution=[
    "the 8 eighths that make 1 grouped, and 2 more eighths",
    "10/8 = (8 × 1/8) + (2 × 1/8)"])
W("M5 L3 CD P3 5/3", "as_whole_times_unit", x="5/3", solution=[
    "tape diagram: 5 equal parts, each 1/3; 3 thirds bracketed as 1",
    "five thirds: 5/3 = 5 × 1/3"])
W("M5 L3 CD P3 5/3 products", "one_plus_products", x="5/3", solution=[
    "the 1 is 3 × 1/3, and 2 × 1/3 more",
    "5/3 = (3 × 1/3) + (2 × 1/3)"])
W("M5 L3 SD 5/5", "tape_products", tape=T(5, 3, 2), solution=[
    "5/5 = 3/5 + 2/5",
    "5/5 = (3 × 1/5) + (2 × 1/5)"])
W("M5 L3 PS 1b", "tape_as_whole_times_unit", kind="solved", tape={"whole": 5, "shaded": 2}, solution=[
    "2/5 = 1/5 + 1/5",
    "2/5 = 2 × 1/5"])
W("M5 L3 PS 1c", "tape_as_whole_times_unit", kind="solved", tape={"whole": 6, "shaded": 5}, solution=[
    "5/6 = 1/6 + 1/6 + 1/6 + 1/6 + 1/6",
    "5/6 = 5 × 1/6"])
W("M5 L3 PS 1d", "tape_as_whole_times_unit", kind="solved", tape={"whole": 8, "shaded": 6}, solution=[
    "6/8 = 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8",
    "6/8 = 6 × 1/8"])
W("M5 L3 PS 1e", "tape_as_whole_times_unit", kind="solved", tape={"whole": 3, "shaded": 4}, solution=[
    "4/3 = 1/3 + 1/3 + 1/3 + 1/3",
    "4/3 = 4 × 1/3"])
W("M5 L3 PS 3a", "as_whole_times_unit", kind="solved", x="4/5", solution=[
    "tape diagram: 5 parts of 1/5 bracketed as 1, 4 shaded",
    "4/5 = 4 × 1/5"])
W("M5 L3 PS 3b", "as_whole_times_unit", kind="solved", x="5/8", solution=[
    "tape diagram: 8 parts of 1/8 bracketed as 1, 5 shaded",
    "5/8 = 5 × 1/8"])
W("M5 L3 PS 3c", "as_whole_times_unit", kind="solved", x="7/9", solution=[
    "tape diagram: 9 parts of 1/9 bracketed as 1, 7 shaded",
    "7/9 = 7 × 1/9"])
W("M5 L3 PS 3d", "as_whole_times_unit", kind="solved", x="7/4", solution=[
    "tape diagram: parts of 1/4, 7 shaded, the first 4 bracketed as 1",
    "7/4 = 7 × 1/4"])
W("M5 L3 PS 3e", "as_whole_times_unit", kind="solved", x="7/6", solution=[
    "tape diagram: parts of 1/6, 7 shaded, the first 6 bracketed as 1",
    "7/6 = 7 × 1/6"])


# ------------------------------------------------------------------ Lesson 4 (TE pp. 53-65)
W("M5 L4 AP", "count_unit_in", kind="solved", x="2 × 3/4", u="1/4", solution=[
    "tape diagram: 6 parts of 1/4 shaded, the first 4 bracketed as 1",
    "6 × 1/4 = 6/4",
    "6 parts of 1/4"])
W("M5 L4 CD P1 1/3 in sixths", "equiv_with_denominator", x="1/3", d=6, solution=[
    "tape diagram of 1 in thirds, 1 third shaded; each third cut in half: 6 parts in 1, each 1/6",
    "2 sixths are shaded; they take up the same space as 1/3",
    "1/3 = 1/6 + 1/6 = 2/6",
    "1/3 = 2 × 1/6 = 2/6"])
W("M5 L4 CD P1 1/3 in twelfths", "equiv_with_denominator", x="1/3", d=12, solution=[
    "each sixth cut into 2 equal parts: 12 parts in 1, each 1/12",
    "2/12 = 1/6",
    "1/3 = 1/6 + 1/6 = (1/12 + 1/12) + (1/12 + 1/12)",
    "1/3 = (2 × 1/12) + (2 × 1/12)",
    "1/3 = 4 × 1/12 = 4/12"])
W("M5 L4 CD P2 1/5", "equiv_with_denominator", x="1/5", d=15, solution=[
    "tape diagram, 1/5 shaded; each fifth cut into 3 equal parts: 15 parts, each 1/15",
    "1/5 = 1/15 + 1/15 + 1/15 = 3/15",
    "1/5 = 3 × 1/15",
    "number bond: 1/5 with parts 1/15, 1/15, 1/15"])
W("M5 L4 CD P2 2/5", "equiv_with_denominator", x="2/5", d=15, solution=[
    "2/5 = 3/15 + 3/15 = 6/15",
    "2/5 = (3 × 1/15) + (3 × 1/15) = 6/15",
    "2/5 = 2 × 1/5 = 2 × 3/15 = 6/15"])
W("M5 L4 CD P3", "equiv_show", x="2/6", y="4/12", solution=[
    "tape diagram of sixths, 2/6 shaded; each sixth cut in half: 4 twelfths shaded",
    "number bond: 2/6 with parts 1/12, 1/12, 1/12, 1/12",
    "2/6 = (1/12 + 1/12) + (1/12 + 1/12) = 4/12",
    "2/6 = (2 × 1/12) + (2 × 1/12) = 4/12",
    "2/6 = 4 × 1/12 = 4/12"])
W("M5 L4 CD P3 2/3", "equiv_with_denominator", x="2/3", d=12, solution=[
    ["1/3 = 2/6 and 1/6 = 2/12, so 1/3 = 4/12",
     "2/3 is double 1/3: 2/3 = 8/12"],
    ["2/3 = 4/6, and each sixth is 2 twelfths: 4 × 2 = 8, so 2/3 = 8/12"],
])
W("M5 L4 PS 1b", "smaller_unit_sums", kind="solved", x="1/3", m=2, solution=['each shaded part of the 3-part tape cut into 2 with dashed lines: 1/3 = 1/6 + 1/6', 'each shaded part of the 3-part tape cut into 4 with dashed lines: 1/3 = 1/12 + 1/12 + 1/12 + 1/12'])
W("M5 L4 PS 1c", "smaller_unit_sums", kind="solved", x="1/4", m=2, solution=['each shaded part of the 4-part tape cut into 2 with dashed lines: 1/4 = 1/8 + 1/8', 'each shaded part of the 4-part tape cut into 3 with dashed lines: 1/4 = 1/12 + 1/12 + 1/12'])
W("M5 L4 PS 1d", "smaller_unit_sums", kind="solved", x="1/5", m=2, solution=['each shaded part of the 5-part tape cut into 2 with dashed lines: 1/5 = 1/10 + 1/10', 'each shaded part of the 5-part tape cut into 3 with dashed lines: 1/5 = 1/15 + 1/15 + 1/15'])
W("M5 L4 PS 2a", "smaller_unit_sums", kind="solved", x="2/3", m=2, solution=['each part of the 3-part tape cut into 3 with dashed lines: 2/3 = 1/9 + 1/9 + 1/9 + 1/9 + 1/9 + 1/9', 'each part of the 3-part tape cut into 2 with dashed lines: 2/3 = 1/6 + 1/6 + 1/6 + 1/6'])
W("M5 L4 PS 2b", "smaller_unit_sums", kind="solved", x="3/5", m=2, solution=['each part of the 5-part tape cut into 2 with dashed lines: 3/5 = 1/10 + 1/10 + 1/10 + 1/10 + 1/10 + 1/10', 'each part of the 5-part tape cut into 3 with dashed lines: 3/5 = 1/15 + 1/15 + 1/15 + 1/15 + 1/15 + 1/15 + 1/15 + 1/15 + 1/15'])
W("M5 L4 PS 3b", "equiv_show", kind="solved", x="2/6", y="4/12", solution=['tape diagram of sixths, 2 shaded and bracketed as 2/6; each sixth cut in half with dashed lines', 'the shaded part bracketed below as 4/12'])
W("M5 L4 PS 3c", "equiv_show", kind="solved", x="3/4", y="6/8", solution=['tape diagram of fourths, 3 shaded and bracketed as 3/4; each fourth cut in half with dashed lines', 'the shaded part bracketed below as 6/8'])
W("M5 L4 PS 3d", "equiv_show", kind="solved", x="3/4", y="9/12", solution=['tape diagram of fourths, 3 shaded and bracketed as 3/4; each fourth cut into 3 with dashed lines', 'the shaded part bracketed below as 9/12'])
W("M5 L4 PS 4", "equiv_show", kind="solved", x="1/2", y="4/8", solution=['tape diagram of halves, 1 shaded; each half cut into 4 with dashed lines', '1/2 = 4 × 1/8 = 4/8'])
W("M5 L4 PS 5", "equiv_show", kind="solved", x="2/3", y="6/9", solution=['tape diagram of thirds, 2 shaded; each third cut into 3 with dashed lines', '2/3 = 6 × 1/9 = 6/9'])
W("M5 L4 PS 6", "equiv_show", kind="solved", x="4/6", y="8/12", solution=['tape diagram of sixths, 4 shaded; each sixth cut in half with dashed lines', '4/6 = 8 × 1/12 = 8/12'])


# ------------------------------------------------------------------ Lesson 5 (TE pp. 66-77)
W("M5 L5 AP", "equiv_test", kind="solved", x="2/6", y="4/12", solution=[
    "tape diagram of 6 equal parts, 2 shaded and each labelled 1/6; each part cut in half with dashed lines, the shaded ones labelled 1/12",
    "2/6 = 1/12 + 1/12 + 1/12 + 1/12 = 4/12",
    "2/6 = (2 × 1/12) + (2 × 1/12), or 2/6 = 4 × 1/12",
    "both are right: 2/6 is the same amount as 4/12"])
W("M5 L5 CD P1", "equiv_show", x="1/5", y="2/10", solution=[
    "area model: 5 equal columns, 1 shaded: 1/5",
    "a horizontal dotted line cuts the whole into 2 equal rows: each fifth is cut into 2, making 10 parts, tenths",
    "2 tenths are shaded; the shaded area has not changed",
    "1/5 = (1/10 + 1/10) = 2/10",
    "1/5 = 2 × 1/10 = 2/10"])
W("M5 L5 CD P2", "equiv_show", x="1/3", y="4/12", solution=[
    "area model: 3 equal columns, 1 shaded: 1/3",
    "one horizontal line would make sixths, two ninths; three lines make 4 rows: 12 parts",
    "4/12 are shaded",
    "1/3 = 1/12 + 1/12 + 1/12 + 1/12 = 4/12",
    "1/3 = (2 × 1/12) + (2 × 1/12) = 4/12; 1/3 = 4 × 1/12 = 4/12"])
W("M5 L5 CD P3", "equiv_show", x="1/2", y="5/10", solution=[
    "area model cut in half, 1 half shaded",
    "10 equal parts are needed; with 2 halves that is 5 in each: lines across make 5 rows",
    "1/2 = 1/10 + 1/10 + 1/10 + 1/10 + 1/10 = 5/10",
    "1/2 = 5 × 1/10 = 5/10"])
W("M5 L5 PS 1b", "area_rows_equiv", kind="solved", model={"columns": 5, "shaded": 1}, r=2, solution=[
    "1 horizontal line drawn: 2 rows, 10 equal parts, 2 of them shaded",
    "1/5 = 2/10",
    "1/5 = 1/10 + 1/10 = 2/10",
    "1/5 = 2 × 1/10 = 2/10"])
W("M5 L5 PS 1c", "area_rows_equiv", kind="solved", model={"columns": 3, "shaded": 1}, r=4, solution=[
    "3 horizontal lines drawn: 4 rows, 12 equal parts, 4 of them shaded",
    "1/3 = 4/12",
    "1/3 = 1/12 + 1/12 + 1/12 + 1/12 = 4/12",
    "1/3 = 4 × 1/12 = 4/12"])
W("M5 L5 PS 2a", "equiv_show", kind="solved", x="1/2", y="3/6", solution=[
    "area model: 2 columns, 1 shaded, cut by horizontal lines into 3 rows: 6 equal parts, 3 of them shaded",
    "1/2 = 1/6 + 1/6 + 1/6 = 3/6",
    "1/2 = 3 × 1/6 = 3/6"])
W("M5 L5 PS 2b", "equiv_show", kind="solved", x="1/2", y="4/8", solution=[
    "area model: 2 columns, 1 shaded, cut by horizontal lines into 4 rows: 8 equal parts, 4 of them shaded",
    "1/2 = 1/8 + 1/8 + 1/8 + 1/8 = 4/8",
    "1/2 = 4 × 1/8 = 4/8"])
W("M5 L5 PS 2c", "equiv_show", kind="solved", x="1/2", y="5/10", solution=[
    "area model: 2 columns, 1 shaded, cut by horizontal lines into 5 rows: 10 equal parts, 5 of them shaded",
    "1/2 = 1/10 + 1/10 + 1/10 + 1/10 + 1/10 = 5/10",
    "1/2 = 5 × 1/10 = 5/10"])
W("M5 L5 PS 2d", "equiv_show", kind="solved", x="1/3", y="2/6", solution=[
    "area model: 3 columns, 1 shaded, cut by horizontal lines into 2 rows: 6 equal parts, 2 of them shaded",
    "1/3 = 1/6 + 1/6 = 2/6",
    "1/3 = 2 × 1/6 = 2/6"])
W("M5 L5 PS 2e", "equiv_show", kind="solved", x="1/3", y="4/12", solution=[
    "area model: 3 columns, 1 shaded, cut by horizontal lines into 4 rows: 12 equal parts, 4 of them shaded",
    "1/3 = 1/12 + 1/12 + 1/12 + 1/12 = 4/12",
    "1/3 = 4 × 1/12 = 4/12"])
W("M5 L5 PS 2f", "equiv_show", kind="solved", x="1/4", y="3/12", solution=[
    "area model: 4 columns, 1 shaded, cut by horizontal lines into 3 rows: 12 equal parts, 3 of them shaded",
    "1/4 = 1/12 + 1/12 + 1/12 = 3/12",
    "1/4 = 3 × 1/12 = 3/12"])
W("M5 L5 PS 3", "equiv_show", kind="solved", x="1/12 + 1/12 + 1/12", y="1/4", solution=[
    "in the area model, the area of three twelfths equals the area of 1/4 of the model, so the fractions are equal"])


# ------------------------------------------------------------------ Lesson 6 (TE pp. 77-90)
W("M5 L6 AP 4/8", "equiv_show", kind="solved", x="1/2", y="4/8", solution=[
    "area model in 2 columns, 1 shaded: 1/2",
    "a dashed line across makes 2/4",
    "dashed lines across again make 4/8",
    "1/2 = 2/4 = 4/8"])
W("M5 L6 AP 6/12", "equiv_show", kind="solved", x="1/2", y="6/12", solution=[
    "area model in 2 columns, 1 shaded: 1/2",
    "dashed lines across make 3 rows: 3/6",
    "each part cut again: 6/12",
    "1/2 = 3/6 = 6/12"])
W("M5 L6 AP 5/10", "equiv_show", kind="solved", x="1/2", y="5/10", solution=[
    "area model in 2 columns, 1 shaded: 1/2",
    "dashed lines across make 5 rows: 5/10",
    "1/2 = 5/10"])
W("M5 L6 AP conclusion", "equiv_all", kind="solved", xs=["4/8", "6/12", "5/10"],
  note="from the parts before: 1/2 = 4/8, 1/2 = 6/12, 1/2 = 5/10", solution=[
    "each model started with 1/2 and was cut into smaller parts; the shaded amount did not change",
    "so 4/8, 6/12 and 5/10 are each equal to 1/2: 4/8 = 6/12 = 5/10"])
W("M5 L6 CD P1", "equiv_show", x="3/4", y="6/8", solution=[
    "area model of 1 in 4 columns, 3/4 shaded",
    "a line across splits each fourth into 2 equal parts: eighths",
    "6 eighths are shaded",
    "3/4 = (1/8 + 1/8) + (1/8 + 1/8) + (1/8 + 1/8) = 6/8",
    "3/4 = 3 × 2/8 = 6 × 1/8 = 6/8"])
W("M5 L6 CD P2", "equiv_show", x="2/3", y="8/12", solution=[
    "thirds are the larger units, so 2/3 is drawn first: 1 cut into thirds, 2 shaded",
    "three lines across cut the thirds into 12 equal parts; 8 of them are shaded",
    "2/3 = 1/3 + 1/3 = (1/12 + 1/12 + 1/12 + 1/12) + (1/12 + 1/12 + 1/12 + 1/12) = 8/12",
    "2/3 = 8 × 1/12 = 8/12",
    "2/3 = (4 × 1/12) + (4 × 1/12) = 8/12"])
W("M5 L6 CD P3 1/3", "area_rows_equiv", model={"columns": 3, "shaded": 1}, r=2, solution=[
    "area model in 3 columns, 1 shaded; one line across: 6 parts, 2 shaded",
    "1/3 = 2/6"])
W("M5 L6 CD P3 3/4", "area_rows_equiv", model={"columns": 4, "shaded": 3}, r=3, solution=[
    "area model in 4 columns, 3 shaded; two lines across: 12 parts, 9 shaded",
    "3/4 = 9/12"])
W("M5 L6 CD P3 2/5", "area_rows_equiv", model={"columns": 5, "shaded": 2}, r=3, solution=[
    "area model in 5 columns, 2 shaded; two lines across: 15 parts, 6 shaded",
    "2/5 = 6/15"])
W("M5 L6 CD P3 5/3", "area_rows_equiv", model={"columns": 3, "shaded": 5}, r=2, solution=[
    "area model of 5 parts, each 1/3, with 1 labelled after 3 units",
    "one line across: 6 units in 1",
    "5/3 = 10/6"])
W("M5 L6 PS 1b", "equiv_with_denominator", kind="solved", x="2/5", d=10, solution=[
    "area model in 5 columns, 2 shaded; a line across makes tenths",
    "2/5 = 4/10",
    "1/5 + 1/5 = (1/10 + 1/10) + (1/10 + 1/10) = 4/10",
    "(1/10 + 1/10) + (1/10 + 1/10) = (2 × 1/10) + (2 × 1/10) = 4/10",
    "2/5 = 4 × 1/10 = 4/10"])
W("M5 L6 PS 1c", "equiv_with_denominator", kind="solved", x="3/4", d=12, solution=[
    "area model in 4 columns, 3 shaded; two lines across make twelfths",
    "3/4 = 9/12",
    "1/4 + 1/4 + 1/4 = (1/12 + 1/12 + 1/12) + (1/12 + 1/12 + 1/12) + (1/12 + 1/12 + 1/12) = 9/12",
    "(1/12 + 1/12 + 1/12) + (1/12 + 1/12 + 1/12) + (1/12 + 1/12 + 1/12) = (3 × 1/12) + (3 × 1/12) + (3 × 1/12) = 9/12",
    "3/4 = 9 × 1/12 = 9/12"])
W("M5 L6 PS 2a", "equiv_show", kind="solved", x="3/5", y="6/10", solution=[
    "area model in 5 columns, 3 shaded, cut by a line across into tenths",
    "1/5 + 1/5 + 1/5 = (1/10 + 1/10) + (1/10 + 1/10) + (1/10 + 1/10) = 6/10",
    "(1/10 + 1/10) + (1/10 + 1/10) + (1/10 + 1/10) = (2 × 1/10) + (2 × 1/10) + (2 × 1/10) = 6/10",
    "3/5 = 6 × 1/10 = 6/10"])
W("M5 L6 PS 2b", "equiv_show", kind="solved", x="3/4", y="6/8", solution=[
    "area model in 4 columns, 3 shaded, cut by a line across into eighths",
    "1/4 + 1/4 + 1/4 = (1/8 + 1/8) + (1/8 + 1/8) + (1/8 + 1/8) = 6/8",
    "(1/8 + 1/8) + (1/8 + 1/8) + (1/8 + 1/8) = (2 × 1/8) + (2 × 1/8) + (2 × 1/8) = 6/8",
    "3/4 = 6 × 1/8 = 6/8"])


# ------------------------------------------------------------------ Lesson 7 (TE pp. 93-105)
W("M5 L7 AP", "equiv_any", kind="solved", x="4/7", solution=[
    ["area model in 7 columns, 4 shaded and bracketed as 4/7",
     "one dashed line across: 14 parts, 8 shaded, bracketed as 8/14",
     "4/7 = 8/14"],
    ["area model in 7 columns, 4 shaded and bracketed as 4/7",
     "two dashed lines across: 21 parts, 12 shaded, bracketed as 12/21",
     "4/7 = 12/21"],
])
W("M5 L7 CD P1 1/3", "equiv_scale", x="1/3", k=2, solution=[
    "area model in thirds, 1/3 shaded; one line across",
    "the units become half the size; the number of units in the whole doubles from 3 to 6",
    "the selected units double from 1 to 2",
    "1/3 = (1 × 2)/(3 × 2) = 2/6"])
W("M5 L7 CD P1 1/2", "equiv_scale", x="1/2", k=4, solution=[
    "area model in halves, 1/2 shaded; three dotted lines across make 4 times as many units",
    "the units in the whole: 2 become 8; the selected units: 1 becomes 4; the shaded area is the same",
    "1/2 = (1 × 4)/(2 × 4) = 4/8"])
W("M5 L7 CD P2", "equiv_any", x="1/4", solution=[
    "area model in 4 columns, 1/4 shaded; one horizontal line doubles the number of units",
    "the units are half the size and there are twice as many",
    "1/4 = (1 × 2)/(4 × 2) = 2/8",
    "the denominator doubles because the units in the whole double; the numerator doubles because the selected units double"])
W("M5 L7 CD P3", "equiv_scale", x="1/3", k=3, solution=[
    "triple the number of units: multiply the numerator and denominator by 3",
    "1/3 = (1 × 3)/(3 × 3) = 3/9",
    "area model in 3 columns, 1 shaded, cut by two lines across: 3 of 9 parts shaded, which proves 1/3 = 3/9"])
W("M5 L7 PS 1b", "area_rows_equiv", kind="solved", model={"columns": 2, "shaded": 1}, r=3, solution=[
    "1/2 = (1 × 3)/(2 × 3) = 3/6"])
W("M5 L7 PS 1c", "area_rows_equiv", kind="solved", model={"columns": 2, "shaded": 1}, r=4, solution=[
    "1/2 = (1 × 4)/(2 × 4) = 4/8"])
W("M5 L7 PS 1d", "area_rows_equiv", kind="solved", model={"columns": 2, "shaded": 1}, r=5, solution=[
    "1/2 = (1 × 5)/(2 × 5) = 5/10"])
W("M5 L7 PS 2a", "equiv_any", kind="solved", x="1/4", solution=[
    "area model in 4 columns, 1 shaded; 3 lines across make 4 rows",
    "1/4 = (1 × 4)/(4 × 4) = 4/16"])
W("M5 L7 PS 2b", "equiv_any", kind="solved", x="1/5", solution=[
    "area model in 5 columns, 1 shaded; 2 lines across make 3 rows",
    "1/5 = (1 × 3)/(5 × 3) = 3/15"])
W("M5 L7 PS 2c", "equiv_any", kind="solved", x="1/6", solution=[
    "area model in 6 columns, 1 shaded; 2 lines across make 3 rows",
    "1/6 = (1 × 3)/(6 × 3) = 3/18"])
W("M5 L7 PS 2d", "equiv_any", kind="solved", x="1/7", solution=[
    "area model in 7 columns, 1 shaded; 1 line across makes 2 rows",
    "1/7 = (1 × 2)/(7 × 2) = 2/14"])
W("M5 L7 PS 3a", "equiv_with_denominator", kind="solved", x="1/3", d=6, solution=[
    "area model in 3 columns, 1 shaded; lines across make 2 rows",
    "1/3 = (1 × 2)/(3 × 2) = 2/6"])
W("M5 L7 PS 3b", "equiv_with_denominator", kind="solved", x="1/3", d=9, solution=[
    "area model in 3 columns, 1 shaded; lines across make 3 rows",
    "1/3 = (1 × 3)/(3 × 3) = 3/9"])
W("M5 L7 PS 3c", "equiv_with_denominator", kind="solved", x="1/3", d=12, solution=[
    "area model in 3 columns, 1 shaded; lines across make 4 rows",
    "1/3 = (1 × 4)/(3 × 4) = 4/12"])


# ------------------------------------------------------------------ Lesson 8 (TE pp. 105-116)
W("M5 L8 AP", "equiv_test", kind="solved", x="3/12", y="1/4", solution=[
    "area model of the bar in 4 columns, 1 shaded and labelled 1/4; dashed lines across make 3 rows",
    "the smaller unit is twelfths; 3 twelfths are the same as 1 fourth",
    "1/4 = (1 × 3)/(4 × 3) = 3/12",
    "3/12 = 1/4: both are right"])
W("M5 L8 CD P1 2/3", "equiv_scale", x="2/3", k=4, solution=[
    "area model of 2/3; three lines across",
    "each unit is cut into 4 smaller units: 3 units become 12, the 2 selected become 8",
    "2/3 = (2 × 4)/(3 × 4) = 8/12",
    "the selected area has not changed: more, smaller units"])
W("M5 L8 CD P1 5/6", "equiv_with_denominator", x="5/6", d=12, solution=[
    "area model of 5/6; each of the 6 units cut into 2 parts makes 12 units",
    "twice as many units in the whole and twice as many selected, each half as big",
    "5/6 = (5 × 2)/(6 × 2) = 10/12"])
W("M5 L8 CD P2 6/8", "equiv_fix", statement="3/4 = 6/8", solution=[
    "3 × 2 = 6 and 4 × 2 = 8: the numerator and denominator are both multiplied by 2",
    "3/4 = (3 × 2)/(4 × 2) = 6/8",
    "area model of 3/4 with a line across: 6 of 8 parts shaded",
    "true"])
W("M5 L8 CD P2 6/12", "equiv_fix", statement="3/4 = 6/12", solution=[
    "3 × 2 = 6 but 4 × 3 = 12: the numerator is multiplied by 2 and the denominator by 3",
    "area model of 3/4 cut into twelfths: 9 units shaded, not 6",
    "3/4 = (3 × 3)/(4 × 3) = 9/12, not 6/12: false",
    "corrected: 3/4 = 9/12, or 3/4 = (3 × 2)/(4 × 2) = 6/8"])
W("M5 L8 CD P3", "equiv_any", x="3/5", solution=[
    "multiply the numerator and denominator by the same number, 2",
    "3/5 = (3 × 2)/(5 × 2) = 6/10",
    "area model of 3/5 with a line across: 6 of 10 parts shaded confirms it"])
W("M5 L8 PS 1b", "area_rows_equiv", kind="solved", model={"columns": 4, "shaded": 3}, r=3, solution=[
    "3/4 = (3 × 3)/(4 × 3) = 9/12"])
W("M5 L8 PS 1c", "area_rows_equiv", kind="solved", model={"columns": 5, "shaded": 4}, r=2, solution=[
    "4/5 = (4 × 2)/(5 × 2) = 8/10"])
W("M5 L8 PS 1d", "area_rows_equiv", kind="solved", model={"columns": 6, "shaded": 5}, r=2, solution=[
    "5/6 = (5 × 2)/(6 × 2) = 10/12"])
W("M5 L8 PS 2a", "equiv_with_denominator", kind="solved", x="3/5", d=10, solution=[
    "area model in 5 columns, 3 shaded; lines across make 2 rows",
    "3/5 = (3 × 2)/(5 × 2) = 6/10"])
W("M5 L8 PS 2b", "equiv_with_denominator", kind="solved", x="3/5", d=15, solution=[
    "area model in 5 columns, 3 shaded; lines across make 3 rows",
    "3/5 = (3 × 3)/(5 × 3) = 9/15"])
W("M5 L8 PS 3a", "equiv_show", kind="solved", x="2/5", y="4/10", solution=[
    "area model in 5 columns, 2 shaded, cut by lines across into 2 rows: 4 of 10 parts shaded"])
W("M5 L8 PS 3b", "equiv_show", kind="solved", x="2/3", y="8/12", solution=[
    "area model in 3 columns, 2 shaded, cut by lines across into 4 rows: 8 of 12 parts shaded"])
W("M5 L8 PS 3c", "equiv_show", kind="solved", x="3/6", y="6/12", solution=[
    "area model in 6 columns, 3 shaded, cut by lines across into 2 rows: 6 of 12 parts shaded"])
W("M5 L8 PS 3d", "equiv_show", kind="solved", x="4/6", y="8/12", solution=[
    "area model in 6 columns, 4 shaded, cut by lines across into 2 rows: 8 of 12 parts shaded"])
W("M5 L8 PS 4a", "equiv_any", kind="solved", x="3/4", solution=[
    "3/4 = (3 × 2)/(4 × 2) = 6/8"])
W("M5 L8 PS 4b", "equiv_any", kind="solved", x="4/5", solution=[
    "4/5 = (4 × 3)/(5 × 3) = 12/15"])
W("M5 L8 PS 4c", "equiv_any", kind="solved", x="7/6", solution=[
    "7/6 = (7 × 2)/(6 × 2) = 14/12"])
W("M5 L8 PS 4d", "equiv_any", kind="solved", x="12/7", solution=[
    "12/7 = (12 × 2)/(7 × 2) = 24/14"])
W("M5 L8 PS 5a", "equiv_fix", kind="solved", statement="4/3 = 8/9", solution=[
    "4/3 = (4 × 2)/(3 × 2) = 8/6"])
W("M5 L8 PS 5b", "equiv_fix", kind="solved", statement="5/4 = 10/8", solution=[
    "5/4 = (5 × 2)/(4 × 2) = 10/8",
    "true"])
W("M5 L8 PS 5c", "equiv_fix", kind="solved", statement="4/5 = 12/10", solution=[
    "4/5 = (4 × 3)/(5 × 3) = 12/15"])
W("M5 L8 PS 5d", "equiv_fix", kind="solved", statement="4/6 = 12/18", solution=[
    "4/6 = (4 × 3)/(6 × 3) = 12/18",
    "true"])


# ------------------------------------------------------------------ Lesson 9 (TE pp. 116-129)
W("M5 L9 AP 1 in", "convert_up", kind="solved", q=1, unit="in", to="ft", solution=[
    "tape diagram: 1 foot = 12 inches, 12 equal parts, 1 shaded",
    "1 inch = 1/12 foot"])
W("M5 L9 AP 3 in", "convert_up", kind="solved", q=3, unit="in", to="ft", solution=[
    "tape diagram: 1 foot, 12 equal parts, 3 shaded",
    "3 inches = 3/12 foot"])
W("M5 L9 CD P1", "equiv_larger_unit", x="6/12", solution=[
    "area model of 6/12: half of it is shaded, so it shows 1/2",
    "halves are the larger unit: the smaller units circled in groups of 6",
    "12 units in the whole in groups of 6: 12 ÷ 6 = 2",
    "6 units selected make 1 group of 6: 6 ÷ 6 = 1",
    "6/12 = (6 ÷ 6)/(12 ÷ 6) = 1/2",
    "the units are 6 times as large and there are 6 times fewer of them"])
W("M5 L9 CD P2", "same_unit_fraction", x="2/8", y="3/12", solution=[
    "area model of 2/8: units grouped in 2s; 1 group of 2 is shaded and there are 4 groups of 2 in the whole",
    "2/8 = (2 ÷ 2)/(8 ÷ 2) = 1/4",
    "area model of 3/12: groups of 2 would mix shaded and unshaded units; groups of 3 work, as 3 units are shaded",
    "1 group of 3 is shaded; there are 4 groups of 3 in all",
    "3/12 = (3 ÷ 3)/(12 ÷ 3) = 1/4",
    "both equal 1/4"])
W("M5 L9 CD P3", "same_unit_fraction", x="2/6", y="4/12", solution=[
    ["area models of 2/6 and 4/12",
     "2/6: groups of 2 (groups of 3 would not make equal groups of shaded and unshaded units): 2/6 = (2 ÷ 2)/(6 ÷ 2) = 1/3",
     "4/12: 4 is a factor of both 4 and 12, so groups of 4: 4/12 = (4 ÷ 4)/(12 ÷ 4) = 1/3",
     "1/3 = 4/12 = 2/6"],
    ["area models of 2/6 and 4/12",
     "2/6: groups of 2: 2/6 = (2 ÷ 2)/(6 ÷ 2) = 1/3",
     "4/12: groups of 2 and then 2 again: (4 ÷ 2)/(12 ÷ 2) = 2/6, (2 ÷ 2)/(6 ÷ 2) = 1/3",
     "1/3 = 4/12 = 2/6"],
])
W("M5 L9 PS 1b", "equiv_larger_unit", kind="solved", x="3/6", solution=[
    "area model of 3/6: the units circled in groups of 3",
    "3/6 = (3 ÷ 3)/(6 ÷ 3) = 1/2"])
W("M5 L9 PS 1c", "equiv_larger_unit", kind="solved", x="5/10", solution=[
    "area model of 5/10: the units circled in groups of 5",
    "5/10 = (5 ÷ 5)/(10 ÷ 5) = 1/2"])
W("M5 L9 PS 1d", "equiv_larger_unit", kind="solved", x="4/8", solution=[
    "area model of 4/8: the units circled in groups of 4",
    "4/8 = (4 ÷ 4)/(8 ÷ 4) = 1/2"])
W("M5 L9 PS 2a", "equiv_larger_unit", kind="solved", x="2/6", solution=[
    "area model of 2/6: the units circled in groups of 2",
    "2/6 = (2 ÷ 2)/(6 ÷ 2) = 1/3"])
W("M5 L9 PS 2b", "equiv_larger_unit", kind="solved", x="2/8", solution=[
    "area model of 2/8: the units circled in groups of 2",
    "2/8 = (2 ÷ 2)/(8 ÷ 2) = 1/4"])
W("M5 L9 PS 2c", "equiv_larger_unit", kind="solved", x="2/10", solution=[
    "area model of 2/10: the units circled in groups of 2",
    "2/10 = (2 ÷ 2)/(10 ÷ 2) = 1/5"])
W("M5 L9 PS 2d", "equiv_larger_unit", kind="solved", x="2/12", solution=[
    "area model of 2/12: the units circled in groups of 2",
    "2/12 = (2 ÷ 2)/(12 ÷ 2) = 1/6"])
W("M5 L9 PS 3", "same_unit_fraction", kind="solved", x="2/6", y="3/9", solution=[
    "area models of 2/6 and 3/9, the units circled in groups of 2 and of 3",
    "2/6 = (2 ÷ 2)/(6 ÷ 2) = 1/3",
    "3/9 = (3 ÷ 3)/(9 ÷ 3) = 1/3"])
W("M5 L9 PS 4", "same_unit_fraction", kind="solved", x="2/8", y="3/12", solution=[
    "area models of 2/8 and 3/12, the units circled in groups of 2 and of 3",
    "2/8 = (2 ÷ 2)/(8 ÷ 2) = 1/4",
    "3/12 = (3 ÷ 3)/(12 ÷ 3) = 1/4"])


# ------------------------------------------------------------------ Lesson 10 (TE pp. 129-143)
W("M5 L10 AP a", "rest_in_unit", kind="solved", x="9/12", d=4, solution=[
    "number bond: 1 with parts 9/12 and 3/12",
    "3/12 = (3 ÷ 3)/(12 ÷ 3) = 1/4",
    "the rest is 1/4"])
W("M5 L10 AP b", "convert", kind="solved", q="1/4", unit="dollar", to="cent", note="1/4 from part a", solution=[
    "1/4 = (1 × 25)/(4 × 25) = 25/100",
    "25 cents"])
W("M5 L10 CD P1", "equiv_largest_unit", x="10/12", solution=[
    "area model of 10/12",
    "10 does not divide 12, so the units cannot be grouped in 10s",
    "try groups of 2, then 3, then 4, ...: only groups of 2 divide both 10 and 12 evenly",
    "the 10 shaded units become 5 groups of 2; the 12 units become 6 groups of 2",
    "10/12 = (10 ÷ 2)/(12 ÷ 2) = 5/6",
    "the factors of 12 are 1, 2, 3, 4, 6, 12; the factors of 10 are 1, 2, 5, 10; 1 and 2 are factors of both"])
W("M5 L10 CD P2", "equiv_show", x="6/10", y="3/5", solution=[
    "numerator and denominator are both divided by 2, and 2 is a factor of 6 and 10: circle groups of 2",
    "area model of 6/10, units circled in groups of 2: 3 shaded groups of 2 and 5 groups of 2 in all",
    "6/10 = (6 ÷ 2)/(10 ÷ 2) = 3/5"])
W("M5 L10 CD P3", "equiv_larger_unit", x="8/12", solution=[
    "area model of 8/12",
    "2 is a factor of 8 and 12: groups of 2 make 6 groups, 4 shaded: 8/12 = (8 ÷ 2)/(12 ÷ 2) = 4/6",
    "4 is a factor of 8 and 12: groups of 4 make 3 groups, 2 shaded: 8/12 = (8 ÷ 4)/(12 ÷ 4) = 2/3",
    "2/3 and 4/6 are both equal to 8/12; the larger factor gives the larger units"])
W("M5 L10 CD P4", "equiv_largest_unit", x="8/12", solution=[
    "find a factor of both 8 and 12 and divide the numerator and denominator by it",
    "8/12 = (8 ÷ 2)/(12 ÷ 2) = 4/6; 4 and 6 are still both even, so 2 was not the largest",
    "8/12 = (8 ÷ 4)/(12 ÷ 4) = 2/3",
    "the only common factor of 2 and 3 is 1, so 4 is the largest common factor of 8 and 12"])
W("M5 L10 PS 1b", "equiv_larger_unit", kind="solved", x="9/12", solution=[
    "area model of 9/12: the units circled in groups of 3",
    "9/12 = (9 ÷ 3)/(12 ÷ 3) = 3/4"])
W("M5 L10 PS 1c", "equiv_larger_unit", kind="solved", x="6/10", solution=[
    "area model of 6/10: the units circled in groups of 2",
    "6/10 = (6 ÷ 2)/(10 ÷ 2) = 3/5"])
W("M5 L10 PS 1d", "equiv_larger_unit", kind="solved", x="6/8", solution=[
    "area model of 6/8: the units circled in groups of 2",
    "6/8 = (6 ÷ 2)/(8 ÷ 2) = 3/4"])
W("M5 L10 PS 2a", "equiv_larger_unit", kind="solved", x="4/6", solution=[
    "area model of 4/6: the units circled in groups of 2",
    "4/6 = (4 ÷ 2)/(6 ÷ 2) = 2/3"])
W("M5 L10 PS 2b", "equiv_larger_unit", kind="solved", x="8/12", solution=[
    "area model of 8/12: the units circled in groups of 4",
    "8/12 = (8 ÷ 4)/(12 ÷ 4) = 2/3"])
W("M5 L10 PS 3a", "equiv_show", kind="solved", x="4/10", y="2/5", solution=[
    "area model of 4/10, the units circled in groups of 2: 2 shaded groups of 5"])
W("M5 L10 PS 3b", "equiv_show", kind="solved", x="6/9", y="2/3", solution=[
    "area model of 6/9, the units circled in groups of 3: 2 shaded groups of 3"])
W("M5 L10 PS 4a", "equiv_largest_unit", kind="solved", x="4/8", solution=[
    "4/8 = (4 ÷ 4)/(8 ÷ 4) = 1/2"])
W("M5 L10 PS 4b", "equiv_largest_unit", kind="solved", x="12/16", solution=[
    "12/16 = (12 ÷ 4)/(16 ÷ 4) = 3/4"])
W("M5 L10 PS 4c", "equiv_largest_unit", kind="solved", x="12/20", solution=[
    "12/20 = (12 ÷ 4)/(20 ÷ 4) = 3/5"])
W("M5 L10 PS 4d", "equiv_largest_unit", kind="solved", x="16/20", solution=[
    "16/20 = (16 ÷ 4)/(20 ÷ 4) = 4/5"])


# ------------------------------------------------------------------ Lesson 11 (TE pp. 143-158)
W("M5 L11 AP sugar 1", "count_unit_in", kind="solved", x="1/4", u="1/8", solution=[
    "1/4 = (1 × 2)/(4 × 2) = 2/8",
    "2 eighths"])
W("M5 L11 AP sugar 2", "count_unit_in", kind="solved", x="1/4", u="1/8", solution=['number bond: 1/4 with parts 1/8 and 1/8', '2 × 1/8 = 2/8', '2 eighths'])
W("M5 L11 AP whole wheat 1", "count_unit_in", kind="solved", x="3/4", u="1/8", solution=[
    "3/4 = (3 × 2)/(4 × 2) = 6/8",
    "6 eighths"])
W("M5 L11 AP whole wheat 2", "count_unit_in", kind="solved", x="3/4", u="1/8", solution=['number bond: 3/4 with parts 1/4, 1/4, 1/4, each with parts 1/8 and 1/8', '6 × 1/8 = 6/8', '6 eighths'])
W("M5 L11 AP all-purpose 1", "count_unit_in", kind="solved", x="1/2", u="1/8", solution=[
    "1/2 = (1 × 4)/(2 × 4) = 4/8",
    "4 eighths"])
W("M5 L11 AP all-purpose 2", "count_unit_in", kind="solved", x="1/2", u="1/8", solution=['number bond: 1/2 with parts 1/8, 1/8, 1/8, 1/8', '4 × 1/8 = 4/8', '4 eighths'])
W("M5 L11 CD P1 1/2 in fourths", "equiv_scale", x="1/2", k=2, solution=[
    "tape diagram of 1 in halves, 1/2 shaded; the halves decomposed into fourths: 2 fourths shaded",
    "1/2 = (1 × 2)/(2 × 2) = 2/4"])
W("M5 L11 CD P1 2/4 in eighths", "equiv_scale", x="2/4", k=2, solution=[
    "the fourths decomposed into eighths: 4 eighths shaded",
    "2/4 = (2 × 2)/(4 × 2) = 4/8"])
W("M5 L11 CD P1 number line", "equiv_show", x="1/2", y="4/8", solution=[
    "number line from 0 to 1 drawn under the tape diagram, 1/2 labelled",
    "the line decomposed into fourths: 1/2 = 2/4",
    "the line decomposed into eighths: 1/2 = 4/8 and 2/4 = 4/8",
    "1/2 = 2/4 = 4/8: the half became 2, then 4, smaller lengths with the same total length"])
W("M5 L11 CD P2", "equiv_into_parts", x="1/3", p=4, solution=[
    "number line in thirds; 1/3 decomposed into 4 equal parts, each 1/12",
    "1/3 = (1 × 4)/(3 × 4) = 4/12",
    "4/12 = (4 ÷ 4)/(12 ÷ 4) = 1/3: four twelfths join to make one third"])
W("M5 L11 CD P3", "equiv_into_parts", x="2/5", p=6, solution=[
    "number line in fifths, 2/5 located",
    "2 units are to become 6 units: each fifth is decomposed into 3 equal parts",
    "2/5 = (2 × 3)/(5 × 3) = 6/15"])
W("M5 L11 PS 2a", "equiv_show", kind="solved", x="1/4", y="2/8", note="the fractions shown in 1(a) and 1(b)", solution=[
    "1/4 = (1 × 2)/(4 × 2) = 2/8"])
W("M5 L11 PS 2b", "equiv_show", kind="solved", x="1/4", y="3/12", note="the fractions shown in 1(a) and 1(c)", solution=[
    "1/4 = (1 × 3)/(4 × 3) = 3/12"])
W("M5 L11 PS 4a", "equiv_show", kind="solved", x="4/6", y="2/3", note="the fractions shown in 3(b) and 3(a)", solution=[
    "4/6 = (4 ÷ 2)/(6 ÷ 2) = 2/3"])
W("M5 L11 PS 4b", "equiv_show", kind="solved", x="8/12", y="2/3", note="the fractions shown in 3(c) and 3(a)", solution=[
    "8/12 = (8 ÷ 4)/(12 ÷ 4) = 2/3"])
W("M5 L11 PS 5b", "equiv_into_parts", kind="solved", x="2/5", p=4, solution=[
    "number line from 0 to 1 in fifths; each of the first 2 fifths cut in half with dashed marks",
    "2/5 = (2 × 2)/(5 × 2) = 4/10"])
W("M5 L11 PS 5c", "equiv_show", kind="solved", x="4/10", y="2/5", note="4/10 from part b", solution=[
    "4/10 = (4 ÷ 2)/(10 ÷ 2) = 2/5"])


# ------------------------------------------------------------------ Lesson 12 (TE pp. 158-170)
W("M5 L12 AP", "frac_order", kind="solved", xs=["1/4", "4/5", "5/8"], solution=[
    "number line from 0 to 1 with 1/2 marked; 1/4 plotted before 1/2, 5/8 just after 1/2, 4/5 near 1",
    "1/4 < 5/8 < 4/5"])
W("M5 L12 CD P1 2/6", "frac_vs_benchmark", x="2/6", b="1/2", solution=[
    "6 sixths make 1; 3 sixths make 1/2: 3/6 = 1/2",
    "2/6 is less than 3/6, so 2/6 is less than 1/2",
    "number line in sixths, 2/6 labelled before 1/2",
    "2/6 < 1/2"])
W("M5 L12 CD P1 2/3", "frac_vs_benchmark", x="2/3", b="1/2", solution=[
    ["no number of thirds equals 1/2: 1/2 is between 1/3 and 2/3, so 2/3 is greater",
     "number line with 2/3 plotted after 1/2",
     "2/3 > 1/2"],
    ["2/3 = 4/6 and 1/2 = 3/6, which lies between 1/3 and 2/3",
     "2/3 > 1/2"],
])
W("M5 L12 CD P1 2/5", "frac_vs_benchmark", x="2/5", b="1/2", solution=[
    "5 is odd, so halfway between 0 fifths and 5 fifths is between 2 fifths and 3 fifths: 1/2 is between 2/5 and 3/5",
    "on the number line the fifths cut in half make tenths: 2/5 = (2 × 2)/(5 × 2) = 4/10, and 5/10 = 1/2",
    "2/5 < 1/2"])
W("M5 L12 CD P2 5/12", "benchmark_nearest", x="5/12", solution=[
    "5/12 is greater than 0 and less than 1",
    "6/12 = 1/2 and 5/12 < 6/12, so 5/12 is less than 1/2",
    "5/12 is 1/12 away from 6/12 and 5/12 away from 0: closer to 1/2"])
W("M5 L12 CD P2 7/8", "benchmark_nearest", x="7/8", solution=[
    "7/8 is greater than 0 and less than 1",
    "4/8 = 1/2, so 7/8 is greater than 1/2",
    "7/8 is 3/8 more than 1/2 and only 1/8 less than 1: closer to 1"])
W("M5 L12 CD P2 7/8 vs 5/12", "frac_compare", x="7/8", y="5/12", solution=[
    "number line: 5/12 plotted just before 1/2, 7/8 near 1",
    "7/8 > 5/12"])
W("M5 L12 CD P2 2/6 vs 5/12", "frac_compare", x="2/6", y="5/12", solution=[
    ["2/6 is less than 1/2: it is 1/6 away from 1/2, and 5/12 is 1/12 away from 1/2",
     "sixths are larger units than twelfths, so 2/6 is farther from 1/2 than 5/12 is",
     "number line: 2/6, then 5/12, then 1/2"],
    ["2/6 = 4/12, so 5/12 is greater",
     "2/6 < 5/12"],
])
W("M5 L12 CD P3 5/8 vs 4/5", "frac_compare", x="5/8", y="4/5", solution=[
    "1/2 = 4/8, so 5/8 is 1/8 more than 1/2 and 3/8 from 1",
    "4/5 is greater than 1/2 and only 1/5 from 1",
    "eighths are smaller than fifths: 5/8 is closer to 1/2 than 4/5 is",
    "5/8 < 4/5"])
W("M5 L12 CD P3 2/5 vs 6/10", "frac_compare", x="2/5", y="6/10", solution=[
    "1/2 is between 2/5 and 3/5, so 2/5 is a little less than 1/2",
    "5/10 = 1/2, so 6/10 is greater than 1/2",
    "2/5 < 6/10"])
W("M5 L12 CD P3 33/100 vs 2/3", "frac_compare", x="33/100", y="2/3", solution=[
    "50/100 = 1/2, so 33/100 is less than 1/2",
    "2/3 is greater than 1/2",
    "33/100 < 2/3"])
W("M5 L12 PS 1a", "nl_plot_benchmarks", kind="solved", w=0, xs=["1/3", "5/6", "7/12"], solution=[
    "the line from 0 to 1 cut into 12 equal parts",
    "1/3 at the 4th mark, 7/12 at the 7th mark, 5/6 at the 10th mark"])
W("M5 L12 PS 1b i", "frac_compare", kind="solved", x="7/12", y="1/2", note="the number line of 1(a)", solution=[
    "on the number line 7/12 is to the right of 1/2",
    "7/12 > 1/2"])
W("M5 L12 PS 1b ii", "frac_compare", kind="solved", x="7/12", y="5/6", note="the number line of 1(a)", solution=[
    "on the number line 7/12 is to the left of 5/6",
    "7/12 < 5/6"])
W("M5 L12 PS 2a", "nl_plot_benchmarks", kind="solved", w=0, xs=["11/12", "1/4", "3/8"], solution=[
    "1/2 decomposed into 2 parts to find 1/4",
    "a fourth decomposed into 2 parts to find 3/8",
    "the last fourth decomposed into 3 parts to find 11/12"])
W("M5 L12 PS 3a", "frac_compare", kind="solved", x="1/2", y="3/4", solution=['3/4 is greater than 1/2', '1/2 < 3/4'])
W("M5 L12 PS 3b", "frac_compare", kind="solved", x="1/2", y="7/8", solution=['7/8 is closer to 1', '1/2 < 7/8'])
W("M5 L12 PS 3c", "frac_compare", kind="solved", x="2/3", y="2/5", solution=['2/3 is greater than 1/2', '2/5 is less than 1/2', '2/3 > 2/5'])
W("M5 L12 PS 3d", "frac_compare", kind="solved", x="9/10", y="3/5", solution=['9/10 is close to 1', '3/5 is close to 1/2', '9/10 > 3/5'])
W("M5 L12 PS 3e", "frac_compare", kind="solved", x="2/3", y="7/8", solution=['2/3 is 1/3 away from 1', '7/8 is 1/8 away from 1', '2/3 < 7/8'])
W("M5 L12 PS 3f", "frac_compare", kind="solved", x="1/3", y="2/4", solution=['1/3 is less than 1/2', '2/4 is equal to 1/2', '1/3 < 2/4'])
W("M5 L12 PS 3g", "frac_compare", kind="solved", x="2/3", y="5/10", solution=['2/3 is more than 1/2', '5/10 is equal to 1/2', '2/3 > 5/10'])
W("M5 L12 PS 3h", "frac_compare", kind="solved", x="11/12", y="2/5", solution=['11/12 is closer to 1', '11/12 > 2/5'])
W("M5 L12 PS 3i", "frac_compare", kind="solved", x="49/100", y="51/100", solution=['49/100 is less than 1/2', '51/100 is more than 1/2', '49/100 < 51/100'])
W("M5 L12 PS 3j", "frac_compare", kind="solved", x="7/16", y="51/100", solution=['7/16 is less than 1/2', '51/100 is more than 1/2', '7/16 < 51/100'])


# ------------------------------------------------------------------ Lesson 13 (TE pp. 170-183)
W("M5 L13 AP", "frac_compare", kind="solved", x="6/10", y="2/5", solution=[
    ["number line from 0 to 1 in tenths with 1/2 marked; 2/5 plotted before 1/2 and 6/10 after it",
     "2/5 is less than 1/2 and 6/10 is greater than 1/2",
     "6/10 > 2/5"],
    ["6/10 = 3/5, so 3/5 > 2/5",
     "6/10 > 2/5"],
])
W("M5 L13 CD P1 7/8 vs 6/4", "frac_compare", x="7/8", y="6/4", solution=[
    "7/8 is less than 1; 1 = 4/4, so 6/4 is greater than 1",
    "number bond: 6/4 with parts 4/4 and 2/4",
    "number line from 0 to 2: 6/4 is 2/4 more than 4/4; 6/4 = 1 1/2, halfway between 1 and 2",
    "7/8 plotted just before 1, 6/4 halfway between 1 and 2",
    "7/8 < 6/4"])
W("M5 L13 CD P1 5/3 vs 9/5", "frac_compare", x="5/3", y="9/5", solution=[
    "3/3 and 5/5 equal 1, so both are greater than 1",
    "number bonds: 5/3 with parts 3/3 and 2/3; 9/5 with parts 5/5 and 4/5",
    "5/3 = 1 2/3; 9/5 = 1 4/5",
    "2/3 is 1/3 less than 1 and 4/5 is 1/5 less than 1; thirds are larger than fifths, so 1 2/3 is farther from 2 than 1 4/5",
    "number line from 0 to 2: 5/3, then 9/5, just before 2",
    "5/3 < 9/5; 1 2/3 < 1 4/5"])
W("M5 L13 CD P2 11/8", "frac_vs_benchmark", x="11/8", b="1 1/2", solution=[
    ["number bond: 11/8 = 8/8 + 3/8; 8/8 = 1, so 11/8 is greater than 1",
     "1 1/2 = 8/8 + 4/8; 3/8 is less than 4/8, so 11/8 is less than 1 1/2"],
    ["number bond: 11/8 = 8/8 + 3/8; 8/8 = 1, so 11/8 is greater than 1",
     "1 1/2 = 12/8 and 11/8 < 12/8"],
])
W("M5 L13 CD P2 11/8 vs 5/4", "frac_compare", x="11/8", y="5/4", solution=[
    "both are between 1 and 2; number line with 1, 1 1/2 and 2",
    "5/4 = 1 1/4, halfway between 1 and 1 1/2",
    "there are 2 fourths in a half, so 5/4 is one fourth from 1 1/2; 11/8 is one eighth from 1 1/2",
    "eighths are smaller than fourths, so 11/8 is closer to 1 1/2",
    "11/8 > 5/4; 1 3/8 > 1 1/4"])
W("M5 L13 CD P2 11/8 vs 10/6", "frac_compare", x="11/8", y="10/6", solution=[
    ["both are greater than 1 and less than 2",
     "12/8 = 1 1/2, so 11/8 is one unit less than 1 1/2",
     "9/6 = 1 1/2, so 10/6 is one unit more than 1 1/2",
     "11/8 < 10/6"],
    ["number bonds 11/8 = 8/8 + 3/8 and 10/6 = 6/6 + 4/6",
     "compare the parts with 1/2: 3/8 is less than 1/2 and 4/6 is more than 1/2, so 1 4/6 > 1 3/8",
     "11/8 < 10/6"],
])
W("M5 L13 CD P3 14/10 vs 7/5", "frac_compare", x="14/10", y="7/5", solution=[
    "number bonds: 14/10 = 10/10 + 4/10; 7/5 = 5/5 + 2/5; both have 1 whole, so compare the parts",
    "4/10 and 2/5 are both less than 1/2; 4/10 is 1 unit from 1/2, but no fifths equal 1/2",
    "4/10 is 4 units from 0 and 2/5 is 2 units from 0; fifths are twice tenths",
    "7/5 = (7 × 2)/(5 × 2) = 14/10",
    "14/10 = 7/5"])
W("M5 L13 CD P3 6/4 vs 11/10", "frac_compare", x="6/4", y="11/10", solution=[
    "11/10 is 1/10 past 1",
    "6/4 = 1 1/2",
    "6/4 > 11/10"])
W("M5 L13 CD P3 10/8 vs 8/4", "frac_compare", x="10/8", y="8/4", solution=[
    "1 2/8 is halfway between 1 and 1 1/2",
    "8/4 = 2",
    "10/8 < 8/4"])
W("M5 L13 PS 1", "nl_plot_benchmarks", kind="solved", w=1, xs=["4/3", "11/6", "17/12"], solution=[
    "4/3 = 1 1/3, 11/6 = 1 5/6, 17/12 = 1 5/12",
    "number line from 1 to 2 with 1 1/2: 1 1/3 and 1 5/12 just before 1 1/2, 1 5/6 near 2"])
W("M5 L13 PS 2a", "frac_compare", kind="solved", x="1 5/6", y="1 5/12", note="the number line of Problem 1", solution=[
    "on the number line 1 5/6 is to the right of 1 5/12",
    "1 5/6 > 1 5/12"])
W("M5 L13 PS 2b", "frac_compare", kind="solved", x="1 1/3", y="1 5/12", note="the number line of Problem 1", solution=[
    "on the number line 1 1/3 is to the left of 1 5/12",
    "1 1/3 < 1 5/12"])
W("M5 L13 PS 3", "nl_plot_benchmarks", kind="solved", w=1, xs=["11/8", "7/4", "15/12"], solution=[
    "11/8 = 1 3/8, 7/4 = 1 3/4, 15/12 = 1 3/12",
    "number line from 1 to 2 with 1 1/2: 1 3/12, then 1 3/8 before 1 1/2; 1 3/4 between 1 1/2 and 2"])
W("M5 L13 PS 4", "frac_compare", kind="solved", x="11/8", y="15/12", note="the number line of Problem 3", solution=[
    "on the number line 11/8 is to the right of 15/12",
    "11/8 > 15/12"])
W("M5 L13 PS 5a", "frac_compare", kind="solved", x="3/8", y="7/12", solution=['3/8 is 1/8 less than 1/2', '7/12 is 1/12 more than 1/2', '3/8 < 7/12'])
W("M5 L13 PS 5b", "frac_compare", kind="solved", x="5/12", y="7/8", solution=['5/12 is less than 1/2', '7/8 is almost 1', '5/12 < 7/8'])
W("M5 L13 PS 5c", "frac_compare", kind="solved", x="8/6", y="11/12", solution=['8/6 is greater than 1', '11/12 is less than 1', '8/6 > 11/12'])
W("M5 L13 PS 5d", "frac_compare", kind="solved", x="5/12", y="1/3", solution=['5/12 is closer to 1/2', '5/12 > 1/3'])
W("M5 L13 PS 5e", "frac_compare", kind="solved", x="7/5", y="11/10", solution=['11/10 is closer to 1', '7/5 > 11/10'])
W("M5 L13 PS 5f", "frac_compare", kind="solved", x="5/4", y="7/8", solution=['5/4 is greater than 1', '7/8 is less than 1', '5/4 > 7/8'])
W("M5 L13 PS 5g", "frac_compare", kind="solved", x="13/12", y="9/10", solution=['13/12 is greater than 1', '9/10 is less than 1', '13/12 > 9/10'])
W("M5 L13 PS 5h", "frac_compare", kind="solved", x="6/8", y="5/4", solution=['5/4 is greater than 1', '6/8 is less than 1', '6/8 < 5/4'])
W("M5 L13 PS 5i", "frac_compare", kind="solved", x="8/12", y="8/4", solution=['8/12 is less than 1', '8/4 is equal to 2', '8/12 < 8/4'])
W("M5 L13 PS 5j", "frac_compare", kind="solved", x="7/5", y="16/10", solution=['7/5 is less than 1 1/2', '16/10 is greater than 1 1/2', '7/5 < 16/10'])


# ------------------------------------------------------------------ Lesson 14 (TE pp. 183-196)
W("M5 L14 AP", "frac_order", kind="solved", xs=["4/5", "3/4", "9/10"], solution=[
    "9/10 is 1/10 from 1; 4/5 is 1/5 from 1; 3/4 is 1/4 from 1",
    "1/10 < 1/5 < 1/4, so 9/10 is closest to 1, then 4/5, then 3/4",
    "9/10 > 4/5 > 3/4",
    "number line from 0 to 1: 3/4, 4/5, 9/10 near 1"])
W("M5 L14 CD P1 1/4 vs 1/5", "frac_compare", x="1/4", y="1/5", solution=[
    "two equal tape diagrams, one cut into fourths, one into fifths",
    "there are more fifths than fourths in the whole, so each fourth is bigger than a fifth",
    "1/4 > 1/5"])
W("M5 L14 CD P1 2/4 vs 2/6", "frac_compare", x="2/4", y="2/6", solution=[
    "the numerators are the same; fourths are greater than sixths",
    "2/4 > 2/6"])
W("M5 L14 CD P1 5/7 vs 5/12", "frac_compare", x="5/7", y="5/12", solution=[
    "tape diagrams of 5/7 and 5/12",
    "sevenths are greater units than twelfths: 1/7 > 1/12, so 5 sevenths are greater than 5 twelfths",
    "5/7 > 5/12"])
W("M5 L14 CD P2 4/16 vs 4/10", "frac_compare", x="4/16", y="4/10", solution=[
    "the numerators are the same; sixteenths are smaller units than tenths",
    "4/16 < 4/10"])
W("M5 L14 CD P2 2/8 vs 4/10", "frac_compare", x="2/8", y="4/10", solution=[
    "tape diagrams of 2/8 and 4/10; the eighths cut in half: 2/8 = 4/16",
    "the numerators are now the same: 4/16 < 4/10",
    "2/8 < 4/10"])
W("M5 L14 CD P2 9/10 vs 3/4", "frac_compare", x="9/10", y="3/4", solution=[
    ["make a common numerator of 9: 3/4 = (3 × 3)/(4 × 3) = 9/12",
     "tenths are larger than twelfths: 9/10 > 9/12",
     "9/10 > 3/4"],
    ["9/10 + 1/10 = 1 and 3/4 + 1/4 = 1; 1/10 is less than 1/4, so 9/10 is greater",
     "9/10 > 3/4"],
])
W("M5 L14 CD P3", "frac_compare", x="7/10", y="3/5", solution=[
    "3 cannot be multiplied by a whole number to make 7, so a common numerator does not work easily",
    "cut each fifth in half to make tenths: 3/5 = (3 × 2)/(5 × 2) = 6/10",
    "tape diagrams: 6/10 < 7/10",
    "number line from 0 to 1 in tenths: 3/5 at 6/10, before 7/10",
    "3/5 < 7/10"])
W("M5 L14 CD P4 4/5 vs 4/7", "frac_compare", x="4/5", y="4/7", solution=[
    ["the numerators are the same; fifths are greater than sevenths",
     "4/5 > 4/7"],
    ["4/5 is a lot more than 1/2, 4/7 a little more than 1/2",
     "4/5 > 4/7"],
])
W("M5 L14 CD P4 8/10 vs 4/6", "frac_compare", x="8/10", y="4/6", solution=[
    ["8 is a multiple of 4: 4/6 = (4 × 2)/(6 × 2) = 8/12",
     "twelfths are smaller than tenths: 8/12 < 8/10",
     "8/10 > 4/6"],
    ["8/10 + 2/10 = 1 and 4/6 + 2/6 = 1; 2/10 is less than 2/6, so 8/10 is greater",
     "8/10 > 4/6"],
])
W("M5 L14 CD P4 5/12 vs 2/3", "frac_compare", x="5/12", y="2/3", solution=[
    ["decompose thirds into twelfths: 2/3 = (2 × 4)/(3 × 4) = 8/12",
     "8/12 is more than 5/12",
     "5/12 < 2/3"],
    ["5/12 is less than a half and 2/3 is more than a half",
     "5/12 < 2/3"],
])
W("M5 L14 CD P4 1 2/5 vs 1 6/8", "frac_compare", x="1 2/5", y="1 6/8", solution=[
    ["the whole numbers are the same, so compare 2/5 and 6/8",
     "6 is a multiple of 2: 2/5 = 6/15, which is smaller than 6/8",
     "1 2/5 < 1 6/8"],
    ["the whole numbers are the same, so compare 2/5 and 6/8",
     "2/5 is less than a half and 6/8 is greater than a half",
     "1 2/5 < 1 6/8"],
])
W("M5 L14 PS 2a", "frac_compare", kind="solved", x="3/5", y="3/4", solution=[
    "1 fifth < 1 fourth",
    "so 3/5 < 3/4: fourths are larger units than fifths"])
W("M5 L14 PS 2c", "frac_compare", kind="solved", x="7/11", y="7/13", solution=[
    "1/11 > 1/13, so 7/11 > 7/13",
    "the number of units selected is the same, but elevenths are larger than thirteenths"])
W("M5 L14 PS 2d", "frac_compare", kind="solved", x="6/7", y="12/15", solution=[
    "6/7 = (6 × 2)/(7 × 2) = 12/14",
    "12/14 > 12/15: fourteenths are larger units than fifteenths",
    "6/7 > 12/15"])
W("M5 L14 PS 3a", "frac_compare", kind="solved", x="2/3", y="5/6", solution=[
    "tape diagram of 2/3 with each third cut in half: 2/3 = 4/6",
    "tape diagram of 5/6 of the same length",
    "2/3 < 5/6"])
W("M5 L14 PS 3b", "frac_compare", kind="solved", x="3/4", y="7/8", solution=[
    "tape diagram of 3/4 with each fourth cut in half: 3/4 = 6/8",
    "tape diagram of 7/8 of the same length",
    "3/4 < 7/8"])
W("M5 L14 PS 3c", "frac_compare", kind="solved", x="1 3/4", y="1 7/12", solution=[
    "each drawn as a whole tape for 1 and a tape for the fraction",
    "the fourths cut into 3: 3/4 = 9/12; tape of 7/12 beside it",
    "1 3/4 > 1 7/12"])
W("M5 L14 PS 4a", "frac_compare", kind="solved", x="2/3", y="5/6", solution=[
    "one number line from 0 to 1 cut into 6 equal parts; 2/3, 5/6 plotted from left to right",
    "2/3 < 5/6"])
W("M5 L14 PS 4b", "frac_compare", kind="solved", x="3/8", y="1/4", solution=[
    "one number line from 0 to 1 cut into 8 equal parts; 1/4, 3/8 plotted from left to right",
    "3/8 > 1/4"])
W("M5 L14 PS 4c", "frac_compare", kind="solved", x="2/6", y="5/12", solution=[
    "one number line from 0 to 1 cut into 12 equal parts; 2/6, 5/12 plotted from left to right",
    "2/6 < 5/12"])
W("M5 L14 PS 4d", "frac_compare", kind="solved", x="8/9", y="2/3", solution=[
    "one number line from 0 to 1 cut into 9 equal parts; 2/3, 8/9 plotted from left to right",
    "8/9 > 2/3"])
W("M5 L14 PS 5c", "frac_compare", kind="solved", x="7/10", y="3/5", solution=[
    "one number line from 0 to 1 cut into 10 equal parts; 3/5, 7/10 plotted from left to right",
    "7/10 > 3/5"])
W("M5 L14 PS 5d", "frac_compare", kind="solved", x="2/3", y="11/15", solution=[
    "one number line from 0 to 1 cut into 15 equal parts; 2/3, 11/15 plotted from left to right",
    "2/3 < 11/15"])
W("M5 L14 PS 5e", "frac_compare", kind="solved", x="3/4", y="11/12", solution=[
    "one number line from 0 to 1 cut into 12 equal parts; 3/4, 11/12 plotted from left to right",
    "3/4 < 11/12"])
W("M5 L14 PS 6", "frac_compare", kind="solved", x="2/3", y="7/12", solution=[
    "the claim 2/3 < 7/12 came from a drawing whose thirds and twelfths are not the same size",
    "with lines drawn to turn the thirds into twelfths: 2/3 = 8/12",
    "two tape diagrams of the same length: 8/12 shaded and 7/12 shaded",
    "2/3 > 7/12"])


# ------------------------------------------------------------------ Lesson 15 (TE pp. 199-215)
W("M5 L15 AP", "frac_greatest", kind="solved", xs=["2/3", "2/4", "7/12"], solution=[
    "all three have different denominators, so form equal fractions in twelfths",
    "2/4 = (2 × 3)/(4 × 3) = 6/12",
    "2/3 = (2 × 4)/(3 × 4) = 8/12",
    "7/12",
    "6/12 < 7/12 < 8/12, so 2/4 < 7/12 < 2/3",
    "tape diagrams of equal length cut into twelfths: 8, 6 and 7 twelfths shaded",
    "2/3 is the greatest"])
W("M5 L15 CD P1 3/4 vs 4/5", "frac_compare", x="3/4", y="4/5", solution=[
    "two area models of the same size: the left cut into fourths by vertical lines, 3/4 shaded; the right cut into fifths by horizontal lines, 4/5 shaded",
    "the denominators are not alike: each fourth is cut into 5 equal pieces by horizontal lines: 20 units, each 1/20, 15 shaded",
    "each fifth is cut into 4 equal pieces by vertical lines: 16/20 is the same as 4/5",
    "15/20 < 16/20, so 3/4 < 4/5"])
W("M5 L15 CD P2 5/3 vs 7/4", "frac_compare", x="5/3", y="7/4", solution=[
    "number bonds: 5/3 = 3/3 + 2/3 and 7/4 = 4/4 + 3/4",
    "the wholes are the same, so compare 2/3 and 3/4 with area models",
    "2/3 < 3/4, so 1 2/3 < 1 3/4",
    "5/3 < 7/4"])
W("M5 L15 CD P3 4/5 and 3/4", "common_denominator_pair", x="4/5", y="3/4", solution=[
    "the common unit is twentieths",
    "4/5 = (4 × 4)/(5 × 4) = 16/20",
    "3/4 = (3 × 5)/(4 × 5) = 15/20",
    "each is decomposed by multiplying by the other fraction's denominator"])
W("M5 L15 CD P3 3/5 vs 8/12", "frac_compare", x="3/5", y="8/12", solution=[
    "multiply the denominators: sixtieths",
    "3/5 = (3 × 12)/(5 × 12) = 36/60",
    "8/12 = (8 × 5)/(12 × 5) = 40/60",
    "36/60 < 40/60, so 3/5 < 8/12"])
W("M5 L15 CD P3 9/5 vs 10/8", "frac_compare", x="9/5", y="10/8", solution=[
    "9/5 = (9 × 8)/(5 × 8) = 72/40",
    "10/8 = (10 × 5)/(8 × 5) = 50/40",
    "72/40 > 50/40, so 9/5 > 10/8"])
W("M5 L15 PS 1a", "frac_compare", kind="solved", x="1/2", y="2/3", solution=[
    "area model of 1/2 in vertical parts and of 2/3 in horizontal parts, each cut again by the other's lines",
    "(1 × 3)/(2 × 3) = 3/6",
    "(2 × 2)/(3 × 2) = 4/6",
    "3/6 < 4/6, so 1/2 < 2/3"])
W("M5 L15 PS 1b", "frac_compare", kind="solved", x="4/5", y="3/4", solution=[
    "area model of 4/5 in vertical parts and of 3/4 in horizontal parts, each cut again by the other's lines",
    "(4 × 4)/(5 × 4) = 16/20",
    "(3 × 5)/(4 × 5) = 15/20",
    "16/20 > 15/20, so 4/5 > 3/4"])
W("M5 L15 PS 1c", "frac_compare", kind="solved", x="3/5", y="4/7", solution=[
    "area model of 3/5 in vertical parts and of 4/7 in horizontal parts, each cut again by the other's lines",
    "(3 × 7)/(5 × 7) = 21/35",
    "(4 × 5)/(7 × 5) = 20/35",
    "21/35 > 20/35, so 3/5 > 4/7"])
W("M5 L15 PS 1d", "frac_compare", kind="solved", x="3/7", y="2/6", solution=[
    "area model of 3/7 in vertical parts and of 2/6 in horizontal parts, each cut again by the other's lines",
    "(3 × 6)/(7 × 6) = 18/42",
    "(2 × 7)/(6 × 7) = 14/42",
    "18/42 > 14/42, so 3/7 > 2/6"])
W("M5 L15 PS 1e", "frac_compare", kind="solved", x="5/8", y="6/9", solution=[
    "area model of 5/8 in vertical parts and of 6/9 in horizontal parts, each cut again by the other's lines",
    "(5 × 9)/(8 × 9) = 45/72",
    "(6 × 8)/(9 × 8) = 48/72",
    "45/72 < 48/72, so 5/8 < 6/9"])
W("M5 L15 PS 1f", "frac_compare", kind="solved", x="2/3", y="3/4", solution=[
    "area model of 2/3 in vertical parts and of 3/4 in horizontal parts, each cut again by the other's lines",
    "(2 × 4)/(3 × 4) = 8/12",
    "(3 × 3)/(4 × 3) = 9/12",
    "8/12 < 9/12, so 2/3 < 3/4"])
W("M5 L15 PS 2a", "frac_compare", kind="solved", x="3/5", y="5/6", solution=[
    "(3 × 6)/(5 × 6) = 18/30",
    "(5 × 5)/(6 × 5) = 25/30",
    "3/5 < 5/6"])
W("M5 L15 PS 2b", "frac_compare", kind="solved", x="2/6", y="3/8", solution=[
    "(2 × 8)/(6 × 8) = 16/48",
    "(3 × 6)/(8 × 6) = 18/48",
    "2/6 < 3/8"])
W("M5 L15 PS 2c", "frac_compare", kind="solved", x="7/5", y="10/8", solution=[
    "(7 × 8)/(5 × 8) = 56/40",
    "(10 × 5)/(8 × 5) = 50/40",
    "7/5 > 10/8"])
W("M5 L15 PS 2d", "frac_compare", kind="solved", x="4/3", y="6/5", solution=[
    "(4 × 5)/(3 × 5) = 20/15",
    "(6 × 3)/(5 × 3) = 18/15",
    "4/3 > 6/5"])
W("M5 L15 PS 3b", "frac_compare", kind="solved", x="6/8", y="3/5", solution=[
    "(6 × 5)/(8 × 5) = 30/40",
    "(3 × 8)/(5 × 8) = 24/40",
    "6/8 > 3/5"])
W("M5 L15 PS 3c", "frac_compare", kind="solved", x="6/4", y="8/6", solution=[
    "(6 × 6)/(4 × 6) = 36/24",
    "(8 × 4)/(6 × 4) = 32/24",
    "6/4 > 8/6"])
W("M5 L15 PS 3a", "frac_compare", kind="solved", x="3/4", y="7/8", solution=[
    "(3 × 2)/(4 × 2) = 6/8",
    "3/4 < 7/8"])
W("M5 L15 PS 3d", "frac_compare", kind="solved", x="8/5", y="9/6", solution=[
    "number bonds: 8/5 = 5/5 + 3/5; 9/6 = 6/6 + 3/6",
    "3/5 > 3/6",
    "8/5 > 9/6"])
W("M5 L15 PS 4", "frac_compare", kind="solved", x="1/3", y="1/2", solution=[
    "area models: thirds cut in half show 2/6; halves cut into 3 show 3/6",
    "(1 × 2)/(3 × 2) = 2/6; (1 × 3)/(2 × 3) = 3/6",
    "1/3 < 1/2"])


# ------------------------------------------------------------------ Lesson 16 (TE pp. 215-227)
W("M5 L16 AP", "frac_compare", kind="solved", x="5/6", y="2/3", solution=[
    "2/3 = (2 × 2)/(3 × 2) = 4/6",
    "area models: 2/3 cut by a line across shows 4/6; 5/6 beside it",
    "5/6 > 4/6",
    "5/6 > 2/3"])
W("M5 L16 CD P1 5/6 - 4/6", "frac_difference", x="5/6", y="4/6", solution=[
    "5 ones − 4 ones = 1 one, so 5 sixths − 4 sixths = 1 sixth",
    "number line from 0 to 1 in sixths: a point at 5/6, counting back 4 sixths: 4 sixths, 3 sixths, 2 sixths, 1 sixth",
    "one arrow from 5/6 back to 1/6",
    "5/6 − 4/6 = 1/6"])
W("M5 L16 CD P1 7/6 - 2/6", "frac_difference", x="7/6", y="2/6", solution=[
    "7 sixths − 2 sixths = 5 sixths, as 7 ones − 2 ones = 5 ones",
    "7/6 is more than 1, so the number line runs from 0 to 2, in sixths",
    "start at 7/6 and go back 2 sixths: 5/6",
    "7/6 − 2/6 = 5/6"])
W("M5 L16 CD P2 10/6 - 2/6", "frac_difference", x="10/6", y="2/6", solution=[
    "10 sixths − 2 sixths = 8 sixths: 10/6 − 2/6 = 8/6",
    "number bond: 8/6 with parts 6/6 and 2/6",
    "6/6 = 1 whole",
    "8/6 = 1 2/6"])
W("M5 L16 CD P2 9/5 - 3/5", "frac_difference", x="9/5", y="3/5", solution=[
    "9/5 − 3/5 = 6/5",
    "number bond: 6/5 with parts 5/5 and 1/5",
    "6/5 = 1 1/5"])
W("M5 L16 CD P3 1/6 + 4/6", "frac_sum", xs=["1/6", "4/6"], solution=[
    "number line from 0 to 1 in sixths: start at 1/6 and count on 4 sixths: 2, 3, 4, 5 sixths",
    "one arrow from 1/6 to 5/6, marked +4/6",
    "1 sixth + 4 sixths = 5 sixths, as 1 one + 4 ones = 5 ones",
    "1/6 + 4/6 = 5/6"])
W("M5 L16 CD P4 5/4 + 2/4", "frac_sum", xs=["5/4", "2/4"], solution=[
    "5 fourths + 2 fourths = 7 fourths: 5/4 + 2/4 = 7/4",
    "number bond: 7/4 with parts 4/4 and 3/4",
    "4/4 = 1 whole",
    "7/4 = 1 3/4"])
W("M5 L16 PS 1a", "unit_form_difference", kind="solved", a=3, b=1, unit="fifths", solution=["3 fifths − 1 fifths = 2 fifths"])
W("M5 L16 PS 1b", "unit_form_difference", kind="solved", a=5, b=3, unit="fifths", solution=["5 fifths − 3 fifths = 2 fifths"])
W("M5 L16 PS 1c", "unit_form_difference", kind="solved", a=3, b=2, unit="halves", solution=["3 halves − 2 halves = 1 half"])
W("M5 L16 PS 1d", "unit_form_difference", kind="solved", a=6, b=3, unit="fourths", solution=["6 fourths − 3 fourths = 3 fourths"])
W("M5 L16 PS 2a", "frac_difference", kind="solved", x="5/6", y="3/6", solution=["5/6 − 3/6 = 2/6"])
W("M5 L16 PS 2b", "frac_difference", kind="solved", x="6/8", y="4/8", solution=["6/8 − 4/8 = 2/8"])
W("M5 L16 PS 2c", "frac_difference", kind="solved", x="3/10", y="3/10", solution=["3/10 − 3/10 = 0/10"])
W("M5 L16 PS 2d", "frac_difference", kind="solved", x="5/5", y="4/5", solution=["5/5 − 4/5 = 1/5"])
W("M5 L16 PS 2e", "frac_difference", kind="solved", x="5/4", y="4/4", solution=["5/4 − 4/4 = 1/4"])
W("M5 L16 PS 2f", "frac_difference", kind="solved", x="5/4", y="3/4", solution=["5/4 − 3/4 = 2/4"])
W("M5 L16 PS 3b", "frac_difference", kind="solved", x="12/6", y="5/6", solution=[
    "12/6 − 5/6 = 7/6",
    "number bond: 7/6 with parts 6/6 and 1/6",
    "7/6 = 1 1/6"])
W("M5 L16 PS 3c", "frac_difference", kind="solved", x="9/5", y="3/5", solution=[
    "9/5 − 3/5 = 6/5",
    "number bond: 6/5 with parts 5/5 and 1/5",
    "6/5 = 1 1/5"])
W("M5 L16 PS 3d", "frac_difference", kind="solved", x="14/8", y="3/8", solution=[
    "14/8 − 3/8 = 11/8",
    "number bond: 11/8 with parts 8/8 and 3/8",
    "11/8 = 1 3/8"])
W("M5 L16 PS 3e", "frac_difference", kind="solved", x="8/4", y="2/4", solution=[
    "8/4 − 2/4 = 6/4",
    "number bond: 6/4 with parts 4/4 and 2/4",
    "6/4 = 1 2/4"])
W("M5 L16 PS 3f", "frac_difference", kind="solved", x="15/10", y="3/10", solution=[
    "15/10 − 3/10 = 12/10",
    "number bond: 12/10 with parts 10/10 and 2/10",
    "12/10 = 1 2/10"])
W("M5 L16 PS 4a", "unit_form_sum", kind="solved", a=2, b=1, unit="fourths", solution=["2 fourths + 1 fourth = 3 fourths"])
W("M5 L16 PS 4b", "unit_form_sum", kind="solved", a=4, b=3, unit="fifths", solution=["4 fifths + 3 fifths = 7 fifths"])
W("M5 L16 PS 5a", "frac_sum", kind="solved", xs=["2/8", "5/8"], solution=["2/8 + 5/8 = 7/8"])
W("M5 L16 PS 5b", "frac_sum", kind="solved", xs=["4/12", "5/12"], solution=["4/12 + 5/12 = 9/12"])
W("M5 L16 PS 6b", "frac_sum", kind="solved", xs=["4/4", "3/4"], solution=[
    "4/4 + 3/4 = 7/4",
    "number bond: 7/4 with parts 4/4 and 3/4",
    "7/4 = 1 3/4"])
W("M5 L16 PS 6c", "frac_sum", kind="solved", xs=["6/9", "6/9"], solution=[
    "6/9 + 6/9 = 12/9",
    "number bond: 12/9 with parts 9/9 and 3/9",
    "12/9 = 1 3/9"])
W("M5 L16 PS 6d", "frac_sum", kind="solved", xs=["7/10", "6/10"], solution=[
    "7/10 + 6/10 = 13/10",
    "number bond: 13/10 with parts 10/10 and 3/10",
    "13/10 = 1 3/10"])
W("M5 L16 PS 6e", "frac_sum", kind="solved", xs=["5/6", "7/6"], solution=[
    "5/6 + 7/6 = 12/6",
    "number bond: 12/6 with parts 6/6 and 6/6",
    "12/6 = 2"])
W("M5 L16 PS 6f", "frac_sum", kind="solved", xs=["9/8", "5/8"], solution=[
    "9/8 + 5/8 = 14/8",
    "number bond: 14/8 with parts 8/8 and 6/8",
    "14/8 = 1 6/8"])
W("M5 L16 PS 7a", "frac_difference", kind="solved", x="7/4", y="5/4", solution=[
    "number line from 0 to 2 in fourths: an arrow from 7/4 back to 2/4, marked −5/4",
    "7/4 − 5/4 = 2/4"])
W("M5 L16 PS 7b", "frac_sum", kind="solved", xs=["5/4", "2/4"], solution=[
    "number line from 0 to 2 in fourths: an arrow from 5/4 on to 7/4",
    "5/4 + 2/4 = 7/4"])


# ------------------------------------------------------------------ Lesson 17 (TE pp. 227-239)
W("M5 L17 AP", "fact_family", kind="solved", xs=["2/6", "3/6", "5/6"], solution=[
    "number bond: 5/6 with parts 2/6 and 3/6",
    "2/6 + 3/6 = 5/6",
    "3/6 + 2/6 = 5/6",
    "5/6 − 3/6 = 2/6",
    "5/6 − 2/6 = 3/6"])
W("M5 L17 CD P1 1 - 3/8", "frac_difference", x="1", y="3/8", solution=[
    "the units are not the same: rename 1 as 8 eighths",
    "8 eighths − 3 eighths = 5 eighths",
    "number line from 0 to 1 in eighths: an arrow from 8/8 back 3/8 to 5/8",
    "8/8 − 3/8 = 5/8, so 1 − 3/8 = 5/8"])
W("M5 L17 CD P1 1 - 2/5", "frac_difference", x="1", y="2/5", solution=[
    "1 = 5 fifths; 5 fifths − 2 fifths = 3 fifths",
    "1 − 2/5 = 5/5 − 2/5 = 3/5",
    "number line from 0 to 1 in fifths: an arrow from 5/5 back 2/5 to 3/5"])
W("M5 L17 CD P1 1 - 2/3", "frac_difference", x="1", y="2/3", solution=[
    "number bond: 1 with parts 2/3 and x",
    "2/3 + x = 1; x + 2/3 = 1; 1 − x = 2/3; 1 − 2/3 = x",
    "number line from 0 to 1 in thirds: from 2/3, 1 more third makes 3/3",
    "x = 1/3"])
W("M5 L17 CD P2 1 1/5 - 2/5 total", "frac_difference", x="1 1/5", y="2/5", solution=[
    "number bond: 1 1/5 with parts 5/5 and 1/5",
    "tape diagram: 6 fifths, 2 crossed off",
    "5/5 + 1/5 = 6/5",
    "6/5 − 2/5 = 4/5"])
W("M5 L17 CD P2 1 1/5 - 2/5 from 1", "frac_difference", x="1 1/5", y="2/5", solution=[
    "number bond: 1 1/5 with parts 5/5 and 1/5",
    "tape diagram: 2 of the fifths in 1 crossed off",
    "5/5 − 2/5 = 3/5",
    "3/5 + 1/5 = 4/5"])
W("M5 L17 CD P2 1 1/5 - 2/5 count up", "frac_difference", x="1 1/5", y="2/5", solution=[
    "counting up: 2/5 + ? = 6/5, the unknown addend",
    "number line from 0 to 2 in fifths: a jump from 2/5 up to 6/5, marked +4/5",
    "2/5 + 4/5 = 6/5, so 1 1/5 − 2/5 = 4/5"])
W("M5 L17 CD P2 1 1/4 - 3/4 total", "frac_difference", x="1 1/4", y="3/4", solution=[
    "number bond: 1 1/4 with parts 4/4 and 1/4",
    "4/4 + 1/4 = 5/4",
    "5/4 − 3/4 = 2/4"])
W("M5 L17 CD P2 1 1/4 - 3/4 from 1", "frac_difference", x="1 1/4", y="3/4", solution=[
    "number bond: 1 1/4 with parts 4/4 and 1/4",
    "4/4 − 3/4 = 1/4",
    "1/4 + 1/4 = 2/4"])
W("M5 L17 PS 1a", "fact_family", kind="solved", xs=["8/5", "2/5", "10/5"], solution=[
    "8/5 + 2/5 = 10/5",
    "2/5 + 8/5 = 10/5",
    "10/5 − 2/5 = 8/5",
    "10/5 − 8/5 = 2/5"])
W("M5 L17 PS 1b", "fact_family", kind="solved", xs=["7/8", "8/8", "15/8"], solution=[
    "7/8 + 8/8 = 15/8",
    "8/8 + 7/8 = 15/8",
    "15/8 − 8/8 = 7/8",
    "15/8 − 7/8 = 8/8"])
W("M5 L17 PS 2b", "frac_difference", kind="solved", x="1", y="8/10", solution=[
    "10/10 − 8/10 = 2/10",
    "number line from 0 to 1 in 10ths: a jump from 8/10 up to 10/10, marked +2/10"])
W("M5 L17 PS 2c", "frac_difference", kind="solved", x="1", y="3/5", solution=[
    "5/5 − 3/5 = 2/5",
    "number line from 0 to 1 in 5ths: a jump from 3/5 up to 5/5, marked +2/5"])
W("M5 L17 PS 2d", "frac_difference", kind="solved", x="1", y="5/8", solution=[
    "8/8 − 5/8 = 3/8",
    "number line from 0 to 1 in 8ths: a jump from 5/8 up to 8/8, marked +3/8"])
W("M5 L17 PS 2e", "frac_difference", kind="solved", x="1 2/10", y="7/10", solution=[
    "number bond: 1 2/10 with parts 10/10 and 2/10",
    "1 2/10 − 7/10 = 12/10 − 7/10 = 5/10",
    "number line from 0 to 2 in tenths: a jump from 7/10 up to 12/10, marked +5/10"])
W("M5 L17 PS 2f", "frac_difference", kind="solved", x="1 1/5", y="3/5", solution=[
    "number bond: 1 1/5 with parts 5/5 and 1/5",
    "1 1/5 − 3/5 = 6/5 − 3/5 = 3/5",
    "number line from 0 to 2 in fifths: a jump from 3/5 up to 6/5, marked +3/5"])
W("M5 L17 PS 3b total", "frac_difference", kind="solved", x="1 3/6", y="4/6", solution=[
    "number bond: 1 3/6 with parts 6/6 and 3/6",
    "6/6 + 3/6 = 9/6",
    "9/6 − 4/6 = 5/6"])
W("M5 L17 PS 3b from 1", "frac_difference", kind="solved", x="1 3/6", y="4/6", solution=[
    "number bond: 1 3/6 with parts 6/6 and 3/6",
    "6/6 − 4/6 = 2/6",
    "2/6 + 3/6 = 5/6"])
W("M5 L17 PS 3c total", "frac_difference", kind="solved", x="1 6/8", y="7/8", solution=[
    "number bond: 1 6/8 with parts 8/8 and 6/8",
    "8/8 + 6/8 = 14/8",
    "14/8 − 7/8 = 7/8"])
W("M5 L17 PS 3c from 1", "frac_difference", kind="solved", x="1 6/8", y="7/8", solution=[
    "number bond: 1 6/8 with parts 8/8 and 6/8",
    "8/8 − 7/8 = 1/8",
    "1/8 + 6/8 = 7/8"])
W("M5 L17 PS 3d total", "frac_difference", kind="solved", x="1 1/10", y="7/10", solution=[
    "number bond: 1 1/10 with parts 10/10 and 1/10",
    "10/10 + 1/10 = 11/10",
    "11/10 − 7/10 = 4/10"])
W("M5 L17 PS 3d from 1", "frac_difference", kind="solved", x="1 1/10", y="7/10", solution=[
    "number bond: 1 1/10 with parts 10/10 and 1/10",
    "10/10 − 7/10 = 3/10",
    "3/10 + 1/10 = 4/10"])
W("M5 L17 PS 3e total", "frac_difference", kind="solved", x="1 3/12", y="6/12", solution=[
    "number bond: 1 3/12 with parts 12/12 and 3/12",
    "12/12 + 3/12 = 15/12",
    "15/12 − 6/12 = 9/12"])
W("M5 L17 PS 3e from 1", "frac_difference", kind="solved", x="1 3/12", y="6/12", solution=[
    "number bond: 1 3/12 with parts 12/12 and 3/12",
    "12/12 − 6/12 = 6/12",
    "6/12 + 3/12 = 9/12"])


# ------------------------------------------------------------------ Lesson 18 (TE pp. 239-252); no Application Problem
# The Concept Development is an exploration whose printed sample solutions (three ways for each of Problems A-F)
# are the edition's teaching text: kind "worked".
W("M5 L18 CD A 1", "frac_sum", xs=['1/8', '3/8', '4/8'], solution=['1/8 + 3/8 joined first: 4/8 + 4/8 = 8/8'])
W("M5 L18 CD A 2", "frac_sum", xs=['1/8', '3/8', '4/8'], solution=['3/8 + 4/8 joined first: 1/8 + 7/8 = 8/8'])
W("M5 L18 CD A 3", "frac_sum", xs=['1/8', '3/8', '4/8'], solution=['1/8 + 3/8 + 4/8 = 8/8 = 1'])
W("M5 L18 CD B 1", "frac_sum", xs=['1/6', '4/6', '2/6'], solution=['4/6 + 2/6 joined first: 6/6 + 1/6 = 7/6'])
W("M5 L18 CD B 2", "frac_sum", xs=['1/6', '4/6', '2/6'], solution=['4/6 + 2/6 joined first: 6/6 = 1', '1 + 1/6 = 1 1/6'])
W("M5 L18 CD B 3", "frac_sum", xs=['1/6', '4/6', '2/6'], solution=['reordered: 1/6 + 2/6 + 4/6; 4/6 decomposed into 3/6 and 1/6', '1/6 + 2/6 = 3/6', '3/6 + 3/6 + 1/6 = 6/6 + 1/6 = 1 1/6'])
W("M5 L18 CD C 1", "take_away_many", x="11/10", ys=['4/10', '1/10'], solution=['4/10 + 1/10 joined first: 11/10 − 5/10 = 6/10'])
W("M5 L18 CD C 2", "take_away_many", x="11/10", ys=['4/10', '1/10'], solution=['11/10 − 4/10 = 7/10', '7/10 − 1/10 = 6/10', '6/10 = 3/5'])
W("M5 L18 CD C 3", "take_away_many", x="11/10", ys=['4/10', '1/10'], solution=['11/10 − 1/10 = 10/10', '10/10 − 4/10 = 6/10'])
W("M5 L18 CD D 1", "take_away_many", x="1", ys=['3/12', '5/12'], solution=['3/12 + 5/12 joined first: 12/12 − 8/12 = 4/12'])
W("M5 L18 CD D 2", "take_away_many", x="1", ys=['3/12', '5/12'], solution=['12/12 − 3/12 = 9/12', '9/12 − 5/12 = 4/12'])
W("M5 L18 CD D 3", "take_away_many", x="1", ys=['3/12', '5/12'], solution=['counting up: 3/12 + 5/12 = 8/12', '8/12 + 4/12 = 12/12', '4/12 = 1/3'])
W("M5 L18 CD E 1", "frac_sum", xs=['5/8', '4/8', '1/8'], solution=['5/8 + 4/8 + 1/8 = 10/8', 'number bond: 10/8 with parts 8/8 and 2/8', '= 1 2/8'])
W("M5 L18 CD E 2", "frac_sum", xs=['5/8', '4/8', '1/8'], solution=['4/8 decomposed into 3/8 and 1/8', '5/8 + 3/8 = 8/8', '8/8 + 2/8 = 1 + 2/8 = 1 2/8'])
W("M5 L18 CD E 3", "frac_sum", xs=['5/8', '4/8', '1/8'], solution=['reordered: 1/8 + 5/8 + 4/8; 4/8 decomposed into 2/8 and 2/8', '8/8 + 2/8 = 1 2/8 = 1 1/4'])
W("M5 L18 CD F 1", "take_away_many", x="1 1/5", ys=['2/5', '3/5'], solution=['2/5 + 3/5 joined first: 1 − 5/5 = 0', '0 + 1/5 = 1/5'])
W("M5 L18 CD F 2", "take_away_many", x="1 1/5", ys=['2/5', '3/5'], solution=['6/5 − 2/5 = 4/5', '4/5 − 3/5 = 1/5'])
W("M5 L18 CD F 3", "take_away_many", x="1 1/5", ys=['2/5', '3/5'], solution=['2/5 decomposed into 1/5 and 1/5: 1 1/5 − 1/5 = 1', '1 − 4/5 = 1/5'])
W("M5 L18 PS 1a", "frac_sum", kind="solved", xs=['2/5', '3/5', '1/5'], solution=['= 5/5 + 1/5 = 1 + 1/5', '= 1 1/5'])
W("M5 L18 PS 1b", "frac_sum", kind="solved", xs=['3/6', '1/6', '3/6'], solution=['3/6 + 3/6 joined: 6/6', '= 6/6 + 1/6 = 1 + 1/6', '= 1 1/6'])
W("M5 L18 PS 1c", "frac_sum", kind="solved", xs=['5/7', '7/7', '2/7'], solution=['5/7 + 2/7 joined: 7/7', '= 7/7 + 7/7 = 1 + 1', '= 2'])
W("M5 L18 PS 1d", "take_away_many", kind="solved", x="7/8", ys=['3/8', '1/8'], solution=['7/8 − 3/8 = 4/8', '4/8 − 1/8 = 3/8'])
W("M5 L18 PS 1e", "frac_sum", kind="solved", xs=['7/9', '1/9', '4/9'], solution=['7/9 + 1/9 + 4/9 = 12/9', 'number bond: 12/9 with parts 9/9 and 3/9', '= 1 3/9'])
W("M5 L18 PS 1f", "frac_sum", kind="solved", xs=['4/10', '11/10', '5/10'], solution=['4/10 + 11/10 + 5/10 = 20/10', 'number bond: 20/10 with parts 10/10 and 10/10', '= 2'])
W("M5 L18 PS 1g", "take_away_many", kind="solved", x="1", ys=['3/12', '4/12'], solution=['12/12 − 3/12 = 9/12', '9/12 − 4/12 = 5/12'])
W("M5 L18 PS 1h", "take_away_many", kind="solved", x="1 2/3", ys=['1/3', '1/3'], solution=['1 2/3 decomposed into 3/3 and 2/3, so 1 2/3 = 5/3; the two 1/3 joined: 2/3', '5/3 − 2/3 = 3/3 = 1'])
W("M5 L18 PS 1i", "frac_sum", kind="solved", xs=['10/12', '5/12', '2/12', '7/12'], solution=['10/12 + 2/12 joined: 12/12; 5/12 + 7/12 joined: 12/12', '12/12 + 12/12 = 1 + 1 = 2'])
W("M5 L18 PS 2 first way", "frac_sum", kind="solved", xs=['5/8', '2/8', '5/8'], solution=['5/8 + 2/8 + 5/8 = 7/8 + 5/8', '5/8 decomposed into 1/8 and 4/8', '= 8/8 + 4/8 = 1 4/8'])
W("M5 L18 PS 2 second way", "frac_sum", kind="solved", xs=['5/8', '2/8', '5/8'], solution=['5/8 + 2/8 + 5/8 = 12/8', 'number bond: 12/8 with parts 8/8 and 4/8', '= 1 + 4/8 = 1 4/8'])
W("M5 L18 PS 3 1c", "frac_sum", kind="solved", xs=['5/7', '7/7', '2/7'], solution=['5/7 + 7/7 + 2/7 = 14/7', 'number bond: 14/7 with parts 7/7 and 7/7', '= 2'])
W("M5 L18 PS 3 1f", "frac_sum", kind="solved", xs=['4/10', '11/10', '5/10'], solution=['11/10 decomposed into 6/10 and 5/10', '4/10 + 6/10 = 10/10; 5/10 + 5/10 = 10/10', '10/10 + 10/10 = 1 + 1 = 2'])
W("M5 L18 PS 3 1g", "take_away_many", kind="solved", x="1", ys=['3/12', '4/12'], solution=['3/12 + 4/12 joined: 7/12', '12/12 − 7/12 = 5/12'])


# ------------------------------------------------------------------ Lesson 19 (TE pp. 252-264)
# The Application Problem (listing where fractions are met) has no checkable answer: not collected.
W("M5 L19 CD P1 1", "frac_sum", xs=["9/10", "7/10"], solution=[
    "tape diagram: parts 9/10 and 7/10, the whole marked ?",
    "9/10 + 7/10 = 16/10",
    "number bond: 16/10 with parts 10/10 and 6/10",
    "16/10 = 1 6/10"])
W("M5 L19 CD P1 2", "frac_sum", xs=["9/10", "7/10"], solution=[
    "tape diagram: parts 9/10 and 7/10, the whole marked ?",
    "7/10 decomposed into 1/10 and 6/10",
    "9/10 + 1/10 = 10/10",
    "10/10 + 6/10 = 1 6/10",
    "6/10 = 3/5: 1 3/5"])
W("M5 L19 CD P2 1", "take_away_many", x="1", ys=["1/8", "1/8", "1/8"], solution=[
    "tape diagram: 1 cut into 8 equal parts, 3 bracketed as taken and the rest as left",
    "1 − 3/8 = 8/8 − 3/8 = 5/8"])
W("M5 L19 CD P2 2", "take_away_many", x="1", ys=["1/8", "1/8", "1/8"], solution=[
    "tape diagram: 1 cut into 8 equal parts, 3 bracketed as taken and the rest as left",
    "1/8 + 1/8 + 1/8 + x = 8/8",
    "the three 1/8 grouped: 3/8 + x = 8/8",
    "3/8 + 5/8 = 8/8, so x = 5/8"])
W("M5 L19 CD P3 1", "missing_part", whole="1", part="4/7", solution=[
    "tape diagram: 1 with parts 4/7 and ?",
    "1 − 4/7 = 7/7 − 4/7 = 3/7"])
W("M5 L19 CD P3 2", "missing_part", whole="1", part="4/7", solution=[
    "tape diagram: 1 with parts 4/7 and ?",
    "4/7 + x = 1",
    "number bond: 7/7 with parts 4/7 and 3/7",
    "4/7 + 3/7 = 7/7, so x = 3/7"])
W("M5 L19 CD P4 1", "missing_part", whole="1 4/8", part="7/8", solution=[
    "tape diagram: 1 4/8 with parts 7/8 and ?",
    "1 4/8 − 7/8 = 12/8 − 7/8 = 5/8"])
W("M5 L19 CD P4 2", "missing_part", whole="1 4/8", part="7/8", solution=[
    "tape diagram: 1 4/8 with parts 7/8 and ?",
    "number bond: 1 4/8 with parts 8/8 and 4/8",
    "8/8 − 7/8 = 1/8",
    "1/8 + 4/8 = 5/8"])
W("M5 L19 PS 1", "frac_sum", kind="solved", xs=["9/10", "7/10"], solution=[
    "tape diagram: parts 9/10 and 7/10, the whole marked ?",
    "9/10 + 7/10 = 16/10",
    "number bond: 16/10 with parts 10/10 and 6/10",
    "16/10 = 1 6/10"])
W("M5 L19 PS 2", "take_away_many", kind="solved", x="1", ys=["1/8", "1/8", "1/8"], solution=[
    "tape diagram of 8 equal parts, 3 bracketed as taken and the rest as left",
    "1 − 3/8 = 8/8 − 3/8 = 5/8"])
W("M5 L19 PS 3", "missing_part", kind="solved", whole="1", part="4/7", solution=[
    "tape diagram: parts 4/7 and ?",
    "1 − 4/7 = 7/7 − 4/7 = 3/7"])
W("M5 L19 PS 4", "missing_part", kind="solved", whole="1 4/8", part="7/8", solution=[
    "tape diagram: 1 4/8 with parts 7/8 and ?",
    "number bond: 1 4/8 with parts 8/8 and 4/8",
    "8/8 − 7/8 = 1/8",
    "1/8 + 4/8 = 5/8"])
W("M5 L19 PS 5", "missing_part", kind="solved", whole="2", part="1 1/4", solution=[
    "tape diagram: 2 with parts 1 1/4 and ?",
    "number line from 0 to 2 in fourths: a jump from 1 1/4 up to 2, marked +3/4",
    "number bond: 2 with parts 1 and 4/4",
    "2 − 1 1/4 = 1 4/4 − 1 1/4 = 3/4"])
W("M5 L19 PS 6", "frac_sum", kind="solved", xs=["4/8", "3/8", "6/8"], solution=[
    "tape diagram: parts 4/8, 3/8 and 6/8, the whole marked ?",
    "4/8 + 3/8 + 6/8 = 13/8",
    "number bond: 13/8 with parts 8/8 and 5/8",
    "13/8 = 1 5/8"])


# ------------------------------------------------------------------ Lesson 20 (TE pp. 264-276)
W("M5 L20 AP", "take_away_many", kind="solved", x="1", ys=["3/16", "5/16", "3/16"], solution=[
    "tape diagram: 1 with parts 3/16, 5/16, 3/16 and ?",
    "3/16 + 5/16 + 3/16 = 11/16",
    "1 − 11/16 = 16/16 − 11/16 = 5/16"])
W("M5 L20 CD P1 1/3 + 1/6", "frac_sum", xs=["1/3", "1/6"], solution=[
    "the units are different, so they cannot be added as they are",
    "tape diagrams of 1/3 and 1/6; each third decomposed into two equal parts: 1/3 = 2/6",
    "2/6 + 1/6 = 3/6",
    "3/6 is also 1/2"])
W("M5 L20 CD P1 1/2 + 1/8", "frac_sum", xs=["1/2", "1/8"], solution=[
    "tape diagrams of 1/2 and 1/8; halves are bigger than eighths, so the halves are decomposed into eighths",
    "1/2 = 4/8",
    "4/8 + 1/8 = 5/8; 1/2 + 1/8 = 5/8"])
W("M5 L20 CD P2", "frac_sum", xs=["2/3", "3/12"], solution=[
    "tape diagrams of 2/3 and 3/12; 3 is a factor of 12 and thirds are the larger unit, so thirds are decomposed",
    "dotted lines cut each third into 4 equal parts: 8/12 shaded",
    "8/12 + 3/12 = 11/12"])
W("M5 L20 CD P3 1/6 + 3/12", "frac_sum", xs=["1/6", "3/12"], solution=[
    "estimate: 1/6 < 1/2 because 1/6 < 3/6, and 3/12 < 1/2 because 3/12 < 6/12, so the sum is less than 1",
    "number line from 0 to 1 in sixths, each sixth cut into twelfths with dashed lines",
    "a hop from 0 to 1/6, then a hop of 3/12 to 5/12",
    "1/6 + 3/12 = 5/12; 2/12 + 3/12 = 5/12"])
W("M5 L20 CD P3 3/4 + 5/8", "frac_sum", xs=["3/4", "5/8"], solution=[
    "estimate: the sum is greater than 1; each fraction is less than 1, so it is less than 2",
    "number line from 0 to 2 in fourths, the larger unit, each fourth cut into 2 eighths with dashed lines",
    "from 0 to 3/4, which equals 6/8, then an arrow of 5/8 more to 11/8",
    "6/8 + 5/8 = 11/8"])
W("M5 L20 CD P4", "frac_sum", xs=["2/5", "3/10"], solution=[
    "fifths can be decomposed into tenths: 2/5 = (2 × 2)/(5 × 2) = 4/10",
    "4/10 + 3/10 = 7/10; 2/5 + 3/10 = 7/10"])
W("M5 L20 PS 1a", "frac_sum", kind="solved", xs=["1/4", "1/8"], solution=[
    "tape diagrams of 1/4 and 1/8; the tape of 1/4 decomposed with dotted lines: 1/4 = 2/8",
    "2/8 + 1/8 = 3/8"])
W("M5 L20 PS 1b", "frac_sum", kind="solved", xs=["1/4", "1/12"], solution=[
    "tape diagrams of 1/4 and 1/12; the tape of 1/4 decomposed with dotted lines: 1/4 = 3/12",
    "3/12 + 1/12 = 4/12"])
W("M5 L20 PS 1c", "frac_sum", kind="solved", xs=["2/6", "1/3"], solution=[
    "tape diagrams of 2/6 and 1/3; the tape of 1/3 decomposed with dotted lines: 1/3 = 2/6",
    "2/6 + 2/6 = 4/6"])
W("M5 L20 PS 1d", "frac_sum", kind="solved", xs=["1/2", "3/8"], solution=[
    "tape diagrams of 1/2 and 3/8; the tape of 1/2 decomposed with dotted lines: 1/2 = 4/8",
    "4/8 + 3/8 = 7/8"])
W("M5 L20 PS 1e", "frac_sum", kind="solved", xs=["3/10", "3/5"], solution=[
    "tape diagrams of 3/10 and 3/5; the tape of 3/5 decomposed with dotted lines: 3/5 = 6/10",
    "3/10 + 6/10 = 9/10"])
W("M5 L20 PS 1f", "frac_sum", kind="solved", xs=["2/3", "2/9"], solution=[
    "tape diagrams of 2/3 and 2/9; the tape of 2/3 decomposed with dotted lines: 2/3 = 6/9",
    "6/9 + 2/9 = 8/9"])
W("M5 L20 PS 2b", "frac_sum", kind="solved", xs=["1/2", "4/10"], solution=[
    "number line from 0 to 1 with the smaller unit marked by dashed lines",
    "a hop from 0 to 1/2, then a hop of 4/10 to 9/10",
    "5/10 + 4/10 = 9/10"])
W("M5 L20 PS 2c", "frac_sum", kind="solved", xs=["6/10", "1/2"], solution=[
    "number line from 0 to 2 with the smaller unit marked by dashed lines",
    "a hop from 0 to 6/10, then a hop of 1/2 to 11/10",
    "6/10 + 5/10 = 11/10"])
W("M5 L20 PS 2d", "frac_sum", kind="solved", xs=["2/3", "3/6"], solution=[
    "number line from 0 to 2 with the smaller unit marked by dashed lines",
    "a hop from 0 to 2/3, then a hop of 3/6 to 7/6",
    "4/6 + 3/6 = 7/6"])
W("M5 L20 PS 2e", "frac_sum", kind="solved", xs=["3/4", "6/8"], solution=[
    "number line from 0 to 2 with the smaller unit marked by dashed lines",
    "a hop from 0 to 3/4, then a hop of 6/8 to 12/8",
    "6/8 + 6/8 = 12/8"])
W("M5 L20 PS 2f", "frac_sum", kind="solved", xs=["4/10", "6/5"], solution=[
    "number line from 0 to 2 with the smaller unit marked by dashed lines",
    "a hop from 0 to 4/10, then a hop of 6/5 to 16/10",
    "4/10 + 12/10 = 16/10"])
W("M5 L20 PS 3", "frac_sum", kind="solved", xs=["2/3", "4/6"], solution=[
    "2/3 = (2 × 2)/(3 × 2) = 4/6",
    "4/6 + 4/6 = 8/6"])


# ------------------------------------------------------------------ Lesson 21 (TE pp. 276-287)
W("M5 L21 AP", "frac_sum", kind="solved", xs=["2/5", "7/10"], solution=[
    "tape diagram: parts 2/5 and 7/10, the whole marked ?",
    "2/5 = (2 × 2)/(5 × 2) = 4/10",
    "2/5 + 7/10 = 4/10 + 7/10 = 11/10"])
W("M5 L21 CD P1", "frac_sum", xs=["3/8", "3/4"], solution=[
    "tape diagrams of 3/4 and 3/8; the fourths, the larger unit, decomposed into eighths: 3/4 = 6/8",
    "3/8 + 3/4 = 3/8 + 6/8 = 9/8",
    "8/8 = 1, so 9/8 is greater than 1",
    "number bond: 9/8 with parts 8/8 and 1/8; 1 + 1/8 = 1 1/8",
    "3/8 + 6/8 = 9/8 = 1 1/8"])
W("M5 L21 CD P2", "frac_sum", xs=["1/2", "7/8"], solution=[
    "estimate: a half plus a fraction greater than a half is greater than 1",
    "number line from 0 to 2; halves, the larger unit, marked and 1/2 labelled; then the eighths marked",
    "an arrow from 1/2 adding 7/8, to 11/8",
    "4/8 + 7/8 = 11/8; 1/2 + 7/8 = 11/8",
    "number bond: 11/8 with parts 8/8 and 3/8",
    "11/8 = 8/8 + 3/8 = 1 3/8"])
W("M5 L21 CD P3", "frac_sum", xs=["3/4", "6/8"], solution=[
    "3/4 = (3 × 2)/(4 × 2) = 6/8",
    "6/8 + 6/8 = 12/8",
    "number bond: 12/8 with parts 8/8 and 4/8",
    "12/8 = 8/8 + 4/8 = 1 4/8"])
W("M5 L21 PS 1a", "frac_sum", kind="solved", xs=["3/4", "1/2"], solution=[
    "tape diagrams of 3/4 and 1/2; the tape of 1/2 decomposed: 1/2 = 2/4",
    "3/4 + 2/4 = 5/4",
    "number bond: 5/4 with parts 4/4 and 1/4",
    "1 + 1/4 = 1 1/4"])
W("M5 L21 PS 1b", "frac_sum", kind="solved", xs=["2/3", "3/6"], solution=[
    "tape diagrams of 2/3 and 3/6; the tape of 2/3 decomposed: 2/3 = 4/6",
    "4/6 + 3/6 = 7/6",
    "number bond: 7/6 with parts 6/6 and 1/6",
    "1 + 1/6 = 1 1/6"])
W("M5 L21 PS 1c", "frac_sum", kind="solved", xs=["5/6", "1/3"], solution=[
    "tape diagrams of 5/6 and 1/3; the tape of 1/3 decomposed: 1/3 = 2/6",
    "5/6 + 2/6 = 7/6",
    "number bond: 7/6 with parts 6/6 and 1/6",
    "1 + 1/6 = 1 1/6"])
W("M5 L21 PS 1d", "frac_sum", kind="solved", xs=["4/5", "7/10"], solution=[
    "tape diagrams of 4/5 and 7/10; the tape of 4/5 decomposed: 4/5 = 8/10",
    "8/10 + 7/10 = 15/10",
    "number bond: 15/10 with parts 10/10 and 5/10",
    "1 + 5/10 = 1 5/10"])
W("M5 L21 PS 2a", "frac_sum", kind="solved", xs=["1/2", "3/4"], solution=[
    "number line from 0 to 2 in 4ths: an arrow from 2/4 adding 3/4, to 5/4",
    "2/4 + 3/4 = 5/4",
    "number bond: 5/4 with parts 4/4 and 1/4",
    "1 + 1/4 = 1 1/4"])
W("M5 L21 PS 2b", "frac_sum", kind="solved", xs=["1/2", "6/8"], solution=[
    "number line from 0 to 2 in 8ths: an arrow from 4/8 adding 6/8, to 10/8",
    "4/8 + 6/8 = 10/8",
    "number bond: 10/8 with parts 8/8 and 2/8",
    "1 + 2/8 = 1 2/8"])
W("M5 L21 PS 2c", "frac_sum", kind="solved", xs=["7/10", "3/5"], solution=[
    "number line from 0 to 2 in 10ths: an arrow from 7/10 adding 6/10, to 13/10",
    "7/10 + 6/10 = 13/10",
    "number bond: 13/10 with parts 10/10 and 3/10",
    "1 + 3/10 = 1 3/10"])
W("M5 L21 PS 2d", "frac_sum", kind="solved", xs=["2/3", "5/6"], solution=[
    "number line from 0 to 2 in 6ths: an arrow from 4/6 adding 5/6, to 9/6",
    "4/6 + 5/6 = 9/6",
    "number bond: 9/6 with parts 6/6 and 3/6",
    "1 + 3/6 = 1 3/6"])
W("M5 L21 PS 3a", "frac_sum", kind="solved", xs=["3/4", "2/8"], solution=["6/8 + 2/8 = 8/8 = 1"])
W("M5 L21 PS 3b", "frac_sum", kind="solved", xs=["4/6", "1/2"], solution=[
    "4/6 + 3/6 = 7/6 = 1 1/6",
    "number bond: 7/6 with parts 6/6 and 1/6"])
W("M5 L21 PS 3c", "frac_sum", kind="solved", xs=["4/6", "2/3"], solution=[
    "4/6 + 4/6 = 8/6 = 1 2/6",
    "number bond: 8/6 with parts 6/6 and 2/6"])
W("M5 L21 PS 3d", "frac_sum", kind="solved", xs=["8/10", "3/5"], solution=[
    "8/10 + 6/10 = 14/10 = 1 4/10",
    "number bond: 14/10 with parts 10/10 and 4/10"])
W("M5 L21 PS 3e", "frac_sum", kind="solved", xs=["5/8", "3/4"], solution=[
    "5/8 + 6/8 = 11/8 = 1 3/8",
    "number bond: 11/8 with parts 8/8 and 3/8"])
W("M5 L21 PS 3f", "frac_sum", kind="solved", xs=["5/8", "2/4"], solution=[
    "5/8 + 4/8 = 9/8 = 1 1/8",
    "number bond: 9/8 with parts 8/8 and 1/8"])
W("M5 L21 PS 3g", "frac_sum", kind="solved", xs=["1/2", "5/8"], solution=[
    "4/8 + 5/8 = 9/8 = 1 1/8",
    "number bond: 9/8 with parts 8/8 and 1/8"])
W("M5 L21 PS 3h", "frac_sum", kind="solved", xs=["3/10", "4/5"], solution=[
    "3/10 + 8/10 = 11/10 = 1 1/10",
    "number bond: 11/10 with parts 10/10 and 1/10"])


# ------------------------------------------------------------------ Mid-Module Assessment (TE pp. 288-301)
# The tasks are on TE pp. 288-292 and the sample responses on pp. 297-301; the rubric (pp. 293-296)
# gives bare answers only.
form("equiv_model_next", "area models of equal rectangles showing equal fractions, each cut into 2 more equal parts than the last with 1 more part shaded",
     "the fraction each shows, and the next model in the sequence with its fraction")
form("equiv_odd_one_out", "a list of fractions, all but one equal", "the one not equal to the others, and how you know")
form("frac_of_unequal_wholes", "fractions x < y", "how x of one whole can be more than y of another whole")

W("M5 MMA 1a i", "unit_frac_sum", kind="solved", x="1", d=4, solution=[
    "area model: 4 squares of 1/4, all 4 shaded",
    "1 = 1/4 + 1/4 + 1/4 + 1/4"])
W("M5 MMA 1a ii", "unit_frac_sum", kind="solved", x="2/4", d=4, solution=[
    "area model: 4 squares of 1/4, 2 shaded",
    "2/4 = 1/4 + 1/4"])
W("M5 MMA 1a iii", "unit_frac_sum", kind="solved", x="5/4", d=4, solution=[
    "area model: two wholes of 4 squares of 1/4, 5 squares shaded",
    "5/4 = 1/4 + 1/4 + 1/4 + 1/4 + 1/4"])
W("M5 MMA 1b i", "frac_as_sum", kind="solved", x="1", k=2, solution=["1 = 2/4 + 2/4"])
W("M5 MMA 1b iii", "frac_as_sum", kind="solved", x="5/4", k=2, solution=["5/4 = 2/4 + 3/4"])
W("M5 MMA 1c i", "as_whole_times_unit", kind="solved", x="4/4", note="1 written as 4/4, from part a", solution=["1 = 4 × 1/4"])
W("M5 MMA 1c ii", "as_whole_times_unit", kind="solved", x="2/4", solution=["2/4 = 2 × 1/4"])
W("M5 MMA 1c iii", "as_whole_times_unit", kind="solved", x="5/4", solution=["5/4 = 5 × 1/4"])

W("M5 MMA 2a", "equiv_model_next", kind="solved", xs=["1/2", "2/4", "3/6"], solution=[
    "the models show 1/2, 2/4 and 3/6",
    "next model: the rectangle cut into 8 equal parts, 4 shaded",
    "4/8"])
W("M5 MMA 2b", "equiv_show", kind="solved", x="1/2", y="2/4", solution=[
    "1/2 = 2/4",
    "(1 × 2)/(2 × 2) = 2/4"])

W("M5 MMA 3a", "equiv_odd_one_out", kind="solved", xs=["3/5", "60/100", "6/10", "6/5"], solution=[
    "(3 × 20)/(5 × 20) = 60/100",
    "(6 × 10)/(10 × 10) = 60/100",
    "3/5 does not equal 6/5: 6/5 is the odd one out"])
W("M5 MMA 3b", "equiv_odd_one_out", kind="solved", xs=["6/4", "3/2", "12/8", "8/4"], solution=[
    "(3 × 4)/(2 × 4) = 12/8",
    "(6 × 2)/(4 × 2) = 12/8",
    "6/4 does not equal 8/4: 8/4 is the odd one out"])
W("M5 MMA 3c", "equiv_odd_one_out", kind="solved", xs=["6/4", "16/12", "9/6", "3/2"], solution=[
    "(3 × 3)/(2 × 3) = 9/6",
    "(3 × 2)/(2 × 2) = 6/4",
    "(3 × 6)/(2 × 6) = 18/12",
    "18/12 does not equal 16/12: 16/12 is the odd one out"])

W("M5 MMA 4a", "frac_compare", kind="solved", x="6/5", y="4/5", solution=[
    "with the same whole, 6 fifths is more than 4 fifths",
    "6/5 > 4/5"])
W("M5 MMA 4b", "frac_compare", kind="solved", x="5/8", y="5/10", solution=[
    "with the same size whole, tenths are smaller than eighths",
    "5 tenths is less than 5 eighths",
    "5/8 > 5/10"])
W("M5 MMA 4c", "frac_compare", kind="solved", x="5/5", y="12/12", solution=[
    "both fractions are equal to 1 whole",
    "5/5 = 12/12"])
W("M5 MMA 4d", "frac_compare", kind="solved", x="5/12", y="6/10", solution=[
    "5/12 is less than 1/2",
    "6/10 is greater than 1/2",
    "5/12 < 6/10"])
W("M5 MMA 4e", "frac_compare", kind="solved", x="5/6", y="3/4", solution=[
    "5/6 is only 1/6 from 1",
    "3/4 is 1/4 from 1",
    "5/6 > 3/4, since 5/6 is closer to 1"])
W("M5 MMA 4f", "frac_compare", kind="solved", x="8/3", y="16/6", solution=[
    "(8 × 2)/(3 × 2) = 16/6",
    "8/3 = 16/6"])
W("M5 MMA 4g", "frac_compare", kind="solved", x="7/4", y="9/5", solution=[
    "number bond: 7/4 with parts 4/4 and 3/4",
    "number bond: 9/5 with parts 5/5 and 4/5",
    "3/4 is 1/4 from 1",
    "4/5 is 1/5 from 1",
    "3/4 < 4/5, since 3/4 is further from 1",
    "7/4 < 9/5"])
W("M5 MMA 4h", "frac_compare", kind="solved", x="12/8", y="11/6", solution=[
    "number bond: 12/8 with parts 8/8 and 4/8",
    "12/8 = 1 4/8 = 1 1/2",
    "number bond: 11/6 with parts 6/6 and 5/6",
    "11/6 = 1 5/6",
    "5/6 is closer to 1 than 1/2",
    "12/8 < 11/6"])

W("M5 MMA 5a", "frac_sum", kind="solved", xs=["5/12", "6/12"], solution=[
    "tape of 12 twelfths with 5 shaded: 5/12",
    "tape of 12 twelfths with 6 shaded: 6/12",
    "5/12 + 6/12 = 11/12"])
W("M5 MMA 5b", "frac_difference", kind="solved", x="53/100", y="27/100", solution=[
    "number line from 25/100 to 53/100 in hundredths: an arrow from 53/100 back 27/100, to 26/100",
    "53/100 − 27/100 = 26/100"])
W("M5 MMA 5c", "missing_part", kind="solved", whole="1", part="8/12", solution=[
    "tape of 12 twelfths, bracketed as 1: 8 shaded, bracketed as 8/12, and the other 4 bracketed as ?",
    "8/12 + 4/12 = 1"])
W("M5 MMA 5d", "frac_sum", kind="solved", xs=["3/10", "6/10", "2/10"], solution=[
    "number line from 0 to 12/10 in tenths: an arrow from 0 to 3/10, then 6/10 on to 9/10, then 2/10 on to 11/10",
    "3/10 + 6/10 + 2/10 = 11/10"])
W("M5 MMA 5e", "frac_difference", kind="solved", x="1", y="5/8", solution=[
    "8/8 − 5/8 = ?",
    "tape of 8 eighths, bracketed as 1: 5 shaded, bracketed as 5/8, and the other 3 bracketed as ?",
    "1 − 5/8 = 3/8"])
W("M5 MMA 5f", "frac_difference", kind="solved", x="7/8", y="3/8", solution=[
    "tape of 8 eighths: 7 bracketed as 7/8, of them 3 shaded, bracketed as 3/8, and the other 4 bracketed as ?",
    "7/8 − 3/8 = 4/8"])

W("M5 MMA 6a", "take_away_many", kind="solved", x="1", ys=["1/6", "4/6"], solution=[
    "tape of 6 sixths, bracketed as 1: parts bracketed 1/6, 4/6 and 1/6",
    "1/6 + 4/6 + 1/6 = 6/6 = 1",
    "1/6 is left"])
W("M5 MMA 6b", "frac_of_unequal_wholes", kind="solved", x="1/2", y="3/4", solution=[
    "if the first whole is bigger than the second, 1/2 of the first could be more than 3/4 of the second"])
W("M5 MMA 6c", "frac_sum", kind="solved", xs=["3/8", "6/8", "7/8"], solution=[
    "3/8 + 6/8 + 7/8 = 16/8 = 2"])
W("M5 MMA 6d", "as_whole_times_unit", kind="solved", x="8/8",
  note="what is left of 3 whole containers after the 16/8 = 2 of part c", solution=["8/8 = 8 × 1/8"])
W("M5 MMA 6e", "equiv_any", kind="solved", x="6/8", solution=[
    "6/8 = 3/4",
    "tape of 8 eighths with 6 shaded: 6/8",
    "a tape of the same length in 4 fourths with 3 shaded: 3/4",
    "(3 × 2)/(4 × 2) = 6/8"])
