"""Every form a collected problem takes: what it gives and what it asks for, in our own words (P step 1).

A form is the thing the source's problem poses, with the source's story and answer format left out (P "A source's
story is presentation"): it names the givens by what they are (numbers, fractions, shapes, number lines, relations)
and says what is asked. Two problems have the same form when one becomes the other by changing only the values of
its givens (P "Find skills by solving problems"). Each entry: id -> (givens, asks).

Pictures are given as what is drawn: a shaded model {wholes, parts, shaded} is `wholes` equal shapes, each cut into
`parts` equal parts, with `shaded` parts shaded in all; a number line {ticks, labels, point} has `ticks` evenly
spaced marks numbered from 0, the marks in `labels` labelled, and a point at mark `point` (or `points`).
"""
FORMS = {}


def form(fid, givens, asks):
    assert fid not in FORMS, fid
    FORMS[fid] = (givens, asks)


# ------------------------------------------------------------- whole-number operations
form("sum", "a, b", "a + b")
form("sum_many", "a list of whole numbers", "their sum")
form("difference", "a, b (a ≥ b)", "a − b")
form("product", "a, b", "a × b")
form("quotient", "a, b (b divides a)", "a ÷ b")
form("quotient_remainder", "a, b", "the whole-number quotient of a ÷ b and the remainder")

# ------------------------------------------------------------- factors and multiples
form("rect_area", "a rectangle drawn as r rows of c unit squares", "its area in square units")
form("rect_from_product", "a product a × b and a grid", "a rectangle on the grid whose area the product gives (a by b)")
form("multiple_of", "a whole number k, and a bound `above` (0 if none)", "a multiple of k greater than `above`")
form("non_multiple_of", "a whole number k", "a whole number that is not a multiple of k")
form("multiples_upto", "a whole number k and a limit n", "every multiple of k from k up to n")
form("count_multiples_upto", "a whole number k and a limit n", "how many multiples of k there are from 1 to n")
form("divides_test", "whole numbers k and n", "whether k is a factor of n (n is a multiple of k)")
form("divides_among", "a whole number k and a list of whole numbers", "the numbers in the list that are multiples of k")
form("which_divide", "a whole number n and a list of whole numbers", "the numbers in the list that are factors of n, and for each, n divided by it")
form("factor_of", "a whole number n", "a factor of n other than 1 and n, or say there is none")
form("factor_pairs", "a whole number n", "every factor pair of n")
form("factor_pair_count", "a whole number n", "how many factor pairs n has")
form("factors", "a whole number n", "every factor of n")
form("factor_count", "a whole number n", "how many factors n has")
form("prime_test", "a whole number n > 1", "whether n is prime or composite")
form("numbers_with_factor_count", "a limit n and a count c", "every whole number from 1 to n with exactly c factors")
form("most_factors_upto", "a limit n", "the numbers from 1 to n with the most factors")
form("odd_factor_count_upto", "a limit n", "every whole number from 1 to n with an odd number of factors")
form("common_multiple", "whole numbers a and b", "the least whole number that is a multiple of both")
form("packages_needed", "a package size k and a needed count n", "the least number of packages holding at least n")

# ------------------------------------------------------------- fractions: models, number lines, equivalence, comparing
form("frac_model_read", "a shaded model", "the fraction the shaded parts show, each whole being 1")
form("frac_model_make", "a fraction n/d", "a model of it: wholes cut into d equal parts, n of them shaded")
form("frac_model_names", "a shaded model", "two or more fractions the shaded parts show")
form("frac_compare", "fractions x and y", "which is greater (or that they are equal)")
form("nl_label_ticks", "a number line", "the number at every mark")
form("nl_read", "a number line with a point", "the number at the point")
form("nl_names", "a number line with a point", "two or more fractions the point shows")
form("nl_locate", "a number line and a number x", "the mark (or place between marks) where x lies")
form("nl_choose_line", "number lines from 0 to 1, each cut into its own number of equal parts, and a fraction 1/d", "a line on which 1/d can be marked by cutting each part equally")
form("equiv_any", "a fraction x", "a different fraction equal to x")
form("equiv_many", "a fraction x and a count k", "k different fractions equal to x")
form("equiv_test", "fractions x and y", "whether x = y")
form("equiv_with_denominator", "a fraction x and a denominator d", "the fraction with denominator d equal to x, or that there is none")
form("frac_vs_benchmark", "a fraction x and a benchmark b (1/2 or 1)", "whether x is less than, equal to or greater than b")
form("frac_distance_to", "a fraction x and a benchmark b", "how far x is from b")
form("equiv_scale", "a fraction x and a whole number k", "the fraction made by multiplying x's numerator and denominator by k")
form("equiv_reduce", "a fraction x and a common factor k of its numerator and denominator", "the fraction made by dividing x's numerator and denominator by k")
form("equiv_among", "a fraction x and a list of fractions", "the fractions in the list equal to x")
form("common_denominator_pair", "fractions x and y", "a pair of fractions equal to x and y with one denominator")
form("frac_greatest", "a list of fractions", "the greatest of them")
form("frac_order", "a list of fractions", "the list from least to greatest")
form("frac_among_range", "a list of fractions and a range: below b, between b1 and b2, or at least b", "the fractions in the list in that range")
form("frac_meeting_clues", "a list of fractions and clues, each 'less than y' or 'greater than y'", "the fraction in the list that meets every clue")
form("compare_with_conversion", "a quantity x in unit A, a quantity y in unit B, and how many B make one A", "which quantity is greater")
form("nl_vs_benchmark", "a number line with a point, and a benchmark b", "whether the point's number is less than, equal to or greater than b")
form("nl_distance_to", "a number line with a point, and a benchmark b", "how far the point's number is from b")
form("nl_between_marks", "a number line with a point between two marks", "a fraction the point could show (between the two marks' numbers, nearer the one it is nearer)")
form("frac_meeting_conditions", "conditions on a fraction (equal to y; numerator greater than m; k a factor of the numerator; a and b a factor pair of the numerator)", "the fraction")
form("equiv_pairs", "denominators d1 and d2 (d1 a factor of d2) and a count k", "k pairs of equal fractions, one with each denominator")
form("frac_between", "fractions x and y", "a fraction between them")

# ------------------------------------------------------------- equal groups; fractions times whole numbers; adding and subtracting fractions
form("groups_total", "k equal groups, each of size x (a whole number or fraction)", "how much in all")
form("groups_of_groups_total", "a groups, each of b equal groups, each of size x", "how much in all")
form("groups_count", "a total t and a group size x", "how many groups of x make t")
form("whole_times_frac", "an expression k × x, k whole, x a fraction", "its value as a fraction")
form("whole_whole_frac", "an expression a × b × x, a and b whole, x a fraction", "its value as a fraction")
form("times_model_make", "an expression k × x", "a model of k groups of x")
form("as_whole_times_unit", "a fraction n/d", "n/d written as a whole number times a unit fraction")
form("frac_as_whole_times", "a fraction n/d", "n/d written as a whole number times a fraction other than a unit fraction (or several ways)")
form("times_missing_frac", "an equation k × ? = n/d", "the fraction ?")
form("times_missing_whole", "an equation ? × x = n/d", "the whole number ?")
form("expr_compare", "two expressions in fractions and whole numbers (sums, differences, products)", "whether they are equal")
form("count_unit_in", "an amount x and a unit fraction u", "how many u make x")
form("make_with_units", "an amount x and a list of unit amounts (each may be used any number of times, or a list of which must each be used)", "a number of each unit that together make x (or every such combination)")
form("frac_as_sum", "a fraction n/d and a count k of addends", "k fractions with denominator d that add to n/d")
form("to_mixed", "a fraction n/d more than 1", "n/d as a whole number and a fraction (a mixed number)")
form("frac_sum", "fractions, mixed numbers or whole numbers (two or more)", "their sum")
form("frac_difference", "fractions, mixed numbers or whole numbers x and y, x ≥ y", "x − y")
form("take_away", "an amount x and an amount y taken away from it", "how much is left")
form("nl_jump_size", "a number line with a jump from one marked number to another", "how far the jump goes, and which way")
form("missing_part", "a whole amount and one of its two parts", "the other part")
form("compare_difference", "amounts a and b", "how much more a is than b")
form("frac_missing_addend", "an equation with one addend unknown: ? + b = s or a + ? = s, in fractions or mixed numbers", "the unknown addend")
form("expr_value", "an expression in whole numbers and fractions with + and ×", "its value")
form("line_plot_make", "a list of measurements", "a line plot of them")
form("data_mode", "a list of measurements (or a line plot)", "the most common measurement")
form("data_range", "a list of measurements (or a line plot)", "the difference between the greatest and least")
form("data_min_max", "a list of measurements (or a line plot), and which (least or greatest)", "that measurement")
form("data_count_at", "a list of measurements (or a line plot) and a value v", "how many measurements equal v")
form("data_precision", "a list of measurements (or a line plot)", "the finest unit they are measured to (whole, 1/2, 1/4 or 1/8)")
form("data_trim_range", "a list of measurements, a least count k and a greatest range r", "which measurements to remove so at least k remain within a range of r")
form("line_plot_missing", "a table of named measurements and a line plot showing some of them", "which measurements the plot leaves out")
form("change_start", "an end amount and how much it grew", "the start amount")
form("change_end", "a start amount and how much it grew", "the end amount")
form("off_by", "a recorded amount and how far off it is", "the amounts it could really be")
form("sum_vs", "amounts (two or more) and a limit", "whether their total is less than, equal to or more than the limit")
form("collections_compare", "two collections, each a list of (count, size) pairs", "which collection's total size is greater")
form("collections_total_vs", "a list of (count, size) pairs and a limit", "whether the total size is more than the limit")
form("times_model_read", "a model of k equal groups of a fraction", "the value it shows")
form("collections_total", "a list of (count, size) pairs", "the total size")
form("subset_sum", "a list of sizes, a count k and a total t", "k of the sizes that add to t")
form("count_combinations", "an amount x and a list of unit amounts", "how many different combinations of the units make x")
