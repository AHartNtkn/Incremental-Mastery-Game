KIND = "relation"


def _tangent_meet(c, r, a1, a2):
    """Where the tangents at the angles a1, a2 (degrees) of the circle (centre c, radius r) meet."""
    h = math.radians((a2 - a1) / 2)
    m = math.radians((a1 + a2) / 2)
    d = r / math.cos(h)
    return (c[0] + d * math.cos(m), c[1] + d * math.sin(m))


def solve():
    # the four-sided figure ABCD with the circle (centre O, drawn through K) inscribed in it, touching AB, BC, CD,
    # DA at P, Q, R, S
    O0, r = (0.50, 0.50), 0.24
    ap, aq, ar, as_ = 250.0, 342.0, 92.0, 172.0
    pol = lambda d: (O0[0] + r * math.cos(math.radians(d)), O0[1] + r * math.sin(math.radians(d)))
    k = {"circle": ["O", "K"]}
    g = {"O": pt("O", *O0), "K": pt("K", *pol(30.0)),
         "A": pt("A", *_tangent_meet(O0, r, as_, ap)), "B": pt("B", *_tangent_meet(O0, r, ap, aq + 0.0)),
         "C": pt("C", *_tangent_meet(O0, r, aq, ar + 360.0)), "D": pt("D", *_tangent_meet(O0, r, ar, as_)),
         "P": dict(pt("P", *pol(ap)), on=[k]), "Q": dict(pt("Q", *pol(aq)), on=[k]),
         "R": dict(pt("R", *pol(ar)), on=[k]), "S": dict(pt("S", *pol(as_)), on=[k])}
    g.update(segs("AB", "BC", "CD", "DA"))
    g.update(k=k, l1=P.line_fact("A", "P", "B"), l2=P.line_fact("B", "Q", "C"), l3=P.line_fact("C", "R", "D"),
             l4=P.line_fact("D", "S", "A"),
             h1=["touch", "OK", "PA"], h2=["touch", "OK", "QB"], h3=["touch", "OK", "RC"], h4=["touch", "OK", "SD"],
             goal=eq([seg("A", "B"), seg("C", "D")], [seg("B", "C"), seg("D", "A")]))
    t, (O, K, A, B, C, D, Pp, Q, Rr, S) = setup(g, *"OKABCDPQRS")
    R_ = {"O": O, "K": K, "A": A, "B": B, "C": C, "D": D, "P": Pp, "Q": Q, "R": Rr, "S": S}
    kk = t.g("k")
    rad = {}
    for x in "PQRS":
        rad[x] = t.step("def.circle", [kk, O, K, R_[x]], f"{x} is on the circle with centre O through K, so O{x} equals OK")
    # the radius to each point of contact is at right angles to the side there
    right = {}
    for x, u, v in (("P", "A", "B"), ("Q", "B", "C"), ("R", "C", "D"), ("S", "D", "A")):
        right[(x, u)] = s5_tangent_right(t, kk, O, K, R_[x], R_[u], R_[u], t.g({"P": "h1", "Q": "h2", "R": "h3", "S": "h4"}[x]),
                                         f"{u}{v} touches the circle at {x}: O{x} is at right angles to {u}{v}", radius=rad[x])
        right[(x, v)] = _right_transfer(t, R_, x, u, "O", v, "O", right[(x, u)])
    # the two tangents from each corner are equal
    tang = {}
    for c_, x, y in (("A", "P", "S"), ("B", "P", "Q"), ("C", "Q", "R"), ("D", "R", "S")):
        t.step("g.join", [O, R_[c_]], f"join O{c_}")
        e = t.step("ax.trans", [rad[x], rad[y]], f"O{x} and O{y} both equal OK, so they are equal")
        tang[c_] = s3_hypotenuse_side(t, right[(x, c_)], right[(y, c_)], None, e,
                                      f"the triangles O{x}{c_}, O{y}{c_} are right-angled at {x} and {y}, with the hypotenuse O{c_} common and O{x} equal to O{y}: so {c_}{x} equals {c_}{y}, the two tangents from {c_}")
    # add up the sides
    s1 = t.step("fig.seg_sum", [A, Pp, B], "P is on AB: AB is AP and PB together")
    s2 = t.step("fig.seg_sum", [C, Rr, D], "R is on CD: CD is CR and RD together")
    s3 = t.step("ax.add", [s1, s2], "so AB and CD together are AP, PB, CR, RD together",
                result=eq([seg("A", "B"), seg("C", "D")], [seg("A", "P"), seg("P", "B"), seg("C", "R"), seg("R", "D")]))
    s4 = t.step("ax.subst", [s3, tang["A"]], "AP equals AS", out=seg("A", "P"))
    s5 = t.step("ax.subst", [s4, tang["B"]], "BP equals BQ", out=seg("B", "P"))
    s6 = t.step("ax.subst", [s5, tang["C"]], "CR equals CQ", out=seg("C", "R"))
    s7 = t.step("ax.subst", [s6, tang["D"]], "DR equals DS: so AB and CD together are AS, BQ, CQ, DS together", out=seg("D", "R"))
    s8 = t.step("fig.seg_sum", [B, Q, C], "Q is on BC: BC is BQ and QC together")
    s9 = t.step("ax.subst", [s7, s8], "BQ and QC together are BC", result=eq([seg("A", "B"), seg("C", "D")], [seg("A", "S"), seg("B", "C"), seg("D", "S")]))
    s10 = t.step("fig.seg_sum", [D, S, A], "S is on DA: DA is DS and SA together")
    t.step("ax.subst", [s9, s10], "and DS and SA together are DA: so AB and CD together equal BC and DA together", result=eq([seg("A", "B"), seg("C", "D")], [seg("B", "C"), seg("D", "A")]))
    return g, [("tangents_from_the_corners", t)]
