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
    G, pDG, _ = s9_parallel(t, D, F, B, A, B, "through D draw a straight line parallel to FB")
    H, pEH, _ = s9_parallel(t, E, F, B, A, B, "through E draw a straight line parallel to FB")
    # the proof: through D and E draw parallels to AB, meeting EH at N and FB at P
    N, pDN, _ = s9_parallel(t, D, A, B, E, H, "through D draw a straight line parallel to AB")
    Pp, pEP, _ = s9_parallel(t, E, A, B, F, B, "through E draw a straight line parallel to AB")
    L = {"G": G.value["pt"], "H": H.value["pt"], "N": N.value["pt"], "P": Pp.value["pt"]}
    nm = lambda x: x.format(**L)
    pDE = t.step("I.30", i30(t, pDG, pEH), nm("D{G} and E{H} are both parallel to FB, so they are parallel to one another"))
    pDP = t.step("I.30", i30(t, pDN, pEP), nm("D{N} and E{P} are both parallel to AB, so they are parallel to one another"))
    # the triangles ADG, DEL
    a1 = t.step("I.29.ext", [pDN, D, N, A, G, D, A, E] + s9_extras(t, pDN, nm("D{N}A{G}DAE")),
                nm("AE falls on the parallels D{N}, AB: the exterior angle ED{N} equals the interior and opposite angle DA{G}"))
    a2 = t.step("I.29.ext", [pDE, D, G, E, N, D, E, A] + s9_extras(t, pDE, nm("D{G}E{N}DEA")),
                nm("AE falls on the parallels D{G}, E{H}: the exterior angle AD{G} equals the interior and opposite angle DE{N}"))
    k1 = t.step("I.26", [a1, a2, e1, A, D, G, D, E, N],
                nm("the triangles AD{G}, DE{N} have the angles at A, D equal to the angles at D, E, and the sides AD, DE between them equal: so A{G} equals D{N}"))
    # the triangles DEL, EFM
    a3 = t.step("I.29.ext", [pDP, E, Pp, D, N, E, D, F] + s9_extras(t, pDP, nm("E{P}D{N}EDF")),
                nm("DF falls on the parallels E{P}, D{N}: the exterior angle FE{P} equals the interior and opposite angle ED{N}"))
    a4 = t.step("I.29.ext", [pEH, E, H, F, B, E, F, D] + s9_extras(t, pEH, nm("E{H}FBEFD")),
                nm("DF falls on the parallels E{H}, FB: the exterior angle DE{H} equals the interior and opposite angle EFB"))
    x1 = t.step("fig.same_angle", [H, E, D, N], nm("{N} is on E{H}, so the angle DE{N} is the angle DE{H}"))
    x2 = t.step("fig.same_angle", [B, F, E, Pp], nm("{P} is on FB, so the angle EF{P} is the angle EFB"))
    a4 = t.step("ax.subst", [a4, x1], nm("so the angle DE{N} equals the angle EFB"), out=ang("D", "E", nm("{H}")))
    a4 = t.step("ax.subst", [a4, x2], nm("and so equals the angle EF{P}"), out=ang("E", "F", "B"))
    k2 = t.step("I.26", [a3, a4, e2, D, E, N, E, F, Pp],
                nm("the triangles DE{N}, EF{P} have the angles at D, E equal to the angles at E, F, and the sides DE, EF between them equal: so D{N} equals E{P}"))
    # the parallelograms DGHL, EHBM
    q1 = t.step("def.parallelogram_from", [D, G, H, N, pDN, pDE] + s9_extras(t, [pDN, pDE], nm("D{G}{H}{N}")),
                nm("D{N} is parallel to {G}{H} and D{G} to {N}{H}: D{G}{H}{N} is a parallelogram"))
    q2 = t.step("def.parallelogram_from", [E, H, B, Pp, pEP, pEH] + s9_extras(t, [pEP, pEH], nm("E{H}B{P}")),
                nm("E{P} is parallel to {H}B and E{H} to {P}B: E{H}B{P} is a parallelogram"))
    o1 = t.step("I.34", [q1], nm("the opposite sides of the parallelogram D{G}{H}{N} are equal: D{N} equals {G}{H}"))
    o2 = t.step("I.34", [q2], nm("the opposite sides of the parallelogram E{H}B{P} are equal: E{P} equals {H}B"))
    s1 = t.step("ax.trans", [pick(k1, eq([seg("A", nm("{G}"))], [seg("D", nm("{N}"))])), pick(o1, eq([seg("D", nm("{N}"))], [seg(nm("{G}"), nm("{H}"))]))],
                nm("A{G} and {G}{H} both equal D{N}: so A{G} equals {G}{H}"))
    s2 = t.step("ax.trans", [pick(k2, eq([seg("D", nm("{N}"))], [seg("E", nm("{P}"))])), pick(o2, eq([seg("E", nm("{P}"))], [seg(nm("{H}"), "B")]))],
                nm("D{N} equals E{P}, which equals {H}B: so D{N} equals {H}B"))
    t.step("ax.trans", [pick(o1, eq([seg("D", nm("{N}"))], [seg(nm("{G}"), nm("{H}"))])), s2], nm("{G}{H} and {H}B both equal D{N}: so {G}{H} equals {H}B"))
    g["goal"] = [eq([seg("A", L["G"])], [seg(L["G"], L["H"])]), eq([seg(L["G"], L["H"])], [seg(L["H"], "B")])]
    return g, [("parallels", t)]


def _turn_from(a, b, deg, r):
    u = P.sub(b, a)
    L = math.hypot(*u)
    th = math.atan2(u[1], u[0]) + math.radians(deg)
    return (a[0] + r * math.cos(th), a[1] + r * math.sin(th))
