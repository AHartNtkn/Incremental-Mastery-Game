"""Eureka Math grade 4, Module 6: Decimal Fractions (Teacher Edition, 2015). See __init__.py for how each problem
is written."""
from forms import form
from eureka4 import make


def NL(ticks, labels, point=None):
    """A number line: `ticks` evenly spaced marks numbered from 0, the marks in `labels` labelled (forms.py)."""
    d = {"ticks": ticks, "labels": {str(k): v for k, v in labels.items()}}
    if point is not None:
        d["point"] = point
    return d


W = make(6)

form("dec_sum", "two or more numbers, at least one written as a decimal, the others as decimals, fractions or "
     "mixed numbers", "their sum")
form("dec_expanded", "a number with tenths or hundredths, given as counts of place-value units (such as 4 tens "
     "2 ones 6 tenths), a decimal or a mixed number", "its expanded form, each term a digit times its unit, with the "
     "units written as fractions, as decimals, or both ways")
form("compose_units", "a count c of a place-value unit u (such as 16 hundredths)",
     "the same amount as a count of the next larger unit and a count of u less than 10 (such as 1 tenth 6 hundredths)")
form("measure_least", "amounts of the same kind in different units", "the least")
form("digit_places_compare", "a number and two of its places holding the same digit",
     "in which of the two places the digit has the greater value")
form("counts_units_in", "counts of place-value units (such as 2 ones 4 tenths) and a smaller unit u",
     "how many u they make")
form("dec_units_in", "a decimal x and a unit u (tenths or hundredths)", "how many u make x")
form("mixed_units_in", "a mixed number x and a unit u (tenths or hundredths)", "how many u make x")
form("dec_greater_among", "a decimal x and a list of decimals", "the decimals in the list greater than x")
form("fits_under", "an amount a, a limit L and a list of amounts", "the amounts in the list that can be added to a "
     "without going over L")
form("num_compare_forms", "two numbers written in different forms (decimal, fraction, mixed number or counts of "
     "place-value units)", "which is greater (or that they are equal)")
form("part_plus_more", "an amount a and an amount d: a second amount is d more than a",
     "the two amounts together")
form("chain_more_total", "an amount a and amounts d1, d2: b is d1 more than a, and c is d2 more than b",
     "a + b + c")
form("coins_value_cents", "counts of coins (pennies, dimes, quarters)", "their total value in cents")
form("money_as_dollars", "counts of coins (pennies, dimes, quarters)",
     "their total value as a fraction of a dollar and as a decimal number of dollars")
form("money_sum", "two amounts of money, each given as counts of dollars and coins",
     "their total in dollars, as a decimal or as a fraction of a dollar")
form("money_missing_part", "an amount of money, and a second, smaller amount given as counts of dollars and coins",
     "how much more the first is than the second, as a decimal number of dollars")
form("money_short_of", "amounts of money, each given as counts of dollars and coins, and a price",
     "whether together they make the price, and if not how much more is needed")
form("equalize_transfer", "two amounts a and b, a greater than b",
     "how much a must pass to b for the two to be equal")
form("compare_with_more", "an amount a and an amount d: a second amount is d more than a",
     "a and the second amount compared with >, < or =")
form("same_decimal_more", "a decimal x, and that x of one whole is more than x of another",
     "how that can be")
form("sum_in_units", "amounts, each given as counts of place-value units, and a list of units",
     "their total as counts of those units")
form("mixed_to_fraction", "a mixed number", "it written as a fraction with the same denominator")

# ------------------------------------------------------------------ Lesson 1 (TE pp. 13-25)
W("M6 L1 CD A1 8 tenths", "to_decimal", x="8/10", solution=[
    "tape diagram of 1 cut into 10 equal parts, each 1/10; a number line from 0 to 1 marked in tenths below it",
    "the marks labelled 0.1, 0.2, ..., 0.9, 1.0 counting on by tenths",
    "8 tenths: 8/10 = 0.8"])
W("M6 L1 CD A1 2 tenths", "to_decimal", x="2/10", solution=[
    "2 tenths: 2/10 = 0.2"])
W("M6 L1 CD A1 2 and 8 tenths", "frac_sum", xs=["2/10", "8/10"], solution=[
    "0.2 + 0.8 = 1"])
W("M6 L1 CD A2 4 tenths", "missing_part", whole=1, part="0.4", solution=[
    "a strip of 1 cut into 10 equal parts, 4 of them shaded",
    "0.4 + 0.6 = 1"])
W("M6 L1 CD A2 9 tenths", "missing_part", whole=1, part="0.9", solution=[
    "a strip of 1 cut into 10 equal parts, 9 of them shaded",
    "0.9 + 0.1 = 1"])
W("M6 L1 CD A3 9/10", "missing_part", whole=1, part="9/10", solution=[
    "a line of 1 cm has 10 equal parts of 1/10 cm: 1 = 10/10",
    "a line of 9/10 cm drawn below it: 9/10 = 0.9",
    "9/10 + 1/10 = 1",
    "0.9 + 0.1 = 1"])
W("M6 L1 CD A3 8/10", "missing_part", whole=1, part="8/10", solution=[
    "a line of 8/10 cm drawn: 8/10 = 0.8",
    "8/10 + 2/10 = 1",
    "0.8 + 0.2 = 1"])

# ------------------------------------------------------------------ Lesson 2 (TE pp. 26-38)
W("M6 L2 AP", "dec_sum", kind="solved", xs=["0.5", "8/10"], solution=[
    "tape diagram: two parts, 5/10 and 8/10, the whole marked ?",
    "0.5 = 5/10",
    "5/10 + 8/10 = 13/10 = 1 3/10",
    "1 3/10"])
W("M6 L2 CD P1", "from_unit_counts", counts={"1": 2, "0.1": 6}, solution=[
    "a line of 2 cm drawn, then extended by 6/10 cm",
    "2 + 6/10 = 2 6/10",
    "2 + 0.6 = 2.6"])
W("M6 L2 CD P2 tenths", "mixed_to_fraction", x="2 6/10", solution=[
    "1 is 10 tenths, so 2 is 20 tenths",
    "2 and 6 tenths is 26 tenths",
    "20/10 + 6/10 = 26/10"])
W("M6 L2 CD P2 decimal", "to_decimal", x="2 6/10", solution=[
    "number bond: 2 6/10 is 2 and 6/10",
    "area model: wholes cut into tenths; 2 wholes shaded, then 6 tenths of the next",
    "2 6/10 = 2 + 6/10",
    "2 + 0.6 = 2.6",
    "number bond: 2.6 is 2 and 0.6"])
W("M6 L2 CD P2 3 2/10", "to_decimal", x="3 2/10", solution=[
    "area model: 3 wholes shaded, then 2 tenths of the next",
    "3 2/10 = 3 + 0.2 = 3.2"])
W("M6 L2 CD P2 to 4", "missing_part", whole=4, part="3 2/10", solution=[
    "area model: 3 wholes and 2 tenths of the fourth shaded",
    "8 tenths of the fourth whole are unshaded",
    "2 tenths + 8 tenths = 10 tenths = 1 whole",
    "8 tenths: 8/10 = 0.8"])
W("M6 L2 PS 2a", "from_unit_counts", kind="solved", counts={"1": 2, "0.1": 6}, solution=[
    "area model: 5 wholes cut into tenths; 2 wholes and 6 tenths of the third shaded",
    "2 6/10 = 2 + 6/10 = 2 + 0.6 = 2.6"])
W("M6 L2 PS 2b", "from_unit_counts", kind="solved", counts={"1": 4, "0.1": 2}, solution=[
    "area model: 5 wholes cut into tenths; 4 wholes and 2 tenths of the fifth shaded",
    "4 2/10 = 4 + 2/10 = 4 + 0.2 = 4.2"])
W("M6 L2 PS 2c", "to_decimal", kind="solved", x="3 4/10", solution=[
    "area model: 5 wholes cut into tenths; 3 wholes and 4 tenths of the fourth shaded",
    "3 4/10 = 3 + 4/10 = 3 + 0.4 = 3.4"])
W("M6 L2 PS 2d", "to_decimal", kind="solved", x="2 5/10", solution=[
    "area model: 5 wholes cut into tenths; 2 wholes and 5 tenths of the third shaded",
    "2 5/10 = 2 + 5/10 = 2 + 0.5 = 2.5"])
W("M6 L2 PS 2d to 5", "missing_part", kind="solved", whole=5, part="2 5/10", solution=[
    "area model: 5 wholes cut into tenths; 2 wholes and 5 tenths of the third shaded",
    "unshaded: 5 tenths of the third whole, and the fourth and fifth wholes",
    "2 ones 5 tenths"])
W("M6 L2 PS 2e", "to_decimal", kind="solved", x="37/10", solution=[
    "number bond: 37/10 is 30/10 and 7/10",
    "area model: 5 wholes cut into tenths; 3 wholes and 7 tenths of the fourth shaded",
    "37/10 = 3 7/10 = 3 + 7/10 = 3 + 0.7 = 3.7"])
W("M6 L2 PS 2e to 5", "missing_part", kind="solved", whole=5, part="37/10", solution=[
    "area model: 5 wholes cut into tenths; 3 wholes and 7 tenths of the fourth shaded",
    "unshaded: 3 tenths of the fourth whole, and the fifth whole",
    "1 one 3 tenths"])

# ------------------------------------------------------------------ Lesson 3 (TE pp. 39-56)
W("M6 L3 AP A", "take_away_many", kind="solved", x=2, ys=["4/10", "5/10", "5/10"], solution=[
    "tape diagram: a whole of 2 in four parts, 4/10, 5/10, 5/10 and the unknown",
    "4/10 + 5/10 + 5/10 = 1 4/10, the 5/10 and 5/10 making 1",
    "2 − 1 4/10 = 6/10, with 2 decomposed as 1 10/10"])
W("M6 L3 AP B", "take_away_many", kind="solved", x=2, ys=["4/10", "5/10", "5/10"], solution=[
    "tape diagram: a whole of 2 in four parts, 4/10, 5/10, 5/10 and the unknown",
    "5/10 + 5/10 = 1",
    "1 4/10, counting on 6/10, reaches 2",
    "6/10"])
W("M6 L3 CD P1", "from_unit_counts", counts={"0.1": 21}, solution=[
    "21 tenth disks laid out in five-groups",
    "two groups of 10 tenths, each traded for 1 one",
    "2 ones and 1 tenth",
    "2.1"])
W("M6 L3 CD P2", "dec_expanded", counts={"10": 4, "1": 2, "0.1": 6}, solution=[
    "4 tens disks: 4 × 10 = 40",
    "2 ones disks: (4 × 10) + (2 × 1) = 42",
    "6 tenth disks, each 1/10: 6 × 1/10",
    "(4 × 10) + (2 × 1) + (6 × 1/10) = 42 6/10",
    "1/10 is 0.1: (4 × 10) + (2 × 1) + (6 × 0.1) = 42.6"])
for row, counts, frac, dec in [
        ("a", {"1": 4, "0.1": 1}, "(4 × 1) + (1 × 1/10) = 4 1/10", "(4 × 1) + (1 × 0.1) = 4.1"),
        ("b", {"10": 3, "1": 2, "0.1": 5}, "(3 × 10) + (2 × 1) + (5 × 1/10) = 32 5/10",
         "(3 × 10) + (2 × 1) + (5 × 0.1) = 32.5"),
        ("c", {"10": 4, "0.1": 7}, "(4 × 10) + (7 × 1/10) = 40 7/10", "(4 × 10) + (7 × 0.1) = 40.7"),
        ("d", {"10": 9, "0.1": 9}, "(9 × 10) + (9 × 1/10) = 90 9/10", "(9 × 10) + (9 × 0.1) = 90.9")]:
    W(f"M6 L3 CD P3 {row}", "dec_expanded", counts=counts, solution=[frac, dec])
W("M6 L3 CD P3 a to 5", "missing_part", whole=5, part="4.1", solution=[
    "4.1 plotted on a number line from 4 to 5 marked in tenths",
    "10 tenths make 1; 1 tenth and 9 tenths make 10 tenths",
    "9/10 = 0.9"])
W("M6 L3 PS 1a", "from_unit_counts", kind="solved", counts={"0.1": 28}, solution=[
    "28 tenth disks; two groups of 10 tenths circled",
    "drawn again as 2 ones and 8 tenths",
    "2.8"])
W("M6 L3 PS 1b", "from_unit_counts", kind="solved", counts={"0.1": 33}, solution=[
    "33 tenth disks; three groups of 10 tenths circled",
    "drawn again as 3 ones and 3 tenths",
    "3.3"])
for item, counts, frac, dec in [
        ("2b", {"10": 1, "1": 7, "0.1": 5}, "(1 × 10) + (7 × 1) + (5 × 1/10) = 17 5/10",
         "(1 × 10) + (7 × 1) + (5 × 0.1) = 17.5"),
        ("2c", {"10": 2, "1": 3, "0.1": 2}, "(2 × 10) + (3 × 1) + (2 × 1/10) = 23 2/10",
         "(2 × 10) + (3 × 1) + (2 × 0.1) = 23.2"),
        ("2d", {"10": 7, "1": 4, "0.1": 7}, "(7 × 10) + (4 × 1) + (7 × 1/10) = 74 7/10",
         "(7 × 10) + (4 × 1) + (7 × 0.1) = 74.7")]:
    t, o, d = counts["10"], counts["1"], counts["0.1"]
    lines = [f"disks drawn: {t} in the tens, {o} in the ones, {d} in the tenths", frac, dec]
    if item == "2c" or item == "2d":
        lines = [lines[0], dec, frac]
    W(f"M6 L3 PS {item}", "dec_expanded", kind="solved", counts=counts, solution=lines)

# ------------------------------------------------------------------ Lesson 4 (TE pp. 57-70)
W("M6 L4 AP a A", "missing_part", kind="solved", whole=2, part="1 2/10", solution=[
    "number line from 0 to 2, the part from 1 to 2 marked in tenths",
    "a jump of 1 2/10 from 0, then a jump of 8/10 from 1 2/10 to 2",
    "1 2/10 + 8/10 = 2",
    "8/10 or 0.8"])
W("M6 L4 AP b A", "convert", kind="solved", q="8/10", unit="m", to="cm", note="q is the result of part a",
  solution=[
    "number line from 0 to 1 m marked in tenths, labelled in meters above and centimeters below",
    "0/10 m at 0 cm, 5/10 m at 50 cm, 8/10 m at 80 cm, 1 m at 100 cm",
    "80 cm"])
W("M6 L4 AP a B", "missing_part", kind="solved", whole=2, part="1 2/10", solution=[
    "tape diagram: a whole of 2 in two parts, 1 2/10 and ?",
    "2 − 1 2/10 = 8/10, with 2 decomposed as 1 10/10",
    "8/10 or 0.8"])
W("M6 L4 AP b B", "convert", kind="solved", q="8/10", unit="m", to="cm", note="q is the result of part a",
  solution=[
    "1/10 m = 10 cm",
    "8/10 m = 80 cm"])
W("M6 L4 CD P1 1 cm", "convert_up", q=1, unit="cm", to="m", solution=[
    "1 m = 100 cm",
    "1 cm is 1 of the 100 equal parts of 1 m: 1/100 m",
    "1/100 m written as a decimal: 0.01 m"])
W("M6 L4 CD P1 3/100", "to_decimal", x="3/100", solution=[
    "1/100 = 0.01",
    "3/100 = 0.03"])
W("M6 L4 CD P1 1/10", "equiv_with_denominator", x="1/10", d=100, solution=[
    "a 1 m strip cut into 10 equal parts; 1/10 m shaded",
    "1/10 m = 10 cm, and each cm is 1/100 m",
    "1/10 = 10/100",
    "0.1 = 0.10",
    "the shaded tenth cut into 10 equal parts, each 1/100 m, 1 cm long"])
W("M6 L4 CD P2", "frac_sum", xs=["2/10", "5/100"], solution=[
    "tape diagram of 1 in tenths; 2 tenths shaded",
    "the next tenth cut into 10 equal parts, and 5 of them shaded: 5/100",
    "each shaded tenth is 10/100; the two tenths are 20/100",
    "20/100 + 5/100 = 25/100",
    "25/100 = 0.25",
    "number bond: 0.25 is 2/10 and 5/100",
    "2/10 + 5/100 = 25/100, since 2/10 = 10/100 + 10/100"])

# ------------------------------------------------------------------ Lesson 5 (TE pp. 71-84)
W("M6 L5 AP A", "square_side_from_perimeter", kind="solved", p="0.48 m", to="cm", solution=[
    "tape diagram: 0.48 m cut into 4 equal parts, one part s",
    "0.48 m = 48 cm",
    "48 cm ÷ 4 = 12 cm",
    "s = 12 cm"])
W("M6 L5 AP B", "square_side_from_perimeter", kind="solved", p="0.48 m", to="cm", solution=[
    "tape diagram: 0.48 m cut into 4 equal parts, one part s",
    "number bond: 0.48 is 4/10 and 8/100",
    "4/10 is 1/10 + 1/10 + 1/10 + 1/10; 8/100 is 2/100 + 2/100 + 2/100 + 2/100",
    "one part: 1/10 + 2/100 = 10/100 + 2/100 = 12/100",
    "s = 12/100 m, or 12 cm"])
W("M6 L5 CD P1 10/100", "equiv_with_denominator", x="10/100", d=10, solution=[
    "area models of 1: one cut into 10 columns with 1 column shaded, one cut into 100 squares with 10 squares shaded",
    "the same amount is shaded: 1/10 = 10/100",
    "0.1 = 0.10",
    "10/100 = (10 ÷ 10)/(100 ÷ 10) = 1/10"])
W("M6 L5 CD P1 30/100", "equiv_with_denominator", x="30/100", d=10, solution=[
    "area models of 1: 3 of 10 columns shaded, and 30 of 100 squares shaded",
    "3/10 = 30/100; 0.3 = 0.30",
    "30/100 = (30 ÷ 10)/(100 ÷ 10) = 3/10"])
W("M6 L5 CD P1 3/10", "equiv_with_denominator", x="3/10", d=100, solution=[
    "3/10 = (3 × 10)/(10 × 10) = 30/100"])
W("M6 L5 CD P2", "frac_model_make", n=25, d=100, solution=[
    "area model of 1 cut into 10 columns, each column cut into 10 by horizontal lines: hundredths",
    "10 hundredths in each column: 2 columns shaded, 10/100, 20/100",
    "5 hundredths more shaded in the third column",
    "2 tenths and half of another tenth are shaded: 25 hundredths"])
W("M6 L5 CD P3", "compose_units", c=16, u="hundredths", solution=[
    "16 hundredth disks",
    "10 hundredths circled and traded for 1 tenth, since 1/10 = 10/100",
    "1 tenth and 6 hundredths",
    "number bond: 0.16 is 1/10 and 6/100"])
W("M6 L5 CD P4 5/100", "to_decimal", x="5/100", solution=[
    "5 hundredth disks drawn",
    "5 hundredths",
    "0.05"])
W("M6 L5 CD P4 25/100", "to_decimal", x="25/100", solution=[
    "25/100 drawn as 2 tenth disks and 5 hundredth disks",
    "25 hundredths",
    "0.25"])
W("M6 L5 PS 1a", "equiv_with_denominator", kind="solved", x="3/10", d=100, solution=[
    "(3 × 10)/(10 × 10) = 30/100",
    "area models: 3 of 10 columns shaded; 30 of 100 squares shaded"])
W("M6 L5 PS 1b", "equiv_with_denominator", kind="solved", x="50/100", d=10, solution=[
    "(50 ÷ 10)/(100 ÷ 10) = 5/10",
    "area models: 50 of 100 squares shaded; 5 of 10 columns shaded"])
W("M6 L5 PS 2a", "compose_units", kind="solved", c=37, u="hundredths", solution=[
    "area model of 1 in tenths, cut by horizontal lines into hundredths; 3 columns and 7 more hundredths shaded",
    "37 hundredths = 3 tenths + 7 hundredths"])
W("M6 L5 PS 2b", "compose_units", kind="solved", c=75, u="hundredths", solution=[
    "area model of 1 in tenths, cut by horizontal lines into hundredths; 7 columns and 5 more hundredths shaded",
    "75 hundredths = 7 tenths + 5 hundredths"])
W("M6 L5 PS 3a", "compose_units", kind="solved", c=12, u="hundredths", solution=[
    "12 hundredth disks; 10 of them circled",
    "12 hundredths = 1 tenth + 2 hundredths",
    "number bond: 0.12 is 1/10 and 2/100"])
W("M6 L5 PS 3b", "compose_units", kind="solved", c=27, u="hundredths", solution=[
    "27 hundredth disks; two groups of 10 circled",
    "27 hundredths = 2 tenths + 7 hundredths",
    "number bond: 0.27 is 2/10 and 7/100"])

# ------------------------------------------------------------------ Lesson 6 (TE pp. 85-100)
W("M6 L6 AP a", "measure_least", kind="solved", xs=["54 cm", "69/100 m", "54 m", "0.8 m"], solution=[
    "54 cm = 54/100 m",
    "69/100 m",
    "54 m",
    "0.8 m = 8/10 m = 80/100 m",
    "54/100 m is the least: 54 cm"])
W("M6 L6 AP b", "measure_difference", kind="solved", a="1 km", b="54 m", solution=[
    "1 km = 1,000 m",
    "1,000 − 54, with 1,000 renamed as 9 hundreds 9 tens 10 ones: 946",
    "946 m"])
W("M6 L6 AP c", "compare_difference", kind="solved", a="0.8 m", b="69/100 m", solution=[
    "0.8 m = 8/10 m = 80/100 m",
    "80/100 − 69/100 = 11/100",
    "0.8 m is greater, by 11/100 m"])
W("M6 L6 CD P1", "to_decimal", x="1 22/100", solution=[
    "area models of 1: the first shaded in full, 22 hundredths of the second shaded",
    "1 one and 22 hundredths: 1.22"])
W("M6 L6 CD P2 1.22", "nl_locate", x="1.22", line=NL(31, {0: "0", 10: "1", 20: "2", 30: "3"}), solution=[
    "from 0, a slide of 1 one to 1; 22 hundredths remain",
    "22 hundredths is 2 tenths and 2 hundredths: a slide of 2 tenths to 1.2; 2 hundredths remain",
    "each tenth imagined cut into 10 hundredths: a small slide of 2 hundredths, just past 1.2",
    "the point 1.22"])
W("M6 L6 CD P2 3 46/100", "nl_locate", x="3 46/100", line=NL(31, {0: "3", 10: "4", 20: "5", 30: "6"}), solution=[
    "46/100 = 4/10 + 6/100",
    "from 3, a slide of 4 tenths to 3.4",
    "6 hundredths is 1 hundredth more than 5 hundredths: just past halfway from 3.4 to 3.5",
    "the point 3.46"])
W("M6 L6 CD P3 3 ones 8 hundredths", "from_unit_counts", counts={"1": 3, "0.01": 8}, solution=[
    "3 ones, 0 tenths, 8 hundredths",
    "a 0 holds the tenths place: 3.08"])
W("M6 L6 CD P3 3.8 and 3.80", "dec_equal_test", x="3.8", y="3.80", solution=[
    "3.80 is 3 ones 80 hundredths",
    "80 hundredths is 8 tenths",
    "0.80 = 0.8, so 3.80 = 3.8"])
W("M6 L6 CD P3 2 ones 8 hundredths", "from_unit_counts", counts={"1": 2, "0.01": 8}, solution=[
    "2 8/100",
    "2.08"])
W("M6 L6 CD P3 8 ones 2 hundredths", "from_unit_counts", counts={"1": 8, "0.01": 2}, solution=[
    "8 2/100",
    "8 ones, 0 tenths and 2 hundredths: 8.02"])
W("M6 L6 PS 1a decimal", "to_decimal", kind="solved", x="1 15/100", solution=[
    "area models of 1: the first shaded in full (1.0), 15 hundredths of the second shaded (0.15)",
    "1.15"])
W("M6 L6 PS 1a point", "nl_locate", kind="solved", x="1 15/100", line=NL(31, {0: "0", 10: "1", 20: "2", 30: "3"}),
  solution=[
    "the marks 1.1 and 1.2 labelled",
    "a point between them, labelled 1.15"])
W("M6 L6 PS 1b decimal", "to_decimal", kind="solved", x="2 47/100", solution=[
    "area models of 1: two shaded in full (1.0 each), 47 hundredths of the third shaded (0.47)",
    "2.47"])
W("M6 L6 PS 1b point", "nl_locate", kind="solved", x="2 47/100", line=NL(11, {0: "2", 10: "3"}), solution=[
    "the marks 2.4 and 2.5 labelled",
    "a point between them, labelled 2.47"])
W("M6 L6 PS 2a", "nl_locate", kind="solved", x="2 95/100", line=NL(11, {0: "2", 10: "3"}), solution=[
    "2 95/100 = 2.95",
    "the mark 2.9 labelled",
    "a point between 2.9 and 3"])
W("M6 L6 PS 2b", "nl_locate", kind="solved", x="7 52/100", line=NL(11, {0: "7", 10: "8"}), solution=[
    "7 52/100 = 7.52",
    "the marks 7.5 and 7.6 labelled",
    "a point between 7.5 and 7.6, near 7.5"])

# ------------------------------------------------------------------ Lesson 7 (TE pp. 101-113)
W("M6 L7 CD P2 3s", "digit_places_compare", n="378.73", places=["hundreds", "hundredths"], solution=[
    "the digit in the hundreds place: 3 hundreds; in the hundredths place: 3 hundredths",
    "as numbers the units are 100 and 0.01",
    "100 hundredths make 1 and 100 ones make a hundred: 100 × 100 = 10,000 hundredths in a hundred",
    "the hundreds place"])
W("M6 L7 CD P2 7s", "digit_places_compare", n="378.73", places=["tens", "tenths"], solution=[
    "the digit in the tens place: 7 tens; in the tenths place: 7 tenths",
    "as numbers the units are 10 and 0.1",
    "the tens place"])
W("M6 L7 CD P3", "dec_expanded", x="378.73", solution=[
    "the units from largest to smallest: hundreds, tens, ones, tenths, hundredths; their digits 3, 7, 8, 7, 3",
    "(3 × 100) + (7 × 10) + (8 × 1) + (7 × 1/10) + (3 × 1/100) = 378 73/100",
    "(3 × 100) + (7 × 10) + (8 × 1) + (7 × 0.1) + (3 × 0.01) = 378.73"])
for x, frac, fsum, dec, dsum in [
        ("21.4", "(2 × 10) + (1 × 1) + (4 × 1/10)", "20 + 1 + 4/10", "(2 × 10) + (1 × 1) + (4 × 0.1)", "20 + 1 + 0.4"),
        ("38.09", "(3 × 10) + (8 × 1) + (9 × 1/100)", "30 + 8 + 9/100", "(3 × 10) + (8 × 1) + (9 × 0.01)",
         "30 + 8 + 0.09"),
        ("50.2", "(5 × 10) + (2 × 1/10)", "50 + 2/10", "(5 × 10) + (2 × 0.1)", "50 + 0.2"),
        ("301.07", "(3 × 100) + (1 × 1) + (7 × 1/100)", "300 + 1 + 7/100", "(3 × 100) + (1 × 1) + (7 × 0.01)",
         "300 + 1 + 0.07"),
        ("620.80", "(6 × 100) + (2 × 10) + (8 × 1/10)", "600 + 20 + 8/10", "(6 × 100) + (2 × 10) + (8 × 0.1)",
         "600 + 20 + 0.8"),
        ("800.08", "(8 × 100) + (8 × 1/100)", "800 + 8/100", "(8 × 100) + (8 × 0.01)", "800 + 0.08")]:
    W(f"M6 L7 PS 3 {x}", "dec_expanded", kind="solved", x=x, solution=[
        "fractions: " + frac, fsum, "decimals: " + dec, dsum])

# ------------------------------------------------------------------ Lesson 8 (TE pp. 114-126)
W("M6 L8 AP a", "sum_in_units", kind="solved", amounts=[{"100": 5, "10": 6}, {"10": 58}, {"1": 556}],
  units=["hundreds", "tens", "ones"], solution=[
    "5 hundreds 6 tens: 500 + 60 = 560",
    "58 tens: 58 × 10 = 580",
    "560 + 580 + 556 = 1,696",
    "16 hundreds 9 tens 6 ones"])
W("M6 L8 CD P1 tenths", "counts_units_in", counts={"1": 2, "0.1": 4}, u="tenths", solution=[
    "area models: two wholes cut into tenths shaded in full, 4 tenths of a third shaded",
    "10 tenths + 10 tenths + 4 tenths = 24 tenths",
    "2.4 = 24 tenths"])
W("M6 L8 CD P1 hundredths", "counts_units_in", counts={"1": 2, "0.01": 40}, u="hundredths", solution=[
    "area models: two wholes shaded in full, 40 hundredths of a third shaded",
    "100 hundredths + 100 hundredths + 40 hundredths = 240 hundredths",
    "240 hundredths = 2.4, since 4 tenths = 40 hundredths and 0.4 = 0.40"])
W("M6 L8 CD P2 2 ones", "counts_units_in", counts={"1": 2}, u="tenths", solution=[
    "1 = 10/10",
    "2 = 10/10 + 10/10 = 20/10",
    "2 ones = 20 tenths"])
W("M6 L8 CD P2 2 ones 4 tenths", "counts_units_in", counts={"1": 2, "0.1": 4}, u="tenths", solution=[
    "place value chart: 2 ones disks and 4 tenths disks; each one decomposed into 10 tenths",
    "2 ones = 20/10",
    "20 tenths + 4 tenths = 24 tenths",
    "2 4/10 = 24/10 = 2.4"])
W("M6 L8 CD P2 24 tenths", "counts_units_in", counts={"0.1": 24}, u="hundredths", solution=[
    "1 tenth = 10 hundredths",
    "2 tenths = 20 hundredths",
    "10 times as many hundredths as tenths: 24 tenths = 240 hundredths",
    "240/100 = 2.40 or 2.4"])
W("M6 L8 CD P3 tenths", "dec_units_in", x="3.6", u="tenths", solution=[
    "3 ones = 30 tenths",
    "3.6 = 36 tenths = 36/10"])
W("M6 L8 CD P3 hundredths", "dec_units_in", x="3.6", u="hundredths", solution=[
    "3 ones = 300 hundredths",
    "6 tenths = 60 hundredths",
    "3.6 = 360 hundredths = 360/100"])
W("M6 L8 PS 1", "to_decimal", kind="solved", x="250/100", solution=[
    "area models: two wholes cut into tenths shaded in full, 5 tenths of a third shaded",
    "10 tenths + 10 tenths + 5 tenths = 25 tenths = 2.5",
    "250/100 = 25 tenths = 2 ones 5 tenths = 2.5",
    "25 tenths shaded as 25 bars: 20 bars make 2 ones, and the 5 bars left are 5 tenths"])
for item, counts, u, chart, line in [
        ("2 2 ones", {"1": 2}, "tenths", "2 ones dots, arrows from each to 10 tenths dots", "2 ones = 20 tenths"),
        ("2 2 tenths", {"0.1": 2}, "hundredths", "2 tenths dots, arrows from each to 10 hundredths dots",
         "2 tenths = 20 hundredths"),
        ("2 1 one 3 tenths", {"1": 1, "0.1": 3}, "tenths",
         "1 ones dot and 3 tenths dots, an arrow from the one to 10 more tenths dots", "1 one 3 tenths = 13 tenths"),
        ("2 2 tenths 3 hundredths", {"0.1": 2, "0.01": 3}, "hundredths",
         "2 tenths dots and 3 hundredths dots, arrows from each tenth to 10 more hundredths dots",
         "2 tenths 3 hundredths = 23 hundredths")]:
    W(f"M6 L8 PS {item}", "counts_units_in", kind="solved", counts=counts, u=u,
      solution=["place value chart: " + chart, line])

# ------------------------------------------------------------------ Mid-Module Assessment (TE pp. 127-140)
W("M6 MMA 2a", "equiv_with_denominator", kind="solved", x="3/10", d=100, solution=[
    "area model of 1 cut into 10 columns and by horizontal lines into hundredths; 3 columns shaded",
    "3/10 = 30/100",
    "0.3 = 0.30"])
W("M6 MMA 2b", "equiv_with_denominator", kind="solved", x="1 7/10", d=100, solution=[
    "two area models of 1 cut into hundredths: the first shaded in full, 7 columns of the second shaded",
    "1 7/10 = 1 70/100",
    "1.7 = 1.70"])
W("M6 MMA 4", "compose_units", kind="solved", c=20, u="hundredths", solution=[
    "place value chart: 20 hundredths dots in two circled groups of 10",
    "an arrow from each group to 1 tenths dot: 2 tenths"])
W("M6 MMA 6d", "equiv_with_denominator", kind="solved", x="90/100", d=10, solution=[
    "area model of 1 cut into hundredths with 90 squares shaded",
    "= area model of 1 cut into tenths with 9 columns shaded"])
W("M6 MMA 6e", "equiv_with_denominator", kind="solved", x="90/100", d=10, solution=[
    "90/100 = (90 ÷ 10)/(100 ÷ 10) = 9/10"])
W("M6 MMA 6f", "from_unit_counts", kind="solved", counts={"1": 1, "0.01": 15}, solution=[
    "number line from 1 to 2 marked in tenths; a point just past 1.1, labelled 1.15 and 1 15/100",
    "as a fraction: 1 15/100, one whole and 15 hundredths",
    "as a decimal: 1.15, one whole and 15 hundredths",
    "place value chart: 1 in the ones, 1 in the tenths, 5 in the hundredths"])
W("M6 MMA 6g", "mixed_units_in", kind="solved", x="2 30/100", u="tenths", solution=[
    "area models: two wholes shaded, each 1 = 10/10; 30 hundredths of a third shaded, 30/100 = 3/10",
    "10 tenths in each whole: 2 = 10/10 + 10/10 = 20/10",
    "30/100 = (30 ÷ 10)/(100 ÷ 10) = 3/10",
    "20/10 + 3/10 = 23/10",
    "23 tenths"])

# ------------------------------------------------------------------ Lesson 9 (TE pp. 143-156)
W("M6 L9 AP a", "measure_order", kind="solved", xs=["14 kg 24 g", "14 kg 205 g", "4,720 g"], order="ascending",
  unit="g", solution=[
    "tape diagrams: 14 kg 24 g; 14 kg 205 g; 4,720 g",
    "4,720 g < 14,024 g < 14,205 g"])
W("M6 L9 AP b", "measure_difference", kind="solved", a="14 kg 205 g", b="4,720 g",
  note="a and b are the greatest and least of part a", solution=[
    "14,205 − 4,720, renaming 1 ten thousand 4 thousands as 13 thousands and 2 hundreds 0 tens as "
    "1 hundred 10 tens: 9,485",
    "9,485 g"])
W("M6 L9 CD P1", "dec_compare", x="0.67", y="0.59", solution=[
    "0.67 = 67/100 and 0.59 = 59/100; each shaded on a tape diagram of 1 m",
    "67 cm is longer than 59 cm, so 0.67 m is longer than 0.59 m",
    "on the place value chart: both have 0 ones; 6 tenths is greater than 5 tenths, so the hundredths need not "
    "be compared",
    "0.67 > 0.59"])
W("M6 L9 CD P2 heavier than D", "dec_greater_among", x="0.46", xs=["0.1", "0.65", "0.7"], solution=[
    "0.65 and 0.7 are greater than 0.46",
    "on the place value chart, read left to right: 0.1 has only 1 tenth, less than 4 tenths; 0.65 and 0.7 have "
    "more tenths than 0.46",
    "0.65 and 0.7"])
W("M6 L9 CD P2 B and C", "dec_compare", x="0.65", y="0.7", solution=[
    "7 tenths is more than 6 tenths",
    "7 tenths is 70 hundredths, greater than 65 hundredths",
    "0.65 < 0.7"])
W("M6 L9 CD P3", "dec_order", xs=["0.3", "0.15", "0.29", "0.09"], order="ascending", solution=[
    "on the place value chart, compare the digits in the largest place first: the tenths",
    "0.3 has 3 tenths, more than the others",
    "0.29 next, then 0.15, then 0.09",
    "0.09, 0.15, 0.29, 0.3"])
for item, x, y, rows, res in [
        ("2c avocado", "0.2", "0.12", "0 . 2 and 0 . 1 2", "0.2 > 0.12"),
        ("2c bananas", "0.6", "0.61", "0 . 6 and 0 . 6 1", "0.6 < 0.61"),
        ("3a", "0.9", "0.6", "0 . 9 and 0 . 6", "0.9 > 0.6"),
        ("3b", "0.48", "0.6", "0 . 4 8 and 0 . 6", "0.48 < 0.6"),
        ("3c", "0.3", "0.19", "0 . 3 and 0 . 1 9", "0.3 > 0.19")]:
    W(f"M6 L9 PS {item}", "dec_compare", kind="solved", x=x, y=y, solution=[
        f"place value chart (ones . tenths hundredths): {rows}", res])
W("M6 L9 PS 3d", "dec_order", kind="solved", xs=["0.6", "0.3", "0.9", "0.97", "0.19", "0.48"], order="ascending",
  solution=[
    "place value chart (ones . tenths hundredths): 0 . 6; 0 . 3; 0 . 9; 0 . 9 7; 0 . 1 9; 0 . 4 8",
    "0.19, 0.3, 0.48, 0.6, 0.9, 0.97"])

# ------------------------------------------------------------------ Lesson 10 (TE pp. 157-169)
W("M6 L10 AP", "fits_under", kind="solved", a="0.3", limit=1, xs=["0.8", "0.63"], solution=[
    "tape diagrams of 0.3, 0.8 and 0.63",
    "0.3 + 0.7 = 1: only 0.7 more fits",
    "0.8 > 0.7, so 0.8 goes over 1",
    "0.63 < 0.7, so 0.63 fits",
    "0.63"])
W("M6 L10 CD P1", "dec_compare", x="0.15", y="0.51", solution=[
    "area models of 1 in hundredths: for 0.15, 1 column and half of the next shaded; for 0.51, 5 columns and 1 "
    "square of the next shaded",
    "15 hundredths shaded on the first, 51 hundredths on the second: the second covers more",
    "0.15 < 0.51; 0.51 > 0.15"])
W("M6 L10 CD P2", "dec_compare", x="4.50", y="4.38", solution=[
    "number line from 4.3 to 4.6, with 4.4 and 4.5 labelled",
    "4.50 is plotted at 4.5, since 4.5 = 4.50",
    "4.38 is plotted 8 hundredths past 4.3 (or 2 hundredths before 4.4)",
    "4.5 > 4.38; 4.38 < 4.5",
    "4.5 has more tenths than 4.38: 4 and 5 tenths is 4 and 50 hundredths"])
W("M6 L10 PS 2a", "dec_compare", kind="solved", x="10.03", y="10.3", solution=[
    "number line from 10.0 to 10.3 marked in hundredths: 10.03 plotted 3 marks past 10.0, 10.3 at the end",
    "10.03 < 10.3"])
W("M6 L10 PS 2b", "dec_compare", kind="solved", x="12.68", y="12.8", solution=[
    "number line from 12.6 to 12.9 marked in hundredths: 12.68 plotted 2 marks before 12.7, 12.8 at its label",
    "12.68 < 12.8"])
W("M6 L10 PS 4b", "num_compare_forms", kind="solved", x="1.04", y={"1": 1, "0.1": 4}, solution=[
    "1 one and 4 tenths = 1.4",
    "1.04 < 1.4"])
W("M6 L10 PS 4c", "num_compare_forms", kind="solved", x="6.07", y="6 7/10", solution=[
    "6 7/10 = 6.7",
    "6.07 < 6.7"])
W("M6 L10 PS 4d", "num_compare_forms", kind="solved", x="0.45", y="45/10", solution=[
    "45/10 = 4.5",
    "0.45 < 4.5"])

# ------------------------------------------------------------------ Lesson 11 (TE pp. 169-180)
W("M6 L11 AP", "greatest_least", kind="solved", xs=["2.8", "2.08", "2.25"], which="greatest", solution=[
    "2.08 is the shortest and is left out",
    "tape diagrams: 2.8 and 2.25, the 2.8 tape longer",
    "2.8 is longer than 2.25"])
W("M6 L11 CD P1", "mixed_order", xs=["3 tenths", "0.17", "13 hundredths", "0.2", "34/100", "4/10"],
  order="ascending", solution=[
    "the least is 13 hundredths and the greatest 4 tenths: endpoints 0.1, the tenth before 13 hundredths, and 0.4",
    "number line from 0.1 to 0.4 marked in hundredths; points at 13/100, 17/100, 2/10, 3/10, 34/100, 4/10",
    "the same points labelled as decimals: 0.13, 0.17, 0.2, 0.3, 0.34, 0.4",
    "0.13, 0.17, 0.2, 0.3, 0.34, 0.4"])
W("M6 L11 CD P2", "mixed_order", xs=["18/10", "1.08", "18/100", "1 81/100", "190/100", "1.82"], order="descending",
  solution=[
    "every number renamed in decimal form: 1.8, 1.08, 0.18, 1.81, 1.9, 1.82",
    "compared by place value: first the ones, then the tenths, then the hundredths",
    "1.9 > 1.82 > 1.81 > 1.8 > 1.08 > 0.18"])
W("M6 L11 CD P3", "mixed_order", xs=["8.76", "8 7/10", "880/100", "8.07"], order="descending", solution=[
    "all four written in hundredths: 8 7/10 renamed as 8 and 70 hundredths",
    "880/100, 8.76, 8 7/10, 8.07"])
for item, xs, conv, res in [
        ("2a", ["27/10", "2.07", "27/100", "2 71/100", "227/100", "2.72"], "2.7, 2.07, 0.27, 2.71, 2.27, 2.72",
         "2.72 > 2.71 > 2.7 > 2.27 > 2.07 > 0.27"),
        ("2b", ["12 3/10", "13.2", "134/100", "13.02", "12 20/100"], "12.3, 13.2, 1.34, 13.02, 12.2",
         "13.2 > 13.02 > 12.3 > 12.2 > 1.34"),
        ("2c", ["7 34/100", "7 4/10", "7 3/10", "750/100", "75", "7.2"], "7.34, 7.4, 7.3, 7.5, 75, 7.2",
         "75 > 7.5 > 7.4 > 7.34 > 7.3 > 7.2")]:
    W(f"M6 L11 PS {item}", "mixed_order", kind="solved", xs=xs, order="descending", solution=[
        "the fractions and mixed numbers written as decimals: " + conv, res])
W("M6 L11 PS 3", "greatest_least", kind="solved", xs=["1.64", "1 6/10", "94/100", "1.06"], which="greatest",
  solution=[
    "tape diagrams of 1.64, 1 6/10, 94/100 and 1.06, the 1.64 tape longest",
    "1.64"])
W("M6 L11 PS 4 most", "greatest_least", kind="solved", xs=["2 3/10", "2.14", "2 19/100", "1 1/10"], which="greatest",
  solution=[
    "tape diagrams of 2 3/10, 2.14, 2 19/100 and 1 1/10, the 2 3/10 tape longest",
    "2 3/10"])
W("M6 L11 PS 4 least", "greatest_least", kind="solved", xs=["2 3/10", "2.14", "2 19/100", "1 1/10"], which="least",
  solution=[
    "tape diagrams of 2 3/10, 2.14, 2 19/100 and 1 1/10, the 1 1/10 tape shortest",
    "1 1/10"])

# ------------------------------------------------------------------ Lesson 12 (TE pp. 184-195)
W("M6 L12 AP", "frac_sum", kind="solved", xs=["1 7/8", "1/4"], solution=[
    "tape diagram: the total R in two parts, 1 7/8 and 1/4, the 1/4 cut into 1/8 and 1/8",
    "1/4 = (1 × 2)/(4 × 2) = 2/8",
    "R = 1 7/8 + 1/4, with 1/4 decomposed as 1/8 + 1/8",
    "R = 2 + 1/8",
    "R = 2 1/8"])
W("M6 L12 CD P1", "frac_sum", xs=["3/10", "4/100"], solution=[
    "the units must match: 3 tenths renamed as 30 hundredths, 3/10 = 30/100",
    "area model: 3 tenths shaded, then the area cut into hundredths",
    "3/10 + 4/100 = 30/100 + 4/100 = 34/100",
    "place value chart: 3 tenths dots and 4 hundredths dots; each tenth decomposed into 10 hundredths",
    "34 hundredths"])
W("M6 L12 CD P2", "frac_sum", xs=["3/10", "13/100"], solution=[
    "3/10 = (3 × 10)/(10 × 10) = 30/100",
    "30/100 + 13/100 = 43/100",
    "43/100 = 0.43"])
W("M6 L12 CD P3 6/10 A", "frac_sum", xs=["6/10", "57/100"], solution=[
    "6/10 = 60/100",
    "60/100 is 10/100 and 50/100; 57/100 is 50/100 and 7/100",
    "50/100 + 50/100 = 1; 10/100 + 7/100 = 17/100",
    "60/100 + 57/100 = 1 17/100 = 1.17"])
W("M6 L12 CD P3 6/10 B", "frac_sum", xs=["6/10", "57/100"], solution=[
    "6/10 = 60/100",
    "60/100 + 57/100 = 117/100",
    "117/100 is 100/100 and 17/100",
    "117/100 = 1 17/100 = 1.17"])
W("M6 L12 CD P3 9/10 A", "frac_sum", xs=["9/10", "64/100"], solution=[
    "9/10 = 90/100",
    "number bond: 64/100 is 10/100 and 54/100; 90/100 + 10/100 = 1",
    "90/100 + 64/100 = 1 54/100 = 1.54"])
W("M6 L12 CD P3 9/10 B", "frac_sum", xs=["9/10", "64/100"], solution=[
    "9/10 = 90/100",
    "90/100 + 64/100 = 154/100",
    "154/100 is 100/100 and 54/100",
    "154/100 = 1 54/100 = 1.54"])
for item, counts, chart, res in [
        ("1b", {"0.1": 2, "0.01": 1}, "2 tenths dots and 1 hundredths dot; arrows from each tenth to a circled group of "
         "10 hundredths dots", "2 tenths + 1 hundredth = 21 hundredths"),
        ("1c", {"0.1": 1, "0.01": 12}, "1 tenths dot and 12 hundredths dots; an arrow from the tenth to a circled group "
         "of 10 hundredths dots", "1 tenth + 12 hundredths = 22 hundredths")]:
    W(f"M6 L12 PS {item}", "counts_units_in", kind="solved", counts=counts, u="hundredths",
      solution=["place value chart: " + chart, res])
for item, counts, line in [
        ("2a", {"0.1": 1, "0.01": 3}, "1 tenth + 3 hundredths = 10 hundredths + 3 hundredths = 13 hundredths"),
        ("2b", {"0.1": 5, "0.01": 12}, "5 tenths + 12 hundredths = 50 hundredths + 12 hundredths = 62 hundredths"),
        ("2c", {"0.1": 7, "0.01": 27}, "7 tenths + 27 hundredths = 70 hundredths + 27 hundredths = 97 hundredths"),
        ("2d", {"0.01": 37, "0.1": 7}, "37 hundredths + 7 tenths = 37 hundredths + 70 hundredths = 107 hundredths")]:
    W(f"M6 L12 PS {item}", "counts_units_in", kind="solved", counts=counts, u="hundredths", solution=[line])
for item, xs, lines in [
        ("3a", ["2/10", "8/100"], ["2/10 + 8/100 = 20/100 + 8/100 = 28/100", "= 0.28"]),
        ("3b", ["13/100", "4/10"], ["13/100 + 40/100 = 53/100 = 0.53"]),
        ("3c", ["6/10", "39/100"], ["60/100 + 39/100 = 99/100 = 0.99"]),
        ("3d", ["70/100", "3/10"], ["70/100 + 30/100 = 100/100 = 1"]),
        ("4a", ["9/10", "42/100"], ["90/100 + 42/100, with 42/100 split as 10/100 and 32/100", "= 1 32/100 = 1.32"]),
        ("4b", ["70/100", "5/10"], ["70/100 + 50/100, with 50/100 split as 30/100 and 20/100",
                                    "= 1 20/100 = 1 2/10 = 1.2"]),
        ("4c", ["68/100", "8/10"], ["68/100 + 80/100, with 68/100 split as 20/100 and 48/100", "= 1 48/100 = 1.48"]),
        ("4d", ["7/10", "87/100"], ["70/100 + 87/100, with 87/100 split as 30/100 and 57/100", "= 1 57/100 = 1.57"])]:
    W(f"M6 L12 PS {item}", "frac_sum", kind="solved", xs=xs, solution=lines)
W("M6 L12 PS 5", "frac_sum", kind="solved", xs=["63/100", "4/10"], solution=[
    "tape diagram: the whole ? in two parts, 63/100 and 4/10",
    "63/100 + 4/10 = 63/100 + 40/100 = 103/100",
    "103/100 is 100/100 and 3/100: 1 3/100 = 1.03"])

# ------------------------------------------------------------------ Lesson 13 (TE pp. 196-205)
W("M6 L13 CD P1 0.3", "dec_sum", xs=["0.3", "0.57"], solution=[
    "0.3 + 0.57 = 3/10 + 57/100",
    "= 30/100 + 57/100",
    "= 87/100",
    "= 0.87"])
W("M6 L13 CD P1 0.5", "dec_sum", xs=["0.5", "0.64"], solution=[
    "0.5 + 0.64 = 5/10 + 64/100",
    "= 50/100 + 64/100, with 64/100 split as 50/100 and 14/100",
    "= 114/100, more than 1",
    "= 1 14/100 = 1.14"])
W("M6 L13 CD P1 0.30 A", "dec_sum", xs=["0.30", "0.5"], solution=[
    "0.30 = 30/100; 0.5 = 5/10 = 50/100",
    "30/100 + 50/100 = 80/100",
    "80/100 = 8/10: 0.80 or 0.8"])
W("M6 L13 CD P1 0.30 B", "dec_sum", xs=["0.30", "0.5"], solution=[
    "30/100 = (30 ÷ 10)/(100 ÷ 10) = 3/10",
    "3/10 + 5/10 = 8/10 = 0.8"])
W("M6 L13 CD P2 6.8", "dec_sum", xs=["6.8", "5.7"], solution=[
    "6.8 + 5.7 = 6 8/10 + 5 7/10",
    "= (6 + 5) + (8/10 + 7/10) = 11 15/10",
    "15/10 is 1 and 5/10: = 12 5/10",
    "6.8 + 5.7 = 12.5"])
W("M6 L13 CD P2 4.28", "dec_sum", xs=["4.28", "2.97"], solution=[
    "4.28 + 2.97 = 4 28/100 + 2 97/100",
    "= 6 125/100",
    "125/100 is 1 and 25/100: = 7 25/100",
    "4.28 + 2.97 = 7.25"])
W("M6 L13 CD P3 3.5", "dec_sum", xs=["3.5", "2.49"], solution=[
    "3.5 + 2.49 = 3 50/100 + 2 49/100, the tenths changed to hundredths",
    "= 5 50/100 + 49/100",
    "= 5 99/100",
    "3.5 + 2.49 = 5.99"])
W("M6 L13 CD P3 5.6 A", "dec_sum", xs=["5.6", "4.53"], solution=[
    "5.6 + 4.53 = 5 6/10 + 4 53/100",
    "= 5 60/100 + 4 53/100",
    "= 9 60/100 + 53/100",
    "= 9 113/100, with 113/100 decomposed as 1 and 13/100",
    "= 10 13/100",
    "5.6 + 4.53 = 10.13"])
W("M6 L13 CD P3 5.6 B", "dec_sum", xs=["5.6", "4.53"], solution=[
    "5.6 + 4.53 = 5 6/10 + 4 53/100",
    "53/100 decomposed as 4/10 and 13/100; 6/10 + 4/10 = 1",
    "= 9 + 1 + 13/100",
    "= 10 13/100",
    "5.6 + 4.53 = 10.13"])
W("M6 L13 CD P3 5.6 C", "dec_sum", xs=["5.6", "4.53"], solution=[
    "5.6 + 4.53 = 5 60/100 + 4 53/100",
    "53/100 decomposed as 40/100 and 13/100; 60/100 + 40/100 = 1",
    "= 10 13/100",
    "5.6 + 4.53 = 10.13"])
for item, xs, lines in [
        ("1a", ["2 1/10", "3/100"], ["2 1/10 + 3/100 = 2 10/100 + 3/100 = 2 13/100", "2.1 + 0.03 = 2.13"]),
        ("1b", ["2 1/10", "5 3/100"], ["2 1/10 + 5 3/100 = 2 10/100 + 5 3/100 = 7 13/100", "2.1 + 5.03 = 7.13"]),
        ("1c", ["3 24/100", "7/10"], ["3 24/100 + 7/10 = 3 24/100 + 70/100 = 3 94/100", "3.24 + 0.7 = 3.94"]),
        ("1d", ["3 24/100", "8 7/10"], ["3 24/100 + 8 7/10 = 3 24/100 + 8 70/100 = 11 94/100", "3.24 + 8.7 = 11.94"]),
        ("2a", ["6 9/10", "1 10/100"], ["6 9/10 + 1 10/100 = 6 90/100 + 1 10/100",
                                       "90/100 + 10/100 = 1: = 8", "6.9 + 1.1 = 8.0"]),
        ("2b", ["9 9/10", "2 45/100"], ["9 9/10 + 2 45/100 = 9 90/100 + 2 45/100, with 45/100 split as 10/100 and "
                                       "35/100", "= 12 35/100", "9.9 + 2.45 = 12.35"]),
        ("2c", ["2 4/10", "8 90/100"], ["2 4/10 + 8 90/100 = 2 40/100 + 8 90/100, with 40/100 split as 10/100 and "
                                       "30/100", "= 11 30/100 = 11 3/10", "2.4 + 8.90 = 11.3"]),
        ("2d", ["6 37/100", "7 7/10"], ["6 37/100 + 7 7/10 = 6 37/100 + 7 70/100, with 37/100 split as 30/100 and "
                                       "7/100", "= 14 7/100", "6.37 + 7.7 = 14.07"])]:
    W(f"M6 L13 PS {item}", "frac_sum", kind="solved", xs=xs, solution=lines)
for item, xs, lines in [
        ("3a", ["6.4", "5.3"], ["6 4/10 + 5 3/10 = 11 7/10", "6.4 + 5.3 = 11.7"]),
        ("3b", ["6.62", "2.98"], ["6 62/100 + 2 98/100, with 62/100 split as 60/100 and 2/100", "= 9 60/100",
                                  "6.62 + 2.98 = 9.6"]),
        ("3c", ["2.1", "0.94"], ["2 10/100 + 94/100, with 10/100 split as 6/100 and 4/100", "= 3 4/100",
                                 "2.1 + 0.94 = 3.04"]),
        ("3d", ["2.1", "5.94"], ["2 10/100 + 5 94/100, with 10/100 split as 6/100 and 4/100", "= 8 4/100",
                                 "2.1 + 5.94 = 8.04"]),
        ("3e", ["5.7", "4.92"], ["5 70/100 + 4 92/100, with 70/100 split as 62/100 and 8/100", "= 10 62/100",
                                 "5.7 + 4.92 = 10.62"]),
        ("3f", ["5.68", "4.9"], ["5 68/100 + 4 90/100, with 68/100 split as 58/100 and 10/100", "= 10 58/100",
                                 "5.68 + 4.9 = 10.58"]),
        ("3g", ["4.8", "3.27"], ["4 80/100 + 3 27/100, with 27/100 split as 20/100 and 7/100", "= 8 7/100",
                                 "4.8 + 3.27 = 8.07"]),
        ("3h", ["17.6", "3.59"], ["17 60/100 + 3 59/100, with 59/100 split as 40/100 and 19/100", "= 21 19/100",
                                  "17.6 + 3.59 = 21.19"])]:
    W(f"M6 L13 PS {item}", "dec_sum", kind="solved", xs=xs, solution=lines)

# ------------------------------------------------------------------ Lesson 14 (TE pp. 206-219)
W("M6 L14 CD P1 A", "dec_sum", xs=["2.7", "3.09"], solution=[
    "tape diagram: the whole W in two parts, 2.7 and 3.09",
    "2.7 = 2 7/10 = 2 70/100; 3.09 = 3 9/100",
    "W = 2.7 + 3.09 = 2 70/100 + 3 9/100",
    "= 5 70/100 + 9/100",
    "= 5 79/100",
    "W = 5.79"])
W("M6 L14 CD P1 B", "dec_sum", xs=["2.7", "3.09"], solution=[
    "tape diagram: the whole W in two parts, 2.7 and 3.09",
    "2.7 = 2 70/100; 3.09 = 3 9/100",
    "2 70/100, counting on 3, reaches 5 70/100; counting on 9/100 more, 5 79/100",
    "W = 5.79"])
W("M6 L14 CD P2 A", "dec_sum", xs=["15.8", "17.34"], solution=[
    "tape diagram: the whole R in two parts, 15.8 and 17.34",
    "15.8 = 15 8/10 = 15 80/100; 17.34 = 17 34/100",
    "R = 15 80/100 + 17 34/100 = 32 80/100 + 34/100",
    "= 32 114/100, with 114/100 decomposed as 1 and 14/100",
    "= 33 14/100 = 33.14"])
W("M6 L14 CD P2 B", "dec_sum", xs=["15.8", "17.34"], solution=[
    "tape diagram: the whole R in two parts, 15.8 and 17.34",
    "15.8 = 15 80/100; 17.34 = 17 34/100",
    "R = 15 80/100 + 17 34/100, with 34/100 split as 20/100 and 14/100",
    "= 33 14/100 = 33.14"])
W("M6 L14 CD P2 C", "dec_sum", xs=["15.8", "17.34"], solution=[
    "tape diagram: the whole R in two parts, 15.8 and 17.34",
    "R = 15 8/10 + 17 34/100, with 34/100 split as 2/10 and 14/100",
    "= 32 + 1 + 14/100",
    "= 33 14/100 = 33.14"])
W("M6 L14 CD P3 A", "part_plus_more", a="140.5", d="15.85", solution=[
    "tape diagrams: the first amount 140.5; the second 140.5 and 15.85 more; the total ?",
    "the second: 140 5/10 + 15 85/100 = 155 50/100 + 85/100 = 155 135/100 = 156 35/100",
    "the total: 140 5/10 + 156 35/100 = 296 50/100 + 35/100 = 296 85/100",
    "296.85"])
W("M6 L14 CD P3 B", "part_plus_more", a="140.5", d="15.85", solution=[
    "tape diagrams: the first amount 140.5; the second 140.5 and 15.85 more; the total ?",
    "(2 × 140 5/10) + 15.85 = 280 10/10 + 15 85/100",
    "= 296 85/100",
    "296.85"])
W("M6 L14 CD P4 A", "chain_more_total", a="29.2", d1="1.89", d2="0.9", solution=[
    "tape diagrams: the first 29.2; the second 29.2 and 1.89 more; the third the second and 0.9 more; the total ?",
    "the second: 29 2/10 + 1 89/100 = 29 20/100 + 1 89/100 = 30 109/100, with 109/100 as 1 and 9/100, = 31 9/100",
    "the third: 31 9/100 + 9/10 = 31 99/100",
    "the total: 29 2/10 + 31 9/100 + 31 99/100 = 91 2/10 + 108/100 = 91 20/100 + 108/100 = 91 128/100",
    "128/100 as 1 and 28/100: = 92 28/100"])
W("M6 L14 CD P4 B", "chain_more_total", a="29.2", d1="1.89", d2="0.9", solution=[
    "tape diagrams: each of the three has a 29.2 part; the second has 1.89 more; the third 1.89 and 0.9 more",
    "3 × 29 2/10 = (3 × 29) + (3 × 2/10) = 87 6/10",
    "1 89/100 + 1 89/100 + 9/10 = 2 178/100 + 90/100; 178/100 as 1 and 78/100: = 3 78/100 + 90/100",
    "78/100 split as 68/100 and 10/100; 10/100 + 90/100 = 1: = 4 68/100",
    "87 6/10 + 4 68/100, with 4 68/100 split as 4/10 and 28/100: = 92 28/100",
    "92.28, or 1 minute 32.28 seconds"])
W("M6 L14 PS 1", "dec_sum", kind="solved", xs=["2.7", "3.09"], solution=[
    "tape diagram: the whole W in two parts, 2.7 and 3.09",
    "W = 2.70 + 3.09",
    "= 2 70/100 + 3 9/100 = 5 79/100",
    "5.79"])
W("M6 L14 PS 2", "dec_sum", kind="solved", xs=["15.8", "17.34"], solution=[
    "tape diagram: the whole R in two parts, 15.8 and 17.34",
    "R = 15 80/100 + 17 34/100, with 34/100 split as 20/100 and 14/100",
    "= 33 14/100",
    "= 33.14"])
W("M6 L14 PS 3", "part_plus_more", kind="solved", a="140.5", d="15.85", solution=[
    "tape diagrams: the first amount 140.5; the second as long and 15.85 more; together A",
    "140 50/100 + 140 50/100 = 281",
    "281 + 15 85/100 = 296 85/100",
    "296.85"])

# ------------------------------------------------------------------ Lesson 15 (TE pp. 220-231)
W("M6 L15 AP A", "coins_value_cents", kind="solved", coins={"penny": 7, "dime": 2, "quarter": 2}, solution=[
    "coins drawn: 7 one-cent, 2 ten-cent, 2 twenty-five-cent",
    "7 + 20 + 50 = 77",
    "77 cents"])
W("M6 L15 AP B", "coins_value_cents", kind="solved", coins={"penny": 7, "dime": 2, "quarter": 2}, solution=[
    "tape diagrams: 7 pennies 7¢; 2 dimes 20¢; 2 quarters 50¢",
    "50 + 20 + 7 = 77, added in a column",
    "77 cents"])
W("M6 L15 CD P1 7 pennies", "money_as_dollars", coins={"penny": 7}, solution=[
    "100 pennies make 1 dollar: 1¢ = 1/100 dollar = $0.01",
    "7 pennies are 7 cents",
    "7¢ = 7/100 dollar = $0.07"])
W("M6 L15 CD P1 1 dime", "money_as_dollars", coins={"dime": 1}, solution=[
    "tape diagram: 10 dimes make 1 dollar",
    "1 dime is 1/10 dollar, 10 cents",
    "10¢ = 1/10 dollar = $0.10"])
W("M6 L15 CD P1 1 quarter", "money_as_dollars", coins={"quarter": 1}, solution=[
    "tape diagram: 4 quarters make 1 dollar: 1 quarter is 1/4 dollar",
    "as hundredths: 25¢ = 25/100 dollar = $0.25"])
W("M6 L15 CD P2 7 dimes 2 pennies", "money_as_dollars", coins={"dime": 7, "penny": 2}, solution=[
    "(7 × 10¢) + 2¢ = 72¢",
    "72/100 dollar",
    "$0.72"])
W("M6 L15 CD P2 3 quarters 4 dimes", "money_as_dollars", coins={"quarter": 3, "dime": 4}, solution=[
    "(3 × 25) + (4 × 10) = 115: 75¢ + 40¢ = 115¢",
    "more than a dollar",
    "115/100 dollars = 1 15/100 dollars",
    "$1.15"])
W("M6 L15 CD P3 1", "money_sum", a={"dollar": 6, "dime": 1, "penny": 7}, b={"dollar": 8, "quarter": 1}, solution=[
    "6 dollars 17 cents + 8 dollars 25 cents",
    "6 dollars + 8 dollars = 14 dollars; 17 cents + 25 cents = 42 cents",
    "14 dollars 42 cents",
    "$14.42"])
W("M6 L15 CD P3 2 A", "money_sum", a={"dollar": 5, "dime": 3, "penny": 17}, b={"dollar": 4, "quarter": 3, "dime": 2},
  solution=[
    "(3 × 10) + 17 = 47; (3 × 25) + 20 = 95",
    "5 dollars 47 cents + 4 dollars 95 cents",
    "= 9 dollars 142 cents, with 142 cents as 100 and 42",
    "= 10 dollars 42 cents",
    "= $10.42"])
W("M6 L15 CD P3 2 B", "money_sum", a={"dollar": 5, "dime": 3, "penny": 17}, b={"dollar": 4, "quarter": 3, "dime": 2},
  solution=[
    "(3 × 10) + 17 = 47; (3 × 25) + 20 = 95",
    "5 dollars 47 cents + 4 dollars 95 cents",
    "= 9 dollars 47 cents + 95 cents, with 47 cents as 42 and 5; 95 + 5 = 100 cents, 1 dollar",
    "= 10 dollars 42 cents",
    "= $10.42"])
W("M6 L15 PS 19", "money_sum", kind="solved", a={"dollar": 2, "penny": 17}, b={"dollar": 4, "quarter": 2}, solution=[
    "2 dollars 17 cents + 4 dollars 50 cents",
    "= 6 dollars 67 cents",
    "= $6.67"])
W("M6 L15 PS 20", "money_sum", kind="solved", a={"dollar": 3, "dime": 8}, b={"dollar": 1, "quarter": 2, "penny": 5},
  solution=[
    "3 dollars 80 cents + 1 dollar 55 cents, with 55 cents as 20 and 35",
    "= 5 dollars 35 cents",
    "= $5.35"])
W("M6 L15 PS 21", "money_sum", kind="solved", a={"dollar": 9, "dime": 9}, b={"dollar": 4, "quarter": 3, "penny": 16},
  solution=[
    "9 dollars 90 cents + 4 dollars 91 cents, with 91 cents as 10 and 81",
    "= 14 dollars 81 cents",
    "= $14.81"])

# ------------------------------------------------------------------ Lesson 16 (TE pp. 232-245)
P1 = dict(a={"dollar": 1, "dime": 2, "penny": 7}, b={"dollar": 2, "quarter": 3, "penny": 9})
W("M6 L16 CD P1 A", "money_sum", **P1, solution=[
    "tape diagrams: $1, 20¢, 7¢; $2, 75¢, 9¢",
    "1 dollar 27 cents + 2 dollars 84 cents",
    "= 3 dollars 111 cents, with 111 cents as 100 and 11",
    "= 4 dollars 11 cents",
    "= $4.11"])
W("M6 L16 CD P1 B", "money_sum", **P1, solution=[
    "tape diagrams: $1, 20¢, 7¢; $2, 75¢, 9¢",
    "1 dollar 27 cents + 2 dollars 84 cents, with 27 cents as 11 and 16",
    "= 1 dollar 11 cents + 2 dollars 100 cents",
    "= 4 dollars 11 cents",
    "= $4.11"])
P2 = dict(whole="7 dollars 13 cents", part={"dollar": 3, "dime": 4, "penny": 14})
W("M6 L16 CD P2 A", "money_missing_part", **P2, solution=[
    "tape diagram: a whole of $7.13 in two parts, $3.54 and ?",
    "7 dollars 13 cents - 3 dollars 54 cents",
    "= 6 dollars 113 cents - 3 dollars 54 cents",
    "= 3 dollars 59 cents",
    "= $3.59"])
W("M6 L16 CD P2 B", "money_missing_part", **P2, solution=[
    "tape diagram: a whole of $7.13 in two parts, $3.54 and ?",
    "7 dollars 13 cents - 3 dollars 54 cents, with 54 cents as 13 and 41",
    "= 4 dollars - 41 cents, with 4 dollars as $3 and 100¢",
    "= 3 dollars 59 cents",
    "= $3.59"])
W("M6 L16 CD P2 C", "money_missing_part", **P2, solution=[
    "tape diagram: a whole of $7.13 in two parts, $3.54 and ?",
    "3 dollars 54 cents, + 46¢ to 4 dollars, + $3 to 7 dollars, + 13¢ to 7 dollars 13 cents",
    "$3 + 46¢ + 13¢, with 46¢ + 13¢ = 59¢",
    "= $3.59"])
P3 = dict(amounts=[{"dime": 6, "penny": 2}, {"dollar": 1, "dime": 3, "penny": 5}, {"dollar": 5, "penny": 7}],
          price="$8.00")
W("M6 L16 CD P3 A", "money_short_of", **P3, solution=[
    "tape diagrams: 62¢, $1.35 and $5.07 laid end to end, beside $8; the gap ?",
    "62 cents + 1 dollar 35 cents + 5 dollars 7 cents",
    "= 6 dollars 104 cents, with 104 cents as 100 and 4",
    "= 7 dollars 4 cents",
    "= $7.04",
    "8 dollars - 7 dollars 4 cents, with 8 dollars as $7 and 100¢",
    "= 96 cents",
    "= $0.96: not enough; $0.96 more is needed"])
W("M6 L16 CD P3 B", "money_short_of", **P3, solution=[
    "tape diagrams: 62¢, $1.35 and $5.07 laid end to end, beside $8; the gap ?",
    "8 dollars, - $5 to 3 dollars, - 7¢ to 2 dollars 93 cents",
    "2 dollars 93 cents, - $1 to 1 dollar 93 cents, - 35¢ to 1 dollar 58 cents",
    "158 cents, - 62¢ to 96 cents",
    "= $0.96: not enough; $0.96 more is needed"])
P4 = dict(a="$2.29", k=3)
W("M6 L16 CD P4 A", "part_plus_times", **P4, solution=[
    "tape diagrams: $2.29; three units of $2.29, together $6.87; both together ?",
    "$2.29 = 229 cents",
    "229 cents × 3 = 687 cents, in a column",
    "6 dollars 87 cents + 2 dollars 29 cents",
    "= 8 dollars 116 cents, with 116 cents as 100 and 16",
    "= 9 dollars 16 cents",
    "= $9.16"])
W("M6 L16 CD P4 B", "part_plus_times", **P4, solution=[
    "tape diagrams: $2.29; three units of $2.29, together $6.87; both together ?",
    "$2.29 = 229 cents",
    "229 × 4 = 916, in a column",
    "916¢ = $9.16"])
W("M6 L16 CD P4 C", "part_plus_times", **P4, solution=[
    "tape diagrams: $2.29; three units of $2.29, together $6.87; both together ?",
    "230 cents × 4 = 920 cents, in a column",
    "920 cents - 4 cents = 916 cents",
    "= $9.16"])
P5 = dict(a="7 dollars 32 cents", b="2 dollars 4 cents")
W("M6 L16 CD P5 A", "equalize_transfer", **P5, solution=[
    "tape diagrams: $7.32 and $2.04; the part of $7.32 beyond $2.04 cut in 2 equal parts, one part ?",
    "7 dollars 32 cents - 2 dollars 4 cents",
    "= 5 dollars 28 cents",
    "= 528 cents",
    "528 ÷ 2 = 264, by long division",
    "264 cents = $2.64"])
W("M6 L16 CD P5 B", "equalize_transfer", **P5, solution=[
    "tape diagram: $2.04 and $7.32 end to end, the whole cut in 2 equal parts; from the end of $2.04 to the middle ?",
    "7 dollars 32 cents + 2 dollars 4 cents",
    "= 9 dollars 36 cents",
    "= 936 cents",
    "936 ÷ 2 = 468, by long division",
    "468 cents = $4.68",
    "2 dollars 4 cents, + 64¢ to 2 dollars 68 cents, + $2 to 4 dollars 68 cents",
    "= $2.64"])

# ------------------------------------------------------------------ End-of-Module Assessment (TE pp. 246-259)
W("M6 EMA 1a", "equiv_with_denominator", kind="solved", x="8/10", d=100, solution=[
    "area models of 1: one cut into 10 columns with 8 columns shaded = one cut into 100 squares with 80 shaded",
    "8/10 = 80/100",
    "0.8 = 0.80"])
W("M6 EMA 1b", "equiv_with_denominator", kind="solved", x="18/10", d=100, solution=[
    "area models of 1 in tenths: the first shaded in full, 8 columns of the second shaded",
    "= area models of 1 in hundredths: the first shaded in full, 80 squares of the second shaded",
    "18/10 = 180/100",
    "1.8 = 1.80"])
W("M6 EMA 3a", "dec_compare", kind="solved", x="0.02", y="0.22", solution=[
    "2 hundredths is less than 22 hundredths",
    "0.02 < 0.22"])
W("M6 EMA 3b", "dec_compare", kind="solved", x="0.6", y="0.60", solution=[
    "0.6 = 6/10, and 6/10 = (6 × 10)/(10 × 10) = 60/100",
    "0.60 = 60/100",
    "equal: 0.6 = 0.60"])
W("M6 EMA 3c", "num_compare_forms", kind="solved", x={"0.1": 17}, y="1.7", solution=[
    "17/10 = 10/10 + 7/10 = 1 7/10 = 1.7",
    "17 tenths = 1.7"])
W("M6 EMA 3d", "num_compare_forms", kind="solved", x="1.04", y="1 4/10", solution=[
    "hundredths are smaller than tenths, so 4 hundredths is less than 4 tenths",
    "both have 1 whole: 1.04 < 1 4/10"])
W("M6 EMA 3e", "num_compare_forms", kind="solved", x="0.38", y="38/10", solution=[
    "38/10 decomposed as 30/10 and 8/10: 38/10 = 3 8/10",
    "38 hundredths is less than 1; 38 tenths is greater than 1",
    "0.38 < 38/10"])
W("M6 EMA 3f", "num_compare_forms", kind="solved", x="4.05", y="4 5/100", solution=[
    "4.05 is 4 and 5 hundredths, the same as 4 5/100",
    "4.05 = 4 5/100"])
W("M6 EMA 3g", "num_compare_forms", kind="solved", x={"0.1": 3, "0.01": 2}, y={"0.1": 1, "0.01": 13}, solution=[
    "3/10 + 2/100 = 30/100 + 2/100 = 32/100",
    "1/10 + 13/100 = 10/100 + 13/100 = 23/100",
    "32 hundredths is greater than 23 hundredths: >"])
W("M6 EMA 3h", "num_compare_forms", kind="solved", x={"0.01": 8, "0.1": 7}, y={"0.1": 6, "0.01": 17}, solution=[
    "8/100 + 7/10 = 8/100 + 70/100 = 78/100",
    "6/10 + 17/100 = 60/100 + 17/100 = 77/100",
    "78 hundredths is greater than 77 hundredths: >"])
W("M6 EMA 4a", "dec_sum", kind="solved", xs=["0.3 m", "1.45 m"], solution=[
    "3/10 m + 1 45/100 m = 30/100 m + 1 45/100 m = 1 75/100 m"])
W("M6 EMA 4b", "dec_sum", kind="solved", xs=["1.7 L", "0.82 L"], solution=[
    "1 7/10 L + 82/100 L = 1 70/100 L + 82/100 L = 1 152/100 L",
    "152/100 decomposed as 100/100 and 52/100: = 2 52/100 L"])
W("M6 EMA 4c", "money_sum", kind="solved", a={"dime": 4, "penny": 1}, b={"penny": 77}, solution=[
    "4/10 dollar + 1/100 dollar + 77/100 dollar = 40/100 dollar + 1/100 dollar + 77/100 dollar",
    "= 118/100 dollars = 1 18/100 dollars"])
for item, xs, lines in [
        ("5a", ["7/10", "8/100"], ["70/100 + 8/100 = 78/100"]),
        ("5b", ["4/10", "51/100"], ["40/100 + 51/100 = 91/100"]),
        ("5c", ["5/10", "68/100"], ["50/100 + 68/100 = 118/100, with 118/100 decomposed as 100/100 and 18/100",
                                    "= 1 18/100"]),
        ("5d", ["98/100", "2/10"], ["98/100 + 20/100 = 118/100, with 118/100 decomposed as 100/100 and 18/100",
                                    "= 1 18/100"]),
        ("5e", ["12/100", "12/10"], ["12/100 + 120/100 = 132/100, with 132/100 decomposed as 100/100 and 32/100",
                                     "= 1 32/100"]),
        ("5f", ["1/10", "13/100", "8/10"], ["10/100 + 13/100 + 80/100 = 103/100, with 103/100 decomposed as "
                                            "100/100 and 3/100", "= 1 3/100"])]:
    W(f"M6 EMA {item}", "frac_sum", kind="solved", xs=xs, solution=lines)
W("M6 EMA 6a", "dec_sum", kind="solved", xs=["9.8", "10.32"], solution=[
    "9.8 = 9 8/10 = 9 80/100; 10.32 = 10 32/100",
    "9 80/100 + 10 32/100 = 19 112/100, with 112/100 decomposed as 100/100 and 12/100",
    "= 20 12/100 = 20.12"])
W("M6 EMA 6c", "compare_with_more", kind="solved", a="32.04 m", d="3.8 m", solution=[
    "tape diagrams: the first 32.04 m; the second as long and 3.8 m more, ?",
    "32.04 = 32 4/100; 3.8 = 3 80/100",
    "32 4/100 + 3 80/100 = 35 84/100 = 35.84",
    "32.04 m < 35.84 m"])
W("M6 EMA 6e", "money_sum", kind="solved", a={"penny": 89}, b={"dime": 5}, solution=[
    ["89/100 + 50/100 = 139/100, with 139/100 decomposed as 100/100 and 39/100",
     "= 1 39/100"],
    ["0.89 + 0.50 = 1.39",
     "$0.89 + $0.50 = $1.39"],
])
W("M6 EMA 6f", "same_decimal_more", kind="solved", x="0.7", solution=[
    "the two wholes may not be the same size",
    "if the first whole is larger than the second, each tenth of it is larger than a tenth of the second, so 0.7 of "
    "it is more",
    "drawing: two wholes of different sizes, each marked in tenths, each shaded to the same mark"])
