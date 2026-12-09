KIND = "construction"


def solve():
    # the given straight line AB, to be divided into three equal parts
    g = place([("A", (0.0, 0.0)), ("B", (0.8, 0.0))], 6.0)
    g.update(segs("AB"))
    t, (A, B) = setup(g, "A", "B")
    m = t.coords
    # the other straight line from A, and three equal parts laid off along it
    D = t.step("g.point", [], "take any point D not on AB", result=pt("D", *_turn_from(m["A"], m["B"], 37.0, 0.24)))
    jAD = t.step("g.join", [A, D], "join AD: the straight line from A along which the parts are laid off")
    ray = t.step("g.produce", [jAD, A, D], "produce AD beyond D")
    c1 = t.step("g.circle", [D, A], "with centre D and distance DA describe a circle")
    E = t.step("g.mark", [c1, ray, D, A, A, D], "mark E where the circle cuts AD produced",
               result=pt("E", *P.add_at(m["D"], P.sub(m["D"], m["A"]), P.dist(m["A"], m["D"]))))
    e1 = t.step("def.circle", [c1, D, A, E], "DE is drawn from the centre to the circle, so DE equals DA")
    c2 = t.step("g.circle", [E, D], "with centre E and distance ED describe a circle")
    F = t.step("g.mark", [c2, ray, E, D, A, D], "mark F where the circle cuts AD produced beyond E",
               result=pt("F", *P.add_at(m["E"], P.sub(m["D"], m["A"]), P.dist(m["A"], m["D"]))))
    e2 = t.step("def.circle", [c2, E, D, F], "EF is drawn from the centre to the circle, so EF equals ED")
    t.step("g.join", [F, B], "join FB, from the last point F to the other end B")
    # the parallels to FB through D and E
    made = "GHNP"
    G, pDG, _ = parallel_to_meet(t, D, F, B, A, B, "through D draw a straight line parallel to FB", name="G", avoid=made)
    H, pEH, _ = parallel_to_meet(t, E, F, B, A, B, "through E draw a straight line parallel to FB", name="H", avoid=made)
    # the proof: through D and E draw parallels to AB, meeting EH at N and FB at P
    N, pDN, _ = parallel_to_meet(t, D, A, B, E, H, "through D draw a straight line parallel to AB", name="N", avoid=made)
    Pp, pEP, _ = parallel_to_meet(t, E, A, B, F, B, "through E draw a straight line parallel to AB", name="P", avoid=made)
    pDE = t.step("I.30", i30(t, pDG, pEH), "DG and EH are both parallel to FB, so they are parallel to one another")
    pDP = t.step("I.30", i30(t, pDN, pEP), "DN and EP are both parallel to AB, so they are parallel to one another")
    # the triangles ADG, DEN
    a1 = t.step("I.29.ext", [pDN, D, N, A, G, D, A, E] + parallel_extras(t, pDN, "DNAGDAE"),
                "AE falls on the parallels DN, AB: the exterior angle EDN equals the interior and opposite angle DAG")
    a2 = t.step("I.29.ext", [pDE, D, G, E, N, D, E, A] + parallel_extras(t, pDE, "DGENDEA"),
                "AE falls on the parallels DG, EH: the exterior angle ADG equals the interior and opposite angle DEN")
    k1 = t.step("I.26", [a1, a2, e1, A, D, G, D, E, N],
                "the triangles ADG, DEN have the angles at A, D equal to the angles at D, E, and the sides AD, DE between them equal: so AG equals DN")
    # the triangles DEN, EFP
    a3 = t.step("I.29.ext", [pDP, E, Pp, D, N, E, D, F] + parallel_extras(t, pDP, "EPDNEDF"),
                "DF falls on the parallels EP, DN: the exterior angle FEP equals the interior and opposite angle EDN")
    a4 = t.step("I.29.ext", [pEH, E, H, F, B, E, F, D] + parallel_extras(t, pEH, "EHFBEFD"),
                "DF falls on the parallels EH, FB: the exterior angle DEH equals the interior and opposite angle EFB")
    x1 = t.step("fig.same_angle", [H, E, D, N], "N is on EH, so the angle DEN is the angle DEH")
    x2 = t.step("fig.same_angle", [B, F, E, Pp], "P is on FB, so the angle EFP is the angle EFB")
    a4 = t.step("ax.subst", [a4, x1], "so the angle DEN equals the angle EFB", out=ang("D", "E", "H"))
    a4 = t.step("ax.subst", [a4, x2], "and so equals the angle EFP", out=ang("E", "F", "B"))
    k2 = t.step("I.26", [a3, a4, e2, D, E, N, E, F, Pp],
                "the triangles DEN, EFP have the angles at D, E equal to the angles at E, F, and the sides DE, EF between them equal: so DN equals EP")
    # the parallelograms DGHN, EHBP
    q1 = t.step("def.parallelogram_from", [D, G, H, N, pDN, pDE] + parallel_extras(t, [pDN, pDE], "DGHN"),
                "DN is parallel to GH and DG to NH: DGHN is a parallelogram")
    q2 = t.step("def.parallelogram_from", [E, H, B, Pp, pEP, pEH] + parallel_extras(t, [pEP, pEH], "EHBP"),
                "EP is parallel to HB and EH to PB: EHBP is a parallelogram")
    o1 = t.step("I.34", [q1], "the opposite sides of the parallelogram DGHN are equal: DN equals GH")
    o2 = t.step("I.34", [q2], "the opposite sides of the parallelogram EHBP are equal: EP equals HB")
    s1 = t.step("ax.trans", [pick(k1, eq([seg("A", "G")], [seg("D", "N")])), pick(o1, eq([seg("D", "N")], [seg("G", "H")]))],
                "AG and GH both equal DN: so AG equals GH")
    s2 = t.step("ax.trans", [pick(k2, eq([seg("D", "N")], [seg("E", "P")])), pick(o2, eq([seg("E", "P")], [seg("H", "B")]))],
                "DN equals EP, which equals HB: so DN equals HB")
    t.step("ax.trans", [pick(o1, eq([seg("D", "N")], [seg("G", "H")])), s2], "GH and HB both equal DN: so GH equals HB")
    g["goal"] = [eq([seg("A", "G")], [seg("G", "H")]), eq([seg("G", "H")], [seg("H", "B")])]
    return g, [("parallels", t)]


def _turn_from(a, b, deg, r):
    u = P.sub(b, a)
    L = math.hypot(*u)
    th = math.atan2(u[1], u[0]) + math.radians(deg)
    return (a[0] + r * math.cos(th), a[1] + r * math.sin(th))
