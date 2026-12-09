"""Eureka Math grade 4, Module 4: Angle Measure and Plane Figures (Teacher Edition, 2015). See __init__.py for how
each problem is written."""
from forms import form
from eureka4 import make
from figures import drawing, img

W = make(4)

form("draw_named", "a kind of figure (segment, line, ray or angle) and the named points it must pass through or start at",
     "a drawing of it, and its name in symbols")
form("all_segments", "points, no three in a line", "every segment joining two of them")
form("perpendicular_pairs", "a drawn figure with its vertices labelled",
     "its right angles, and the pair of perpendicular sides at each (or that it has none)")
form("count_perpendicular_pairs", "a drawn polygon", "how many pairs of perpendicular sides it has")
form("claim_true", "a general statement about shapes", "whether it is true, and why")
form("parallel_pairs", "a drawn polygon with its vertices labelled", "its pairs of parallel sides (or that it has none)")
form("draw_parallel", "a line", "a line parallel to it")
form("parallel_from_construction", "lines given by how they are drawn: each through a named point, perpendicular to "
     "a named line", "which lines are parallel, and why")
form("clock_angle_is", "a time and a measure d", "whether the clock's hands make a d° angle at that time, and why")
form("corner_by_fitting", "a shape and one of its corners, copies of which fit around a point corner to corner",
     "the measure of the corner")
form("angle_from_corners", "corners of known shapes placed side by side at one point, together making an angle",
     "the measure of the angle they make")
form("figure_angle", "lines and rays through one point (named by points on them, with any right angles marked), "
     "the measures of some angles there, and one angle to find", "that angle's measure")
form("symmetry_tells", "a drawn figure with its lines of symmetry marked, and some of its angles named",
     "what the lines of symmetry tell about those angles, and why")
form("non_triangle_points", "named points on a grid", "three of them that don't make a triangle when joined by segments, "
     "and why")
form("figure_claim_true", "a drawn figure with its stated facts, and a statement about it", "whether the statement "
     "is true, and why")
form("construct_with_attributes", "attribute counts a shape must have (sides, equal sides, kinds of angles, parallel "
     "pairs) and the paper it is drawn on (plain, square grid or triangular grid)", "such a shape drawn with ruler "
     "and angle tools (protractor or right angle template), and its most specific name")
form("name_drawn_shape", "a drawn shape, with the facts known about its parts", "its attributes and its most "
     "specific name")
form("kinds_differ", "two kinds of shape (named), neither a special case of the other", "the attributes that tell "
     "them apart")
form("special_case_attribute", "two kinds of shape (named), every shape of the first being one of the second",
     "the attribute that makes the first a special case of the second")
form("protractor_claim", "a drawn angle, how a protractor is placed on it, and the reading claimed as its measure",
     "whether the claim is right, and why")
form("name_parts", "a drawn polygon with its vertices labelled", "its sides as segments and its angles, named")

# ------------------------------------------------------------------ Lesson 1 (TE pp. 13-25)
W("M4 L1 CD P1 segment", "draw_named", kind="worked", figure="segment", points=["A", "B"], solution=[
    "two points marked with small dots and labelled A and B",
    "a straightedge connects point A to point B",
    "the segment is named by its endpoints: AB, or BA, with a bar over the letters"])
W("M4 L1 CD P1 line", "draw_named", figure="line", points=["A", "C"], solution=[
    "point C marked off segment AB; segment AC drawn with a straightedge",
    "the segment extended a little past A and past C, with an arrow at each end, since a line goes on without end "
    "both ways",
    "named line AC, or CA, with a two-headed arrow over the letters"])
W("M4 L1 CD P2 ray", "draw_named", figure="ray", points=["B", "D"], solution=[
    "point D marked off the segment and the line",
    "a straightedge from point B, the endpoint, through point D and past it, with an arrow at the end past D",
    "named ray BD, with a one-way arrow over the letters, B first since the ray starts at B; not DB"])
W("M4 L1 CD P2 angle", "draw_named", figure="angle", points=["D", "B", "E"], solution=[
    "point E marked, not in line with the figures already drawn; ray BE drawn",
    "rays BD and BE share the endpoint B, so they make an angle",
    "an arc drawn between the rays to mark the angle",
    "named ∠DBE, or ∠EBD, the shared endpoint in the middle"])
W("M4 L1 CD P3", "name_parts", polygon="rectangle", vertices=["A", "B", "C", "D"], solution=[
    "rectangle ABCD sketched with a straightedge",
    "four segments meet at four points: AB, BC, CD and DA",
    "each segment is part of a ray from the corner, so two segments meeting at a corner make an angle",
    "the angles inside: ∠ABC, ∠BCD, ∠CDA and ∠DAB"])


def pts(v, k=0.72):
    """Points read off a 100-dpi page image (y down), as page points (1/72 in), y up."""
    return img([(round(x * k, 1), round(y * k, 1)) for x, y in v])


def angle(v, a, b, k=0.72):
    """The angle with vertex v and rays through a and b, read off a page image at 100 dpi."""
    v, a, b = pts([v, a, b], k)
    return drawing(rays=[[v, a], [v, b]])


# ------------------------------------------------------------------ Lesson 2 (TE pp. 26-41)
W("M4 L2 AP 1", "all_segments", kind="solved", points=["A", "B", "C"], solution=[
    "segments drawn joining each pair: AB, BC and CA",
    "3 segments"])
W("M4 L2 AP 2", "all_segments", kind="solved", points=["D", "E", "F", "G"], solution=[
    "segments drawn joining each pair: DE, DF, DG, EF, EG and FG",
    "6 segments"])
W("M4 L2 CD P2 B", "angle_classify_drawn", angle=angle((428, 230), (313, 118), (330, 312), k=0.9), solution=[
    "the right angle template laid with its corner on the vertex and one side along one ray",
    "the other ray falls inside the template: the opening is smaller than the right angle",
    "less than a right angle: acute"])
W("M4 L2 CD P2 C", "angle_classify_drawn", angle=angle((562, 258), (500, 125), (463, 320), k=0.9), solution=[
    "the right angle template laid with its corner on the vertex and one side along one ray",
    "the template fits inside the angle: the other ray falls outside the template",
    "greater than a right angle: obtuse"])
W("M4 L2 CD P3 right", "draw_angle", d=90, solution=[
    "one ray drawn with a straightedge",
    "a second ray drawn from the same endpoint along the right angle template's other side",
    "the shared endpoint labelled B, the middle letter of ∠ABC",
    "a small square drawn in the angle to mark it right"])
W("M4 L2 CD P3 straight", "angle_classify_drawn",
  angle=drawing(rays=[[(50, 0), (0, 0)], [(50, 0), (100, 0)]], points={"X": (0, 0), "Y": (50, 0), "Z": (100, 0)}),
  solution=[
    "rays YX and YZ share the endpoint Y, so ∠XYZ is an angle",
    "X, Y and Z lie on one line: a straight angle"])
for k, v, a, b, cmp, kind in (
        ("b", (583, 152), (668, 103), (683, 152), "less than", "acute"),
        ("c", (115, 338), (115, 245), (212, 338), "equal to", "right"),
        ("d", (612, 332), (589, 245), (705, 332), "greater than", "obtuse"),
        ("e", (170, 411), (73, 425), (260, 447), "greater than", "obtuse"),
        ("f", (655, 390), (588, 438), (715, 470), "equal to", "right"),
        ("g", (175, 533), (113, 598), (262, 552), "greater than", "obtuse"),
        ("h", (603, 592), (591, 505), (693, 592), "greater than", "obtuse"),
        ("i", (130, 717), (188, 657), (200, 773), "less than", "acute"),
        ("j", (672, 742), (614, 675), (701, 657), "less than", "acute")):
    W(f"M4 L2 PS 1{k}", "angle_classify_drawn", kind="solved", angle=angle(v, a, b), solution=[
        f"compared with a right angle: {cmp}",
        kind])


def named(v, k=0.72):
    """A polygon read off a page image at 100 dpi, given as {name: (x, y)} in order: the polygon and its named points."""
    names = list(v)
    p = pts([v[n] for n in names], k)
    d = drawing(polygon=p, points=dict(zip(names, p)))
    return d


# ------------------------------------------------------------------ Lesson 3 (TE pp. 42-55)
for letter, segs, says in (
        ("T", [[(0, 40), (40, 40)], [(20, 40), (20, 0)]], ["the segments meet to make a right angle", "perpendicular"]),
        ("L", [[(0, 40), (0, 0)], [(0, 0), (30, 0)]], ["the segments meet to make a right angle", "perpendicular"]),
        ("V", [[(0, 40), (20, 0)], [(20, 0), (40, 40)]], ["the segments make no right angle", "not perpendicular"])):
    W(f"M4 L3 CD P1 {letter}", "has_perpendicular", shape=drawing(segments=segs), solution=says + [
        "checked with the right angle template"])
W("M4 L3 CD P1 X", "has_perpendicular", shape=drawing(lines=[[(0, 0), (40, 20)], [(0, 20), (40, 0)]]), solution=[
    "the lines cross but make no right angles",
    "not perpendicular: intersecting lines"])
PENTAGON = named({"I": (617, 243), "J": (667, 290), "K": (648, 358), "L": (578, 358), "H": (558, 290)})
W("M4 L3 CD P2", "perpendicular_pairs", figure=PENTAGON, solution=[
    "the right angle template's edges laid on the sides do not match",
    "the sides make obtuse angles, not right angles",
    "no perpendicular sides"])
W("M4 L3 CD P4", "draw_perpendicular", line=drawing(lines=[[(0, 0), (40, 30)]], points={"A": (0, 0), "B": (40, 30)}),
  solution=[
    "the right angle template laid with one edge along the line and its corner on it",
    "a line drawn along the template's other edge",
    "the two lines make two right angles; one marked with a small square",
    "the paper may be turned so the line is horizontal, which makes the drawing easier"])
for k, fig, lines in (
        ("a", named({"A": (148, 247), "B": (276, 247), "D": (276, 316), "C": (148, 316)}),
         ["right angles marked with small squares at A, B, C and D",
          "AB ⊥ BD; BD ⊥ CD; CD ⊥ CA; CA ⊥ AB"]),
        ("c", named({"E": (140, 457), "F": (250, 433), "G": (162, 563)}),
         ["a right angle marked with a small square at E",
          "GE ⊥ EF"]),
        ("e", named({"A": (214, 614), "W": (267, 690), "F": (177, 755), "Z": (121, 682)}),
         ["right angles marked with small squares at A, W, F and Z",
          "AW ⊥ WF; WF ⊥ FZ; FZ ⊥ ZA; AZ ⊥ AW"]),
        ("h", named({"U": (590, 800), "V": (638, 848), "W": (638, 928), "X": (548, 928), "Y": (548, 848)}),
         ["right angles marked with small squares at U, W and X",
          "VW ⊥ WX; WX ⊥ XY; YU ⊥ UV"])):
    W(f"M4 L3 PS 4{k}", "perpendicular_pairs", kind="solved", figure=fig, solution=lines)
W("M4 L3 PS 5", "count_perpendicular_pairs", kind="solved",
  shape=drawing(polygon=pts([(320, 130), (447, 130), (447, 181), (498, 181), (498, 283), (447, 283), (447, 334),
                             (320, 334), (320, 283), (269, 283), (269, 181), (320, 181)])), solution=[
    "a small square marked at each of the 12 corners, 8 inside the figure and 4 outside",
    "12 pairs of perpendicular sides"])
W("M4 L3 PS 6", "claim_true", kind="solved",
  claim="a shape with at least one right angle has at least one pair of perpendicular sides", solution=[
    "a right angle is made by sides that are perpendicular",
    "so a shape with a right angle has perpendicular sides: true"])


def segs(**named_pts):
    """Segments read off a page image at 100 dpi, given as name=(x0, y0, x1, y1): the drawing and its endpoints."""
    out, points = [], {}
    for n, (x0, y0, x1, y1) in named_pts.items():
        a, b = pts([(x0, y0), (x1, y1)])
        out.append([a, b])
        points[n[0]], points[n[1]] = a, b
    return drawing(segments=out, points=points)


# ------------------------------------------------------------------ Lesson 4 (TE pp. 56-70)
W("M4 L4 CD P1 AB CD", "lines_relation", figure=segs(AB=(130, 239, 278, 240), CD=(128, 281, 278, 268)),
  lines=["AB", "CD"], solution=[
    "the segments do not meet as drawn",
    "made longer, they would run into each other off to the right",
    "not parallel"])
W("M4 L4 CD P2", "lines_relation", figure=segs(WX=(100, 188, 272, 188), YZ=(100, 260, 270, 260)),
  lines=["WX", "YZ"], solution=[
    "a straightedge placed perpendicular across both segments",
    "the right angle template slid along the straightedge: its edge lines up with each segment in turn",
    "parallel"])
W("M4 L4 CD P3", "parallel_pairs", figure=drawing(polygon=[(0, 6), (3, 7), (5, 1), (2, 0)], grid=1,
                                                   points={"A": (0, 6), "B": (3, 7), "C": (5, 1), "D": (2, 0)}),
  solution=[
    "rectangle ABCD on grid paper: AB and DC each go across 3 columns and up 1 row; AD and BC each go down 6 rows "
    "and across 2 columns",
    "AB and DC checked with the right angle template: parallel; AB ∥ DC",
    "AD ∥ BC",
    "the opposite sides of the rectangle are parallel"])
W("M4 L4 CD P3 draw", "draw_parallel", line=drawing(lines=[[(0, 0), (60, 0)]], points={"X": (0, 0), "Y": (60, 0)}),
  solution=[
    "the right angle template placed on line XY",
    "a straightedge aligned along the template's side that crosses XY",
    "the template slid down the straightedge",
    "a line drawn along the template's other straight side, parallel to XY, and labelled ST",
    "ST ∥ XY; arrowheads drawn on each line to show they are parallel"])
for k, fig, lines in (
        ("a", named({"A": (147, 261), "B": (274, 261), "D": (274, 336), "C": (147, 336)}),
         ["each pair of parallel sides marked with arrowheads", "AB ∥ CD; AC ∥ BD"]),
        ("b", named({"H": (537, 257), "I": (613, 257), "K": (634, 349), "J": (515, 349)}),
         ["the parallel sides marked with arrowheads", "HI ∥ JK"]),
        ("e", named({"A": (240, 572), "W": (292, 647), "F": (202, 712), "Z": (147, 636)}),
         ["each pair of parallel sides marked with arrowheads", "ZA ∥ FW; ZF ∥ AW"]),
        ("g", named({"T": (165, 803), "O": (236, 803), "P": (261, 858), "Q": (236, 913), "R": (165, 913),
                     "S": (140, 858)}),
         ["each pair of parallel sides marked with arrowheads", "TO ∥ RQ; ST ∥ QP; RS ∥ OP"]),
        ("h", named({"U": (567, 779), "V": (613, 873), "W": (613, 913), "X": (522, 913), "Y": (522, 873)}),
         ["the parallel sides marked with arrowheads", "YX ∥ VW"])):
    W(f"M4 L4 PS 4{k}", "parallel_pairs", kind="solved", figure=fig, solution=lines)
W("M4 L4 PS 5", "claim_true", kind="solved", claim="a triangle cannot have parallel sides", solution=[
    "a triangle has only 3 sides, so no side can avoid touching the others",
    "true"])
W("M4 L4 PS 6 AB CD", "lines_relation", kind="solved", figure=segs(AB=(110, 369, 295, 369), CD=(110, 409, 243, 409)),
  lines=["AB", "CD"], solution=["they will never intersect", "parallel"])
W("M4 L4 PS 6 EF GH", "lines_relation", kind="solved", figure=segs(EF=(452, 377, 597, 364), GH=(444, 409, 627, 409)),
  lines=["EF", "GH"], solution=["they will intersect", "not parallel"])

# ------------------------------------------------------------------ Lesson 5 (TE pp. 73-87)
W("M4 L5 AP", "angles_fill_turn", kind="solved", d=90, solution=[
    "right angle templates laid around the circle's center, without overlapping: the circle is cut into 4 equal parts "
    "by two perpendicular lines through the center",
    "4 right angles fit"])
W("M4 L5 CD P2 quarter turn", "turn_fraction_angle", f="1/4", solution=[
    "a quarter turn made, its angle matched to the right angle template",
    "the protractor's zero line on the angle's first segment, its center point on the vertex",
    "the quarter turn matches the protractor's bold lines: 90°"])
W("M4 L5 CD P2 right angles in a turn", "angles_fill_turn", d=90, solution=[
    "a full turn was made of four quarter turns",
    "each quarter turn is 90°",
    "4 right angles in a full turn"])

# ------------------------------------------------------------------ Lesson 6 (TE pp. 88-103)
W("M4 L6 AP", "angles_fill_turn", kind="solved", d=90, solution=[
    "each circle folded twice: the folds are two perpendicular lines through its center",
    "4 right angles at the center of each circle, the large one and the small one"])
W("M4 L6 CD P2 C", "angle_measure_drawn", d=60, solution=[
    "the protractor's middle notch on the vertex, the zero line along one side",
    "the other side crosses the scales at 60 and 120",
    "the side on the zero line is counted up from 0 on the outside scale; the angle is acute, so not 120°",
    "60°"])

# ------------------------------------------------------------------ Lesson 7 (TE pp. 104-117)
QRS_TAPE = "∠QRS is marked by an arc on the far side of R from S: it is more than a straight angle"
W("M4 L7 CD P2", "angle_measure_drawn", d=230, solution=[
    QRS_TAPE,
    "the arc extended around R: the two angles at R together make a full turn",
    "the smaller angle measured with the 180° protractor: 130°",
    "the whole turn around R is 360°; whole − part = other part: 360° − 130° = 230°"])
W("M4 L7 CD P2 counting up", "angle_measure_drawn", d=230, solution=[
    QRS_TAPE,
    "the arc extended around R: the two angles at R together make a full turn",
    "the smaller angle measured with the 180° protractor: 130°",
    "counting up from 130 to 360: 2 hundreds to 330, then 30 more: 230°"])
W("M4 L7 CD P3", "angle_measure_drawn", d=230, solution=[
    QRS_TAPE,
    "ray RQ extended past R with a straightedge: the angle is cut into two smaller angles",
    "the straight line makes 180°",
    "the new acute angle measured: 50°",
    "180° + 50° = 230°"])
W("M4 L7 CD P4 80", "draw_angle", d=80, solution=[
    "a ray drawn, its endpoint labelled A",
    "the protractor's center over A, the ray along the 0° line",
    "a small point marked directly above 80° on the protractor",
    "a ray drawn from A along the protractor's straightedge toward the mark",
    "the angle verified with the protractor, the ray extended to reach the scale"])
W("M4 L7 CD P4 133", "draw_angle", d=133, solution=[
    "a ray drawn, its endpoint labelled B",
    "the protractor's notch on B, the ray along the 0° line",
    "133 is between 130 and 140: counting the tick marks up from 130, 131, 132, 133",
    "a small mark made directly above the 133° tick mark",
    "a straightedge through B and the mark; a ray drawn from B past the mark",
    "the angle verified with the protractor"])

# ------------------------------------------------------------------ Lesson 8 (TE pp. 118-130)
W("M4 L8 CD P1 12 to 3", "hour_turn", start="12:00", end="3:00", solution=[
    "the clock face folded in half twice: the folds cut it into fourths",
    "the hour hand moves from the 12 to the 3: one fourth of the way around",
    "90°"])
W("M4 L8 CD P1 full", "hour_turn", start="12:00", end="12:00 (next)", solution=[
    "from the 12 around to the 12 is four quarter turns: 12 to 3, 3 to 6, 6 to 9, 9 to 12",
    "90° + 90° + 90° + 90° = 360°; 4 × 90 = 4 × 9 tens = 36 tens = 360"])
W("M4 L8 CD P1 12 to 6", "hour_turn", start="12:00", end="6:00", solution=[
    "the 12 to the 6 is halfway around the clock",
    "90 + 90 = 180: 180°"])
W("M4 L8 CD P1 12 to 9", "hour_turn", start="12:00", end="9:00", solution=[
    "the 12 to the 9 is three quarter turns",
    "90 + 90 + 90 = 270: 270°"])
W("M4 L8 CD P2 half", "turn_fraction_angle", f="1/2", solution=[
    "a full turn is 360°",
    "180° is half of 360°; 90° + 90° = 180°"])


def ray_angle(d, r=100):
    """An angle of d degrees drawn as two rays from one point, the first along the x-axis."""
    import math
    return drawing(rays=[[(0, 0), (r, 0)], [(0, 0), (round(r * math.cos(math.radians(d)), 1),
                                                    round(r * math.sin(math.radians(d)), 1))]])


# ------------------------------------------------------------------ Mid-Module Assessment (TE pp. 131-144)
for k, d, lines in (("a", 30, ["measured with a protractor: 30°", "30° is less than a right angle", "acute"]),
                    ("b", 147, ["measured with a protractor: 147°",
                                "147° is greater than a right angle and less than 180°", "obtuse"]),
                    ("c", 90, ["measured with a protractor: exactly 90°", "right"])):
    W(f"M4 MMA 2{k}", "angle_classify_drawn", kind="solved", angle=ray_angle(d), solution=lines)
W("M4 MMA 3", "parallel_from_construction", kind="solved",
  lines=["KL", "PQ through A on KL, perpendicular to KL", "ST through B on PQ, perpendicular to PQ"], solution=[
    "drawn: line KL; line PQ perpendicular to KL through A; line ST perpendicular to PQ through B; right angles "
    "marked at A and B",
    "ST and KL are both perpendicular to PQ, so ST ∥ KL"])

# ------------------------------------------------------------------ Lesson 9 (TE pp. 147-158)
SQUARE = drawing(polygon=[(0, 0), (1, 0), (1, 1), (0, 1)])
TRIANGLE = drawing(polygon=[(0, 0), (1, 0), (0.5, 0.866)])
HEXAGON = drawing(polygon=[(0.5, 0), (1.5, 0), (2, 0.866), (1.5, 1.732), (0.5, 1.732), (0, 0.866)])
BLUE_RHOMBUS = drawing(polygon=[(0, 0), (1, 0), (1.5, 0.866), (0.5, 0.866)])
TAN_RHOMBUS = drawing(polygon=[(0, 0), (1, 0), (1.866, 0.5), (0.866, 0.5)])
W("M4 L9 AP 3:30", "clock_angle_is", kind="solved", t="3:30", d=90, solution=[
    "at 3:30 the hour hand is not directly on the 3: it is halfway between the 3 and the 4",
    "so the hands do not make a 90° angle"])
W("M4 L9 CD P1 square", "corner_by_fitting", shape=SQUARE, corner=0, solution=[
    "squares placed around a point, corners fitting together: 4 meet at the point, 4 quarter turns",
    "a full turn is 360°, so 360 ÷ 4 = 90: 90°",
    "90° + 90° + 90° + 90° = 360°"])
W("M4 L9 CD P1 triangle", "corner_by_fitting", shape=TRIANGLE, corner=0, solution=[
    "triangles placed around a point: 6 fit; stacked, their corners all match, so the 6 angles are equal",
    "the 6 angles make a full turn, 360°, as the 4 squares did",
    "60° + 60° + 60° + 60° + 60° + 60° = 360°; 360° ÷ 6 = 60°; 6 × 60° = 360°",
    "checked by counting by sixties: 60°, 120°, 180°, 240°, 300°, 360°"])
W("M4 L9 CD P2", "corner_by_fitting", shape=TRIANGLE, corner=0, solution=[
    "a 60° angle drawn with a straightedge and protractor, and checked with the protractor: 60°",
    "each corner of the triangle laid on the drawn 60° angle: they match",
    "each angle of the triangle measures 60°"])
W("M4 L9 CD P3 ABC", "angle_from_corners", corners=["square", "equilateral triangle"], solution=[
    "the angle is a square's corner and a triangle's corner together: 90° and 60°",
    "90 + 60 = 150: 150°"])
W("M4 L9 CD P3 hexagon", "corner_by_fitting", shape=HEXAGON, corner=0, solution=[
    "six triangles placed on the hexagon: two 60° corners fit in one corner of the hexagon",
    "60° + 60° = 120°; 2 × 60 = 120",
    "one corner of the hexagon measures 120°"])
W("M4 L9 CD P3 DEF", "angle_from_corners", corners=["equilateral triangle", "regular hexagon"], solution=[
    "the triangle and the hexagon side by side at E make a straight angle",
    "60° + 120° = 180°"])
W("M4 L9 CD P3 rhombus acute", "corner_by_fitting", shape=BLUE_RHOMBUS, corner=0, solution=[
    "two triangles fit onto the rhombus: its acute corner is the same as a triangle's corner",
    "60°"])
W("M4 L9 CD P3 rhombus obtuse", "corner_by_fitting", shape=BLUE_RHOMBUS, corner=1, solution=[
    "three of the rhombus's obtuse corners fit around a point: their sum is 360°",
    "360 ÷ 3 = 120: 120°",
    "120° + 120° + 120° = 360°"])
W("M4 L9 CD P3 rhombus obtuse by triangles", "corner_by_fitting", shape=BLUE_RHOMBUS, corner=1, solution=[
    "two triangles laid on the rhombus: two 60° corners make its obtuse corner",
    "60° + 60° = 120°"])
for k, shape, corner, n, d in (("a", SQUARE, 0, 4, 90), ("b", TRIANGLE, 0, 6, 60), ("c", HEXAGON, 0, 3, 120),
                               ("d", BLUE_RHOMBUS, 0, 6, 60), ("e", BLUE_RHOMBUS, 1, 3, 120),
                               ("f", TAN_RHOMBUS, 0, 12, 30)):
    W(f"M4 L9 PS 1{k}", "corner_by_fitting", kind="solved", shape=shape, corner=corner, solution=[
        f"{n} fit around one point",
        f"360° ÷ {n} = {d}°",
        " + ".join([f"{d}°"] * n) + " = 360°"])
for k, corners, a, b in (("a", ["equilateral triangle", "square"], 60, 90),
                         ("b", ["equilateral triangle", "regular hexagon"], 60, 120),
                         ("c", ["regular hexagon", "square"], 120, 90)):
    W(f"M4 L9 PS 2{k}", "angle_from_corners", kind="solved", corners=corners, solution=[
        f"{a}° + {b}° = {a + b}°"])
for k, d, a, b in (("a", 60, 30, 30), ("b", 210, 120, 90), ("c", 120, 90, 30)):
    W(f"M4 L9 PS 3{k}", "angle_measure_drawn", kind="solved", d=d, solution=[
        f"pattern block corners fill the angle: {a}° and {b}°",
        f"{a}° + {b}° = {d}°"])

# ------------------------------------------------------------------ Lesson 10 (TE pp. 159-171)
W("M4 L10 CD P1 half of right", "angle_missing_part", whole=90, known=[], n=2, solution=[
    "a right angle folded so one side lies on the other: two angles, one fitting exactly on the other, so equal",
    "90° ÷ 2 = 45°",
    "45° + 45° = 90°"])
W("M4 L10 CD P1 half of right sum", "angle_missing_part", whole=90, known=[], n=2, solution=[
    "a right angle folded so one side lies on the other: two angles, one fitting exactly on the other, so equal",
    "the number that added to itself makes 90 is 45: 45°"])
W("M4 L10 CD P1 three", "angle_whole_from_parts", parts=[45, 45, 45], solution=[
    "45° + 45° + 45° = 135°"])
W("M4 L10 CD P1 three from straight", "angle_whole_from_parts", parts=[45, 45, 45], solution=[
    "the four 45° angles make the straight angle, 180°: 45° + 45° + 45° + 45° = 180°",
    "three of them: 180° − 45° = 135°"])
W("M4 L10 CD P2", "angle_whole_from_parts", parts=[63, 27], solution=[
    "the two angles measured with a protractor: 63° and 27°",
    "63° + 27° = 90°, the right angle they were cut from"])
W("M4 L10 CD P3 90 60", "angle_missing_part", whole=90, known=[60], n=1, solution=[
    "the whole angle is 90° and one part is 60°: subtract to find the other part",
    "90 − 60 = 30: 30°"])
W("M4 L10 CD P3 90 60 adding", "angle_missing_part", whole=90, known=[60], n=1, solution=[
    "60 + 30 = 90, so the other part is 30°"])
W("M4 L10 CD P3 180 132", "angle_missing_part", whole=180, known=[132], n=1, solution=[
    "the straight angle is 180° and one part is 132°",
    "132 + x = 180; 180 − 132 = x",
    "180 − 132 = 48: x = 48°"])
W("M4 L10 CD P3 180 132 counting on", "angle_missing_part", whole=180, known=[132], n=1, solution=[
    "counting on: 132 + 48 = 180, so x = 48°"])
W("M4 L10 CD P3 180 132 nearby", "angle_missing_part", whole=180, known=[132], n=1, solution=[
    "130 + 50 = 180, and 50 − 2 = 48: x = 48°"])
W("M4 L10 CD P3 180 45 30", "angle_missing_part", whole=180, known=[45, 30], n=1, solution=[
    "45 + 30 + x = 180",
    "the known angles together: 45 + 30 = 75",
    "180 − 75 = 105: x = 105°"])
for k, whole, known, x in (("1", 90, 45, 45), ("2", 90, 20, 70), ("3", 180, 70, 110), ("4", 180, 83, 97)):
    first, second = (known, x) if k in ("1", "2", "4") else (x, known)
    W(f"M4 L10 PS {k}", "angle_missing_part", kind="solved", whole=whole, known=[known], n=1, solution=[
        f"{first}° + {second}° = {whole}°",
        f"x = {x}°"])

# ------------------------------------------------------------------ Lesson 11 (TE pp. 172-183)
W("M4 L11 AP", "make_with_units", kind="solved", x=360, units=[30, 60, 90, 120, 150], solution=[
    "pattern blocks placed around a central point: a hexagon, two triangles, a square and a tan rhombus's narrow corner",
    "120° + 60° + 90° + 30° + 60° = 360°"])
W("M4 L11 CD P1", "angle_missing_part", whole=360, known=[90, 120], n=1, solution=[
    "the angles around the point add to 360°",
    "90 + 120 = 210",
    "360 − 210 = 150: 150°"])
W("M4 L11 CD P2 20", "crossing_lines_angles", d=20, solution=[
    "x and the 20° angle make the red line's straight angle: 180° − 20° = x; x = 160°",
    "y and x make the blue line's straight angle: 180° − 160° = y, or 160° + y = 180°; y = 20°",
    "z and the 20° angle make the red line's straight angle: 180° − 20° = z; z + 20° = 180°; z = 160°",
    "the angles across from each other are equal"])
W("M4 L11 CD P3", "angle_missing_part", whole=360, known=[100, 80], n=1, solution=[
    "sketch: three pieces meeting at a point, angles about 100° (a little more than a right angle), 80° (a little "
    "less) and x",
    "100° + 80° + x° = 360°",
    "100° + 80° = 180°; 360° − 180° = 180°; x° = 180°"])
P4FIG = {"lines": ["AB", "CE"], "rays": ["DF"], "meet": "D"}
W("M4 L11 CD P4 q", "figure_angle", figure=P4FIG, known={"∠ADC": 58, "∠FDE": 75}, find="∠ADF", solution=[
    "∠ADC, ∠ADF and ∠FDE together make the straight angle on CE",
    "58° + 75° = 133°; 180 − 133 = 47",
    "∠ADF = 47°"])
for tag, lines in (("", ["∠ADF, ∠FDE and ∠EDB together make the straight angle on AB",
                         "75 + 47 = 122; 180 − 122 = 58", "∠EDB = 58°"]),
                   (" counting on", ["∠ADF, ∠FDE and ∠EDB together make the straight angle on AB; 75 + 47 = 122",
                                     "122 + 8 = 130; 130 + 50 = 180, so ∠EDB = 58°"]),
                   (" across", ["∠EDB is across from ∠ADC, which is 58°", "∠EDB = 58°"])):
    W(f"M4 L11 CD P4 r{tag}", "figure_angle", figure=P4FIG, known={"∠ADC": 58, "∠FDE": 75, "∠ADF": 47},
      find="∠EDB", note="∠ADF found in the problem before", solution=lines)
W("M4 L11 CD P4 n", "figure_angle", figure=P4FIG, known={"∠ADC": 58, "∠FDE": 75}, find="∠BDC", solution=[
    "∠ADC and ∠BDC make the straight angle on AB",
    "58° + n° = 180°; n° = 122°",
    "check: 58° + 47° + 75° + 58° + 122° = 360°"])
for k, known, x in (("1", [20], 340), ("2", [90], 270), ("3", [74, 90], 196)):
    terms = " + ".join(f"{a}°" for a in (([x] + known) if k in ("1", "2") else (known[:1] + known[1:] + [x])))
    W(f"M4 L11 PS {k}", "angle_missing_part", kind="solved", whole=360, known=known, n=1, solution=[
        f"{terms} = 360°",
        f"{'dce'[int(k) - 1]}° = {x}°"])
P5FIG = {"lines": ["AB", "CD"], "meet": "O"}
W("M4 L11 PS 5 y", "figure_angle", kind="solved", figure=P5FIG, known={"∠DOA": 160, "∠AOC": 20}, find="∠DOB",
  solution=["180° − 160° = y°", "y° = 20°"])
W("M4 L11 PS 5 x", "figure_angle", kind="solved", figure=P5FIG, known={"∠DOA": 160, "∠AOC": 20}, find="∠COB",
  solution=["20° + x° = 180°", "x° = 160°"])
W("M4 L11 PS 6", "crossing_lines_angles", kind="solved", d=125, solution=[
    "180° − 125° = i°; i° = 55°",
    "55° + h° = 180°; h° = 125°",
    "125° + g° = 180°; g° = 55°"])
P7FIG = {"lines": ["WX", "YZ"], "rays": ["OU"], "meet": "O", "right": "∠UOW"}
W("M4 L11 PS 7 m", "figure_angle", kind="solved", figure=P7FIG, known={"∠XOZ": 36}, find="∠UOZ",
  solution=["90° + m° + 36° = 180°", "m° = 54°"])
W("M4 L11 PS 7 k", "figure_angle", kind="solved", figure=P7FIG, known={"∠XOZ": 36, "∠UOZ": 54}, find="∠WOY",
  note="∠UOZ found in the part before", solution=["54° + 90° + k° = 180°", "k° = 36°"])
W("M4 L11 PS 7 n", "figure_angle", kind="solved", figure=P7FIG, known={"∠XOZ": 36}, find="∠YOX",
  solution=["36° + n° = 180°", "n° = 144°"])

# ------------------------------------------------------------------ Lesson 12 (TE pp. 186-200)
W("M4 L12 CD P1 rectangle", "symmetry_lines_of_kind", shape="rectangle", solution=[
    "folded top to bottom, the halves match: two smaller rectangles",
    "folded left to right, the halves match: two smaller rectangles",
    "folded corner to corner, the halves don't match, because two sides are longer than the other two",
    "2 lines of symmetry"])
W("M4 L12 CD P1 square", "symmetry_lines_of_kind", shape="square", solution=[
    "folded top to bottom or left to right, the halves match: two smaller rectangles",
    "all four sides are equal, so folded along either diagonal the halves match too: two triangles",
    "4 lines of symmetry"])
W("M4 L12 CD P1 circle", "symmetry_lines_of_kind", shape="circle", solution=[
    "every point of a circle is the same distance from its center",
    "so any fold through the center makes the halves match",
    "there is no limit to the lines of symmetry: every line through the center is one"])
W("M4 L12 CD P3 figure 1", "complete_symmetric",
  half=drawing(path=[(0, 0), (0, 4), (6, 4), (6, 0)], line=[(-1, 0), (7, 0)]), solution=[
    "the drawn part reaches 4 units from the line, so the whole figure reaches 4 units on the other side: 8 units across",
    "draw each side's mirror image 4 units below the line and join the ends",
    "the whole figure is a rectangle 6 units by 8 units"])
W("M4 L12 CD P3 figure 2", "complete_symmetric",
  half=drawing(path=[(4, 0), (0, 0), (2, 6), (4, 6)], line=[(4, -1), (4, 7)]), solution=[
    "the top side runs 2 units from the line, so its mirror image runs 2 units on the other side",
    "the bottom side runs 4 units from the line, so its mirror image runs 4 units on the other side",
    "the slanted side goes up 6 and over 2; join the new ends with a side that goes up 6 and over 2 the other way",
    "the whole figure has a top of 4 units and a bottom of 8 units"])

# ------------------------------------------------------------------ Lesson 13 (TE pp. 201-216)
W("M4 L13 PS 2", "symmetry_tells", kind="solved",
  figure=drawing(polygon=pts([(118, 155), (220, 82), (322, 155)]), lines=[pts([(220, 82), (220, 155)])],
                 points=dict(zip("ABC", pts([(118, 155), (220, 82), (322, 155)])))),
  about=["∠A", "∠C"], solution=[
    "folded on the line of symmetry, the two halves match: side BA lies on side BC",
    "so ∠A lies exactly on ∠C",
    "∠A and ∠C have the same measure"])
DEF = pts([(522, 352), (620, 188), (718, 352)])
DEF_FIG = drawing(polygon=DEF, points=dict(zip("DEF", DEF)),
                  lines=[pts([(620, 188), (620, 352)]), pts([(522, 352), (669, 270)]), pts([(718, 352), (571, 270)])])
W("M4 L13 PS 3a", "symmetry_tells", kind="solved", figure=DEF_FIG, about=["∠D", "∠E", "∠F"], solution=[
    "folded on a line of symmetry, the two angles on either side of it lie on each other: they are equal",
    "each line matches a different pair: ∠D with ∠F, ∠E with ∠F, ∠D with ∠E",
    "all three angles of △DEF are equal"])
W("M4 L13 PS 3b", "side_from_perimeter_attributes", kind="solved", P=30,
  shape=dict(DEF_FIG, labels={0: "?", 1: "?", 2: "?"}, unit="cm", symmetry_lines=3), solution=[
    "the three lines of symmetry match each side with the others, so all three sides are equal",
    "30 cm ÷ 3 = 10 cm",
    "each side is 10 cm"])
W("M4 L13 PS 5", "non_triangle_points", kind="solved",
  points={"A": [1, 10], "B": [1, 4], "C": [4, 2], "D": [8, 4], "E": [10, 10], "F": [18, 8], "G": [13, 8],
          "H": [13, 2], "I": [13, 5], "J": [17, 3], "K": [20, 8]}, solution=[
    "G, I and H lie on one grid line",
    "joined by segments they make a single segment, not three sides and three angles",
    "G, I and H don't make a triangle"])
W("M4 L13 PS 6", "shape_possible", kind="solved", shape="triangle", condition={"right_angles": 2}, solution=[
    "sketched: two right angles at the two ends of one side",
    "the other two sides both go straight out from that side, side by side, and never meet",
    "no: a triangle can't have two right angles"])

# ------------------------------------------------------------------ Lesson 14 (TE pp. 217-227)
W("M4 L14 CD P1", "construct_with_attributes", paper="plain",
  shape={"sides": 3, "obtuse_angles": 1, "equal_sides": [">=", 2]},
  solution=[
    "an obtuse triangle needs an angle greater than 90°: draw a 100° angle with the protractor",
    "an isosceles triangle needs two sides of the same length: make both sides of the angle 2 inches with the "
    "ruler",
    "join the two free ends to make the third side",
    "check: one angle is 100°, more than 90°, so obtuse; two sides are 2 inches, so isosceles",
    "mark the two equal sides with tick marks: an obtuse isosceles triangle"])
W("M4 L14 CD P2", "construct_with_attributes", paper="plain", shape={"sides": 3, "right_angles": 1, "equal_sides": 0},
  solution=[
    "the right angle has to be drawn first, or the triangle may not have one: draw a 90° angle",
    "a scalene triangle needs three different side lengths: make the two sides of the angle different lengths, "
    "measuring to be sure",
    "join the two free ends to make the third side",
    "check: the protractor shows 90°, so right; the ruler shows three different lengths, so scalene",
    "mark the right angle with a small square; no tick marks, since no sides are equal: a right scalene triangle"])
for k, claim, lines in (
        ("scalene equilateral", "a triangle can be both scalene and equilateral", [
            "an equilateral triangle has all three sides the same length",
            "a scalene triangle has all three sides different lengths",
            "the sides can't be the same and different at once: false"]),
        ("isosceles equilateral", "a triangle can be both isosceles and equilateral", [
            "an isosceles triangle has at least two sides of the same length",
            "an equilateral triangle has three sides of the same length, so it has at least two",
            "true: every equilateral triangle is isosceles"])):
    W(f"M4 L14 CD P3 {k}", "claim_true", claim=claim, solution=lines)
for k, shape, cond, lines in (
        ("equilateral obtuse", "equilateral triangle", {"obtuse_angles": 1}, [
            "an equilateral triangle's three angles all measure the same, and they are acute",
            "opening one angle wider than 90° would make the side across from it longer than the others, so the "
            "sides would no longer be equal",
            "no"]),
        ("equilateral right", "equilateral triangle", {"right_angles": 1}, [
            "an equilateral triangle's three angles all measure the same, and they are acute",
            "so none of them is a right angle: no"]),
        ("scalene acute", "scalene triangle", {"acute_angles": 3}, [
            "a triangle drawn from three points can have three different side lengths and only acute angles",
            "yes: such a triangle is both scalene and acute"])):
    W(f"M4 L14 CD P3 {k}", "shape_possible", shape=shape, condition=cond, solution=lines)
ABC = pts([(576, 276), (645, 168), (714, 276)])
W("M4 L14 PS 3", "figure_claim_true", kind="solved",
  figure=drawing(polygon=ABC, points=dict(zip("ABC", ABC)), labels={0: 1, 2: 1}, unit="cm"),
  claim="if △ABC is equilateral, BC must be 2 cm", solution=[
    "an equilateral triangle has all three sides the same length",
    "AB and AC are both 1 cm, so BC is 1 cm too",
    "false"])
W("M4 L14 PS 4", "shape_possible", kind="solved", shape="triangle", condition={"obtuse_angles": 1, "right_angles": 1},
  solution=[
    "sketched: an obtuse angle and a right angle at the two ends of one side",
    "the other two sides lean away from each other and never meet, so the three segments can't be joined",
    "no: a triangle can't have both"])
EFG = pts([(574, 508), (728, 508), (646, 578)])
W("M4 L14 PS 5", "figure_claim_true", kind="solved",
  figure=drawing(polygon=EFG, points=dict(zip("EFG", EFG)), equal=[[1, 2]], right=[2]),
  claim="△EFG is both a right triangle and an isosceles triangle", solution=[
    "a right triangle has a right angle: ∠EGF is marked as a right angle",
    "an isosceles triangle has two sides of the same length: EG and FG are marked equal",
    "true"])
W("M4 L14 PS 6", "claim_true", kind="solved", claim="an equilateral triangle is isosceles", solution=[
    "an isosceles triangle has at least two sides of the same length",
    "an equilateral triangle has three sides of the same length",
    "so it fits the definition of isosceles: true"])
HIJ = pts([(119, 948), (190, 878), (262, 948)])
W("M4 L14 PS ext", "figure_claim_true", kind="solved",
  figure=drawing(polygon=HIJ, points=dict(zip("HIJ", HIJ)), equal=[[0, 1]]),
  claim="∠IHJ and ∠IJH, marked a° and b°, are equal: a = b", solution=[
    "HI and IJ are equal, so △HIJ has a line of symmetry from I down to HJ",
    "folded along that line, ∠IHJ lies exactly on ∠IJH",
    "so a = b: true"])

# ------------------------------------------------------------------ Lesson 15 (TE pp. 228-241)
SVU = [(0, 4), (0, 0), (4, 0)]
W("M4 L15 AP b", "complete_symmetric", kind="solved",
  half=drawing(polygon=SVU, points=dict(zip("SVU", SVU)), line=[(0, 4), (4, 0)]), solution=[
    "V's mirror image across SU is the point 4 units right of S and 4 units up from U; join it to S and to U",
    "each side is 4 units long and each corner is a right angle",
    "a square"])
STEPS12 = ["draw a straight horizontal segment",
           "with the right angle template and ruler, draw a second segment parallel to it"]
W("M4 L15 CD P1", "construct_with_attributes", paper="plain", shape={"sides": 4, "parallel_pairs": [">=", 1]},
  solution=STEPS12 + [
    "draw a third segment crossing both",
    "draw a fourth segment crossing both but not crossing the third",
    "the four sides have at least one pair of parallel sides: a trapezoid"])
W("M4 L15 CD P2", "construct_with_attributes", paper="plain", shape={"sides": 4, "parallel_pairs": 2},
  solution=STEPS12 + [
    "draw a third segment crossing both",
    "with the ruler and right angle template, draw a fourth segment crossing the first two and parallel to the third",
    "check that both pairs are parallel: two pairs of parallel sides make a parallelogram"])
W("M4 L15 CD P3", "construct_with_attributes", paper="plain",
  shape={"sides": 4, "parallel_pairs": 2, "right_angles": 4},
  solution=STEPS12 + [
    "draw a third segment perpendicular to the first, making a right angle",
    "draw a fourth segment also perpendicular to the first",
    "the third and fourth segments are parallel, so there are two pairs of parallel sides and four right angles: "
    "a rectangle"])
W("M4 L15 CD P4", "construct_with_attributes", paper="plain", shape={"sides": 4, "right_angles": 4, "equal_sides": 4},
  solution=STEPS12 + [
    "draw a third segment perpendicular to the first",
    "measure the third segment, and mark the same length along each of the first two, starting from the third",
    "through the marks, draw a fourth segment perpendicular to the first",
    "four right angles and four equal sides: a square"])
for k, kind, of, lines in (
        ("6", "square", "rectangle", ["a rectangle has 4 right angles, and its opposite sides are the same length",
                                      "a square has 4 right angles too, and all four of its sides are the same length",
                                      "four equal sides make a square a special rectangle"]),
        ("7", "rectangle", "parallelogram", ["a parallelogram has two pairs of parallel sides",
                                             "a rectangle has two pairs of parallel sides and also 4 right angles",
                                             "four right angles make a rectangle a special parallelogram"]),
        ("8", "parallelogram", "trapezoid", ["a trapezoid needs at least one pair of parallel sides",
                                             "a parallelogram has two pairs of parallel sides",
                                             "the second pair of parallel sides makes a parallelogram a special "
                                             "trapezoid"])):
    W(f"M4 L15 PS {k}", "special_case_attribute", kind="solved", shape=kind, of=of, solution=lines)

# ------------------------------------------------------------------ Lesson 16 (TE pp. 242-254)
W("M4 L16 CD P1 shaded", "name_drawn_shape",
  shape=drawing(polygons=[[(0, 0), (20, 0), (10, 17.3)], [(20, 0), (30, 17.3), (10, 17.3)]]),
  facts="two equilateral triangles of a triangular grid sharing a side", solution=[
    "each side of the shape is a side of an equilateral triangle, so all four sides are the same length",
    "the two acute angles are each an angle of an equilateral triangle, so they are the same size",
    "the two obtuse angles are each two of those angles together, so they are the same size",
    "four straight sides: a quadrilateral; two pairs of parallel sides: a parallelogram, and so a trapezoid",
    "equal sides like a square, but no right angles: a parallelogram with four equal sides, a rhombus"])
W("M4 L16 CD P1", "construct_with_attributes", paper="triangular grid",
  shape={"sides": 4, "equal_sides": 4, "parallel_pairs": 2}, solution=[
    "draw a pair of parallel segments of the same length along the grid",
    "draw two more segments, parallel to each other and of that same length, joining the ends of the first two",
    "four equal sides and two pairs of parallel sides: a rhombus"])
W("M4 L16 CD P2", "construct_with_attributes", paper="triangular grid", shape={"sides": 4, "right_angles": 4},
  solution=[
    "trace a pair of parallel grid lines to make two parallel segments",
    "join grid points to draw two segments perpendicular to them; these don't follow a grid line",
    "check the parallel and perpendicular sides with the ruler and right angle template, and mark the right "
    "angles",
    "four right angles: a rectangle"])
W("M4 L16 CD P3 parallelogram", "construct_with_attributes", paper="square grid",
  shape={"sides": 4, "parallel_pairs": 2, "right_angles": 0}, solution=[
    "trace a pair of parallel segments of the same length on grid lines",
    "join a pair of their ends with a third segment that crosses the grid at a slant",
    "join the other two ends with a fourth segment parallel to the third",
    "check with the ruler and right angle template that the third and fourth are parallel",
    "two pairs of parallel sides and no right angles: a parallelogram"])
W("M4 L16 CD P3 trapezoid", "construct_with_attributes", paper="square grid",
  shape={"sides": 4, "parallel_pairs": 1}, solution=[
    "trace a pair of parallel segments on grid lines",
    "join their ends with a third and a fourth segment that are not parallel to each other",
    "only one pair of parallel sides: a trapezoid"])
W("M4 L16 CD ext", "name_drawn_shape",
  shape=drawing(polygon=[(0, 0), (2, 5), (7, 7), (5, 2)]), facts="drawn on a square grid, in grid units", solution=[
    "measured with the ruler, all four sides are the same length",
    "checked with the right angle template and ruler, opposite sides are parallel: two pairs",
    "a rhombus"])
W("M4 L16 PS 3", "kinds_differ", kind="solved", shapes=["rhombus", "rectangle"], solution=[
    "all four sides of a rhombus are equal; a rectangle only needs its opposite sides equal",
    "a rectangle has four right angles; a rhombus doesn't need any"])
W("M4 L16 PS 4", "special_case_attribute", kind="solved", shape="square", of="rhombus", solution=[
    "a rhombus needs only four equal sides",
    "a square has four equal sides and must also have four right angles",
    "four right angles make a square a special rhombus"])

# ------------------------------------------------------------------ End-of-Module Assessment (TE pp. 255-268)
W("M4 EMA 2", "angle_missing_part", kind="solved", whole=90, known=[24], n=1,
  note="∠RQS and the 24° angle ∠TQS make the corner Q of rectangle QRST", solution=[
    "the corners of a rectangle are right angles, so ∠RQS and ∠TQS together make 90°",
    "24° + w° = 90°",
    "90 − 24 = 66",
    "∠RQS = 66°"])
W("M4 EMA 3a", "angle_missing_part", kind="solved", whole=360, known=[83], n=1, solution=[
    "the two angles at D together make a full turn, 360°",
    "83° + ∠D = 360°",
    "360 − 83 = 277",
    "∠D = 277°"])
W("M4 EMA 3b", "angle_missing_part", kind="solved", whole=180, known=[58], n=1, solution=[
    "Q, R and S lie on a line, so ∠QRT and ∠TRS together make 180°",
    "58° + ∠QRT = 180°",
    "180 − 58 = 122",
    "∠QRT = 122°"])
W("M4 EMA 3c", "figure_angle", kind="solved", figure={"lines": ["QS", "PT"], "rays": ["RV"], "meet": "R"},
  known={"∠QRV": 48, "∠VRT": 74}, find="∠PRS", solution=[
    "Q, R and S lie on a line: 48° + 74° + ∠TRS = 180°",
    "48 + 74 = 122; 180 − 122 = 58, so ∠TRS = 58°",
    "P, R and T lie on a line: ∠TRS + ∠PRS = 180°",
    "180 − 58 = 122, so ∠PRS = 122°"])
W("M4 EMA 4e", "angle_missing_part", kind="solved", whole=360, known=[90], n=1,
  note="the unknown part is ∠FJK, ∠KJH and ∠HJG together; the known part is the right angle ∠GJF", solution=[
    "the angles around J make a full turn, 360°, and ∠GJF is a right angle",
    "360° − 90° = 270°",
    "∠FJK + ∠KJH + ∠HJG = 270°"])
W("M4 EMA 4f", "angle_missing_part", kind="solved", whole=180, known=[45], n=1, solution=[
    "F, J and H lie on a line, so ∠FJK and ∠KJH together make 180°",
    "45° + ∠KJH = 180°",
    "180 − 45 = 135",
    "∠KJH = 135°"])
W("M4 EMA 4g", "protractor_claim", kind="solved",
  angle=angle((275, 352), (520, 352), (130, 178), k=0.72 * 100 / 110),
  placement="center on B; the protractor's bottom edge, not its 0° line, along BA", reading=130, solution=[
    "to measure an angle, the protractor's 0° line must lie along one ray",
    "here the bottom edge of the protractor lies along BA, so the 0° line doesn't",
    "the reading of 130° isn't the angle's measure: disagree"])
