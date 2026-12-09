KIND = "relation"


def solve():
    # BC the base; F and G with the angles FBC, BCG each 112 degrees and BF, CG equal; H with FH equal to GH.
    # Those givens put F, G and H symmetrically about the perpendicular on the middle of BC; the angles at B and
    # C together exceed two right angles, so FB and GC produced beyond B and C meet at A.
    B0, C0, bf, a = (0.3, 0.4), (0.7, 0.4), 0.28, math.radians(112)
    F0 = (B0[0] + bf * math.cos(a), B0[1] + bf * math.sin(a))
    G0 = (C0[0] - bf * math.cos(a), C0[1] + bf * math.sin(a))
    H0 = (0.5, 0.9)

    def meet(p, q, r, s):
        u, w = P.sub(q, p), P.sub(s, r)
        k = P.cross(P.sub(r, p), w) / P.cross(u, w)
        return (p[0] + k * u[0], p[1] + k * u[1])
    O0, A0 = meet(B0, G0, C0, F0), meet(F0, B0, G0, C0)
    g = {k: pt(k, *v) for k, v in zip("BCGHFOA", (B0, C0, G0, H0, F0, O0, A0))}
    g.update(segs("BC", "GH", "HF", "AF", "AG", "BG", "CF"))
    g.update(l1=P.line_fact("F", "B", "A"), l2=P.line_fact("G", "C", "A"),
             l3=P.line_fact("B", "O", "G"), l4=P.line_fact("C", "O", "F"),
             h1=eq([ang("F", "B", "C")], [ang("B", "C", "G")]),
             h2=eq([seg("B", "F")], [seg("C", "G")]), h3=eq([seg("F", "H")], [seg("G", "H")]),
             goal=[eq([seg("O", "B")], [seg("O", "C")]), eq([seg("H", "B")], [seg("H", "C")]),
                   eq([seg("A", "B")], [seg("A", "C")])])
    t, (A, B, C, F, G, H, O) = setup(g, *"ABCFGHO")
    # OBC: the triangles FBC and GCB are equal in every respect
    s1 = t.step("ax.common", [B, C], "BC is common to the triangles FBC and GCB")
    s2 = t.step("I.4", [t.g("h2"), s1, t.g("h1")],
                "FB, BC equal GC, CB and contain equal angles: the triangles FBC and GCB are equal in every respect")
    eFC = pick(s2, eq([seg("C", "F")], [seg("B", "G")]))
    eA = pick(s2, eq([ang("B", "C", "F")], [ang("C", "B", "G")]))
    s3 = t.step("fig.same_angle", [G, B, C, O], "O is on BG, so the angle OBC is the angle GBC")
    s4 = t.step("fig.same_angle", [F, C, B, O], "O is on CF, so the angle OCB is the angle FCB")
    s5 = t.step("ax.trans", [s4, eA], "so the angle OCB equals the angle GBC")
    s6 = t.step("ax.trans", [s5, s3], "and so equals the angle OBC")
    t.step("I.6", [s6], "the angles OBC and OCB are equal, so the sides OB and OC opposite them are equal: OBC is isosceles")
    # HBC: the triangles HFB and HGC
    t.step("g.join", [F, G], "join FG")
    t.step("g.join", [H, B], "join HB")
    t.step("g.join", [H, C], "join HC")
    s7 = t.step("ax.common", [F, G], "FG is common to the triangles BFG and CGF")
    s8 = t.step("I.8", [t.g("h2"), s7, eFC],
                "BF, FG equal CG, GF and the bases BG, CF are equal: the angles BFG and CGF are equal")
    s9 = t.step("I.5", [t.g("h3")], "FH equals GH, so the angles HFG and HGF at the base FG are equal")
    s10 = t.step("ax.add", [s9, s8], "add the equal angles BFG and CGF: the angles HFG, GFB together equal the angles HGF, FGC together",
                 result=eq([ang("H", "F", "G"), ang("B", "F", "G")], [ang("H", "G", "F"), ang("C", "G", "F")]))
    s11 = t.step("fig.ang_sum", [H, F, B, G], "FG lies inside the angle HFB, so that angle is made up of HFG and GFB")
    s12 = t.step("fig.ang_sum", [H, G, C, F], "GF lies inside the angle HGC, so that angle is made up of HGF and FGC")
    s13 = t.step("ax.subst", [s10, s11], "so the angle HFB equals the angles HGF, FGC together", out=ang("H", "F", "G"))
    s14 = t.step("ax.subst", [s13, s12], "which make up the angle HGC: the angles HFB and HGC are equal", out=ang("H", "G", "F"))
    t.step("I.4", [t.g("h3"), t.g("h2"), s14],
           "HF, FB equal HG, GC and contain equal angles: the triangles HFB and HGC are equal in every respect, so HB equals HC: HBC is isosceles")
    # ABC: the angles ABC, ACB are what the equal angles FBC, BCG want of two right angles
    s16 = t.step("I.13", [C, B, F, A], "CB stands on the straight line FA: the angles CBF and CBA together equal two right angles")
    s17 = t.step("I.13", [B, C, G, A], "BC stands on the straight line GA: the angles BCG and BCA together equal two right angles")
    s18 = t.step("ax.trans", [s16, s17], "both equal two right angles: the angles CBF, CBA together equal the angles BCG, BCA together")
    s19 = t.step("ax.subtract", [s18, t.g("h1")], "take the equal angles FBC and BCG from both: the angles ABC and ACB are equal",
                 result=eq([ang("A", "B", "C")], [ang("A", "C", "B")]))
    t.step("I.6", [s19], "the angles ABC and ACB are equal, so the sides AB and AC opposite them are equal: ABC is isosceles")
    return g, [("equal_triangles", t)]
