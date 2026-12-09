KIND = "relation"

# One trace. The figure is fixed, up to an affine map, by the weights u, v, w of O at A, B, C; X lies beyond B or
# beyond C as v or w is the greater, and so for Y and Z, and every arrangement of the three is a lettering of every
# other, so the trace through the parallel to BC at A, written on one of them, is each of them under a letter swap.
# Two equal weights would make a side of DEF parallel to a side of ABC, with no meeting point: the item states the
# meeting points, so that arrangement is not among its figures. Here v > u > w: X beyond B, Y beyond A, Z beyond B.
WEIGHTS = (0.46, 0.737, 0.249)
CORNERS = ((0.631, 0.471), (0.421, 0.319), (0.774, 0.162))


def _place(P1, P2, k):
    return (P1[0] + k * (P2[0] - P1[0]), P1[1] + k * (P2[1] - P1[1]))


def _cross(P1, P2, Q1, Q2):
    """Where the straight lines P1P2 and Q1Q2 cross (they are not parallel)."""
    d1, d2 = P.sub(P2, P1), P.sub(Q2, Q1)
    return _place(P1, P2, P.cross(P.sub(Q1, P1), d2) / P.cross(d1, d2))


def _figure(corners, weights):
    """The triangle ABC; O within it, u, v, w its weights at A, B, C; AO, BO, CO meeting BC, CA, AB at D, E, F (the
    triangle DEF has its corners on the sides); EF, FD, DE meeting BC, CA, AB at X, Y, Z. Each side is drawn on to
    the point where it meets the other straight line, from its nearer end."""
    A0, B0, C0 = corners
    u, v, w = weights
    D0, E0, F0 = _place(B0, C0, w / (v + w)), _place(C0, A0, u / (w + u)), _place(A0, B0, v / (u + v))
    O0 = ((u * A0[0] + v * B0[0] + w * C0[0]) / (u + v + w), (u * A0[1] + v * B0[1] + w * C0[1]) / (u + v + w))
    at = dict(zip("ABCDEFO", (A0, B0, C0, D0, E0, F0, O0)))
    g = {}
    lines = [P.line_fact("B", "D", "C"), P.line_fact("C", "E", "A"), P.line_fact("A", "F", "B"),
             P.line_fact("A", "O", "D"), P.line_fact("B", "O", "E"), P.line_fact("C", "O", "F")]
    drawn = ["AB", "BC", "CA", "AD", "BE", "CF", "DE", "EF", "FD"]
    for m_, side, other in (("X", "BC", "EF"), ("Y", "CA", "FD"), ("Z", "AB", "DE")):
        at[m_] = _cross(at[side[0]], at[side[1]], at[other[0]], at[other[1]])
        for ln in (side, other):
            near = min(ln, key=lambda c: math.dist(at[c], at[m_]))
            drawn.append(near + m_)
            lines.append(P.line_fact(ln[0], ln[1], m_))
    g.update({n: pt(n, *at[n]) for n in "ABCDEFOXYZ"})
    g.update(segs(*drawn))
    g.update({f"l{i + 1}": f for i, f in enumerate(lines)})
    return g


def _par_to(t, f, s, b, x):
    """f: As parallel to BC. Returns As parallel to bx, b and x points of the straight line BC."""
    R = t.points
    if {b, x} == {"B", "C"}:
        return f
    e = x if b in "BC" else b
    p = b if b in "BC" else x
    if p not in "BC":
        f = t.step("fig.par_on_line", [f, R["B"], R["C"], R[b]], f"{b} is on BC: A{s} is parallel to B{b}")
        return t.step("fig.par_on_line", [f, R[b], R["B"], R[x]], f"{x} is on B{b}: A{s} is parallel to {b}{x}")
    q = "C" if p == "B" else "B"
    return t.step("fig.par_on_line", [f, R[p], R[q], R[e]], f"{e} is on {p}{q}: A{s} is parallel to {p}{e}")


def solve():
    g = _figure(CORNERS, WEIGHTS)
    t, _ = setup(g, *"ABCDEFOXYZ")
    # what is asked, set once the trace is begun, so that its straight line is not among those the trace knows:
    # X, Y, Z in the order they lie on it
    g["goal"] = P.norm(["line", P.order_on_line(list("XYZ"), t.coords)])
    R = t.points
    t.step("g.join", [R["X"], R["Z"]], "join XZ")
    aux = fresh_names(t, 1, avoid="PQWUTVH")[0]
    meets = (("P", "BE"), ("Q", "CF"), ("W", "FE"), ("U", "DE"), ("T", "DF"), ("V", "XZ"))
    ln = parallel_line(t, R["A"], R["B"], R["C"], aux, "through A draw a straight line parallel to BC",
                       meets=[(R[c], R[d]) for _, (c, d) in meets])
    pr = {}
    for name, (c, d) in meets:
        _, pr[name], _ = parallel_meet(t, R["A"], R["B"], R["C"], R[c], R[d], name, None, line=ln)
    feet = {}

    def perpendiculars(k):
        """From k the perpendiculars on the parallel through A and on BC: (foot, its right angle) each."""
        if k not in feet:
            n1, n2 = trace_fresh(t, 2, avoid="PQWUTVH")
            F1 = t.tool("c.I12", [R[k], R["A"], R[aux]], n1, f"from {k} let fall {k}{n1} perpendicular to the parallel A{aux}")
            F2 = t.tool("c.I12", [R[k], R["B"], R["C"]], n2, f"from {k} let fall {k}{n2} perpendicular to BC")
            feet[k] = ((F1, pick(F1, P.facts_of(F1.value)[0])), (F2, pick(F2, P.facts_of(F2.value)[0])))
        return feet[k]

    def h(k):
        (F1, _), (F2, _) = perpendiculars(k)
        return k + F1.value["pt"], k + F2.value["pt"]

    def cut(k, b, s, x):
        """The straight lines through k cut the parallels: k, A, b on one and k, s, x on the other. Returns the
        rectangle As, k k2 equal to the rectangle bx, k k1 (k1, k2 the feet on the parallel and on BC)."""
        (F1, r1), (F2, r2) = perpendiculars(k)
        k1, k2 = h(k)
        return lines_through_a_point_cut_parallels_as_the_perpendiculars_on_them(
            t, R[k], R["A"], R[b], R[s], R[x], _par_to(t, pr[s], s, b, x), F1, r1, F2, r2,
            f"{k}A, {k}{b} and {k}{s}, {k}{x} cut the parallels: A{s} is to {b}{x} as {k1} is to {k2}")

    same = ratios_the_same_as_one_ratio_are_the_same

    def chain(e1, e2, r1, r2, r3):
        (p1, q1), (p2, q2), (p3, q3) = r1, r2, r3
        return same(t, e1, e2, r1, r2, r3,
                    f"{p1} is to {q1} as {p2} to {q2}, and {p2} is to {q2} as {p3} to {q3}: so {p1} is to {q1} as {p3} to "
                    f"{q3}, the rectangle {p1}, {q3} equal to the rectangle {q1}, {p3}")

    # through F, E and O: AT equals AU
    a1 = cut("F", "B", "T", "D")
    a2 = cut("F", "B", "Q", "C")
    a4 = cut("E", "C", "U", "D")
    a5 = cut("E", "C", "P", "B")
    a7 = cut("O", "D", "P", "B")
    a8 = cut("O", "D", "Q", "C")
    q1 = chain(a1, a2, ("AT", "BD"), h("F"), ("AQ", "BC"))
    q2 = chain(a4, a5, ("AU", "CD"), h("E"), ("AP", "CB"))
    q3 = chain(a7, a8, ("AP", "DB"), h("O"), ("AQ", "DC"))
    s = t.step("ax.trans", [q2, q3], "the rectangle AU, BC equals the rectangle CD, AP, which equals the rectangle BD, AQ")
    s = t.step("ax.trans", [s, q1], "which equals the rectangle AT, BC: the rectangles AU, BC and AT, BC are equal")
    c1 = equal_rectangles_with_one_side_common_have_other_sides_equal(
        t, s, "BC", "AU", "AT", "the rectangles BC, AU and BC, AT are equal: AU equals AT")

    # through Z and F: AV equals AW
    a9 = cut("Z", "B", "U", "D")
    a10 = cut("Z", "B", "V", "X")
    a3 = cut("F", "B", "W", "X")
    q4 = chain(a9, a10, ("AU", "BD"), h("Z"), ("AV", "BX"))
    q5 = chain(a1, a3, ("AT", "BD"), h("F"), ("AW", "BX"))
    e = rectangles_contained_by_equal_straight_lines_equal(t, R["A"], R["U"], R["B"], R["X"], c1, None,
                                                           "AU equals AT: the rectangle AU, BX equals the rectangle AT, BX")
    s = t.step("ax.trans", [q4, e], "the rectangle BD, AV equals the rectangle AU, BX, which equals the rectangle AT, BX")
    s = t.step("ax.trans", [s, q5], "which equals the rectangle BD, AW: the rectangles BD, AV and BD, AW are equal")
    c2 = equal_rectangles_with_one_side_common_have_other_sides_equal(
        t, s, "BD", "AV", "AW", "the rectangles BD, AV and BD, AW are equal: AV equals AW")

    # through E: AU is to CD as AW to CX; through Y: AT is to CD as the perpendiculars from Y
    a6 = cut("E", "C", "W", "X")
    q6 = chain(a4, a6, ("AU", "CD"), h("E"), ("AW", "CX"))
    a11 = cut("Y", "C", "T", "D")
    (Y1, rY1), (Y2, rY2) = perpendiculars("Y")
    y1, y2 = Y1.value["pt"], Y2.value["pt"]

    # Y is on XV: were it not, YV would meet BC at a point other than X
    m = t.coords
    names_ = "ABCDTUVWXY" + aux + y1 + y2
    fig = {n: pt(n, *m[n]) for n in names_}
    fig["V"] = pt("V", *_place(m["A"], m["V"], 0.8))
    fig.update(segs("BC", "CX", "AY", "AV", "TD", "UD", "VX", "Y" + y1, "Y" + y2))
    carried = [c1, c2, q6, a11, pr["V"], rY1, rY2]

    def argue(sub, sup, args):
        c1_, c2_, q6_, a11_, pV, rY1_, rY2_ = args
        Q_ = sub.points
        hn = trace_fresh(sub, 1, avoid=set(names_), prefer="H")[0]
        assert hn == "H", "the supposition names the meeting point H"
        sub.step("g.join", [Q_["Y"], Q_["V"]], "join YV")
        H = line_meet(sub, Q_["Y"], Q_["V"], Q_["C"], Q_["X"], hn)
        pH = sub.step("fig.par_on_line", [pV, Q_["C"], Q_["B"], H], f"{hn} is on BC: AV is parallel to C{hn}")
        a12 = lines_through_a_point_cut_parallels_as_the_perpendiculars_on_them(
            sub, Q_["Y"], Q_["A"], Q_["C"], Q_["V"], H, pH, Q_[y1], rY1_, Q_[y2], rY2_,
            f"YA, YC and YV, Y{hn} cut the parallels: AV is to C{hn} as Y{y1} is to Y{y2}")
        q7 = same(sub, a11_, a12, ("AT", "CD"), ("Y" + y1, "Y" + y2), ("AV", "C" + hn),
                  f"AT is to CD as Y{y1} to Y{y2}, and Y{y1} is to Y{y2} as AV to C{hn}: so AT is to CD as AV to C{hn}, the "
                  f"rectangle AT, C{hn} equal to the rectangle CD, AV")
        e1 = rectangles_contained_by_equal_straight_lines_equal(sub, Q_["A"], Q_["T"], Q_["C"], H, c1_, None,
                                                                f"AT equals AU: the rectangle AT, C{hn} equals the rectangle AU, C{hn}")
        e2 = rectangles_contained_by_equal_straight_lines_equal(sub, Q_["C"], Q_["D"], Q_["A"], Q_["V"], None, c2_,
                                                                "AV equals AW: the rectangle CD, AV equals the rectangle CD, AW")
        x = sub.step("ax.trans", [e1, q7], f"the rectangle AU, C{hn} equals the rectangle AT, C{hn}, which equals the rectangle CD, AV")
        x = sub.step("ax.trans", [x, e2], "which equals the rectangle CD, AW")
        x = sub.step("ax.trans", [x, q6_], f"which equals the rectangle AU, CX: the rectangles AU, C{hn} and AU, CX are equal")
        w = rectangle_on_greater_straight_line_greater(sub, Q_["C"], H, Q_["X"], Q_["A"], Q_["U"],
                                                       f"{hn} is between C and X: the rectangle CX, AU is greater than the rectangle C{hn}, AU")
        sub.step("ax.absurd", [x, w], "they are equal and the one is greater: impossible")

    n = t.suppose(["not", P.norm(["line", P.order_on_line(list("XVY"), m)])], fig, carried,
                  "suppose Y were not on the straight line XV. YV, produced beyond V, meets BC (Y lies without the "
                  "parallels AV, BC) at a point other than X, on the side of CA on which V lies; and V lies on the side "
                  "of CA on which X lies, since W and X are on opposite sides of it (E is between them) and V and W on "
                  "opposite sides of A (AV equals AW, and V is not W, else Z, on DE and on XW, would be E). So it meets "
                  "BC on the side of C on which X lies: let it meet it at H between C and X (were it beyond X, the same "
                  "with H and X exchanged)", argue)
    s = t.step("ax.not_not", [n], "so Y is on the straight line XV")
    t.step("post.1.one_line", [s, R["X"], R["V"], R["Z"], R["Y"]],
           "V was marked on XZ: the straight lines XV and XZ are one, so Y is on XZ: X, Y, Z are in one straight line")
    return g, [("rectangles_of_proportionals", t)]
