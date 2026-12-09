KIND = "relation"

# The four-sided figure ABDC (corners in that order: sides AB, BD, DC, CA; diagonals AD, BC, cutting at E where
# they cross) and ten conditions on it:
#   p1 AB parallel to CD        p2 AC parallel to BD
#   e1 AB equal to CD           e2 AC equal to BD
#   a1 the angles at A and D (CAB, BDC) equal      a2 the angles at B and C (ABD, DCA) equal
#   d1 AD bisected by BC        d2 BC bisected by AD
#   s1 the figure bisected by AD (the triangles ABD, ACD equal)
#   s2 the figure bisected by BC (the triangles ABC, DBC equal)
# Any two are given; the problem asks which of the others follow. Each pair is its own hypothesis (LOG 11 (c)).
# Relettering B for C (the figure ACDB) exchanges p1, p2 and e1, e2 and keeps the rest; relettering A for B and
# C for D (the figure BACD) exchanges a1, a2, d1, d2 and s1, s2 and keeps the rest. So the 45 pairs fall into 19
# classes, each written once:
#   - 25 pairs make the figure a parallelogram, so every other condition follows (12 classes): one trace each
#     reaches the parallelogram and then the eight others.
#   - 12 pairs give only the condition tied to one of them: a diagonal (produced if need be) bisects the other
#     exactly when it bisects the figure (4 classes). Their traces conclude that condition, in the figure with no
#     re-entrant angle and in the figure re-entrant at C (at B is the same, A, D and B, C exchanged).
#   - 8 pairs give nothing (3 classes).
# That nothing else follows is shown by four figures, each constructed and shown to have some of the conditions
# and none of the others: a kite (a1, d1, s2), an isosceles trapezium (p1, e2), a figure with e1, d1, s2 and one
# with e1, a1. Every pair that does not make a parallelogram holds, up to the relettering, in one of them, and
# each condition its pair does not give fails in one in which the pair holds.

QUAD = {"A": (0.16, 0.30), "B": (0.62, 0.20), "D": (0.86, 0.68), "C": (0.40, 0.78)}


def FACT(k, E="E"):
    return {"p1": P.par("AB", "CD"), "p2": P.par("AC", "BD"),
            "e1": eq([seg("A", "B")], [seg("C", "D")]), "e2": eq([seg("A", "C")], [seg("B", "D")]),
            "a1": eq([ang("C", "A", "B")], [ang("B", "D", "C")]), "a2": eq([ang("A", "B", "D")], [ang("D", "C", "A")]),
            "d1": eq([seg("A", E)], [seg(E, "D")]), "d2": eq([seg("B", E)], [seg(E, "C")]),
            "s1": eq([tri("A", "B", "D")], [tri("A", "C", "D")]), "s2": eq([tri("A", "B", "C")], [tri("D", "B", "C")])}[k]


SAY = {"p1": "AB is parallel to CD", "p2": "AC is parallel to BD", "e1": "AB equals CD", "e2": "AC equals BD",
       "a1": "the angles CAB, BDC at A and D are equal", "a2": "the angles ABD, DCA at B and C are equal",
       "d1": "BC bisects AD at E", "d2": "AD bisects BC at E",
       "s1": "AD bisects the figure: the triangles ABD, ACD are equal",
       "s2": "BC bisects the figure: the triangles ABC, DBC are equal"}
ALL = ["p1", "p2", "e1", "e2", "a1", "a2", "d1", "d2", "s1", "s2"]


def _convex(pts, hyps, goal):
    """The figure with no re-entrant angle: its diagonals cross at E."""
    e = _meet(pts["A"], pts["D"], pts["B"], pts["C"])
    g = {n: pt(n, *pts[n]) for n in "ABDC"}
    g["E"] = pt("E", *e)
    g.update(segs("AB", "BD", "DC", "CA", "AD", "BC"))
    g.update(l1=P.line_fact("A", "E", "D"), l2=P.line_fact("B", "E", "C"))
    for i, h in enumerate(hyps):
        g[f"h{i + 1}"] = FACT(h)
    g["goal"] = [FACT(x) for x in goal]
    return g


def _meet(a, b, c, d):
    """Where the straight lines ab and cd meet."""
    r = (b[0] - a[0], b[1] - a[1])
    s = (d[0] - c[0], d[1] - c[1])
    den = r[0] * s[1] - r[1] * s[0]
    u = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / den
    return (a[0] + u * r[0], a[1] + u * r[1])


# ---------------------------------------------------------------- the parallelogram and what it gives

def _consequences(t, R, pg, have):
    """ABDC is a parallelogram (pg): I.34 gives its opposite sides and angles equal and each diameter bisecting it,
    and its diagonals bisect one another. `have` holds the conditions already given or concluded. Returns the
    others, in the order concluded."""
    out = []
    for x, ab, cd in (("p1", "AB", "CD"), ("p2", "AC", "BD")):
        if x not in have:
            t.step("def.parallelogram", [pg], f"ABDC is a parallelogram: {ab} is parallel to {cd}", result=P.par(ab, cd))
            out.append(x)
    out += [x for x in ("e1", "e2", "a1", "a2", "s1", "s2") if x not in have]
    t.step("I.34", [pg], "the opposite sides and angles of the parallelogram ABDC are equal, and each diameter "
           "bisects it: AB equals DC, AC equals BD, the angles at A and D are equal, so are those at B and C, and the "
           "triangles ABD, ACD are equal, and so are the triangles ABC, DBC")
    if not ("d1" in have and "d2" in have):
        parallelogram_diagonals_bisect_one_another(t, pg, R["A"], R["B"], R["D"], R["C"], R["E"],
                                                   "the diagonals AD, BC of the parallelogram ABDC bisect one another at E")
        out += [x for x in ("d1", "d2") if x not in have]
    return out


def _pg_trace(pair, method, reach):
    """The pair `pair` makes ABDC a parallelogram: `reach` writes how, from the hypotheses H, and returns the
    parallelogram's ref and the conditions it concluded on the way (name -> ref). Then every other condition
    follows."""
    g = _convex(QUAD, pair, [x for x in ALL if x not in pair])
    t = Trace(g)
    R = {n: t.g(n) for n in "ABDCE"}
    H = {x: t.g(f"h{i + 1}") for i, x in enumerate(pair)}
    pg, got = reach(t, R, H)
    order = list(got) + _consequences(t, R, pg, set(pair) | set(got))
    assert sorted(order) == sorted(x for x in ALL if x not in pair)
    g["goal"] = [FACT(x) for x in order]
    t.goal = g["goal"]
    return g, (method, t)


def _quad(t, R, rule, *args):
    """ABDC as the figure with corners in that order."""
    return rule(t, R["A"], R["B"], R["D"], R["C"], *args)


def _p1p2(t, R, H):
    return t.step("def.parallelogram_from", [R["A"], R["B"], R["D"], R["C"], H["p1"], H["p2"]],
                  "both pairs of opposite sides of ABDC are parallel: it is a parallelogram"), {}


def _p1e1(t, R, H):
    s = t.step("I.33", [H["e1"], H["p1"], R["A"], R["B"], R["C"], R["D"]],
               "AB, CD are equal and parallel: AC, BD, joining their ends towards the same parts, are equal and parallel")
    pg = t.step("def.parallelogram_from", [R["A"], R["B"], R["D"], R["C"], H["p1"], pick(s, P.par("AC", "BD"))],
                "both pairs of opposite sides of ABDC are parallel: it is a parallelogram")
    return pg, {"p2": s, "e2": s}


def _e1e2(t, R, H):
    return _quad(t, R, quadrilateral_with_opposite_sides_equal_is_parallelogram, H["e1"], H["e2"],
                 "AB equals DC and BD equals CA: ABDC is a parallelogram"), {}


def _a1a2(t, R, H):
    return _quad(t, R, quadrilateral_with_opposite_angles_equal_is_parallelogram, H["a1"], H["a2"],
                 "the angles at A and D are equal, and so are those at B and C: ABDC is a parallelogram"), {}


def _bisecting(t, R, d1, d2):
    return _quad(t, R, quadrilateral_with_bisecting_diagonals_is_parallelogram, R["E"], d1, d2,
                 "AE equals ED and BE equals EC: the diagonals of ABDC bisect one another, so it is a parallelogram")


def _s1_d2(t, R, H):
    """AD bisects the figure, so it bisects BC."""
    return equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(
        t, R["B"], R["C"], R["A"], R["D"], R["E"], H["s1"],
        "the triangles ABD, ACD on AD are equal and on opposite sides of it: AD bisects BC at E")


def _s2_d1(t, R, H):
    """BC bisects the figure, so it bisects AD."""
    return equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(
        t, R["A"], R["D"], R["B"], R["C"], R["E"], H["s2"],
        "the triangles ABC, DBC on BC are equal and on opposite sides of it: BC bisects AD at E")


def _d1d2(t, R, H):
    return _bisecting(t, R, H["d1"], H["d2"]), {}


def _s1s2(t, R, H):
    d1, d2 = _s2_d1(t, R, H), _s1_d2(t, R, H)
    return _bisecting(t, R, d1, d2), {"d1": d1, "d2": d2}


def _d1s1(t, R, H):
    d2 = _s1_d2(t, R, H)
    return _bisecting(t, R, H["d1"], d2), {"d2": d2}


def _p1d1(t, R, H):
    return _quad(t, R, quadrilateral_with_two_sides_parallel_and_one_diagonal_bisected_is_parallelogram, R["E"],
                 H["p1"], H["d1"], "AB is parallel to DC and the diagonal AD is bisected at E: ABDC is a parallelogram"), {}


def _p1s1(t, R, H):
    d2 = _s1_d2(t, R, H)
    # BACD is the same figure, its corners taken from B: BA parallel to CD, the diagonal BC bisected
    pg = quadrilateral_with_two_sides_parallel_and_one_diagonal_bisected_is_parallelogram(
        t, R["B"], R["A"], R["C"], R["D"], R["E"], H["p1"], d2,
        "BA is parallel to CD and the diagonal BC is bisected at E: the figure is a parallelogram")
    return pg, {"d2": d2}


def _p1a1(t, R, H):
    return _quad(t, R, quadrilateral_with_two_sides_parallel_and_two_opposite_angles_equal_is_parallelogram,
                 H["p1"], H["a1"], "AB is parallel to DC and the opposite angles at A and D are equal: ABDC is a "
                 "parallelogram"), {}


def _a_d(t, R, H, d2):
    d1 = _quad(t, R, diagonal_joining_equal_opposite_angles_bisecting_other_is_bisected_by_it, R["E"], H["a1"], d2,
               "the angles at A and D are equal and AD bisects BC at E: BC bisects AD at E")
    return _bisecting(t, R, d1, d2), d1


def _a1d2(t, R, H):
    pg, d1 = _a_d(t, R, H, H["d2"])
    return pg, {"d1": d1}


def _a1s1(t, R, H):
    d2 = _s1_d2(t, R, H)
    pg, d1 = _a_d(t, R, H, d2)
    return pg, {"d2": d2, "d1": d1}


# the twelve classes of pairs that make a parallelogram, one pair written for each (the others are the relettering)
PG = [(("p1", "p2"), "opposite_sides_parallel", _p1p2),
      (("p1", "e1"), "one_pair_equal_and_parallel", _p1e1),
      (("e1", "e2"), "opposite_sides_equal", _e1e2),
      (("a1", "a2"), "opposite_angles_equal", _a1a2),
      (("d1", "d2"), "diagonals_bisect_one_another", _d1d2),
      (("s1", "s2"), "each_diagonal_bisects_the_figure", _s1s2),
      (("d1", "s1"), "one_diagonal_bisected_the_other_bisecting_the_figure", _d1s1),
      (("p1", "d1"), "parallel_sides_and_a_diagonal_bisected", _p1d1),
      (("p1", "s1"), "parallel_sides_and_a_diagonal_bisecting_the_figure", _p1s1),
      (("p1", "a1"), "parallel_sides_and_opposite_angles_equal", _p1a1),
      (("a1", "d2"), "opposite_angles_equal_and_their_diagonal_bisecting_the_other", _a1d2),
      (("a1", "s1"), "opposite_angles_equal_and_their_diagonal_bisecting_the_figure", _a1s1)]


# ---------------------------------------------------------------- the pairs that give one condition more

def _frame(b, c, deg, cond):
    """A figure with BC bisecting AD: E at the origin, A and D at (-1, 0) and (1, 0), B and C on the straight line
    through E at deg degrees to AD, B at -b along it and C at c (c < 0: C between B and E, the figure re-entrant at
    C). With cond "e1", c is fixed by AB equal to CD: AB^2 = 1 + 2b cos + b^2 and CD^2 = 1 - 2c cos + c^2 are
    equal, with c not -b, when c = 2 cos - b. With cond "a1" the straight line BC is at right angles to AD, so each
    of B, C is as far from A as from D and the angles CAB, BDC are equal (I.8) for any c. Returns the corners,
    turned and set on the canvas."""
    u = (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    if cond == "e1":
        c = 2 * u[0] - b
    else:
        assert deg == 90.0
    pts = place([("A", (-1.0, 0.0)), ("B", (-b * u[0], -b * u[1])), ("D", (1.0, 0.0)), ("C", (c * u[0], c * u[1]))],
                8.0, 0.3)
    return {k: tuple(v["at"]) for k, v in pts.items()}


def _reentrant(pts, hyps, goal):
    """The figure re-entrant at C (C within the triangle ABD): the diagonal BC lies within it and, produced beyond
    C, meets AD at E; AD lies without."""
    e = _meet(pts["A"], pts["D"], pts["B"], pts["C"])
    g = {n: pt(n, *pts[n]) for n in "ABDC"}
    g["E"] = pt("E", *e)
    g.update(segs("AB", "BD", "DC", "CA", "AD", "BE"))
    g.update(l1=P.line_fact("A", "E", "D"), l2=P.line_fact("B", "C", "E"))
    for i, h in enumerate(hyps):
        g[f"h{i + 1}"] = FACT(h)
    g["goal"] = [FACT(x) for x in goal]
    return g


FIGS = {"e1": {"convex": (0.4, None, 45.0), "reentrant": (1.1, None, 70.0)},
        "a1": {"convex": (0.5, 1.0, 90.0), "reentrant": (1.2, -0.5, 90.0)}}


def _partner_trace(pair, conf):
    """The pair gives the condition tied to its d or s condition, and no other (the other conditions fail in the
    figures of the last traces): BC bisects AD exactly when it bisects the figure."""
    cond, other = pair
    b, c, deg = FIGS[cond][conf]
    pts = _frame(b, c, deg, cond)
    want = {"d1": "s2", "s2": "d1"}[other]
    g = (_convex if conf == "convex" else _reentrant)(pts, pair, [want])
    t = Trace(g)
    R = {n: t.g(n) for n in "ABDCE"}
    H = {x: t.g(f"h{i + 1}") for i, x in enumerate(pair)}
    t.step("rec.between", [R["A"], R["B"], R["C"], R["E"]],
           "AE lies within the angle BAC: E falls between B and C, and the figure has no re-entrant angle"
           if conf == "convex" else
           "AC lies within the angle BAE: E falls on BC produced beyond C, and the figure is re-entrant at C")
    if other == "d1":
        triangles_on_one_base_whose_line_bisects_join_of_vertices_are_equal(
            t, R["A"], R["D"], R["B"], R["C"], R["E"], H["d1"],
            "BC" + (" produced" if conf != "convex" else "") + " bisects AD at E: the triangles ABC, DBC on BC are equal, "
            "so BC bisects the figure")
    else:
        equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(
            t, R["A"], R["D"], R["B"], R["C"], R["E"], H["s2"],
            "the triangles ABC, DBC on BC are equal and on opposite sides of it: BC" +
            (" produced" if conf != "convex" else "") + " bisects AD at E")
    t.goal = g["goal"]
    name = {"d1": "diagonal_bisecting_the_other_bisects_the_figure", "s2": "diagonal_bisecting_the_figure_bisects_the_other"}[other]
    return g, (name + ("" if conf == "convex" else "_reentrant"), t)


PARTNER = [("e1", "d1"), ("e1", "s2"), ("a1", "d1"), ("a1", "s2")]


# ---------------------------------------------------------------- the figures that show nothing else follows

def _fig(t, names_, lines):
    """The supposed figure of an argument by contradiction: the points named and the straight lines drawn among
    them, where the construction put them (the supposition is false in it, so it is not drawn to scale)."""
    f = {n: pt(n, *t.coords[n]) for n in names_}
    f.update(segs(*lines))
    return f


def _not(t, x, fig, carried, why, argue):
    """The condition x fails in the constructed figure: suppose it held, and reach the impossible."""
    return t.suppose(FACT(x), fig, carried, f"suppose {SAY[x]}" + (f": {why}" if why else ""), argue)


def _kite():
    """AD bisected at E, the straight line at right angles to it at E, B on it, and C on it beyond E nearer to E than
    B is: the four-sided figure ABDC (a kite). Each of B, C is as far from A as from D, so the angles at A and D are
    equal (a1); BC bisects AD (d1) and so the figure (s2). Each other condition would, with a1 or d1 or these
    equalities, make the figure a parallelogram, whose diagonals bisect one another, so EB would equal EC."""
    g = {"A": pt("A", 0.2, 0.62), "D": pt("D", 0.8, 0.62)}
    g.update(segs("AD"))
    t = Trace(g)
    A, D = t.g("A"), t.g("D")
    E = t.tool("c.I10", [A, D], "E", "bisect AD at E")
    d1 = pick(E, FACT("d1"))
    B = free_point(t, "c.I11", [E, A, D], "B", "at E draw EB at right angles to AD")
    rB = pick(B, eq([ang("A", "E", "B")], ["R"]))
    jBE = t.step("g.join", [B, E], "join BE")
    ray = t.step("g.produce", [jBE, B, E], "produce BE beyond E")
    G = t.tool("c.I3", [ray, B, E, E, B], "G", "from BE produced cut off EG equal to EB")
    m = t.coords
    C = t.step("g.point", [ray, B, E], "take any point C between E and G", result=dict(pt("C", *P.add_at(
        m["E"], P.sub(m["G"], m["E"]), 0.45 * P.dist(m["G"], m["E"]))), on=[ray.value]),
        free="any point of EG but its ends: the same argument")
    R = {"A": A, "B": B, "D": D, "C": C, "E": E, "G": G}
    for x, y in (("A", "B"), ("B", "D"), ("D", "C"), ("C", "A")):
        t.step("g.join", [R[x], R[y]], f"join {x}{y}")
    # EB is greater than EC
    s = t.step("ax.whole_part_seg", [R["E"], C, G], "C lies between E and G: EG is greater than EC")
    gBC = t.step("ax.subst", [s, pick(G, eq([seg("E", "G")], [seg("E", "B")]))], "and EG equals EB: EB is greater than EC",
                 out=seg("E", "G"))
    # each of B, C is as far from A as from D
    k = t.step("ax.common", [B, E], "EB is common to the triangles AEB, DEB")
    r2 = t.step("I.13", [B, E, A, D], "BE stands on AD at E: the angles AEB, DEB together make two right angles")
    r2 = t.step("ax.subst", [r2, rB], "the angle AEB is a right angle: so the angle DEB with it makes two right angles",
                out=ang("A", "E", "B"))
    rD = t.step("ax.cancel", [r2], "take a right angle from both: the angle DEB is a right angle")
    aB = t.step("ax.trans", [rB, rD], "so the angles AEB, DEB are equal, both right angles")
    k1 = t.step("I.4", [d1, k, aB], "AE, EB equal DE, EB and contain equal angles: AB equals DB")
    eAB = pick(k1, eq([seg("A", "B")], [seg("B", "D")]))
    v1 = t.step("I.15", [A, D, B, C, E], "AD and BC cut at E: the vertical angles AEB, DEC are equal")
    v2 = t.step("I.15", [A, D, C, B, E], "and the vertical angles AEC, DEB are equal")
    aC = t.step("ax.trans", [t.step("ax.trans", [v2, aB], "so the angle AEC equals the angle AEB"), v1],
                "and so the angle DEC: the angles AEC, DEC are equal")
    kC = t.step("ax.common", [C, E], "EC is common to the triangles AEC, DEC")
    k2 = t.step("I.4", [d1, kC, aC], "AE, EC equal DE, EC and contain equal angles: AC equals DC")
    eAC = pick(k2, eq([seg("A", "C")], [seg("C", "D")]))
    kBC = t.step("ax.common", [B, C], "BC is common to the triangles ABC, DBC")
    a1 = t.step("I.8", [eAB, eAC, kBC], "BA, AC equal BD, DC and the base BC is common: the angles BAC, BDC are equal")
    s2 = t.step("I.4", [eAB, eAC, a1], "BA, AC equal BD, DC and contain equal angles: the triangles ABC, DBC are equal")
    names_ = "ABDCEG"
    lines = ("AD", "BG", "AB", "BD", "DC", "CA")
    fig = _fig(t, names_, lines)

    def pg_absurd(sub, S, pg, gt_):
        """ABDC a parallelogram: its diagonals bisect one another, so EB would equal EC."""
        _, eB = parallelogram_diagonals_bisect_one_another(
            sub, pg, S["A"], S["B"], S["D"], S["C"], S["E"], "the diagonals AD, BC of the parallelogram ABDC bisect one another at E")
        sub.step("ax.absurd", [eB, gt_], "but EB is greater than EC: impossible")

    def figure_of(sub):
        return {n: sub.g(n) for n in names_}

    def p1(sub, s_, args):
        a1_, gt_ = args
        S = figure_of(sub)
        pg = quadrilateral_with_two_sides_parallel_and_two_opposite_angles_equal_is_parallelogram(
            sub, S["A"], S["B"], S["D"], S["C"], s_, a1_, "AB would be parallel to DC and the angles at A and D are equal: "
            "ABDC would be a parallelogram")
        pg_absurd(sub, S, pg, gt_)

    def p2(sub, s_, args):
        a1_, gt_ = args
        S = figure_of(sub)
        pg = quadrilateral_with_two_sides_parallel_and_two_opposite_angles_equal_is_parallelogram(
            sub, S["A"], S["C"], S["D"], S["B"], s_, a1_, "AC would be parallel to DB and the angles at A and D are equal: "
            "ACDB would be a parallelogram")
        pg_absurd(sub, S, pg, gt_)

    def e1(sub, s_, args):
        eAB_, eAC_, gt_ = args
        S = figure_of(sub)
        x = sub.step("ax.trans", [eAC_, s_], "AC equals DC, which would equal AB")
        x = sub.step("ax.trans", [x, eAB_], "and AB equals DB: so AC would equal BD")
        pg = quadrilateral_with_opposite_sides_equal_is_parallelogram(
            sub, S["A"], S["B"], S["D"], S["C"], s_, x, "AB would equal DC and BD equal CA: ABDC would be a parallelogram")
        pg_absurd(sub, S, pg, gt_)

    def e2(sub, s_, args):
        eAB_, eAC_, gt_ = args
        S = figure_of(sub)
        x = sub.step("ax.trans", [eAB_, s_], "AB equals DB, which would equal AC")
        x = sub.step("ax.trans", [x, eAC_], "and AC equals DC: so AB would equal CD")
        pg = quadrilateral_with_opposite_sides_equal_is_parallelogram(
            sub, S["A"], S["B"], S["D"], S["C"], x, s_, "AB would equal DC and BD equal CA: ABDC would be a parallelogram")
        pg_absurd(sub, S, pg, gt_)

    def a2(sub, s_, args):
        a1_, gt_ = args
        S = figure_of(sub)
        pg = quadrilateral_with_opposite_angles_equal_is_parallelogram(
            sub, S["A"], S["B"], S["D"], S["C"], a1_, s_, "the angles at A and D are equal, and those at B and C would be: "
            "ABDC would be a parallelogram")
        pg_absurd(sub, S, pg, gt_)

    def d2(sub, s_, args):
        (gt_,) = args
        sub.step("ax.absurd", [s_, gt_], "but EB is greater than EC: impossible")

    def s1(sub, s_, args):
        (gt_,) = args
        S = figure_of(sub)
        eB = equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(
            sub, S["B"], S["C"], S["A"], S["D"], S["E"], s_,
            "the triangles ABD, ACD on AD would be equal, on opposite sides of it: AD would bisect BC at E")
        sub.step("ax.absurd", [eB, gt_], "but EB is greater than EC: impossible")

    nots = [_not(t, "p1", fig, [a1, gBC], "", p1), _not(t, "p2", fig, [a1, gBC], "", p2),
            _not(t, "e1", fig, [eAB, eAC, gBC], "", e1), _not(t, "e2", fig, [eAB, eAC, gBC], "", e2),
            _not(t, "a2", fig, [a1, gBC], "", a2), _not(t, "d2", fig, [gBC], "", d2), _not(t, "s1", fig, [gBC], "", s1)]
    t.goal = [FACT("d1"), FACT("a1"), FACT("s2")] + [n.value for n in nots]
    return ("kite_bisected_by_one_diagonal_is_no_parallelogram", t)


def _trapezium():
    """On AB the equilateral triangle AOB; C on OA, and CD parallel to AB meeting OB at D: the four-sided figure ABDC
    (an isosceles trapezium) with AB parallel to CD (p1) and AC equal to BD (e2), since OC equals OD. Each other
    condition would, with p1, make the figure a parallelogram, so AC would be parallel to BD; but AC and BD meet at
    O."""
    g = {"A": pt("A", 0.15, 0.3), "B": pt("B", 0.85, 0.3)}
    g.update(segs("AB"))
    t = Trace(g)
    A, B = t.g("A"), t.g("B")
    O = t.tool("c.I1", [A, B], "O", "on AB describe the equilateral triangle AOB")
    R = {"A": A, "B": B, "O": O}
    for x in "AB":
        if not t.drawn("O", x):
            t.step("g.join", [O, R[x]], f"join O{x}")
    m = t.coords
    jOA = t.on_drawn("O", "A", P.add_at(m["O"], P.sub(m["A"], m["O"]), 0.7 * P.dist(m["A"], m["O"])))
    C = t.step("g.point", [jOA, O, A], "take any point C on OA", result=dict(pt("C", *P.add_at(
        m["O"], P.sub(m["A"], m["O"]), 0.7 * P.dist(m["A"], m["O"]))), on=[jOA.value]),
        free="any point of OA but its ends: the same argument")
    R["C"] = C
    K = free_point(t, "c.I31.line", [C, A, B], "K", "through C draw CK parallel to AB")
    D = line_meet(t, C, K, O, B, "D")
    R["D"] = D
    p1 = t.step("fig.par_on_line", [pick(K, P.par("CK", "AB")), C, K, D], "D is on CK: CD is parallel to AB")
    for x, y in (("A", "C"), ("B", "D")):
        if not t.drawn(x, y):
            t.step("g.join", [R[x], R[y]], f"join {x}{y}")
    # OC equals OD, so AC equals BD
    eO = t.step("ax.trans", [pick(O, eq([seg("A", "O")], [seg("A", "B")])), pick(O, eq([seg("B", "O")], [seg("A", "B")]))],
                "OA and OB both equal AB: OA equals OB")
    b1 = t.step("I.5", [eO], "OA equals OB: the angles OAB, OBA at the base are equal")
    c1 = t.step("I.29.ext", [p1, C, D, A, B, C, A, O], "OA falls on the parallels CD, AB: the exterior angle OCD equals the "
                "interior and opposite angle CAB")
    c2 = t.step("I.29.ext", [p1, D, C, B, A, D, B, O], "OB falls on the parallels CD, AB: the exterior angle ODC equals the "
                "interior and opposite angle DBA")
    x1 = t.step("fig.same_angle", [O, A, B, C], "C is on AO: the angle CAB is the angle OAB")
    x2 = t.step("fig.same_angle", [O, B, A, D], "D is on BO: the angle DBA is the angle OBA")
    y = t.step("ax.trans", [c1, x1], "so the angle OCD equals the angle OAB")
    y = t.step("ax.trans", [y, b1], "which equals the angle OBA")
    y = t.step("ax.trans", [y, x2], "which is the angle DBA")
    y = t.step("ax.trans", [y, c2], "which equals the angle ODC: the angles OCD, ODC are equal")
    eCD = t.step("I.6", [y], "the angles OCD, ODC of the triangle OCD are equal: OC equals OD")
    s1_ = t.step("fig.seg_sum", [O, C, A], "C is on OA: OA is OC, CA together")
    s2_ = t.step("fig.seg_sum", [O, D, B], "D is on OB: OB is OD, DB together")
    w = t.step("ax.trans", [t.step("ax.trans", [s1_, eO], "so OC, CA together equal OB"), s2_],
               "that is, OD, DB together")
    w = t.step("ax.subst", [w, eCD], "OC equals OD", out=seg("C", "O"))
    e2 = t.step("ax.cancel", [w], "take OD from both: CA equals DB")
    # the diagonals and where they cut
    jAD = t.step("g.join", [A, D], "join the diagonal AD")
    jBC = t.step("g.join", [B, C], "join the diagonal BC")
    E = t.step("g.mark", [jAD, jBC, A, D, B, C], "mark E where the diagonals AD, BC cut",
               result=pt("E", *_meet(m["A"], m["D"], m["B"], m["C"])))
    names_ = "ABDCEO"
    fig = _fig(t, names_, ("AB", "OA", "OB", "CD", "AD", "BC"))

    def figure_of(sub):
        return {n: sub.g(n) for n in names_}

    def meet_absurd(sub, S, pAC):
        sub.step("def.I.23", [pAC, S["O"], S["A"], S["C"], S["B"], S["D"]],
                 "but AC and BD produced meet at O, and parallels never meet: impossible")

    def pg_absurd(sub, S, pg):
        pAC = sub.step("def.parallelogram", [pg], "ABDC would be a parallelogram: AC would be parallel to BD",
                       result=P.par("AC", "BD"))
        meet_absurd(sub, S, pAC)

    def p2(sub, s_, args):
        meet_absurd(sub, figure_of(sub), s_)

    def e1(sub, s_, args):
        (p1_,) = args
        S = figure_of(sub)
        k = sub.step("I.33", [s_, p1_, S["A"], S["B"], S["C"], S["D"]],
                     "AB, CD would be equal and parallel: AC, BD, joining their ends towards the same parts, would be parallel")
        meet_absurd(sub, S, pick(k, P.par("AC", "BD")))

    def a1(sub, s_, args):
        (p1_,) = args
        S = figure_of(sub)
        pg_absurd(sub, S, quadrilateral_with_two_sides_parallel_and_two_opposite_angles_equal_is_parallelogram(
            sub, S["A"], S["B"], S["D"], S["C"], p1_, s_, "AB is parallel to DC and the angles at A and D would be equal: "
            "ABDC would be a parallelogram"))

    def a2(sub, s_, args):
        (p1_,) = args
        S = figure_of(sub)
        pg_absurd(sub, S, quadrilateral_with_two_sides_parallel_and_two_opposite_angles_equal_is_parallelogram(
            sub, S["B"], S["A"], S["C"], S["D"], p1_, s_, "BA is parallel to CD and the angles at B and C would be equal: "
            "BACD would be a parallelogram"))

    def d1(sub, s_, args):
        (p1_,) = args
        S = figure_of(sub)
        pg_absurd(sub, S, quadrilateral_with_two_sides_parallel_and_one_diagonal_bisected_is_parallelogram(
            sub, S["A"], S["B"], S["D"], S["C"], S["E"], p1_, s_, "AB is parallel to DC and the diagonal AD would be "
            "bisected at E: ABDC would be a parallelogram"))

    def d2(sub, s_, args):
        (p1_,) = args
        S = figure_of(sub)
        pg_absurd(sub, S, quadrilateral_with_two_sides_parallel_and_one_diagonal_bisected_is_parallelogram(
            sub, S["B"], S["A"], S["C"], S["D"], S["E"], p1_, s_, "BA is parallel to CD and the diagonal BC would be "
            "bisected at E: BACD would be a parallelogram"))

    def s1(sub, s_, args):
        (n_,) = args
        S = figure_of(sub)
        x = equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(
            sub, S["B"], S["C"], S["A"], S["D"], S["E"], s_,
            "the triangles ABD, ACD on AD would be equal, on opposite sides of it: AD would bisect BC at E")
        sub.step("ax.absurd", [x, n_], "but AD does not bisect BC: impossible")

    def s2(sub, s_, args):
        (n_,) = args
        S = figure_of(sub)
        x = equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(
            sub, S["A"], S["D"], S["B"], S["C"], S["E"], s_,
            "the triangles ABC, DBC on BC would be equal, on opposite sides of it: BC would bisect AD at E")
        sub.step("ax.absurd", [x, n_], "but BC does not bisect AD: impossible")

    nots = [_not(t, "p2", fig, [], "", p2), _not(t, "e1", fig, [p1], "", e1), _not(t, "a1", fig, [p1], "", a1),
            _not(t, "a2", fig, [p1], "", a2)]
    nd1 = _not(t, "d1", fig, [p1], "", d1)
    nd2 = _not(t, "d2", fig, [p1], "", d2)
    nots += [nd1, nd2, _not(t, "s1", fig, [nd2], "", s1), _not(t, "s2", fig, [nd1], "", s2)]
    t.goal = [FACT("p1"), FACT("e2")] + [n.value for n in nots]
    return ("isosceles_trapezium_is_no_parallelogram", t)


def _moved(t, names_, lines, p, frm, longer_than):
    """A supposed figure with the point p moved along the straight line from `frm` through it, so that frm-p is half
    as long again as the straight line `longer_than` (two point names): drawn as supposed."""
    f = _fig(t, names_, lines)
    m = t.coords
    f[p] = pt(p, *P.add_at(m[frm], P.sub(m[p], m[frm]), 1.5 * P.dist(m[longer_than[0]], m[longer_than[1]])))
    return f


def _angle_sums_absurd(sub, S, eB, eC):
    """The angles ABC, DCB together make two right angles (eB), and so do the angles ACB, DBC (eC): then the two
    angles at B and C of the triangle ABC and the two of the triangle DBC would make four right angles, though each
    two are less than two right angles (I.17)."""
    l1 = sub.step("I.17", [S["A"], S["B"], S["C"]], "the angles ABC, ACB of the triangle ABC are together less than two right angles")
    l2 = sub.step("I.17", [S["D"], S["B"], S["C"]], "and the angles DBC, DCB of the triangle DBC")
    l = sub.step("ax.add_unequal", [l1, l2], "so the four angles ABC, ACB, DBC, DCB together are less than four right angles")
    s = sub.step("ax.add", [eB, eC], "but the angles ABC, DCB make two right angles, and so do ACB, DBC: the four make four "
                 "right angles", result=eq([ang("A", "B", "C"), ang("B", "C", "D"), ang("A", "C", "B"), ang("C", "B", "D")],
                                           ["R"] * 4))
    sub.step("ax.absurd", [s, l], "the four angles cannot both make and be less than four right angles: impossible")


def _second_meet(m, centre, through, p, q):
    """Where the circle with centre `centre` through the point `through`, which is on the straight line pq, meets
    that line again."""
    c, x = m[centre], m[through]
    d = P.sub(m[q], m[p])
    u = -2 * P.dot(P.sub(x, c), d) / P.dot(d, d)
    return (x[0] + u * d[0], x[1] + u * d[1])


def _bisected_with_equal_sides():
    """AD bisected at E; B any point not on it; BE produced to G with EG equal to EB, so that DG equals AB (I.4); the
    circle with centre D through G meets BG produced again at C: the four-sided figure ABDC with AB equal to CD (e1)
    and AD bisected by BC (d1), so bisected by BC (s2). EC is greater than EB, and the angles ABC, DCB make two
    right angles. Each other condition would make the figure a parallelogram, whose diagonals bisect one another,
    so EB would equal EC; for the angles at A and D (a1) this is so only after the triangles ABC, DCB are compared:
    with AC equal to BD the figure would be a parallelogram, and with them unequal the angles ACB, DBC would make
    two right angles, as ABC, DCB do, which the triangles' angles do not allow."""
    g = {"A": pt("A", 0.15, 0.5), "D": pt("D", 0.85, 0.5), "B": pt("B", 0.399, 0.379)}
    g.update(segs("AD"))
    t = Trace(g)
    A, D, B = t.g("A"), t.g("D"), t.g("B")
    E = t.tool("c.I10", [A, D], "E", "bisect AD at E")
    d1 = pick(E, FACT("d1"))
    jBE = t.step("g.join", [B, E], "join BE")
    ray = t.step("g.produce", [jBE, B, E], "produce BE beyond E")
    G = t.tool("c.I3", [ray, B, E, E, B], "G", "from BE produced cut off EG equal to EB")
    eG = pick(G, eq([seg("E", "G")], [seg("E", "B")]))
    t.step("g.join", [D, G], "join DG")
    v = t.step("I.15", [A, D, B, G, E], "AD and BG cut at E: the vertical angles AEB, DEG are equal")
    k = t.step("I.4", [d1, eG, v], "AE, EB equal DE, EG and contain equal angles: the triangles AEB, DEG are equal in every "
               "respect, so AB equals DG and the angle EBA equals the angle EGD")
    kD = t.step("g.circle", [D, G], "with centre D and distance DG describe a circle")
    m = t.coords
    C = t.step("g.mark", [kD, ray, D, G, B, E], "mark C where the circle meets BG produced again",
               result=pt("C", *_second_meet(m, "D", "G", "B", "E")))
    eDC = t.step("def.circle", [kD, D, G, C], "C is on the circle with centre D: DC equals DG")
    e1 = t.step("ax.trans", [pick(k, eq([seg("A", "B")], [seg("D", "G")])), eDC], "AB and DC both equal DG: AB equals CD")
    R = {"A": A, "B": B, "D": D, "C": C, "E": E, "G": G}
    for x, y in (("A", "B"), ("B", "D"), ("D", "C"), ("C", "A")):
        if not t.drawn(x, y):
            t.step("g.join", [R[x], R[y]], f"join {x}{y}")
    s = t.step("ax.whole_part_seg", [E, G, C], "G lies between E and C: EC is greater than EG")
    gCB = t.step("ax.subst", [s, eG], "and EG equals EB: EC is greater than EB", out=seg("E", "G"))
    s2 = triangles_on_one_base_whose_line_bisects_join_of_vertices_are_equal(
        t, A, D, B, C, E, d1, "BC bisects AD at E: the triangles ABC, DBC on BC are equal, so BC bisects the figure")
    # the angles ABC, DCB make two right angles
    i5 = t.step("I.5", [eDC], "DC equals DG: the angles DCG, DGC at the base are equal")
    r = t.step("I.13", [D, G, E, C], "DG stands on EC at G: the angles DGE, DGC together make two right angles")
    r = t.step("ax.subst", [r, pick(k, eq([ang("A", "B", "E")], [ang("D", "G", "E")]))], "the angle DGE equals the angle EBA",
               out=ang("D", "G", "E"))
    r = t.step("ax.subst", [r, i5], "and the angle DGC the angle DCG", out=ang("D", "G", "C"))
    r = t.step("ax.subst", [r, t.step("fig.same_angle", [C, B, A, E], "E is on BC: the angle EBA is the angle CBA")],
               "so the angles CBA, DCG together make two right angles", out=ang("A", "B", "E"))
    sB = t.step("ax.subst", [r, t.step("fig.same_angle", [B, C, D, G], "G is on CB: the angle DCG is the angle DCB")],
                "that is, the angles ABC, DCB", out=ang("D", "C", "G"))
    names_ = "ABDCEG"
    lines = ("AD", "BC", "AB", "BD", "DC", "CA", "DG")
    fig = _fig(t, names_, lines)

    def figure_of(sub):
        return {n: sub.g(n) for n in names_ if n in sub.points}

    def pg_absurd(sub, S, pg, gt_):
        _, eB = parallelogram_diagonals_bisect_one_another(
            sub, pg, S["A"], S["B"], S["D"], S["C"], S["E"], "the diagonals AD, BC of the parallelogram ABDC bisect one another at E")
        sub.step("ax.absurd", [eB, gt_], "but EC is greater than EB: impossible")

    def p1(sub, s_, args):
        e1_, gt_ = args
        S = figure_of(sub)
        k_ = sub.step("I.33", [e1_, s_, S["A"], S["B"], S["C"], S["D"]],
                      "AB, CD would be equal and parallel: AC, BD, joining their ends towards the same parts, would be parallel")
        pg = sub.step("def.parallelogram_from", [S["A"], S["B"], S["D"], S["C"], s_, pick(k_, P.par("AC", "BD"))],
                      "both pairs of opposite sides of ABDC would be parallel: it would be a parallelogram")
        pg_absurd(sub, S, pg, gt_)

    def p2(sub, s_, args):
        d1_, gt_ = args
        S = figure_of(sub)
        pg_absurd(sub, S, quadrilateral_with_two_sides_parallel_and_one_diagonal_bisected_is_parallelogram(
            sub, S["A"], S["C"], S["D"], S["B"], S["E"], s_, d1_, "AC would be parallel to DB and the diagonal AD is "
            "bisected at E: ACDB would be a parallelogram"), gt_)

    def e2(sub, s_, args):
        e1_, gt_ = args
        S = figure_of(sub)
        pg_absurd(sub, S, quadrilateral_with_opposite_sides_equal_is_parallelogram(
            sub, S["A"], S["B"], S["D"], S["C"], e1_, s_, "AB equals DC and BD would equal CA: ABDC would be a "
            "parallelogram"), gt_)

    def a1(sub, s_, args):
        e1_, sB_, gt_ = args
        S = figure_of(sub)
        four = "ABDC"

        def equal(sub2, s2_, args2):
            e1__, gt__ = args2
            S2 = {n: sub2.g(n) for n in names_}
            pg_absurd(sub2, S2, quadrilateral_with_opposite_sides_equal_is_parallelogram(
                sub2, S2["A"], S2["B"], S2["D"], S2["C"], e1__, s2_, "AB equals DC and BD would equal CA: ABDC would be a "
                "parallelogram"), gt__)

        def unequal(first):
            def go(sub2, s2_, args2):
                e1__, a1__, sB__ = args2
                S2 = {n: sub2.g(n) for n in four}
                k2 = sub2.step("ax.common", [S2["B"], S2["C"]], "BC is common to the triangles ABC, DCB")
                if first == "A":
                    # AC the less: the triangles ABC, DCB
                    sC = two_sides_and_angle_opposite_one_equal_with_third_sides_unequal_make_other_opposite_angles_two_right_angles(
                        sub2, S2["A"], S2["B"], S2["C"], S2["D"], S2["C"], S2["B"], e1__, k2, a1__, s2_,
                        "AB, BC equal DC, CB and the angles BAC, CDB opposite BC are equal, but DB is greater than AC: "
                        "the angles ACB, DBC together make two right angles")
                else:
                    sC = two_sides_and_angle_opposite_one_equal_with_third_sides_unequal_make_other_opposite_angles_two_right_angles(
                        sub2, S2["D"], S2["C"], S2["B"], S2["A"], S2["B"], S2["C"], e1__, k2, a1__, s2_,
                        "DC, CB equal AB, BC and the angles CDB, BAC opposite BC are equal, but AC is greater than DB: "
                        "the angles DBC, ACB together make two right angles")
                _angle_sums_absurd(sub2, S2, sB__, sC)
            return go
        sides = ("AB", "BD", "DC", "CA", "AD", "BC")
        n1 = sub.suppose(FACT("e2"), _fig(t, names_, lines), [e1_, gt_], "suppose AC equalled BD", equal)
        n2 = sub.suppose(gt([seg("B", "D")], [seg("A", "C")]), _moved(t, four, sides, "B", "D", "AC"), [e1_, s_, sB_],
                         "suppose BD were greater than AC", unequal("A"))
        n3 = sub.suppose(gt([seg("A", "C")], [seg("B", "D")]), _moved(t, four, sides, "C", "A", "BD"), [e1_, s_, sB_],
                         "suppose AC were greater than BD", unequal("D"))
        x = sub.step("ax.trichotomy", [n1, n2], "AC is neither equal to BD nor less than it: it is greater")
        sub.step("ax.absurd", [x, n3], "but AC is not greater than BD: impossible")

    def a2(sub, s_, args):
        d1_, gt_ = args
        S = figure_of(sub)
        eB = diagonal_joining_equal_opposite_angles_bisecting_other_is_bisected_by_it(
            sub, S["B"], S["D"], S["C"], S["A"], S["E"], s_, d1_,
            "the angles at B and C would be equal, and BC bisects AD at E: AD would bisect BC at E")
        sub.step("ax.absurd", [eB, gt_], "but EC is greater than EB: impossible")

    def d2(sub, s_, args):
        (gt_,) = args
        sub.step("ax.absurd", [s_, gt_], "but EC is greater than EB: impossible")

    def s1(sub, s_, args):
        (gt_,) = args
        S = figure_of(sub)
        eB = equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(
            sub, S["B"], S["C"], S["A"], S["D"], S["E"], s_,
            "the triangles ABD, ACD on AD would be equal, on opposite sides of it: AD would bisect BC at E")
        sub.step("ax.absurd", [eB, gt_], "but EC is greater than EB: impossible")

    nots = [_not(t, "p1", fig, [e1, gCB], "", p1), _not(t, "p2", fig, [d1, gCB], "", p2),
            _not(t, "e2", fig, [e1, gCB], "", e2), _not(t, "a1", fig, [e1, sB, gCB], "", a1),
            _not(t, "a2", fig, [d1, gCB], "", a2), _not(t, "d2", fig, [gCB], "", d2), _not(t, "s1", fig, [gCB], "", s1)]
    t.goal = [FACT("d1"), FACT("e1"), FACT("s2")] + [n.value for n in nots]
    return ("bisected_diagonal_with_equal_opposite_sides_is_no_parallelogram", t)


def _equal_side_and_angle():
    """A triangle ABC, with the circle with centre B through C meeting CA again at X between A and C. On CB at C the
    angle BCD is made equal to the angle ABX, on the side of CB away from A, and CD equal to AB: the triangles DCB,
    ABX are equal (I.4), so AB equals CD (e1), the angle at D equals the angle at A (a1), and DB equals AX, less
    than AC. The angles ACB, DBC make two right angles. Each other condition would make AC equal BD, or BC bisect
    AD; and with AD bisected at E the triangles EDC, EAB have two sides and the angles at E equal, so with EB, EC
    unequal the angles ABC, DCB would make two right angles, as ACB, DBC do, which the triangles' angles do not
    allow."""
    g = {"A": pt("A", 0.12, 0.78), "B": pt("B", 0.42, 0.25), "C": pt("C", 0.62, 0.62)}
    g.update(segs("AB", "BC", "CA"))
    t = Trace(g)
    A, B, C = t.g("A"), t.g("B"), t.g("C")
    m = t.coords
    kB = t.step("g.circle", [B, C], "with centre B and distance BC describe a circle")
    X = t.step("g.mark", [kB, t.g("sCA"), B, C, C, A], "mark X where the circle meets CA again",
               result=pt("X", *_second_meet(m, "B", "C", "C", "A")))
    eX = t.step("def.circle", [kB, B, C, X], "X is on the circle with centre B: BX equals BC")
    t.step("g.join", [B, X], "join BX")
    # D, where the construction will put it: the triangle ABX turned so that B falls on C and X on B
    b, c, x = m["B"], m["C"], m["X"]
    u, w = P.sub(x, b), P.sub(b, c)
    cs, sn = P.dot(u, w) / P.dot(u, u), (u[0] * w[1] - u[1] * w[0]) / P.dot(u, u)
    v = P.sub(m["A"], b)
    d_at = (c[0] + cs * v[0] - sn * v[1], c[1] + sn * v[0] + cs * v[1])
    H = free_point(t, "c.I23", [C, B, A, B, X], "H", "on CB at C construct the angle HCB equal to the angle ABX, on the "
                   "side of CB away from A", avoid=[d_at])
    eH = pick(H, eq([ang("H", "C", "B")], [ang("A", "B", "X")]))
    jCH = t.step("g.join", [C, H], "join CH")
    Q = t.tool("c.I2", [C, A, B], "P", "at C place CP equal to AB")
    kC = t.step("g.circle", [C, Q], "with centre C and distance CP describe a circle")
    D = t.step("g.mark", [kC, jCH, C, Q, C, H], "mark D where the circle meets CH", result=pt("D", *d_at))
    eD = t.step("def.circle", [kC, C, Q, D], "D is on the circle with centre C: CD equals CP")
    e1 = t.step("ax.trans", [pick(Q, eq([seg("C", "P")], [seg("A", "B")])), eD], "CP equals AB: AB equals CD")
    R = {"A": A, "B": B, "C": C, "D": D, "X": X}
    t.step("g.join", [B, D], "join BD")
    aC = t.step("ax.trans", [t.step("fig.same_angle", [H, C, B, D], "D is on CH: the angle DCB is the angle HCB"), eH],
                "so the angle DCB equals the angle ABX")
    k = t.step("I.4", [e1, eX, aC], "DC, CB equal AB, BX and contain equal angles: the triangles DCB, ABX are equal in every "
               "respect, so DB equals AX, the angle CDB equals the angle BAX and the angle CBD the angle BXA")
    a1 = t.step("ax.trans", [t.step("fig.same_angle", [C, A, B, X], "X is on AC: the angle BAX is the angle BAC"),
                             pick(k, eq([ang("C", "D", "B")], [ang("B", "A", "X")]))],
                "so the angles CAB, BDC at A and D are equal")
    s = t.step("ax.whole_part_seg", [A, X, C], "X lies between A and C: AC is greater than AX")
    gAC = t.step("ax.subst", [s, pick(k, eq([seg("D", "B")], [seg("A", "X")]))], "and AX equals BD: AC is greater than BD",
                 out=seg("A", "X"))
    # the angles ACB, DBC make two right angles
    i5 = t.step("I.5", [eX], "BX equals BC: the angles BXC, BCX at the base are equal")
    r = t.step("I.13", [B, X, A, C], "BX stands on AC at X: the angles BXA, BXC together make two right angles")
    r = t.step("ax.subst", [r, pick(k, eq([ang("C", "B", "D")], [ang("B", "X", "A")]))], "the angle BXA equals the angle CBD",
               out=ang("B", "X", "A"))
    r = t.step("ax.subst", [r, i5], "and the angle BXC the angle BCX", out=ang("B", "X", "C"))
    sC = t.step("ax.subst", [r, t.step("fig.same_angle", [A, C, B, X], "X is on CA: the angle BCX is the angle BCA")],
                "so the angles ACB, DBC together make two right angles", out=ang("B", "C", "X"))
    # the diagonals and where they cut
    jAD = t.step("g.join", [A, D], "join the diagonal AD")
    E = t.step("g.mark", [jAD, t.g("sBC"), A, D, B, C], "mark E where the diagonals AD, BC cut",
               result=pt("E", *_meet(m["A"], m["D"], m["B"], m["C"])))
    names_ = "ABDCE"
    lines = ("AB", "BD", "DC", "CA", "AD", "BC")
    fig = _fig(t, names_, lines)

    def figure_of(sub):
        return {n: sub.g(n) for n in names_}

    def p1(sub, s_, args):
        e1_, gt_ = args
        S = figure_of(sub)
        k_ = sub.step("I.33", [e1_, s_, S["A"], S["B"], S["C"], S["D"]],
                      "AB, CD would be equal and parallel: AC, BD, joining their ends towards the same parts, would be equal")
        sub.step("ax.absurd", [pick(k_, FACT("e2")), gt_], "but AC is greater than BD: impossible")

    def pg_absurd(sub, pg, four, gt_):
        k_ = sub.step("I.34", [pg], f"the opposite sides of the parallelogram {four} would be equal: AC would equal BD")
        sub.step("ax.absurd", [pick(k_, FACT("e2")), gt_], "but AC is greater than BD: impossible")

    def p2(sub, s_, args):
        a1_, gt_ = args
        S = figure_of(sub)
        pg_absurd(sub, quadrilateral_with_two_sides_parallel_and_two_opposite_angles_equal_is_parallelogram(
            sub, S["A"], S["C"], S["D"], S["B"], s_, a1_, "AC would be parallel to DB, and the angles at A and D are equal: "
            "ACDB would be a parallelogram"), "ACDB", gt_)

    def e2(sub, s_, args):
        (gt_,) = args
        sub.step("ax.absurd", [s_, gt_], "but AC is greater than BD: impossible")

    def a2(sub, s_, args):
        a1_, gt_ = args
        S = figure_of(sub)
        pg_absurd(sub, quadrilateral_with_opposite_angles_equal_is_parallelogram(
            sub, S["A"], S["B"], S["D"], S["C"], a1_, s_, "the angles at A and D are equal, and those at B and C would be: "
            "ABDC would be a parallelogram"), "ABDC", gt_)

    def d1(sub, s_, args):
        e1_, sC_, gt_ = args
        S = figure_of(sub)
        v_ = sub.step("I.15", [S["A"], S["D"], S["B"], S["C"], S["E"]],
                      "AD and BC cut at E: the vertical angles AEB, DEC are equal")

        def equal(sub2, s2_, args2):
            d1__, gt__ = args2
            S2 = figure_of(sub2)
            pg_absurd(sub2, quadrilateral_with_bisecting_diagonals_is_parallelogram(
                sub2, S2["A"], S2["B"], S2["D"], S2["C"], S2["E"], d1__, s2_, "AE would equal ED and BE equal EC: the "
                "diagonals of ABDC would bisect one another, so it would be a parallelogram"), "ABDC", gt__)

        def unequal(first):
            def go(sub2, s2_, args2):
                d1__, e1__, v__, sC__ = args2
                S2 = figure_of(sub2)
                if first == "C":
                    # EC the less: the triangles EDC, EAB
                    sB = two_sides_and_angle_opposite_one_equal_with_third_sides_unequal_make_other_opposite_angles_two_right_angles(
                        sub2, S2["E"], S2["D"], S2["C"], S2["E"], S2["A"], S2["B"], d1__, e1__, v__, s2_,
                        "ED, DC would equal EA, AB, and the angles DEC, AEB opposite DC, AB are equal, but EB would be "
                        "greater than EC: the angles ECD, EBA would together make two right angles")
                else:
                    sB = two_sides_and_angle_opposite_one_equal_with_third_sides_unequal_make_other_opposite_angles_two_right_angles(
                        sub2, S2["E"], S2["A"], S2["B"], S2["E"], S2["D"], S2["C"], d1__, e1__, v__, s2_,
                        "EA, AB would equal ED, DC, and the angles AEB, DEC opposite AB, DC are equal, but EC would be "
                        "greater than EB: the angles EBA, ECD would together make two right angles")
                sB = sub2.step("ax.subst", [sB, sub2.step("fig.same_angle", [S2["C"], S2["B"], S2["A"], S2["E"]],
                                                         "E is on BC: the angle EBA is the angle CBA")],
                               "so the angles CBA, ECD would together make two right angles", out=ang("A", "B", "E"))
                sB = sub2.step("ax.subst", [sB, sub2.step("fig.same_angle", [S2["B"], S2["C"], S2["D"], S2["E"]],
                                                         "E is on CB: the angle ECD is the angle BCD")],
                               "that is, the angles ABC, DCB", out=ang("D", "C", "E"))
                _angle_sums_absurd(sub2, S2, sB, sC__)
            return go
        n1 = sub.suppose(FACT("d2"), _fig(t, names_, lines), [s_, gt_], "suppose BE equalled EC", equal)
        n2 = sub.suppose(gt([seg("E", "B")], [seg("E", "C")]), _moved(t, names_, lines, "B", "E", "EC"),
                         [s_, e1_, v_, sC_], "suppose EB were greater than EC", unequal("C"))
        n3 = sub.suppose(gt([seg("E", "C")], [seg("E", "B")]), _moved(t, names_, lines, "C", "E", "EB"),
                         [s_, e1_, v_, sC_], "suppose EC were greater than EB", unequal("B"))
        y = sub.step("ax.trichotomy", [n1, n2], "BE is neither equal to EC nor greater than it: it is less")
        sub.step("ax.absurd", [y, n3], "but EC is not greater than EB: impossible")

    nd1 = _not(t, "d1", fig, [e1, sC, gAC], "", d1)

    def d2(sub, s_, args):
        a1_, n_ = args
        S = figure_of(sub)
        x_ = diagonal_joining_equal_opposite_angles_bisecting_other_is_bisected_by_it(
            sub, S["A"], S["B"], S["D"], S["C"], S["E"], a1_, s_,
            "the angles at A and D are equal, and AD would bisect BC at E: BC would bisect AD at E")
        sub.step("ax.absurd", [x_, n_], "but BC does not bisect AD: impossible")

    def s1(sub, s_, args):
        a1_, n_ = args
        S = figure_of(sub)
        x_ = equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(
            sub, S["B"], S["C"], S["A"], S["D"], S["E"], s_,
            "the triangles ABD, ACD on AD would be equal, on opposite sides of it: AD would bisect BC at E")
        x_ = diagonal_joining_equal_opposite_angles_bisecting_other_is_bisected_by_it(
            sub, S["A"], S["B"], S["D"], S["C"], S["E"], a1_, x_,
            "the angles at A and D are equal, and AD would bisect BC at E: BC would bisect AD at E")
        sub.step("ax.absurd", [x_, n_], "but BC does not bisect AD: impossible")

    def s2(sub, s_, args):
        (n_,) = args
        S = figure_of(sub)
        x_ = equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(
            sub, S["A"], S["D"], S["B"], S["C"], S["E"], s_,
            "the triangles ABC, DBC on BC would be equal, on opposite sides of it: BC would bisect AD at E")
        sub.step("ax.absurd", [x_, n_], "but BC does not bisect AD: impossible")

    nots = [_not(t, "p1", fig, [e1, gAC], "", p1), _not(t, "p2", fig, [a1, gAC], "", p2), _not(t, "e2", fig, [gAC], "", e2),
            _not(t, "a2", fig, [a1, gAC], "", a2), nd1, _not(t, "d2", fig, [a1, nd1], "", d2),
            _not(t, "s1", fig, [a1, nd1], "", s1), _not(t, "s2", fig, [nd1], "", s2)]
    t.goal = [FACT("e1"), FACT("a1")] + [n.value for n in nots]
    return ("equal_sides_and_angles_at_one_diagonal_without_parallelogram", t)


def solve():
    traces, first = [], None
    for pair, method, reach in PG:
        g, tr = _pg_trace(pair, method, reach)
        first = first or g
        traces.append(tr)
    for pair in PARTNER:
        for conf in ("convex", "reentrant"):
            traces.append(_partner_trace(pair, conf)[1])
    traces.append(_kite())
    traces.append(_trapezium())
    traces.append(_bisected_with_equal_sides())
    traces.append(_equal_side_and_angle())
    return first, traces
