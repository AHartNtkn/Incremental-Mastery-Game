"""Units, gates and routes for the 4th-grade slice (hand traces, v1, 2026-11-25).

The procedure is note 15 §§7.13-7.15 (edges are containment in execution),
as run on Euclid Book I in content/euclid-book1/. Declarations and judgment
calls are in README.md and LOG.md. build.py turns this file into dag.json.

Vocabulary
  unit   a step type the player commits (one registry production). Each
         unit has exactly one node: the gate where it is the one new unit.
  node   a gate problem class = one lesson. A node either introduces one
         new unit (`claim`), or teaches only a combination of earlier
         nodes (`claim` None, a composition node; allowed when the gate's
         scored claim is that combination, note 15 §7.15 item 1).
  item   one family of gate problems (a generator). A gate is a set of
         items; it certifies the union over items of the calls common to
         all of that item's routes (§7.15 item 2). Every instance a
         generator can draw must have the item's routes: the generator's
         constraints are what guarantee it (checked when the item is
         realized in interfaces/src/grade4/).
  route  the commits of one admitted solution, as unit ids in order.
         ("call", NODE, [subroute]) marks a call of a composition node,
         whose subroute must be one of NODE's admitted routes, minus the
         setup units the caller has already done (NODE's `setup`).

Holes are compact: a commit whose value needs another unit's result lists
that unit's commit just before it (e.g. a column product needs a fact).
That is the call tree of brainstorm 07 written flat.

Nothing here is taken from the simulator's toy graph or from a textbook
order; the toy graph is only compared against in the report.
"""

# --------------------------------------------------------------- base
# Declared base (§7.15 item 6): performed by the player, never taught or
# tracked, never automated by an interface. The 4th-grade slice's floor is
# grade 3: everything below is assumed fluent.
BASE = {
    "op.gesture":  "operate the interface: drag, drop, tap, type a digit",
    "op.read":     "read a numeral, a fraction or a mixed number as written",
    "op.addsub100": "add or subtract two whole numbers within 100 (grade 2 fluency), incl. single-digit facts",
    "op.cmp1000":  "compare two whole numbers below 1000",
    "op.halve":    "halve or double a whole number below 200",
}

# --------------------------------------------------------------- units
# role: execute | infer | recognize | choose (no menus are posed in this
# slice, so no choose or recognize units arise; see LOG.md item 6).
U = lambda role, topic, title, caption: dict(role=role, topic=topic, title=title, caption=caption)
UNITS = {
    "pv.place":    U("execute", "place_value", "Place value chart", "put each digit of a whole number in its column of the place-value chart"),
    "pv.compare":  U("infer", "place_value", "Compare big numbers", "from two numbers aligned in the chart, state <, > or = by the first column where they differ"),
    "rnd.round":   U("execute", "rounding", "Rounding", "write a number rounded to a given place"),
    "add.col":     U("execute", "add_multi", "Column addition", "write the ones digit of a column's total (digits plus any carry)"),
    "add.carry":   U("execute", "add_multi", "Carrying", "when a column's total is 10 or more, carry its tens digit to the next column"),
    "sub.col":     U("execute", "sub_multi", "Column subtraction", "write the difference of a column (top digit minus bottom digit)"),
    "sub.borrow":  U("execute", "sub_multi", "Borrowing", "when a top digit is too small, take one from the next column (across zeros too) and add ten"),
    "mul.fact":    U("execute", "mult_facts", "Times tables", "a single-digit product, 0-10 by 0-10"),
    "div.fact":    U("execute", "div_facts", "Division facts", "an exact quotient within the 10 by 10 table"),
    "mul.ten":     U("execute", "mult_1digit", "Times tens and hundreds", "multiply a one-digit number by 10, 100, 1000 or a multiple of them (6 x 300)"),
    "mul.col":     U("execute", "mult_1digit", "Column multiplication", "write the ones digit of a column's product plus any carry, multiplying by a one-digit number"),
    "mul.2d":      U("execute", "mult_2digit", "Two-digit multiplier", "start the tens row one place left (placeholder zero) and multiply by the tens digit, then add the rows"),
    "div.quot":    U("execute", "div_remainder", "How many times it fits", "the largest whole number q with d x q not more than n (n < 100, d one digit)"),
    "div.rem":     U("execute", "div_remainder", "Remainders", "the remainder n - d x q once q is chosen"),
    "div.long":    U("execute", "long_division", "Long division", "bring down the next digit and continue (quotient digits placed above their columns, 0 where it does not fit)"),
    "fac.pairs":   U("execute", "factors", "Factor pairs", "list every factor pair of a whole number up to 100, in order, and stop when the pairs meet"),
    "frac.equiv":  U("execute", "equiv_fractions", "Equivalent fractions", "rewrite a fraction with a given denominator by scaling top and bottom by the same number"),
    "frac.compare": U("infer", "compare_frac", "Comparing fractions", "compare two fractions with different denominators by rewriting to a common one"),
    "frac.add_like": U("execute", "add_frac_like", "Adding fractions", "add two fractions with the same denominator"),
    "frac.sub_like": U("execute", "add_frac_like", "Subtracting fractions", "subtract two fractions with the same denominator"),
    "mix.split":   U("execute", "mixed_numbers", "Improper to mixed", "write an improper fraction as a mixed number (quotient whole, remainder over the denominator)"),
    "mix.join":    U("execute", "mixed_numbers", "Mixed to improper", "write a mixed number as an improper fraction"),
    "mix.combine": U("execute", "mixed_numbers", "Adding mixed numbers", "add or subtract mixed numbers with like denominators, wholes and fractions separately"),
    "mix.rename":  U("execute", "mixed_numbers", "Renaming mixed numbers", "rename a mixed number by taking one whole into the fraction (3 1/4 = 2 5/4) so the fraction part can be subtracted"),
    "frac.times_whole": U("execute", "frac_times_whole", "Fraction times whole", "multiply a fraction by a whole number"),
    "dec.write":   U("execute", "decimals", "Tenths and hundredths", "write a fraction or mixed number with denominator 10 or 100 as a decimal in the chart"),
    "dec.place":   U("execute", "decimals", "Decimal chart", "put each digit of a decimal (to hundredths) in its column, aligned by the decimal point"),
    "geo.area":    U("execute", "area_perimeter", "Area", "area of a rectangle from its side lengths, in square units"),
    "geo.perim":   U("execute", "area_perimeter", "Perimeter", "perimeter of a rectangle from its side lengths"),
    "geo.side":    U("execute", "area_perimeter", "Missing side", "a rectangle's missing side from its area and the other side"),
    "ang.measure": U("execute", "angles", "Measuring angles", "measure an angle with the protractor (centre, baseline, which scale)"),
    "ang.draw":    U("execute", "angles", "Drawing angles", "draw an angle of a given measure with the protractor"),
    "ang.add":     U("execute", "angles", "Adding angles", "find an unknown angle from a whole angle and its other part (angles add)"),
    "unit.factor": U("execute", "unit_conversion", "Unit sizes", "how many of the smaller unit make one of the larger (1 km = 1000 m, 1 h = 60 min)"),
    "unit.convert": U("execute", "unit_conversion", "Converting units", "convert a whole number of a larger unit into the smaller unit"),
}

# --------------------------------------------------------------- formats
# One interface per format (a domain kit widget). Every result is a player
# commit; the interface never computes a step that is a unit.
FORMATS = {
    "place":        "place-value chart: drag each number in by its first digit",
    "compare":      "place-value chart with two rows, then a sign slot",
    "round":        "place-value chart, then type the rounded number",
    "add":          "column sheet: operands arrive in a line; set them up, then fill answer digits (carries are scratch marks)",
    "sub":          "column sheet for subtraction (borrow marks are scratch)",
    "mul":          "column sheet for multiplication; a two-digit multiplier adds a tens row and a sum row",
    "fact":         "single answer card (facts, times tens, quotient, quotient and remainder)",
    "longdiv":      "long-division frame: quotient digit over each column, remainders, bring-downs",
    "chain":        "multiplication sheet whose product goes into a long-division frame",
    "equiv":        "fraction with a blank numerator over a given denominator",
    "frac_compare": "pick a common denominator, rewrite, then a sign slot",
    "frac_op":      "numerator and denominator slots for a sum, difference or whole-number product",
    "dec_add":      "tenths plus hundredths, answer in hundredths",
    "mixed":        "mixed-number slots (whole, numerator, denominator), with a renaming row where needed",
    "dec_write":    "type the decimal for a fraction or mixed number over 10 or 100",
    "dec_place":    "place-value chart with tenths and hundredths: drag each decimal in by its first digit",
    "dec_compare":  "decimal chart with two rows, then a sign slot",
    "factor_list":  "list of factor pairs in order, then mark it complete",
    "rect":         "rectangle with labelled sides (no grid lines)",
    "protractor":   "draggable protractor and rays",
    "convert":      "two-column conversion table",
}

# --------------------------------------------------------------- gates
def G(topic, title, claim, fmt, items, setup=(), target=None):
    return dict(topic=topic, title=title, claim=claim, format=fmt, items=items, setup=list(setup), target=target)

def I(params, example, routes):
    return dict(params=params, example=example, routes=routes)

P2 = ["pv.place", "pv.place"]                         # set up two operands in the chart
NODES = {
    # place value
    "pv.place": G("place_value", "Place value chart", "pv.place", "chart", {
        "main": I({"numbers": 3, "digits": [[4, 6], [2, 3], [4, 5]], "interior_zero": "at least one"},
                  {"prompt": "Put 40,702, 815 and 3,096 in the chart.", "answer": "first digits in ten-thousands, hundreds, thousands"},
                  {"r1": ["pv.place"]})}),
    "pv.compare": G("place_value", "Compare big numbers", "pv.compare", "chart", {
        "main": I({"digits": [4, 6], "first_difference": "not the leading column, or unequal lengths"},
                  {"prompt": "Compare 52,318 and 52,381.", "answer": "<"},
                  {"r1": P2 + ["pv.compare"]})}),
    "rnd.round": G("rounding", "Rounding", "rnd.round", "chart", {
        "main": I({"digits": [4, 6], "place": ["ten", "hundred", "thousand"], "no_cascade": True},
                  {"prompt": "Round 47,362 to the nearest hundred.", "answer": "47,400"},
                  {"r1": ["pv.place", "rnd.round"]})}),
    # addition and subtraction
    "add.col": G("add_multi", "Column addition", "add.col", "column", {
        "main": I({"digits": [3, 5], "carries": 0},
                  {"prompt": "3,421 + 2,356", "answer": "5,777"},
                  {"r1": P2 + ["add.col"]})}, setup=P2),
    "add.carry": G("add_multi", "Carrying", "add.carry", "column", {
        "main": I({"digits": [3, 5], "carries": [1, 3]},
                  {"prompt": "4,386 + 2,795", "answer": "7,181"},
                  {"r1": P2 + ["add.col", "add.carry"]})}, setup=P2, target="4.NBT.4 add"),
    "sub.col": G("sub_multi", "Column subtraction", "sub.col", "column", {
        "main": I({"digits": [3, 5], "borrows": 0},
                  {"prompt": "7,869 - 3,425", "answer": "4,444"},
                  {"r1": P2 + ["sub.col"]})}, setup=P2),
    "sub.borrow": G("sub_multi", "Borrowing", "sub.borrow", "column", {
        "main": I({"digits": [3, 5], "borrows": [1, 3], "across_zero": "sometimes (distraction field)"},
                  {"prompt": "6,042 - 2,718", "answer": "3,324"},
                  {"r1": P2 + ["sub.col", "sub.borrow"]})}, setup=P2, target="4.NBT.4 subtract"),
    # facts
    "mul.fact": G("mult_facts", "Times tables", "mul.fact", "fact", {
        "main": I({"a": [0, 10], "b": [0, 10]}, {"prompt": "7 x 8", "answer": "56"}, {"r1": ["mul.fact"]})}),
    "div.fact": G("div_facts", "Division facts", "div.fact", "fact", {
        "main": I({"divisor": [1, 10], "quotient": [0, 10]}, {"prompt": "56 / 7", "answer": "8"}, {"r1": ["div.fact"]})}),
    # multiplication
    "mul.ten": G("mult_1digit", "Times tens and hundreds", "mul.ten", "fact", {
        "main": I({"digit": [2, 9], "multiplier": "d x 10^k, d 1-9, k 1-3"},
                  {"prompt": "6 x 300", "answer": "1,800"},
                  {"r1": ["mul.fact", "mul.ten"]})}),
    "mul.col": G("mult_1digit", "Column multiplication", "mul.col", "column", {
        "main": I({"digits": [2, 4], "multiplier": [2, 9], "carries": 0},
                  {"prompt": "2,312 x 3", "answer": "6,936"},
                  {"r1": P2 + ["mul.fact", "mul.col"]})}, setup=P2),
    "mul.1d": G("mult_1digit", "Multiply by one digit", None, "column", {
        "main": I({"digits": [2, 4], "multiplier": [2, 9], "carries": [1, 4]},
                  {"prompt": "4,327 x 6", "answer": "25,962"},
                  {"r1": P2 + ["mul.fact", "mul.col", "add.carry"]})}, setup=P2, target="4.NBT.5 by one digit"),
    "mul.2d": G("mult_2digit", "Two-digit multiplier", "mul.2d", "column", {
        "main": I({"a": [11, 99], "b": [11, 99], "carries": 0},
                  {"prompt": "21 x 13", "answer": "273"},
                  {"r1": P2 + ["mul.fact", "mul.col", "mul.2d", "mul.fact", "mul.col", "add.col"]})}, setup=P2),
    "mul.2d_full": G("mult_2digit", "Multiply two-digit numbers", None, "column", {
        "main": I({"a": [11, 99], "b": [11, 99], "row_carries": "each row at least 1", "sum_carries": [1, 3]},
                  {"prompt": "47 x 36", "answer": "1,692"},
                  {"r1": P2 + [("call", "mul.1d", ["mul.fact", "mul.col", "add.carry"]), "mul.2d",
                               ("call", "mul.1d", ["mul.fact", "mul.col", "add.carry"]),
                               ("call", "add.carry", ["add.col", "add.carry"])]})}, setup=P2, target="4.NBT.5 two digits"),
    # division
    "div.quot": G("div_remainder", "How many times it fits", "div.quot", "fact", {
        "main": I({"n": [10, 99], "d": [2, 9], "remainder": "nonzero"},
                  {"prompt": "How many 6s fit in 47?", "answer": "7"},
                  {"r1": ["mul.fact", "div.quot"]})}),
    "div.rem": G("div_remainder", "Remainders", "div.rem", "fact", {
        "main": I({"n": [10, 99], "d": [2, 9], "remainder": "nonzero"},
                  {"prompt": "47 / 6 = _ r _", "answer": "7 r 5"},
                  {"r1": ["mul.fact", "div.quot", "mul.fact", "div.rem"]})}, target="4.NBT.6 one step"),
    "div.long": G("long_division", "Long division", "div.long", "longdiv", {
        "main": I({"dividend_digits": [3, 4], "divisor": [2, 9], "remainder": "any", "zero_in_quotient": "sometimes"},
                  {"prompt": "1,344 / 9", "answer": "149 r 3"},
                  {"r1": ["pv.place", "mul.fact", "div.quot", "mul.fact", "div.rem", "div.long"]})}, setup=["pv.place"], target="4.NBT.6"),
    # factors
    "fac.pairs": G("factors", "Factor pairs", "fac.pairs", "factor_list", {
        "main": I({"n": [12, 100], "nontrivial_pairs_in_table": ">= 2"},
                  {"prompt": "List every factor pair of 24.", "answer": "1x24, 2x12, 3x8, 4x6"},
                  {"r1": ["div.fact", "fac.pairs"]})}, target="4.OA.4"),
    # fractions
    "frac.equiv": G("equiv_fractions", "Equivalent fractions", "frac.equiv", "fraction", {
        "up": I({"den": [2, 12], "target_den": "multiple of den, <= 100"},
                {"prompt": "3/4 = _/12", "answer": "9"}, {"r1": ["div.fact", "mul.fact", "frac.equiv"]}),
        "down": I({"den": [4, 100], "target_den": "divisor of den"},
                  {"prompt": "18/24 = _/4", "answer": "3"}, {"r1": ["div.fact", "div.fact", "frac.equiv"]})}, target="4.NF.1"),
    "frac.compare": G("compare_frac", "Comparing fractions", "frac.compare", "fraction", {
        "main": I({"dens": "2,3,4,5,6,8,10,12,100; unequal", "unequal_values": True},
                  {"prompt": "Compare 3/4 and 5/8.", "answer": "3/4 > 5/8 (6/8 > 5/8)"},
                  {"r1": ["div.fact", "mul.fact", "frac.equiv", "frac.compare"]})}, target="4.NF.2"),
    "frac.add_like": G("add_frac_like", "Adding fractions", "frac.add_like", "fraction", {
        "main": I({"den": [2, 12], "sum": "< 1"}, {"prompt": "3/8 + 4/8", "answer": "7/8"}, {"r1": ["frac.add_like"]})}),
    "frac.sub_like": G("add_frac_like", "Subtracting fractions", "frac.sub_like", "fraction", {
        "main": I({"den": [2, 12]}, {"prompt": "7/10 - 3/10", "answer": "4/10"}, {"r1": ["frac.sub_like"]})}),
    "mix.split": G("mixed_numbers", "Improper to mixed", "mix.split", "mixed", {
        "main": I({"den": [2, 9], "numerator": "not a multiple of den, < 10 x den"},
                  {"prompt": "11/4 as a mixed number", "answer": "2 3/4"},
                  {"r1": ["mul.fact", "div.quot", "mul.fact", "div.rem", "mix.split"]})}),
    "mix.join": G("mixed_numbers", "Mixed to improper", "mix.join", "mixed", {
        "main": I({"den": [2, 10], "whole": [1, 9]}, {"prompt": "2 3/4 as a fraction", "answer": "11/4"},
                  {"r1": ["mul.fact", "mix.join"]})}),
    "mix.combine": G("mixed_numbers", "Adding mixed numbers", "mix.combine", "mixed", {
        "add": I({"den": [2, 12], "fraction_sum": "< 1"}, {"prompt": "2 1/5 + 1 3/5", "answer": "3 4/5"},
                 {"r1": ["frac.add_like", "mix.combine"]}),
        "sub": I({"den": [2, 12], "no_renaming": True}, {"prompt": "4 5/8 - 1 2/8", "answer": "3 3/8"},
                 {"r1": ["frac.sub_like", "mix.combine"]})}),
    "mix.regroup": G("mixed_numbers", "Adding mixed numbers with regrouping", None, "mixed", {
        "main": I({"den": [2, 9], "fraction_sum": "> 1, not a whole"}, {"prompt": "2 3/4 + 1 2/4", "answer": "4 1/4"},
                  {"r1": ["frac.add_like", ("call", "mix.split", ["mul.fact", "div.quot", "mul.fact", "div.rem", "mix.split"]), "mix.combine"]})},
        target="4.NF.3c add"),
    "mix.rename": G("mixed_numbers", "Renaming mixed numbers", "mix.rename", "mixed", {
        "main": I({"den": [2, 12], "needs_renaming": True}, {"prompt": "3 1/4 - 1 3/4", "answer": "1 2/4"},
                  {"r1": ["mix.rename", "frac.sub_like", "mix.combine"]})}, target="4.NF.3c subtract"),
    "frac.times_whole": G("frac_times_whole", "Fraction times whole", "frac.times_whole", "fraction", {
        "main": I({"whole": [2, 9], "den": [2, 12], "num": "< den"}, {"prompt": "3 x 2/5", "answer": "6/5"},
                  {"r1": ["mul.fact", "frac.times_whole"]})}, target="4.NF.4"),
    # decimals
    "dec.write": G("decimals", "Tenths and hundredths", "dec.write", "dec_chart", {
        "main": I({"den": [10, 100], "whole": [0, 99]}, {"prompt": "Write 3 7/100 as a decimal.", "answer": "3.07"},
                  {"r1": ["dec.write"]})}, target="4.NF.6"),
    "dec.place": G("decimals", "Decimal chart", "dec.place", "dec_chart", {
        "main": I({"numbers": 3, "whole_digits": [0, 2], "decimals": [1, 2]}, {"prompt": "Put 30.4, 0.07, 5.62 in the chart.", "answer": "first digits in tens, hundredths, ones"},
                  {"r1": ["dec.place"]})}),
    "dec.add": G("decimals", "Adding tenths and hundredths", None, "fraction", {
        "main": I({"tenths": [1, 9], "hundredths": [1, 99]}, {"prompt": "3/10 + 4/100 = _/100", "answer": "34"},
                  {"r1": ["div.fact", "mul.fact", "frac.equiv", "frac.add_like"]})}, target="4.NF.5"),
    "dec.compare": G("compare_dec", "Comparing decimals", None, "dec_chart", {
        "main": I({"decimals": [1, 2], "different_lengths": "sometimes"}, {"prompt": "Compare 0.4 and 0.38.", "answer": ">"},
                  {"r1": ["dec.place", "dec.place", "pv.compare"]})}, target="4.NF.7"),
    # measurement and geometry
    "geo.area": G("area_perimeter", "Area", "geo.area", "rect", {
        "main": I({"sides": [2, 10]}, {"prompt": "A 7 m by 8 m rectangle: area?", "answer": "56 m^2"},
                  {"r1": ["mul.fact", "geo.area"]})}, target="4.MD.3 area"),
    "geo.perim": G("area_perimeter", "Perimeter", "geo.perim", "rect", {
        "main": I({"sides": [2, 25]}, {"prompt": "A 12 m by 9 m rectangle: perimeter?", "answer": "42 m"},
                  {"r1": ["geo.perim"]})}, target="4.MD.3 perimeter"),
    "geo.side": G("area_perimeter", "Missing side", "geo.side", "rect", {
        "main": I({"area": "product of two sides 2-10"}, {"prompt": "Area 48 m^2, width 6 m: length?", "answer": "8 m"},
                  {"r1": ["div.fact", "geo.side"]})}),
    "ang.measure": G("angles", "Measuring angles", "ang.measure", "protractor", {
        "main": I({"degrees": [10, 170], "rotation": "any", "inner_scale_trap": True}, {"prompt": "Measure the angle.", "answer": "65 deg"},
                  {"r1": ["ang.measure"]})}, target="4.MD.6 measure"),
    "ang.draw": G("angles", "Drawing angles", "ang.draw", "protractor", {
        "main": I({"degrees": [10, 170]}, {"prompt": "Draw a 125 degree angle on ray BA.", "answer": "ray at 125 deg"},
                  {"r1": ["ang.draw"]})}, target="4.MD.6 draw"),
    "ang.add": G("angles", "Adding angles", "ang.add", "protractor", {
        "main": I({"whole": [20, 99], "part": "labelled"}, {"prompt": "Angle ABC is 90 deg, ABD is 35 deg. Angle DBC?", "answer": "55 deg"},
                  {"r1": ["ang.add"]})}, target="4.MD.7"),
    "unit.factor": G("unit_conversion", "Unit sizes", "unit.factor", "convert", {
        "main": I({"pairs": "km-m, m-cm, kg-g, L-mL, h-min, min-s", "asked": 3}, {"prompt": "1 km = _ m; 1 h = _ min; 1 L = _ mL", "answer": "1,000; 60; 1,000"},
                  {"r1": ["unit.factor"]})}),
    "unit.convert": G("unit_conversion", "Converting units", "unit.convert", "convert", {
        "main": I({"pairs": "km-m, m-cm, kg-g, L-mL, h-min, min-s", "count": [2, 9]}, {"prompt": "7 h = _ min", "answer": "420"},
                  {"r1": ["unit.factor", "mul.fact", "mul.ten", "unit.convert"]})}, target="4.MD.1"),
    # multi-step (the toy graph's word_problems, renamed per brainstorm 05)
    "ms.chain": G("multi_step", "Two-step calculations", None, "column", {
        "main": I({"a": [11, 99], "b": [11, 99], "divisor": [2, 9], "carries": "as mul.2d_full; quotient digits >= 3"},
                  {"prompt": "(34 x 26) / 7", "answer": "126 r 2"},
                  {"r1": P2 + [("call", "mul.2d_full", ["mul.fact", "mul.col", "add.carry", "mul.2d", "mul.fact", "mul.col", "add.carry", "add.col", "add.carry"]),
                               ("call", "div.long", ["pv.place", "mul.fact", "div.quot", "mul.fact", "div.rem", "div.long"])]})},
        setup=P2, target="4.OA.3 (bare)"),
}

# The simulator's toy graph (sim/mastery_sim.py), for comparison only.
TOY = {
    'place_value': [], 'rounding': ['place_value'], 'add_multi': ['place_value'], 'sub_multi': ['add_multi'],
    'mult_facts': [], 'mult_1digit': ['mult_facts', 'add_multi'], 'mult_2digit': ['mult_1digit'],
    'div_facts': ['mult_facts'], 'div_remainder': ['div_facts', 'sub_multi'], 'long_division': ['div_remainder', 'mult_1digit'],
    'factors': ['mult_facts', 'div_facts'], 'equiv_fractions': ['factors'], 'compare_frac': ['equiv_fractions'],
    'add_frac_like': ['equiv_fractions', 'add_multi'], 'mixed_numbers': ['add_frac_like', 'div_remainder'],
    'frac_times_whole': ['add_frac_like', 'mult_1digit'], 'decimals': ['equiv_fractions', 'place_value'],
    'compare_dec': ['decimals'], 'word_problems': ['mult_2digit', 'long_division'], 'area_perimeter': ['mult_1digit'],
    'angles': ['add_multi'], 'unit_conversion': ['mult_1digit', 'decimals'],
}
TOPIC_ALIAS = {"multi_step": "word_problems"}

# The interface (widget) each node's gate uses, as realized in interfaces/src/grade4/.
WIDGET = {
    "pv.place": "place", "pv.compare": "compare", "rnd.round": "round", "add.col": "add", "add.carry": "add",
    "sub.col": "sub", "sub.borrow": "sub", "mul.fact": "fact", "div.fact": "fact", "mul.ten": "fact",
    "mul.col": "mul", "mul.1d": "mul", "mul.2d": "mul", "mul.2d_full": "mul", "div.quot": "fact", "div.rem": "fact",
    "div.long": "longdiv", "fac.pairs": "factor_list", "frac.equiv": "equiv", "frac.compare": "frac_compare",
    "frac.add_like": "frac_op", "frac.sub_like": "frac_op", "mix.split": "mixed", "mix.join": "mixed",
    "mix.combine": "mixed", "mix.regroup": "mixed", "mix.rename": "mixed", "frac.times_whole": "frac_op",
    "dec.write": "dec_write", "dec.place": "dec_place", "dec.add": "dec_add", "dec.compare": "dec_compare",
    "geo.area": "rect", "geo.perim": "rect", "geo.side": "rect", "ang.measure": "protractor", "ang.draw": "protractor",
    "ang.add": "protractor", "unit.factor": "convert", "unit.convert": "convert", "ms.chain": "chain",
}
for _q, _w in WIDGET.items():
    assert _w in FORMATS, _w
    NODES[_q]["format"] = _w
assert set(WIDGET) == set(NODES)
