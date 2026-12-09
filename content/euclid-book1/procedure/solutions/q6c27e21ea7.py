KIND = "relation"


def _chord(Ec, r, d, deg):
    """The chord at the distance d from the centre Ec, its perpendicular from the centre at deg: foot, ends."""
    a = math.radians(deg)
    n, u = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    h = (Ec[0] + d * n[0], Ec[1] + d * n[1])
    w = math.sqrt(r * r - d * d)
    return h, (h[0] - w * u[0], h[1] - w * u[1]), (h[0] + w * u[0], h[1] + w * u[1])


def solve():
    # III.15's figure: the circle with centre E; the chord BC nearer the centre than FG; EH, EK the perpendiculars
    Ec, r = (0.5, 0.5), 0.36
    H0, B0, C0 = _chord(Ec, r, 0.09, 243.0)
    K0, F0, G0 = _chord(Ec, r, 0.23, 18.0)
    k = {"circle": ["E", "B"]}
    g = {"E": pt("E", *Ec), "B": pt("B", *B0), "C": dict(pt("C", *C0), on=[k]), "F": dict(pt("F", *F0), on=[k]),
         "G": dict(pt("G", *G0), on=[k]), "H": pt("H", *H0), "K": pt("K", *K0)}
    g.update(segs("BC", "FG", "EH", "EK", "EG"))
    g.update(k=k, l1=P.line_fact("B", "H", "C"), l2=P.line_fact("F", "K", "G"),
             h1=eq([ang("E", "H", "B")], ["R"]), h2=eq([ang("E", "K", "F")], ["R"]),
             h3=["farther", "EFG", "EBC"],
             goal=gt([ang("B", "E", "C")], [ang("F", "E", "G")]))
    t, (E, B, C, F, G, H, K) = setup(g, *"EBCFGHK")
    kk = t.g("k")
    R_ = {"E": E, "B": B, "C": C, "F": F, "G": G, "H": H, "K": K}
    for x in (B, C, F):
        t.step("g.join", [E, x], f"join E{x.value['pt']}")
    # the radii
    rC = t.step("def.circle", [kk, E, B, C], "C is on the circle with centre E through B: EC equals EB")
    rF = t.step("def.circle", [kk, E, B, F], "F is on the circle: EF equals EB")
    rG = t.step("def.circle", [kk, E, B, G], "G is on the circle: EG equals EB")
    # the perpendiculars bisect the chords
    rH, rK = t.g("h1"), t.g("h2")
    rHC = _right_transfer(t, R_, "H", "B", "E", "C", "E", rH)
    q1 = t.step("I.47", [rH], "EHB is right-angled at H: the square on EB equals the squares on EH, HB")
    q2 = t.step("I.47", [rHC], "EHC is right-angled at H: the square on EC equals the squares on EH, HC")
    sC = t.step("lem.sq_of_equal", [rC], "EC equals EB, so the squares on them are equal")
    s = t.step("ax.trans", [q1, sC], "so the square on EC equals the squares on EH, HB")
    s = t.step("ax.trans", [s, q2], "so the squares on EH, HB together equal the squares on EH, HC together")
    s = t.step("ax.cancel", [s], "take the square on EH from both: the squares on HB, HC are equal")
    hBC = t.step("lem.equal_squares", [s], "equal squares stand on equal straight lines: BH equals HC")
    rKG = _right_transfer(t, R_, "K", "F", "E", "G", "E", rK)
    q3 = t.step("I.47", [rK], "EKF is right-angled at K: the square on EF equals the squares on EK, KF")
    q4 = t.step("I.47", [rKG], "EKG is right-angled at K: the square on EG equals the squares on EK, KG")
    s1 = t.step("lem.sq_of_equal", [rF], "EF equals EB, so the squares on them are equal")
    s2 = t.step("lem.sq_of_equal", [rG], "EG equals EB, so the squares on them are equal")
    s = t.step("ax.trans", [s1, s2], "so the squares on EF, EG are equal")
    s = t.step("ax.trans", [q3, s], "so the square on EG equals the squares on EK, KF")
    s = t.step("ax.trans", [s, q4], "so the squares on EK, KF together equal the squares on EK, KG together")
    s = t.step("ax.cancel", [s], "take the square on EK from both: the squares on KF, KG are equal")
    hFG = t.step("lem.equal_squares", [s], "equal squares stand on equal straight lines: FK equals KG")
    # the half of BC is greater than the half of FG
    d = t.step("def.III.5", [t.g("h3"), rH, rK, E, H, B, C, E, K, F, G],
               "BC is nearer the centre than FG: the perpendicular EK on FG is greater than the perpendicular EH on BC (III Def. 5)")
    w = greater_line_has_greater_square(t, d, "EK is greater than EH, so the square on EK is greater than the square on EH", at="E")
    c = t.step("ax.common", [H, C], "HC is HC")
    c = t.step("lem.sq_of_equal", [c], "so the square on HC is the square on HC")
    w = t.step("ax.add_unequal", [w, c], "add the square on HC to both: the squares on EK, HC together are greater than the squares on EH, HC together")
    s = t.step("ax.trans", [s2, sC], "the squares on EG, EC both equal the square on EB, so they are equal")
    s = t.step("ax.trans", [q2, s], "so the square on EG equals the squares on EH, HC")
    s = t.step("ax.trans", [s, q4], "so the squares on EH, HC together equal the squares on EK, KG together")
    w = t.step("ax.subst", [w, s], "put the squares on EK, KG for the squares on EH, HC: the squares on EK, HC are greater than the squares on EK, KG")
    w = t.step("ax.cancel", [w], "take the square on EK from both: the square on HC is greater than the square on KG")
    w = greater_square_on_greater_line(t, w, "the square on HC is greater than the square on KG, so HC is greater than KG")
    # so BC is greater than FG
    b = t.step("ax.add_unequal", [w, w], "doubles of unequals are unequal: twice HC is greater than twice KG")
    x1 = t.step("fig.seg_sum", [B, H, C], "H is on BC: BC is BH and HC together")
    x1 = t.step("ax.subst", [x1, hBC], "BH equals HC: so BC is twice HC", out=seg("B", "H"))
    x2 = t.step("fig.seg_sum", [F, K, G], "K is on FG: FG is FK and KG together")
    x2 = t.step("ax.subst", [x2, hFG], "FK equals KG: so FG is twice KG", out=seg("F", "K"))
    b = t.step("ax.subst", [b, x1], "twice HC is BC: so BC is greater than twice KG")
    b = t.step("ax.subst", [b, x2], "twice KG is FG: so BC is greater than FG")
    # the angles at the centre
    e2 = t.step("ax.trans", [rC, rG], "EC and EG both equal EB, so EC equals EG")
    t.step("I.25", [rF, e2, b],
           "the triangles BEC, FEG have EB, EC equal to EF, EG, and the base BC greater than the base FG: so the angle BEC is greater than the angle FEG")
    return g, [("greater_chord", t)]
