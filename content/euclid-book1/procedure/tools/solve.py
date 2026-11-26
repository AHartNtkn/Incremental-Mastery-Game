"""Worked solutions for the bank (P step 2), written as a careful teacher writes
a rider's proof: every construction line drawn, every fact stated with the
rule that gives it.

    python3 content/euclid-book1/procedure/tools/solve.py   # writes procedure/bank/

One bank problem per sampled item part in the support of D (DOMAIN.md), on
a figure drawn from its family's declared parameters. Each admitted method
is its own trace (§7.16 rule 11).
"""
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from trace import P, Ref, Trace, pt  # noqa: E402

E, eq, gt, seg, ang, tri = P.E, P.eq, P.gt, P.seg, P.ang, P.tri


def rot(points, turn_deg, cx=0.5, cy=0.5):
    """Turn a figure about its centroid by turn_deg and centre it on the canvas."""
    t = math.radians(turn_deg)
    xs = [p[1][0] for p in points]
    ys = [p[1][1] for p in points]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    out = {}
    for name, (x, y) in points:
        x, y = x - mx, y - my
        out[name] = pt(name, cx + x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t))
    return out


SOLVERS = {}


def solver(fid):
    def d(f):
        SOLVERS[fid] = f
        return f
    return d


# ---------------------------------------------------------------- kite_right_angles

@solver("kite_right_angles")
def kite(params):
    ab, ac, turn = params["AB"], params["AC"], params["turn_deg"]
    bx = ab * ab / ac
    by = ab * math.sqrt(1 - (ab / ac) ** 2)
    g = rot([("A", (0, 0)), ("B", (bx, by)), ("C", (ac, 0)), ("D", (bx, -by))], turn)
    g.update(h1=eq([seg("A", "B")], [seg("A", "D")]),
             h2=eq([ang("A", "B", "C")], ["R"]),
             h3=eq([ang("A", "D", "C")], ["R"]),
             goal=eq([seg("C", "B")], [seg("C", "D")]))
    out = []

    # Method 1: join BD; the base angles of ABD are equal; take them from the right angles.
    t = Trace(g)
    A, B, C, D = (t.g(x) for x in "ABCD")
    t.step("g.join", [B, D], "join BD, so that ABD is a triangle with two equal sides")
    s2 = t.step("I.5", [t.g("h1")], "AB equals AD, so the angles at the base BD of the triangle ABD are equal")
    s3 = t.step("fig.ang_sum", [A, B, C, D], "BD lies inside the angle ABC, so that angle is made up of the angles ABD and DBC")
    s4 = t.step("fig.ang_sum", [A, D, C, B], "DB lies inside the angle ADC, so that angle is made up of the angles ADB and BDC")
    s5 = t.step("ax.trans", [t.g("h2"), t.g("h3")], "both are right angles, so the angles ABC and ADC are equal")
    s6 = t.step("ax.subst", [s5, s3], "write the angle ABC as its two parts")
    s7 = t.step("ax.subst", [s6, s4], "write the angle ADC as its two parts")
    s8 = t.step("ax.subtract", [s7, s2], "take the equal angles ABD and ADB from the equal wholes: the remainders DBC and BDC are equal")
    t.step("I.6", [s8], "the angles DBC and BDC of the triangle BCD are equal, so the sides opposite them, CD and CB, are equal")
    out.append(("isosceles", t))

    # Method 2: join AC; the squares on the sides (I.47) in both right-angled triangles.
    t = Trace(g)
    A, B, C, D = (t.g(x) for x in "ABCD")
    t.step("g.join", [A, C], "join AC, the side opposite both right angles")
    s2 = t.step("I.47", [t.g("h2")], "ABC is right-angled at B, so the square on AC equals the squares on AB and BC")
    s3 = t.step("I.47", [t.g("h3")], "ADC is right-angled at D, so the square on AC equals the squares on AD and DC")
    s4 = t.step("ax.trans", [s2, s3], "both equal the square on AC, so the squares on AB, BC together equal the squares on AD, DC")
    s5 = t.step("lem.sq_of_equal", [t.g("h1")], "AB equals AD, so the squares on them are equal")
    s6 = t.step("ax.subtract", [s4, s5], "take the equal squares on AB and AD away: the squares on BC and DC are equal")
    t.step("lem.equal_squares", [s6], "equal squares stand on equal straight lines, so CB equals CD")
    out.append(("squares", t))
    return g, out



def setup(g, *names_):
    t = Trace(g)
    return t, [t.g(x) for x in names_]


def triangle_pts(params):
    return [(k, (params[k + "x"], params[k + "y"])) for k in "ABC"]


# ---------------------------------------------------------------- midpoints_line_parallel

@solver("midpoints_line_parallel")
def midpoints(params):
    A, B, C = [(k, (params[k + "x"], params[k + "y"])) for k in "ABC"]
    ax, ay = A[1]; bx, by = B[1]; cx, cy = C[1]
    g = {k: pt(k, *xy) for k, xy in (A, B, C)}
    g["D"] = pt("D", (ax + bx) / 2, (ay + by) / 2)
    g["E"] = pt("E", (ax + cx) / 2, (ay + cy) / 2)
    g.update(h1=eq([seg("A", "D")], [seg("D", "B")]), h2=eq([seg("A", "E")], [seg("E", "C")]),
             goal=P.par("DE", "BC"))
    t, (A, B, C, D, Ee) = setup(g, "A", "B", "C", "D", "E")
    t.step("g.join", [B, Ee], "join BE: the triangles ADE and DBE now stand on the halves of AB")
    t.step("g.join", [C, D], "join CD: the triangles ADE and EDC now stand on the halves of AC")
    F = t.tool("c.I31", [Ee, A, B, B, C], "F", "through E draw a straight line parallel to AB, meeting BC at F, so that ADE and DBE lie between the same parallels")
    G = t.tool("c.I31", [D, A, C, B, C], "G", "through D draw a straight line parallel to AC, meeting BC at G, so that ADE and EDC lie between the same parallels")
    s5 = t.step("I.38", [t.g("h1"), F, A, D, D, B, Ee, Ee], "AD equals DB, on one straight line, and E is on the parallel to AB: the triangles ADE and DBE are equal")
    s6 = t.step("I.38", [t.g("h2"), G, A, Ee, Ee, C, D, D], "AE equals EC, on one straight line, and D is on the parallel to AC: the triangles ADE and EDC are equal")
    s7 = t.step("ax.trans", [s5, s6], "both equal the triangle ADE, so the triangles DBE and EDC are equal")
    t.step("I.39", [s7, s7, D, Ee, D, Ee, B, C], "the equal triangles DBE and DCE stand on the same base DE on the same side of it, so they are between the same parallels: DE is parallel to BC")
    return g, [("equal_triangles", t)]


# ---------------------------------------------------------------- parallel_bisects_other_side

def pick(ref, fact):
    """The conclusion `fact` among a step's several conclusions, read by its place."""
    fs = P.facts_of(ref.value)
    k = fs.index(fact)
    return Ref(f"{ref.ref}#{k}", fact)


@solver("parallel_bisects_other_side")
def parallel_bisects(params):
    (_, a), (_, b), (_, c) = triangle_pts(params)
    g = {k: pt(k, *xy) for k, xy in zip("ABC", (a, b, c))}
    g["D"] = pt("D", (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    g["E"] = pt("E", (a[0] + c[0]) / 2, (a[1] + c[1]) / 2)
    g.update(h1=eq([seg("A", "D")], [seg("D", "B")]), h2=P.par("DE", "BC"),
             goal=eq([seg("A", "E")], [seg("E", "C")]))
    t, (A, B, C, D, Ee) = setup(g, "A", "B", "C", "D", "E")
    F = t.tool("c.I31", [Ee, A, B, B, C], "F", "through E draw EF parallel to AB, meeting BC at F")
    s2 = t.step("def.parallelogram_from", [D, B, F, Ee, F, t.g("h2"), A, C], "DBFE has its opposite sides parallel, so it is a parallelogram")
    s3 = t.step("I.34", [s2], "the opposite sides of the parallelogram DBFE are equal")
    s4 = t.step("ax.trans", [t.g("h1"), pick(s3, eq([seg("B", "D")], [seg("E", "F")]))], "AD and EF both equal DB, so AD equals EF")
    s5 = t.step("I.29.ext", [F, Ee, F, A, B, Ee, A, C], "EF is parallel to AB and AC falls on them: the exterior angle CEF equals the interior opposite angle EAB")
    s6 = t.step("fig.same_angle", [B, A, Ee, D], "the angle BAE is the angle DAE, since D is on AB")
    s7 = t.step("ax.trans", [s5, s6], "so the angle CEF equals the angle DAE")
    s8 = t.step("I.29.ext", [t.g("h2"), D, Ee, B, C, D, B, A], "DE is parallel to BC and AB falls on them: the exterior angle ADE equals the interior opposite angle DBC")
    s9 = t.step("I.29.ext", [F, F, Ee, B, A, F, B, C], "EF is parallel to AB and BC falls on them: the exterior angle CFE equals the interior opposite angle FBA")
    s10 = t.step("fig.same_angle", [A, B, C, D], "the angle DBC is the angle ABC, since D is on BA")
    s11 = t.step("fig.same_angle", [C, B, A, F], "the angle FBA is the angle CBA, since F is on BC")
    s12 = t.step("ax.trans", [s8, s10], "so the angle ADE equals the angle ABC")
    s13 = t.step("ax.trans", [s12, s11], "and so the angle ADE equals the angle FBA")
    s14 = t.step("ax.trans", [s13, s9], "and so the angle ADE equals the angle CFE")
    t.step("I.26", [s7, s14, s4, A, D, Ee, Ee, F, C],
           "the triangles ADE and EFC have the angles at A and E equal, the angles at D and F equal, and AD equal to EF, the sides opposite equal angles: so AE equals EC")
    return g, [("parallelogram", t)]



def place(points, turn=0.0, scale=1.0, cx=0.5, cy=0.5):
    out = rot([(k, (x * scale, y * scale)) for k, (x, y) in points], turn, cx, cy)
    return out


def segs(*names_):
    return {"s" + n: {"seg": "".join(sorted(n))} for n in names_}


# ---------------------------------------------------------------- isosceles_least_perimeter

@solver("isosceles_least_perimeter")
def least_perimeter(params):
    L, h, off, turn = params["AC"], params["height"], params["D_offset"], params["turn_deg"]
    g = place([("A", (0, 0)), ("C", (L, 0)), ("B", (L / 2, h)), ("D", (L / 2 + off, h))], turn)
    g.update(segs("AC", "AB", "BC", "AD", "DC", "BD"))
    g.update(h1=eq([seg("A", "B")], [seg("B", "C")]), h2=P.par("AC", "BD"),
             goal=gt([seg("A", "D"), seg("D", "C")], [seg("A", "B"), seg("B", "C")]))
    t = Trace(g)
    # produce the side whose end is on the far side of BD from D
    X, Y = ("A", "C") if off > 0 else ("C", "A")
    Xr, Yr, B, D = t.g(X), t.g(Y), t.g("B"), t.g("D")
    t.step("g.produce", [Xr, B], f"produce {X}B beyond B")
    Ee = t.tool("c.I3", [Xr, B, Xr, B], "E", f"from {X}B produced cut off BE equal to {X}B")
    t.step("g.join", [D, Ee], "join DE")
    s4 = t.step("I.29.ext", [t.g("h2"), B, D, Xr, Yr, B, Xr, Ee],
                f"BD is parallel to {X}{Y} and {X}E falls on them: the exterior angle EBD equals the interior opposite angle B{X}{Y}")
    s5 = t.step("I.29.alt", [t.g("h2"), D, B, Yr, Xr, B, Yr],
                f"BD is parallel to {X}{Y} and B{Y} falls on them: the alternate angles DB{Y} and B{Y}{X} are equal")
    s6 = t.step("I.5", [t.g("h1")], "AB equals BC, so the angles at the base AC of the triangle ABC are equal")
    s7 = t.step("ax.trans", [s4, s6], f"so the angle EBD equals the angle B{Y}{X}")
    s8 = t.step("ax.trans", [s7, s5], f"and so the angle EBD equals the angle DB{Y}")
    s9 = t.step("ax.trans", [Ee, t.g("h1")], f"BE equals {X}B, which equals B{Y}: so BE equals B{Y}")
    s10 = t.step("ax.common", [B, D], f"BD is a side of both triangles EBD and {Y}BD")
    s11 = t.step("I.4", [s9, s10, s8], f"the triangles EBD and {Y}BD have two sides and the included angle equal, so DE equals D{Y}")
    s12 = t.step("I.20", [Xr, D, Ee], f"in the triangle {X}DE, {X}D and DE together are greater than {X}E")
    s13 = t.step("fig.seg_sum", [Xr, B, Ee], f"{X}E is made up of {X}B and BE")
    s14 = t.step("ax.subst", [s12, s13], f"so {X}D and DE together are greater than {X}B and BE")
    s15 = t.step("ax.subst", [s14, s9], f"put B{Y} for its equal BE")
    t.step("ax.subst", [s15, pick(s11, eq([seg("D", "E")], [seg("D", Y)]))], f"put D{Y} for its equal DE: AD and DC together are greater than AB and BC")
    return g, [("reflect", t)]


# ---------------------------------------------------------------- two_isosceles_same_base

@solver("two_isosceles_same_base")
def two_isosceles(params):
    L, hc, hd, turn = params["AB"], params["hC"], params["hD"], params["turn_deg"]
    g = place([("A", (0, 0)), ("B", (L, 0)), ("C", (L / 2, hc)), ("D", (L / 2, hd))], turn)
    g.update(segs("AB", "CA", "CB", "DA", "DB", "CD"))
    U, V = ("C", "D") if hc > hd else ("D", "C")
    g.update(h1=eq([seg("C", "A")], [seg("C", "B")]), h2=eq([seg("D", "A")], [seg("D", "B")]),
             goal=[eq([ang("A", "E", U)], ["R"]), eq([ang("B", "E", U)], ["R"])])
    t = Trace(g)
    A, B, Ur, Vr = t.g("A"), t.g("B"), t.g(U), t.g(V)
    hU, hV = (t.g("h1"), t.g("h2")) if U == "C" else (t.g("h2"), t.g("h1"))
    s1 = t.step("ax.common", [Ur, Vr], f"{U}{V} is a side of both triangles A{U}{V} and B{U}{V}")
    s2 = t.step("I.8", [hU, s1, hV], f"the triangles A{U}{V} and B{U}{V} have their three sides equal, so the angles A{U}{V} and B{U}{V} are equal")
    ray = t.step("g.produce", [Ur, Vr], f"produce {U}{V} beyond {V}")
    Ee = t.step("g.mark", [ray, t.g("sAB"), Ur, Vr, A, B], f"mark E where {U}{V} produced meets AB",
                result=pt("E", *_meet(t, U, V, "A", "B")))
    s5 = t.step("fig.same_angle", [Vr, Ur, A, Ee], f"E is on {U}{V} produced, so the angle A{U}E is the angle A{U}{V}")
    s6 = t.step("fig.same_angle", [Vr, Ur, B, Ee], f"and the angle B{U}E is the angle B{U}{V}")
    s7 = t.step("ax.trans", [s5, s2], f"so the angle A{U}E equals the angle B{U}{V}")
    s8 = t.step("ax.trans", [s7, s6], f"and so the angles A{U}E and B{U}E are equal")
    s9 = t.step("ax.common", [Ur, Ee], f"{U}E is a side of both triangles A{U}E and B{U}E")
    s10 = t.step("I.4", [hU, s9, s8], f"the triangles A{U}E and B{U}E have two sides and the included angle equal, so the angles A E{U} and B E{U} are equal".replace("A E", "AE").replace("B E", "BE"))
    t.step("def.right", [pick(s10, eq([ang("A", "E", U)], [ang("B", "E", U)])), A, Ee, B, Ur],
           f"{U}E stands on AB making the adjacent angles equal, so each is a right angle")
    return g, [("equal_angles", t)]


def _meet(t, p, q, r, s):
    m = t.coords
    a, b, c, d = m[p], m[q], m[r], m[s]
    u, w = P.sub(b, a), P.sub(d, c)
    k = P.cross(P.sub(c, a), w) / P.cross(u, w)
    return a[0] + k * u[0], a[1] + k * u[1]


# ---------------------------------------------------------------- right_triangle_cut_off

@solver("right_triangle_cut_off")
def right_cut_off(params):
    ab, bc, turn = params["AB"], params["BC"], params["turn_deg"]
    ac = math.hypot(ab, bc)
    d = (bc * ab / ac, ab - ab * ab / ac)
    g = place([("B", (0, 0)), ("A", (0, ab)), ("C", (bc, 0)), ("D", d)], turn)
    g.update(segs("AB", "BC", "AC", "BD"))
    g.update(h1=eq([ang("A", "B", "C")], ["R"]), h2=eq([seg("A", "D")], [seg("A", "B")]),
             goal=eq([ang("B", "A", "C")], [ang("C", "B", "D"), ang("C", "B", "D")]))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    s1 = t.step("I.5", [t.g("h2")], "AD equals AB, so the angles ADB and ABD at the base BD are equal")
    s2 = t.step("I.32.sum", [A, B, D], "the three angles of the triangle ABD together equal two right angles")
    s3 = t.step("ax.subst", [s2, s1], "put the angle ABD for its equal ADB",
                result=eq(["R", "R"], [ang("A", "B", "D"), ang("A", "B", "D"), ang("B", "A", "D")]))
    s4 = t.step("fig.ang_sum", [A, B, C, D], "BD lies inside the angle ABC, so that angle is made up of ABD and DBC")
    s5 = t.step("ax.subst", [t.g("h1"), s4], "the angle ABC is right, so ABD and DBC together make one right angle")
    s6 = t.step("ax.doubles", [s5], "doubling: twice ABD and twice DBC together make two right angles")
    s7 = t.step("ax.trans", [s3, s6], "both equal two right angles")
    s8 = t.step("ax.cancel", [s7], "take twice the angle ABD from both: the angle BAD is twice the angle DBC")
    s9 = t.step("fig.same_angle", [D, A, B, C], "D is on AC, so the angle BAD is the angle BAC")
    t.step("ax.subst", [s8, s9], "so the angle BAC is twice the angle CBD")
    return g, [("angle_sum", t)]


# ---------------------------------------------------------------- sss_equal_in_every_respect

@solver("sss_equal_in_every_respect")
def sss_every_respect(params):
    ab, ac, a_deg = params["AB"], params["AC"], params["angle_A_deg"]
    t1, t2, mirror = params["turn1_deg"], params["turn2_deg"], params["mirror"]
    th = math.radians(a_deg)
    tri1 = [("A", (0, 0)), ("B", (ab, 0)), ("C", (ac * math.cos(th), ac * math.sin(th)))]
    sgn = -1 if mirror else 1
    tri2 = [("D", (0, 0)), ("E", (ab, 0)), ("F", (ac * math.cos(th), sgn * ac * math.sin(th)))]
    g = rot(tri1, t1, 0.28, 0.5)
    g.update(rot(tri2, t2, 0.72, 0.5))
    g.update(segs("AB", "BC", "CA", "DE", "EF", "FD"))
    g.update(h1=eq([seg("A", "B")], [seg("D", "E")]), h2=eq([seg("A", "C")], [seg("D", "F")]),
             h3=eq([seg("B", "C")], [seg("E", "F")]),
             goal=[eq([ang("A", "B", "C")], [ang("D", "E", "F")]), eq([ang("A", "C", "B")], [ang("D", "F", "E")]),
                   eq([tri("A", "B", "C")], [tri("D", "E", "F")])])
    t = Trace(g)
    s1 = t.step("I.8", [t.g("h1"), t.g("h2"), t.g("h3")], "the three sides are equal each to each, so the angles BAC and EDF, contained by the equal sides, are equal")
    t.step("I.4", [t.g("h1"), t.g("h2"), s1], "two sides and the included angle are now equal, so the remaining angles are equal each to each and the triangles are equal")
    return g, [("sss_then_sas", t)]


# ---------------------------------------------------------------- perpendicular_shortest

@solver("perpendicular_shortest")
def perp_shortest(params):
    d, qr, turn = params["dist"], params["QR"], params["turn_deg"]
    g = place([("B", (-0.45, 0)), ("C", (0.45, 0)), ("Q", (0, 0)), ("R", (qr * 0.5, 0)), ("P", (0, d))], turn)
    g.update(segs("BC", "PQ", "PR"))
    g.update(h1=eq([ang("P", "Q", "R")], ["R"]), goal=gt([seg("P", "R")], [seg("P", "Q")]))
    t, (Pp, Q, Rr) = setup(g, "P", "Q", "R")
    s1 = t.step("I.17", [Pp, Q, Rr], "the angles PQR and PRQ of the triangle PQR are together less than two right angles")
    s2 = t.step("ax.subst", [s1, t.g("h1")], "the angle PQR is a right angle",
                result=gt(["R", "R"], ["R", ang("P", "R", "Q")]))
    s3 = t.step("ax.cancel", [s2], "take one right angle from both: the angle PRQ is less than a right angle")
    s4 = t.step("ax.subst", [s3, t.g("h1")], "so the angle PQR, a right angle, is greater than the angle PRQ")
    t.step("I.19", [s4], "the greater angle has the greater side opposite it: PR is greater than PQ")
    return g, [("angles", t)]


# ---------------------------------------------------------------- square_opposite_sides_parallel

def square_pts(sd, turn, names_="ABCD"):
    a, b, c, d = names_
    return place([(a, (0, 0)), (b, (sd, 0)), (c, (sd, sd)), (d, (0, sd))], turn)


@solver("square_opposite_sides_parallel")
def square_parallel(params):
    g = square_pts(params["side"], params["turn_deg"])
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=["sq", "ABCD"], goal=[P.par("AB", "DC"), P.par("AD", "BC")])
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    h = t.g("h1")
    s1 = t.step("def.square", [h], "a square has all its angles right angles: DAB is right", result=eq([ang("D", "A", "B")], ["R"]))
    s2 = t.step("def.square", [h], "ABC is right", result=eq([ang("A", "B", "C")], ["R"]))
    s3 = t.step("def.square", [h], "BCD is right", result=eq([ang("B", "C", "D")], ["R"]))
    s4 = t.step("ax.add", [s1, s2], "so the angles DAB and ABC together make two right angles")
    s5 = t.step("I.28.int", [s4, A, D, B, C, A, B], "AB falls on AD and BC making the interior angles on one side equal to two right angles, so AD is parallel to BC")
    s6 = t.step("ax.add", [s2, s3], "the angles ABC and BCD together make two right angles")
    s7 = t.step("I.28.int", [s6, B, A, C, D, B, C], "BC falls on BA and CD making the interior angles on one side equal to two right angles, so AB is parallel to DC")
    t.step("g.state", [s7, s5], "both pairs of opposite sides are parallel")
    return g, [("interior_angles", t)]


# ---------------------------------------------------------------- square_on_hypotenuse_angles

@solver("square_on_hypotenuse_angles")
def square_hyp(params):
    ab, ac, turn = params["AB"], params["AC"], params["turn_deg"]
    A, B, C = (0, 0), (ab, 0), (0, ac)
    u = (C[0] - B[0], C[1] - B[1])
    n = (u[1], -u[0])          # points away from A
    if n[0] * (A[0] - B[0]) + n[1] * (A[1] - B[1]) > 0:
        n = (-n[0], -n[1])
    D = (B[0] + n[0], B[1] + n[1])
    Ee = (C[0] + n[0], C[1] + n[1])
    g = place([("A", A), ("B", B), ("C", C), ("D", D), ("E", Ee)], turn, 0.6)
    g.update(segs("AB", "AC", "BC", "BD", "DE", "EC", "AD"))
    g.update(h1=eq([ang("B", "A", "C")], ["R"]), h2=["sq", P.fig_name("sq", "BDEC")],
             goal=eq([ang("B", "A", "D"), ang("B", "D", "A")], [ang("B", "C", "A")]))
    t, (Aa, Bb, Cc, Dd) = setup(g, "A", "B", "C", "D")
    s1 = t.step("I.32.sum", [Aa, Bb, Dd], "the three angles of the triangle ABD together equal two right angles")
    s2 = t.step("fig.ang_sum", [Aa, Bb, Dd, Cc], "BC lies inside the angle ABD, so that angle is made up of ABC and CBD")
    s3 = t.step("def.square", [t.g("h2")], "CBD is an angle of the square on BC, so it is a right angle", result=eq([ang("C", "B", "D")], ["R"]))
    s4 = t.step("ax.subst", [s2, s3], "so the angle ABD is the angle ABC and a right angle")
    s5 = t.step("ax.subst", [s1, s4], "put this for the angle ABD in the triangle ABD")
    s6 = t.step("I.32.sum", [Aa, Bb, Cc], "the three angles of the triangle ABC together equal two right angles")
    s7 = t.step("ax.subst", [s6, t.g("h1")], "the angle BAC is a right angle", out=ang("B", "A", "C"))
    s8 = t.step("ax.trans", [s5, s7], "both equal two right angles")
    t.step("ax.cancel", [s8], "take the angle ABC and a right angle from both: the angles BAD and BDA together equal the angle BCA")
    return g, [("angle_sums", t)]


# ---------------------------------------------------------------- rhombus_opposite_angles

@solver("rhombus_opposite_angles")
def rhombus(params):
    sd, a_deg, turn = params["side"], params["angle_A_deg"], params["turn_deg"]
    th = math.radians(a_deg)
    D = (sd * math.cos(th), sd * math.sin(th))
    g = place([("A", (0, 0)), ("B", (sd, 0)), ("C", (sd + D[0], D[1])), ("D", D)], turn)
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(h1=["rh", "ABCD"], goal=[eq([ang("D", "A", "B")], [ang("B", "C", "D")]), eq([ang("A", "B", "C")], [ang("C", "D", "A")])])
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    h = t.g("h1")
    t.step("g.join", [B, D], "join BD, making the triangles ABD and CBD")
    s2 = t.step("def.rhombus", [h], "a rhombus has all its sides equal: AB equals BC", result=eq([seg("A", "B")], [seg("B", "C")]))
    s3 = t.step("def.rhombus", [h], "AD equals DC", result=eq([seg("A", "D")], [seg("C", "D")]))
    s4 = t.step("ax.common", [B, D], "BD is a side of both triangles")
    s5 = t.step("I.8", [s2, s3, s4], "the triangles ABD and CBD have their three sides equal, so the angles BAD and BCD are equal")
    t.step("g.join", [A, C], "join AC, making the triangles BAC and DAC")
    s7 = t.step("def.rhombus", [h], "BA equals AD", result=eq([seg("A", "B")], [seg("A", "D")]))
    s8 = t.step("def.rhombus", [h], "BC equals CD", result=eq([seg("B", "C")], [seg("C", "D")]))
    s9 = t.step("ax.common", [A, C], "AC is a side of both triangles")
    s10 = t.step("I.8", [s7, s8, s9], "the triangles BAC and DAC have their three sides equal, so the angles ABC and ADC are equal")
    t.step("g.state", [s5, s10], "both pairs of opposite angles are equal")
    return g, [("diagonals", t)]


# ---------------------------------------------------------------- bisecting_diagonals_parallelogram

@solver("bisecting_diagonals_parallelogram")
def diag_bisect(params):
    a, b, th, turn = params["half_AC"], params["half_BD"], math.radians(params["angle_deg"]), params["turn_deg"]
    g = place([("O", (0, 0)), ("A", (-a, 0)), ("C", (a, 0)), ("B", (b * math.cos(th), b * math.sin(th))),
               ("D", (-b * math.cos(th), -b * math.sin(th)))], turn)
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD"))
    g.update(h1=eq([seg("A", "O")], [seg("O", "C")]), h2=eq([seg("B", "O")], [seg("O", "D")]), goal=["pg", "ABCD"])
    t, (A, B, C, D, O) = setup(g, "A", "B", "C", "D", "O")
    s1 = t.step("I.15", [A, C, B, D, O], "AC and BD cut at O, so the vertical angles AOB and COD are equal")
    s2 = t.step("I.4", [t.g("h1"), t.g("h2"), s1], "the triangles AOB and COD have two sides and the included angle equal, so the angles OAB and OCD are equal")
    s3 = t.step("fig.same_angle", [C, A, B, O], "O is on AC, so the angle OAB is the angle CAB")
    s4 = t.step("fig.same_angle", [A, C, D, O], "and the angle OCD is the angle ACD")
    s5 = t.step("ax.trans", [s3, pick(s2, eq([ang("O", "A", "B")], [ang("O", "C", "D")]))], "so the angle CAB equals the angle OCD")
    s6 = t.step("ax.trans", [s5, s4], "and so the alternate angles CAB and ACD are equal")
    s7 = t.step("I.27", [s6, B, A, C, D, A, C], "AC falls on AB and CD making the alternate angles equal, so AB is parallel to CD")
    s8 = t.step("I.15", [A, C, D, B, O], "the vertical angles AOD and COB are equal")
    s9 = t.step("I.4", [t.g("h1"), t.g("h2"), s8], "the triangles AOD and COB have two sides and the included angle equal, so the angles OAD and OCB are equal")
    s10 = t.step("fig.same_angle", [C, A, D, O], "the angle OAD is the angle CAD")
    s11 = t.step("fig.same_angle", [A, C, B, O], "the angle OCB is the angle ACB")
    s12 = t.step("ax.trans", [s10, pick(s9, eq([ang("O", "A", "D")], [ang("O", "C", "B")]))], "so the angle CAD equals the angle OCB")
    s13 = t.step("ax.trans", [s12, s11], "and so the alternate angles CAD and ACB are equal")
    s14 = t.step("I.27", [s13, D, A, C, B, A, C], "AC falls on AD and CB making the alternate angles equal, so AD is parallel to BC")
    t.step("def.parallelogram_from", [A, B, C, D, s7, s14], "both pairs of opposite sides are parallel, so ABCD is a parallelogram")
    return g, [("alternate_angles", t)]


# ---------------------------------------------------------------- quad_sides_exceed_diagonals

@solver("quad_sides_exceed_diagonals")
def quad_sides(params):
    g = {k: pt(k, params[k + "x"], params[k + "y"]) for k in "ABCD"}
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(goal=gt([seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A")], [seg("A", "C"), seg("B", "D")]))
    t, (A, B, C, D) = setup(g, "A", "B", "C", "D")
    t.step("g.join", [A, C], "join the diagonal AC")
    t.step("g.join", [B, D], "join the diagonal BD")
    s3 = t.step("I.20", [A, B, C], "in the triangle ABC, AB and BC together are greater than AC")
    s4 = t.step("I.20", [A, D, C], "in the triangle ADC, AD and DC together are greater than AC")
    s5 = t.step("I.20", [B, A, D], "in the triangle BAD, BA and AD together are greater than BD")
    s6 = t.step("I.20", [B, C, D], "in the triangle BCD, BC and CD together are greater than BD")
    s7 = t.step("ax.add_unequal", [s3, s4], "adding: the four sides are together greater than twice AC")
    s8 = t.step("ax.add_unequal", [s5, s6], "adding: the four sides are together greater than twice BD")
    s9 = t.step("ax.add_unequal", [s7, s8], "adding: twice the four sides are greater than twice AC and BD together")
    t.step("ax.halves", [s9], "halving: the four sides are together greater than the two diagonals")
    return g, [("triangles", t)]


# ---------------------------------------------------------------- square_secant_exceeds_diagonal

@solver("square_secant_exceeds_diagonal")
def square_secant(params):
    sd, turn, k = params["side"], params["turn_deg"], params["BE_over_side"]
    pts_ = [("A", (0, 0)), ("B", (sd, 0)), ("C", (sd, sd)), ("D", (0, sd)), ("E", (sd, k * sd)), ("F", (sd / k, sd))]
    g = place(pts_, turn, 0.75)
    g.update(segs("AB", "BC", "CD", "DA", "AF", "CF"))
    g.update(h1=["sq", "ABCD"], goal=gt([seg("A", "F")], [seg("A", "C")]))
    t, (A, B, C, D, Ee, F) = setup(g, "A", "B", "C", "D", "E", "F")
    t.step("g.join", [A, C], "join the diagonal AC")
    s2 = t.step("I.16", [A, D, C, F], "DC of the triangle ADC is produced to F, so the exterior angle ACF is greater than the interior opposite angle ADC")
    s3 = t.step("def.square", [t.g("h1")], "ADC is an angle of the square, a right angle", result=eq([ang("A", "D", "C")], ["R"]))
    s4 = t.step("ax.subst", [pick(s2, gt([ang("A", "C", "F")], [ang("A", "D", "C")])), s3], "so the angle ACF is greater than a right angle")
    s5 = t.step("I.17", [A, C, F], "the angles ACF and AFC of the triangle ACF are together less than two right angles")
    s6 = t.step("ax.common", [A, F, C], "the angle AFC")
    s7 = t.step("ax.add_unequal", [s4, s6], "add the angle AFC to both: ACF and AFC together are greater than a right angle and AFC")
    s8 = t.step("ax.trans_unequal", [s5, s7], "so two right angles are greater than a right angle and the angle AFC")
    s9 = t.step("ax.cancel", [s8], "take a right angle from both: the angle AFC is less than a right angle")
    s10 = t.step("ax.trans_unequal", [s4, s9], "so the angle ACF, greater than a right angle, is greater than the angle AFC")
    t.step("I.19", [s10], "the greater angle has the greater side opposite it: AF is greater than AC")
    return g, [("angles", t)]


# ---------------------------------------------------------------- quad_bisectors_angle

@solver("quad_bisectors_angle")
def quad_bisectors(params):
    m = {k: (params[k + "x"], params[k + "y"]) for k in "ABCD"}

    def unit(p, q):
        d = math.dist(p, q)
        return ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    ua = [x + y for x, y in zip(unit(m["A"], m["D"]), unit(m["A"], m["B"]))]
    ub = [x + y for x, y in zip(unit(m["B"], m["A"]), unit(m["B"], m["C"]))]
    den = P.cross(ua, ub)
    k = P.cross(P.sub(m["B"], m["A"]), ub) / den
    O = (m["A"][0] + k * ua[0], m["A"][1] + k * ua[1])
    g = {k_: pt(k_, *v) for k_, v in m.items()}
    g["O"] = pt("O", *O)
    g.update(segs("AB", "BC", "CD", "DA", "AO", "BO"))
    g.update(h1=eq([ang("D", "A", "O")], [ang("O", "A", "B")]), h2=eq([ang("A", "B", "O")], [ang("O", "B", "C")]),
             goal=eq([ang("A", "O", "B"), ang("A", "O", "B")], [ang("B", "C", "D"), ang("C", "D", "A")]))
    t, (A, B, C, D, O) = setup(g, "A", "B", "C", "D", "O")
    s1 = t.step("fig.ang_sum", [D, A, B, O], "AO lies inside the angle DAB, so that angle is made up of DAO and OAB")
    s2 = t.step("ax.common", [O, A, B], "the angle OAB")
    s3 = t.step("ax.add", [t.g("h1"), s2], "add the angle OAB to the equal angles DAO and OAB")
    s4 = t.step("ax.trans", [s1, s3], "so the angle DAB is twice the angle OAB")
    s5 = t.step("fig.ang_sum", [A, B, C, O], "BO lies inside the angle ABC, so that angle is made up of ABO and OBC")
    s6 = t.step("ax.common", [A, B, O], "the angle ABO")
    s7 = t.step("ax.add", [t.g("h2"), s6], "add the angle ABO to the equal angles ABO and OBC")
    s8 = t.step("ax.trans", [s5, s7], "so the angle ABC is twice the angle ABO")
    s9 = t.step("I.32.quad", [A, B, C, D], "the four angles of the four-sided figure ABCD together equal four right angles")
    s10 = t.step("ax.subst", [s9, s4], "put twice OAB for the angle DAB")
    s11 = t.step("ax.subst", [s10, s8], "put twice ABO for the angle ABC")
    s12 = t.step("I.32.sum", [O, A, B], "the three angles of the triangle AOB together equal two right angles")
    s13 = t.step("ax.doubles", [s12], "doubling: twice these three angles equal four right angles")
    s14 = t.step("ax.trans", [s11, s13], "both equal four right angles")
    t.step("ax.cancel", [s14], "take twice OAB and twice ABO from both: twice the angle AOB equals the angles BCD and CDA together")
    return g, [("angle_sums", t)]

# ---------------------------------------------------------------- driver

def main():
    dom = HERE.parent / "domain"
    fams = {f["id"]: f for f in json.loads((dom / "families.json").read_text())}
    bank_params = json.loads((HERE / "bank_params.json").read_text())
    outdir = HERE.parent / "bank"
    outdir.mkdir(exist_ok=True)
    n = 0
    for qid, spec in bank_params.items():
        fid = spec["family"]
        if fid not in SOLVERS:
            print("no solver yet:", fid)
            continue
        givens, traces = SOLVERS[fid](spec["params"])
        q = {"id": qid, "family": fid, "item": spec["item"], "params": spec["params"], "givens": givens,
             "traces": [{"method": m, "steps": t.steps} for m, t in traces]}
        (outdir / f"{qid}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
        n += 1
    print(f"wrote {n} bank problems")


if __name__ == "__main__":
    main()
