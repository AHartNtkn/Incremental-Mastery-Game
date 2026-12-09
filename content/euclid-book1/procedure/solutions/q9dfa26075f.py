KIND = "relation"


def _meet(p, q, r, s):
    d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
    k = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
    return (p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1]))


def _fig(k):
    th = math.radians(14)
    lerp = lambda p, q, k: (p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1]))
    A0 = (0.2, 0.15)
    side = 0.62
    B0 = (A0[0] + side * math.cos(th), A0[1] + side * math.sin(th))
    C0 = (A0[0] + side * math.cos(th + math.pi / 3), A0[1] + side * math.sin(th + math.pi / 3))
    P0, Q0, S0 = lerp(B0, A0, k), lerp(A0, C0, k), lerp(C0, B0, k)
    L0, M0, N0 = _meet(B0, Q0, C0, P0), _meet(C0, P0, A0, S0), _meet(A0, S0, B0, Q0)
    g = {n: pt(n, *xy) for n, xy in (("A", A0), ("B", B0), ("C", C0), ("P", P0), ("Q", Q0), ("S", S0),
                                     ("L", L0), ("M", M0), ("N", N0))}
    g.update(segs("AB", "BC", "AC", "AS", "BQ", "CP"))
    m = {n: tuple(v["at"]) for n, v in g.items() if P.is_point(v)}
    lines = ["CSB", "BPA", "AQC", "BLQ", "CLP", "CMP", "AMS", "ANS", "BNQ"]
    for i, x in enumerate(lines):
        g[f"l{i + 1}"] = P.norm(["line", "".join(P.order_on_line(list(x), m))])
    g.update(h1=eq([seg("A", "B")], [seg("B", "C")]), h2=eq([seg("B", "C")], [seg("C", "A")]),
             h3=eq([seg("C", "S")], [seg("B", "P")]), h4=eq([seg("B", "P")], [seg("A", "Q")]))
    return g


def _part(ref, *terms):
    """The conclusion of a proposition cited as a whole that speaks of these terms."""
    for k, f in enumerate(P.facts_of(ref.value)):
        if all(any(x in side for side in f[1:]) for x in terms):
            return pick(ref, f)
    raise AssertionError(terms)


def solve():
    # CS, BP, AQ less than half the side, or greater: the order of L, M, N on the three straight lines is then
    # reversed, and the angle of LMN at each is the exterior angle of a different side's triangle. Half the side
    # the item's data rule out: the three straight lines then meet in one point, and there is no triangle LMN.
    # Nothing else is open: a length cut off a side is less than the side, and the order is the same throughout
    # each of the two ranges.
    g, t1 = _trace(0.3)
    _, t2 = _trace(0.7)
    return g, [("equal_triangles", t1), ("equal_triangles_greater_parts", t2)]


def _trace(k):
    big = k > 0.5
    g = _fig(k)
    goal = [eq([seg("L", "N")], [seg("M", "N")]), eq([seg("L", "M")], [seg("M", "N")])]
    t, (A, B, C, P_, Q, S, L, M, N) = setup(g, *"ABCPQSLMN")
    t.plan(["less than half the side", "greater than half the side"], "greater than half the side" if big else "less than half the side",
           "whether the equal straight lines cut off are less or greater than half the side: L, M, N then lie on the three straight lines in one order or the reverse, and the angle of LMN at each is the exterior angle of a different triangle on a side",
           f"CS, BP, AQ are {'greater' if big else 'less'} than half the side")
    # the angles of the equilateral triangle are equal
    a1 = t.step("I.5", [t.g("h1")], "BA equals BC, so the angles BAC, BCA at the base are equal")
    a2 = t.step("I.5", [t.g("h2")], "CB equals CA, so the angles CBA, CAB at the base are equal")
    abc_acb = t.step("ax.trans", [a2, a1], "so the angle CBA equals the angle BCA")
    # the triangles ACS and CBP
    s1 = t.step("fig.same_angle", [B, C, A, S], "S is on CB, so the angle ACS is the angle ACB")
    s2 = t.step("fig.same_angle", [A, B, C, P_], "P is on BA, so the angle CBP is the angle CBA")
    s3 = t.step("ax.trans", [s1, abc_acb], "so the angle ACS equals the angle CBA")
    s4 = t.step("ax.trans", [s3, s2], "and so equals the angle CBP")
    t1 = t.step("I.4", [t.g("h2"), t.g("h3"), s4],
                "AC, CS equal CB, BP and contain equal angles: the triangles ACS and CBP are equal in every respect")
    car_bcp = _part(t1, ang("C", "A", "S"), ang("B", "C", "P"))
    # the triangles BAQ and CBP
    s5 = t.step("fig.same_angle", [C, A, B, Q], "Q is on AC, so the angle BAQ is the angle BAC")
    s6 = t.step("ax.trans", [s5, a2], "so the angle BAQ equals the angle CBA")
    s7 = t.step("ax.trans", [s6, s2], "and so equals the angle CBP")
    t2 = t.step("I.4", [t.g("h1"), t.g("h4"), s7],
                "BA, AQ equal CB, BP and contain equal angles: the triangles BAQ and CBP are equal in every respect")
    abq_bcp = _part(t2, ang("A", "B", "Q"), ang("B", "C", "P"))
    # the angle at M: the exterior angle AMP of the triangle AMC
    if not big:
        m1 = t.step("I.32.ext", [A, C, M, P_], "CM of the triangle AMC is produced to P: the exterior angle AMP equals the angles MAC, ACM together")
    else:
        m1 = t.step("I.32.ext", [C, A, M, S], "AM of the triangle AMC is produced to S: the exterior angle CMS equals the angles MAC, ACM together")
    em = "CMS" if big else "AMP"
    m2 = t.step("fig.same_angle", [S, A, C, M], "M is on AS, so the angle MAC is the angle SAC")
    m3 = t.step("ax.subst", [m1, m2], f"so the angle {em} is the angles CAS, ACM together", out=ang("M", "A", "C"))
    m4 = t.step("ax.subst", [m3, car_bcp], f"the angle CAS equals the angle BCP, so the angle {em} is the angles BCP, ACM together", out=ang("C", "A", "S"))
    m5 = t.step("fig.same_angle", [P_, C, A, M], "M is on CP, so the angle ACM is the angle ACP")
    m6 = t.step("ax.subst", [m4, m5], f"so the angle {em} is the angles BCP, ACP together", out=ang("A", "C", "M"))
    m7 = t.step("fig.ang_sum", [A, C, B, P_], "CP is within the angle ACB: the angle ACB is the angles ACP, PCB together")
    m8 = t.step("ax.trans", [m6, m7], f"so the angle {em} equals the angle ACB")
    if not big:
        m9 = t.step("fig.same_angle", [P_, M, A, L], "L is on MP, so the angle LMA is the angle PMA")
        m10 = t.step("fig.same_angle", [A, M, L, N], "N is on MA, so the angle LMN is the angle LMA")
    else:
        m9 = t.step("fig.same_angle", [C, M, S, L], "L is on MC, so the angle LMS is the angle CMS")
        m10 = t.step("fig.same_angle", [S, M, L, N], "N is on MS, so the angle LMN is the angle LMS")
    m11 = t.step("ax.trans", [m10, m9], f"so the angle LMN is the angle {em}")
    at_m = t.step("ax.trans", [m11, m8], "so the angle LMN equals the angle ACB")
    # the angle at L: the exterior angle CLQ of the triangle BLC
    if not big:
        l1 = t.step("I.32.ext", [C, B, L, Q], "BL of the triangle CBL is produced to Q: the exterior angle CLQ equals the angles LBC, BCL together")
    else:
        l1 = t.step("I.32.ext", [B, C, L, P_], "CL of the triangle CBL is produced to P: the exterior angle BLP equals the angles LBC, BCL together")
    el = "BLP" if big else "CLQ"
    l2 = t.step("fig.same_angle", [Q, B, C, L], "L is on BQ, so the angle LBC is the angle QBC")
    l3 = t.step("ax.subst", [l1, l2], f"so the angle {el} is the angles QBC, BCL together", out=ang("L", "B", "C"))
    l4 = t.step("fig.same_angle", [P_, C, B, L], "L is on CP, so the angle BCL is the angle BCP")
    l5 = t.step("ax.subst", [l3, l4], f"so the angle {el} is the angles QBC, BCP together", out=ang("B", "C", "L"))
    l6 = t.step("ax.subst", [l5, abq_bcp], f"the angle BCP equals the angle ABQ, so the angle {el} is the angles QBC, ABQ together", out=ang("B", "C", "P"))
    l7 = t.step("fig.ang_sum", [A, B, C, Q], "BQ is within the angle ABC: the angle ABC is the angles ABQ, QBC together")
    l8 = t.step("ax.trans", [l6, l7], f"so the angle {el} equals the angle ABC")
    if not big:
        l9 = t.step("fig.same_angle", [C, L, Q, M], "M is on LC, so the angle MLQ is the angle CLQ")
        l10 = t.step("fig.same_angle", [Q, L, M, N], "N is on LQ, so the angle MLN is the angle MLQ")
    else:
        l9 = t.step("fig.same_angle", [P_, L, B, M], "M is on LP, so the angle MLB is the angle PLB")
        l10 = t.step("fig.same_angle", [B, L, M, N], "N is on LB, so the angle MLN is the angle MLB")
    l11 = t.step("ax.trans", [l10, l9], f"so the angle MLN is the angle {el}")
    at_l = t.step("ax.trans", [l11, l8], "so the angle MLN equals the angle ABC")
    # the angle at N: the exterior angle BNS of the triangle ANB
    if not big:
        n1 = t.step("I.32.ext", [B, A, N, S], "AN of the triangle BAN is produced to S: the exterior angle BNS equals the angles NAB, ABN together")
    else:
        n1 = t.step("I.32.ext", [A, B, N, Q], "BN of the triangle BAN is produced to Q: the exterior angle ANQ equals the angles NAB, ABN together")
    en = "ANQ" if big else "BNS"
    n2 = t.step("fig.same_angle", [S, A, B, N], "N is on AS, so the angle NAB is the angle SAB")
    n3 = t.step("ax.subst", [n1, n2], f"so the angle {en} is the angles SAB, ABN together", out=ang("N", "A", "B"))
    n4 = t.step("fig.same_angle", [Q, B, A, N], "N is on BQ, so the angle ABN is the angle ABQ")
    n5 = t.step("ax.subst", [n3, n4], f"so the angle {en} is the angles SAB, ABQ together", out=ang("A", "B", "N"))
    n6 = t.step("ax.trans", [abq_bcp, car_bcp], "the angles ABQ and CAS each equal the angle BCP, so they are equal")
    n7 = t.step("ax.subst", [n5, n6], f"so the angle {en} is the angles SAB, CAS together", out=ang("A", "B", "Q"))
    n8 = t.step("fig.ang_sum", [B, A, C, S], "AS is within the angle BAC: the angle BAC is the angles BAS, SAC together")
    n9 = t.step("ax.trans", [n7, n8], f"so the angle {en} equals the angle BAC")
    if not big:
        n10 = t.step("fig.same_angle", [B, N, S, L], "L is on NB, so the angle LNS is the angle BNS")
        n11 = t.step("fig.same_angle", [S, N, L, M], "M is on NS, so the angle LNM is the angle LNS")
    else:
        n10 = t.step("fig.same_angle", [Q, N, A, L], "L is on NQ, so the angle LNA is the angle QNA")
        n11 = t.step("fig.same_angle", [A, N, L, M], "M is on NA, so the angle LNM is the angle LNA")
    n12 = t.step("ax.trans", [n11, n10], f"so the angle LNM is the angle {en}")
    at_n = t.step("ax.trans", [n12, n9], "so the angle LNM equals the angle BAC")
    # the triangle LMN is equiangular, so equilateral
    e1 = t.step("ax.trans", [at_m, abc_acb], "the angle LMN equals the angle ACB, which equals the angle CBA")
    e2 = t.step("ax.trans", [e1, at_l], "so the angles LMN and MLN are equal")
    e3 = t.step("ax.trans", [at_n, a2], "the angle LNM equals the angle BAC, which equals the angle CBA")
    e4 = t.step("ax.trans", [e3, at_l], "so the angles LNM and MLN are equal")
    t.step("I.6", [e2], "the angles at M and L of the triangle LMN are equal, so the sides NL, NM opposite them are equal")
    t.step("I.6", [e4], "the angles at N and L of the triangle LMN are equal, so the sides ML, MN opposite them are equal")
    g["goal"] = goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g, t
