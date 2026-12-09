KIND = "relation"


def solve():
    a, b, c, d = (0.2, 0.3), (0.7, 0.15), (0.86, 0.6), (0.33, 0.76)
    o = P_meet(a, c, b, d)
    add = lambda p, q, r: (p[0] + q[0] - r[0], p[1] + q[1] - r[1])
    # the parallels to BD through A and C, and to AC through B and D, meet at E, F, G, H
    e, f, g_, h = add(a, b, o), add(b, c, o), add(c, d, o), add(d, a, o)
    g = {"A": pt("A", *a), "B": pt("B", *b), "C": pt("C", *c), "D": pt("D", *d),
         "E": pt("E", *e), "F": pt("F", *f), "G": pt("G", *g_), "H": pt("H", *h)}
    g.update(segs("AB", "BC", "CD", "DA", "AC", "BD", "EF", "FG", "GH", "HE"))
    g.update(l1=P.line_fact("H", "A", "E"), l2=P.line_fact("E", "B", "F"),
             l3=P.line_fact("F", "C", "G"), l4=P.line_fact("G", "D", "H"),
             h1=P.par("HE", "BD"), h2=P.par("EF", "AC"), h3=P.par("FG", "BD"), h4=P.par("GH", "AC"),
             goal=eq([P.quad("A", "B", "C", "D"), P.quad("A", "B", "C", "D")], [P.quad("E", "F", "G", "H")]))
    t, (A, B, C, D, E, F, G, H) = setup(g, *"ABCDEFGH")
    O = line_meet(t, A, C, B, D, "O")
    Q = P.quad

    def half(V1, V2, V3, pa, pb, why):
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

    pE = half(A, B, E, t.g("h1"), t.g("h2"), "OA is on AC and BE on its parallel through B, OB is on BD and AE on its parallel through A")
    pF = half(B, C, F, t.g("h3"), t.g("h2"), "OB is on BD and CF on its parallel through C, OC is on AC and BF on its parallel through B")
    pG = half(C, D, G, t.g("h3"), t.g("h4"), "OC is on AC and DG on its parallel through D, OD is on BD and CG on its parallel through C")
    pH = half(D, A, H, t.g("h1"), t.g("h4"), "OD is on BD and AH on its parallel through A, OA is on AC and DH on its parallel through D")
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
    return g, [("parallelograms_on_the_sides", t)]


def P_meet(p, q, r, s):
    d1, d2 = (q[0] - p[0], q[1] - p[1]), (s[0] - r[0], s[1] - r[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    u = ((r[0] - p[0]) * d2[1] - (r[1] - p[1]) * d2[0]) / den
    return (p[0] + u * d1[0], p[1] + u * d1[1])
