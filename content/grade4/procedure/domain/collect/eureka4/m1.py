"""Eureka Math grade 4, Module 1: Place Value, Rounding, and Algorithms for Addition and Subtraction (Teacher
Edition, 2015). See __init__.py for how each problem is written."""
from forms import form
from eureka4 import make

W = make(1)

form("unit_times_ten", "a count c of a place-value unit u (ones, tens, hundreds, ...)",
     "10 × c u, written as a count of u and as a count of the next larger unit")
form("unit_bundle", "a count c of a place-value unit u, c a multiple of 10",
     "the same amount as a count of the next larger unit")
form("unit_div_ten", "a count c of a place-value unit u (tens, hundreds, thousands, ...)",
     "c u ÷ 10, as a count of the next smaller unit")
form("units_times_ten", "a number given as counts of place-value units (such as 3 hundreds 2 tens)", "10 × the number")
form("place_commas", "a whole number written without commas", "it written with commas between its groups of three places")
form("unit_add_bundle", "counts a and b of the same place-value unit u", "a u + b u, in the largest unit possible")
form("forms_compare", "two whole numbers, each given in standard form, expanded form, words, as counts of place-value units, "
     "or as the sum or difference of two such ({\"sum\": [x, y]}, {\"difference\": [x, y]})",
     "which is greater, or that they are equal")
form("names_correct", "a whole number n and names for it (in words, or as a count of a unit)", "which of the names are correct")
form("pattern_fill", "a pattern made by adding or subtracting one amount each step, some terms given and the others missing (null)",
     "the missing terms")
form("rounded_sum", "whole numbers and a unit u", "the sum of the numbers, each first rounded to the nearest u")
form("round_preimage_extreme", "a multiple t of a unit u, and which (greatest or least)",
     "the greatest (or least) whole number that rounds to t at the nearest u")
form("rounded_difference", "whole numbers a ≥ b and a unit u", "a − b with each first rounded to the nearest u")
form("missing_digit_round", "a whole number with one unknown digit, a unit u and a target t",
     "every digit that makes the number round to t at the nearest u")
form("rounding_unit", "a whole number n and a rounded value t of it", "the unit n was rounded to, to give t")
form("rounding_test", "a whole number n and a value t claimed to be n rounded", "whether t is a rounding of n")
form("rounded_difference_largest", "whole numbers a ≥ b", "a − b with each first rounded to its own largest place")
form("rounded_enough", "a whole number n and a unit u", "whether n rounded to the nearest u is at least n, and if not, how many short")
form("total_with_mores", "a base amount a, amounts a + d for each d in a list ds, and a list of other amounts",
     "the total of the base amount, each a + d, and the others")
form("total_with_mores_estimate", "a base amount a, amounts a + d for each d in a list ds, a list of other amounts, and a unit u",
     "the total estimated by rounding a, each d and each other amount to the nearest u before adding")
form("take_away_many_estimate", "an amount x, amounts ys taken away from it, and a unit u",
     "how much is left, estimated by rounding x and each of ys to the nearest u first")
form("part_plus_less_estimate", "an amount a, an amount d (a second amount is d less than a), and a unit u",
     "the two amounts together, estimated by rounding a and d to the nearest u first")
form("pair_total_compare", "the total t of two amounts and one of them, a", "how much more or fewer the other amount is than a")
form("relation_total", "named amounts, each given as a number or as another named amount plus or minus d ([name, ±d])",
     "the total of all the amounts")
form("cut_then_times_compare", "a length L, a piece c cut off it, and a whole number k: what is left is k times a second length",
     "how much longer L is than the second length")
form("digit_values_compare", "a whole number n and a digit d that appears in it more than once",
     "how the values of the d's compare (how many times one is another)")
form("units_div_ten", "a number given as counts of place-value units (such as 4 ten thousands 2 tens)", "the number ÷ 10")

# ------------------------------------------------------------------ Lesson 1 (TE pp. 22-36)
W("M1 L1 AP perimeter", "rect_perimeter", kind="solved", l=9, w=6, solution=[
    "9 + 9 = 18",
    "6 + 6 = 12",
    "18 + 12 = 30",
    "perimeter: 30 m"])
W("M1 L1 AP area", "rect_area_lw", kind="solved", l=9, w=6, solution=[
    "a 9 by 6 grid of unit squares, sides labelled 9 m and 6 m",
    "9 × 6 = 54",
    "area: 54 square m"])
W("M1 L1 CD P1", "unit_bundle", c=10, u="ones", solution=[
    "1 one drawn in the ones place; count ones up to 10 ones, drawing each",
    "10 ones are changed for 1 ten: the 10 ones are bundled and 1 ten drawn in the tens place",
    "1 ten is 10 times as many as 1 one: 1 ten = 10 × 1 one"])
W("M1 L1 CD P2", "unit_bundle", c=10, u="tens", solution=[
    "10 tens drawn in the tens place",
    "the 10 tens are bundled and 1 hundred drawn in the hundreds place",
    "1 hundred = 10 × 1 ten"])
W("M1 L1 CD P3", "unit_bundle", c=10, u="hundreds", solution=[
    "10 hundreds drawn in the hundreds place",
    "the 10 hundreds are bundled and 1 thousand drawn in the thousands place",
    "1 thousand = 10 × 1 hundred"])
W("M1 L1 CD P4 2 ones", "unit_times_ten", c=2, u="ones", solution=[
    "2 ones drawn as dots in the ones column",
    "10 times as many: ten groups of 2 dots in the ones column, 20 ones",
    "the 20 ones bundled as 2 groups of 10; 2 dots drawn in the tens column",
    "10 × 2 ones = 20 ones = 2 tens"])
W("M1 L1 CD P4 4 tens", "unit_times_ten", c=4, u="tens", solution=[
    "10 × 4 tens = 40 tens = 4 hundreds"])
W("M1 L1 CD P4 7 hundreds", "unit_times_ten", c=7, u="hundreds", solution=[
    "10 × 7 hundreds = 70 hundreds = 7 thousands"])
W("M1 L1 CD P5", "unit_times_ten", c=9, u="hundreds", solution=[
    "10 × 9 hundreds = 90 hundreds = 9 thousands",
    "90 hundreds is 9 thousands, since 10 hundreds make 1 thousand"])
W("M1 L1 PS 1a", "unit_times_ten", kind="solved", c=3, u="ones", solution=[
    "chart labelled thousands, hundreds, tens, ones",
    "10 groups of 3 dots in the ones column: 30 ones",
    "the 30 ones bundled in tens, arrows to 3 dots in the tens column",
    "10 × 3 ones = 30 ones = 3 tens"])
W("M1 L1 PS 1b", "unit_times_ten", kind="solved", c=2, u="tens", solution=[
    "chart labelled thousands, hundreds, tens, ones",
    "10 groups of 2 dots in the tens column: 20 tens",
    "the 20 tens bundled in tens, arrows to 2 dots in the hundreds column",
    "10 × 2 tens = 20 tens = 2 hundreds"])
W("M1 L1 PS 1c", "unit_times_ten", kind="solved", c=4, u="hundreds", solution=[
    "chart labelled thousands, hundreds, tens, ones",
    "10 groups of 4 dots in the hundreds column: 40 hundreds",
    "the 40 hundreds bundled in tens, arrows to 4 dots in the thousands column",
    "4 hundreds × 10 = 40 hundreds = 4 thousands"])
W("M1 L1 PS 2d", "unit_bundle", kind="solved", c=20, u="hundreds", solution=[
    "20 hundreds drawn in the hundreds column, circled as 2 groups of 10 hundreds",
    "each group of 10 hundreds bundled to make 1 thousand: arrows to 2 dots in the thousands column",
    "20 hundreds = 2 thousands"])

# ------------------------------------------------------------------ Lesson 2 (TE pp. 37-51)
W("M1 L2 AP a", "groups_total", kind="solved", k=4, x=6, solution=[
    "4 × 6 = 24"])
W("M1 L2 AP b", "times_as_many", kind="solved", a=24, k=10, note="a is the result of part a", solution=[
    "10 × 24 = 240"])
W("M1 L2 CD P1 1 hundred", "unit_times_ten", c=1, u="hundreds", solution=[
    "10 × 1 hundred = 10 hundreds = 1 thousand"])
W("M1 L2 CD P1 1 thousand", "unit_times_ten", c=1, u="thousands", solution=[
    "10 dots drawn in the thousands column; 10 × 1 thousand = 10 thousands",
    "the 10 thousands bundled, arrow to 1 dot in the next column to the left, labelled ten thousands",
    "10 × 1 thousand = 10 thousands = 1 ten thousand"])
W("M1 L2 CD P1 1 ten thousand", "unit_times_ten", c=1, u="ten thousands", solution=[
    "10 × 1 ten thousand = 10 ten thousands = 1 hundred thousand"])
W("M1 L2 CD P1 1 hundred thousand", "unit_times_ten", c=1, u="hundred thousands", solution=[
    "10 hundred thousands are bundled as 1 million; the next column is labelled millions",
    "10 × 1 hundred thousand = 10 hundred thousands = 1 million"])
W("M1 L2 CD P1 review 2 tens", "unit_times_ten", c=2, u="tens", solution=[
    "2 tens × 10 = 2 hundreds"])
W("M1 L2 CD P1 review 2 hundreds", "unit_times_ten", c=2, u="hundreds", solution=[
    "2 hundreds × 10 = 2 thousands"])
W("M1 L2 CD P1 review 2 thousands", "unit_div_ten", c=2, u="thousands", solution=[
    "2 thousands ÷ 10 = 2 hundreds"])
W("M1 L2 CD P1 review 2 hundreds div", "unit_div_ten", c=2, u="hundreds", solution=[
    "2 hundreds ÷ 10 = 2 tens"])
W("M1 L2 CD P2", "unit_times_ten", c=4, u="ten thousands", solution=[
    "chart labelled hundred thousands, ten thousands, thousands, hundreds, tens, ones",
    "10 groups of 4 dots in the ten thousands column: 40 ten thousands",
    "the 40 ten thousands bundled in tens, arrow to 4 dots in the hundred thousands column",
    "10 × 4 ten thousands = 40 ten thousands = 4 hundred thousands"])
W("M1 L2 CD P3", "unit_div_ten", c=2, u="thousands", solution=[
    "2 thousands drawn on the chart, each changed for 10 hundreds: 20 hundreds",
    "2 thousands = 20 hundreds",
    "the 20 hundreds drawn in the hundreds column, split into 10 equal groups of 2",
    "20 hundreds ÷ 10 = 2 hundreds",
    "2 thousands ÷ 10 = 20 hundreds ÷ 10 = 2 hundreds"])
W("M1 L2 CD P4 multiply", "units_times_ten", counts={100: 3, 10: 2}, solution=[
    "3 dots in the hundreds column and 2 in the tens column",
    "each made 10 times: 10 groups of 3 in the hundreds column, 10 groups of 2 in the tens column",
    "each 10 hundreds bundled to 1 thousand, each 10 tens to 1 hundred: 3 dots in the thousands column, 2 in the hundreds",
    "chart with digits: 3 in the hundreds moves ×10 to 3 in the thousands; 2 in the tens moves ×10 to 2 in the hundreds",
    "10 × (3 hundreds 2 tens) = 3 thousands 2 hundreds = 3,200"])
W("M1 L2 CD P4 divide", "units_div_ten", counts={10000: 4, 10: 2}, solution=[
    "4 dots in the ten thousands column and 2 in the tens column",
    "each ten thousand changed for 10 thousands: 40 dots in the thousands column, in 10 groups of 4",
    "each ten changed for 10 ones: 20 dots in the ones column, in 10 groups of 2",
    "one group of each: 4 thousands and 2 ones",
    "chart with digits: 4 in the ten thousands moves ÷10 to 4 in the thousands; 2 in the tens moves ÷10 to 2 in the ones",
    "(4 ten thousands 2 tens) ÷ 10 = 4 thousands 2 ones = 4,002"])
W("M1 L2 PS 1a", "unit_times_ten", kind="solved", c=2, u="thousands", solution=[
    "chart labelled millions, hundred thousands, ten thousands, thousands, hundreds, tens, ones",
    "10 groups of 2 dots in the thousands column",
    "the dots bundled in tens, arrow to 2 dots in the ten thousands column"])
W("M1 L2 PS 1b", "unit_times_ten", kind="solved", c=3, u="ten thousands", solution=[
    "10 groups of 3 dots in the ten thousands column",
    "the dots bundled in tens, arrow to 3 dots in the hundred thousands column",
    "10 × 3 ten thousands = 30 ten thousands = 3 hundred thousands"])
W("M1 L2 PS 1c", "unit_div_ten", kind="solved", c=4, u="thousands", solution=[
    "4 dots in the thousands column, arrow to the hundreds column",
    "40 dots in the hundreds column, in 10 groups of 4",
    "4 thousands ÷ 10 = 40 hundreds ÷ 10 = 4 hundreds"])
W("M1 L2 PS 5", "units_div_ten", kind="solved", counts={10000: 4, 10: 3}, solution=[
    "chart: 4 dots in the ten thousands column, 3 in the tens column; arrows move each group one column right",
    "4 dots in the thousands column and 3 in the ones column",
    "dividing by 10 moves each digit one column to the right",
    "4 ten thousands ÷ 10 = 4 thousands",
    "3 tens ÷ 10 = 3 ones"])
W("M1 L2 PS 6", "units_times_ten", kind="solved", counts={1000: 2, 100: 4, 10: 6}, solution=[
    "2,000 + 400 + 60 = 2,460",
    "2,460 × 10 = 24,600",
    "chart: digits 2, 4, 6, 0 each moved one column left to 2, 4, 6, 0, 0"])
W("M1 L2 PS 7", "units_div_ten", kind="solved", counts={1000: 45, 100: 9}, solution=[
    "45,000 + 900 = 45,900",
    "45,900 ÷ 10 = 4,590",
    "chart: digits 4, 5, 9, 0, 0 each moved one column right to 4, 5, 9, 0"])
W("M1 L2 PS 8a", "compare_difference", kind="solved", a=1000000, b=100000, solution=[
    "1 million = 10 hundred thousands",
    "chart: 1 dot in the millions column changed for 10 dots in the hundred thousands column, 1 of them crossed out",
    "10 hundred thousands − 1 hundred thousand = 9 hundred thousands",
    "900,000 more"])

# ------------------------------------------------------------------ Lesson 3 (TE pp. 52-66)
W("M1 L3 AP", "times_as_many", kind="solved", a=10600, k=10, solution=[
    "chart: 1 dot in the ten thousands column and 6 dots in the hundreds column",
    "×10 arrows: the 1 ten thousand to 1 dot in the hundred thousands column, the 6 hundreds to 6 dots in the thousands column",
    "(1 ten thousand 6 hundreds) × 10 = 1 hundred thousand 6 thousands = 106,000"])
W("M1 L3 CD P1 commas", "place_commas", n="608430325", solution=[
    "commas mark the places in groups of three: ones, tens, hundreds; thousands, ten thousands, hundred thousands; millions, ten millions, hundred millions",
    "608,430,325"])
W("M1 L3 CD P1 name", "number_words", n=608430325, solution=[
    "430,325 has 430 thousands: four hundred thirty thousand, three hundred twenty-five",
    "608,430,325 has 608 millions",
    "six hundred eight million, four hundred thirty thousand, three hundred twenty-five"])
W("M1 L3 CD P1 note", "number_words", n=36089, solution=[
    "the 3 is worth 30 thousand",
    "36 thousands in all",
    "the 8 is worth 80",
    "with the ones, 89",
    "thirty-six thousand, eighty-nine"])
W("M1 L3 CD P2 hundreds", "unit_add_bundle", a=5, b=5, u="hundreds", solution=[
    "2 rows of 5 dots in the hundreds column, circled together, arrow to 1 dot in the thousands column",
    "2 groups of 5 hundreds = 10 hundreds",
    "10 hundreds bundled make 1 thousand"])
W("M1 L3 CD P2 thousands", "unit_add_bundle", a=5, b=5, u="thousands", solution=[
    "5 thousands + 5 thousands = 10 thousands",
    "10 thousands bundled make 1 ten thousand"])
W("M1 L3 CD P2 ten thousands", "unit_add_bundle", a=4, b=6, u="ten thousands", solution=[
    "4 dots and 6 dots in the ten thousands column, circled together, arrow to 1 dot in the hundred thousands column",
    "4 ten thousands + 6 ten thousands = 10 ten thousands",
    "10 ten thousands bundled make 1 hundred thousand"])
W("M1 L3 CD P3 a", "units_times_ten", counts={100: 5, 10: 3}, solution=[
    "chart: 5 dots in the hundreds column and 3 dots in the tens column",
    "×10 arrows: the 5 hundreds to 5 dots in the thousands column, the 3 tens to 3 dots in the hundreds column",
    "10 × 5 hundreds 3 tens = 5 thousands 3 hundreds",
    "with digits: 10 × 5 hundreds = 5 thousands, 10 × 3 tens = 3 hundreds",
    "5,300"])
W("M1 L3 CD P3 b", "units_times_ten", counts={10000: 1, 1000: 5, 100: 3, 1: 9}, solution=[
    "10 × 15,309 = 153,090"])
W("M1 L3 PS 3a", "from_unit_counts", kind="solved", counts={1000: 4, 100: 11}, solution=[
    "chart: 4 dots in the thousands column, 11 dots in the hundreds column",
    "10 of the hundreds circled, arrow to a 5th dot in the thousands column; 1 hundred left",
    "5,100"])
W("M1 L3 PS 3b", "from_unit_counts", kind="solved", counts={10000: 24, 1000: 11}, solution=[
    "chart: 24 dots in the ten thousands column, 11 dots in the thousands column",
    "10 of the thousands circled, arrow to 1 more dot in the ten thousands column; 1 thousand left",
    "2 groups of 10 ten thousands circled, arrows to 2 dots in the hundred thousands column; 5 ten thousands left",
    "251,000"])
W("M1 L3 PS 4a", "unit_times_ten", kind="solved", c=3, u="thousands", solution=[
    "chart: 3 dots in the thousands column, ×10 arrow to 3 dots in the ten thousands column",
    "10 × 3 thousands = 30,000"])
W("M1 L3 PS 4b", "units_times_ten", kind="solved", counts={10000: 3, 1000: 2}, solution=[
    "chart: 3 dots in the ten thousands column and 2 dots in the thousands column",
    "×10 arrows: the 3 ten thousands to 3 dots in the hundred thousands column, the 2 thousands to 2 dots in the ten thousands column",
    "(3 ten thousands 2 thousands) × 10 = 320,000"])
W("M1 L3 PS 4c", "units_times_ten", kind="solved", counts={1000: 32, 100: 1, 1: 4}, solution=[
    "chart: 32 dots in the thousands column, 1 in the hundreds column, 4 in the ones column",
    "3 groups of 10 thousands circled, arrows to 3 dots in the ten thousands column; 2 thousands left",
    "×10 arrows: 3 ten thousands to 3 dots in the hundred thousands column, 2 thousands to 2 dots in the ten thousands column, 1 hundred to 1 dot in the thousands column, 4 ones to 4 dots in the tens column",
    "(32 thousands 1 hundred 4 ones) × 10 = 321,040"])
W("M1 L3 PS 5", "forms_compare", kind="solved", a={"units": {10000: 15}}, b={"units": {1000: 150}}, solution=[
    "chart: 15 written across the hundred thousands and ten thousands columns as 1 and 5, zeros in the thousands, hundreds, tens and ones",
    "150 written across the hundred thousands, ten thousands and thousands columns as 1, 5 and 0, zeros in the hundreds, tens and ones",
    "15 ten thousands = 150,000",
    "150 thousands = 150,000",
    "they are equal"])

# ------------------------------------------------------------------ Lesson 4 (TE pp. 67-77)
W("M1 L4 AP", "sum", kind="solved", a=41000, b=470000, solution=[
    "chart: 4 dots in the hundred thousands and 7 in the ten thousands (470 thousand); 4 dots in the ten thousands and 1 in the thousands (41 thousand)",
    "10 ten thousands circled, arrow to 1 more dot in the hundred thousands column",
    "below the line: 5 hundred thousands, 1 ten thousand, 1 thousand; digits 511,000",
    "41 thousand + 470 thousand = 511 thousand",
    "about 511,000"])
W("M1 L4 CD P1", "expanded", n=1708, solution=[
    "1,708 on the chart",
    "the 1 is worth 1 thousand: 1,000 under the thousands",
    "the 7 is worth 7 hundred: 700 under the hundreds",
    "the 0 is worth zero tens",
    "the 8 is worth 8 ones: 8 under the ones",
    "1,000 + 700 + 8 = 1,708"])
W("M1 L4 CD P2 expanded", "expanded", n=27085, solution=[
    "27,085 on the chart, each digit's value written below: 20,000, 7,000, 80, 5",
    "no hundreds term: the zero adds nothing",
    "20,000 + 7,000 + 80 + 5 = 27,085"])
W("M1 L4 CD P2 words", "number_words", n=27085, solution=[
    "20,000 + 7,000 + 80 + 5 read: twenty thousand plus seven thousand plus eighty plus five",
    "twenty-seven thousand, eighty-five",
    "the comma after 27 separates the thousands, in the digits and in the words"])
W("M1 L4 CD P3 standard", "words_number", words="two hundred seventy thousand, eight hundred fifty", solution=[
    "each word written as its digits; the comma separates the thousands from the hundreds, tens and ones",
    "chart: 2 7 0 , 8 5 0",
    "270,850"])
W("M1 L4 CD P3 expanded", "expanded", n=270850, solution=[
    "chart: 2 7 0 , 8 5 0, the values written below: 200,000, 70,000, 800, 50",
    "200,000 + 70,000 + 800 + 50 = 270,850"])
W("M1 L4 CD P4", "from_expanded", terms=[700000, 8000, 500, 70, 3], solution=[
    "the digits written on the chart: 7 0 8 , 5 7 3",
    "the 7 is worth 700,000, so it is in the hundred thousands place (78,573 would put it in the ten thousands)",
    "708,573"])
W("M1 L4 PS 4", "names_correct", kind="solved", n=4400, names=["four thousand, four hundred", "44 hundred"], solution=[
    "4,400 is four thousand, four hundred",
    "the 4 thousands regrouped are 40 hundreds",
    "40 hundreds + 4 hundreds = 44 hundreds: forty-four hundred",
    "both are correct"])

# ------------------------------------------------------------------ Lesson 5 (TE pp. 79-93)
W("M1 L5 CD P1", "whole_compare", a=3010, b=2040, solution=[
    "chart, one number above the other: 3 thousands and 1 ten; 2 thousands and 4 tens",
    "the largest unit is thousands: 3 thousands > 2 thousands",
    "the tens need not be compared, since the thousands differ",
    "3,010 > 2,040; 2,040 < 3,010"])
W("M1 L5 CD P2", "whole_compare", a=43021, b=45302, solution=[
    "chart: 4 ten thousands, 3 thousands, 2 tens, 1 one; 4 ten thousands, 5 thousands, 3 hundreds, 2 ones",
    "both have 4 ten thousands, the largest unit, so compare the next unit, the thousands: 3 thousands < 5 thousands",
    "43,021 < 45,302; 45,302 > 43,021"])
W("M1 L5 CD P3 greatest", "greatest_least", xs=[32434, 32644, 32534], which="greatest", solution=[
    "chart: 3 2, 4 3 4 / 3 2, 6 4 4 / 3 2, 5 3 4",
    "all have 3 ten thousands and 2 thousands; the hundreds differ: 4, 6, 5",
    "32,644"])
W("M1 L5 CD P3 least", "greatest_least", xs=[32434, 32644, 32534], which="least", solution=[
    "all have 3 ten thousands and 2 thousands; compare the hundreds",
    "32,434 has the fewest hundreds, so it is least"])
W("M1 L5 CD P3 order", "whole_order", ns=[32434, 32644, 32534], order="descending", solution=[
    "chart: 3 2, 4 3 4 / 3 2, 6 4 4 / 3 2, 5 3 4",
    "all have 3 ten thousands and 2 thousands; the hundreds are 4, 6, 5",
    "32,644 > 32,534 > 32,434"])
W("M1 L5 CD P4", "forms_compare", a={"expanded": [700000, 30000, 20, 8]}, b={"standard": 735008}, solution=[
    "the first number in standard form: 700,000 + 30,000 + 20 + 8 = 730,028 (place value cards laid over one another)",
    "the hundred thousands and ten thousands are the same; compare the thousands: 0 thousands < 5 thousands",
    "730,028 < 735,008"])
W("M1 L5 PS 1a", "whole_compare", kind="solved", a=600015, b=60015, solution=[
    "chart, one number above the other: 6 hundred thousands, 1 ten, 5 ones; 6 ten thousands, 1 ten, 5 ones",
    "600,015 > 60,015"])
W("M1 L5 PS 1b", "whole_compare", kind="solved", a=409004, b=440002, solution=[
    "chart, one number above the other: 4 hundred thousands, 9 thousands, 4 ones; 4 hundred thousands, 4 ten thousands, 2 ones",
    "409,004 < 440,002"])
W("M1 L5 PS 2b", "forms_compare", kind="solved", a={"expanded": [500000, 80000, 9000, 100]},
  b={"words": "five hundred eight thousand, nine hundred one"}, solution=[
    "digits in place boxes, one above the other: 5 8 9 1 0 0 / 5 0 8 9 0 1",
    "500,000 + 80,000 + 9,000 + 100 > five hundred eight thousand, nine hundred one"])
W("M1 L5 PS 2c", "forms_compare", kind="solved", a={"units": {100000: 9, 1000: 8, 100: 9, 10: 3}},
  b={"standard": 908930}, solution=[
    "digits in place boxes, one above the other: 9 0 8 9 3 0 / 9 0 8 9 3 0",
    "9 hundred thousands 8 thousands 9 hundreds 3 tens = 908,930"])
W("M1 L5 PS 2d", "forms_compare", kind="solved", a={"units": {100: 9, 10000: 5, 1: 9}},
  b={"units": {10000: 6, 100: 5, 1: 9}}, solution=[
    "digits in place boxes, one above the other: 5 0 9 0 9 / 6 0 5 0 9",
    "9 hundreds 5 ten thousands 9 ones < 6 ten thousands 5 hundreds 9 ones"])

# ------------------------------------------------------------------ Lesson 6 (TE pp. 94-106)
W("M1 L6 CD P1 2 thousands", "more_by", n=2000, d=1000, solution=[
    "2 thousand disks on the chart; 1 more thousand disk drawn",
    "3 thousands"])
W("M1 L6 CD P1 3 thousands 112 ones", "from_unit_counts", counts={1000: 3, 1: 112}, solution=[
    "disks: 3 thousands, 1 hundred, 1 ten, 2 ones; digits 3,112 under the chart",
    "3,000 + 100 + 10 + 2",
    "3,112"])
W("M1 L6 CD P1 3112 more", "more_by", n=3112, d=1000, solution=[
    "1 more thousand disk drawn: 4 thousands, 1 hundred, 1 ten, 2 ones",
    "4,112 is 1 thousand more than 3,112"])
W("M1 L6 CD P1 3112 less", "less_by", n=3112, d=1000, solution=[
    "1 thousand less than 3,112 is 2,112"])
W("M1 L6 CD P1 14112 less", "less_by", n=14112, d=1000, solution=[
    "1 unit of 1 thousand fewer shown: 1 thousand less than 14,112 is 13,112"])
W("M1 L6 CD P1 14112 more", "more_by", n=14112, d=1000, solution=[
    "1 thousand more than 14,112 is 15,112"])
W("M1 L6 CD P1 19112 less", "less_by", n=19112, d=1000, solution=[
    "1 thousand less than 19,112 is 18,112"])
W("M1 L6 CD P1 19112 more", "more_by", n=19112, d=1000, solution=[
    "1 thousand more than 19,112 is 20,112; the ten thousands change"])
W("M1 L6 CD P1 199465 less", "less_by", n=199465, d=1000, solution=[
    "1 thousand less than 199,465 is 198,465"])
W("M1 L6 CD P1 199465 more", "more_by", n=199465, d=1000, solution=[
    "1 thousand more than 199,465 is 200,465; the hundred thousands change"])
W("M1 L6 CD P2 23000", "from_unit_counts", counts={10000: 2, 1000: 3}, solution=[
    "disks: 2 ten thousands, 3 thousands; digits 2 3 , 0 0 0 under the chart",
    "20,000 + 3,000 = 23,000"])
W("M1 L6 CD P2 23000 more", "more_by", n=23000, d=10000, solution=[
    "1 more ten thousand disk drawn: 3 ten thousands, 3 thousands; digits 3 3 , 0 0 0",
    "20,000 + 10,000 + 3,000 = 33,000"])
W("M1 L6 CD P2 134000 more", "more_by", n=134000, d=10000, note="n given in expanded form: 100,000 + 30,000 + 4,000", solution=[
    "disks for 100,000 + 30,000 + 4,000: 134,000",
    "10,000 + 134,000 = 144,000"])
W("M1 L6 CD P2 25130 less", "less_by", n=25130, d=10000, solution=[
    "disks for 25,130; 1 ten thousand taken away",
    "2 ten thousands 5 thousands 1 hundred 3 tens − 1 ten thousand = 1 ten thousand 5 thousands 1 hundred 3 tens"])
W("M1 L6 CD P3 200352 more", "more_by", n=200352, d=100000, solution=[
    "200,352 + 100,000 = 300,352"])
W("M1 L6 CD P3 pattern", "pattern_next_from_terms", terms=[545000, 445000, 345000], solution=[
    "the numbers decrease by 100,000",
    "345,000 − 100,000 = 245,000"])
W("M1 L6 CD P3 pattern units", "pattern_next_from_terms", terms=[545000, 445000, 345000], solution=[
    "the hundred thousands decrease: 5 hundred thousands, 4 hundred thousands, 3 hundred thousands",
    "the next number has 2 hundred thousands",
    "the other units do not change: 2 hundred thousands 4 ten thousands 5 thousands"])
W("M1 L6 PS 1a", "more_by", kind="solved", n=605472, d=10000, note="n given in words: six hundred five thousand, four hundred seventy-two", solution=[
    "chart: 6 hundred thousands, 1 ten thousand, 5 thousands, 4 hundreds, 7 tens, 2 ones",
    "615,472"])
W("M1 L6 PS 1b", "less_by", kind="solved", n=481036, d=100000, note="n given in expanded form: 400,000 + 80,000 + 1,000 + 30 + 6", solution=[
    "chart: 4 hundred thousands, 8 ten thousands, 1 thousand, 3 tens, 6 ones; 1 hundred thousand circled to take away",
    "381,036"])
W("M1 L6 PS 1c", "compare_difference", kind="solved", a=230070, b=130070, solution=[
    "chart: 2 hundred thousands, 3 ten thousands, 7 tens, with 1 hundred thousand crossed out",
    "230,070 is 100,000 more than 130,070"])
W("M1 L6 PS 2", "less_by", kind="solved", n=349867, d=100000, solution=[
    "tape diagram: a bar of 349,867 with a part of 100,000 at its end; a second bar as long as the rest, marked ?",
    "249,867"])
W("M1 L6 PS 4a", "pattern_fill", kind="solved", terms=[150010, None, 170010, None, 190010, None], solution=[
    "chart: ten thousands added one at a time; 10 ten thousands circled, arrow to 1 hundred thousand",
    "the numbers increase by 10,000 each time",
    "160,010; 180,010; 200,010"])
W("M1 L6 PS 4b", "pattern_fill", kind="solved", terms=[None, 898756, 798756, None, None, 498756], solution=[
    "chart: hundred thousands crossed out one at a time",
    "the numbers decrease by 100,000 each time",
    "998,756; 698,756; 598,756"])
W("M1 L6 PS 4c", "pattern_fill", kind="solved", terms=[744369, 743369, None, 741369, None, None], solution=[
    "chart: thousands crossed out one at a time; 1 ten thousand crossed out, arrow to 10 thousands, which are crossed out in turn",
    "the numbers decrease by 1,000 each time",
    "742,369; 740,369; 739,369"])
W("M1 L6 PS 4d", "pattern_fill", kind="solved", terms=[None, 118910, None, None, 88910, 78910], solution=[
    "chart: ten thousands crossed out one at a time; the hundred thousand crossed out, arrow to 10 ten thousands, which are crossed out in turn",
    "the numbers decrease by 10,000 each time",
    "128,910; 108,910; 98,910"])

# ------------------------------------------------------------------ Lesson 7 (TE pp. 108-117)
W("M1 L7 AP", "start_gain_loss", kind="solved", start=42619, gain=10000, loss=1000, solution=[
    "chart: disks for 42,619 with 1 more ten thousand disk drawn: 5 2 , 6 1 9",
    "second chart: disks for 52,619 with 1 thousand disk crossed out: 5 1 , 6 1 9",
    "51,619"])
W("M1 L7 CD P1 4100", "round", n=4100, u=1000, solution=[
    "4,100 has 4 thousands; 1 more thousand is 5 thousands",
    "vertical number line: 4,000 = 4 thousands at the bottom, 5,000 = 5 thousands at the top",
    "halfway: 4,500 = 4 thousands 5 hundreds",
    "4,100 = 4 thousands 1 hundred marked between 4,000 and 4,500",
    "4,100 is nearer 4 thousands: 4,100 rounded to the nearest thousand is 4,000"])
W("M1 L7 CD P1 4700", "round", n=4700, u=1000, solution=[
    "4,700 marked on the line from 4,000 to 5,000, halfway 4,500",
    "4,700 is nearer 5 thousands: 4,700 rounded to the nearest thousand is 5,000"])
W("M1 L7 CD P2 14500", "round", n=14500, u=1000, solution=[
    "14,500 has 14 thousands; 1 more thousand is 15 thousands",
    "endpoints 14,000 and 15,000; halfway is 14,500",
    "14,500 is the halfway point, nearer neither; the rule is to round up",
    "14,500 rounded to the nearest thousand is 15,000"])
W("M1 L7 CD P2 14990", "round", n=14990, u=1000, solution=[
    "14,990 marked on the line from 14,000 to 15,000",
    "14,990 is nearer 15 thousands: 15,000"])
W("M1 L7 CD P2 14345", "round", n=14345, u=1000, solution=[
    "vertical number line: 14,000 = 14 thousands, 14,345 = 14 thousands 3 hundreds, 14,500 = 14 thousands 5 hundreds, 15,000 = 15 thousands",
    "14,345 is less than the halfway point 14,500, so it is nearer 14,000",
    "14,345 rounded to the nearest thousand is 14,000"])
for ref, n, lo, hi, mid in [("1a", 6700, 6000, 7000, 6500), ("1b", 9340, 9000, 10000, 9500),
                             ("1c", 16401, 16000, 17000, 16500), ("1d", 39545, 39000, 40000, 39500),
                             ("1e", 399499, 399000, 400000, 399500), ("1f", 840007, 840000, 841000, 840500)]:
    r = hi if n >= mid else lo
    W(f"M1 L7 PS {ref}", "round", kind="solved", n=n, u=1000, solution=[
        f"vertical number line: {lo:,} at the bottom, {hi:,} at the top, {mid:,} halfway",
        f"{n:,} marked {'above' if n > mid else 'below'} {mid:,}",
        f"{r:,} circled",
        f"{n:,} ≈ {r:,}"])
W("M1 L7 PS 2", "rounded_sum", kind="solved", ns=[5572, 8147, 10996], u=1000, solution=[
    "5,572 ≈ 6,000",
    "8,147 ≈ 8,000",
    "10,996 ≈ 11,000",
    "6,000 + 8,000 + 11,000 = 25,000 (added in a column)",
    "about 25,000"])
W("M1 L7 PS 3", "round_among", kind="solved", ns=[12748, 11702], u=1000, t=12000, solution=[
    "vertical number line: 12,000, 12,500, 13,000; 12,748 marked above 12,500; 13,000 circled",
    "vertical number line: 11,000, 11,500, 12,000; 11,702 marked above 11,500; 12,000 circled",
    "12,748 rounds to 13,000; 11,702 rounds to 12,000",
    "11,702"])
W("M1 L7 PS 4 greatest", "round_preimage_extreme", kind="solved", t=43000, u=1000, which="greatest", solution=[
    "vertical number line: 42,000, 42,500, 43,000, 43,500, 44,000",
    "a bracket from 42,500 to 43,499 beside 43,000",
    "the greatest is 43,499"])
W("M1 L7 PS 4 least", "round_preimage_extreme", kind="solved", t=43000, u=1000, which="least", solution=[
    "vertical number line: 42,000, 42,500, 43,000, 43,500, 44,000",
    "a bracket from 42,500 to 43,499 beside 43,000",
    "the least is 42,500"])

# ------------------------------------------------------------------ Lesson 8 (TE pp. 118-129)
W("M1 L8 AP", "rounded_sum", kind="solved", ns=[8999, 9690, 4419], u=1000,
  note="the problem asks about how much and names no unit; the solution rounds to the nearest thousand", solution=[
    "vertical number lines: 8,000 to 9,000 with 8,999 near the top, 9,000 circled; 9,000 to 10,000 with 9,690, 10,000 circled; 4,000 to 5,000 with 4,419, 4,000 circled",
    "8,999 ≈ 9,000",
    "9,690 ≈ 10,000",
    "4,419 ≈ 4,000",
    "9 thousands + 10 thousands + 4 thousands = 23 thousands",
    "about 23,000"])
W("M1 L8 CD P1 note", "round", n=72, u=10, solution=[
    "72 has 7 tens; 1 more ten is 8 tens: the endpoints are 7 tens and 8 tens",
    "halfway: 7 tens 5 ones, 75",
    "72 is less than halfway",
    "72 rounded to the nearest ten is 70"])
W("M1 L8 CD P1", "round", n=72744, u=10000, solution=[
    "72,744 has 7 ten thousands; 1 more ten thousand is 8 ten thousands",
    "vertical number line: 70,000 = 7 ten thousands at the bottom, 80,000 = 8 ten thousands at the top",
    "halfway: 7 ten thousands 5 thousands, 75,000",
    "72,744 = 7 ten thousands 2 thousands marked below 75,000",
    "72,744 is nearer 70,000: 72,744 rounded to the nearest ten thousand is 70,000"])
W("M1 L8 CD P2", "round", n=749085, u=100000, solution=[
    "749,085 has 7 hundred thousands; 1 more hundred thousand is 8 hundred thousands",
    "vertical number line: 700,000 = 7 hundred thousands, 800,000 = 8 hundred thousands",
    "halfway: 7 hundred thousands 5 ten thousands, 750,000",
    "749,085 = 7 hundred thousands 4 ten thousands, marked just below 750,000",
    "749,085 is nearer 700,000: 749,085 rounded to the nearest hundred thousand is 700,000"])
W("M1 L8 CD P3 sum", "rounded_sum", ns=[505341, 193841], u=100000, solution=[
    "505,341 rounded to the nearest hundred thousand on a number line: 500,000",
    "193,841 rounded to the nearest hundred thousand: 200,000",
    "500,000 + 200,000 = 700,000",
    "estimate: 700,000"])
W("M1 L8 CD P3 difference ten thousands", "rounded_difference", a=35555, b=26555, u=10000, solution=[
    "35,555 and 26,555 rounded to the nearest ten thousand: 40,000 and 30,000",
    "40,000 − 30,000 = 10,000"])
W("M1 L8 CD P3 difference thousands", "rounded_difference", a=35555, b=26555, u=1000, solution=[
    "35,555 and 26,555 rounded to the nearest thousand: 36,000 and 27,000",
    "36,000 − 27,000 = 9,000"])
for ref, n, u, lo, hi in [("1a", 53000, 10000, 50000, 60000), ("1b", 42708, 10000, 40000, 50000),
                          ("1c", 406823, 10000, 400000, 410000), ("2a", 240000, 100000, 200000, 300000),
                          ("2b", 449019, 100000, 400000, 500000), ("2c", 964103, 100000, 900000, 1000000),
                          ("3", 975462, 100000, 900000, 1000000)]:
    mid = (lo + hi) // 2
    r = hi if n >= mid else lo
    W(f"M1 L8 PS {ref}", "round", kind="solved", n=n, u=u, solution=[
        f"vertical number line: {lo:,} at the bottom, {hi:,} at the top, a mark halfway",
        f"{n:,} marked {'above' if n > mid else 'below'} the halfway mark",
        f"{r:,} circled",
        f"{n:,} rounded is {r:,}"])
W("M1 L8 PS 4", "missing_digit_round", kind="solved", n="13_,644", u=10000, t=130000, solution=[
    "vertical number line from 130,000 to 140,000, with 135,644 marked",
    "130,644, 131,644, 132,644, 133,644 and 134,644 marked below 135,644 and circled",
    "0, 1, 2, 3 or 4"])
W("M1 L8 PS 5a", "rounded_difference", kind="solved", a=712350, b=342802, u=10000, solution=[
    "710 thousand − 340 thousand, in a column; 1 hundred thousand of 710 thousand renamed as 10 ten thousands",
    "370 thousand"])
W("M1 L8 PS 5b", "rounded_difference", kind="solved", a=712350, b=342802, u=100000, solution=[
    "700 thousand − 300 thousand, in a column",
    "400 thousand"])

# ------------------------------------------------------------------ Lesson 9 (TE pp. 130-140)
W("M1 L9 AP ten thousands", "rounded_difference", kind="solved", a=34123, b=28310, u=10000, solution=[
    "vertical number lines: 30,000 to 40,000 with 34,123 below the halfway mark, 30,000 circled; 20,000 to 30,000 with 28,310 above it, 30,000 circled",
    "34,123 ≈ 30,000",
    "28,310 ≈ 30,000",
    "30,000 − 30,000 = 0"])
W("M1 L9 AP thousands", "rounded_difference", kind="solved", a=34123, b=28310, u=1000, solution=[
    "vertical number lines: 34,000 to 35,000 with 34,123 near 34,000, 34,000 circled; 28,000 to 29,000 with 28,310 below the halfway mark, 28,000 circled",
    "34,123 ≈ 34,000",
    "28,310 ≈ 28,000",
    "34 thousands − 28 thousands = 6 thousands",
    "about 6,000"])
W("M1 L9 CD P1 4333", "round", n=4333, u=1000, solution=[
    "4,333 is between 4 thousands and 5 thousands",
    "halfway is 4,500",
    "4,333 is less than halfway, so it is nearer 4,000"])
W("M1 L9 CD P1 18753", "round", n=18753, u=1000, solution=[
    "18,753 is between 18 thousands and 19 thousands",
    "halfway is 18,500",
    "18,753 is more than halfway, nearer 19,000",
    "18,753 rounded to the nearest thousand is 19,000"])
W("M1 L9 CD P2 65600", "round", n=65600, u=10000, solution=[
    "65,600 is between 6 ten thousands and 7 ten thousands",
    "halfway between 60,000 and 70,000 is 65,000",
    "65,600 is more than halfway",
    "65,600 rounded to the nearest ten thousand is 70,000"])
W("M1 L9 CD P2 676000", "round", n=676000, u=100000, solution=[
    "endpoints 600,000 and 700,000",
    "halfway is 650,000",
    "676,000 is greater than the halfway point",
    "676,000 rounded to the nearest hundred thousand is 700,000"])
W("M1 L9 CD P3 ten thousand", "round", n=147591, u=10000, solution=[
    "the nearby numbers with zero ones, tens, hundreds and thousands are 140,000 and 150,000",
    "147,591 is greater than the halfway point 145,000, so it is nearer 150,000",
    "147,591 rounded to the nearest ten thousand is 150,000"])
W("M1 L9 PS 1d", "round", kind="solved", n=801504, u=1000, solution=[
    "the thousands digit is 1",
    "the hundreds digit is 5: five hundred, so the thousands round up to 2 thousand",
    "801,504 ≈ 802,000"])
W("M1 L9 PS 4a", "rounding_unit", kind="solved", n=68658, t=70000, solution=[
    "vertical number line: 60,000, 65,000 halfway, 70,000; 68,658 marked above 65,000; 70,000 circled",
    "68,658 was rounded to the nearest ten thousand"])
W("M1 L9 PS 4b", "rounding_test", kind="solved", n=103219, t=200000, solution=[
    "vertical number line: 100,000, 150,000 halfway, 200,000; 103,219 marked just above 100,000; 100,000 circled",
    "103,219 rounds to 100,000 at the nearest hundred thousand, not to 200,000",
    "200,000 is not a reasonable estimate"])
W("M1 L9 PS 4c", "rounded_difference_largest", kind="solved", a=103219, b=68658, solution=[
    "68,658 ≈ 70,000",
    "103,219 ≈ 100,000",
    "100,000 − 70,000 = 30,000, in a column",
    "as units: 100 thousand renamed 9 ten thousands 10 thousands; 100 thousand − 70 thousand = 30 thousand",
    "about 30,000"])

# ------------------------------------------------------------------ Lesson 10 (TE pp. 141-152)
W("M1 L10 AP", "rounded_difference", kind="solved", a=204789, b=93061, u=10000,
  note="the problem asks about how much and names no unit; the solution rounds to the nearest ten thousand", solution=[
    "vertical number lines: 200,000 to 210,000 with 204,789 marked, 200,000 circled; 90,000 to 100,000 with 93,061 marked, 90,000 circled",
    "204,789 ≈ 200,000",
    "93,061 ≈ 90,000",
    "200 thousands − 90 thousands = 110 thousands",
    "about 110,000"])
W("M1 L10 PS 3", "rounded_enough", kind="solved", n=2142, u=100, solution=[
    "2,142 ≈ 2,100",
    "2,100 is less than 2,142: not enough, 42 short"])
W("M1 L10 PS 5", "estimate_quotient", kind="solved", a=65000, b=7460, note="the problem says to round each number to its largest place first", solution=[
    "65,000 ≈ 70,000",
    "7,460 ≈ 7,000",
    "about 10"])

# ------------------------------------------------------------------ Mid-Module Assessment (TE pp. 153-159)
W("M1 MMA 1b", "ratio_of", kind="solved", a=44500, b=4450, solution=[
    "chart: 4 4 5 0 with each digit's arrow one place to the left: 4 4 5 0 0",
    "the digits shift one place left, so 44,500 is ten times 4,450",
    "44,500 comes after 4,450 from least to greatest"])
W("M1 MMA 2a", "forms_compare", kind="solved", a={"units": {100000: 1}}, b={"standard": 10000}, solution=[
    "1 hundred thousand = 100,000",
    "1 hundred thousand > 10,000"])
W("M1 MMA 2b", "forms_compare", kind="solved", a={"units": {1000: 200, 100: 4}}, b={"standard": 204000}, solution=[
    "200 thousands 4 hundreds = 200,400",
    "200 thousands 4 hundreds < 204,000"])
W("M1 MMA 2c", "forms_compare", kind="solved", a={"units": {100: 7, 1000: 4, 1: 27}}, b={"units": {1000: 6, 100: 4}}, solution=[
    "7 hundreds + 4 thousands + 27 ones = 4,727",
    "6 thousands + 4 hundreds = 6,400",
    "7 hundreds + 4 thousands + 27 ones < 6 thousands + 4 hundreds"])
W("M1 MMA 3a", "times_as_many", kind="solved", a=92542, k=10, solution=[
    "chart: 9 2 5 4 2, each digit's arrow one place to the left: 9 2 5 4 2 0",
    "925,420 is ten times 92,542"])
W("M1 MMA 3c ten thousand", "round", kind="solved", n=92542, u=10000, solution=[
    "vertical number line: 90,000 at the bottom, 100,000 at the top, a dot halfway",
    "92,542 marked below the halfway dot",
    "90,000 circled"])
W("M1 MMA 3c thousand", "round", kind="solved", n=92542, u=1000, solution=[
    "vertical number line: 92,000 at the bottom, 93,000 at the top, a dot halfway",
    "92,542 marked above the halfway dot",
    "93,000 circled"])
W("M1 MMA 3d", "whole_compare", kind="solved", a=90000, b=93000, note="a and b are the roundings of part c", solution=[
    "90,000 < 93,000"])
W("M1 MMA 3e", "closer_to", kind="solved", n=92542, a=90000, b=93000, note="a and b are the roundings of part c", solution=[
    "92,542 is closer to 93,000 than to 90,000",
    "rounding to a smaller place value gives a number closer to the actual number",
    "rounding to the nearest thousand is more accurate"])

# ------------------------------------------------------------------ Lesson 11 (TE pp. 161-173)
PLACES = ["ones", "tens", "hundreds", "thousands", "ten thousands", "hundred thousands", "millions"]


def column_sum(ns):
    """The lines of a standard-algorithm addition as the edition prints it: the addends in a column, the
    regrouped units written on the line, the sum. Which places carry is worked out from the addends, so the
    lines say exactly where the page's regrouping marks are."""
    marks, carry = [], 0
    for i in range(len(str(max(ns))) - 1):   # a carry out of the top place is the sum's first digit, not a mark
        carry = (sum(n // 10 ** i % 10 for n in ns) + carry) // 10
        if carry:
            marks.append(f"{carry} under the {PLACES[i + 1]}")
    lines = [" + ".join(f"{n:,}" for n in ns) + " written in a column, ones under ones"]
    if marks:
        lines.append("regrouped units written on the line: " + ", ".join(marks))
    lines.append(f"sum: {sum(ns):,}")
    return lines


W("M1 L11 AP ten thousands", "rounded_sum", kind="solved", ns=[12490, 14295, 11116], u=10000, solution=[
    "tape diagram: parts 12,490, 14,295 and 11,116, the whole marked c",
    "10,000 + 10,000 + 10,000 = 30,000"])
W("M1 L11 AP thousands", "rounded_sum", kind="solved", ns=[12490, 14295, 11116], u=1000, solution=[
    "tape diagram: parts 12,490, 14,295 and 11,116, the whole marked c",
    "12,000 + 14,000 + 11,000 = 37,000",
    "about 37,000"])
W("M1 L11 CD P1", "sum", a=3134, b=2493, solution=[
    "tape diagram: parts 3,134 and 2,493, the whole marked a",
    "disks for 3,134 and for 2,493 on the chart; the problem written in a column",
    "4 ones + 3 ones = 7 ones",
    "3 tens + 9 tens = 12 tens; 10 tens circled and bundled to 1 hundred: 1 written on the line under the hundreds, 2 in the tens",
    "1 hundred + 4 hundreds + 1 hundred = 6 hundreds",
    "3 thousands + 2 thousands = 5 thousands",
    "3,134 + 2,493 = 5,627; a = 5,627"])
W("M1 L11 CD P2", "sum", a=40762, b=30473, solution=[
    "tape diagram: parts 40,762 and 30,473, the whole marked B",
    "disks for both addends on the chart; the problem written in a column",
    "2 ones + 3 ones = 5 ones",
    "6 tens + 7 tens = 13 tens; 10 tens changed for 1 hundred: 1 written on the line under the hundreds, 3 in the tens",
    "7 hundreds + 4 hundreds + 1 hundred = 12 hundreds; 10 hundreds changed for 1 thousand: 1 on the line under the thousands, 2 in the hundreds",
    "0 thousands + 0 thousands + 1 thousand = 1 thousand",
    "4 ten thousands + 3 ten thousands = 7 ten thousands",
    "40,762 + 30,473 = 71,235; B = 71,235"])
W("M1 L11 CD P3", "sum", a=207426, b=128744, solution=column_sum([207426, 128744]))
W("M1 L11 CD P4", "more_by", n=907, d=297, solution=[
    "tape diagram: a bar of 907, extended by 297 more; the whole bar marked m",
    "907 + 297 = m",
    "m = 1,204"])
for ref, ns in [("1a", [6311, 268]), ("1b", [6311, 1268]), ("1c", [6314, 1268]), ("1d", [6314, 2493]),
                ("1e", [8314, 2493]), ("1f", [12378, 5463]), ("1g", [52098, 6048]), ("1h", [34698, 71840]),
                ("1i", [544811, 356445])]:
    W(f"M1 L11 PS {ref}", "sum", kind="solved", a=ns[0], b=ns[1], solution=column_sum(ns))
W("M1 L11 PS 1j", "sum_many", kind="solved", ns=[527, 275, 752], solution=column_sum([527, 275, 752]))
W("M1 L11 PS 1k", "sum_many", kind="solved", ns=[38193, 6376, 241457], solution=column_sum([38193, 6376, 241457]))
W("M1 L11 PS 2", "sum", kind="solved", a=32537, b=207492, solution=[
    "tape diagram: parts 32,537 and 207,492, the whole marked c"] + column_sum([32537, 207492]))
W("M1 L11 PS 3", "sum", kind="solved", a=2806, b=1679, solution=[
    "tape diagram: parts 2,806 and 1,679, the whole marked b"] + column_sum([2806, 1679]))
W("M1 L11 PS 4", "more_by", kind="solved", n=23748, d=7570, solution=[
    "tape diagram: a bar of 23,748 and a part of 7,570 more, the whole marked p"] + column_sum([23748, 7570]))

# ------------------------------------------------------------------ Lesson 12 (TE pp. 174-187)
W("M1 L12 AP", "more_by", kind="solved", n=154694, d=29987, solution=[
    "tape diagram: a bar of 154,694; a second bar as long and 29,987 more, marked m"] + column_sum([154694, 29987]))
W("M1 L12 CD P1", "total_with_mores", a=14594, ds=[7857], others=[], solution=[
    "tape diagram: a tape of 14,594; a second tape of 14,594 and 7,857 more; a bracket R beside both",
    "14,594 + 7,857 = 22,451, the second tape",
    "14,594 + 22,451 = R",
    "R = 37,045"])
W("M1 L12 CD P2 estimate", "total_with_mores_estimate", a=17295, ds=[32736], others=[], u=10000, solution=[
    "tape diagram: a tape of 17,295; a second tape of 17,295 and 32,736 more; a bracket B beside both",
    "20,000 + 20,000 + 30,000 = 70,000",
    "about 70,000"])
W("M1 L12 CD P3", "total_with_mores", a=118214, ds=[37092, 124417], others=[], solution=[
    "tape diagram: a tape of 118,214; a tape of 118,214 and 37,092 more; a tape of 118,214 and 124,417 more; a bracket P beside all three",
    "118,214 + 37,092 = 155,306, in a column",
    "118,214 + 124,417 = 242,631, in a column",
    "155,306 + 242,631 + 118,214 = 516,151, in a column",
    "516,151"])
W("M1 L12 PS 1a", "total_with_mores_estimate", kind="solved", a=144, ds=[49], others=[], u=10, solution=[
    "tape diagram: a tape of 144; a second tape of 144 and 49 more; a bracket c beside both",
    "140 + 140 + 50 = 330, in a column",
    "about 330"])
W("M1 L12 PS 1b", "total_with_mores", kind="solved", a=144, ds=[49], others=[], solution=column_sum([144, 144, 49]))
W("M1 L12 PS 2a", "total_with_mores_estimate", kind="solved", a=563, ds=[888], others=[904], u=100, solution=[
    "tape diagram: a tape of 563; a tape of 563 and 888 more; a tape of 904; a bracket T beside all three",
    "600 + 600 + 900 + 900 = 3,000, in a column",
    "about 3,000"])
W("M1 L12 PS 2b", "total_with_mores", kind="solved", a=563, ds=[888], others=[904], solution=column_sum([563, 563, 888, 904]))
W("M1 L12 PS 3a", "total_with_mores_estimate", kind="solved", a=16075, ds=[11870], others=[], u=1000,
  note="the problem says to round the addends and names no unit; the solution rounds to the nearest thousand", solution=[
    "tape diagram: a tape of 16,075; a second tape of 16,075 and 11,870 more; a bracket T beside both",
    "16,000 + 12,000 + 16,000 = 44,000, in a column",
    "about 44,000"])
W("M1 L12 PS 3b", "total_with_mores", kind="solved", a=16075, ds=[11870], others=[], solution=column_sum([16075, 16075, 11870]))
W("M1 L12 PS 4a", "total_with_mores", kind="solved", a=10827, ds=[1256], others=[10522, 20011], solution=[
    "tape diagram: tapes of 10,827, of 10,827 and 1,256 more, of 10,522 and of 20,011; a bracket T beside all four",
    "10,827 + 1,256 = 12,083, in a column"] + column_sum([10827, 12083, 10522, 20011]))
W("M1 L12 PS 4b", "rounded_sum", kind="solved", ns=[10827, 12083, 10522, 20011], u=1000,
  note="12,083 is the result of part a; the problem names no unit and the solution rounds to the nearest thousand", solution=[
    "10,827 ≈ 11,000",
    "12,083 ≈ 12,000",
    "10,522 ≈ 11,000",
    "20,011 ≈ 20,000",
    "11,000 + 12,000 + 11,000 + 20,000 = 54,000, in a column"])

# ------------------------------------------------------------------ Lesson 13 (TE pp. 190-202)
UNIT = ["one", "ten", "hundred", "thousand", "ten thousand", "hundred thousand", "million"]


def count(n, place):
    return f"{n} {UNIT[place] if n == 1 else PLACES[place]}"


def column_difference(a, b):
    """The lines of a standard-algorithm subtraction as the edition prints it: the problem in a column, each
    renaming written over the top number (a unit unbundled into 10 of the next smaller, across zeros where
    needed), the difference. The renamings are worked out from a and b, right to left, so the lines say exactly
    which digits the page crosses out and rewrites."""
    top = [a // 10 ** i % 10 for i in range(len(str(a)))]
    lines = [f"{a:,} − {b:,} written in a column, ones under ones"]
    for i in range(len(top)):
        if top[i] >= b // 10 ** i % 10:
            continue
        j = i + 1
        while top[j] == 0:
            j += 1
        before = top[i:j + 1]
        for k in range(j, i, -1):
            top[k] -= 1
            top[k - 1] += 10
        nines = "".join(f"9 {PLACES[k]}, " for k in range(j - 1, i, -1))
        old = " ".join(count(before[k - i], k) for k in range(j, i - 1, -1))
        new = " ".join(count(top[k], k) for k in range(j, i - 1, -1))
        lines.append(f"not enough {PLACES[i]}: 1 {UNIT[j]} renamed as {nines}10 {PLACES[i]}; {old} rewritten as {new}")
    lines.append(f"difference: {a - b:,}")
    return lines


W("M1 L13 AP", "total_with_mores", kind="solved", a=5849, ds=[1263], others=[], solution=[
    "tape diagram: a tape of 5,849; a second tape of 5,849 and 1,263 more; a bracket A beside both",
    "5,849 + 1,263 = 7,112, in a column",
    "7,112 + 5,849 = 12,961, in a column"])
W("M1 L13 CD P1", "difference", a=4259, b=2171, solution=[
    "tape diagram: whole 4,259, known part 2,171, unknown part A",
    "disks for 4,259 on the chart",
    "ones: 9 is more than 1, ready",
    "tens: 5 is less than 7; 1 hundred unbundled to 10 tens: 1 hundred and 15 tens (2 crossed out to 1, 5 to 15 in the problem; on the chart 1 hundred disk crossed off, arrow to 10 more tens)",
    "hundreds: 1 is equal to 1; thousands: 4 is more than 2; ready to subtract",
    "9 ones − 1 one = 8 ones",
    "15 tens − 7 tens = 8 tens",
    "1 hundred − 1 hundred = 0 hundreds; 4 thousands − 2 thousands = 2 thousands",
    "4,259 − 2,171 = 2,088; A = 2,088"])
W("M1 L13 CD P2", "difference", a=23422, b=11510, solution=[
    "tape diagram: whole 23,422, known part 11,510, unknown part B",
    "ones: 2 is more than 0; tens: 2 is more than 1",
    "hundreds: 4 is less than 5; 1 thousand unbundled to 10 hundreds: 2 thousands and 14 hundreds (3 crossed out to 2, 4 to 14)",
    "thousands and ten thousands ready; subtract right to left",
    "2 ones − 0 ones = 2 ones",
    "23,422 − 11,510 = 11,912",
    "check: 11,912 + 11,510 = 23,422",
    "B = 11,912"])
W("M1 L13 CD P3", "take_away", x=73658, y=8052, solution=[
    "tape diagram: whole 73,658, part 8,052, the rest P",
    "73,658 − 8,052 in a column; 1 ten thousand renamed as 10 thousands: 7 crossed out to 6, 3 to 13",
    "73,658 − 8,052 = 65,606",
    "check: 65,606 + 8,052 = 73,658"])
for ref, a, b in [("1a", 7525, 3502), ("1b", 17525, 13502), ("1c", 6625, 4417), ("1d", 4625, 435),
                  ("1e", 6500, 470), ("1f", 6025, 3502), ("1g", 23640, 14630), ("1h", 431925, 204815),
                  ("1i", 219925, 121705)]:
    W(f"M1 L13 PS {ref}", "difference", kind="solved", a=a, b=b, solution=column_difference(a, b))
W("M1 L13 PS 2", "missing_addend", kind="solved", a=13875, s=25884, solution=[
    "tape diagram: whole 25,884, parts 13,875 and ?"] + column_difference(25884, 13875))
W("M1 L13 PS 3", "compare_difference", kind="solved", a=1946, b=1475, solution=[
    "tape diagram: whole 1,946, parts 1,475 and Y"] + column_difference(1946, 1475) + [
    "check: 1,475 + 471 = 1,946"])
W("M1 L13 PS 4", "missing_part", kind="solved", whole=68025, part=15614, solution=[
    "tape diagram: whole 68,025, parts 15,614 and P"] + column_difference(68025, 15614) + [
    "check: 52,411 + 15,614 = 68,025"])
W("M1 L13 PS 5", "change_start", kind="solved", end=118064, change=9050, solution=[
    "tape diagram: whole 118,064, parts 9,050 and m"] + column_difference(118064, 9050) + [
    "check: 109,014 + 9,050 = 118,064"])

# ------------------------------------------------------------------ Lesson 14 (TE pp. 203-213)
W("M1 L14 AP", "times_as_many_find_small", kind="solved", b=25460, k=10, solution=[
    "25,460 is 10 times as many as 2,546"])
W("M1 L14 AP extension", "take_away", kind="solved", x=2546, y=1462, note="x is the result of the problem before", solution=column_difference(2546, 1462))
W("M1 L14 CD P1", "difference", a=22397, b=3745, solution=[
    "tape diagram: whole 22,397, known part 3,745, unknown part A",
    "ones: 7 is more than 5; tens: 9 is more than 4"] + column_difference(22397, 3745)[1:-1] + [
    "ten thousands: ready to subtract",
    "7 ones − 5 ones = 2 ones; the other places subtracted right to left, naming the units",
    "22,397 − 3,745 = 18,652",
    "check: 18,652 + 3,745 = 22,397",
    "A = 18,652"])
W("M1 L14 CD P2", "difference", a=210290, b=45720, solution=[
    "tape diagram: whole 210,290, known part 45,720, unknown part A",
    "ones: 0 equals 0; tens: 9 is more than 2",
    "hundreds: 2 is less than 7, and there are no thousands to unbundle"] + column_difference(210290, 45720)[1:-1] + [
    "0 ones − 0 ones = 0 ones; 9 tens − 2 tens = 7 tens; the other places subtracted right to left",
    "210,290 − 45,720 = 164,570; A = 164,570"])
W("M1 L14 CD P3", "take_away", x=859239, y=272650, solution=[
    "tape diagram: whole 859,239, known part 272,650, unknown part A"] + column_difference(859239, 272650))
for ref, a, b in [("1a", 2460, 1370), ("1b", 2460, 1470), ("1c", 97684, 49700), ("1d", 2460, 1472),
                  ("1e", 124306, 31117), ("1f", 97684, 4705), ("1g", 124006, 121117), ("1h", 97684, 47705),
                  ("1i", 124060, 31117)]:
    W(f"M1 L14 PS {ref}", "difference", kind="solved", a=a, b=b, solution=column_difference(a, b))
W("M1 L14 PS 2", "missing_part", kind="solved", whole=86400, part=28800, solution=[
    "tape diagram: whole 86,400, parts 28,800 and s"] + column_difference(86400, 28800) + [
    "check: 28,800 + 57,600 = 86,400"])

# ------------------------------------------------------------------ Lesson 15 (TE pp. 214-225)
W("M1 L15 AP", "missing_part", kind="solved", whole=931682, part=928614, solution=[
    "tape diagram: whole 931,682, parts 928,614 and A"] + column_difference(931682, 928614))
W("M1 L15 CD P1", "difference", a=253421, b=75832, solution=[
    "tape diagram: whole 253,421, known part 75,832, unknown part A"] + column_difference(253421, 75832)[1:] + [
    "A = 177,589",
    "check: 177,589 + 75,832 = 253,421"])
W("M1 L15 CD P2 1000", "difference", a=1000, b=528, solution=[
    "tape diagram: whole 1,000, parts 528 and a",
    "ones: 0 is less than 8; there are no tens or hundreds to unbundle",
    "chart: the 1 thousand disk changed for 10 hundreds, 1 hundred of them for 10 tens, 1 ten of them for 10 ones: 9 hundreds 9 tens 10 ones",
    "in the problem: 1 thousand rewritten as 0 thousands 9 hundreds 9 tens 10 ones",
    "9 hundreds 9 tens 10 ones − 5 hundreds 2 tens 8 ones = 472",
    "check: 472 + 528 = 1,000"])
W("M1 L15 CD P2 1000000", "difference", a=1000000, b=345528, solution=[
    "tape diagram: whole 1,000,000, parts 345,528 and a"] + column_difference(1000000, 345528)[1:-1] + [
    "1,000,000 − 345,528 = 654,472",
    "check: the parts add to 1,000,000"])
W("M1 L15 CD P3", "compare_difference", a=620073, b=456795, solution=[
    "tape diagram: a tape of 620,073; a shorter tape of 456,795 with the difference a marked"] + column_difference(620073, 456795))
for ref, a, b in [("1a", 101660, 91680), ("1b", 101660, 9980), ("1c", 242561, 44702), ("1d", 242561, 74987),
                  ("1e", 1000000, 592000), ("1f", 1000000, 592500), ("1g", 600658, 592569), ("1h", 600000, 592569)]:
    W(f"M1 L15 PS {ref}", "difference", kind="solved", a=a, b=b, solution=column_difference(a, b))
W("M1 L15 PS 2", "missing_part", kind="solved", whole=11472, part=7793, solution=[
    "tape diagram: whole 11,472, parts 7,793 and m"] + column_difference(11472, 7793) + [
    "check: 7,793 + 3,679 = 11,472"])
W("M1 L15 PS 3", "compare_difference", kind="solved", a=905867, b=678500, solution=[
    "tape diagram: whole 905,867, parts 678,500 and g"] + column_difference(905867, 678500) + [
    "check: 678,500 + 227,367 = 905,867"])
W("M1 L15 PS 4", "missing_addend", kind="solved", a=25081, s=26010, solution=[
    "tape diagram: whole 26,010, parts 25,081 and m"] + column_difference(26010, 25081) + [
    "check: 25,081 + 929 = 26,010"])

# ------------------------------------------------------------------ Lesson 16 (TE pp. 226-241)
W("M1 L16 AP", "missing_part", kind="solved", whole=61941, part=29855, solution=[
    "tape diagram: whole 61,941, parts 29,855 and A"] + column_difference(61941, 29855))
W("M1 L16 CD P1 estimate", "take_away_many_estimate", x=70010, ys=[34857, 17595], u=10000, solution=[
    "tape diagram: whole 70,010, parts 34,857, 17,595 and c",
    "30,000 + 20,000 = 50,000",
    "the whole is about 70,000, so the third part is about 20,000"])
W("M1 L16 CD P1", "take_away_many", x=70010, ys=[34857, 17595], solution=[
    "tape diagram: whole 70,010, parts 34,857, 17,595 and c",
    "34,857 + 17,595 = 52,452, marked under the first two parts"] + column_difference(70010, 52452) + [
    "17,558 rounded to the nearest ten thousand is 20,000, the estimate"])
W("M1 L16 CD P2 estimate", "take_away_many_estimate", x=1000000, ys=[228211, 301856, 299542], u=100000, solution=[
    "228,211 ≈ 200,000",
    "301,856 ≈ 300,000",
    "299,542 ≈ 300,000",
    "200,000 + 300,000 + 300,000 = 800,000, in a column",
    "about 200,000 more"])
W("M1 L16 CD P2", "take_away_many", x=1000000, ys=[228211, 301856, 299542], solution=[
    "tape diagram: whole 1,000,000, parts 228,211, 301,856, 299,542 and v"] + column_sum([228211, 301856, 299542]) +
    column_difference(1000000, 829609) + [
    "170,391 rounded to the nearest hundred thousand is 200,000, near the estimate"])
W("M1 L16 CD P3 estimate", "part_plus_less_estimate", a=12345, d=1795, u=1000, solution=[
    "12,345 ≈ 12,000",
    "1,795 ≈ 2,000, so the second amount is about 12,000 − 2,000 = 10,000",
    "12,000 + 10,000 = 22,000"])
W("M1 L16 CD P3", "part_plus_less", a=12345, d=1795, solution=[
    "tape diagram: a tape of 12,345; a second tape shorter by 1,795; a bracket P beside both"] +
    column_difference(12345, 1795) + column_sum([12345, 10550]) + [
    "22,895 is near the estimate 22,000"])
W("M1 L16 PS 1a", "take_away_many_estimate", kind="solved", x=62409, ys=[25196, 18023], u=1000, solution=[
    "25,196 ≈ 25,000",
    "18,023 ≈ 18,000",
    "62,409 ≈ 62,000",
    "tape diagram: whole 62,000, parts 25,000, 18,000 and p",
    "25,000 + 18,000 = 43,000, in a column",
    "62,000 − 43,000 = 19,000, in a column, 1 ten thousand renamed as 10 thousands",
    "about 19,000"])
W("M1 L16 PS 1b", "take_away_many", kind="solved", x=62409, ys=[25196, 18023], solution=[
    "tape diagram: whole 62,409, parts 25,196, 18,023 and p"] + column_sum([25196, 18023]) +
    column_difference(62409, 43219))
W("M1 L16 PS 2a", "total_with_mores_estimate", kind="solved", a=241752, ds=[113916], others=[], u=100000, solution=[
    "241,752 ≈ 200,000",
    "113,916 ≈ 100,000",
    "the first amount about 200,000; the second about 200,000 + 100,000 = 300,000",
    "200,000 + 300,000 = 500,000, in a column",
    "about 500,000"])
W("M1 L16 PS 2b", "total_with_mores", kind="solved", a=241752, ds=[113916], others=[], solution=[
    "tape diagram: a tape of 241,752; a second tape of 241,752 and 113,916 more; a bracket g beside both"] +
    column_sum([241752, 113916]) + column_sum([355668, 241752]))
W("M1 L16 PS 2c", "total_with_mores_estimate", kind="solved", a=241752, ds=[113916], others=[], u=10000, solution=[
    "240,000 + (240,000 + 110,000) = 590,000",
    "590,000 is very close to 597,420"])
W("M1 L16 PS 3a", "take_away_many_estimate", kind="solved", x=86456, ys=[24901, 7997], u=1000,
  note="the problem says to round each value and names no unit; the solution rounds to the nearest thousand", solution=[
    "86,456 ≈ 86,000",
    "24,901 ≈ 25,000",
    "7,997 ≈ 8,000",
    "25,000 + 8,000 = 33,000, in a column",
    "86,000 − 33,000 = 53,000, in a column",
    "about 53,000"])
W("M1 L16 PS 3b", "take_away_many", kind="solved", x=86456, ys=[24901, 7997], solution=[
    "tape diagram: whole 86,456, parts 24,901, 7,997 and m"] + column_sum([24901, 7997]) +
    column_difference(86456, 32898))

# ------------------------------------------------------------------ Lesson 17 (TE pp. 244-253)
W("M1 L17 AP", "take_away_many", kind="solved", x=12674, ys=[1802, 888], solution=[
    "tape diagram: whole 12,674, parts 1,802, 888 and f"] + column_sum([1802, 888]) + column_difference(12674, 2690) + [
    "12,674 ≈ 13,000",
    "2,690 ≈ 3,000",
    "13,000 − 3,000 = 10,000",
    "9,984 is near the estimate 10,000"])
W("M1 L17 CD P1", "compare_difference", a=32587, b=18749, solution=[
    "tape diagram: a tape of 32,587; a shorter tape of 18,749, the difference marked M"] + column_difference(32587, 18749))
W("M1 L17 CD P2", "compare_difference", a=388547, b=97853, solution=[
    "tape diagram: a short tape of 97,853; a longer tape of 388,547, the difference marked ?"] + column_difference(388547, 97853))
W("M1 L17 CD P3", "pair_total_compare", t=5201, a=2038, solution=[
    "tape diagram: a tape of 2,038; a longer tape made of 2,038 and m; a bracket 5,201 beside both"] +
    column_difference(5201, 2038) + column_difference(3163, 2038))
W("M1 L17 CD P4", "cut_then_times_compare", L=240, c=60, k=2, solution=[
    "tape diagram: a tape of 240 with 60 marked at its end; a second tape half as long as what is left, the difference to 240 marked ?",
    "240 − 60 = 180",
    "180 ÷ 2 = 90",
    "240 − 90 = 150"])
W("M1 L17 PS 1", "compare_difference", kind="solved", a=32587, b=18749, solution=[
    "tape diagram: whole 32,587, parts 18,749 and m"] + column_difference(32587, 18749))
W("M1 L17 PS 2", "compare_difference", kind="solved", a=388547, b=97853, solution=[
    "tape diagram: whole 388,547, parts 97,853 and p"] + column_difference(388547, 97853))
W("M1 L17 PS 3", "pair_total_compare", kind="solved", t=5201, a=2038, solution=[
    "tape diagram: a tape of 2,038; a longer tape made of 2,038 and m; a bracket 5,201 beside both"] +
    column_difference(5201, 2038) + column_difference(3163, 2038))
W("M1 L17 PS 4", "cut_then_times_compare", kind="solved", L=240, c=60, k=2, solution=[
    "tape diagram: a tape of 240 with 60 marked at its end; a second tape half as long as what is left, the difference marked L"] +
    column_difference(240, 60) + ["180 ÷ 2 = 90"] + column_difference(240, 90))

# ------------------------------------------------------------------ Lesson 18 (TE pp. 254-264)
W("M1 L18 AP", "pair_total_compare", kind="solved", t=30436, a=16009, solution=[
    "tape diagram: a tape of 16,009; a shorter tape, the difference marked ?; a bracket 30,436 beside both"] +
    column_difference(30436, 16009) + column_difference(16009, 14427))
W("M1 L18 CD P1", "relation_total", amounts={"A": 11650, "B": ["A", -4950], "C": ["B", -3500]}, solution=[
    "tape diagram: a tape of 11,650; a second shorter by 4,950; a third shorter than the second by 3,500; a bracket ? beside all three"] +
    column_difference(11650, 4950) + column_difference(6700, 3500) + column_sum([11650, 6700, 3200]) + [
    "reasonable: 11,650 rounds to 12 thousands; 12 thousands − 5 thousands = 7 thousands; about 4 thousands more; 12 + 7 + 4 = 23 thousands"])
W("M1 L18 CD P2", "relation_total", amounts={"A": 12789, "B": 9324, "C": ["B", 1078], "D": ["A", 999]}, solution=[
    "tape diagram: tapes of 12,789 and 9,324; a tape of 9,324 and 1,078 more; a tape of 12,789 and 999 more; a bracket ? beside all four"] +
    column_sum([9324, 1078]) + column_sum([12789, 999]) + column_sum([12789, 9324, 10402, 13788]) + [
    "reasonable: 2 units of about 13 thousands make 26 thousands; 2 units of about 9 thousands make 18 thousands; 26 + 18 = 44 thousands, and about 2 thousands more make 46 thousands"])
W("M1 L18 CD P3", "relation_total", amounts={"A": 10345, "B": ["A", -1096], "C": ["A", 2000], "D": ["A", -2000]}, solution=[
    "tape diagram: a tape of 10,345; a second shorter by 1,096; a third longer by 2,000; a fourth shorter by 2,000; a bracket ? beside all four",
    "2,000 more and 2,000 fewer make the third and fourth together two units of 10,345"] +
    column_sum([10345, 10345, 10345]) + column_difference(10345, 1096) + column_sum([31035, 9249]) + [
    "reasonable: about 3 ten thousands and 9 thousands make 39 thousands"])
W("M1 L18 PS 1", "relation_total", kind="solved", amounts={"A": 11650, "B": ["A", -4950], "C": ["B", -3500]}, solution=[
    "tape diagram: a tape of 11,650; a second shorter by 4,950; a third shorter than the second by 3,500; a bracket m beside all three"] +
    column_difference(11650, 4950) + column_difference(6700, 3500) + column_sum([11650, 6700, 3200]))
W("M1 L18 PS 2", "relation_total", kind="solved", amounts={"A": 12789, "B": 9324, "C": ["B", 1078], "D": ["A", 999]}, solution=[
    "tape diagram: tapes of 12,789 and 9,324; a tape of 9,324 and 1,078 more; a tape of 12,789 and 999 more"] +
    column_sum([9324, 1078]) + column_sum([12789, 999]) + column_sum([12789, 9324, 10402, 13788]))
W("M1 L18 PS 3", "relation_total", kind="solved", amounts={"A": 10345, "B": ["A", -1096], "C": ["A", 2000], "D": ["A", -2000]}, solution=[
    "tape diagram: a tape of 10,345; a second shorter by 1,096; a third longer by 2,000; a fourth shorter by 2,000; a bracket ? beside all four"] +
    column_difference(10345, 1096) + column_sum([10345, 2000]) + column_difference(10345, 2000) + column_sum([10345, 9249, 12345, 8345]))

# ------------------------------------------------------------------ Lesson 19 (TE pp. 265-275)
W("M1 L19 AP", "take_away_many", kind="solved", x=508, ys=[189, 161], solution=[
    "tape diagram: whole 508, parts 189, 161 and M"] +
    column_sum([189, 161]) + column_difference(508, 350))
W("M1 L19 PS 1", "take_away_many", kind="solved", x=7104, ys=[4295, 982], solution=[
    "tape diagram: whole 7,104, parts 4,295, 982 and A"] +
    column_sum([4295, 982]) + column_difference(7104, 5277))
W("M1 L19 PS 2", "total_with_mores", kind="solved", a=215554, ds=[90457], others=[], solution=[
    "tape diagram: a tape of 215,554; a second tape of 215,554 and 90,457 more; a bracket m beside both"] +
    column_sum([215554, 90457]) + column_sum([306011, 215554]))
W("M1 L19 PS 3", "relation_total", kind="solved", amounts={"A": 8200, "B": ["A", -3500], "C": ["A", 2010]}, solution=[
    "tape diagram: a tape of 8,200; a second shorter by 3,500; a third longer by 2,010; a bracket ? beside all three"] +
    column_difference(8200, 3500) + column_sum([8200, 2010]) + column_sum([10210, 8200, 4700]))
W("M1 L19 PS 4", "take_away_many", kind="solved", x=26854, ys=[17729, 3731], solution=[
    "tape diagram: whole 26,854, parts 17,729, 3,731 and A"] +
    column_sum([17729, 3731]) + column_difference(26854, 21460))

# ------------------------------------------------------------------ End-of-Module Assessment (TE pp. 276-283)
W("M1 EMA 1", "digit_values_compare", kind="solved", n=771548, d=7, solution=[
    "the 7 in the hundred thousands place is ten times the value of the 7 in the ten thousands place",
    "10 × 70,000 = 700,000",
    "chart labelled hundred thousands to ones: 7 7 1 5 4 8 in the top row; below it each digit's value on its own row: "
    "7 0 0 0 0 0, 7 0 0 0 0, 1 0 0 0, 5 0 0, 4 0, 8; the first two rows boxed"])
W("M1 EMA 2a", "forms_compare", kind="solved", a={"units": {1000: 234, 10000: 7}}, b={"standard": 241000},
  solution=column_sum([234000, 70000]) + [
    "304,000 > 241,000, so 234 thousands + 7 ten thousands > 241,000"])
W("M1 EMA 2b", "forms_compare", kind="solved", a={"difference": [{"units": {100000: 4}}, {"units": {1000: 2}}]},
  b={"standard": 200000}, solution=column_difference(400000, 2000) + [
    "398,000 > 200,000, so 4 hundred thousands − 2 thousands > 200,000"])
W("M1 EMA 2c", "forms_compare", kind="solved", a={"units": {1000000: 1}},
  b={"sum": [{"units": {100000: 4}}, {"units": {100000: 6}}]}, solution=column_sum([400000, 600000]) + [
    "1 million = 4 hundred thousands + 6 hundred thousands"])
W("M1 EMA 2d", "forms_compare", kind="solved", a={"difference": [{"units": {1000: 709}}, {"units": {100000: 1}}]},
  b={"units": {1000: 708}}, solution=column_difference(709000, 100000) + [
    "609,000 < 708,000, so 709 thousands − 1 hundred thousand < 708 thousands"])
W("M1 EMA 3a", "relation_total", kind="solved", amounts={"A": 242628, "B": ["A", 376865], "C": ["B", -496804]}, solution=[
    "tape diagram: a tape of 242,628; a second tape as long and 376,865 more; a third tape 496,804 shorter than the second; "
    "a bracket ? beside all three"] +
    column_sum([242628, 376865]) + column_difference(619493, 496804) + column_sum([242628, 619493, 122689]))
W("M1 EMA 3b", "rounded_difference", kind="solved", a=619493, b=496804, u=100000,
  note="a is the second amount found in part a, and part a found a − b = 122,689", solution=[
    "619,493 rounded to the nearest hundred thousand is 600,000",
    "496,804 is about 500,000",
    "600,000 − 500,000 = 100,000",
    "122,689 rounded to the nearest hundred thousand is 100,000, so 122,689 is reasonable"])
for name, n, words, terms in [
        ("619,493", 619493, "six hundred nineteen thousand, four hundred ninety-three", "600,000 + 10,000 + 9,000 + 400 + 90 + 3"),
        ("242,628", 242628, "two hundred forty-two thousand, six hundred twenty-eight", "200,000 + 40,000 + 2,000 + 600 + 20 + 8"),
        ("122,689", 122689, "one hundred twenty-two thousand, six hundred eighty-nine", "100,000 + 20,000 + 2,000 + 600 + 80 + 9")]:
    note = {} if n == 242628 else {"note": "n is an amount found in part a"}
    W(f"M1 EMA 3c {name} words", "number_words", kind="solved", n=n, solution=[words], **note)
    W(f"M1 EMA 3c {name} expanded", "expanded", kind="solved", n=n, solution=[terms], **note)
W("M1 EMA 3d", "whole_compare", kind="solved", a=242628, b=122689, note="b is the third amount found in part a", solution=[
    "242,628 > 122,689"])
W("M1 EMA 3e", "estimate_quotient", kind="solved", a=242628, b=24286, solution=[
    "242,628 can be rounded to 240,000",
    "24,286 can be rounded to 24,000",
    "240 thousands is ten times as large as 24 thousands",
    "chart labelled hundred thousands to ones: 2 4 0 0 0 in the top row; 2 4 0 0 0 0 below it, an arrow from each of the 2 and the 4 one place to the left"])
