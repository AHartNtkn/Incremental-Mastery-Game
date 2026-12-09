KIND = "relation"


def _tangent_meet(c, r, a1, a2):
    """Where the tangents at the angles a1, a2 (degrees) of the circle (centre c, radius r) meet."""
    h = math.radians((a2 - a1) / 2)
    m = math.radians((a1 + a2) / 2)
    d = r / math.cos(h)
    return (c[0] + d * math.cos(m), c[1] + d * math.sin(m))


def solve():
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
    return g, [("tangents_from_the_corners", t)]
