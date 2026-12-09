KIND = "relation"


SHAPES = ["without a re-entrant angle", "with a re-entrant angle"]


def _figure(reentrant):
    """ABCD and the parallelogram EFGH; with a re-entrant angle, the angle at D (D within the triangle ABC)."""
    if reentrant:
        a, b, c, d = (0.15, 0.3), (0.45, 0.85), (0.85, 0.25), (0.5, 0.48)
    else:
        a, b, c, d = (0.2, 0.3), (0.7, 0.15), (0.86, 0.6), (0.33, 0.76)
    o = P_meet(a, c, b, d)
    add = lambda p, q, r: (p[0] + q[0] - r[0], p[1] + q[1] - r[1])
    # the parallels to BD through A and C, and to AC through B and D, meet at E, F, G, H
    e, f, g_, h = add(a, b, o), add(b, c, o), add(c, d, o), add(d, a, o)
    g = {"A": pt("A", *a), "B": pt("B", *b), "C": pt("C", *c), "D": pt("D", *d),
         "E": pt("E", *e), "F": pt("F", *f), "G": pt("G", *g_), "H": pt("H", *h)}
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD", "EF", "FG", "GH", "HE"))
    if reentrant:
        g.update(l1=P.line_fact("A", "H", "E"), l2=P.line_fact("E", "B", "F"),
                 l3=P.line_fact("C", "G", "F"), l4=P.line_fact("G", "D", "H"))
    else:
        g.update(l1=P.line_fact("H", "A", "E"), l2=P.line_fact("E", "B", "F"),
                 l3=P.line_fact("F", "C", "G"), l4=P.line_fact("G", "D", "H"))
    g.update(h1=P.par("HE", "BD"), h2=P.par("EF", "AC"), h3=P.par("FG", "BD"), h4=P.par("GH", "AC"),
             goal=eq([P.quad("A", "B", "C", "D"), P.quad("A", "B", "C", "D")], [P.quad("E", "F", "G", "H")]))
    return g


def solve():
    g = _figure(False)
    t1 = _convex(g)
    g2 = _figure(True)
    t2 = _reentrant(g2)
    t2.goal = g2["goal"]
    return g, [("parallelograms_on_the_sides", t1), ("parallelograms_on_the_sides_re_entrant", t2)]


def _half(t, O, V1, V2, V3, pa, pb, why):
    """The four-sided figure V1 O V2 V3 has its opposite sides on parallel straight lines: a parallelogram,
    bisected by its diameter V1V2; so it is double the triangle V1 O V2."""
    n1, n2, n3 = (x.value["pt"] for x in (V1, V2, V3))
    pg = t.step("def.parallelogram_from", [V1, O, V2, V3, pa, pb],
                f"{why}: the opposite sides of {n1}O{n2}{n3} are parallel, so it is a parallelogram")
    k = t.step("I.34", [pg], f"the diameter {n1}{n2} bisects the parallelogram {n1}O{n2}{n3}: the triangles {n1}O{n2} and {n1}{n2}{n3} are equal")
    bis = pick(k, eq([tri(n1, "O", n2)], [tri(n1, n2, n3)]))
    sp = t.step("fig.area_split", [V1, O, V2, V3, V1, V2],
                f"the diameter {n1}{n2} divides the parallelogram {n1}O{n2}{n3} into the triangles {n1}O{n2} and {n1}{n2}{n3}")
    return t.step("ax.subst", [sp, bis], f"so the parallelogram {n1}O{n2}{n3} is double the triangle {n1}O{n2}",
                  out=tri(n1, n2, n3))


def _reentrant(g):
    """The angle at D re-entrant: BD produced beyond D meets AC at O. EFGH is what remains when AHGC is taken from
    AEFC; these are the parallelograms AOBE, BOCF and AODH, CODG, double the triangles AOB, BOC and AOD, COD; and
    taking AOD, COD from AOB, BOC leaves ABD, BCD, which make up ABCD."""
    t, (A, B, C, D, E, F, G, H) = setup(g, *"ABCDEFGH")
    t.plan(SHAPES, "with a re-entrant angle", "whether the four-sided figure ABCD has a re-entrant angle",
           "the angle of ABCD at D is re-entrant: D falls within the triangle ABC")
    O = line_meet(t, A, C, B, D, "O")
    Q = P.quad
    pE = _half(t, O, A, B, E, t.g("h1"), t.g("h2"), "OA is on AC and BE on its parallel through B, OB is on BD and AE on its parallel through A")
    pF = _half(t, O, C, B, F, t.g("h3"), t.g("h2"), "OC is on AC and BF on its parallel through B, OB is on BD and CF on its parallel through C")
    pH = _half(t, O, A, D, H, t.g("h1"), t.g("h4"), "OA is on AC and DH on its parallel through D, OD is on BD and AH on its parallel through A")
    pG = _half(t, O, C, D, G, t.g("h3"), t.g("h4"), "OC is on AC and DG on its parallel through D, OD is on BD and CG on its parallel through C")
    s1 = t.step("fig.area_split", [A, E, F, C, H, G], "HG divides the parallelogram AEFC into the figures AHGC and HEFG")
    s2 = t.step("fig.area_split", [A, E, F, C, B, O], "BO divides AEFC into the parallelograms AOBE and BOCF")
    s3 = t.step("fig.area_split", [A, H, G, C, D, O], "DO divides AHGC into the parallelograms AODH and CODG")
    s = t.step("ax.subst", [s1, s2], "so AOBE and BOCF together are AHGC and EFGH together", out=Q("A", "E", "F", "C"))
    s = t.step("ax.subst", [s, s3], "and so AOBE and BOCF together are AODH, CODG and EFGH together", out=Q("A", "H", "G", "C"))
    s = t.step("ax.subst", [s, pE], "AOBE is double the triangle AOB", out=Q("A", "O", "B", "E"))
    s = t.step("ax.subst", [s, pF], "BOCF is double the triangle BOC", out=Q("C", "O", "B", "F"))
    s = t.step("ax.subst", [s, pH], "AODH is double the triangle AOD", out=Q("A", "O", "D", "H"))
    s = t.step("ax.subst", [s, pG], "and CODG is double the triangle COD: so double the triangles AOB, BOC is double the triangles AOD, "
               "COD and EFGH together", out=Q("C", "O", "D", "G"))
    a1 = t.step("fig.area_split_tri", [A, O, B, D], "D is on OB, so the triangle AOB is made up of the triangles AOD and ADB")
    a2 = t.step("fig.area_split_tri", [C, O, B, D], "and the triangle COB of the triangles COD and CDB")
    s = t.step("ax.subst", [s, a1], "put the triangles AOD, ADB for the triangle AOB", out=tri("A", "O", "B"))
    s = t.step("ax.subst", [s, a1], "and again", out=tri("A", "O", "B"))
    s = t.step("ax.subst", [s, a2], "put the triangles COD, CDB for the triangle COB", out=tri("C", "O", "B"))
    s = t.step("ax.subst", [s, a2], "and again", out=tri("C", "O", "B"))
    s = t.step("ax.cancel", [s], "take double the triangles AOD, COD from both: double the triangles ABD, BCD is EFGH")
    r = t.step("fig.area_split_reentrant", [A, B, C, D], "BD, from the re-entrant angle at D, divides ABCD into the triangles ABD and BCD")
    r = t.step("ax.doubles", [r], "doubles of equals are equal: double ABCD is double the triangles ABD, BCD")
    t.step("ax.trans", [r, s], "both are double the triangles ABD, BCD: EFGH is double ABCD, so ABCD is half of EFGH")
    return t


def _convex(g):
    t, (A, B, C, D, E, F, G, H) = setup(g, *"ABCDEFGH")
    t.plan(SHAPES, "without a re-entrant angle", "whether the four-sided figure ABCD has a re-entrant angle",
           "ABCD has no re-entrant angle: its diagonals cut one another within it")
    O = line_meet(t, A, C, B, D, "O")
    Q = P.quad

    pE = _half(t, O, A, B, E, t.g("h1"), t.g("h2"), "OA is on AC and BE on its parallel through B, OB is on BD and AE on its parallel through A")
    pF = _half(t, O, B, C, F, t.g("h3"), t.g("h2"), "OB is on BD and CF on its parallel through C, OC is on AC and BF on its parallel through B")
    pG = _half(t, O, C, D, G, t.g("h3"), t.g("h4"), "OC is on AC and DG on its parallel through D, OD is on BD and CG on its parallel through C")
    pH = _half(t, O, D, A, H, t.g("h1"), t.g("h4"), "OD is on BD and AH on its parallel through A, OA is on AC and DH on its parallel through D")
    s1 = t.step("fig.area_split", [E, F, G, H, A, C], "AC divides the parallelogram EFGH into the figures AEFC and CGHA")
    s2 = t.step("fig.area_split", [A, E, F, C, B, O], "BO divides AEFC into the parallelograms AOBE and BOCF")
    s3 = t.step("fig.area_split", [C, G, H, A, D, O], "DO divides CGHA into the parallelograms CODG and DOAH")
    s4 = t.step("ax.subst", [s1, s2], "so EFGH is made up of AOBE, BOCF and CGHA", out=Q("A", "E", "F", "C"))
    s5 = t.step("ax.subst", [s4, s3], "and so of the four parallelograms AOBE, BOCF, CODG and DOAH", out=Q("C", "G", "H", "A"))
    s6 = t.step("ax.subst", [s5, pE], "AOBE is double the triangle AOB", out=Q("A", "O", "B", "E"))
    s7 = t.step("ax.subst", [s6, pF], "BOCF is double the triangle BOC", out=Q("B", "O", "C", "F"))
    s8 = t.step("ax.subst", [s7, pG], "CODG is double the triangle COD", out=Q("C", "O", "D", "G"))
    s9 = t.step("ax.subst", [s8, pH], "and DOAH is double the triangle DOA: so EFGH is double the triangles AOB, BOC, COD and DOA together",
                out=Q("D", "O", "A", "H"))
    s10 = t.step("fig.area_split", [A, B, C, D, A, C], "the diagonal AC divides ABCD into the triangles ABC and ACD")
    s11 = t.step("fig.area_split_tri", [B, A, C, O], "O is on AC, so the triangle ABC is made up of the triangles AOB and BOC")
    s12 = t.step("fig.area_split_tri", [D, C, A, O], "and the triangle ACD of the triangles COD and DOA")
    s13 = t.step("ax.subst", [s10, s11], "so ABCD is made up of the triangles AOB, BOC and ACD", out=tri("A", "B", "C"))
    s14 = t.step("ax.subst", [s13, s12], "and so of the four triangles AOB, BOC, COD and DOA", out=tri("A", "C", "D"))
    s15 = t.step("ax.doubles", [s14], "doubles of equals are equal: double ABCD is double the four triangles together")
    t.step("ax.trans", [s15, s9], "both are double the four triangles: EFGH is double ABCD, so ABCD is half of EFGH")
    return t


def P_meet(p, q, r, s):
    d1, d2 = (q[0] - p[0], q[1] - p[1]), (s[0] - r[0], s[1] - r[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    u = ((r[0] - p[0]) * d2[1] - (r[1] - p[1]) * d2[0]) / den
    return (p[0] + u * d1[0], p[1] + u * d1[1])
