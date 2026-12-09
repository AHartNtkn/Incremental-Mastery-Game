KIND = "position"


def _foot(p, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    s = ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    return (a[0] + s * d[0], a[1] + s * d[1])


def _on_bisector(a, b, c, k):
    """Where the bisector at A meets the straight line BC: of the angle BAC (k = 1), or of the angle between AB and
    CA produced (k = -1). It cuts BC, or BC produced, in the ratio of AB to AC (for placing the figure only)."""
    ab, ac = math.dist(a, b), math.dist(a, c)
    s = ab / (ab + k * ac)
    return tuple(b[i] + s * (c[i] - b[i]) for i in (0, 1))


def _triangle(isosceles=False):
    if isosceles:
        b, c = (0.3, 0.3), (0.88, 0.38)
        mid = ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2)
        d = (-(c[1] - b[1]), c[0] - b[0])
        n = math.hypot(*d)
        return (mid[0] + 0.42 * d[0] / n, mid[1] + 0.42 * d[1] / n), b, c
    return (0.3, 0.62), (0.2, 0.3), (0.9, 0.24)


def _perpendicular(t, X, U, V, f):
    """From X draw X f perpendicular to the straight line UV, that line drawn first as far as the foot falls; the
    fact of the foot is the angle X f U right."""
    x, u, v = (r.value["pt"] for r in (X, U, V))
    line_through(t, U, V, _foot(t.coords[x], t.coords[u], t.coords[v]))
    F = t.tool("c.I12", [X, U, V], f, f"from {x} draw {x}{f} perpendicular to the straight line {u}{v}")
    t.step("g.join", [X, F], f"join {x}{f}")
    return F


def _equidistant(t, X, V1, V2, W1, bis, f1, f2):
    """X on the bisector AW of the angle V1AV2 (bis: the angle V1AW equals WAV2): the perpendiculars X f1 on AV1
    and X f2 on AV2 are equal. Returns the ref of their equality."""
    A = t.points["A"]
    x, v1, v2, w = (r.value["pt"] for r in (X, V1, V2, W1))
    Fa = _perpendicular(t, X, A, V1, f1)
    Fb = _perpendicular(t, X, A, V2, f2)
    a1 = t.step("fig.same_angle", [W1, A, V1, X], f"{x} is on A{w}, so the angle {v1}A{x} is the angle {v1}A{w}")
    a2 = t.step("fig.same_angle", [W1, A, V2, X], f"and the angle {x}A{v2} is the angle {w}A{v2}")
    a3 = t.step("fig.same_angle", [V1, A, X, Fa], f"{f1} is on A{v1}, so the angle {x}A{f1} is the angle {x}A{v1}")
    a4 = t.step("fig.same_angle", [V2, A, X, Fb], f"{f2} is on A{v2}, so the angle {x}A{f2} is the angle {x}A{v2}")
    e = t.step("ax.trans", [a3, a1], f"so the angle {x}A{f1} is the angle {w}A{v1}")
    e = t.step("ax.trans", [e, bis], f"which equals the angle {w}A{v2}, the angle being bisected")
    e = t.step("ax.trans", [e, a2], f"which is the angle {x}A{v2}")
    e = t.step("ax.trans", [e, a4], f"which is the angle {x}A{f2}: so the angles {x}A{f1} and {x}A{f2} are equal")
    r = t.step("ax.trans", [pick(Fa, Fa.value["facts"][0]), pick(Fb, Fb.value["facts"][0])],
               f"the angles {x}{f1}A and {x}{f2}A are right angles, so they are equal")
    cm = t.step("ax.common", [A, X], f"A{x} is common to the triangles A{x}{f1} and A{x}{f2}")
    k = t.step("I.26.aas", [e, r, cm, A, Fa, X, A, Fb, X],
               f"the triangles A{f1}{x} and A{f2}{x} have two angles equal, each to each, and the side A{x}, opposite equal "
               f"angles, common: they are equal in every respect, so {x}{f1} equals {x}{f2}")
    return pick(k, eq([seg(x, f1)], [seg(x, f2)]))


def _internal(t, A, B, C):
    """D, where the bisector of the angle BAC meets BC, is equally distant from AB and AC."""
    K = free_point(t, "c.I9", [B, A, C], "K", "bisect the angle BAC by the straight line AK")
    D = line_meet(t, A, K, B, C, "D")
    return _equidistant(t, D, B, C, K, pick(K, K.value["facts"][0]), "M", "N")


PLAN = (["AB and AC unequal", "AB equal to AC"], "whether the sides AB and AC about the angle at A are equal")


def _unequal():
    """AB less than AC: the bisector of the angle BAC meets BC at D, and the bisector of the angle BAG between AB and
    CA produced meets CB produced, beyond B, at E. Each is equally distant from AB and AC."""
    a, b, c = _triangle()
    g = {"A": pt("A", *a), "B": pt("B", *b), "C": pt("C", *c)}
    g.update(segs("AB", "BC", "CA"))
    g["goal"] = [eq([seg("D", "M")], [seg("D", "N")]), eq([seg("E", "P")], [seg("E", "Q")])]
    t, (A, B, C) = setup(g, *"ABC")
    t.plan(PLAN[0], "AB and AC unequal", PLAN[1],
           "AB and AC are unequal: look for the point on the bisector of the angle BAC, and for the point on the bisector "
           "of the angle between AB and CA produced")
    _internal(t, A, B, C)
    m = t.coords
    E0 = _on_bisector(m["A"], m["B"], m["C"], -1)
    ray = t.produce(C, A, "produce CA beyond A")
    at = tuple(m["A"][i] + 0.5 * (m["A"][i] - m["C"][i]) for i in (0, 1))
    G = t.step("g.point", [ray, C, A], "take a point G on CA produced", result=pt("G", *at))
    L = free_point(t, "c.I9", [B, A, G], "L", "bisect the angle BAG by the straight line AL", past=[E0])
    E = line_meet(t, A, L, B, C, "E")
    _equidistant(t, E, B, G, L, pick(L, L.value["facts"][0]), "P", "Q")
    return g, t


def _isosceles():
    """AB equal to AC: the bisector of the angle BAC meets BC at D, equally distant from AB and AC. A point X of BC
    produced (beyond B) is nearer to AB than to AC: cut off CY equal to BX, and the perpendicular YZ on AC equals
    the perpendicular XP on AB (I.26); the parallel YW to AC cuts off from the perpendicular XQ on AC a part WQ
    equal to YZ (I.34), so XQ is greater than XP."""
    a, b, c = _triangle(isosceles=True)
    x = tuple(b[i] + 0.4 * (b[i] - c[i]) for i in (0, 1))
    g = {"A": pt("A", *a), "B": pt("B", *b), "C": pt("C", *c), "X": pt("X", *x)}
    g.update(segs("AB", "BC", "CA", "BX"))
    g.update(l1=P.line_fact("C", "B", "X"), h1=eq([seg("A", "B")], [seg("A", "C")]))
    g["goal"] = [eq([seg("D", "M")], [seg("D", "N")]), gt([seg("X", "Q")], [seg("X", "P")])]
    t, (A, B, C, X) = setup(g, *"ABCX")
    t.plan(PLAN[0], "AB equal to AC", PLAN[1],
           "AB equals AC: the bisector of the angle BAC meets BC; whether any point of BC produced is equally distant from AB "
           "and AC is to be examined")
    _internal(t, A, B, C)
    # X, any point of BC produced: its perpendiculars XP on AB and XQ on AC
    Pf = _perpendicular(t, X, B, A, "P")
    Qf = _perpendicular(t, X, C, A, "Q")
    # from CX cut off CY equal to XB, and from Y draw YZ perpendicular to AC
    gXC = t.step("ax.whole_part_seg", [X, B, C], "B is between X and C: XC is greater than XB")
    Y = t.tool("c.I3.on", [X, C, X, B, gXC], "Y", "from CX, the greater, cut off CY equal to XB")
    Zf = _perpendicular(t, Y, C, A, "Z")
    # the triangles BPX and CZY
    v = t.step("I.15", [A, Pf, C, X, B], "AP and CX cut one another at B: the vertical angles ABC and PBX are equal")
    i5 = t.step("I.5", [t.g("h1")], "AB equals AC: the angles ABC and ACB at the base are equal")
    s = t.step("ax.trans", [v, i5], "so the angle PBX equals the angle ACB")
    s = t.step("ax.trans", [s, t.step("fig.same_angle", [B, C, A, Y], "Y is on CB, so the angle BCA is the angle YCA")],
               "which is the angle YCA")
    eB = t.step("ax.trans", [s, t.step("fig.same_angle", [A, C, Y, Zf], "Z is on CA, so the angle ACY is the angle ZCY")],
                "which is the angle ZCY: so the angle PBX equals the angle ZCY")
    rPZ = t.step("ax.trans", [pick(Pf, Pf.value["facts"][0]), pick(Zf, Zf.value["facts"][0])],
                 "the angles XPB and YZC are right angles, so they are equal")
    k = t.step("I.26.aas", [eB, rPZ, pick(Y, Y.value["facts"][0]), B, Pf, X, C, Zf, Y],
               "the triangles BPX and CZY have the angles at B and C equal, the angles at P and Z right, and the sides XB and YC, "
               "opposite the right angles, equal: they are equal in every respect, so XP equals YZ")
    eXP = pick(k, eq([seg("X", "P")], [seg("Y", "Z")]))
    # YZ is parallel to XQ: both are at right angles to AC
    rQ = t.step("ax.trans", [t.step("fig.same_angle", [C, Qf, X, Zf], "Z is on QC, so the angle XQZ is the angle XQC"),
                             pick(Qf, Qf.value["facts"][0])], "so the angle XQZ is a right angle")
    e28 = t.step("ax.trans", [pick(Zf, Zf.value["facts"][0]), rQ], "the angles YZC and XQZ are right angles, so they are equal")
    pYZ = t.step("I.28.ext", [e28, Zf, Y, Qf, X, Zf, Qf, C],
                 "AC falls on YZ and XQ making the exterior angle YZC equal to the interior and opposite angle XQZ: YZ is parallel to XQ")
    # through Y the parallel to AC, meeting XQ at W
    (n,) = trace_fresh(t, 1, prefer="V")
    Vr = free_point(t, "c.I31.line", [Y, C, A], n, f"through Y draw Y{n} parallel to CA")
    W = line_meet(t, Y, Vr, X, Qf, "W")
    pYW = t.step("fig.par_on_line", [pick(Vr, Vr.value["facts"][0]), Y, Vr, W], "W is on the parallel, so YW is parallel to CA")
    pg = t.step("def.parallelogram_from", [Y, Zf, Qf, W, pYW, pYZ],
                "YW is parallel to ZQ, on CA, and YZ to WQ, on XQ: YZQW is a parallelogram")
    k = t.step("I.34", [pg], "the opposite sides of the parallelogram YZQW are equal: WQ equals YZ")
    eWQ = pick(k, eq([seg("Y", "Z")], [seg("Q", "W")]))
    s = t.step("ax.whole_part_seg", [Qf, W, X], "W is between Q and X: QX is greater than QW")
    s = t.step("ax.subst", [s, eWQ], "and QW equals YZ: so XQ is greater than YZ", out=seg("Q", "W"))
    t.step("ax.subst", [s, eXP], "and YZ equals XP: so XQ is greater than XP, and X is not equally distant from AB and AC",
           out=seg("Y", "Z"))
    return g, t


def _converse(produced):
    """A point X of BC, or of BC produced, equally distant from AB and AC (the perpendiculars XM on AB and XN on AC,
    or on CA produced, equal): AX bisects the angle BAC, or the angle between AB and CA produced, so X is the point
    where that bisector meets the straight line BC."""
    a, b, c = _triangle()
    x = _on_bisector(a, b, c, -1 if produced else 1)
    g = {"A": pt("A", *a), "B": pt("B", *b), "C": pt("C", *c), "X": pt("X", *x),
         "M": pt("M", *_foot(x, a, b)), "N": pt("N", *_foot(x, a, c))}
    if produced:
        g.update(segs("AB", "BC", "CA", "BX", "AN", "XM", "XN"))
        g.update(l1=P.line_fact("C", "B", "X"), l3=P.line_fact("C", "A", "N"))
        g["goal"] = [eq([ang("B", "A", "X")], [ang("X", "A", "N")])]
    else:
        g.update(segs("AB", "BC", "CA", "XM", "XN"))
        g.update(l1=P.line_fact("B", "X", "C"), l3=P.line_fact("A", "N", "C"))
        g["goal"] = [eq([ang("B", "A", "X")], [ang("X", "A", "C")])]
    g.update(l2=P.line_fact("A", "M", "B"), h1=eq([ang("X", "M", "A")], ["R"]), h2=eq([ang("X", "N", "A")], ["R"]),
             h3=eq([seg("X", "M")], [seg("X", "N")]))
    t, (A, B, C, X, M, N) = setup(g, *"ABCXMN")
    t.step("g.join", [A, X], "join AX")
    eA = right_triangles_hypotenuse_and_side(t, t.g("h1"), t.g("h2"), None, t.g("h3"),
                            "the triangles AMX and ANX are right-angled at M and N, have the hypotenuse AX common and XM "
                            "equal to XN: so AM equals AN")
    cm = t.step("ax.common", [A, X], "AX is common to the triangles AMX and ANX")
    k = t.step("I.8", [cm, eA, t.g("h3")],
               "the triangles AMX and ANX have their three sides equal, each to each: the angles MAX and NAX are equal")
    s = t.step("ax.trans", [t.step("fig.same_angle", [M, A, X, B], "M is on AB, so the angle MAX is the angle BAX"), k],
               "so the angle BAX equals the angle XAN")
    if produced:
        t.steps[-1]["reason"] = "so the angle BAX equals the angle XAN: AX bisects the angle between AB and CA produced"
    else:
        t.step("ax.trans", [s, t.step("fig.same_angle", [N, A, X, C], "N is on AC, so the angle XAN is the angle XAC")],
               "so the angle BAX equals the angle XAC: AX bisects the angle BAC")
    t.goal = g["goal"]
    return t


def solve():
    g, t1 = _unequal()
    g2, t2 = _isosceles()
    t2.goal = g2["goal"]
    return g, [("bisectors", t1), ("bisectors_sides_equal", t2),
               ("equidistant_point_of_BC_on_the_bisector", _converse(False)),
               ("equidistant_point_of_BC_produced_on_the_bisector", _converse(True))]
