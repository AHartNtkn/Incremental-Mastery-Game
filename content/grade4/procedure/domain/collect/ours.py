"""Problems and worked solutions we wrote ourselves (P step 1: "There, we write a problem and its worked solution
ourselves, as a careful teacher would show it, and mark them as ours").

Each is for a part of grade 4 that the sources teach but solve no problem for. ref names the part: the source
and the place that teaches it, so the record shows why the problem was written.

    O(ref, form, solution, **givens)
"""
PROBLEMS = []


def O(ref, form, solution, **givens):
    assert solution and all(isinstance(x, str) and x for x in solution), ref
    PROBLEMS.append({"source": "ours", "ref": ref, "form": form, "kind": "ours", "givens": givens,
                     "solution": list(solution)})


def M(parts, shaded, wholes=1):
    return {"wholes": wholes, "parts": parts, "shaded": shaded}


# Each part below is taught by a source (the ref names where) and solved there only with the solution hidden
# from us (IM4's signed-in Student Response) or not at all; no collected worked solution uses its method.

O("IM4 U2 L4-L6: the fraction at a point on a number line", "nl_read",
  line={"ticks": 7, "labels": {"0": "0", "6": "1"}, "point": 4}, solution=[
      "from 0 to 1 the line is cut into 6 equal parts (7 marks, 6 spaces between them)",
      "so each part is 1/6",
      "the point is 4 parts from 0",
      "4 parts of 1/6 is 4/6: the point is at 4/6"])
O("IM4 U4 L1: a decimal written as a fraction in hundredths", "decimal_to_fraction", x="0.47", solution=[
    "0.47 is 4 tenths and 7 hundredths",
    "4 tenths = 40 hundredths",
    "40 hundredths + 7 hundredths = 47 hundredths",
    "0.47 = 47/100"])
O("IM4 U4 L1: the decimal a hundredths grid shows", "model_decimal", model=M(100, 36), solution=[
    "the grid is 1 whole cut into 100 equal squares, so each square is 1/100",
    "36 squares are shaded: 3 full columns of 10 and 6 more",
    "36 hundredths = 36/100",
    "36/100 = 0.36"])
O("IM4 U4 L1: a decimal in words", "dec_words", x="0.08", solution=[
    "0.08: 0 tenths and 8 hundredths, the last digit in the hundredths place",
    "0.08 = 8/100",
    "in words: eight hundredths"])
O("IM4 U4 L6-L7: how many of a unit are in a number", "units_in", n=5300, u=100, solution=[
    "5,300 = 5 thousands 3 hundreds",
    "1 thousand = 10 hundreds, so 5 thousands = 50 hundreds",
    "50 hundreds + 3 hundreds = 53 hundreds",
    "there are 53 hundreds in 5,300"])
O("IM4 U4 L10: the value of a count of a unit", "units_value", k=24, u=1000, solution=[
    "24 thousands = 20 thousands + 4 thousands",
    "20 thousands = 2 ten-thousands = 20,000",
    "4 thousands = 4,000",
    "20,000 + 4,000 = 24,000"])
O("IM4 U6 L2: the item at a position in a repeating pattern", "repeat_nth",
  unit=["square", "circle", "circle", "triangle", "star"], n=37, solution=[
      "the repeating unit has 5 items: square, circle, circle, triangle, star",
      "positions 5, 10, 15, ... are each the last item of a repeat",
      "37 ÷ 5 = 7 remainder 2: 7 full repeats take positions 1 to 35",
      "position 37 is the 2nd item of the next repeat",
      "the 2nd item of the unit is a circle"])
O("IM4 U3 L3, L5: the unknown fraction in k × ? = n/d", "times_missing_frac", k=3, p="12/8", solution=[
    "12/8 = 12 × 1/8",
    "12 = 3 × 4, so 12 × 1/8 = 3 × (4 × 1/8)",
    "4 × 1/8 = 4/8",
    "3 × 4/8 = 12/8, so ? = 4/8"])
O("IM4 U7 L9: an angle as a fraction of a full turn", "angle_turn_fraction", d=120, solution=[
    "a full turn is 360°",
    "120° is 120 of the 360 one-degree angles: 120/360 of a turn",
    "120 × 3 = 360, so three 120° angles make a full turn",
    "120° is 1/3 of a full turn"])
O("IM4 U7 L14: the angle between a clock's hands", "clock_angle", t="4:00", solution=[
    "the 12 numbers cut the full turn of 360° into 12 equal parts",
    "360 ÷ 12 = 30: from one number to the next is 30°",
    "at 4:00 the minute hand points to 12 and the hour hand to 4",
    "from 12 to 4 is 4 spaces: 4 × 30° = 120°",
    "the other way round is 360° − 120° = 240°, so the smaller angle is 120°"])

# Three skills the sources teach and job 3 found used by no outside worked solution of their own (2026-12-09).
O("Eureka M6 / IM4 U4: a whole number and a decimal less than 1 written as one decimal", "dec_sum",
  xs=["6", "0.42"], solution=[
      "6 is 6 ones; 0.42 is 0 ones, 4 tenths and 2 hundredths",
      "together: 6 ones, 4 tenths, 2 hundredths",
      "the ones digit 6, then the decimal point, then the tenths digit 4 and the hundredths digit 2",
      "6 + 0.42 = 6.42"])
O("Eureka M3 / IM4 U6: roughly how many times one whole number fits into another", "estimate_quotient",
  a=243, b=6, solution=[
      "243 is close to 240, a multiple of 6",
      "24 tens ÷ 6 = 4 tens: 240 ÷ 6 = 40",
      "6 fits into 243 about 40 times"])
O("Eureka M5 L33-34: subtracting mixed numbers by taking the fraction from one whole", "frac_difference",
  x="5 1/6", y="2 4/6", solution=[
      "1/6 is less than 4/6, so take 4/6 from one whole of 5 1/6",
      "5 1/6 = 4 + 1 + 1/6",
      "1 − 4/6 = 2/6",
      "4 + 2/6 + 1/6 = 4 3/6",
      "4 3/6 − 2 = 2 3/6",
      "5 1/6 − 2 4/6 = 2 3/6"])
