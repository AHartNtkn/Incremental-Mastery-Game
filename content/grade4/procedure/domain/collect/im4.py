"""Illustrative Mathematics grade 4 (2021), teacher edition, every unit (P step 1).

Read as a visitor who is not signed in: the Student Response, Formatted Solution and Cool-Down parts are shown
only to signed-in teachers and are not used.

One call per problem: P(ref, form, kind, solution, **givens). `ref` is where it is in the source: unit, lesson, the
activity (WU warm-up, A1, A2, ..., LS the lesson synthesis, SS the student section summary), the part, and which
item; "launch" and "synth" mark a problem posed in an activity's launch or synthesis. Practice problems are
"PR <section> <number>". Where the source shows more than one way, each further way is its own place
("... way 2", or the name the source gives the work).

kind      "worked" where the source's own text works the problem: a student section summary, or worked work shown on
          the student page ("Here is how ... found ...");
          "solved" where the source sets the problem and the teacher text (warm-up, launch, synthesis, the notes on
          what students may do) shows a full solution as the expected student answer;
          "review" for a problem the source sets as review of earlier work (its pre-unit practice); else "exercise".
solution  for worked and solved places: the solution as the source shows it, one entry per line, over the things
          themselves, in our own words. Nothing is added that the source does not show, and nothing it shows is
          left out; a last routine step the source leaves undone is left undone.

A bare answer (the result without how it is reached) is not a solution: such a place stays "exercise", with a
comment where the place looks like a worked example. S(ref, solution) marks a place already listed as solved
there; SAME(ref, new_ref, solution) lists a problem again at the place where the source solves it.
What the source poses with no answer that can be checked (notice and wonder, which one doesn't belong, estimates
asked as too low/about right/too high, open drawings, discussions) is listed in COVERAGE with that reason, so that
every activity of every lesson is accounted for.
"""
import math

from figures import drawing, poly
from forms import form

form("unknown_digits_compare", "two whole numbers, each with one unknown digit (the two digits may differ)",
     "which is greater, whatever the digits")
form("unfolded_perimeter", "a triangle's side lengths and one of its sides, the triangle being a shape folded in half along "
     "that side (a line of symmetry of the shape)", "the perimeter of the unfolded shape")

PROBLEMS, COVERAGE = [], {}


def P(ref, form, kind="exercise", solution=None, **givens):
    PROBLEMS.append({"source": "IM4", "ref": ref, "form": form, "kind": kind, "givens": givens, "solution": solution})


def S(ref, solution, kind="solved"):
    for p in PROBLEMS:
        if p["ref"] == ref:
            p["kind"], p["solution"] = kind, solution
            return
    raise KeyError(ref)


def SAME(ref, new_ref, solution, kind="solved"):
    p = next(p for p in PROBLEMS if p["ref"] == ref)
    P(new_ref, p["form"], kind, solution, **p["givens"])


def C(ref, why):
    COVERAGE[ref] = why


def M(parts, shaded, wholes=1):
    return {"wholes": wholes, "parts": parts, "shaded": shaded}


def NL(ticks, labels, point=None, points=None):
    d = {"ticks": ticks, "labels": {str(k): v for k, v in labels.items()}}
    if point is not None:
        d["point"] = point
    if points is not None:
        d["points"] = points
    return d


# ============================================================ Unit 1: Factors and Multiples
C("U1 L1 WU", "which one doesn't belong: no single answer")
C("U1 L1 A1", "rectangles of the learner's own choosing; what is checkable is posed in A2 and the practice")
P("U1 L1 A1 predict 2", "multiple_of", k=2, above=0)
P("U1 L1 A1 predict 3", "multiple_of", k=3, above=0)
P("U1 L1 A1 predict 4", "multiple_of", k=4, above=0)
P("U1 L1 A2 a-b", "multiples_upto", k=3, n=30)
P("U1 L1 A2 d", "divides_test", k=3, n=28)
P("U1 L1 A2 e", "multiple_of", k=3, above=30)
P("U1 L1 A2 f", "non_multiple_of", k=3)
for i, (a, b) in enumerate([(2, 7), (4, 7), (3, 7), (7, 7)]):
    P(f"U1 L2 WU {i+1}", "product", "review", a=a, b=b)
C("U1 L2 A1", "areas assigned by the teacher, not given; the form (factor pairs) is posed in U1 L3 SS and the practice")
C("U1 L2 A2", "gallery walk discussion")
P("U1 L2 LS 24", "factor_pairs", "solved", n=24, solution=[
    "in order: 1 and 24, 2 and 12, 3 and 8, 4 and 6",
    "no factor pair lies between 4 and 6, so these are all"])
P("U1 L2 LS 45", "factor_pairs", "solved", n=45, solution=[
    "1 and 45, 3 and 15, 5 and 9",
    "no factor lies between 5 and 9, so these are all"])
C("U1 L3 A1", "card sort; the cards are not in the source")
for n in [2, 10, 48, 11, 21, 23, 60, 32, 42, 31, 56]:
    P(f"U1 L3 A2 area {n}", "factor_pair_count", n=n)
    P(f"U1 L3 A2 prime {n}", "prime_test", n=n)
P("U1 L3 SS multiples of 3", "multiples_upto", "worked", k=3, n=15, solution=[
    "the multiples of 3 are the products of 3 and a whole number",
    "3, 6, 9, 12, 15"])
# the summary states the four pairs and draws their rectangles, but shows no way of finding them
P("U1 L3 SS pairs of 24", "factor_pairs", n=24)
P("U1 L3 SS 5 prime", "prime_test", "worked", n=5, solution=[
    "the only factor pair of 5 is 1 and 5",
    "one factor pair, 1 and the number itself: 5 is prime"])
P("U1 L3 SS 15 composite", "prime_test", "worked", n=15, solution=[
    "the factor pairs of 15 are 1 and 15, and 3 and 5",
    "two factor pairs: 15 is composite"])
for i, (a, b) in enumerate([(10, 6), (3, 6), (13, 6), (12, 4)]):
    P(f"U1 L4 WU {i+1}", "product", "review", a=a, b=b)
C("U1 L4 A1", "sorting by what the learner knows")
C("U1 L5 WU", "estimate asked as too low / about right / too high")
for n in [18, 30, 48, 50]:
    P(f"U1 L5 A1 {n}", "which_divide", n=n, sizes=[6, 8])
P("U1 L5 A2 a1", "packages_needed", k=10, n=50)
P("U1 L5 A2 a2 exact", "divides_test", k=8, n=50)
P("U1 L5 A2 a2", "packages_needed", k=8, n=50)
P("U1 L5 A2 b1", "packages_needed", k=10, n=72)
P("U1 L5 A2 b2", "packages_needed", k=8, n=72)
P("U1 L5 A2 b3", "common_multiple", a=10, b=8)
C("U1 L6 A1", "make a representation of the problem: no single answer")
P("U1 L6 A2 a", "multiples_upto", k=3, n=20)
P("U1 L6 A2 b", "multiples_upto", k=5, n=20)
P("U1 L6 A2 c", "factor_count", n=17)
P("U1 L6 A2 d", "numbers_with_factor_count", n=20, c=2)
P("U1 L6 A2 e", "numbers_with_factor_count", n=20, c=3)
P("U1 L6 A2 f", "most_factors_upto", n=20)
P("U1 L6 A2 g", "odd_factor_count_upto", n=20)
for i, (a, b) in enumerate([(12, 3), (30, 3), (60, 3), (72, 3)]):
    P(f"U1 L7 WU {i+1}", "quotient", "review", a=a, b=b)
for n in [10, 7, 50, 16, 35, 20, 19, 6]:
    P(f"U1 L7 A1 {n} factor", "factor_of", n=n)
    P(f"U1 L7 A1 {n} multiple", "multiple_of", k=n, above=0)
# the summary only states these four facts, without showing why they hold
P("U1 L7 SS 2 of 6", "divides_test", k=2, n=6)
P("U1 L7 SS 2 of 8", "divides_test", k=2, n=8)
P("U1 L7 SS 24 of 6", "divides_test", k=6, n=24)
P("U1 L7 SS 24 of 8", "divides_test", k=8, n=24)
# the summary only poses these questions; it answers none of them
for k in [6, 7, 8]:
    P(f"U1 L7 SS rows {k}", "divides_test", k=k, n=24)
P("U1 L7 SS lockers which", "multiples_upto", k=4, n=20)
P("U1 L7 SS lockers how many", "count_multiples_upto", k=4, n=20)
C("U1 L8", "open art design and analysis of a partner's design")
P("U1 PR A1 a", "rect_area", "review", r=3, c=6)
P("U1 PR A1 b", "rect_area", "review", r=4, c=7)
P("U1 PR A2 a", "rect_from_product", "review", a=3, b=5)
P("U1 PR A2 b", "rect_from_product", "review", a=4, b=8)
P("U1 PR A3 a", "divides_test", k=4, n=20)
P("U1 PR A3 b", "divides_test", k=6, n=20)
P("U1 PR A4", "factor_pairs", n=32)
for n in [37, 27, 77]:
    P(f"U1 PR A5 {n} pairs", "factor_pairs", n=n)
    P(f"U1 PR A5 {n} prime", "prime_test", n=n)
C("U1 PR A6", "rectangles drawn on a grid whose sizes the source's text does not give")
C("U1 PR A7", "exploration with the learner's own class and objects")
C("U1 PR A8", "exploration: the largest prime the learner can find")
P("U1 PR B1 a", "which_divide", n=60, sizes=[5, 6])
P("U1 PR B1 b", "which_divide", n=55, sizes=[5, 6])
P("U1 PR B2 a", "factor_pairs", n=36)
P("U1 PR B2 b", "factor_count", n=36)
P("U1 PR B2 c", "factors", n=15)
P("U1 PR B3", "divides_among", k=8, ns=[16, 28, 40, 54, 66, 72, 84, 96])
P("U1 PR B4 a", "multiples_upto", k=2, n=30)
P("U1 PR B4 b", "multiples_upto", k=3, n=30)
P("U1 PR B5", "most_factors_upto", n=100)

# ============================================================ Unit 2: Fraction Equivalence and Comparison
C("U2 L1 WU", "open: what the learner knows about one half")
P("U2 L1 A1 halves", "frac_model_make", n=1, d=2)
P("U2 L1 A1 fourths", "frac_model_make", n=1, d=4)
P("U2 L1 A1 eighths", "frac_model_make", n=1, d=8)
C("U2 L1 A1 notice", "open observations")
for p in [2, 3, 5]:
    P(f"U2 L1 A2 a {p}", "frac_model_read", model=M(p, 1))
for d in [6, 8, 10, 12]:
    P(f"U2 L1 A2 b {d}", "frac_model_make", n=1, d=d)
P("U2 L1 A2 c", "frac_compare", x="1/20", y="1/10")
C("U2 L2 WU", "which one doesn't belong")
for c, (p, s) in zip("ABCDEFGHIJKLM", [(8, 4), (3, 2), (5, 3), (8, 7), (10, 6), (6, 5), (8, 3), (6, 4), (5, 2), (4, 3), (10, 4), (12, 6), (12, 5)]):
    P(f"U2 L2 A1 diagram {c}", "frac_model_read", model=M(p, s))
P("U2 L2 A1 unmatched 6/6", "frac_model_make", n=6, d=6)
P("U2 L2 A1 unmatched 7/10", "frac_model_make", n=7, d=10)
for i, m in enumerate([M(2, 1, 2), M(4, 3), M(6, 4), M(8, 4), M(8, 6)]):
    P(f"U2 L2 A2 a{i+1}", "frac_model_read", model=m)
for i, (n, d) in enumerate([(2, 2), (4, 2), (5, 4), (10, 8)]):
    P(f"U2 L2 A2 b{i+1}", "frac_model_make", n=n, d=d)
P("U2 L2 A2 launch 3/4", "frac_model_make", "solved", n=3, d=4, solution=[
    "the strip in fourths",
    "3 of its fourths marked: 3/4"])
P("U2 L2 A2 launch 8/4", "frac_model_make", "solved", n=8, d=4, solution=[
    "two strips in fourths side by side, each strip 1 whole",
    "the fourths counted: 1/4, 2/4, ..., 8/4",
    "8 fourths, which is 2 wholes"])
for i, b in enumerate([100, 300, 370, 378]):
    P(f"U2 L3 WU {i+1}", "sum", a=136, b=b)
for d in [2, 3, 4, 5, 6, 8]:
    P(f"U2 L3 A1 strip {d}", "frac_model_read", model=M(d, 1))
for i, d in enumerate([4, 5, 6, 8, 10]):
    P(f"U2 L3 A1 compare {i+1}", "frac_compare", x=f"3/{d}", y=f"5/{d}")
P("U2 L3 A1 last", "frac_compare", x="7/3", y="10/3")
for i, n in enumerate([1, 2, 3, 4, 9]):
    P(f"U2 L3 A2 compare {i+1}", "frac_compare", x=f"{n}/3", y=f"{n}/5")
P("U2 L3 A2 b", "frac_compare", x="70/100", y="70/20")
P("U2 L3 A2 c", "frac_compare", x="4/10", y="4/6")
C("U2 L4 WU", "notice and wonder")
P("U2 L4 A1 tenths", "frac_model_make", n=1, d=10)
P("U2 L4 A1 twelfths", "frac_model_make", n=1, d=12)
P("U2 L4 A1 1/2=2/4", "equiv_test", "worked", x="1/2", y="2/4", solution=[
    "fraction strips of one length: halves and fourths",
    "one part of 1/2 is the same size as two parts of 1/4",
    "so 1/2 = 2/4"])
P("U2 L4 A1 1/2=3/6", "equiv_test", "worked", x="1/2", y="3/6", solution=[
    "fraction strips of one length: halves and sixths",
    "one part of 1/2 is the same size as three parts of 1/6",
    "so 1/2 = 3/6"])
for x in ["1/6", "2/10", "3/3"]:
    P(f"U2 L4 A1 equiv {x}", "equiv_any", x=x)
for t in [4, 5, 6]:
    P(f"U2 L4 A2 label {t}", "nl_label_ticks", line=NL(t, {0: "0", t - 1: "1"}))
for d in [6, 8, 10]:
    P(f"U2 L4 A2 choose 1/{d}", "nl_choose_line", x=f"1/{d}", lines=[3, 4, 5])
    P(f"U2 L4 A2 locate 1/{d}", "nl_locate", x=f"1/{d}", line=NL(d + 1, {0: "0", d: "1"}))
for x in ["2/3", "2/8", "2/5", "3/5", "4/6", "4/8", "4/10", "6/6", "6/10", "8/8"]:
    d = int(x.split("/")[1])
    P(f"U2 L4 A2 locate {x}", "nl_locate", x=x, line=NL(d + 1, {0: "0", d: "1"}))
S("U2 L4 A2 choose 1/6", [
    "3 × 2 = 6: each part of the line in thirds split into 2 makes 6 parts",
    "the line in thirds"])
S("U2 L4 A2 locate 4/10", [
    "on the line in tenths, count 4 marks from 0",
    "the point for 4/10 is at the 4th mark"])
for i, b in enumerate([2, 4, 8, 16]):
    P(f"U2 L5 WU {i+1}", "product", a=b, b=12)
P("U2 L5 A1 a1", "nl_names", line=NL(3, {0: "0", 2: "4/4"}, point=1))
P("U2 L5 A1 a2", "nl_names", line=NL(3, {0: "0", 2: "8/8"}, point=1))
P("U2 L5 A1 a3", "nl_names", line=NL(3, {0: "0", 2: "12/12"}, point=1))
for ref, line in [("a1", NL(5, {0: "0", 1: "1/4", 4: "4/4"}, point=1)), ("a2", NL(5, {0: "0", 4: "8/8"}, point=1)),
                  ("a3", NL(5, {0: "0", 4: "12/12"}, point=1)), ("b1", NL(6, {0: "0", 5: "5/5"}, point=1)),
                  ("b3", NL(6, {0: "0", 5: "100/100"}, point=1)), ("c1", NL(4, {0: "0", 3: "3/3"}, point=2)),
                  ("c2", NL(4, {0: "0", 3: "6/6"}, point=2)), ("c3", NL(4, {0: "0", 3: "12/12"}, point=2))]:
    P(f"U2 L5 A1 b {ref}", "nl_read", line=line)
C("U2 L5 A1 b a4, b2", "the source's description of these lines does not fix where the point is")
P("U2 L5 A2 a", "equiv_test", x="3/4", y="9/12")
P("U2 L5 A2 b", "equiv_test", x="7/8", y="3/4")
C("U2 L6 WU", "notice and wonder")
for ref, line, b in [("1", NL(21, {0: "0", 10: "1"}, point=9), "1"), ("2", NL(11, {0: "0", 5: "1", 10: "2"}, point=6), "1"),
                     ("3", NL(11, {0: "0", 4: "1/2"}, point=9), "1"), ("4", NL(11, {0: "0", 1: "1/4"}, point=5), "1"),
                     ("A3 1", NL(7, {0: "0", 6: "1"}, point=1), "1/2"), ("A3 2", NL(11, {0: "0", 1: "1/4"}, point=4), "1/2"),
                     ("A3 3", NL(11, {0: "0", 7: "7/8"}, point=3), "1/2"), ("A3 4", NL(7, {0: "0", 6: "1"}, point=2), "1/2")]:
    r = f"U2 L6 {'A1 ' + ref if not ref.startswith('A3') else ref}"
    P(f"{r} a", "nl_read", line=line)
    P(f"{r} b", "nl_vs_benchmark", line=line, b=b)
    P(f"{r} c", "nl_distance_to", line=line, b=b)
C("U2 L6 A2", "card sort; the cards are not in the source; the sentences to complete are explanations")
P("U2 L6 SS 2/10=1/5", "equiv_test", "worked", x="2/10", y="1/5", solution=[
    "fraction strips of equal length: 1 whole, the whole in 5 equal parts (fifths), the whole in 10 equal parts (tenths)",
    "splitting each of the 5 fifths in two makes 10 equal parts, tenths",
    "2 tenths line up with 1 fifth: 2/10 = 1/5"])
# the summary shows the line with some marks labelled (1/10, 1/5, 2/5, 3/5, 4/5), not how they are found
P("U2 L6 SS line", "nl_label_ticks", line=NL(11, {0: "0", 10: "1"}))
for i, (x, y) in enumerate([("4/8", "7/8"), ("3/4", "6/8"), ("2/6", "2/8"), ("6/3", "4/2")]):
    P(f"U2 L7 WU {i+1}", "equiv_test", x=x, y=y)
for i, m in enumerate([M(8, 2), M(6, 2), M(10, 2), M(12, 8)]):
    P(f"U2 L7 A1 a{i+1}", "frac_model_names", model=m)
for i, line in enumerate([NL(6, {0: "0", 5: "1"}, point=2), NL(11, {0: "0", 1: "1/4"}, point=3),
                          NL(11, {0: "0", 5: "1"}, point=6), NL(11, {0: "0", 1: "1/4"}, point=5)]):
    P(f"U2 L7 A1 b{i+1}", "nl_names", line=line)
C("U2 L7 A1 c", "a point of the learner's own choosing")
for x in ["3/2", "10/6", "4/3", "14/10"]:
    P(f"U2 L7 A2 {x}", "equiv_many", x=x, k=2)
C("U2 L8 WU", "estimate asked as too low / about right / too high")
P("U2 L8 A1 worked", "equiv_many", "worked", x="1/5", k=3, solution=[
    "number line from 0 to 1 in 5 equal parts, the point at 1/5",
    "the same line in 10 equal parts: the point is at 2/10",
    "in 15 equal parts: the point is at 3/15",
    "in 20 equal parts: the point is at 4/20",
    "1/5 = 2/10 = 3/15 = 4/20"])
P("U2 L8 A1 a", "equiv_test", x="8/10", y="4/5")
P("U2 L8 A1 b", "equiv_test", x="14/20", y="4/5")
P("U2 L8 A1 c", "equiv_many", "solved", x="6/5", k=3, solution=[
    "(6 × 2)/(5 × 2) = 12/10, (6 × 3)/(5 × 3) = 18/15, (6 × 4)/(5 × 4) = 24/20"])
P("U2 L8 A1 c way 2", "equiv_many", "solved", x="6/5", k=3, solution=[
    "the number lines in fifths, tenths, fifteenths and twentieths extended past 1 to show 6/5",
    "6 jumps of 2 tenths reach 12/10, 6 jumps of 3 fifteenths reach 18/15, 6 jumps of 4 twentieths reach 24/20",
    "6/5 = 12/10 = 18/15 = 24/20"])
for d in [9, 10, 12]:
    P(f"U2 L8 A2 a {d}", "equiv_with_denominator", x="2/3", d=d)
P("U2 L8 A2 b locate", "nl_locate", x="1/10", line=NL(11, {0: "0", 10: "1"}))
P("U2 L8 A2 b", "equiv_many", x="1/10", k=2)
P("U2 L8 A2 c", "equiv_with_denominator", x="1/10", d=100)
for i, (a, b) in enumerate([(10, 6), (10, 12), (10, 24), (5, 24)]):
    P(f"U2 L9 WU {i+1}", "product", a=a, b=b)
P("U2 L9 A1 Lin", "equiv_test", x="70/100", y="7/10")
P("U2 L9 A1 Clare", "equiv_test", x="70/100", y="3/5")
P("U2 L9 A2 poster", "equiv_test", x="1/5", y="2/10")
P("U2 L9 A2 new", "equiv_any", x="1/5")
C("U2 L9 A2 others", "the other posters' fractions are not in the source")
C("U2 L10 WU", "notice and wonder")
for k in [2, 3, 4, 5, 10]:
    P(f"U2 L10 A1 Elena x{k}", "equiv_scale", "worked", x="1/5", k=k, solution=[f"(1 × {k})/(5 × {k}) = {k}/{5 * k}"])
P("U2 L10 A1 b", "equiv_many", x="1/5", k=2)
P("U2 L10 A1 c", "equiv_many", x="1/8", k=5)
P("U2 L10 A2 a1", "equiv_test", x="5/2", y="10/8")
P("U2 L10 A2 a2", "equiv_test", x="2/6", y="4/12")
P("U2 L10 A2 b", "equiv_among", x="3/4", ys=["2/10", "6/8", "12/15", "30/40", "8/9", "12/20", "12/16", "15/20", "8/10", "24/32", "75/100", "60/80"])
C("U2 L11 WU", "which one doesn't belong")
P("U2 L11 A1 a", "nl_read", line=NL(13, {0: "0", 12: "1"}, point=8))
P("U2 L11 A1 b", "nl_names", line=NL(13, {0: "0", 12: "1"}, point=8))
P("U2 L11 A1 Kiran /4", "equiv_reduce", "worked", x="8/12", k=4, solution=["(8 ÷ 4)/(12 ÷ 4) = 2/3"])
P("U2 L11 A1 Kiran /2", "equiv_reduce", "worked", x="8/12", k=2, solution=["(8 ÷ 2)/(12 ÷ 2) = 4/6"])
P("U2 L11 A1 synth 9/12", "equiv_reduce", "solved", x="9/12", k=3, solution=[
    "number line from 0 to 1 in 12 equal parts",
    "the 12 parts put into groups of 3: 4 parts, each a fourth",
    "9 twelfths are 3 of those 4 parts: (9 ÷ 3)/(12 ÷ 3) = 3/4"])
P("U2 L11 A1 d 10/12", "equiv_any", x="10/12")
P("U2 L11 A1 d 18/12", "equiv_any", x="18/12")
for x in ["16/8", "40/10", "7/6", "90/100", "5/4"]:
    P(f"U2 L11 A2 {x}", "equiv_many", x=x, k=2)
C("U2 L11 A3", "card sort; the cards are not in the source")
# the summary shows the point labelled 2/3 and says equivalent fractions share a spot; no second name is found
P("U2 L11 SS line", "nl_names", line=NL(13, {0: "0", 12: "1"}, point=8))
P("U2 L11 SS x2", "equiv_scale", "worked", x="1/5", k=2, solution=[
    "(1 × 2)/(5 × 2) = 2/10"])
P("U2 L11 SS x4", "equiv_scale", "worked", x="1/5", k=4, solution=[
    "(1 × 4)/(5 × 4) = 4/20"])
P("U2 L11 SS /2", "equiv_reduce", "worked", x="8/12", k=2, solution=[
    "(8 ÷ 2)/(12 ÷ 2) = 4/6"])
P("U2 L11 SS /4", "equiv_reduce", "worked", x="8/12", k=4, solution=[
    "(8 ÷ 4)/(12 ÷ 4) = 2/3"])
C("U2 L12 WU", "estimate asked as too low / about right / too high")
TABLE = [[f"{n}/{d}" for d in [3, 5, 10, 12, 100]] for n in [2, 4, 7, 11, 26]]
for j, c in enumerate("ABCDE"):
    P(f"U2 L12 A1 a column {c}", "frac_greatest", xs=[row[j] for row in TABLE])
for i, row in enumerate(TABLE):
    P(f"U2 L12 A1 b row {i+1}", "frac_greatest", xs=row)
P("U2 L12 A1 c", "frac_greatest", xs=[x for row in TABLE for x in row])
for j, c in enumerate("ABCDE"):
    S(f"U2 L12 A1 a column {c}", [
        f"the fractions all have denominator {TABLE[0][j].split('/')[1]}: parts of the same size",
        "26 is the greatest numerator",
        f"{TABLE[4][j]} is the greatest"])
for i, row in enumerate(TABLE):
    S(f"U2 L12 A1 b row {i+1}", [
        f"the fractions all have numerator {row[0].split('/')[0]}",
        "1/3 > 1/5, 1/10, 1/12, 1/100: thirds are the greatest parts",
        f"{row[0]} is the greatest"])
S("U2 L12 A1 c", [
    "26/3 is the greatest in row 5 and in column A",
    "so 26/3 is the greatest"])
ALL = [x for row in TABLE for x in row]
P("U2 L12 A2 a", "frac_among_range", xs=ALL, below="1/2")
P("U2 L12 A2 b", "frac_among_range", xs=ALL, between=["1/2", "1"])
P("U2 L12 A2 c", "frac_among_range", xs=ALL, at_least="1")
for i, (x, y) in enumerate([("2/5", "7/10"), ("4/10", "7/12"), ("11/100", "4/3"), ("26/10", "11/12")]):
    P(f"U2 L12 A2 pair {i+1}", "frac_compare", x=x, y=y)
C("U2 L13 WU", "notice and wonder")
for i, (x, y) in enumerate([("2/10", "26/100"), ("2/5", "11/100"), ("2/3", "7/12"), ("4/5", "7/10"), ("11/5", "26/10"), ("11/3", "26/12")]):
    P(f"U2 L13 A1 {i+1}", "frac_compare", x=x, y=y)
P("U2 L13 A2 a1", "equiv_test", x="5/12", y="2/6")
for i, (x, y) in enumerate([("10/3", "44/12"), ("1/4", "25/100"), ("8/15", "3/5")]):
    P(f"U2 L13 A2 a{i+2}", "frac_compare", x=x, y=y)
for i, (x, y) in enumerate([("6/12", "4/6"), ("4/3", "7/6"), ("8/5", "400/100"), ("12/10", "35/5"), ("11/4", "17/8"), ("7/12", "4/3")]):
    P(f"U2 L13 A2 b{i+1}", "frac_compare", x=x, y=y)
for i, a in enumerate([119, 139, 159, 199]):
    P(f"U2 L14 WU {i+1}", "sum", a=a, b=a)
MYST = {"Andre": (["8/12", "3/6", "3/4", "3/2", "2/12"], [("gt", "1/3"), ("lt", "2/3"), ("lt", "1")]),
        "Tyler": (["2/6", "2/2", "2/4", "2/3", "2/5"], [("gt", "1/3"), ("lt", "1/2"), ("lt", "1")]),
        "Clare": (["4/3", "4/2", "3/4", "1/4", "2/10"], [("gt", "2/8"), ("lt", "11/6"), ("gt", "1")]),
        "Diego": (["2/8", "6/12", "6/8", "12/10", "11/12"], [("gt", "1/2"), ("lt", "1"), ("gt", "3/4")]),
        "Elena": (["3/12", "50/100", "4/10", "3/5", "7/5"], [("gt", "2/10"), ("lt", "1"), ("gt", "3/6")]),
        "Noah": (["18/10", "7/8", "3/5", "18/5", "150/100"], [("gt", "1/2"), ("lt", "25/10"), ("gt", "8/5")])}
for who, (xs, clues) in MYST.items():
    P(f"U2 L14 A1 {who}", "frac_meeting_clues", xs=xs, clues=clues)
for i, (x, y) in enumerate([("7/5", "23/10"), ("7/4", "23/12"), ("23/10", "7/4")]):
    P(f"U2 L14 A2 a{i+1}", "frac_compare", x=x, y=y)
P("U2 L14 A2 b", "compare_with_conversion", x="4/5", y="7/5", b_per_a=2)
C("U2 L15 WU", "open: what the learner knows about two numbers")
P("U2 L15 A1 a1", "frac_compare", x="4/3", y="13/12")
P("U2 L15 A1 a2", "frac_compare", x="4/3", y="7/5")
P("U2 L15 A1 Priya", "frac_compare", "worked", x="4/3", y="7/5", solution=[
    "(4 × 5)/(3 × 5) = 20/15, (7 × 3)/(5 × 3) = 21/15",
    "21/15 > 20/15, so 7/5 > 4/3"])
P("U2 L15 A1 Lin", "frac_compare", "worked", x="4/3", y="7/5", solution=[
    "(4 × 10)/(3 × 10) = 40/30, (7 × 6)/(5 × 6) = 42/30",
    "42/30 > 40/30, so 7/5 > 4/3"])
for i, (x, y) in enumerate([("5/6", "3/4"), ("2/3", "5/8"), ("2/6", "4/10"), ("7/4", "17/10")]):
    P(f"U2 L15 A2 a{i+1}", "common_denominator_pair", x=x, y=y)
for i, (x, y) in enumerate([("5/12", "3/8"), ("13/5", "11/6"), ("71/10", "34/5"), ("7/12", "49/100")]):
    P(f"U2 L15 A2 b{i+1}", "frac_compare", x=x, y=y)
for i, (a, b) in enumerate([(5, 6), (5, 12), (6, 12), (11, 12)]):
    P(f"U2 L16 WU {i+1}", "product", a=a, b=b)
C("U2 L16 A1", "card game; the cards are not in the source")
for i, xs in enumerate([["3/12", "2/4", "2/3", "1/8"], ["8/5", "5/6", "11/12", "11/10"], ["21/20", "9/10", "6/5", "101/100"], ["5/8", "2/5", "3/7", "3/6"]]):
    P(f"U2 L16 A2 {i+1}", "frac_order", xs=xs)
P("U2 L16 SS a", "frac_compare", "worked", x="3/8", y="6/10", solution=[
    "4/8 = 1/2, so 3/8 < 1/2",
    "5/10 = 1/2, so 6/10 > 1/2",
    "so 6/10 > 3/8"])
P("U2 L16 SS b", "frac_compare", "worked", x="3/4", y="4/6", solution=[
    "use 12 as the denominator: 3/4 = 9/12, 4/6 = 8/12",
    "9/12 > 8/12, so 3/4 > 4/6"])
C("U2 L17", "games the learners make up; where clips land is not in the source")
P("U2 PR A1 a", "frac_model_read", "review", model=M(3, 1))
P("U2 PR A1 b", "frac_model_read", "review", model=M(4, 1))
P("U2 PR A2", "frac_model_read", model=M(8, 1))
P("U2 PR A3", "nl_label_ticks", "review", line=NL(5, {0: "0", 4: "1"}))
P("U2 PR A4", "equiv_test", "review", x="1/2", y="2/4")
P("U2 PR A5 a", "frac_model_make", n=1, d=4)
P("U2 PR A5 b", "frac_compare", x="1/6", y="1/4")
P("U2 PR A6 a", "frac_model_read", model=M(10, 7))
P("U2 PR A6 b", "frac_model_make", n=2, d=10)
for i, (x, y) in enumerate([("1/8", "1/10"), ("4/10", "7/10"), ("4/5", "5/4")]):
    P(f"U2 PR A7 {i+1}", "frac_compare", x=x, y=y)
P("U2 PR A8", "equiv_pairs", d1=6, d2=12, k=3)
P("U2 PR A9", "nl_names", line=NL(11, {0: "0", 10: "1"}, point=6))
P("U2 PR A10 a", "frac_vs_benchmark", x="4/5", b="1/2")
P("U2 PR A10 b", "frac_vs_benchmark", x="4/5", b="1")
for d in [3, 5, 10]:
    P(f"U2 PR A11 {d}", "frac_model_make", n=1, d=d)
C("U2 PR A12", "relationships between strips to explain; no single answer")
P("U2 PR B1", "equiv_many", x="2/5", k=3)
P("U2 PR B2", "nl_between_marks", line=NL(11, {0: "0", 10: "1"}), between=[9, 10], nearer=9)
P("U2 PR B3", "equiv_test", x="10/3", y="40/12")
P("U2 PR B4", "equiv_many", x="10/6", k=2)
P("U2 PR B5 a", "equiv_scale", x="7/5", k=2)
P("U2 PR B5 b", "equiv_any", x="7/5")
P("U2 PR B6", "frac_meeting_conditions", equal_to="2/3", numerator_above=10, numerator_factor=8, numerator_pair=[8, 5])
C("U2 PR B7", "the learner writes clues for a fraction of their own")
C("U2 PR B8", "the diagram is not described in the source")
C("U2 PR B9", "the diagram is not described in the source")
for i, (x, y) in enumerate([("2/5", "2/6"), ("5/8", "7/8"), ("9/10", "103/100"), ("2/3", "10/15"), ("1/5", "22/100"), ("10/4", "45/20"), ("7/10", "3/5")]):
    P(f"U2 PR C{1 if i < 3 else 2 if i < 6 else 3} {i+1}", "frac_compare", x=x, y=y)
C("U2 PR C4", "asks why fractions of different units can't be compared: an explanation")
P("U2 PR C5", "frac_order", xs=["1/3", "5/12", "2/10", "15/8", "215/100", "7/4", "21/10"])
C("U2 PR C6", "asks whether a general pattern goes on: an explanation, no values")
P("U2 PR C7", "frac_between", x="2/5", y="3/8")

# ============================================================ Unit 3: Extending Operations to Fractions
P("U3 L1 WU", "groups_total", k=5, x="1/2")
C("U3 L1 A1 crackers", "the cracker pictures are not described in the source")
P("U3 L1 A1 eggs", "groups_total", "review", k=3, x=4)
P("U3 L1 A1 kiwi", "groups_total", k=5, x="1/2")
P("U3 L1 A1 pie", "groups_total", k=7, x="1/8")
P("U3 L1 A1 rice", "groups_total", k=8, x="1/3")
C("U3 L1 A2 story", "a story and drawing of the learner's own")
P("U3 L1 A2 a", "whole_times_frac", k=8, x="1/2")
P("U3 L1 A2 b", "whole_times_frac", k=7, x="1/5")
for i, (a, b) in enumerate([(3, 6), (3, 9), (6, 9), (12, 9)]):
    P(f"U3 L2 WU {i+1}", "product", a=a, b=b)
C("U3 L2 A1 sort", "card sort; the cards are not in the source")
P("U3 L2 A1 Han", "times_model_make", k=7, x="1/8")
C("U3 L2 A2 a, d", "the diagrams are not described in the source")
P("U3 L2 A2 b model", "times_model_make", k=6, x="1/3")
P("U3 L2 A2 b value", "whole_times_frac", k=6, x="1/3")
P("U3 L2 A2 c", "as_whole_times_unit", x="7/2")
P("U3 L2 A2 synth 3x1/5", "whole_times_frac", "solved", k=3, x="1/5", solution=[
    "diagram: 3 groups of 1/5",
    "3 shaded fifths: 3 × 1/5 = 3/5"])
for k in range(1, 7):
    P(f"U3 L3 A1 set A {k}", "whole_times_frac", k=k, x="1/8")
for d in range(3, 9):
    P(f"U3 L3 A1 set B {d}", "whole_times_frac", k=2, x=f"1/{d}")
for x in ["11/8", "13/8", "2/12", "2/15"]:
    P(f"U3 L3 A1 c {x}", "as_whole_times_unit", x=x)
P("U3 L3 A2 1", "whole_times_frac", k=5, x="1/10")
P("U3 L3 A2 2", "whole_times_frac", k=8, x="1/6")
P("U3 L3 A2 3", "times_missing_frac", k=4, p="4/5")
P("U3 L3 A2 4", "times_missing_frac", k=6, p="6/10")
P("U3 L3 A2 5", "times_missing_whole", x="1/4", p="3/4")
P("U3 L3 A2 6", "times_missing_whole", x="1/12", p="7/12")
C("U3 L3 A2 group", "fractions the learners choose for each other")
C("U3 L4 WU", "notice and wonder")
P("U3 L4 A1 a", "groups_total", k=5, x="3/4")
P("U3 L4 A1 b", "groups_total", k=2, x="5/4")
C("U3 L4 A1 diagrams", "the diagrams are not described in the source")
for i, (k, x) in enumerate([(2, "1/8"), (2, "3/8"), (2, "5/8"), (5, "3/12"), (6, "3/12"), (7, "3/12")]):
    P(f"U3 L4 A1 d{i+1}", "whole_times_frac", k=k, x=x)
P("U3 L4 A2 a", "times_model_make", k=4, x="2/5")
P("U3 L4 A2 a value", "whole_times_frac", k=4, x="2/5")
P("U3 L4 A2 b", "times_model_make", k=3, x="5/8")
P("U3 L4 A2 b value", "whole_times_frac", k=3, x="5/8")
for i, (k, x) in enumerate([(2, "1/6"), (2, "4/6"), (2, "5/6"), (4, "5/6")]):
    P(f"U3 L4 A2 c{i+1}", "whole_times_frac", k=k, x=x)
C("U3 L4 A2 Mai", "asks whether a general rule is right: an explanation")
S("U3 L4 A2 c2", [
    "diagram: 2 groups of 4/6",
    "8 sixths shaded: 2 × 4/6 = 8/6"])
P("U3 L4 LS 4x2/3", "whole_times_frac", "solved", k=4, x="2/3", solution=[
    "diagram: 4 wholes in thirds, 2 thirds shaded in each: 4 groups of 2 thirds",
    "4 × 2 = 8 thirds: 4 × 2/3 = 8/3"])
P("U3 L5 WU", "frac_model_read", model=M(3, 8, wholes=8))
for k in [12, 6, 4, 3, 2, 1]:
    P(f"U3 L5 A1 a {k}", "times_missing_frac", k=k, p="12/5")
P("U3 L5 A1 b", "frac_as_whole_times", "solved", x="6/7", ways=2, solution=[
    "the denominator stays 7; the whole number times the numerator must give 6",
    "6 × 1, 3 × 2, 2 × 3 and 1 × 6 all give 6",
    "6/7 = 6 × 1/7 = 3 × 2/7 = 2 × 3/7 = 1 × 6/7"])
EXPRS = {"A": (6, "1/10"), "B": (2, 4, "1/9"), "C": (4, "1/5"), "D": (3, 2, "1/10"), "E": (5, 2, "1/12"), "F": (2, 2, "1/5"), "G": (4, 4, "1/9"), "H": (10, "1/12"), "I": (4, "1/12")}
for c, e in EXPRS.items():
    if len(e) == 2:
        P(f"U3 L5 A2 a {c}", "whole_times_frac", k=e[0], x=e[1])
    else:
        P(f"U3 L5 A2 a {c}", "whole_whole_frac", a=e[0], b=e[1], x=e[2])
for x in ["4/5", "10/12", "6/10", "8/9"]:
    P(f"U3 L5 A2 b {x}", "frac_as_whole_times", x=x, ways=2)
for i, (l, r) in enumerate([("10/12", "5 × 2/12"), ("1 × 10/12", "5 × 2/12"), ("24/4", "6 × 3 × 1/4"), ("12 × 2 × 1/4", "8 × 3 × 1/4")]):
    P(f"U3 L6 WU {i+1}", "expr_compare", left=l, right=r)
RECIPE = {"bananas": 1, "butter": "2/3", "baking soda": "3/2", "sugar": "5/8", "eggs": 2, "flour": "5/2"}
for ing, x in RECIPE.items():
    P(f"U3 L6 A1 a {ing}", "groups_total", k=2, x=x)
P("U3 L6 A1 b", "groups_count", t="8/3", x="2/3")
for ing, x in RECIPE.items():
    if ing != "butter":
        P(f"U3 L6 A1 c {ing}", "groups_total", k=4, x=x)
for ref, g in [("milk Mon", (8, "1/10")), ("milk Tue", (2, 4, "1/10")), ("milk Wed", (4, 2, "1/10")), ("milk Thu", (4, 2, "1/10")),
               ("milk Sat", (2, 4, "1/10")), ("bread Tyler", (8, "1/10")), ("bread Lin", (2, 4, "1/10")), ("bread Noah", (4, 2, "1/10")),
               ("bread Priya and Andre", (4, 2, "1/10")), ("bread Mai and others", (2, 4, "1/10"))]:
    if len(g) == 2:
        P(f"U3 L6 A2 {ref}", "groups_total", k=g[0], x=g[1])
    else:
        P(f"U3 L6 A2 {ref}", "groups_of_groups_total", a=g[0], b=g[1], x=g[2])
P("U3 L6 SS 6x4", "groups_total", "worked", k=6, x=4, solution=[
    "6 × 4 is 6 groups of 4",
    "tape diagram: 6 equal parts, each labelled 4",
    "6 × 4 = 24"])
P("U3 L6 SS 6x1/4", "whole_times_frac", "worked", k=6, x="1/4", solution=[
    "6 × 1/4 is 6 groups of 1/4",
    "6 equal bars, each a whole of 4 equal parts with 1 part shaded",
    "tape diagram: 6 equal parts, each labelled 1/4",
    "6 × 1/4 = 6/4"])
P("U3 L6 SS 6x1/2", "whole_times_frac", "worked", k=6, x="1/2", solution=[
    "the whole number multiplies only the numerator; the denominator stays the same",
    "6 × 1/2 = 6/2"])
P("U3 L6 SS 2x4/5", "whole_times_frac", "worked", k=2, x="4/5", solution=[
    "the whole number multiplies only the numerator; the denominator stays the same",
    "2 × 4/5 = 8/5"])
# the summary states 5/4 = 5 × 1/4 as an example, without showing why
P("U3 L6 SS 5/4", "as_whole_times_unit", x="5/4")
P("U3 L6 SS 8/3", "frac_as_whole_times", "worked", x="8/3", ways=3, solution=[
    "8/3 = 8 × 1/3",
    "8 × 1/3 = 4 × 2 × 1/3",
    "4 × 2 × 1/3 = 4 × 2/3",
    "8/3 = 2 × 4/3"])
for ing, x in [("barley", "3/4"), ("celery", "5/4"), ("carrots", "6/4"), ("onions", "1"), ("broth", "2 1/4")]:
    P(f"U3 L7 A1 a {ing}", "count_unit_in", x=x, u="1/4")
    P(f"U3 L7 A1 b {ing}", "make_with_units", x=x, units=["3/4", "1/4"])
for k in [5, 4, 3, 2]:
    P(f"U3 L7 A2 a {k}", "frac_as_sum", x="9/5", k=k)
P("U3 L7 A2 b", "frac_as_sum", x="4/3", k=None)
C("U3 L7 A2 c", "asks whether every fraction can be written so: an explanation")
C("U3 L8 WU", "notice and wonder")
P("U3 L8 A1 a", "frac_as_sum", x="8/6", k=2)
C("U3 L8 A1 b", "asks which of two equations is right and why: both are; an explanation")
P("U3 L8 A1 c", "frac_as_sum", x="7/3", k=None)
P("U3 L8 A1 d", "to_mixed", x="7/3")
P("U3 L8 LS 10/8", "to_mixed", "solved", x="10/8", solution=[
    "10/8 = 8/8 + 2/8, and 8/8 is 1",
    "10/8 = 1 2/8"])
P("U3 L8 LS 20/8", "to_mixed", "solved", x="20/8", solution=[
    "16/8 is 2 wholes, and 4/8 more gives 20/8",
    "20/8 = 2 4/8"])
for i, (a, b) in enumerate([("5/8", "2/8"), ("1/8", "9/8"), ("11/8", "9/8"), ("2 1/8", "4/8"), ("1 2/5", "4/5")]):
    P(f"U3 L8 A2 {i+1}", "frac_sum", xs=[a, b])
for i, pt in enumerate([10, 11, 14, 12]):
    P(f"U3 L8 A3 {i+1}", "nl_read", line=NL(16, {0: "0", 3: "1"}, point=pt))
C("U3 L8 A3 jumps", "the first jump comes from a card not in the source")
for i, (l, r) in enumerate([("1/10 + 2/10 + 3/10", "1"), ("1 + 7/10", "3/10 + 4/10 + 10/10"), ("5/10 + 1", "6/10"), ("2/10 + 10/10", "1 + 1/5")]):
    P(f"U3 L9 WU {i+1}", "expr_compare", left=l, right=r)
P("U3 L9 A1 a", "frac_difference", x="11/6", y="7/6")
for i, end in enumerate([8, 6]):
    P(f"U3 L9 A1 b{i+1}", "nl_jump_size", line=NL(13, {0: "0", 6: "1", 12: "2", 11: "11/6"}), jump=[11, end])
P("U3 L9 A1 c", "nl_jump_size", line=NL(13, {0: "0", 6: "1", 12: "2", 11: "11/6"}), jump=[11, 5])
for i, y in enumerate(["2/3", "4/3", "1"]):
    P(f"U3 L9 A1 d{i+1}", "frac_difference", x="8/3", y=y)
S("U3 L9 A1 d3", [
    "number line in thirds: start at 8/3 and jump 3 thirds to the left",
    "land at 5/3: 8/3 − 1 = 5/3"])
P("U3 L9 A1 d3 way 2", "frac_difference", "solved", x="8/3", y="1", solution=[
    "1 = 3/3",
    "8/3 − 3/3 = 5/3"])
P("U3 L9 A1 d3 way 3", "frac_difference", "solved", x="8/3", y="1", solution=[
    "8/3 = 2 2/3",
    "2 2/3 − 1 = 1 2/3"])
for i, (x, y) in enumerate([("13/8", "2/8"), ("13/8", "6/8"), ("13/8", "1"), ("1 5/8", "7/8"), ("1 5/8", "1"), ("1 5/8", "1 4/8")]):
    P(f"U3 L9 A2 {i+1}", "frac_difference", x=x, y=y)
for i, pt in enumerate([7, 4, 1, 5]):
    P(f"U3 L9 A3 {i+1}", "nl_read", line=NL(16, {0: "0", 5: "1"}, point=pt))
C("U3 L9 A3 jumps", "the starting fraction comes from a card not in the source")
P("U3 L9 LS a", "frac_difference", "solved", x="11/8", y="7/8", solution=[
    "number line in eighths: start at 11/8 and move 7 spaces (7 eighths) to the left",
    "land at 4/8"])
P("U3 L9 LS a way 2", "frac_difference", "solved", x="11/8", y="7/8", solution=[
    "subtract the numerators: 11 eighths take away 7 eighths is 4 eighths",
    "4/8"])
P("U3 L9 LS b", "frac_difference", "solved", x="11/8", y="1", solution=[
    "1 is 8 eighths: start at 11/8 and move 8 spaces to the left",
    "land at 3/8"])
P("U3 L9 LS b way 2", "frac_difference", "solved", x="11/8", y="1", solution=[
    "1 = 8/8",
    "11/8 − 8/8 = 3/8"])
P("U3 L9 LS c", "frac_difference", "solved", x="11/8", y="1 1/8", solution=[
    "11/8 = 1 3/8",
    "subtract the whole numbers and the fractions separately: 1 − 1 = 0 and 3/8 − 1/8 = 2/8",
    "2/8"])
for i, (k, x) in enumerate([(2, "3/12"), (6, "3/12"), (12, "3/12"), (12, "30/12")]):
    P(f"U3 L10 WU {i+1}", "whole_times_frac", k=k, x=x)
for i, (k, v) in enumerate([(2, "1/2"), (6, "1 1/2"), (12, "3")]):
    S(f"U3 L10 WU {i+1}", ["4 groups of 3/12 make 1 whole", f"so {k} groups of 3/12 make {v}"])
for y in ["1/4", "5/4", "1 1/4", "2 2/4"]:
    P(f"U3 L10 A1 a {y}", "take_away", x="3", y=y)
for y in ["1/3", "5/3", "2 2/3"]:
    P(f"U3 L10 A1 b {y}", "take_away", x="4", y=y)
C("U3 L10 A2 sort", "card sort; the cards are not in the source")
for i, (x, y) in enumerate([("1", "5/8"), ("2", "7/8"), ("3", "9/8")]):
    P(f"U3 L10 A2 {i+1}", "frac_difference", x=x, y=y)
C("U3 L11 WU", "which one doesn't belong")
P("U3 L11 A1 a", "missing_part", whole="9 4/8", part="7/8")
P("U3 L11 A1 b Elena", "missing_part", whole="9 4/8", part="5 1/8")
P("U3 L11 A1 b Andre", "missing_part", whole="9 4/8", part="3 5/8")
P("U3 L11 A1 c", "compare_difference", a="5 1/8", b="3 5/8")
P("U3 L11 A2 worked", "frac_difference", "worked", x="9 4/8", y="7/8", solution=[
    "9 4/8 = 8 + 1 + 4/8 = 8 + 8/8 + 4/8 = 8 + 12/8",
    "8 + 12/8 − 7/8 = 8 + 5/8",
    "= 8 5/8"])
for i, (x, y) in enumerate([("9 4/8", "5 1/8"), ("9 4/8", "3 5/8"), ("5 1/8", "3 5/8")]):
    P(f"U3 L11 A2 {i+2}", "frac_difference", x=x, y=y)
for i, y in enumerate(["3/8", "5/8", "2", "1 7/8"]):
    P(f"U3 L12 WU {i+1}", "frac_difference", x="2 3/8", y=y)
P("U3 L12 A1 a1", "frac_missing_addend", b="2/6", s="1 1/6")
P("U3 L12 A1 a2", "frac_missing_addend", a="2 4/5", s="7 1/5")
P("U3 L12 A1 a3", "frac_difference", x="3", y="2 1/3")
P("U3 L12 A1 a4", "frac_difference", x="4 1/12", y="2 5/12")
C("U3 L12 A1 b-c", "describe and compare first steps: explanations")
C("U3 L12 A2 sort", "sorting by whether decomposing helps: a judgment, no single answer")
for i, (op, x, y) in enumerate([("-", "18/5", "7/5"), ("+", "1/6", "9/6"), ("-", "7", "1 3/8"), ("+", "102/100", "5 27/100"), ("+", "2 5/12", "6/12"),
                                ("-", "6 1/10", "6/10"), ("+", "3 8/100", "4 93/100"), ("-", "5", "17/12"), ("+", "1 3/10", "6/10"), ("-", "17/8", "1 7/8")]):
    if op == "+":
        P(f"U3 L12 A2 {i+1}", "frac_sum", xs=[x, y])
    else:
        P(f"U3 L12 A2 {i+1}", "frac_difference", x=x, y=y)
C("U3 L13 WU", "notice and wonder")
C("U3 L13 A1", "measuring the group's own pencils")
D1 = ["1 3/4", "2 1/4", "5 1/4", "5 1/4", "4 2/4", "4 2/4", "6 1/4", "6 3/4", "6 3/4", "6 3/4"]
D2 = ["1 6/8", "2 2/8", "5 2/8", "5 3/8", "4 4/8", "4 4/8", "6 6/8", "6 6/8", "6 6/8", "6 3/8"]
P("U3 L13 A2 a", "line_plot_make", data=D1)
P("U3 L13 A2 b", "data_mode", data=D1)
C("U3 L13 A2 c", "questions of the learner's own")
P("U3 L13 A2 d", "line_plot_make", data=D2)
P("U3 L13 A2 e", "data_mode", data=D2)
C("U3 L13 A2 f", "why lengths changed: an explanation")
P("U3 L13 A2 g", "data_range", data=D2)
NOAH = ["1 6/8"] + ["3 4/8"] * 2 + ["4 4/8", "4 6/8"] + ["5 2/8"] * 2 + ["5 4/8", "5 6/8"] + ["6 2/8"] * 5 + ["6 4/8"] * 3
P("U3 L13 A3 a", "data_precision", data=NOAH)
P("U3 L13 A3 b", "data_count_at", data=NOAH, v="6 1/4")
P("U3 L13 A3 c", "data_min_max", data=NOAH, which="least")
P("U3 L13 A3 d", "data_range", data=NOAH)
P("U3 L13 A3 e", "data_range", data=NOAH[1:])
P("U3 L13 A3 f", "data_trim_range", data=NOAH, k=10, r="1 1/2")
C("U3 L14 WU", "notice and wonder")
SHOES = ["7 6/8"] + ["8"] * 3 + ["8 1/8"] + ["8 2/8"] * 3 + ["8 4/8"] * 5 + ["8 5/8"] * 3 + ["9 1/8", "9 5/8"] + ["9", "9 1/8", "8 6/8", "7 6/8", "9 2/8", "8 1/8"]
P("U3 L14 A1 a", "line_plot_make", data=["9", "9 1/8", "8 6/8", "7 6/8", "9 2/8", "8 1/8"])
P("U3 L14 A1 b", "data_min_max", data=SHOES, which="greatest")
P("U3 L14 A1 c", "data_min_max", data=SHOES, which="least")
P("U3 L14 A1 d", "data_range", data=SHOES)
P("U3 L14 A1 e", "take_away", "solved", x="9", y="7/8", solution=[
    "on the number line, start at 9 and move by eighths 7 times to the left",
    "land at 8 1/8"])
GROWN = {"A": "5/4", "B": "7/8", "C": "3/4", "D": "1/2", "E": "1 2/8", "F": "1", "G": "1 1/8", "H": "6/8", "I": "1 1/4", "J": "5/8"}
P("U3 L14 A2 a", "line_plot_missing", table=GROWN, plot={"4/8": 1, "6/8": 2, "7/8": 1, "8/8": 1, "10/8": 2})
P("U3 L14 A2 b", "change_start", end="9 1/8", change="1 2/8")
P("U3 L14 A2 c", "change_end", start="7 6/8", change="7/8")
P("U3 L14 A2 d", "off_by", x="1 1/8", d="3/8")
C("U3 L14 A2 e", "how the error affects the plot: an explanation")
# the summary states each sum, without showing how it is found or checked
for i, k in enumerate([2, 2, 3]):
    P(f"U3 L14 SS 6/10 way {i+1}", "frac_as_sum", x="6/10", k=k)
P("U3 L14 SS 17/10", "to_mixed", "worked", x="17/10", solution=[
    "17/10 = 10/10 + 7/10",
    "= 1 + 7/10",
    "= 1 7/10"])
P("U3 L14 SS 1 2/5 - 3/5", "frac_difference", "worked", x="1 2/5", y="3/5", solution=[
    "1 2/5 = 1 + 2/5 = 5/5 + 2/5 = 7/5",
    "7/5 − 3/5 = 4/5"])
C("U3 L15 WU", "which one doesn't belong")
P("U3 L15 A1 a", "compare_difference", a="55 1/2", b="21 1/4")
P("U3 L15 A1 b", "compare_difference", a="55 1/2", b="32 3/8")
P("U3 L15 A1 c", "sum_vs", xs=["21 1/4", "32 3/8", "55 1/2"], limit="109")
P("U3 L15 A2 a", "sum_vs", xs=["1/2", "1/3", "1/6"], limit="1")
P("U3 L15 A2 b", "make_with_units", x="1 1/2", units=["1/6", "1/3"])
P("U3 L15 A2 c", "make_with_units", x="1 1/3", units=["1/6", "1/2"])
C("U3 L16 WU", "notice and wonder")
for x, d in [("1/10", 100), ("4/10", 100), ("6/10", 100), ("50/100", 10), ("90/100", 10), ("12/10", 100), ("200/100", 10), ("2 3/10", 100), ("125/100", 10)]:
    P(f"U3 L16 A1 a {x}", "equiv_with_denominator", x=x, d=d)
C("U3 L16 A1 a j", "a pair of the learner's own")
P("U3 L16 A1 b1", "frac_between", x="50/100", y="60/100")
P("U3 L16 A1 b2", "frac_between", x="3/10", y="4/10")
P("U3 L16 A2 a", "frac_sum", xs=["2/10", "5/100"])
P("U3 L16 A2 b", "nl_jump_size", line=NL(11, {0: "0", 10: "1"}), jump=[2, 7])
for i, (x, y) in enumerate([("5/10", "1/10"), ("50/100", "10/100"), ("5/10", "30/100"), ("15/100", "4/10")]):
    P(f"U3 L16 A2 c{i+1}", "frac_sum", xs=[x, y])
C("U3 L17 WU", "which one doesn't belong")
C("U3 L17 A1", "card sort; the cards are not in the source")
P("U3 L17 A2 launch", "expr_compare", "solved", left="1/2 + 4/2", right="2", solution=[
    "1/2 + 4/2 = 5/2",
    "5/2 is not 2: not equal"])
for i, (a, b, s) in enumerate([("10/100", None, "30/100"), (None, "2/10", "80/100"), ("7/10", None, "94/100"), ("9/100", None, "8/10"),
                               ("16/100", "4/10", None), (None, "14/10", "172/100"), ("20/100", None, "28/100"), ("110/100", None, "15/10"),
                               ("61/100", "3/10", None), ("9/10", None, "170/100"), (None, "72/100", "102/100"), ("15/100", None, "1 55/100")]):
    if s is None:
        P(f"U3 L17 A2 {i+1}", "frac_sum", xs=[a, b])
    elif a is None:
        P(f"U3 L17 A2 {i+1}", "frac_missing_addend", b=b, s=s)
    else:
        P(f"U3 L17 A2 {i+1}", "frac_missing_addend", a=a, s=s)
C("U3 L17 A3", "card game; the cards are not in the source")
for i, xs in enumerate([[54, 2, 18], [61, 104, 39], [25, 63, 75, 7], [50, 106, 19, 101]]):
    P(f"U3 L18 WU {i+1}", "sum_many", "review", xs=xs)
THICK = {"1c": "12/100", "10c": "22/100", "1p": "16/100", "2p": "14/100", "5p": "2/10", "20p": "25/100"}
DIEGO = {"1c": 3, "10c": 0, "1p": 0, "2p": 0, "5p": 1, "20p": 2}
LIN = {"1c": 1, "10c": 1, "1p": 1, "2p": 1, "5p": 1, "20p": 1}
pairs = lambda who, keys: [[who[k], THICK[k]] for k in keys if who[k]]
P("U3 L18 A1 a", "collections_compare", a=pairs(DIEGO, ["1c", "10c"]), b=pairs(LIN, ["1c", "10c"]))
P("U3 L18 A1 b", "collections_compare", a=pairs(DIEGO, ["1p", "2p", "5p", "20p"]), b=pairs(LIN, ["1p", "2p", "5p", "20p"]))
P("U3 L18 A1 c", "collections_compare", a=pairs(DIEGO, list(THICK)), b=pairs(LIN, list(THICK)))
P("U3 L18 A1 d", "collections_total_vs", xs=pairs({k: DIEGO[k] + LIN[k] for k in THICK}, list(THICK)), limit="2")
for i, xs in enumerate([["2/100", "13/10", "1/10", "8/100"], ["50/10", "16/100", "2/10"], ["3/10", "4/100", "7/10", "26/100"],
                        ["4/100", "3 2/10", "1 5/10"], ["1 1/10", "5 2/100", "78/100"], ["2 7/10", "2/100", "8/10"]]):
    P(f"U3 L18 A2 {i+1}", "frac_sum", xs=xs)
P("U3 L18 SS a", "frac_sum", "worked", xs=["4/10", "30/100"], solution=[
    "4/10 = 40/100",
    "find 40/100 + 30/100"])
P("U3 L18 SS a way 2", "frac_sum", "worked", xs=["4/10", "30/100"], solution=[
    "30/100 = 3/10",
    "find 4/10 + 3/10"])
P("U3 L18 SS b", "frac_sum", "worked", xs=["6/100", "2/10", "74/100"], solution=[
    "rearranged: 6/100 + 74/100 + 2/10",
    "the hundredths first: 6/100 + 74/100 = 80/100, giving 80/100 + 2/10",
    "80/100 = 8/10: find 8/10 + 2/10"])
P("U3 L18 SS b way 2", "frac_sum", "worked", xs=["6/100", "2/10", "74/100"], solution=[
    "rearranged: 6/100 + 74/100 + 2/10",
    "the hundredths first: 6/100 + 74/100 = 80/100, giving 80/100 + 2/10",
    "2/10 = 20/100: find 80/100 + 20/100"])
C("U3 L19 WU", "notice and wonder")
C("U3 L19 A1", "the sizes of the three designs are not given in the source's text")
P("U3 L19 A2 a", "frac_sum", xs=["24/100", "14/10", "24/100"])
P("U3 L19 A2 b1", "frac_sum", xs=["6/100", "65/100", "1 2/100", "41/100", "24/100"])
P("U3 L19 A2 b2", "expr_value", expr="(2 × 14/10) + (2 × 6/100)")
C("U3 L19 A2 c", "a question of the learner's own")
C("U3 L19 A3", "cards not in the source")
C("U3 L20", "which one doesn't belong; estimates; a design of the learner's own")
P("U3 PR A1", "frac_model_read", "review", model=M(6, 4))
P("U3 PR A2 a", "nl_locate", "review", x="3/4", line=NL(3, {0: "0", 1: "1", 2: "2"}))
P("U3 PR A2 b", "nl_locate", "review", x="6/4", line=NL(3, {0: "0", 1: "1", 2: "2"}))
P("U3 PR A3 a", "rect_area", "review", r=4, c=5)
P("U3 PR A3 b", "rect_area", "review", r=3, c=7)
P("U3 PR A4", "line_plot_make", "review", data=["2 1/4", "1 1/2", "2 2/4", "3", "3 2/4", "2", "2 1/4", "2 1/4", "2 3/4", "2", "2 1/4", "3"])
P("U3 PR A5 a", "times_model_read", model={"groups": 5, "each": "1/2"})
P("U3 PR A5 b", "times_model_read", model={"groups": 4, "each": "1/3"})
P("U3 PR A6", "groups_total", k=5, x="1/4")
P("U3 PR A7 a", "groups_total", k=7, x="1/2")
P("U3 PR A7 b", "times_model_make", k=7, x="1/2")
P("U3 PR A8 a", "times_model_make", k=3, x="7/8")
P("U3 PR A8 b", "whole_times_frac", k=3, x="7/8")
for x in ["1/3", "2/3", "5/3"]:
    P(f"U3 PR A9 {x}", "times_missing_whole", x=x, p="10/3")
P("U3 PR A10", "groups_total", k=7, x="5/8")
C("U3 PR A11", "measuring the learner's own workbook")
P("U3 PR A12", "frac_as_whole_times", x="48/5", ways=None)
P("U3 PR B1 a", "frac_as_sum", x="4/3", k=None)
P("U3 PR B1 b", "frac_as_sum", x="9/8", k=None)
P("U3 PR B2", "frac_as_sum", x="7/4", k=None)
P("U3 PR B3 a", "nl_jump_size", line=NL(16, {0: "0", 5: "1", 10: "2", 15: "3"}), jump=[13, 9])
P("U3 PR B3 b", "frac_difference", x="13/5", y="4/5")
P("U3 PR B3 c", "frac_difference", x="9/4", y="3/4")
P("U3 PR B4", "frac_difference", x="2", y="3/4")
P("U3 PR B5", "missing_part", whole="18 1/4", part="2 3/4")
C("U3 PR B6", "whether decomposing helps: a judgment, no single answer")
P("U3 PR B7 a", "compare_difference", a="8 5/8", b="3 6/8")
P("U3 PR B7 b", "sum_vs", xs=["8 5/8", "3 6/8"], limit="12 1/8")
P("U3 PR B8", "make_with_units", x="2 3/4", units=["1/4", "3/4"])
C("U3 PR B9", "predicting from a table whose steps are not regular: no single answer")
P("U3 PR C1", "collections_total", xs=[[2, "1/2"], [2, "1/4"], [2, "1/8"]])
for i, (x, y) in enumerate([("1/10", "3/100"), ("24/100", "4/10"), ("7/10", "13/100")]):
    P(f"U3 PR C2 {i+1}", "frac_sum", xs=[x, y])
for i, (x, y) in enumerate([("3/10", "7/100"), ("13/10", "7/100"), ("30/100", "7/10")]):
    P(f"U3 PR C3 {i+1}", "sum_vs", xs=[x, y], limit="1")
P("U3 PR C4", "subset_sum", sizes=["12/100", "22/100", "16/100", "14/100", "2/10", "25/100"], k=3, t="50/100")
P("U3 PR C5 a", "make_with_units", x="2", units=["1/2", "1/3", "1/4", "1/6"], all_used=True)
P("U3 PR C5 b", "make_with_units", x="2", units=["1/2", "1/3", "1/4", "1/6"])
P("U3 PR C6 a", "count_combinations", x="89/100", units=["1/10", "1/100"])
P("U3 PR C6 b", "count_combinations", x="89/100", units=["1/10", "5/100", "1/100"])

# ============================================================ Unit 4: From Hundredths to Hundred-thousands
C("U4 L1 WU", "notice and wonder")
P("U4 L1 WU synth", "frac_model_read", "solved", model=M(100, 6), solution=[
    "the large square is 100 small squares, 6 of them shaded",
    "6/100 shaded"])
for c, s in zip("abcdef", [5, 63, 30, 100, 97, 0]):
    P(f"U4 L1 A1 a {c}", "frac_model_read", model=M(100, s))
    P(f"U4 L1 A1 c {c}", "model_decimal", model=M(100, s))
C("U4 L1 A1 b", "a shading of the learner's own")
# the page states these two decimals as examples of the notation, without working
P("U4 L1 A1 worked 0.01", "model_decimal", model=M(100, 1))
P("U4 L1 A1 worked 0.10", "model_decimal", model=M(100, 10))
for c, s in zip("ab", [133, 120]):
    P(f"U4 L1 A1 d {c} fraction", "frac_model_read", model=M(100, s, wholes=2))
    P(f"U4 L1 A1 d {c} decimal", "model_decimal", model=M(100, s, wholes=2))
for c, s in zip("abc", [2, 22, 79]):
    P(f"U4 L1 A2 a {c} fraction", "frac_model_read", model=M(100, s))
    P(f"U4 L1 A2 a {c} decimal", "model_decimal", model=M(100, s))
    P(f"U4 L1 A2 a {c} words", "dec_words", x=f"0.{s:02d}")
P("U4 L1 A2 b a", "dec_model_make", x="0.78")
P("U4 L1 A2 b a fraction", "decimal_to_fraction", x="0.78")
for c, x in zip("bcd", ["8/10", "55/100", "107/100"]):
    P(f"U4 L1 A2 b {c}", "frac_model_make", n=int(x.split("/")[0]), d=int(x.split("/")[1]))
    P(f"U4 L1 A2 b {c} decimal", "to_decimal", x=x)
P("U4 L1 A2 b e", "dec_model_make", x="1.6")
P("U4 L1 A2 b e fraction", "decimal_to_fraction", x="1.6")
P("U4 L1 A2 c", "dec_equal_test", "solved", x="0.60", y="0.6", solution=[
    "0.6 is six tenths; 0.60 is sixty hundredths",
    "six tenths is equivalent to sixty hundredths, so 0.6 = 0.60"])
P("U4 L2 WU 1", "equiv_test", x="50/100", y="5/10")
P("U4 L2 WU 2", "equiv_test", x="20/10", y="20/100")
P("U4 L2 WU 3", "expr_compare", left="2", right="1 + 90/100")
P("U4 L2 WU 4", "equiv_test", x="3 1/10", y="31/10")
C("U4 L2 A1 sort", "card sort; the cards are not in the source")
P("U4 L2 A1 b", "dec_equal_test", x="0.20", y="0.2")
for i, (x, y) in enumerate([("50/100", "0.50"), ("0.05", "0.5"), ("0.3", "3/10"), ("0.3", "30/100"), ("0.3", "0.30"), ("1.1", "1.10"), ("3.06", "3.60"), ("2.70", "0.27")]):
    P(f"U4 L2 A2 a{i+1}", "dec_equal_test", x=x, y=y)
for x in ["0.05", "0.5", "0.50"]:
    P(f"U4 L2 A2 b {x}", "nl_locate", x=x, line=NL(11, {0: "0", 10: "1"}))
C("U4 L3 WU", "which one doesn't belong")
LINE13 = NL(13, {0: "0", 10: "1"})
P("U4 L3 A1 a", "nl_label_ticks", line=LINE13)
XS = ["0.10", "0.40", "0.80", "1.10", "0.15", "0.45", "0.75", "1.05"]
for x in XS:
    P(f"U4 L3 A1 b {x}", "nl_locate", x=x, line=LINE13)
P("U4 L3 A1 c greatest", "greatest_least", xs=XS, which="greatest")
P("U4 L3 A1 c least", "greatest_least", xs=XS, which="least")
for x in ["0.24", "0.96", "0.61", "1.12", "0.08"]:
    P(f"U4 L3 A1 d {x}", "nl_locate", x=x, line=LINE13)
C("U4 L3 A1 e", "comparison statements of the learner's own choosing")
LA = NL(11, {0: "0", 1: "0.1"}, point=4)
P("U4 L3 A2 a", "nl_read", line=LA)
P("U4 L3 A2 b", "nl_vs_benchmark", line=LA, b="0.50")
P("U4 L3 A2 c", "nl_vs_benchmark", line=NL(11, {0: "0", 1: "0.1"}), between=[5, 6], nearer=6, b="0.06")
P("U4 L3 A2 d", "nl_between_marks", line=NL(11, {0: "0", 1: "0.1"}), between=[5, 6], nearer=6)
for i, (x, y) in enumerate([("0.51", "0.09"), ("0.19", "0.91"), ("0.45", "0.54"), ("0.62", "0.26"), ("1.02", "0.95"), ("0.3", "0.30"), ("4.01", "4.10")]):
    P(f"U4 L3 A2 e{i+1}", "dec_compare", x=x, y=y)
C("U4 L4 WU", "estimate asked as too low / about right / too high")
P("U4 L4 A1 a", "dec_order", xs=["1.08", "0.08", "0.80", "0.9", "0.45", "0.54"], order="ascending")
P("U4 L4 A1 b", "dec_order", xs=["1.25", "0.95", "0.4", "0.09", "12.05", "0.25"], order="descending")
TIMES = ["48.37", "49.3", "48.7", "49.26", "49.07", "49.28", "48.83", "49.05"]
P("U4 L4 A2 a", "dec_order", xs=TIMES, order="ascending")
P("U4 L4 A2 b", "nth_in_order", xs=TIMES, k=2)
P("U4 L4 A2 c", "nth_in_order", xs=TIMES, k=6)
for i, (x, y) in enumerate([("5/10", "50/100"), ("5/10", "55/100"), ("6/10", "50/100"), ("6/10", "65/100")]):
    P(f"U4 L5 WU {i+1}", "frac_sum", xs=[x, y])
C("U4 L5 A1", "cards not in the source; statements of the learner's own")
JUMPS = ["8.13", "8.35", "8.7", "8.79", "8.24", "8.6", "8.87"]
P("U4 L5 A2 a least", "greatest_least", xs=JUMPS, which="least")
P("U4 L5 A2 a greatest", "greatest_least", xs=JUMPS, which="greatest")
P("U4 L5 A2 b", "mixed_order", xs=["8.87", "8 9/10", "8 58/100", "8 95/100"], order="descending")
# the summary's table pairs each fraction with its decimal, without showing how one gives the other
for x in ["4/100", "23/100", "5/10", "50/100", "17/10", "170/100"]:
    P(f"U4 L5 SS {x}", "to_decimal", x=x)
P("U4 L5 SS 0.5=0.50", "dec_equal_test", "worked", x="0.5", y="0.50", solution=[
    "0.5 = 5/10 and 0.50 = 50/100",
    "5/10 and 50/100 are equivalent, so 0.5 = 0.50"])
P("U4 L5 SS 1.7=1.70", "dec_equal_test", "worked", x="1.7", y="1.70", solution=[
    "1.7 = 17/10 and 1.70 = 170/100",
    "17/10 and 170/100 are equivalent, so 1.7 = 1.70"])
P("U4 L5 SS 0.24>0.08", "dec_compare", "worked", x="0.24", y="0.08", solution=[
    "0.24 = 24/100, between 20/100 and 30/100 (between 2/10 and 3/10)",
    "number line from 0 by tenths, 1 at the eleventh mark, points at 0.08, 0.24, 0.61, 0.96 and 1.12",
    "0.24 is to the right of 0.08: 0.24 > 0.08"])
P("U4 L5 SS 0.24<0.61", "dec_compare", "worked", x="0.24", y="0.61", solution=[
    "0.24 = 24/100, between 20/100 and 30/100 (between 2/10 and 3/10)",
    "number line from 0 by tenths, 1 at the eleventh mark, points at 0.08, 0.24, 0.61, 0.96 and 1.12",
    "0.24 is to the left of 0.61: 0.24 < 0.61"])
C("U4 L6 WU", "open: what the learner knows about 1,000")
C("U4 L6 A1", "digit cards dealt by the teacher")
for n in [800, 1000, 1500, 2000, 3000, 6400, 9000, 9900, 10000]:
    P(f"U4 L6 A2 {n}", "units_in", n=n, u=100)
for i, (s, st) in enumerate([(5000, 1000), (9500, 100), (9950, 10), (9995, 1)]):
    P(f"U4 L7 A1 a{i+1}", "count_by", start=s, step=st, k=5)
for d in [1, 1000, 10, 100]:
    P(f"U4 L7 A1 b {d}", "less_by", n=10000, d=d)
for n in [20000, 90000, 11000, 27000, 98000]:
    P(f"U4 L7 A2 a {n}", "units_in", n=n, u=1000)
for n in [10000, 20000, 90000, 11000, 27000, 98000]:
    P(f"U4 L7 A2 b {n} words", "number_words", n=n)
    P(f"U4 L7 A2 c {n}", "units_in", n=n, u=10000)
P("U4 L7 A2 d thousands", "digit_place_among", ns=[20500, 51300, 82050, 5970], g=5, place="thousands")
P("U4 L7 A2 d ten-thousands", "digit_place_among", ns=[20500, 51300, 82050, 5970], g=5, place="ten-thousands")
P("U4 L8 WU", "blocks_value", blocks=[1, 3, 2, 5], cube=1)
P("U4 L8 A1 a", "blocks_for", n=15710, cube=1)
P("U4 L8 A1 b", "block_values", cube=10)
for n in [15710, 23000, 58100, 69470, 100000]:
    P(f"U4 L8 A1 c {n}", "blocks_for", n=n, cube=10)
P("U4 L8 A2 a", "blocks_value", blocks=[1, 3, 2, 5], cube=1)
P("U4 L8 A2 b", "blocks_value", blocks=[1, 3, 2, 5], cube=10)
C("U4 L8 A2 c", "comparison statements of the learner's own")
P("U4 L8 A3 a", "blocks_value", blocks=[4, 9, 8, 3], cube=10)
P("U4 L8 A3 b", "blocks_value", blocks=[10, 20, 4, 5], cube=10)
P("U4 L9 WU 1", "expr_compare", left="4,000 + 600 + 70,000", right="70,460")
P("U4 L9 WU 2", "expr_compare", left="900,000 + 20,000 + 3,000", right="920,000 + 3,000")
P("U4 L9 WU 3", "expr_compare", left="80,000 + 800 + 8,000", right="800,000 + 80 + 8")
C("U4 L9 A1 sort", "card sort; the cards are not in the source")
for n in [4620, 46200, 462000]:
    P(f"U4 L9 A1 a {n}", "expanded", n=n)
    P(f"U4 L9 A1 b {n}", "digit_value", n=n, g=4)
C("U4 L9 A1 c", "statements of the learner's own")
P("U4 L9 A1 d", "digit_value_ratio", "solved", a=46200, b=462000, g=2, solution=[
    "the 2 in 46,200 has value 200; the 2 in 462,000 has value 2,000",
    "2,000 = 200 × 10: ten times"])
P("U4 L9 A2 784003 expanded", "expanded", n=784003)
P("U4 L9 A2 784003 words", "number_words", n=784003)
P("U4 L9 A2 row 2 standard", "from_expanded", terms=[50000, 9000, 300, 60, 1])
P("U4 L9 A2 row 2 words", "number_words", n=59361)
P("U4 L9 A2 row 3 standard", "words_number", words="eight hundred three thousand, ninety-nine")
P("U4 L9 A2 row 3 expanded", "expanded", n=803099)
P("U4 L9 A2 310060 expanded", "expanded", n=310060)
P("U4 L9 A2 310060 words", "number_words", n=310060)
P("U4 L9 A2 row 5 standard", "words_number", words="nine hundred thirty-four thousand, nine hundred")
P("U4 L9 A2 row 5 expanded", "expanded", n=934900)
P("U4 L9 A2 b", "digit_ratio_pair", ns=[784003, 59361, 803099, 310060, 934900], g=3, r=10)
for i, a in enumerate([650, 5650, 50650, 500650]):
    P(f"U4 L10 WU {i+1}", "sum", a=a, b=75)
for n in [180000, 108000, 100800, 100080, 100008]:
    P(f"U4 L10 A1 a {n}", "digit_value", n=n, g=8)
C("U4 L10 A1 b-c", "a relationship and an equation of the learner's choosing")
for k in [9, 21]:
    for u in [10, 100, 1000, 10000]:
        P(f"U4 L10 A2 {k} x {u}", "units_value", k=k, u=u)
P("U4 L10 A2 b", "ratio_of", a=90000, b=9000)
for n in [210, 2100, 21000, 210000]:
    P(f"U4 L10 A2 d {n}", "digit_value", n=n, g=2)
P("U4 L10 A2 e", "digit_value_ratio", a=21000, b=210000, g=2)
C("U4 L11 WU", "estimate asked as too low / about right / too high")
for n, lo, hi in [(347, 300, 400), (3470, 3000, 4000), (34700, 30000, 40000), (347000, 300000, 400000)]:
    P(f"U4 L11 A1 a {n}", "nl_locate", x=str(n), line=NL(11, {0: str(lo), 10: str(hi)}))
for n, lo, hi in [(3470, 3400, 3500), (34700, 34000, 35000), (347000, 340000, 350000)]:
    P(f"U4 L11 A1 b {n}", "nl_locate", x=str(n), line=NL(11, {0: str(lo), 10: str(hi)}))
C("U4 L11 A1 b 347", "the source does not describe that number line")
for n in [347, 3470, 34700, 347000]:
    P(f"U4 L11 A2 {n}", "nl_locate", x=str(n), line=NL(5, {0: "0", 4: "400000"}))
# the summary states the expanded form as the result, with no working
P("U4 L11 SS expanded", "expanded", n=725400)
P("U4 L11 SS value a", "digit_value", "worked", n=14800, g=4, solution=[
    "the 4 in 14,800 is in the thousands place",
    "its value is 4,000"])
P("U4 L11 SS value b", "digit_value", "worked", n=148000, g=4, solution=[
    "the 4 in 148,000 is in the ten-thousands place",
    "its value is 40,000"])
P("U4 L11 SS ratio", "digit_value_ratio", "worked", a=14800, b=148000, g=4, solution=[
    "the 4 in 14,800 is in the thousands place: its value is 4,000",
    "the 4 in 148,000 is in the ten-thousands place: its value is 40,000",
    "10 × 4,000 = 40,000 (40,000 ÷ 10 = 4,000)",
    "the value of the 4 in 148,000 is ten times the value of the 4 in 14,800"])
C("U4 L12 WU", "which one doesn't belong")
C("U4 L12 A1", "numbers the learner makes from cards of their choosing")
for i, (a, b) in enumerate([("_17", "_62"), ("49_", "3_9"), ("1,_72", "1,_85"), ("8,_16", "5,8_2"), ("27,_95", "2_,745"), ("_90,165", "9_0,064")]):
    P(f"U4 L12 A2 {i+1}", "missing_digit_compare", a=a, b=b)
for i, (a, b) in enumerate([("_,999", "_,500"), ("15,2_0", "15,_02"), ("4_,700", "7_,400"), ("1_5,000", "5_1,000"), ("4_,300", "3_,400"), ("_4,300", "_3,400")]):
    P(f"U4 L12 A3 {i+1}", "missing_digit_compare", a=a, b=b)
S("U4 L12 A3 1", [
    "the missing digit is the thousands digit of both, the same digit",
    "so the hundreds are compared: 999 > 500",
    "_,999 > _,500 for every digit"])
S("U4 L12 A3 3", [
    "the ten-thousands are compared first: 4 ten-thousands < 7 ten-thousands",
    "4_,700 < 7_,400 for every digit"])
S("U4 L12 A3 5", [
    "4 ten-thousands > 3 ten-thousands",
    "4_,300 > 3_,400 for every digit"])
S("U4 L12 A3 6", [
    "the first digit is the same, so the thousands are compared: 4 thousands > 3 thousands",
    "_4,300 > _3,400 for every digit"])
P("U4 L12 LS", "unknown_digits_compare", "solved", a="380,_51", b="384,_89", solution=[
    "both have 3 hundred-thousands and 8 ten-thousands",
    "the first has 0 thousands, the second 4 thousands",
    "384,_89 > 380,_51, whatever the missing digits"])
for i, (l, r) in enumerate([("1,923", "1 + 90 + 200 + 3,000"), ("1,923", "1,000 + 90 + 20 + 3"), ("19,203", "10,000 + 9,000 + 200 + 3"), ("190,023", "10,000 + 90,000 + 20 + 3")]):
    P(f"U4 L13 WU {i+1}", "expr_compare", left=l, right=r)
for i, (a, b) in enumerate([(985248, 320097), (72050, 64830), (320097, 58978), (54000, 587000), (58978, 547612), (146001, 1483)]):
    P(f"U4 L13 A1 a{i+1}", "whole_compare", a=a, b=b)
C("U4 L13 A1 b", "whether a rule always works, and the learner's own strategy: explanations")
P("U4 L13 A1 c", "whole_order", ns=[87696, 847040, 84381, 63591, 630951, 63951, 631051], order="ascending")
SCORES = [93005, 101012, 90298, 90056, 98032, 89100]
P("U4 L13 A2 a", "whole_order", ns=SCORES, order="descending")
P("U4 L13 A2 b", "whole_between", a=98032, b=101012)
P("U4 L14 WU synth 85,000", "divides_test", "solved", k=1000, n=85000, solution=[
    "85 × 1,000 = 85,000"])
P("U4 L14 WU synth 90,000", "divides_test", "solved", k=10000, n=90000, solution=[
    "9 × 10,000 = 90,000"])
LINES = {"A": [140261, 100025, 486840, 676850], "B": [450099, 414500, 128201, 379900], "C": [158002, 42326, 99982, 428950], "D": [194030, 658340, 541700, 621035], "E": [215300, 499600, 608720, 644700]}
for s, ns in LINES.items():
    for n in ns:
        P(f"U4 L14 A1 {s} {n}", "multiples_around", n=n, u=100000)
C("U4 L14 A1 b", "the two points on the posted line are not in the source")
for n in [100025, 128201, 140261, 158002, 194030]:
    P(f"U4 L14 A2 a {n}", "round", n=n, u=10000)
    P(f"U4 L14 A2 c {n}", "round", n=n, u=100000)
P("U4 L14 A2 b", "round", n=215300, u=100000)
C("U4 L15 WU", "estimate asked as too low / about right / too high")
for n, a, b in [(16, 10, 20), (816, 800, 900), (3816, 3000, 4000), (73816, 70000, 80000), (573816, 500000, 600000)]:
    P(f"U4 L15 A1 a {n}", "closer_to", n=n, a=a, b=b)
# the page states the three nearest multiples for 816 as an example, without showing how they are found
for u in [10, 100, 1000]:
    P(f"U4 L15 A1 b 816 to {u}", "round", n=816, u=u)
for n, us in [(16, [10]), (3816, [10, 100, 1000, 10000]), (73816, [10, 100, 1000, 10000, 100000]), (573816, [10, 100, 1000, 10000, 100000])]:
    for u in us:
        P(f"U4 L15 A1 c {n} to {u}", "round", n=n, u=u)
for a, b in [(400000, 500000), (420000, 430000), (425000, 426000), (425100, 425200), (425190, 425200)]:
    P(f"U4 L15 A2 a {a}", "closer_to", n=425193, a=a, b=b)
for u in [100000, 10000, 1000, 100, 10]:
    P(f"U4 L15 A2 b {u}", "round", n=425193, u=u)
for n in [136850, 191530, 70500]:
    for u in [100000, 10000, 1000, 100]:
        P(f"U4 L15 A3 {n} to {u}", "round", n=n, u=u)
S("U4 L15 A3 191530 to 1000", [
    "191,530 is between 191,000 and 192,000, and 30 more than the halfway point between them",
    "nearest multiple of 1,000: 192,000"])
# U4 L15 A3 70500 to 1000 stays an exercise: the synthesis notes that 70,500 is exactly halfway between 70,000 and
# 71,000 and says it has no single nearest multiple of 1,000, so it gives no rounded value. IM4 states no rule for
# the halfway case anywhere else; EM4 teaches rounding the halfway number up as a rule (M1 L7 CD P2 14500) and the
# MCAS released solutions rely on it. Declining to round at halfway is this one problem's claim, not a skill the
# material teaches in its own right (P "A skill isn't one problem's quirk"); left out, the page solves nothing here
# in full (P step 1).
for i, (a, s) in enumerate([(421, 500), (421, 1000), (6421, 7000), (6421, 10000)]):
    P(f"U4 L16 WU {i+1}", "missing_addend", a=a, s=s)
P("U4 L16 WU synth 421", "round", "solved", n=421, u=100, solution=[
    "421 is 21 away from 400 and 79 away from 500",
    "nearest multiple of 100: 400"])
P("U4 L16 WU synth 6421", "round", "solved", n=6421, u=10000, solution=[
    "10,000 is less than 5,000 away from 6,421",
    "nearest multiple of 10,000: 10,000"])
P("U4 L16 A1 a1", "round", n=489231, u=100000)
P("U4 L16 A1 a2", "round", n=489231, u=10000)
P("U4 L16 A1 b", "round_preimage", t=500000, u=100000)
P("U4 L16 A1 c", "round_preimage", t=490000, u=10000)
P("U4 L16 A1 d", "round_to_both", targets=[[500000, 100000], [490000, 10000]])
for n in [53487, 4896, 370130, 96500, 985411, 7150]:
    for u in [100000, 10000, 1000, 100]:
        P(f"U4 L16 A2 {n} to {u}", "round", n=n, u=u)
S("U4 L16 A2 4896 to 10000", [
    "4,896 is more than 5,000 away from 10,000, so it is closer to 0",
    "nearest multiple of 10,000: 0"])
S("U4 L16 A2 4896 to 100000", [
    "4,896 is more than 50,000 away from 100,000, so it is closer to 0",
    "nearest multiple of 100,000: 0"])
for city, n in [("Austin", 964254), ("Lincoln", 287401), ("Charlotte", 872498), ("Jacksonville", 903889), ("Virginia Beach", 450189)]:
    for u in [1000000, 100000, 10000]:
        P(f"U4 L16 A3 {city} to {u}", "round", n=n, u=u)
C("U4 L16 A3 b", "which rounding suits a purpose: a judgment")
C("U4 L17 WU", "notice and wonder")
ALT = [35625, 28999, 15450, 36000, 31000, 35175, 16600, 30775, 30245]
P("U4 L17 A1 a", "round_among", ns=ALT, u=10000, t=30000)
for n in ALT:
    P(f"U4 L17 A1 b {n}", "round", n=n, u=1000)
P("U4 L17 A2 a", "pairs_within", ns=ALT, d=1000)
P("U4 L17 A2 b", "pairs_within", ns=[36000, 29000, 15000, 36000, 31000, 35000, 17000, 31000, 30000], d=1000)
C("U4 L17 A2 c-d", "which data controllers should use: a judgment")
ALT2 = [40990, 39524, 36138, 40201, 35472, 30956]
P("U4 L17 A3 a", "round_among", ns=ALT2, u=10000, t=40000)
P("U4 L17 A3 b", "round_among", ns=ALT2, u=1000, t=40000)
P("U4 L17 SS compare", "whole_compare", "worked", a=45892, b=407892, solution=[
    "the 4 in 45,892 is 4 ten-thousands; the 4 in 407,892 is 4 hundred-thousands",
    "45,892 < 407,892"])
# the summary states each nearest multiple, without showing how it is found
for u in [1000, 10000, 100000]:
    P(f"U4 L17 SS round {u}", "round", n=407892, u=u)
C("U4 L18 WU", "estimate asked as too low / about right / too high")
P("U4 L18 LS", "expr_compare", "solved", left="43,975 + 2,140", right="65,375", solution=[
    "43 thousands and 2 thousands cannot make 65 thousands",
    "not equal"])
STEPS = [6285, 9312, 9587, 7403, 8169]
P("U4 L18 A1 a1", "nth_in_order", xs=STEPS, k=4)
P("U4 L18 A1 a1b", "nth_in_order", xs=STEPS, k=5)
P("U4 L18 A1 a2", "sum", a=9312, b=9587)
P("U4 L18 A1 b", "data_range", data=STEPS)
P("U4 L18 A1 c", "compare_difference", a=9587, b=7403)
P("U4 L18 A2 worked", "sum", "worked", a=17375, b=14024, solution=[
    "17,375 = 10,000 + 7,000 + 300 + 70 + 5; 14,024 = 10,000 + 4,000 + 0 + 20 + 4",
    "added place by place: 20,000 + 11,000 + 300 + 90 + 9",
    "= 31,399"])
P("U4 L18 A2 worked B", "sum", "worked", a=17375, b=14024, solution=[
    "17,375 + 14,024 written in columns",
    "the digits added place by place from the ones; the 1 ten-thousand composed from 11 thousands written above the ten-thousands",
    "31,399"])
P("U4 L18 A2 a", "difference", a=17375, b=14024)
P("U4 L18 A2 b", "sum", a=26815, b=11403)
for i, (x, y) in enumerate([("2 3/4", "1 1/4"), ("1 1/4", "3/4"), ("5 1/8", "2 3/8"), ("3 2/10", "2 7/10")]):
    P(f"U4 L19 WU {i+1}", "frac_difference", x=x, y=y)
for b in [1, 11, 111, 1111]:
    P(f"U4 L19 A1 a {b}", "sum", a=8299, b=b)
C("U4 L19 A1 a check", "checking a sum another way: the check is the same sum")
for i, (a, b) in enumerate([(12309, 4567), (32216, 789), (642999, 48111), (18999, 9999)]):
    P(f"U4 L19 A1 b{i+1}", "sum", a=a, b=b)
P("U4 L19 A2 worked 1", "difference", "worked", a=1996, b=1947, solution=[
    "1,996 − 1,947 written in columns",
    "7 ones cannot be taken from 6 ones: a ten is decomposed, 9 tens become 8 tens and 6 ones become 16 ones",
    "column by column: 16 − 7 = 9, 8 − 4 = 4, 9 − 9 = 0, 1 − 1 = 0",
    "1,996 − 1,947 = 49"])
P("U4 L19 A2 worked 2", "difference", "worked", a=1996, b=24, solution=[
    "1,996 − 24 written in columns, nothing decomposed",
    "column by column: 6 − 4 = 2, 9 − 2 = 7, 9 − 0 = 9, 1 − 0 = 1",
    "1,996 − 24 = 1,972"])
P("U4 L19 A2 b", "needs_regroup", a=1972, b=63)
P("U4 L19 A2 c", "difference", a=1972, b=63)
C("U4 L19 A2 d", "a problem of the learner's own")
P("U4 L20 WU", "difference", "worked", a=75940, b=12786, solution=[
    "in expanded form: (70,000 + 5,000 + 900 + 40 + 0) − (10,000 + 2,000 + 700 + 80 + 6)",
    "40 is decomposed into 30 and 10 ones; 900 is decomposed into 800 and 100, making the 30 into 130",
    "the parts subtracted place by place: 60,000 + 3,000 + 100 + 50 + 4"])
P("U4 L20 A1 a1", "sum", a=7106, b=2835)
P("U4 L20 A1 a2", "difference", a=8179, b=3599)
P("U4 L20 A1 a3", "sum", a=142571, b=10909)
P("U4 L20 A1 a4", "difference", a=268322, b=72145)
P("U4 L20 A1 b1", "missing_addend", a=67182, s=129400)
P("U4 L20 A1 b2", "missing_subtrahend", a=234650, d=193710)
P("U4 L20 A2 a", "sum", a=204500, b=695)
P("U4 L20 A2 b", "difference", a=61870, b=4325)
C("U4 L21 WU", "which one doesn't belong")
P("U4 L21 A1 worked a", "difference", "worked", a=2050, b=1436, solution=[
    "2,050 − 1,436 written in columns",
    "decomposed: 2 thousands become 1 thousand and 10 hundreds; 5 tens become 4 tens and 0 ones become 10 ones",
    "column by column: 10 − 6 = 4, 4 − 3 = 1, 10 − 4 = 6, 1 − 1 = 0",
    "2,050 − 1,436 = 614"])
P("U4 L21 A1 worked b", "difference", "worked", a=2055, b=1436, solution=[
    "2,055 − 1,436 written in columns",
    "decomposed: 2 thousands become 1 thousand and 10 hundreds; 5 tens become 4 tens and 5 ones become 15 ones",
    "column by column: 15 − 6 = 9, 4 − 3 = 1, 10 − 4 = 6, 1 − 1 = 0",
    "2,055 − 1,436 = 619"])
for a in [2005, 20005]:
    P(f"U4 L21 A1 b {a}", "difference", a=a, b=1436)
for a in [8030, 8033, 8003, 80003]:
    P(f"U4 L21 A1 c {a}", "difference", a=a, b=2615)
C("U4 L21 A2", "ages as of the learner's own year")
for i, (l, r) in enumerate([("7,000 + 3,000", "10,000"), ("7,180 + 3,920", "10,100"), ("423,450 − 42,345", "105"), ("400,000 − 99,999", "311,111")]):
    P(f"U4 L22 WU {i+1}", "expr_compare", left=l, right=r)
COSTS = [3180, 1425, 18790, 10475, 1160, 912]
P("U4 L22 A1 a", "sum_vs", xs=COSTS, limit=41560)
P("U4 L22 A1 b", "take_away_many", x=41560, ys=COSTS)
C("U4 L22 A2", "digits drawn at random from cards")
P("U4 L22 SS", "difference", "worked", a=2050, b=1436, solution=[
    "2,050 − 1,436 written in columns",
    "a ten is decomposed: 5 tens become 4 tens and 0 ones become 10 ones",
    "a thousand is decomposed: 2 thousands become 1 thousand and 0 hundreds become 10 hundreds",
    "column by column: 10 − 6 = 4, 4 − 3 = 1, 10 − 4 = 6, 1 − 1 = 0",
    "2,050 − 1,436 = 614"])
C("U4 L23 WU", "estimate asked as too low / about right / too high")
C("U4 L23 A1", "what numbers might stand for: open")
P("U4 L23 A2 June start", "start_gain_loss", start=20000, gain=9378, loss=342)
P("U4 L23 A2 July start", "start_gain_loss", start=29036, gain=15870, loss=970)
P("U4 L23 A2 July left", "gain_loss_missing", start=43936, gain=14965, end=58107)
P("U4 L23 A2 August left", "gain_loss_missing", start=58107, gain=28980, end=30017)
for n in [63, 350, 485]:
    for u in [10, 100]:
        P(f"U4 PR A1 {n} to {u}", "round", "review", n=n, u=u)
C("U4 PR A2", "the point's number is not given; rounding a point between marks is posed with values elsewhere")
P("U4 PR A3 a", "sum", "review", a=523, b=278)
P("U4 PR A3 b", "difference", "review", a=418, b=235)
P("U4 PR A4 a", "digit_value_compare", "review", a=265, b=652, g=6)
P("U4 PR A4 b", "digit_value_compare", "review", a=265, b=652, g=5)
P("U4 PR A4 c", "digit_value_compare", "review", ns=[265, 652, 526], g=2)
P("U4 PR A5 a fraction", "frac_model_read", model=M(100, 53))
P("U4 PR A5 a decimal", "model_decimal", model=M(100, 53))
P("U4 PR A5 b", "frac_model_make", n=13, d=100)
P("U4 PR A5 b decimal", "to_decimal", x="13/100")
P("U4 PR A5 c", "dec_model_make", x="0.44")
P("U4 PR A5 c fraction", "decimal_to_fraction", x="0.44")
for y in ["0.5", "0.2", "20/100", "25/100", "0.20"]:
    P(f"U4 PR A6 {y}", "dec_equal_test", x="2/10", y=y)
for x in ["0.6", "0.35"]:
    P(f"U4 PR A7 {x}", "nl_locate", x=x, line=NL(10, {0: "0", 1: "0.1"}))
P("U4 PR A7 b", "dec_compare", x="0.6", y="0.35")
P("U4 PR A8", "dec_order", xs=["5.90", "9.05", "5.95", "0.59", "5.59"], order="ascending")
P("U4 PR A9", "mixed_order", xs=["13/10", "1.25", "1.46", "7/5", "155/100"], order="ascending")
P("U4 PR A10", "mixed_order", xs=["5 3/4", "5 7/8", "5.95", "5 8/10", "5.79"], order="ascending")
P("U4 PR A11", "line_plot_make", data=["8.13", "8.35", "8.7", "8.79", "8.24", "8.6", "8.87", "8 9/10", "8 58/100", "8 95/100"])
P("U4 PR B1 a", "number_words", n=8500)
P("U4 PR B1 b", "units_in", n=8500, u=100)
P("U4 PR B2", "count_by", start=6500, step=10000, k=6)
P("U4 PR B3 a", "blocks_value", blocks=[2, 1, 4, 9], cube=1)
P("U4 PR B3 b", "blocks_value", blocks=[2, 1, 4, 9], cube=10)
P("U4 PR B4 a1", "number_words", n=702150)
P("U4 PR B4 a2", "number_words", n=73026)
P("U4 PR B4 b", "digit_value_ratio", a=73026, b=702150, g=7)
P("U4 PR B5 a", "digit_value", n=65247, g=6)
P("U4 PR B5 b", "digit_value", n=16803, g=6)
P("U4 PR B5 c", "digit_value_ratio", a=16803, b=65247, g=6)
for n in [100000, 10000, 1000]:
    P(f"U4 PR B6 {n}", "nl_locate", x=str(n), line=NL(3, {0: "0", 2: "200000"}))
P("U4 PR B7 a", "make_numbers_between", digits=[1, 0, 5, 9, 3], lo=3000, hi=3500, k=3)
P("U4 PR B7 b", "make_numbers_between", digits=[1, 0, 5, 9, 3], lo=9000, hi=10000, k=3)
P("U4 PR B7 c", "make_numbers_between", digits=[1, 0, 5, 9, 3], lo=39500, hi=40000, k=None)
C("U4 PR B8", "estimate of an unmarked point")
P("U4 PR C1", "missing_digit_compare", a="6_,432", b="65,_98")
P("U4 PR C2", "whole_order", ns=[98107, 102356, 752031, 88207, 99653], order="ascending")
P("U4 PR C3 a", "round", n=132256, u=10000)
P("U4 PR C3 b", "round", n=132256, u=100000)
P("U4 PR C3 c", "nl_between_marks", line=NL(6, {0: "0", 5: "500000"}), between=[3, 4], nearer=3)
for u in [100000, 10000, 1000, 100, 10]:
    P(f"U4 PR C4 {u}", "round", n=583642, u=u)
P("U4 PR C5", "round_preimage", t=460000, u=10000)
P("U4 PR C6 a", "round_range_preimage", a=30000, b=31000, u=1000, d=1000)
P("U4 PR C6 b", "round_range_preimage", a=30000, b=32000, u=1000, d=1000)
P("U4 PR C7", "packages_for_rounded", size=50, u=10, need=1000)
P("U4 PR C8", "missing_digits_fill", statements=["4,_23 > _,978", "_2,403 > 42,_01", "43_,257 > 4_5,937"], digits=None)
P("U4 PR C9 a", "round_riddle", values=[100, 140])
P("U4 PR C9 b", "round_riddle", values=[7500, 8000])
P("U4 PR C9 c", "round_riddle", values=[60000, 57000])
P("U4 PR D1 a", "sum", a=11243, b=12485)
P("U4 PR D1 b", "compare_difference", a=12485, b=11243)
C("U4 PR D2-D3", "the computations are pictures the source does not describe")
P("U4 PR D4 a", "estimate_difference_vs", a=300526, b=4472, m=206054)
P("U4 PR D4 b", "difference", a=300526, b=4472)
P("U4 PR D5 a", "estimate_difference_vs", a=744995, b=694583, m=100000)
P("U4 PR D5 b", "estimate_difference_vs", a=744995, b=694583, m=50000)
P("U4 PR D5 c", "difference", a=744995, b=694583)
P("U4 PR D6", "difference", a=1000000, b=267923)
P("U4 PR D7", "timeline_from_clues", known={"A": 1903}, clues=["B = latest − 453", "C = 1900 − 15", "D = B + 426", "|C − D| = 9"])

# ============================================================ Unit 5: Multiplicative Comparison and Measurement
C("U5 L1 WU", "notice and wonder")
C("U5 L1 A1", "amounts of the learner's own choosing")
for i, (a, k) in enumerate([(5, 4), (3, 6), (2, 8)]):
    P(f"U5 L1 A2 {i+1}", "times_as_many", a=a, k=k)
S("U5 L1 A2 2", ["6 × 3 = 18: 18 is 6 times as many as 3"])
P("U5 L1 A2 d", "times_as_many", a=2, k=8)
C("U5 L1 A3", "amounts from a number cube")
C("U5 L2 WU", "how many do you see and how: open")
P("U5 L2 A1 launch", "times_as_many_find_k", "solved", a=2, b=6, solution=[
    "6 cubes are 3 groups of 2 cubes",
    "3 × 2 = 6: 3 times as many"])
P("U5 L2 A1 a", "times_as_many_model", "solved", a=2, k=4, solution=[
    "diagram: 4 groups of 2 cubes",
    "4 × 2 = 8"])
P("U5 L2 A1 b", "times_as_many_model", a=2, k=5)
P("U5 L2 A1 c", "times_as_many", a=2, k=6)
for i, (a, k) in enumerate([(3, 2), (3, 3), (5, 3), (4, 4)]):
    P(f"U5 L2 A2 {i+1}", "times_as_many", a=a, k=k)
P("U5 L3 WU 1", "missing_factor", a=8, p=16)
P("U5 L3 WU 2", "missing_factor", a=3, p=24)
P("U5 L3 WU 3", "missing_factor", b=8, p=32)
P("U5 L3 WU 4", "quotient", a=40, b=8)
for i, (a, b) in enumerate([(4, 16), (3, 21), (3, 27)]):
    P(f"U5 L3 A1 {i+1}", "times_as_many_find_k", a=a, b=b)
S("U5 L3 A1 2", ["7 × 3 = 21", "7 times as much"])
P("U5 L3 A1 2 way 2", "times_as_many_find_k", "solved", a=3, b=21, solution=["21 ÷ 3 = 7", "7 times as much"])
P("U5 L3 A2 a", "times_as_many_find_small", b=48, k=6)
C("U5 L3 A2 b", "which operation and equations: explanations")
P("U5 L3 A2 c", "times_as_many_find_small", b=81, k=9)
P("U5 L3 LS a", "times_as_many_find_k", "solved", a=8, b=32, solution=["8 four times is 32", "32 is 4 times as much as 8"])
P("U5 L3 LS b", "times_as_many", "solved", a=5, k=7, solution=["7 times 5 is 35"])
C("U5 L4 WU", "notice and wonder")
P("U5 L4 A1 a", "times_as_many", "solved", a=15, k=9, solution=[
    "diagram: 9 rectangles, each 15: 9 fifteens",
    "9 times as many as 15 is 135"])
P("U5 L4 A1 b", "times_as_many", a=9, k=6)
P("U5 L4 A1 c", "times_as_many_find_small", b=60, k=3)
P("U5 L4 A1 d", "times_as_many_find_k", a=9, b=72)
P("U5 L4 A2 a", "times_as_many", a=7, k=8)
P("U5 L4 A2 b", "times_as_many_find_small", b=72, k=12)
P("U5 L4 A2 c", "times_as_many_find_k", a=13, b=130)
C("U5 L5 WU", "which one doesn't belong")
P("U5 L5 A1 a", "times_as_many", a=16, k=6)
P("U5 L5 A1 b", "times_as_many_chain", a=16, k1=6, k2=4)
P("U5 L5 A1 c", "times_as_many_more_than", a=16, k=4)
P("U5 L5 A2 a", "part_plus_times", a=13, k=8)
P("U5 L5 A2 b", "sum_then_times", a=16, b=3, k=9)
C("U5 L6 A1 a", "values of the learner's own choosing")
for i, (eq) in enumerate(["15 × 10 = 150", "16 × 100 = 1,600", "30 ÷ 3 = 10", "5,000 ÷ 5 = 1,000", "80 × 10 = 800", "12,000 ÷ 10 = 1,200"]):
    P(f"U5 L6 A1 b{i+1}", "equation_shows_times", eq=eq, k=10)
S("U5 L6 A1 b3", [
    "30 is ten times as much as 3",
    "30 ÷ 3 = 10 shows ten times as much"])
P("U5 L6 A2 14", "times_as_many", a=14, k=10)
P("U5 L6 A2 1000", "times_as_many_find_small", b=1000, k=10)
C("U5 L6 A2 rest", "the table's text does not show which of the other values are A and which are B")
P("U5 L6 SS a", "times_as_many_find_k", "worked", a=3, b=12, solution=[
    "cube towers: one of 3 cubes, the other of 4 groups of 3 cubes",
    "4 × 3 = 12",
    "12 is 4 times as many as 3"])
# the summary draws the comparison (a bar of 30, a bar of 4 parts of 30 marked ?) but finds no amount
P("U5 L6 SS b", "times_as_many", a=30, k=4)
C("U5 L7 WU", "notice and wonder")
C("U5 L7 A1", "measuring things in the learner's classroom")
for q in [2, 3, 5, 18, 27, 50]:
    P(f"U5 L7 A2 {q}", "convert", q=q, unit="m", to="cm")
S("U5 L7 A2 3", [
    "1 m is 100 times as long as 1 cm",
    "3 × 100 = 300: 3 m = 300 cm"])
for i, (a, b) in enumerate([(3, 100), (40, 100), (43, 100), (43, 1000)]):
    P(f"U5 L8 WU {i+1}", "product", a=a, b=b)
P("U5 L8 A1 a", "how_many_fit", A="1 km", s="100 m")
C("U5 L8 A1 b", "pictures handed out by the teacher")
for q in ["1/2", "5", "8 1/2", "10", "27"]:
    P(f"U5 L8 A2 km {q}", "convert", q=q, unit="km", to="m")
for q in [6000, 12000]:
    P(f"U5 L8 A2 m {q}", "convert_up", q=q, unit="m", to="km")
for i, (a, b) in enumerate([("100 m", "10 km"), ("2,000 m", "3 km"), ("500 m", "1 km"), ("14 km", "14,000 m"), ("8 km", "80,000 m")]):
    P(f"U5 L8 A2 compare {i+1}", "measure_compare", a=a, b=b)
S("U5 L8 A2 compare 1", [
    "1 km is 1,000 m, already longer than 100 m",
    "so 10 km is longer than 100 m"])
C("U5 L9 WU", "which one doesn't belong")
for k in [6, 100, 250]:
    P(f"U5 L9 A1 a {k}", "groups_total", k=k, x="1 g")
# the page asks for the relationship between kilograms and grams; it does not give it
P("U5 L9 A1 b", "convert", q=1, unit="kg", to="g")
for q in ["2", "7", "15", "1/2", "9 1/2"]:
    P(f"U5 L9 A1 c {q}", "convert", q=q, unit="kg", to="g")
for i, (a, b) in enumerate([("8 kg", "8 × 100 × 1 g"), ("1,250 × 1 g", "1 kg"), ("500 g", "2 × 250 × 1 g"), ("1/2 kg", "500 × 1 g")]):
    P(f"U5 L9 A1 d{i+1}", "measure_compare", a=a, b=b)
for s in ["100 mL", "1 mL", "250 mL", "20 mL"]:
    P(f"U5 L9 A2 {s}", "how_many_fit", A="1 L", s=s)
for q in [1, 4, 7, 16]:
    P(f"U5 L9 A2 L {q}", "convert", q=q, unit="L", to="mL")
for q in [500, 20000]:
    P(f"U5 L9 A2 mL {q}", "convert_up", q=q, unit="mL", to="L")
P("U5 L9 A2 synth 20 mL", "how_many_fit", "solved", A="100 mL", s="20 mL", solution=["5 × 20 = 100", "5 times"])
P("U5 L9 LS kg", "measure_compare", "solved", a="5 kg", b="500 g", solution=[
    "5 kg is equivalent to 5,000 g",
    "5 kg weighs more"])
P("U5 L9 LS L", "measure_compare", "solved", a="2 L", b="20,000 mL", solution=[
    "2 L is equivalent to 2,000 mL",
    "20,000 mL holds more"])
C("U5 L10 WU", "notice and wonder")
ANIMALS = ["30 m", "2,500 cm", "40 km", "500 m"]
P("U5 L10 A1 a", "measure_order", xs=ANIMALS, order="ascending")
P("U5 L10 A1 b", "measure_times", a="500 m", b="2,500 cm")
P("U5 L10 A1 c", "measure_times", a="40 km", b="500 m")
P("U5 L10 A2", "clue_puzzle", names=["A", "B", "C", "D", "E", "F"], unit="mL", among={"k0": "350 mL", "k1": "1 L", "k2": "1,500 mL"},
  relations=["A > B > C > D > E > F", "B = 5 × k1", "A = 20 × F", "k2 = 3 × E"])
C("U5 L11 WU", "notice and wonder")
C("U5 L11 A1 a", "pictures shown by the teacher")
for q in [1, 2, 3, 4, 5, 8, 10]:
    P(f"U5 L11 A1 b {q}", "convert", q=q, unit="lb", to="oz")
P("U5 L11 A2 a1", "convert", q=5, unit="lb", to="oz")
P("U5 L11 A2 a2", "convert", q="1/2", unit="lb", to="oz")
P("U5 L11 A2 a3", "convert_compound", q=["2 lb", "8 oz"], to="oz")
P("U5 L11 A2 b", "measure_difference", a="6 lb", b="40 oz")
C("U5 L12 WU", "open: what the learner knows about an hour")
for q in ["1", "1/2", "8", "3/4", "1 1/2", "2", "1/4"]:
    P(f"U5 L12 A1 a {q}", "convert", q=q, unit="h", to="min")
P("U5 L12 A1 c", "take_away_many", x="24 h", ys=["1 h", "1/2 h", "8 h", "3/4 h", "1 1/2 h", "2 h", "1/4 h"], unit="min")
for q in ["2", "3", "1/2", "5", "10", "30", "1 1/2", "2 1/2"]:
    P(f"U5 L12 A2 {q}", "convert", q=q, unit="min", to="s")
S("U5 L12 A2 1 1/2", [
    "1 1/2 minutes is 1 minute and 1/2 minute",
    "1 minute and 30 seconds, which is 90 seconds"])
P("U5 L12 A2 c", "take_away_many", x="10 min", ys=["4 min", "100 s"], unit="s")
for i, (l, r) in enumerate([("16 × 1/4", "4"), ("8 × 3/4", "12"), ("32 × 2/8", "8"), ("60 × 1/12", "10")]):
    P(f"U5 L13 WU {i+1}", "expr_compare", left=l, right=r)
S("U5 L13 WU 4", [
    "12 groups of 1/12 make 1",
    "so 10 takes 120 groups of 1/12, not 60: 60 × 1/12 is not 10"])
C("U5 L13 A1-A2", "info gap: the data cards are not in the source")
P("U5 L13 A3", "clue_puzzle", names=["A", "B", "C", "D", "E", "F"], unit=["lb", "oz"], among={"k0": "1/2 lb", "k1": "10 lb"},
  relations=["max = 4 × D", "k1 = 10 × B", "E = 3 × B", "E = 2 × C", "F = 20 × A"], order="ascending")
P("U5 L13 SS a", "convert", "worked", q=5, unit="kg", to="g", solution=[
    "1 kg is 1,000 times as heavy as 1 g",
    "5 × 1,000 = 5,000: 5 kg = 5,000 g"])
P("U5 L13 SS b", "convert", "worked", q=4, unit="lb", to="oz", solution=[
    "1 lb is 16 times as heavy as 1 oz",
    "4 × 16 = 64: 4 lb = 64 oz"])
for i, (a, b) in enumerate([(1200, 900), (12500, 9000), (13000, 9900), (130000, 99000)]):
    P(f"U5 L14 WU {i+1}", "sum", a=a, b=b)
for a, b in [("gal", "qt"), ("gal", "c"), ("qt", "c")]:
    P(f"U5 L14 A1 a {a}/{b}", "unit_ratio", a=a, b=b)
LASSI = ["10 c", "3 qt", "8 c", "2 gal"]
P("U5 L14 A1 b", "measure_greatest", xs=LASSI)
P("U5 L14 A1 c", "measure_sum", xs=LASSI, unit="c")
P("U5 L14 A1 d", "measure_times", a="2 gal", b="8 c")
C("U5 L14 A2 a", "the table's text does not show which packs each combination holds")
P("U5 L14 A2 b1", "measure_times", "solved", a="3 lb", b="24 oz", solution=[
    "1 lb is 16 oz, so 24 oz is 1 lb 8 oz, or 1 1/2 lb",
    "1 1/2 lb is half as much as 3 lb: 3 lb is 2 times as much as 24 oz"])
P("U5 L14 A2 b1 way 2", "measure_times", "solved", a="3 lb", b="24 oz", solution=[
    "3 lb is 48 oz",
    "48 oz is 2 times as much as 24 oz"])
P("U5 L14 LS", "measure_compare", "solved", a="3 qt", b="2 gal", solution=[
    "1 gal is 4 times as much as 1 qt: 2 gal is 8 qt",
    "compare 8 qt and 3 qt: 2 gal is more than 3 qt"])
P("U5 L14 A2 b2", "measure_times", a=["+", "1 lb", "3 lb", "5 lb"], b="24 oz")
C("U5 L15 WU", "which one doesn't belong")
P("U5 L15 A1 a Elena", "times_as_many", a="21 1/3 ft", k=3)
P("U5 L15 A1 a Tyler", "times_as_many_find_small", b=["22 yd", "2 ft"], k=4)
P("U5 L15 A1 b", "measure_order", xs=["17 yd", "51 1/2 ft", "21 1/3 ft", ["22 yd", "2 ft"], "64 ft", "17 ft"], order="descending", unit="ft")
P("U5 L15 A2 a", "clue_puzzle", names=["A", "B", "C", "D"], unit="in", among={"k0": "39 in", "k1": ["4 ft", "2 in"]},
  relations=["A = 3 × D", "D > min", "B = max", "B = k1", "B = 5 × min"])
P("U5 L15 A2 b", "measure_compare", a="5 × 13 in", b="6 ft")
P("U5 L15 A1 synth a", "measure_compare", "solved", a="17 yd", b="17 ft", solution=[
    "1 yd is longer than 1 ft",
    "so 17 yd is longer than 17 ft"])
P("U5 L15 A1 synth b", "measure_times", "solved", a="17 yd", b="17 ft", solution=[
    "1 yd is 3 times as long as 1 ft",
    "so 17 yd is 3 times as long as 17 ft"])
for i, e in enumerate(["2 × 3/2", "4 × 3/4", "4 × 9/4", "(2 × 3/4) + (2 × 9/4)"]):
    P(f"U5 L16 WU {i+1}", "expr_value", expr=e)
P("U5 L16 A1 a", "rect_sides_for_perimeter", P=12, whole=False)
P("U5 L16 A1 b", "square_side_from_perimeter", P=12)
C("U5 L16 A2 a", "side lengths assigned by the teacher")
P("U5 L16 A2 b1", "square_side_from_perimeter", P=24)
P("U5 L16 A2 b2", "ratio_of", a=24, b=12)
P("U5 L16 A2 c1", "how_many_fit", "solved", A="60 in", s="12 in", solution=["60 is 5 times 12", "5"])
P("U5 L16 A2 c2", "square_side_from_perimeter", "solved", P=60, solution=[
    "the perimeter of a square is 4 times its side",
    "4 × 15 = 60: the side is 15"])
P("U5 L16 A2 c3", "ratio_of", "solved", a=60, b=12, solution=["60 is 5 times 12"])
P("U5 L16 A3 a", "rect_sides_for_perimeter", P=16, whole=True)
P("U5 L16 A3 b", "times_as_many", a=16, k=3)
P("U5 L16 A3 c", "times_as_many_find_small", b=48, k=2)
for b in [16, 48, 24]:
    P(f"U5 L16 A3 d {b}", "ratio_of", a=96, b=b)
for i, (l, r) in enumerate([("8/12 + 3/12 + 9/12 + 4/12", "2"), ("20/4 + 10/4 + 6/4", "8"), ("2", "59/100 + 41/100 + 89/100 + 11/100"), ("2", "3/8 + 3/8 + 12/8")]):
    P(f"U5 L17 WU {i+1}", "expr_compare", left=l, right=r)
P("U5 L17 A1 a", "rect_side_from_perimeter", P="39 ft", l="10 1/2 ft")
P("U5 L17 A1 b", "measure_sum", xs=["10 1/2 ft", "9 ft"], unit="in")
C("U5 L17 A2", "the posted figures are not in the source")
P("U5 L17 SS", "times_as_many_find_small", "worked", b="16 yd", k=4, unit="ft", solution=[
    "16 ÷ 4 = 4: the unknown is 4 yd",
    "4 × 3 = 12: 4 yd is 12 ft"])
P("U5 L17 SS way 2", "times_as_many_find_small", "worked", b="16 yd", k=4, unit="ft", solution=[
    "16 × 3 = 48: 16 yd is 48 ft",
    "48 ÷ 4 = 12: the unknown is 12 ft"])
C("U5 L18", "statements of the learner's own about animals they research")
C("U5 PR A1", "the diagrams are not described in the source")
P("U5 PR A2", "groups_total", "review", k=6, x="2 L")
P("U5 PR A3 a", "whole_times_frac", "review", k=5, x="1/8")
P("U5 PR A3 b", "whole_times_frac", "review", k=5, x="3/8")
P("U5 PR A3 c", "whole_times_frac", "review", k=4, x="7/12")
P("U5 PR A4 a", "frac_sum", "review", xs=["2/5", "4/5"])
P("U5 PR A4 b", "frac_difference", "review", x="1 5/8", y="4/8")
P("U5 PR A4 c", "frac_sum", "review", xs=["2 1/6", "1 5/6"])
for c, b in zip("ABCDE", [6, 8, 8, 4, 6]):
    P(f"U5 PR A5 {c}", "times_as_many_test", a=2, k=4, b=b)
P("U5 PR A6", "times_as_many_model", a=4, k=3)
P("U5 PR A7", "times_as_many_find_small", b=15, k=3)
P("U5 PR A8", "times_as_many", a=8, k=3)
P("U5 PR A9", "part_plus_times", a=6, k=3)
P("U5 PR A10 a", "times_as_many", a=15, k=5)
P("U5 PR A10 b", "times_as_many_find_small", b=100, k=5)
P("U5 PR A11 a", "tape_compare_parts", m=5, n=7, given={"A": 10})
P("U5 PR A11 b", "tape_compare_parts", m=5, n=7, given={"B": 21})
P("U5 PR A11 c", "tape_compare_parts", m=5, n=7, given={"A + B": 60})
C("U5 PR A12", "a story of the learner's own")
C("U5 PR B1", "lengths of classroom objects the source does not give")
P("U5 PR B2 a", "measure_compare", a="828 m", b="1 km")
P("U5 PR B2 b", "measure_compare", a="9,500 m", b="1 km")
P("U5 PR B3 a", "how_many_fit", A="1 L", s="250 mL")
P("U5 PR B3 b", "convert_up", q=250, unit="mL", to="L")
P("U5 PR B3 c", "convert", q="3.5", unit="kg", to="g")
P("U5 PR B4 a", "times_as_many_find_k", a="40 km", b="200 km")
P("U5 PR B4 b", "convert_up", q=500, unit="m", to="km")
P("U5 PR B4 c", "measure_times", a="200 km", b="500 m")
P("U5 PR B5", "convert_compound", q=["7 lb", "8 oz"], to="oz")
P("U5 PR B6 a", "convert", q="1/2", unit="h", to="min")
P("U5 PR B6 b", "convert", q="1/2", unit="h", to="s")
P("U5 PR B6 c", "measure_compare", a="1,800 s", b="1/2 h")
P("U5 PR B7 a", "measure_sum", xs=["1.5 L", "500 mL"], unit="mL")
P("U5 PR B7 b", "measure_times", a="1.5 L", b="500 mL")
P("U5 PR B8", "measure_compare", a=["+", "30 min", "1 1/2 h", "45 min", "1 1/4 h"], b=["+", "3 3/4 h", "1/2 h"])
P("U5 PR B9 a", "subset_sum_between", xs=["800 m", "2.5 km", "1,300 m", "3 km"], lo="3 km", hi="4 km")
P("U5 PR B9 b", "subset_sum_between", xs=["800 m", "2.5 km", "1,300 m", "3 km"], lo="2 km", hi="3 km")
P("U5 PR C1 a", "convert", q=2, unit="gal", to="c")
P("U5 PR C1 b", "times_as_many", a="2 gal", k=3, unit="qt")
P("U5 PR C2", "measure_times", a="10 yd", b="9 in")
P("U5 PR C3 a", "rect_perimeter", l=5, w=6)
P("U5 PR C3 b", "rect_perimeter", l=20, w=24)
P("U5 PR C4 a", "rect_side_from_perimeter", P=19, l=4)
P("U5 PR C4 b", "square_side_from_perimeter", P=19)
P("U5 PR C5", "measure_compare", a="220 yd", b="1/8 × 5,280 ft")
C("U5 PR C6", "research into a unit's history")

# ============================================================ Unit 6: Multiplying and Dividing Multi-digit Numbers
C("U6 L1 WU", "notice and wonder")
C("U6 L1 A1", "rules of the learner's own choosing: two steps fit many rules")
P("U6 L1 A2 a", "pattern_terms", start=6, step=2, k=5)
P("U6 L1 A2 b", "pattern_term", start=6, step=2, n=10)
P("U6 L1 A2 c", "pattern_contains", start=6, step=2, v=25)
P("U6 L1 LS 72", "pattern_contains", "solved", start=5, step=5, v=72, solution=[
    "the numbers in the pattern are all multiples of 5",
    "72 is not a multiple of 5: 72 is not in the pattern"])
C("U6 L1 A2 partner B", "the giraffes' other blocks are not described in the source")
P("U6 L2 WU", "repeat_count", k=4, repeats=5, extra=2)
UNIT = ["triangle", "circle", "triangle", "square"]
P("U6 L2 A1 a", "repeat_extend", unit=UNIT, count=16)
C("U6 L2 A1 b", "a pattern of the learner's own")
for s in ["triangle", "circle", "square"]:
    P(f"U6 L2 A2 {s} a", "repeat_positions", unit=UNIT, item=s, limit=12)
    P(f"U6 L2 A2 {s} b", "repeat_positions", unit=UNIT, item=s, k=None, after=12, next=2)
    P(f"U6 L2 A2 {s} c", "repeat_positions", unit=UNIT, item=s, k=10)
P("U6 L2 A2 d", "repeat_nth", unit=UNIT, n=30)
CL = ["triangle", "circle", "square"]
P("U6 L2 A3 a", "repeat_extend", unit=CL, count=10)
P("U6 L2 A3 b", "repeat_positions", unit=CL, item="square", k=5)
C("U6 L2 A3 c", "describing the rule: an explanation")
P("U6 L2 A3 d", "repeat_nth", unit=CL, n=31)
P("U6 L2 A3 e", "repeat_nth", unit=CL, n=40)
for i, (a, b) in enumerate([(20, 3), (21, 3), (40, 3), (42, 3)]):
    P(f"U6 L3 WU {i+1}", "product", a=a, b=b)
C("U6 L3 A1 a", "why three descriptions can all be right: an explanation")
P("U6 L3 A1 b Noah", "pattern_terms", start=4, step=4, k=6)
P("U6 L3 A1 b Lin", "pattern_terms", start=10, step=2, k=6)
for who, s, d in [("Priya", 1, 1), ("Noah", 4, 4), ("Lin", 10, 2)]:
    P(f"U6 L3 A1 c {who}", "pattern_term", start=s, step=d, n=20)
P("U6 L3 A2 a", "pattern_terms", start=1, step=1, k=6)
C("U6 L3 A2 b-c", "a feature of the learner's choosing")
P("U6 L3 A3 b side", "pattern_terms", start=5, step=5, k=6)
P("U6 L3 A3 b area", "pattern_terms", start=15, step=15, k=6)
P("U6 L3 A3 c1", "pattern_contains", start=5, step=5, v=82)
P("U6 L3 A3 c2", "pattern_contains", start=15, step=15, v=300)
P("U6 L3 A3 c3", "pattern_contains", start=16, step=10, v=100)
C("U6 L4 WU", "which one doesn't belong")
P("U6 L4 A1", "count_by", start=0, step=9, k=10)
P("U6 L4 A1 synth", "product", "solved", a=8, b=9, solution=[
    "counting by 9 eight times is counting by 10 eight times and taking away 1 eight times: (8 × 10) − (8 × 1)",
    "80 − 8 = 72"])
C("U6 L4 A1 b", "why the digits change: an explanation")
P("U6 L4 A2", "count_by", start=594, step=99, k=4)
P("U6 L4 A3 a", "count_by", start=90, step=15, k=4)
P("U6 L4 A3 b", "pattern_contains", start=15, step=15, v=250)
P("U6 L4 SS area", "pattern_terms", "worked", start=4, step=2, k=4, solution=[
    "rule: add 1 row of 2 equal squares each step (rectangles of 2, 3, 4, 5 rows of 2 squares)",
    "areas: 4, 6, 8, 10"])
P("U6 L4 SS triangles", "repeat_positions", "worked", unit=UNIT, item="triangle", k=4, solution=[
    "the unit triangle, circle, triangle, square drawn three times, the shapes numbered 1 to 12",
    "triangles: 1, 3, 5, 7"])
P("U6 L4 SS circles", "repeat_positions", "worked", unit=UNIT, item="circle", k=3, solution=[
    "the unit triangle, circle, triangle, square drawn three times, the shapes numbered 1 to 12",
    "circles: 2, 6, 10"])
P("U6 L4 SS squares", "repeat_positions", "worked", unit=UNIT, item="square", k=3, solution=[
    "the unit triangle, circle, triangle, square drawn three times, the shapes numbered 1 to 12",
    "squares: 4, 8, 12"])
P("U6 L4 SS side", "pattern_terms", "worked", start=5, step=5, k=4, solution=[
    "rule: the length increases by 5 each step",
    "5, 10, 15, 20"])
# the summary lists these terms with no rule or computation for them
P("U6 L4 SS area 2", "pattern_terms", start=15, step=15, k=4)
P("U6 L4 SS perimeter", "pattern_terms", start=16, step=10, k=4)
for s in [9, 10, 99, 100]:
    P(f"U6 L4 SS add {s}", "pattern_terms", "worked", start=s, step=s, k=5, solution=[
        f"rule: add {s}",
        ", ".join(str(s * i) for i in range(1, 6))])
for i, a in enumerate([8, 5, 10, 15]):
    P(f"U6 L5 WU {i+1}", "product", a=a, b=30)
P("U6 L5 A1", "groups_total", k=6, x=13)
P("U6 L5 A2 a", "groups_total", k=9, x=21)
P("U6 L5 A2 b", "expr_greater", left="3 × 48", right="7 × 23")
C("U6 L6 WU", "notice and wonder")
# the page draws a base-ten diagram for each product and asks for its value
P("U6 L6 A1 a", "product", a=4, b=36)
P("U6 L6 A1 b", "product", a=9, b=18)
P("U6 L6 A2 worked", "product", "worked", a=6, b=53, solution=[
    "area diagram: 6 by 50 + 3, parts 300 and 18",
    "6 × 53 = (6 × 50) + (6 × 3)",
    "the product is 318"])
P("U6 L6 A2 a", "product", a=6, b=48)
P("U6 L6 A2 b", "product", a=9, b=67)
P("U6 L6 LS", "product", "solved", a=8, b=79, solution=[
    "rectangle 8 by 79, partitioned into 8 by 70 and 8 by 9",
    "8 × 70 = 560 and 8 × 9 = 72",
    "560 + 72 = 632"])
C("U6 L7 WU", "estimate asked as too low / about right / too high")
P("U6 L7 A1 a", "area_model_read", side=3, parts=[100, 30, 5])
P("U6 L7 A1 b", "product", a=6, b=252)
P("U6 L7 A1 c", "area_model_parts", side=3, parts=[None, 100, None, 5], areas=[None, None, 90, None], n=2135)
P("U6 L7 A2 a", "product", a=3, b=6489)
P("U6 L7 A2 b", "product", a=5, b=699)
P("U6 L7 A2 c", "product", "solved", a=8, b=4973, solution=[
    "8 × 4,973 = 8 × (4,000 + 900 + 70 + 3)",
    "= (8 × 4,000) + (8 × 900) + (8 × 70) + (8 × 3)",
    "= 32,000 + 7,200 + 560 + 24",
    "= 39,784"])
for i, (a, b) in enumerate([(20, 60), (21, 60), (20, 62), (19, 60)]):
    P(f"U6 L8 WU {i+1}", "product", a=a, b=b)
P("U6 L8 A1 a1", "area_model_read", side=6, parts=[10, 8])
P("U6 L8 A1 a2", "area_model_read", side=10, parts=[10, 8])
P("U6 L8 A1 a3", "area_model_read", side=[10, 6], parts=[10, 8])
P("U6 L8 A1 b1", "product", "solved", a=13, b=21, solution=[
    "13 = 10 + 3 and 21 = 20 + 1: the diagram partitioned so",
    "the partial products added: 200 + 10 + 3 + 60 = 273"])
P("U6 L8 A1 b2", "product", a=25, b=46)
C("U6 L8 A2 a", "which diagram is more helpful: a judgment")
P("U6 L8 A2 b1", "product", a=49, b=57)
P("U6 L8 A2 b2", "product", a=29, b=55)
C("U6 L9 WU", "which one doesn't belong")
P("U6 L9 A1 worked", "product", "worked", a=7, b=124, solution=[
    "area diagram: 7 by 100 + 20 + 4, parts 700, 140 and 28",
    "7 × 124 = 7 × (100 + 20 + 4) = (7 × 100) + (7 × 20) + (7 × 4)",
    "700 + 140 + 28 = 868"])
P("U6 L9 A1 worked 2", "product", "worked", a=7, b=124, solution=[
    "124 × 7 written in columns",
    "partial products: 7 × 4 = 28, 7 × 20 = 140, 7 × 100 = 700",
    "28 + 140 + 700 = 868"])
P("U6 L9 A1 b", "area_model_parts", side=8, parts=[200, 10, 7], areas=[None, None, None], n=217)
P("U6 L9 A2 worked", "product", "worked", a=8, b=3419, solution=[
    "3,419 × 8 written in columns",
    "partial products: 72, 80, 3,200, 24,000"])
P("U6 L9 A2 b1", "product", a=4, b=5342)
P("U6 L9 A2 b2", "product", a=7, b=983)
for i, (a, b) in enumerate([(30, 7), (15, 14), (50, 8), (25, 16)]):
    P(f"U6 L10 WU {i+1}", "product", a=a, b=b)
P("U6 L10 A1 worked", "product", "worked", a=64, b=87, solution=[
    "64 × 87 written in columns",
    "partial products: 28, 420, 320, 4,800",
    "28 + 420 + 320 + 4,800 = 5,568"])
P("U6 L10 A1 b", "product", a=31, b=15)
P("U6 L10 A2 a1", "product", a=19, b=32)
P("U6 L10 A2 a2", "product", a=32, b=19)
P("U6 L10 A2 b", "product", a=51, b=47)
for i, b in enumerate([101, 102, 203, 404]):
    P(f"U6 L11 WU {i+1}", "product", a=5, b=b)
P("U6 L11 A1 worked", "product", "worked", a=3, b=713, solution=[
    "713 × 3 written in columns",
    "partial products: 9, 30, 2,100",
    "9 + 30 + 2,100 = 2,139"])
P("U6 L11 A1 Kiran", "product", "solved", a=3, b=713, solution=[
    "(3 × 700) + (3 × 13), found mentally",
    "2,100 + 39 = 2,139"])
P("U6 L11 A1 b1", "product", a=212, b=4)
P("U6 L11 A1 b2", "product", a=3, b=4132)
P("U6 L11 A2 worked", "product", "worked", a=4, b=223, solution=[
    "223 × 4 written in columns",
    "partial products: 12, 80, 800",
    "12 + 80 + 800 = 892"])
P("U6 L11 A2 Kiran", "product", "worked", a=4, b=223, solution=[
    "223 × 4 written in columns",
    "the 1 ten of 4 × 3 = 12 written above the tens",
    "892"])
P("U6 L11 A2 b", "product", "solved", a=512, b=3, solution=[
    "500 × 3 = 1,500 and 12 × 3 = 36",
    "1,500 + 36 = 1,536"])
C("U6 L12 WU", "open: what the learner knows about a year")
P("U6 L12 A1 a", "convert", q=48, unit="week", to="day")
P("U6 L12 A1 b", "groups_total", k=3, x=366)
P("U6 L12 A1 c", "compare_difference", a="12 × 31", b=365)
P("U6 L12 A2 a", "convert", q=2074, unit="nickel", to="penny")
P("U6 L12 A2 b", "groups_total", k=4, x=2074)
C("U6 L12 A2 c", "a situation of the learner's own")
P("U6 L12 SS a", "product", "worked", a=4, b=5342, solution=[
    "5,342 = 5,000 + 300 + 40 + 2",
    "area diagram: 4 by 5,000 + 300 + 40 + 2, parts 20,000, 1,200, 160 and 8",
    "20,000 + 1,200 + 160 + 8 = 21,368"])
P("U6 L12 SS a way 2", "product", "worked", a=4, b=5342, solution=[
    "5,342 × 4 written in columns",
    "partial products: 4 × 2 = 8, 4 × 40 = 160, 4 × 300 = 1,200, 4 × 5,000 = 20,000",
    "8 + 160 + 1,200 + 20,000 = 21,368"])
P("U6 L12 SS b", "product", "worked", a=31, b=15, solution=[
    "31 = 30 + 1, 15 = 10 + 5; 31 × 15 written in columns",
    "partial products: 5 × 1 = 5, 5 × 30 = 150, 10 × 1 = 10, 10 × 30 = 300",
    "5 + 150 + 10 + 300 = 465"])
P("U6 L12 SS b way 2", "product", "worked", a=31, b=15, solution=[
    "31 = 30 + 1, 15 = 10 + 5",
    "area diagram: 30 + 1 by 10 + 5, parts 10 × 30 = 300, 10 × 1 = 10, 5 × 30 = 150, 5 × 1 = 5"])
C("U6 L13 WU", "estimate asked as too low / about right / too high")
C("U6 L13 A1 a", "questions of the learner's own")
P("U6 L13 A1 b", "quotient", a=84, b=7)
P("U6 L13 A2 a", "groups_count", t=85, x=5)
P("U6 L13 A2 b", "share_equally", t=110, k=6)
P("U6 L13 LS", "quotient", "solved", a=96, b=8, solution=[
    "8 × 10 = 80 and 8 × 2 = 16",
    "8 × 12 = 96: 96 ÷ 8 = 12"])
P("U6 L13 LS way 2", "quotient", "solved", a=96, b=8, solution=[
    "80 ÷ 8 = 10 and 16 ÷ 8 = 2",
    "96 ÷ 8 = 12"])
for i, a in enumerate([21, 35, 140, 196]):
    P(f"U6 L14 WU {i+1}", "quotient", a=a, b=7)
P("U6 L14 A1 a", "kth_multiple_base", k=8, v=104)
P("U6 L14 A1 b", "kth_multiple", b=13, k=15)
P("U6 L14 A1 c", "multiple_index", b=13, v=286)
P("U6 L14 A1 d", "count_multiples_upto", k=7, n=150)
P("U6 L14 A1 e", "divides_test", "solved", k=7, n=150, solution=[
    "(20 × 7) + (1 × 7) = 147",
    "150 = 21 × 7 + 3: remainder 3, so 150 is not a multiple of 7"])
P("U6 L14 A2 a", "which_divide", n=126, sizes=[6, 8, 9])
P("U6 L14 A2 b", "common_factor_among", "solved", ns=[126, 153], candidates=[6, 8, 9], solution=[
    "153 ÷ 6 has remainder 3: 6 is not the number",
    "153 ÷ 9 has no remainder: 9 is the number"])
P("U6 L14 LS", "divides_test", "solved", k=8, n=267, solution=[
    "10 × 8 = 80, 20 × 8 = 160, 30 × 8 = 240, 3 × 8 = 24",
    "33 × 8 = 264",
    "264 is 3 away from 267, not enough for another 8: 267 is not a multiple of 8"])
P("U6 L14 LS way 2", "divides_test", "solved", k=8, n=267, solution=[
    "160 ÷ 8 = 20; 107 left",
    "80 ÷ 8 = 10; 27 left",
    "24 ÷ 8 = 3; 3 left, not enough to make 8: 267 is not a multiple of 8"])
C("U6 L15 WU", "estimate asked as too low / about right / too high")
P("U6 L15 A1", "rect_side_from_area", "solved", A=189, side=7, solution=[
    "140 ÷ 7 = 20 and 49 ÷ 7 = 7",
    "189 ÷ 7 = 27"])
P("U6 L15 A2 a", "divides_test", k=6, n=197)
P("U6 L15 A2 b", "quotient_remainder", "solved", a=197, b=6, solution=[
    "180 is the greatest multiple of 10 that is also a multiple of 6 within 197: 197 − 180 = 17",
    "17 is not a multiple of 6; the greatest multiple of 6 within 17 is 12: 5 remain"])
C("U6 L16 WU", "open: what the learner knows about base-ten blocks")
for i, (a, b) in enumerate([(488, 4), (104, 8), (96, 4), (86, 2), (108, 9)]):
    P(f"U6 L16 A {i+1}", "quotient", a=a, b=b)
C("U6 L17 WU", "which one doesn't belong")
for i, (a, b) in enumerate([(64, 4), (117, 3), (235, 5), (432, 6)]):
    P(f"U6 L17 A {i+1}", "quotient", a=a, b=b)
P("U6 L17 LS", "quotient", "solved", a=712, b=4, solution=[
    "712 is 7 hundreds + 1 ten + 2 ones, put into 4 equal groups",
    "1 hundred in each group: 3 hundreds + 1 ten + 2 ones left",
    "= 30 tens + 1 ten + 2 ones = 28 tens + 3 tens + 2 ones = 28 tens + 30 ones + 2 ones = 28 tens + 32 ones",
    "28 ÷ 4 = 7: 7 tens in each group; 32 ÷ 4 = 8: 8 ones in each group",
    "178"])
for i, a in enumerate([90, 96, 960, 954]):
    P(f"U6 L18 WU {i+1}", "quotient", a=a, b=3)
P("U6 L18 A1 a", "quotient", a=465, b=5)
P("U6 L18 A1 worked", "quotient", "worked", a=465, b=5, solution=[
    "400 ÷ 5 = 80",
    "60 ÷ 5 = 12",
    "5 ÷ 5 = 1",
    "465 ÷ 5 = 93"])
P("U6 L18 A1 b", "quotient", a=428, b=4)
P("U6 L18 A2 worked", "quotient", "worked", a=465, b=5, solution=[
    "partial quotients:",
    "5 × 80 = 400; 465 − 400 = 65",
    "5 × 12 = 60; 65 − 60 = 5",
    "5 × 1 = 5; 5 − 5 = 0",
    "80 + 12 + 1 = 93"])
P("U6 L18 A2 b", "quotient", a=428, b=4)
C("U6 L19 WU", "notice and wonder")
P("U6 L19 A1 worked", "quotient_remainder", "worked", a=389, b=7, solution=[
    "partial quotients:",
    "40 sevens: 389 − 280 = 109",
    "7 sevens: 109 − 49 = 60",
    "8 sevens: 60 − 56 = 4",
    "40 + 7 + 8 = 55: 55 groups of 7, 4 left"])
P("U6 L19 A1 b", "divides_test", "solved", k=7, n=389, solution=[
    "7 × 55 = 385",
    "389 is 4 more than 385: 389 is not a multiple of 7"])
P("U6 L19 A1 c", "quotient_remainder", a=702, b=3)
P("U6 L19 A1 d", "divides_test", k=3, n=702)
P("U6 L19 A2 a", "divides_test", k=5, n=2316)
P("U6 L19 A2 b", "quotient_remainder", a=2316, b=5)
P("U6 L19 A3", "quotient", a=3294, b=3)
P("U6 L19 LS a", "quotient", "solved", a=5970, b=3, solution=[
    "5,970 is 30 less than 6,000, which is 3 × 2,000",
    "30 is 3 × 10, so 5,970 is 3 × 1,990"])
P("U6 L19 LS b", "quotient", "solved", a=6986, b=7, solution=[
    "6,986 is close to 7,000, which is 7 × 1,000",
    "6,986 is 14, or 7 × 2, less than 7,000: 6,986 is 7 × 998"])
P("U6 L20 A1 a", "packages_needed", k=4, n=378)
P("U6 L20 A1 b", "quotient_remainder", a=258, b=9)
P("U6 L20 A2 a", "equal_parts_with_rest", k=8, rest=6, total=1270)
P("U6 L20 A2 b1", "quotient", a=711, b=3)
P("U6 L20 A2 b2", "quotient", a=3128, b=8)
P("U6 L20 SS", "quotient_remainder", "worked", a=274, b=8, solution=[
    "partial quotients:",
    "8 × 20 = 160; 274 − 160 = 114",
    "8 × 10 = 80; 114 − 80 = 34",
    "8 × 4 = 32; 34 − 32 = 2",
    "20 + 10 + 4 = 34: 274 ÷ 8 is 34 with remainder 2"])
C("U6 L21 WU", "which one doesn't belong")
P("U6 L21 A1 a", "budget_left", budget=900, count=45, price=18)
P("U6 L21 A1 b", "product", a=14, b=35)
P("U6 L21 A2 a", "groups_count", t=3132, x=9)
P("U6 L21 A2 b", "expr_value", expr="2 × (3,132 ÷ 9)")
P("U6 L21 A2 c", "expr_value", expr="(2 × (3,132 ÷ 9)) × (7 + 5)")
C("U6 L22 WU", "how many do you see and how: open")
P("U6 L22 A1 a", "measure_compare", a=["×", "36 in", "24 in"], b=["×", "8 in", "8 ft"])
P("U6 L22 A1 b", "rect_area_lw", l="36 in", w="24 in")
ROOM = ["204 in", "4 yd", "3 yd", "3 ft", "8 ft", "180 in"]
P("U6 L22 A2 a", "polygon_perimeter", sides=ROOM, unit="ft")
P("U6 L22 A2 a2", "convert", q=64, unit="ft", to="in", note="64 ft is the perimeter found in part a")
P("U6 L22 A2 b", "measure_compare", a="1,200 in", b="768 in", note="768 in is the perimeter found in part a")
P("U6 L22 A2 c", "rectilinear_area", sides=ROOM, unit="ft²", turns=["left", "left", "right", "left", "left", "left"])
for i, (l, r) in enumerate([("50,000 − 999", "49,001"), ("4,799", "5,000 − 311"), ("3,005", "4,000 − 1,995"), ("2,000 − 1,234", "1,876")]):
    P(f"U6 L23 WU {i+1}", "expr_compare", left=l, right=r)
P("U6 L23 A1 a", "expr_value", expr="2 × (157 + 134 + 162 + 275)")
P("U6 L23 A1 b", "expr_value", expr="2,364 ÷ (3 × 2)")
P("U6 L23 A1 c", "measure_compare", a=["+", ["×", 5, "1,456 ft"], "2,364 ft"], b="2 mi")
P("U6 L23 A2 a", "share_equally", t=32550, k=7)
P("U6 L23 A2 b", "compare_difference", a=32550, b=28098)
P("U6 L23 A2 c", "take_away_many", x=120000, ys=[32550, 28098, 36249])
C("U6 L24 WU", "notice and wonder")
LANG = {"Navajo": 166826, "Yupik": 19750, "Dakota": 17855, "Apache": 13445, "Keres": 13190, "Cherokee": 11465, "Ojibwa": 9735, "Choctaw": 9635, "Zuni": 9615, "Pima": 6990}
P("U6 L24 A1 a", "compare_difference", a=166826, b=19750)
P("U6 L24 A1 b", "estimate_quotient", a=166826, b=19750)
P("U6 L24 A1 c", "sum_many", xs=[166826, 13445, 11465])
P("U6 L24 A1 d", "sum_vs", xs=[v for k, v in LANG.items() if k != "Navajo"], limit=166826)
C("U6 L24 A2", "the tables' text runs two rows together, so the source does not give their values")
C("U6 L25 WU", "how many do you see and how: open")
C("U6 L25 A1", "making paper flowers")
P("U6 L25 A2 a1", "repeat_extend", unit=["big", "big", "small", "small"], count=12)
P("U6 L25 A2 a2", "repeat_extend", unit=["big", "small", "small"], count=12)
P("U6 L25 A2 b big", "expr_value", expr="25 × 6 + 25 × 4")
P("U6 L25 A2 b small", "expr_value", expr="25 × 6 + 25 × 8")
P("U6 L25 A2 c", "quotient_remainder", a=155, b=16)
P("U6 L25 A2 d", "expr_value", expr="(155 × (1 + 2)) ÷ 2")
C("U6 L25 A3", "problems of the learner's own")
P("U6 PR A1", "divides_among", "review", k=10, ns=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50])
for i, (a, b) in enumerate([(14, 7), (13, 6), (23, 4)]):
    P(f"U6 PR A2 {i+1}", "product", "review", a=a, b=b)
P("U6 PR A2 4", "quotient", "review", a=85, b=5)
P("U6 PR A3", "part_plus_less", "review", a=418, d=135)
for n in [165, 18622, 675219]:
    P(f"U6 PR A4 {n}", "digit_value", "review", n=n, g=6)
P("U6 PR A4 b", "digit_value_ratio", "review", a=165, b=675219, g=6)
C("U6 PR A5", "the computations are pictures the source does not describe")
P("U6 PR A6 a", "pattern_terms", start=3, step=2, k=2, after=2)
P("U6 PR A6 b", "pattern_contains", start=3, step=2, v=20)
ASDF = ["a", "s", "d", "f"]
for n in [5, 10, 20]:
    P(f"U6 PR A7 a {n}", "repeat_nth", unit=ASDF, n=n)
P("U6 PR A7 b", "repeat_positions", unit=ASDF, item="f", k=6)
P("U6 PR A8 a", "pattern_terms", start=3, step=2, k=4, after=1)
P("U6 PR A8 b", "pattern_has_parity", start=8, step=4, parity="even")
P("U6 PR A8 c", "pattern_has_parity", start=3, step=2, parity="even")
P("U6 PR A9", "multiples_upto", k=8, n=80)
P("U6 PR A10", "multiples_upto", k=None, ks=[2, 3, 4, 5, 6, 7, 8, 9, 10], until_multiple_of=10)
P("U6 PR A11", "pattern_terms", start=7, step=2, k=2, after=1, note="new circles to grow a 3-by-3 square to 4-by-4 and 5-by-5")
P("U6 PR A12 a", "pattern_terms", start=6, step=4, k=3)
P("U6 PR A12 b", "pattern_terms", start=2, step=1, k=5)
P("U6 PR A13 a", "repeat_extend", unit=["~", "@"], count=6)
P("U6 PR A13 b", "repeat_pattern_meet", a=["@", "#", "$"], b=["~", "@"], after=6)
P("U6 PR B1 a", "estimate_product_vs", a=23, b=8, m=100)
P("U6 PR B1 b", "groups_total", k=23, x=8)
P("U6 PR B2", "product", a=7, b=64)
P("U6 PR B3 a", "area_model_read", side=8, parts=[500, 70, 3])
P("U6 PR B3 b", "product", a=4, b=3516)
P("U6 PR B4 a", "area_model_read", side=[40, 7], parts=[60, 5])
C("U6 PR B4 b", "whether a diagram is helpful: a judgment")
P("U6 PR B5 worked", "product", "worked", a=2518, b=6, solution=[
    "area diagram: 6 by 2,000 + 500 + 10 + 8",
    "2,518 × 6 written in columns, partial products: 48, 60, 3,000, 12,000",
    "48 + 60 + 3,000 + 12,000 = 15,108"])
P("U6 PR B5 b", "product", a=3172, b=5)
P("U6 PR B6 a", "product", a=65, b=43)
P("U6 PR B6 b", "product", a=45, b=38)
# the page shows only the column layout and its product; it asks where the digits come from
P("U6 PR B7 worked", "product", a=723, b=3)
P("U6 PR B7 b", "product", a=534, b=2)
P("U6 PR B8", "times_as_many", a=4218, k=3)
for i, (a, b, c) in enumerate([(5, 5783, 27914), (7, 8419, 54253), (9, 9999, 99999)]):
    P(f"U6 PR B9 {i+1}", "answer_check", expr=f"{a} × {b}", claim=c)
P("U6 PR B10 worked", "product", "worked", a=9, b=8235, solution=[
    "9 × 8,235 = (10 × 8,235) − 8,235 = 82,350 − 8,235",
    "82,350 − 8,235 written in columns",
    "82,350 − 8,235 = 74,115"])
P("U6 PR B10", "product", a=9, b=6789)
P("U6 PR C1 a", "share_equally", t=95, k=5)
P("U6 PR C1 b", "share_equally", t=68, k=4)
P("U6 PR C2 a", "factors", n=63)
P("U6 PR C2 b", "common_factor_among", ns=[63, 112], candidates=None)
P("U6 PR C3", "divides_test", k=6, n=194)
P("U6 PR C4", "rect_side_from_area", A=368, side=8)
P("U6 PR C5", "quotient", a=378, b=6)
P("U6 PR C6", "quotient", a=864, b=4)
P("U6 PR C7", "quotient_remainder", a=637, b=4)
P("U6 PR C8", "packages_needed", k=9, n=875)
P("U6 PR C9", "quotient_remainder", a=286, b=5)
P("U6 PR C10 a", "digit_sum_multiple_of_9", n=531)
P("U6 PR C10 b", "digit_sum_multiple_of_9", n=648)
P("U6 PR D1 a", "groups_total", k=4, x=478)
P("U6 PR D1 b", "groups_total", k=4, x=57)
P("U6 PR D1 c", "compare_difference", a="4 × 478", b="4 × 57")
P("U6 PR D2 a", "rect_perimeter", l=85, w=43)
P("U6 PR D2 b", "rect_area_lw", l=85, w=43)
P("U6 PR D3", "weighted_total", table={1: 218, 2: 167, 3: 287, 4: 138})
P("U6 PR D4", "packages_needed", k=12, n="23 × 25")
C("U6 PR D5", "measuring a room of the learner's own")
P("U6 PR D6", "rect_from_area_and_difference", A=720, d=6)

# ============================================================= unit 7: angles and angle measurement
C("U7 L1 WU", "notice and wonder")
C("U7 L1 A1", "describing and drawing cards that are not in the source")
C("U7 L1 A2", "lines of the learner's own choosing")
for i, (a, b) in enumerate([(90, 45), (270, 45), (270, 135), (360, 135)]):
    P(f"U7 L2 WU {i+1}", "difference", a=a, b=b)
C("U7 L2 A1", "card sort; the cards are not in the source")
for k in ["triangle", "rhombus", "trapezoid", "hexagon", "pentagon", "rectangle"]:
    P(f"U7 L2 A2 {k}", "draw_shape", shape=k)
C("U7 L2 A2 letters", "letters and numbers of the learner's own choosing")
C("U7 L3 WU", "how many segments one sees: no single answer")
C("U7 L3 A1", "explanations of whether a drawing can be done")
C("U7 L3 A2 lines", "lines of the learner's own choosing")
TRAP = poly([(63.5, 134.8), (171.5, 134.8), (144.3, 62.5), (63.5, 62.5)], right=[0, 3])
P("U7 L3 A2 trapezoid top-bottom", "sides_parallel", shape=TRAP, pair=[0, 2])
P("U7 L3 A2 trapezoid left-right", "sides_parallel", shape=TRAP, pair=[1, 3])
C("U7 L4 WU", "which one doesn't belong: no single answer")
C("U7 L4 A1", "a map and letters the source shows only as undescribed pictures")
C("U7 L4 A2", "sketches and logos of the learner's own")
C("U7 L5 WU", "notice and wonder")
C("U7 L5 A1", "describing and drawing cards that are not in the source")
for k, fig in [("A", drawing(lines=[[(49.7, 169.6), (132.5, 116.6)], [(151.4, 159.2), (35.5, 133.1)]])),
               ("B", poly([(196.0, 180.7), (266.8, 166.6), (266.8, 124.2), (196.0, 138.3)])),
               ("C", drawing(segments=[[(56.0, 92.3), (82.2, 12.3)]], curves=[[(56.0, 92.3), (75.6, 92.3), (85.6, 77.0), (95.6, 61.7), (105.6, 46.3), (115.6, 31.0), (135.6, 31.0)]])),
               ("D", drawing(rays=[[(281.6, 61.0), (198.1, 20.7)], [(298.6, 88.2), (212.5, 47.3)]]))]:
    P(f"U7 L5 A2 {k}", "is_angle", figure=fig)
C("U7 L5 A2 Clare Kiran", "a diagram the source does not describe")
C("U7 L5 A3", "angles the learner picks out in undescribed pictures and their own classroom")
C("U7 L5 SS", "definitions, no problem")
C("U7 L6", "which one doesn't belong and card sorts; the cards are not in the source")
C("U7 L7 WU", "notice and wonder")
C("U7 L7 A1", "describing angles in words of the learner's own")
for i, (a, b) in enumerate([("5:00", "3:00"), ("1:15", "1:20"), ("2:50", "11:20"), ("8:58", "9:35")]):
    P(f"U7 L7 A2 {i+1}", "clock_angle_compare", t1=a, t2=b)
C("U7 L7 A2 last", "a clock the source shows only as an undescribed picture")
C("U7 L8 WU", "what one knows about 360: no single answer")
C("U7 L8 A1 a-c", "turns the source shows only as undescribed pictures")
for d in [50, 130]:
    P(f"U7 L8 A1 sketch {d}", "draw_angle", d=d)
for d in [90, 60, 45, 30, 150, 135]:
    P(f"U7 L8 A2 {d}", "draw_angle", d=d)
S("U7 L8 A2 90", ["the half circle folded into halves: 90°"])
S("U7 L8 A2 60", ["fold to line up the ray with the 120° line, splitting 120° into two: 60°"])
S("U7 L8 A2 45", ["fold to line up the ray with the 90° line, splitting 90° into two: 45°"])
C("U7 L8 A2 1 degree", "an explanation")
C("U7 L8 A2 estimates", "angles the source shows only as undescribed pictures")
for i, (l, r) in enumerate([("2 × 45", "6 × 15"), ("4 × 45", "2 × 90"), ("3 × 45", "180 − 90"), ("6 × 45", "45 + 90 + 135")]):
    P(f"U7 L9 WU {i+1}", "expr_compare", left=l, right=r)
for d in [120, 60, 45, 30, 10, 1]:
    P(f"U7 L9 A1 {d}", "angle_turn_fraction", d=d)
C("U7 L9 A1 protractor", "how the protractor shows 1°: about the tool")
P("U7 L9 A1 twelve marks", "protractor_read", rays=[0, 12])
P("U7 L9 A1 thirty", "angle_units", k=30, u=1)
for i, (r1, r2) in enumerate([((99, 81), (180, 0)), ((0, 180), (22, 158)), ((121, 59), (180, 0)), ((0, 180), (155, 25))]):
    P(f"U7 L9 A2 {i+1}", "protractor_read", rays=[r1, r2])
P("U7 L9 A2 Elena Kiran", "protractor_read", rays=[(0, 180), (100, 80)])
for i, (a, b) in enumerate([(180, 2), (180, 4), (360, 8), (360, 16)]):
    P(f"U7 L10 WU {i+1}", "quotient", a=a, b=b)
C("U7 L10 A1", "angles the source shows only as undescribed pictures")
C("U7 L10 A2 folding", "folding paper")
for k, shape in [("A", poly([(53.3, 149.6), (97.3, 181.5), (141.3, 149.6), (124.5, 98.0), (70.1, 98.0)])),
                 ("B", poly([(189.7, 181.5), (277.6, 181.5), (277.6, 133.8), (189.7, 133.8)])),
                 ("C", poly([(53.3, 18.5), (141.3, 66.2), (141.3, 18.5)])),
                 ("D", poly([(193.9, 18.5), (225.9, 92.5), (273.4, 92.5), (241.4, 18.5)]))]:
    P(f"U7 L10 A2 {k}", "has_perpendicular", shape=shape)
C("U7 L11 WU", "estimates too low, about right and too high: no single answer")
P("U7 L11 A1 a", "draw_perpendicular", line={"oblique": True})
for d in [40, 20, 95]:
    P(f"U7 L11 A1 {d}", "draw_angle", d=d)
P("U7 L11 A1 reflex", "angle_missing_part", whole=360, known=[95], n=1)
for i, (lo, hi) in enumerate([(0, 35), (35, 80), (80, 120), (120, 180)]):
    P(f"U7 L11 A2 {'abcd'[i]}", "draw_angle_between", lo=lo, hi=hi)
C("U7 L11 A2 rest", "measuring a partner's angles and drawings of the learner's own")
C("U7 L11 SS", "summary, no problem")
for i, (k, x) in enumerate([(12, "1/12"), (120, "1/12"), (360, "1/12"), (360, "3/12")]):
    P(f"U7 L12 WU {i+1}", "whole_times_frac", k=k, x=x)
C("U7 L12 A1", "sorting the learner's own cards")
P("U7 L12 A2 a", "is_angle", figure=drawing(rays=[[(135.2, 34.6), (210.9, 34.6)], [(135.2, 34.6), (23.1, 34.6)]]))
C("U7 L12 A2 b", "an explanation")
for k, rays in [("a", [[(72.7, 20.0), (130.4, 20.1)], [(72.7, 20.0), (31.4, 58.7)]]),
                ("b", [[(135.1, 28.1), (35.5, 28.0)], [(135.1, 28.1), (33.7, 70.2)]]),
                ("c", [[(48.6, 29.3), (116.6, 11.1)], [(48.6, 29.3), (95.4, 76.7)]])]:
    P(f"U7 L12 A3 {k}", "angle_classify_drawn", angle=drawing(rays=rays))
P("U7 L12 A3 D", "angle_classify_parts", parts=[45, 45])
P("U7 L12 A3 E", "angle_classify", d=91)
P("U7 L12 A3 F", "shape_angle_classify", shape="rectangle")
P("U7 L12 A3 G", "polygon_angle_classify", shape=poly([(38.6, 44.2), (56.3, 76.3), (94.9, 76.3), (112.6, 44.2), (94.9, 12.2), (56.3, 12.2)], marked=2))
P("U7 L12 A3 H", "polygon_angle_classify", shape=poly([(22.6, 28.8), (46.8, 62.7), (130.2, 28.8)], marked=2))
P("U7 L12 A3 I", "angle_classify_parts", parts=[90, 90])
P("U7 L12 A3 J", "angle_classify_parts", parts=[12] * 5)
C("U7 L12 A3 roof", "a drawing the source does not describe")
BLOCKS = [poly([(12.9, 24.1), (31.4, 56.1), (49.9, 24.1)]), poly([(70.5, 24.1), (88.8, 56.1), (124.4, 56.1), (142.8, 24.1)]),
          poly([(153.5, 56.2), (172.0, 88.4), (190.5, 56.2), (172.0, 24.1)]),
          poly([(213.3, 56.2), (231.0, 88.3), (269.6, 88.3), (287.3, 56.2), (269.6, 24.2), (231.0, 24.2)]),
          poly([(310.1, 61.2), (347.1, 61.2), (347.1, 24.2), (310.1, 24.2)])]
P("U7 L12 A3 blocks a", "shape_meeting_angle_counts", shapes=BLOCKS, acute=2, obtuse=2)
P("U7 L12 A3 blocks b", "shape_meeting_angle_counts", shapes=BLOCKS, obtuse=0)
C("U7 L13 WU", "notice and wonder")
C("U7 L13 A1", "angles the source shows only as undescribed pictures")
C("U7 L13 A2", "a folded kite whose angles the source does not describe")
C("U7 L14 WU", "which one doesn't belong: no single answer")
P("U7 L14 A1 a", "angle_missing_part", whole=360, known=[], n=4)
P("U7 L14 A1 b", "angle_missing_part", "solved", whole=90, known=[], n=3, solution=[
    "divide 90° by 3 (or 180° by 6, or 360° by 12)",
    "30°"])
C("U7 L14 A1 drawing", "drawing a clock face")
for t in ["6:00", "8:00", "9:00", "11:00", "12:00"]:
    P(f"U7 L14 A2 {t}", "clock_angle", t=t)
P("U7 L14 A2 2:00-2:05", "minute_turn", start="2:00", end="2:05")
P("U7 L14 A2 2:05-2:30", "minute_turn", start="2:05", end="2:30")
P("U7 L14 A2 120", "minutes_for_turn", start="7:00", d=120)
for m in [10, 1, 4]:
    P(f"U7 L14 A2 {m} min", "minute_turn", amount=m, unit="minutes")
S("U7 L14 A2 10 min", ["10 minutes is twice 5 minutes, so the turn is twice 30°", "60°"])
S("U7 L14 A2 1 min", ["1 minute is 10 minutes divided by 10", "60° ÷ 10 = 6°"])
C("U7 L15 WU", "how many angles one sees in an undescribed photo")
P("U7 L15 A1 A", "angle_missing_part", whole=90, known=[62], n=1)
P("U7 L15 A1 B", "angle_missing_part", whole=180, known=[71, 90], n=1)
P("U7 L15 A1 C top", "angle_missing_part", whole=180, known=[108], n=1)
P("U7 L15 A1 C bottom", "angle_missing_part", whole=180, known=[154], n=1)
P("U7 L15 A1 D", "crossing_lines_angles", d=43)
C("U7 L15 A2", "info gap; the cards are not in the source")
P("U7 L15 SS a", "angle_missing_part", "worked", whole=90, known=[62], n=1, solution=[
    "the unknown angle and the 62° angle together make a right angle",
    "so the unknown angle is 28°"])
# the summary states each turn from the 360° of a full turn, without showing how each follows
for m in [60, 30, 15, 10]:
    P(f"U7 L15 SS {m} min", "minute_turn", amount=m, unit="minutes")
C("U7 L16", "notice and wonder, and figures of the learner's own")
for k in ["rectangle", "triangle", "hexagon"]:
    P(f"U7 PR A1 {k}", "draw_shape", "review", shape=k)
for k in ["rhombus", "rectangle", "square"]:
    P(f"U7 PR A2 {k}", "shape_is", "review", shape=poly([(0, 2), (4, 4), (8, 2), (4, 0)]), of=k)
C("U7 PR A3-A9", "lines of the learner's own, undescribed pictures, explanations and explorations without a single answer")
C("U7 PR B1-B2", "angles and clocks the source shows only as undescribed pictures")
P("U7 PR B3 a", "angles_fill_turn", d=10)
C("U7 PR B3 b", "an explanation")
for i, (r1, r2) in enumerate([((0, 180), (27, 153)), ((45, 135), (180, 0)), ((60, 120), (140, 40))]):
    P(f"U7 PR B4 {i+1}", "protractor_read", rays=[r1, r2])
for k, shape in [("A", poly([(22.8, 61.1), (48.7, 106.1), (74.6, 61.1), (48.7, 16.1)])),
                 ("B", poly([(198.8, 33.9), (176.8, 52.2), (181.5, 92.3), (141.0, 92.3), (141.0, 52.1), (110.0, 34.2)])),
                 ("C", poly([(234.2, 117.2), (306.2, 88.3), (274.3, 9.0), (273.5, 67.9)]))]:
    P(f"U7 PR B5 {k}", "has_perpendicular", shape=shape)
P("U7 PR B6", "angles_on_ray", d=35)
C("U7 PR B7-B9", "explorations, a pentagon to measure and an undescribed picture")
C("U7 PR C1", "an angle of the learner's own")
P("U7 PR C2 a", "angle_missing_part", whole=360, known=[], n=12)
P("U7 PR C2 b", "angles_fill_turn", d=20)
P("U7 PR C3 a", "angle_missing_part", whole=360, known=[], n=8)
P("U7 PR C3 b", "angle_missing_part", whole=360, known=[], n=5)
P("U7 PR C4 a", "angle_missing_part", whole=90, known=[15], n=3)
P("U7 PR C4 b", "angles_fill_turn", d=25)
for t in ["3:00", "5:00", "6:00"]:
    P(f"U7 PR C5 {t}", "clock_angle", t=t)
P("U7 PR C5 b", "hour_turn", start="3:00", end="7:00")
P("U7 PR C6", "minutes_for_minute_turn", d=210)
C("U7 PR C7", "a figure whose labels the source does not describe consistently")
P("U7 PR C8 x", "angle_missing_part", whole=180, known=[60, 90], n=1)
P("U7 PR C8 y", "angle_missing_part", whole=180, known=[98], n=1)
P("U7 PR C8 z", "angle_missing_part", whole=360, known=[56, 222], n=2)
C("U7 PR C9-C10", "explorations without a single answer")
for amt, unit in [(30, "seconds"), (10, "seconds"), (80, "minutes"), ("2.5", "hours")]:
    P(f"U7 PR C11 {amt} {unit}", "minute_turn", amount=amt, unit=unit)
for s, shape in [("triangle", poly([(20.3, 24.1), (38.8, 56.1), (57.3, 24.1)])), ("trapezoid", poly([(77.9, 24.1), (96.2, 56.1), (131.8, 56.1), (150.2, 24.1)])),
                 ("rhombus", poly([(160.9, 56.2), (179.4, 88.4), (197.9, 56.2), (179.4, 24.1)])),
                 ("hexagon", poly([(220.6, 56.2), (238.4, 88.3), (277.0, 88.3), (294.7, 56.2), (277.0, 24.2), (238.4, 24.2)]))]:
    P(f"U7 PR C12 a {s}", "count_angles", shape=shape)
for k, n in zip("abcdef", [3, 6, 6, 3, 6, 3]):
    P(f"U7 PR C12 b {k}", "angle_missing_part", whole=360, known=[], n=n)

# ============================================================= unit 8: properties of two-dimensional shapes
C("U8 L1", "which one doesn't belong, card sorts and categories of the learner's own")
for i, e in enumerate(["12 + 12 + 75", "12 1/2 + 12 1/2 + 75", "(2 × 12 1/2) + (4 × 12 1/2)", "7 × 12 1/2"]):
    P(f"U8 L2 WU {i+1}", "expr_value", expr=e)
C("U8 L2 A1", "triangle cards that are not in the source")
for k, pts in [("A", [(61.4, 184.9), (41.2, 111.4), (21.0, 184.9)]), ("B", [(179.1, 152.0), (120.7, 143.7), (120.7, 184.8), (179.1, 184.8)]),
               ("C", [(254.7, 193.1), (233.2, 131.2), (301.7, 176.8)]), ("D", [(51.7, 47.6), (88.3, 11.0), (15.1, 11.0)]),
               ("E", [(96.2, 45.0), (84.2, 110.3), (146.8, 88.2)]), ("F", [(155.7, 47.0), (176.1, 67.4), (214.1, 67.4), (155.7, 8.9)]),
               ("G", [(302.5, 79.3), (308.9, 112.9), (164.3, 105.1)]), ("H", [(291.5, 10.2), (233.6, 20.3), (297.0, 59.6)])]:
    P(f"U8 L2 A2 {k}", "shape_is", shape=poly(pts), of="right_triangle")
C("U8 L3 WU", "an undescribed photo")
C("U8 L3 A1 hunt", "quadrilateral cards that are not in the source")
for k, cond in [("a", {"acute_angles": [">", 2]}), ("b", {"obtuse_angles": [">", 2]}), ("c", {"right_angles": 3})]:
    P(f"U8 L3 A1 extra {k}", "shape_possible", shape="quadrilateral", condition=cond)
C("U8 L3 A2-A3", "statements and attributes of the learner's own")
C("U8 L4 WU", "notice and wonder")
C("U8 L4 A1 a", "a definition in the learner's words")
for k, fig in [("A", poly([(18.2, 165.7), (111.0, 195.3), (37.3, 130.3)])),
               ("B", drawing(curves=[[(191.5, 172.5), (202.2, 202.1), (243.8, 172.5), (191.5, 134.5), (139.2, 172.5), (180.9, 202.1), (191.5, 172.5)]])),
               ("C", poly([(287.3, 134.4), (287.3, 193.1), (343.0, 134.4)])),
               ("D", poly([(14.6, 52.4), (44.0, 81.7), (44.0, 67.0), (87.5, 67.0), (87.5, 81.7), (116.9, 52.4), (87.5, 23.0), (87.5, 37.7), (44.0, 37.7), (44.0, 23.0)])),
               ("E", poly([(164.6, 78.5), (189.7, 78.5), (189.7, 52.6), (233.5, 52.6), (233.5, 28.2), (164.6, 28.2)])),
               ("F", poly([(303.2, 90.0), (363.9, 53.8), (341.9, 14.5), (281.2, 50.7)]))]:
    P(f"U8 L4 A1 {k}", "symmetry_lines", figure=fig)
C("U8 L4 A2", "cards that are not in the source")
C("U8 L4 A3", "folding paper as far as it will go")
for i, xs in enumerate([[43, 57, 50, 7, 3, 40], [243, 57, 43, 257], [1043, 257, 57, 200, 43, 1000], [1943, 257, 1, 257, 1000, 943]]):
    P(f"U8 L5 WU {i+1}", "sum_many", xs=xs)
C("U8 L5 A1", "drawings on a grid the source does not give")
for k, half in enumerate([drawing(polygon=[(22.1, 50.3), (47.0, 93.6), (71.9, 50.3)], line=[(3.5, 50.2), (96.3, 50.2)]),
                          drawing(polygon=[(114.3, 50.3), (139.1, 93.6), (186.6, 93.6), (211.4, 50.3)], line=[(106.2, 93.8), (219.9, 93.8)]),
                          drawing(polygon=[(243.9, 93.8), (268.9, 137.4), (293.8, 93.8), (268.9, 50.3)], line=[(309.6, 121.5), (252.9, 23.3)]),
                          drawing(polygon=[(1, 2), (4, 9), (4, 5)], line=[(4, 0), (4, 11)]),
                          drawing(polygon=[(1, 2), (1, 4), (3, 6), (5, 6)], line=[(0, 6), (6, 6)]),
                          drawing(polygon=[(5, 10), (4, 7), (1, 7), (3, 5), (2, 2), (5, 4)], line=[(5, 0), (5, 11)]),
                          drawing(polygon=[(75.6, 69.0), (115.8, 110.0), (115.8, 68.5), (93.6, 45.8), (129.5, 45.8), (129.5, 17.3), (75.6, 17.3)], line=[(75.6, 1.2), (75.6, 121.6)])]):
    P(f"U8 L5 A2 {k+1}", "complete_symmetric", half=half)
C("U8 L5 A3", "figures of the learner's own")
P("U8 L6 WU", "sum_many", xs=[1, 2, 4, 6, 4, 2, 1])
LEVEL = drawing(segments=[[(3, 2), (3, 6)], [(9, 2), (9, 6)]])
P("U8 L6 A1 a", "complete_to_symmetry", segments=LEVEL, k=1)
P("U8 L6 A1 b", "complete_to_symmetry", segments=LEVEL, k=2)
P("U8 L6 A1 c", "complete_to_symmetry", segments=LEVEL, k=0)
P("U8 L6 A1 d", "complete_to_symmetry", segments=drawing(segments=[[(3, 2), (3, 4)], [(9, 2), (9, 6)]]), k=1)
P("U8 L6 A1 e", "complete_to_symmetry", segments=drawing(segments=[[(3, 1), (3, 5)], [(5, 3), (5, 7)]]), k=1)
for i, s in enumerate([{"sides": 3, "symmetry_lines": 1}, {"sides": 4, "symmetry_lines": 1}, {"sides": 4, "parallel_pairs": 2},
                       {"sides": 4, "perpendicular_pairs": 1}, "rectangle", {"sides": 6, "symmetry_lines": 1}]):
    P(f"U8 L6 A2 {i+1}", "draw_shape" if isinstance(s, str) else "draw_shape_with_attributes", shape=s)
C("U8 L6 SS", "definitions, no problem")
for i, (k, x) in enumerate([(6, "1/3"), (30, "1/3"), (60, "2/3"), (90, "2/3")]):
    P(f"U8 L7 WU {i+1}", "whole_times_frac", k=k, x=x)
P("U8 L7 A1 A", "polygon_perimeter_sides", sides=[18, 26, 13, 37], unit="feet")
P("U8 L7 A1 B", "polygon_perimeter_sides", sides=["1/5", "4/5", "1/5", "4/5"], unit="miles")
P("U8 L7 A1 C", "polygon_perimeter_sides", sides=[798] * 3, unit="inches")
P("U8 L7 A1 D", "polygon_perimeter_sides", sides=["6 1/3"] * 4, unit="centimeters")
C("U8 L7 A1 compare", "comparing expressions with a partner")
P("U8 L7 A2 A", "perimeter_from_attributes", shape=poly([(23.6, 288.4), (51.0, 306.0), (96.4, 292.7), (96.1, 198.5)], labels={1: 4, 2: "7 1/2"}, unit="cm", parallel_pairs=0, symmetry_lines=0))
P("U8 L7 A2 B", "perimeter_from_attributes", shape=poly([(220.3, 218.5), (244.3, 306.0), (289.7, 292.7), (289.0, 198.1)], labels={0: 7, 1: 4, 3: "5 3/4"}, unit="cm", parallel_pairs=1, symmetry_lines=0))
P("U8 L7 A2 C", "perimeter_from_attributes", shape=poly([(51.0, 40.1), (51.0, 135.1), (96.4, 121.8), (96.4, 26.6)], labels={1: 4, 2: "7 1/2"}, unit="cm", parallel_pairs=2, symmetry_lines=0))
P("U8 L7 A2 D", "perimeter_from_attributes", shape=poly([(213.5, 49.4), (249.1, 134.1), (294.4, 120.7), (280.7, 29.4)], labels={1: 4, 2: "7 1/2", 3: "5 3/4"}, unit="cm", parallel_pairs=1, symmetry_lines=1))
L7A3 = {"V": poly([(61.2, 168.2), (116.7, 145.8), (147.1, 167.2), (71.8, 198.3)], labels={0: "6 1/2", 1: "3 1/4"}, parallel_pairs=1),
        "W": poly([(204.7, 154.1), (215.5, 188.1), (281.9, 188.1), (271.2, 154.1)], labels={1: "6 1/2", 2: "3 1/4"}, parallel_pairs=2),
        "X": drawing(polygon=[(26.2, 86.5), (45.4, 17.4), (64.7, 86.5)], lines=[[(45.3, 6.0), (45.3, 99.3)]], labels={2: "3 1/4", 0: "6 1/2"}, parallel_pairs=0),
        "Y": drawing(polygon=[(163.8, 40.0), (106.6, 68.9), (170.9, 69.6), (228.1, 40.7)], lines=[[(96.7, 71.0), (241.3, 37.2)], [(159.8, 22.6), (174.9, 85.5)]], labels={3: "6 1/2"}),
        "Z": drawing(polygon=[(301.8, 17.3), (272.6, 31.9), (272.6, 93.4), (301.8, 108.0), (330.9, 93.4), (330.9, 31.9)],
                     lines=[[(301.8, 6.0), (301.8, 118.5)], [(337.7, 64.0), (262.7, 64.0)]], labels={2: "3 1/4"}, half_labels={1: "6 1/2"})}
for k, shape in L7A3.items():
    P(f"U8 L7 A3 {k}", "perimeter_from_attributes", shape=shape)
P("U8 L7 A3 expressions", "perimeter_expr_match", shapes=L7A3,
  exprs=["(2 × 6 1/2) + 3 1/4", "4 × 6 1/2", "(2 × 6 1/2) + (4 × 3 1/4)", "(2 × 6 1/2) + (2 × 3 1/4)"])
for i, (l, r) in enumerate([("1 1/5 + 2 2/5 + 3 3/5 + 4 4/5", "12"), ("10 − 1/2 − 2/2 − 3/2 − 4/2", "5"),
                            ("1 1/6 + 2 2/6 + 3 3/6 + 4 4/6 + 5 5/6", "15 3/6"), ("1/3 + 2/3 + 3/3", "3 × 2/3")]):
    P(f"U8 L8 WU {i+1}", "expr_compare", left=l, right=r)
P("U8 L8 A1 P", "side_from_perimeter_attributes", P=64, shape=poly([(40.0, 206.1), (157.4, 183.4), (40.0, 160.7)], labels={0: 26, 2: "?"}, symmetry_lines=1))
P("U8 L8 A1 Q", "side_from_perimeter_attributes", "solved", solution=[
    "the vertical line of symmetry makes the left and right sides equal; the horizontal one makes the top and bottom sides equal",
    "so all four sides have the same length"], P=64, shape=poly([(223.9, 182.9), (265.2, 224.1), (306.6, 182.9), (265.2, 141.7)], labels={0: "?"}, symmetry_lines=4))
P("U8 L8 A1 R", "side_from_perimeter_attributes", P=64, shape=poly([(40.1, 65.1), (96.0, 87.2), (152.0, 65.1), (130.7, 29.3), (61.4, 29.3)], labels={1: "?", 3: 13, 4: "9 1/2"}, symmetry_lines=1))
P("U8 L8 A1 S", "side_from_perimeter_attributes", P=64, shape=poly([(228.6, 92.9), (268.4, 92.9), (268.4, 63.3), (301.9, 63.3), (301.9, 23.7), (228.6, 23.7)], labels={2: "7 1/2", 3: "10 1/2", 4: "?"}, symmetry_lines=1))
P("U8 L8 A2", "symmetric_outline_enough", half=drawing(path=[(134.8, 103.9), (96.2, 65.4), (43.5, 118.1), (23.6, 98.2), (95.4, 26.3), (134.4, 65.4)], line=[(134.5, 28.2), (134.5, 122.3)],
  labels={0: "12 3/4", 1: 19, 2: 6, 3: 25, 4: "12 3/4"}), unit="in", have="145 in")
C("U8 L8 A2 paper", "an optional part that supposes the design's angles are right angles, which the drawing's are not")
# the summary says the missing sides of A and B can be found, but finds none
P("U8 L8 SS A", "side_from_perimeter_attributes", P=48, shape=drawing(polygon=[(39.2, 96.3), (80.7, 96.3), (80.7, 30.1), (60.0, 13.5), (39.2, 30.1)], line=[(59.8, 6.0), (59.8, 98.8)],
  labels={0: 8, 1: "?", 2: "?", 3: "?", 4: 14}))
P("U8 L8 SS B", "side_from_perimeter_attributes", P=48, shape=poly([(206.8, 21.3), (144.8, 53.7), (144.8, 96.3), (206.8, 63.8)], labels={0: 15, 1: "?", 2: "?", 3: "?"},
  parallel=[[0, 2], [1, 3]], equal=[[0, 2], [1, 3]]))
SAME("U8 L8 SS A", "U8 L8 LS A", [
    "the line of symmetry: the longer unlabelled side is 14, and the two shorter sides are equal",
    "8 + 14 + 14 taken from 48, and the result divided by 2: each shorter side"])
C("U8 L9-L10", "folded shapes the source shows only as pictures without descriptions")
for fold, sol in [(10, ["folded along the side of 10: the shape has two sides of 8 and two of 6", "(2 × 8) + (2 × 6) = 28"]),
                  (8, ["folded along the side of 8: the shape has two sides of 6 and two of 10", "(2 × 6) + (2 × 10) = 32"]),
                  (6, ["folded along the side of 6: the shape has two sides of 8 and two of 10", "(2 × 8) + (2 × 10) = 36"])]:
    P(f"U8 L9 LS fold {fold}", "unfolded_perimeter", "solved", sides=[8, 6, 10], fold=fold, solution=sol)
P("U8 L10 LS", "angle_missing_part", "solved", whole=360, known=[300], n=2, solution=[
    "the two unknown angles and the 300° angle make 360°",
    "the line of symmetry makes the two the same size: each is 30°"])
SHAPES_A1 = {"A": poly([(-9.5, 7.6), (-37.2, 55.5), (-64.8, 7.6)]), "B": poly([(82.6, 7.6), (82.6, 44.5), (27.3, 44.5)]),
             "C": poly([(137.9, 7.6), (137.9, 44.5), (211.6, 44.5), (211.6, 7.6)]), "D": poly([(-64.8, -66.1), (-18.7, -84.5), (27.3, -66.1), (-18.7, -47.6)]),
             "E": poly([(45.8, -84.5), (45.8, -29.2), (101.0, -29.2), (101.0, -84.5)]), "F": poly([(128.7, -84.5), (202.4, -84.5), (220.8, -47.6), (147.1, -47.6)])}
for k in ["quadrilateral", "rhombus", "rectangle"]:
    P(f"U8 PR A1 {k}", "shapes_of_kind", "review", shapes=SHAPES_A1, of=k)
P("U8 PR A2 perimeter", "rect_perimeter", "review", l=13, w=6)
P("U8 PR A2 area", "rect_area_lw", "review", l=13, w=6)
C("U8 PR A3", "pictures the source does not describe")
C("U8 PR A4", "attributes of the learner's choosing: many answers")
TRI = {"A": poly([(-62.9, 26.6), (-17.6, -18.7), (39.1, -18.7)]), "B": poly([(50.5, 55.0), (95.8, -18.7), (118.5, 55.0)]),
       "C": poly([(169.5, -18.7), (237.5, 38.0), (169.5, 38.0)]), "D": poly([(322.6, -18.7), (367.9, 26.6), (277.2, 26.6)])}
for k in ["right_triangle", {"obtuse_angles": [">=", 1]}, {"acute_angles": 3}]:
    P(f"U8 PR A5 {k}", "shapes_of_kind" if isinstance(k, str) else "shapes_with_attributes", shapes=TRI, of=k)
C("U8 PR A6", "attributes of the learner's choosing: many answers")
LETTERS = {"A": [[(-70.5, 9.83), (-49.25, 66.52), (-27.98, 9.83)], [(-59.88, 38.18), (-38.62, 38.18)]],
           "C": [[(71.23, 59.44), (31.14, 59.44), (31.14, 19.35), (71.23, 19.35)]],
           "G": [[(170.44, 59.44), (130.35, 59.44), (130.35, 19.35), (170.44, 19.35), (178.75, 39.39)], [(149.18, 38.18), (177.53, 38.18)]],
           "N": [[(-70.5, -103.56), (-70.5, -46.86), (-27.98, -103.56), (-27.98, -46.86)]],
           "O": [[(78.32, -75.21), (49.97, -46.86), (21.62, -75.21), (49.97, -103.56), (78.32, -75.21)]],
           "Z": [[(127.92, -46.86), (170.44, -46.86), (127.92, -103.56), (170.44, -103.56)]]}
for L, paths in LETTERS.items():
    P(f"U8 PR A7 {L}", "symmetry_lines", figure=drawing(paths=paths))
P("U8 PR A8 a", "complete_symmetric", half=drawing(polygon=[(2, 5), (8, 5), (7, 8)], line=[(0, 5), (10, 5)]))
P("U8 PR A8 b", "complete_symmetric", half=drawing(polygon=[(-3, -1), (1, -4), (1, -1), (-3, 2)], line=[(1, -6), (1, 4)]))
SNOW = []
for k in range(6):
    t = k * 60
    for a, r in [(-30, 0.5), (-22, 1.0), (0, 1.15), (22, 1.0)]:
        SNOW.append((round(100 * r * math.cos(math.radians(t + a)), 1), round(100 * r * math.sin(math.radians(t + a)), 1)))
P("U8 PR A9", "symmetry_lines", figure=poly(SNOW))
for s in ["rectangle", "rhombus", "square"]:
    P(f"U8 PR A10 {s}", "symmetry_lines_of_kind", shape=s)
P("U8 PR B1 a", "perimeter_of_kind", shape="rhombus", side=13)
P("U8 PR B1 b", "area_from_attributes", shape="rectangle", figure=poly([(-69.2, 12.5), (-69.2, 57.8), (44.2, 57.8), (44.2, 12.5)], labels={1: 19, 3: 19}), unit="ft")
P("U8 PR B2", "perimeter_from_attributes", shape=drawing(polygons=[[(141.5, 105.7), (117.0, 87.9), (92.5, 105.7), (101.8, 134.5), (132.2, 134.5)],
  [(132.1, 221.9), (101.9, 221.9), (101.9, 134.5), (132.1, 134.5)], [(224.5, 132.9), (215.2, 161.7), (132.1, 134.7), (141.4, 106.0)],
  [(9.5, 132.9), (18.8, 161.7), (101.9, 134.7), (92.6, 106.0)], [(168.3, 17.5), (192.7, 35.3), (141.4, 106.0), (116.9, 88.2)],
  [(65.6, 17.5), (41.1, 35.3), (92.5, 106.0), (116.9, 88.2)]], labels={1: {0: "1 1/2", 1: 5}}, congruent=[1, 2, 3, 4, 5]), unit="ft")
C("U8 PR B2 lines", "an undescribed picture")
C("U8 PR B3-B5", "pictures the source does not show in words, and designs of the learner's own")

# ============================================================= unit 9: putting it all together
for i, (k, x) in enumerate([(5, "10/5"), (9, "6/3"), (8, "11/4"), (6, "12/10")]):
    P(f"U9 L1 WU {i+1}", "whole_times_frac", k=k, x=x)
P("U9 L1 A1 a", "whole_times_frac", k=5, x="2/6")
P("U9 L1 A1 b", "whole_times_frac", k=3, x="2/3")
P("U9 L1 A1 c", "frac_expr_greater", a="5 × 2/6", b="3 × 2/3")
P("U9 L1 A2", "subset_sum", sizes=["2/6", "2/6", "2/6", "11/10", "1 2/5", "9/10", "2/6", "6/12", "3/6", "2/6", "2/6", "12/12", "2/6", "3/5", "2/6"], k=None, t="2")
FR = ["15/12", "7/12", "21/12", "18/12"]
P("U9 L1 A3 a", "frac_sum", xs=FR)
P("U9 L1 A3 b", "pair_meeting", xs=FR, condition={"difference": ["<", "1/3"]})
P("U9 L1 A3 c", "pair_meeting", xs=FR, condition={"sum": [">", 3]})
P("U9 L1 A3 d", "signs_to_make", xs=["5/12", "8/12", "3/12", "2/12"], target="1")
P("U9 L1 A3 e", "signs_to_make", xs=["15/10", "13/100", "53/100", "9/10"], target="1")
P("U9 L2 WU 1", "sum", a=38, b=62)
for i, xs in enumerate([["38 2/6", "62 3/6"], ["38 2/6", "62 3/6", "17 1/6"], ["138 2/6", "162 3/6", "17 2/6"]]):
    P(f"U9 L2 WU {i+2}", "frac_sum", xs=xs)
P("U9 L2 A1 a", "take_away_many", x="1", ys=["7/12", "1/4"])
P("U9 L2 A1 b", "frac_vs_benchmark", x="7/12", b="1/2")
P("U9 L2 A1 c", "take_away_many", x="1", ys=["7/12", "1/4", "1/6"])
P("U9 L2 A2 a", "frac_difference", x="54", y="3 3/8")
P("U9 L2 A2 b", "start_gain_loss", start="54", gain="18/8", loss="3 3/8")
P("U9 L2 A2 b synth", "frac_sum", "solved", xs=["50 5/8", "18/8"], note="50 5/8 is 54 − 3 3/8, part a's result", solution=[
    "18/8 = 8/8 + 8/8 + 2/8 = 2 2/8",
    "50 5/8 + 2 2/8 = 52 7/8"])
P("U9 L2 A2 c1", "frac_difference", x="44", y="1 3/4")
P("U9 L2 A2 c2", "start_gain_loss", start="44", gain="4 1/2", loss="1 3/4")
P("U9 L2 A2 d", "frac_difference", x="54", y="51 7/8")
for i, x in enumerate(["1", "1 4/10", "2 4/10", "10 5/10"]):
    P(f"U9 L3 WU {i+1}", "frac_difference", x=x, y="8/10")
DIEGO_T = ["10 25/100", "11 40/100", "9 7/10", "10 5/100"]
JADA_T = ["11 9/10", "9 8/10", "9 84/100", "10 60/100"]
P("U9 L3 A1 a", "sums_compare", xs=DIEGO_T, ys=JADA_T)
P("U9 L3 A1 b", "sum_vs", xs=DIEGO_T, limit="40.27")
C("U9 L3 A2", "problems of the learner's own writing")
for i, (a, b) in enumerate([(87, 24), (387, 124), (6387, 129), (6387, 4329)]):
    P(f"U9 L4 WU {i+1}", "difference", a=a, b=b)
C("U9 L4 A1", "calculations the source shows only as pictures")
P("U9 L4 A2 a", "difference", "worked", a=20000, b=472, solution=[
    "472 + 8 = 480",
    "480 + 20 = 500",
    "500 + 500 = 1,000",
    "1,000 + 19,000 = 20,000",
    "19,000 + 500 + 20 + 8 = 19,528"])
P("U9 L4 A2 a Priya", "difference", "solved", a=20000, b=472, solution=[
    "20,000 − 472 written in columns",
    "decomposed in turn: a ten-thousand into 10 thousands, a thousand into 10 hundreds, a hundred into 10 tens, a ten into 10 ones",
    "column by column: 10 − 2 = 8, 9 − 7 = 2, 9 − 4 = 5, 9 − 0 = 9, 1 − 0 = 1",
    "19,528"])
P("U9 L4 A2 a Han", "difference", "solved", a=20000, b=472, solution=[
    "472 + ? = 20,000 written in columns",
    "the missing digits found place by place from the ones, a 1 carried to each next place",
    "? = 19,528"])
P("U9 L4 A2 b", "difference", "solved", a=50400, b=1389, solution=[
    "1,389 + 11 = 1,400",
    "1,400 + 49,000 = 50,400",
    "49,000 + 11 = 49,011"])
P("U9 L4 A2 b Han", "difference", "solved", a=50400, b=1389, solution=[
    "1,389 + ? = 50,400 written in columns",
    "the missing digits found place by place from the ones, carrying where needed",
    "? = 49,011"])
P("U9 L4 A2 b Priya", "difference", "solved", a=50400, b=1389, solution=[
    "50,400 − 1,389 written in columns",
    "decomposed: 5 ten-thousands become 4 ten-thousands and 10 thousands; 4 hundreds become 3 hundreds and 10 tens; 10 tens become 9 tens and 10 ones",
    "column by column: 10 − 9 = 1, 9 − 8 = 1, 3 − 3 = 0, 10 − 1 = 9, 4 − 0 = 4",
    "49,011"])
C("U9 L5 WU", "estimates too low, about right and too high: no single answer")
P("U9 L5 A1 a", "product", a=215, b=3)
for a, b in [(521, 3), (6121, 4), (305, 9)]:
    P(f"U9 L5 A1 {a}", "product", a=a, b=b)
P("U9 L5 A2 worked", "product", "worked", a=34, b=21, solution=[
    "34 × 21 written in columns",
    "partial products: 4, 30, 80, 600",
    "4 + 30 + 80 + 600 = 714"])
P("U9 L5 A2 worked B", "product", "worked", a=34, b=21, solution=[
    "34 × 21 written in columns",
    "34 and 680",
    "34 + 680 = 714"])
P("U9 L5 A2 a", "product", a=44, b=12)
P("U9 L5 A2 b", "product", a=63, b=21)
P("U9 L5 LS", "product", "solved", a=33, b=12, solution=[
    "33 × 12 written in columns",
    "partial products: 6, 60, 30, 300",
    "6 + 60 + 30 + 300 = 396"])
P("U9 L5 LS way 2", "product", "solved", a=33, b=12, solution=[
    "33 × 2 = 66",
    "33 × 10 = 330",
    "66 + 330 = 396"])
P("U9 L5 LS way 3", "product", "solved", a=33, b=12, solution=[
    "area diagram: 30 + 3 by 10 + 2, parts 10 × 30 = 300, 10 × 3 = 30, 2 × 30 = 60, 2 × 3 = 6"])
for i, a in enumerate([48, 480, 528, 5280]):
    P(f"U9 L6 WU {i+1}", "quotient", a=a, b=3)
P("U9 L6 A1", "quotient", a=7465, b=5)
P("U9 L6 A2 a", "quotient", a=3681, b=9)
C("U9 L6 A2 b", "calculations the source shows only as pictures")
P("U9 L6 A2 c", "quotient", a=5016, b=8)
C("U9 L7 WU", "notice and wonder")
P("U9 L7 A1 meal", "times_as_many", a=2, k=12)
P("U9 L7 A1 gas", "times_as_many_find_small", b=8, k=2)
P("U9 L7 A1 jeans", "times_as_many", a=31, k="2.5")
P("U9 L7 A1 shoes", "times_as_many_find_small", b=143, k=4)
P("U9 L7 A1 internet", "times_as_many", a=13, k=14)
P("U9 L7 A1 afford", "sum_vs", xs=["76 × 23", "27 × 7"], limit=2000)
P("U9 L7 A2 apartment", "times_as_many_find_small", b=1300, k=2)
P("U9 L7 A2 outside", "times_as_many", a=112, k=9)
P("U9 L7 A2 utilities", "times_as_many_find_k", a=73, b=152, about=True)
P("U9 L7 A2 pass", "times_as_many_find_small", b=70, k=3)
P("U9 L7 A2 preschool", "times_as_many_find_k", a=162, b=906, about=True)
P("U9 L7 A2 months US", "how_many_fit", A=3000, s="9 × 112")
P("U9 L7 A2 months Ghana", "how_many_fit", A=3000, s=112)
for i, a in enumerate([848, 4848, 4852, 5848]):
    P(f"U9 L8 WU {i+1}", "quotient_remainder" if a % 8 else "quotient", a=a, b=8)
P("U9 L8 A1 A", "expr_compare", left="17 + 52 × 11", right="589")
P("U9 L8 A1 B", "expr_compare", left="17 × 54 + 11", right="600")
P("U9 L8 A1 C", "expr_compare", left="3 × 11 × 17 + 54", right="600")
P("U9 L8 A2 A", "packages_needed", k=27, n=375)
P("U9 L8 A2 B", "packages_needed", k=48, n=375)
for k in [27, 48]:
    P(f"U9 L8 A2 spare {k}", "packages_spare", k=k, n=375)
P("U9 L8 A2 C", "packages_needed", k=72, n=375)
P("U9 L8 A2 C spare", "packages_spare", k=72, n=375)
for i, (a, b) in enumerate([(5000, 403), (5300, 473), (25300, 493), (26000, 1493)]):
    P(f"U9 L9 WU {i+1}", "difference", a=a, b=b)
C("U9 L9", "questions and problems of the learner's own writing")
C("U9 L10", "estimation from undescribed pictures and assumptions of the learner's own")
C("U9 L11", "which one doesn't belong, and items of the learner's own")
for i, (k, x) in enumerate([(6, "1/4"), (6, "3/4"), (18, "3/4"), (180, "3/4")]):
    P(f"U9 L12 WU {i+1}", "whole_times_frac", k=k, x=x)
for a, b in [(15, 29), (30, 58)]:
    P(f"U9 L12 A1 {a}+{b}", "sum", a=a, b=b)
for a, b in [(91, 11), (91, 16), (391, 86)]:
    P(f"U9 L12 A1 {a}-{b}", "difference", a=a, b=b)
for a in [35, 70, 210]:
    P(f"U9 L12 A2 {a}", "quotient", a=a, b=5)
for a in [21, 42]:
    P(f"U9 L12 A2 {a}x7", "product", a=a, b=7)
C("U9 L12 A2 new", "expressions of the learner's own writing")
P("U9 L12 A3 a", "sum", a=75, b=30)
P("U9 L12 A3 b", "difference", a=160, b=51)
P("U9 L12 A3 c", "quotient", a=24, b=8)
P("U9 L12 A3 d", "whole_times_frac", k=3, x="1/6")
C("U9 PR", "unit 9 has no practice problems")
