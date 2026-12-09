KIND = "relation"


def _tangent_meet(c, r, a1, a2):
    """Where the tangents at the angles a1, a2 (degrees) of the circle (centre c, radius r) meet."""
    h = math.radians((a2 - a1) / 2)
    m = math.radians((a1 + a2) / 2)
    d = r / math.cos(h)
    return (c[0] + d * math.cos(m), c[1] + d * math.sin(m))


def solve():
    # The item states two hypotheses, so two traces, each on its own figure. (1) The number of sides odd: an
    # equilateral figure of five sides described about a circle is equiangular. (2) Not otherwise: an equilateral
    # figure of four sides described about a circle that is not equiangular (a rhombus that is not a square).
    # Configurations: each side of a figure described about a circle touches it at a point within the side (IV Def. 4),
    # so the figure has no re-entrant angle and the centre lies within every angle; the equilateral five-sided figure
    # is forced (the regular one), so neither trace has another configuration. One figure has one number of sides:
    # the first trace is the five-sided case and the second the four-sided one.
    g1, t1 = odd()
    g2, t2 = even()
    t2.goal = g2["goal"]
    return g1, [("tangents_from_the_corners", t1), ("rhombus_about_a_circle", t2)]


def odd():
    # an equilateral five-sided figure ABCDE described about the circle with centre O drawn through F, its sides
    # AB, BC, CD, DE, EA touching the circle at F, G, H, K, L. The figure is forced: an equilateral figure of five
    # sides about a circle is the regular one, so the contacts are 72 degrees apart.
    O0, r = (0.50, 0.50), 0.25
    th = {"F": 270.0, "G": 342.0, "H": 54.0, "K": 126.0, "L": 198.0}
    pol = lambda d: (O0[0] + r * math.cos(math.radians(d)), O0[1] + r * math.sin(math.radians(d)))
    k = {"circle": ["O", "F"]}
    corners = {"A": ("L", "F"), "B": ("F", "G"), "C": ("G", "H"), "D": ("H", "K"), "E": ("K", "L")}
    g = {"O": pt("O", *O0)}
    for c_, (x, y) in corners.items():
        a1, a2 = th[x], th[y]
        if a2 < a1:
            a2 += 360.0
        g[c_] = pt(c_, *_tangent_meet(O0, r, a1, a2))
    for x in "FGHKL":
        g[x] = dict(pt(x, *pol(th[x])), on=[k]) if x != "F" else pt(x, *pol(th[x]))
    g.update(segs("AB", "BC", "CD", "DE", "EA"))
    g.update(k=k, l1=P.line_fact("A", "F", "B"), l2=P.line_fact("B", "G", "C"), l3=P.line_fact("C", "H", "D"),
             l4=P.line_fact("D", "K", "E"), l5=P.line_fact("E", "L", "A"),
             t1=["touch", "OF", "FA"], t2=["touch", "OF", "GB"], t3=["touch", "OF", "HC"], t4=["touch", "OF", "KD"],
             t5=["touch", "OF", "LE"],
             h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([seg("B", "C")], [seg("C", "D")]),
             h3=eq([seg("C", "D")], [seg("D", "E")]), h4=eq([seg("D", "E")], [seg("E", "A")]),
             goal=[eq([ang("E", "A", "B")], [ang("A", "B", "C")]), eq([ang("A", "B", "C")], [ang("B", "C", "D")]),
                   eq([ang("B", "C", "D")], [ang("C", "D", "E")]), eq([ang("C", "D", "E")], [ang("D", "E", "A")])])
    t, pts = setup(g, *"OABCDEFGHKL")
    R_ = dict(zip("OABCDEFGHKL", pts))
    O = R_["O"]
    kk = t.g("k")
    # sides in order: (contact, first corner, second corner, touching given, side given)
    sides = [("F", "A", "B", "t1"), ("G", "B", "C", "t2"), ("H", "C", "D", "t3"), ("K", "D", "E", "t4"),
             ("L", "E", "A", "t5")]
    # the radii to the points of contact
    rad = {}
    for x in "GHKL":
        rad[x] = t.step("def.circle", [kk, O, R_["F"], R_[x]], f"{x} is on the circle with centre O through F, so O{x} equals OF")
    # each radius to a point of contact is at right angles to the side there
    right = {}
    for x, u, v, tg in sides:
        tu = g[tg][2][1]
        right[(x, tu)] = tangent_at_right_angles_to_radius(t, kk, O, R_["F"], R_[x], R_[tu], R_[tu], t.g(tg),
                                          f"{u}{v} touches the circle at {x}: O{x} is at right angles to {u}{v}", radius=rad.get(x))
        ov = v if tu == u else u
        right[(x, ov)] = _right_transfer(t, R_, x, tu, "O", ov, "O", right[(x, tu)])

    # the two tangents from each corner are equal
    tang = {}
    prev = {"A": "L", "B": "F", "C": "G", "D": "H", "E": "K"}
    nxt = {"A": "F", "B": "G", "C": "H", "D": "K", "E": "L"}
    rr = {}
    for c_ in "ABCDE":
        x, y = prev[c_], nxt[c_]
        t.step("g.join", [O, R_[c_]], f"join O{c_}")
        if x == "F":
            e = rad[y]
        elif y == "F":
            e = rad[x]
        else:
            e = t.step("ax.trans", [rad[x], rad[y]], f"O{x} and O{y} both equal OF, so they are equal")
        rr[c_] = e
        tang[c_] = right_triangles_hypotenuse_and_side(t, right[(x, c_)], right[(y, c_)], None, e,
                                      f"the triangles O{x}{c_}, O{y}{c_} are right-angled at {x} and {y}, with the hypotenuse O{c_} common and O{x} equal to O{y}: so {c_}{x} equals {c_}{y}, the two tangents from {c_}")
    # each side is the two tangents from its ends
    split = {}
    for x, u, v, _ in sides:
        split[u + v] = t.step("fig.seg_sum", [R_[u], R_[x], R_[v]], f"{x} is on {u}{v}: {u}{v} is {u}{x} and {x}{v} together")
    # from each two equal sides that meet at a corner: the tangents from the far ends are equal
    far = {}
    order = "ABCDE"
    hs = ["h1", "h2", "h3", "h4"]
    for i in range(5):
        u, v, w = order[i], order[(i + 1) % 5], order[(i + 2) % 5]
        x, y = nxt[u], nxt[v]          # the contacts on uv and on vw
        if i < 4:
            f = t.g(hs[i])
            note = f"{u}{v} equals {v}{w}"
        else:
            # EA equals AB: from the given equalities in turn
            f = t.step("ax.trans", [t.g("h1"), t.g("h2")], "AB equals BC and BC equals CD, so AB equals CD")
            f = t.step("ax.trans", [f, t.g("h3")], "and CD equals DE, so AB equals DE")
            f = t.step("ax.trans", [f, t.g("h4")], "and DE equals EA, so AB equals EA")
            note = "EA equals AB"
        s = t.step("ax.subst", [f, split[u + v]], f"{note}, and {u}{v} is {u}{x} and {x}{v} together", out=seg(u, v))
        s = t.step("ax.subst", [s, split[v + w]], f"{v}{w} is {v}{y} and {y}{w} together", out=seg(v, w))
        s = t.step("ax.subst", [s, tang[v]], f"{x}{v} equals {v}{y}, the two tangents from {v}", out=seg(x, v))
        far[(u, w)] = t.step("ax.cancel", [s], f"take away {v}{y} from both: {u}{x} equals {y}{w}")
    # going round the corners two at a time (there are five, an odd number, so the round passes every corner):
    # every tangent equals AF
    eCH = t.step("ax.trans", [far[("A", "C")], tang["C"]], "AF equals GC, and GC equals CH, the two tangents from C: so AF equals CH")
    eKE = t.step("ax.trans", [eCH, far[("C", "E")]], "CH equals KE: so AF equals KE")
    eEL = t.step("ax.trans", [eKE, tang["E"]], "KE equals EL, the two tangents from E: so AF equals EL")
    eFB = t.step("ax.trans", [eEL, far[("E", "B")]], "EL equals FB: so AF equals FB")
    eBG = t.step("ax.trans", [eFB, tang["B"]], "FB equals BG, the two tangents from B: so AF equals BG")
    eHD = t.step("ax.trans", [eBG, far[("B", "D")]], "BG equals HD: so AF equals HD")
    eDK = t.step("ax.trans", [eHD, tang["D"]], "HD equals DK, the two tangents from D: so AF equals DK")
    # so the two tangents on each side are equal
    half = {"F": eFB,
            "G": t.step("ax.trans", [eBG, far[("A", "C")]], "AF equals BG and AF equals GC: so BG equals GC"),
            "H": t.step("ax.trans", [eCH, eHD], "AF equals CH and AF equals HD: so CH equals HD"),
            "K": t.step("ax.trans", [eDK, eKE], "AF equals DK and AF equals KE: so DK equals KE"),
            "L": t.step("ax.trans", [eEL, tang["A"]], "AF equals EL and AF equals AL: so EL equals LA")}
    # the ten right-angled triangles about the centre have their vertices' angles equal
    def right_eq(a, b, note):
        return t.step("ax.trans", [right[a], right[b]], note)
    vang = {}
    for x, u, v, _ in sides:
        rx = rad.get(x)
        com = t.step("ax.common", [O, R_[x]], f"O{x} is common to the triangles O{x}{u}, O{x}{v}")
        ra = right_eq((x, u), (x, v), f"the angles O{x}{u}, O{x}{v} are both right, so they are equal")
        s = t.step("I.4", [half[x], com, ra],
                   f"{u}{x}, {x}O equal {v}{x}, {x}O and contain equal angles: so the angle O{u}{x} equals the angle O{v}{x}")
        vang[x] = pick(s, eq([ang("O", u, x)], [ang("O", v, x)]) if eq([ang("O", u, x)], [ang("O", v, x)]) in P.facts_of(s.value)
                       else eq([ang("O", v, x)], [ang("O", u, x)]))
    for c_ in "ABCDE":
        x, y = prev[c_], nxt[c_]
        ra = right_eq((x, c_), (y, c_), f"the angles O{x}{c_}, O{y}{c_} are both right, so they are equal")
        s = t.step("I.4", [tang[c_], rr[c_], ra],
                   f"{c_}{x}, {x}O equal {c_}{y}, {y}O and contain equal angles: so the angle O{c_}{x} equals the angle O{c_}{y}")
        vang[c_] = pick(s, eq([ang("O", c_, x)], [ang("O", c_, y)]))
    # each angle of the figure is the two angles its corner makes with OF.., which are all equal
    pc = {"A": "E", "B": "A", "C": "B", "D": "C", "E": "D"}
    nc = {"A": "B", "B": "C", "C": "D", "D": "E", "E": "A"}

    def whole(c_):
        """The angle at the corner c_ as its two parts about O, each read at the points of contact."""
        p_, n_, x, y = pc[c_], nc[c_], prev[c_], nxt[c_]
        s = t.step("fig.ang_sum", [R_[p_], R_[c_], R_[n_], O], f"O is within the angle {p_}{c_}{n_}: it is the angles {p_}{c_}O, O{c_}{n_} together")
        a = t.step("fig.same_angle", [R_[p_], R_[c_], O, R_[x]], f"{x} is on {c_}{p_}: the angle {p_}{c_}O is the angle {x}{c_}O")
        s = t.step("ax.subst", [s, a], f"so the angle {p_}{c_}{n_} is the angles {x}{c_}O, O{c_}{n_} together", out=ang(p_, c_, "O"))
        a = t.step("fig.same_angle", [R_[n_], R_[c_], O, R_[y]], f"{y} is on {c_}{n_}: the angle O{c_}{n_} is the angle O{c_}{y}")
        return t.step("ax.subst", [s, a], f"so the angle {p_}{c_}{n_} is the angles {x}{c_}O, O{c_}{y} together", out=ang(n_, c_, "O"))

    W = {c_: whole(c_) for c_ in "ABCDE"}
    for c_ in "ABCD":
        d_ = nc[c_]
        x, y = prev[c_], nxt[c_]          # y is the contact on the side c_d_
        z = nxt[d_]
        s = t.step("ax.subst", [W[c_], vang[c_]], f"the angle O{c_}{x} equals the angle O{c_}{y}: so the angle at {c_} is twice the angle O{c_}{y}",
                   out=ang("O", c_, x))
        s = t.step("ax.subst", [s, vang[y]], f"the angle O{c_}{y} equals the angle O{d_}{y}", out=ang("O", c_, y))
        s = t.step("ax.subst", [s, vang[y]], f"so the angle at {c_} is twice the angle O{d_}{y}", out=ang("O", c_, y))
        u = t.step("ax.subst", [W[d_], vang[d_]], f"the angle O{d_}{z} equals the angle O{d_}{y}: so the angle at {d_} is twice the angle O{d_}{y}",
                   out=ang("O", d_, z))
        t.step("ax.trans", [s, u], f"so the angles at {c_} and {d_} are equal")
    return g, t


def even():
    """Not otherwise: on a given straight line BD the equilateral triangles ABD, CBD, on either side of it, make the
    four-sided figure ABCD with its four sides equal. The perpendiculars from O, the middle of BD, on its sides are
    equal, so the circle about O through the foot F on AB touches every side and ABCD is described about it; yet its
    angle at B is greater than its angle at A."""
    g = {"B": pt("B", 0.30, 0.50), "D": pt("D", 0.70, 0.50)}
    g.update(segs("BD"))
    g["goal"] = [["about_circle", P.fig_name("q", "ABCD"), "OF"],
                 eq([seg("A", "B")], [seg("B", "C")]), eq([seg("B", "C")], [seg("C", "D")]),
                 eq([seg("C", "D")], [seg("D", "A")]), gt([ang("A", "B", "C")], [ang("D", "A", "B")])]
    t, (B, D) = setup(g, "B", "D")
    # the four-sided figure
    A = t.tool("c.I1", [B, D], "A", "on BD describe the equilateral triangle ABD")
    C = t.tool("c.I1", [D, B], "C", "on BD, on the other side of it, describe the equilateral triangle CBD")
    eBA, eDA = pick(A, eq([seg("B", "A")], [seg("B", "D")])), pick(A, eq([seg("D", "A")], [seg("B", "D")]))
    eDC, eBC = pick(C, eq([seg("D", "C")], [seg("B", "D")])), pick(C, eq([seg("B", "C")], [seg("B", "D")]))
    side = {u + v: t.step("g.join", [t.points[u], t.points[v]], f"join {u}{v}") for u, v in ("AB", "BC", "CD", "DA")}
    # its four sides are equal
    s1 = t.step("ax.trans", [eBA, eBC], "BA and BC both equal BD, so AB equals BC")
    s2 = t.step("ax.trans", [eBC, eDC], "BC and CD both equal BD, so BC equals CD")
    s3 = t.step("ax.trans", [eDC, eDA], "CD and DA both equal BD, so CD equals DA")
    # the perpendiculars from the middle of BD on the sides: (foot, the corner on BD, the other corner, the side)
    perps = (("F", "B", "A", "AB"), ("G", "B", "C", "BC"), ("H", "D", "C", "CD"), ("K", "D", "A", "DA"))
    O = t.tool("c.I10", [B, D], "O", "bisect BD at O")
    eBO = pick(O, P.facts_of(O.value)[0])
    feet = {}
    for x, u, v, _ in perps:
        feet[x] = t.tool("c.I12", [O, t.points[u], t.points[v]], x, f"from O draw O{x} perpendicular to {u}{v}")
        t.step("g.join", [O, feet[x]], f"join O{x}")
    F, G, H, K = (feet[x] for x in "FGHK")
    R_ = t.points
    rt = {x: pick(feet[x], P.facts_of(feet[x].value)[0]) for x in "FGHK"}     # the angle OxB, or OxD, is right
    # the angles the sides make with BD at B, and at D, are equal
    cBD = t.step("ax.common", [B, D], "BD is common to the triangles ABD, CBD")
    aB = t.step("I.8", [s1, cBD, s3], "BA, BD equal BC, BD and the base AD equals the base CD: the angles ABD and CBD are equal")
    eAD = t.step("ax.trans", [eBA, eDA], "BA and DA both equal BD, so AB equals AD")
    aA = t.step("I.5", [eAD], "AB equals AD, so the angles ABD and ADB at the base are equal")
    aC = t.step("I.5", [s2], "CB equals CD, so the angles CBD and CDB at the base are equal")

    def other(V):
        return "D" if V == "B" else "B"

    def at_o(x, V, a):
        """The angle aV(other end of BD) is the angle xVO: x is on Va and O on BD."""
        b = other(V)
        u = t.step("fig.same_angle", [R_[a], R_[V], R_[b], R_[x]], f"{x} is on {V}{a}, so the angle {x}{V}{b} is the angle {a}{V}{b}")
        w = t.step("fig.same_angle", [R_[b], R_[V], R_[x], O], f"O is on {V}{b}, so the angle {x}{V}O is the angle {x}{V}{b}")
        return t.step("ax.trans", [u, w], f"so the angle {a}{V}{b} is the angle {x}{V}O")

    cor = {x: at_o(x, u, v) for x, u, v, _ in perps}

    def at_feet(e, x, V, a, y, W, c):
        """e: the angle aV(other) equals the angle cW(other); restated as the angle xVO equals the angle yWO."""
        e = t.step("ax.subst", [e, cor[x]], f"put the angle {x}{V}O for the angle {a}{V}{other(V)}", out=ang(a, V, other(V)))
        return t.step("ax.subst", [e, cor[y]], f"and the angle {y}{W}O for the angle {c}{W}{other(W)}: "
                      f"so the angle {x}{V}O equals the angle {y}{W}O", out=ang(c, W, other(W)))

    def right_eq(x, V, y, W):
        return t.step("ax.trans", [rt[x], rt[y]], f"the angles O{x}{V} and O{y}{W} are both right, so they are equal")

    # OF equals OG: the triangles OBF, OBG
    e, r = at_feet(aB, "F", "B", "A", "G", "B", "C"), right_eq("F", "B", "G", "B")
    cOB = t.step("ax.common", [O, B], "OB is common to the triangles OBF, OBG")
    k1 = t.step("I.26", [e, r, cOB, O, B, F, O, B, G],
                "two angles of the triangle OBF equal two angles of OBG, and the side OB opposite the right angles is common: OF equals OG")
    # OF equals OK: the triangles OBF, ODK
    e, r = at_feet(aA, "F", "B", "A", "K", "D", "A"), right_eq("F", "B", "K", "D")
    k2 = t.step("I.26", [e, r, eBO, O, B, F, O, D, K],
                "two angles of the triangle OBF equal two angles of ODK, and the sides OB, OD opposite the right angles are equal: OF equals OK")
    # OG equals OH: the triangles OBG, ODH
    e, r = at_feet(aC, "G", "B", "C", "H", "D", "C"), right_eq("G", "B", "H", "D")
    k3 = t.step("I.26", [e, r, eBO, O, B, G, O, D, H],
                "two angles of the triangle OBG equal two angles of ODH, and the sides OB, OD opposite the right angles are equal: OG equals OH")
    rad = {"G": pick(k1, eq([seg("F", "O")], [seg("G", "O")])), "K": pick(k2, eq([seg("F", "O")], [seg("K", "O")]))}
    rad["H"] = t.step("ax.trans", [rad["G"], pick(k3, eq([seg("G", "O")], [seg("H", "O")]))], "OG equals OF and OG equals OH: so OH equals OF")
    # the circle about O through F passes through G, H, K, and every side touches it
    k = t.step("g.circle", [O, F], "with centre O and distance OF describe a circle")
    on = {x: t.step("def.circle", [k, O, F, R_[x], rad[x]], f"O{x} equals OF, the radius: {x} is on the circle") for x in "GHK"}
    tch = {x: line_at_right_angles_to_radius_at_its_end_touches(
        t, k, O, F, R_[x], R_[u], side[s_], rt[x], u, 0.5, rad.get(x), on.get(x),
        f"{s_} is at right angles to the radius O{x} at its end {x}: it touches the circle at {x}") for x, u, _, s_ in perps}
    t.step("def.IV.4", [A, B, C, D, F, G, H, K, tch["F"], tch["G"], tch["H"], tch["K"]],
           "each side of ABCD touches the circle: ABCD is described about the circle")
    # yet it is not equiangular: the angle at B is greater than the angle at A
    w = t.step("ax.whole_part_ang", [A, B, C, D], "BD falls within the angle ABC: the angle ABC is greater than its part ABD")
    b = t.step("I.5", [eDA], "DA equals DB, so the angles DAB and DBA at the base are equal")
    t.step("ax.trans_unequal", [w, b], "the angle ABD equals the angle DAB: so the angle ABC is greater than the angle DAB, "
           "and the four-sided figure ABCD, equilateral and described about the circle, is not equiangular")
    return g, t
