"""Lemma (Book V.11, read by rectangles): ratios which are the same with the same ratio are the same with one another.
A ratio of straight lines p : q is the same as r : s when the rectangle contained by p, s equals the rectangle
contained by q, r (the reading Book VI.16 gives, which Book I can state). If p1 : q1 is as p2 : q2, and p2 : q2 as
p3 : q3, then p1 : q1 is as p3 : q3: the rectangle p1, q3 equals the rectangle q1, p3.

Proved from Book I on a right angle at a point O taken apart from the figure: p1, p2, p3 are cut off on one arm
(OA1, OA2, OA3, I.3) and q1, q2, q3 on the other (OB1, OB2, OB3). Each right-angled triangle O Ai Bj is half the
rectangle contained by its sides (lem:right_triangle_half_rectangle_on_sides_about_right_angle), so equal rectangles give equal
triangles (Axiom 7). Equal triangles O A1 B2, O A2 B1 leave, when the common triangle at O is taken away, equal
triangles on one base on one side, so A1 B1 is parallel to A2 B2 (I.39); likewise A2 B2 is parallel to A3 B3, so
A1 B1 is parallel to A3 B3 (I.30), and the same steps backwards (I.37, Axiom 2) give the triangles O A1 B3, O A3 B1
equal, so the rectangles p1, q3 and q1, p3 (Axiom 6)."""


def _ratios_rect_eq(a, b, c, d):
    """The equality of the rectangle contained by the straight lines a, b with the one contained by c, d (each a
    straight line named by its two ends)."""
    return eq([P.rect(a[0], a[1], b[0], b[1])], [P.rect(c[0], c[1], d[0], d[1])])


def ratios_the_same_as_one_ratio_are_the_same(t, e1, e2, r1, r2, r3, reason):
    """r1, r2, r3: the ratios (p1, q1), (p2, q2), (p3, q3), each straight line named by its two ends (e.g. "AB").
    e1: the rectangle p1, q2 equals the rectangle q1, p2; e2: the rectangle p2, q3 equals the rectangle q2, p3.
    Returns the ref of: the rectangle p1, q3 equals the rectangle q1, p3."""
    (p1, q1), (p2, q2), (p3, q3) = r1, r2, r3
    assert P.one_fact(e1.value) == _ratios_rect_eq(p1, q2, q1, p2), "e1 is not the rectangle p1, q2 equal to q1, p2"
    assert P.one_fact(e2.value) == _ratios_rect_eq(p2, q3, q2, p3), "e2 is not the rectangle p2, q3 equal to q2, p3"
    m0 = t.coords
    ln = lambda u: P.dist(m0[u[0]], m0[u[1]])
    gap = lambda us: min(abs(ln(u) - ln(w)) for i, u in enumerate(us) for w in us[:i])
    if gap((p1, p2, p3)) < gap((q1, q2, q3)):
        # the arm whose three straight lines are the farther apart takes the first terms: each ratio read inversely
        (p1, q1), (p2, q2), (p3, q3) = (q1, p1), (q2, p2), (q3, p3)
        r1, r2, r3 = (p1, q1), (p2, q2), (p3, q3)
    with t.use("lem:ratios_the_same_as_one_ratio_are_the_same", reason, inputs=[e1, e2]):
        m = t.coords
        xs = [c[0] for c in m.values()]
        ys = [c[1] for c in m.values()]
        span = max(max(xs) - min(xs), max(ys) - min(ys), 0.2)
        o_at = (max(xs) + 0.25 * span, max(ys) + 0.25 * span)
        o, e, n_ = fresh_names(t, 3)
        O = t.step("g.point", [], f"take a point {o} apart from the figure", result=pt(o, *o_at))
        E = t.step("g.point", [], f"and a point {e} on one side of it", result=pt(e, o_at[0] - 0.3 * span, o_at[1]))
        t.step("g.join", [O, E], f"join {e}{o}")
        r_e = t.produce(E, O, f"produce {e}{o} beyond {o}")
        N = free_point(t, "c.I11", [O, O, E], n_, f"at {o} draw {o}{n_} at right angles to {o}{e}")
        rEON = pick(N, P.facts_of(N.value)[0])
        t.step("g.join", [O, N], f"join {o}{n_}")
        r_n = t.produce(N, O, f"produce {n_}{o} beyond {o}")
        R = dict(t.points)
        names_ = fresh_names(t, 6)
        A, B, eA, eB = {}, {}, {}, {}
        for i, (p, q) in enumerate((r1, r2, r3)):
            a_, b_ = names_[2 * i], names_[2 * i + 1]
            A[i] = t.tool("c.I3", [r_e, E, O, R[p[0]], R[p[1]]], a_,
                          f"on {e}{o} produced beyond {o} cut off {o}{a_} equal to {p}")
            eA[i] = pick(A[i], eq([seg(o, a_)], [seg(p[0], p[1])]))
            B[i] = t.tool("c.I3", [r_n, N, O, R[q[0]], R[q[1]]], b_,
                          f"on {n_}{o} produced beyond {o} cut off {o}{b_} equal to {q}")
            eB[i] = pick(B[i], eq([seg(o, b_)], [seg(q[0], q[1])]))
            R[a_], R[b_] = A[i], B[i]
        an = {i: A[i].value["pt"] for i in A}
        bn = {i: B[i].value["pt"] for i in B}
        # each point was cut off beyond O, on the arm produced: what the construction shows is not read again
        for ps, back in ((an, e), (bn, n_)):
            for i in ps:
                seen_ray(t, o, back, ps[i], "opposite")
                for j in ps:
                    if j != i:
                        seen_ray(t, o, ps[i], ps[j], "same")
        # the right angle at O between the arms the points are cut off on, carried to each pair of points
        r0 = _right_transfer(t, R, o, e, n_, an[0], bn[0], rEON)
        at_a = {0: r0}
        rights = {}

        def right(i, j):
            if i not in at_a:
                at_a[i] = _right_transfer(t, R, o, an[0], bn[0], an[i], bn[0], r0)
            if (i, j) not in rights:
                rights[(i, j)] = at_a[i] if j == 0 else _right_transfer(t, R, o, an[i], bn[0], an[i], bn[j], at_a[i])
            return rights[(i, j)]
        half = {}

        def tri_of(i, j):
            """The rectangle p_i, q_j as twice the triangle O A_i B_j."""
            if (i, j) not in half:
                a_, b_ = an[i], bn[j]
                for u, w in ((o, a_), (o, b_)):
                    if not t.drawn(u, w):
                        t.step("g.join", [R[u], R[w]], f"join {u}{w}")
                half[(i, j)] = right_triangle_half_rectangle_on_sides_about_right_angle(
                    t, A[i], O, B[j], right(i, j), [eA[i], eB[j]],
                    f"the triangle {o}{a_}{b_}, right-angled at {o}, is half the rectangle contained by {o}{a_}, {o}{b_}, that is by {(r1, r2, r3)[i][0]}, {(r1, r2, r3)[j][1]}")
            return half[(i, j)]

        def par_from(fact, i, j):
            """From the rectangle p_i, q_j equal to the rectangle q_i, p_j: A_i B_i parallel to A_j B_j."""
            x = t.step("ax.subst", [fact, tri_of(i, j)], f"the rectangle {(r1, r2, r3)[i][0]}, {(r1, r2, r3)[j][1]} is twice the triangle {o}{an[i]}{bn[j]}",
                       out=P.one_fact(tri_of(i, j).value)[1][0] if P.one_fact(tri_of(i, j).value)[1][0].startswith("r:") else P.one_fact(tri_of(i, j).value)[2][0])
            x = t.step("ax.subst", [x, tri_of(j, i)], f"and the rectangle {(r1, r2, r3)[i][1]}, {(r1, r2, r3)[j][0]} twice the triangle {o}{an[j]}{bn[i]}",
                       out=[s for s in P.one_fact(tri_of(j, i).value)[1:] if s[0].startswith("r:")][0][0])
            x = t.step("ax.halves", [x], f"halves of equals are equal: the triangles {o}{an[i]}{bn[j]}, {o}{an[j]}{bn[i]} are equal")
            ai, aj, bi, bj = an[i], an[j], bn[i], bn[j]
            near = i if P.between(m[o], m[ai], m[aj]) else j
            far = j if near == i else i
            an_, af, bn_, bf = an[near], an[far], bn[near], bn[far]
            # the triangle at O on the far points of each arm is the common triangle with the triangle on the near ones
            s1 = t.step("fig.area_split_tri", [R[bn_], R[o], R[af], R[an_]],
                        f"{an_} is on {o}{af}: the triangle {o}{af}{bn_} is the triangles {o}{an_}{bn_}, {an_}{af}{bn_}")
            s2 = t.step("fig.area_split_tri", [R[an_], R[o], R[bf], R[bn_]],
                        f"{bn_} is on {o}{bf}: the triangle {o}{an_}{bf} is the triangles {o}{an_}{bn_}, {an_}{bn_}{bf}")
            x = t.step("ax.subst", [x, s1], f"put the triangles {o}{an_}{bn_}, {an_}{af}{bn_} for {o}{af}{bn_}", out=tri(o, af, bn_))
            x = t.step("ax.subst", [x, s2], f"and {o}{an_}{bn_}, {an_}{bn_}{bf} for {o}{an_}{bf}", out=tri(o, an_, bf))
            x = t.step("ax.cancel", [x], f"take away the common triangle {o}{an_}{bn_}: the triangles {an_}{af}{bn_}, {an_}{bn_}{bf} on {an_}{bn_} are equal")
            apex = [R[af], R[bf]] if af in P.letters(x.value[1][0]) else [R[bf], R[af]]
            return t.step("I.39", [x, x, R[an_], R[bn_], R[an_], R[bn_]] + apex,
                          f"equal triangles on the same base {an_}{bn_}, on the same side of it: {af}{bf} is parallel to {an_}{bn_}")
        # each triangle at O halves its rectangle, read before the straight lines that close them are drawn
        for i, j in ((0, 1), (1, 0), (1, 2), (2, 1), (0, 2), (2, 0)):
            tri_of(i, j)
        for i, j in ((0, 1), (1, 0), (1, 2), (2, 1), (0, 2), (2, 0)):
            if not t.drawn(an[i], bn[j]):
                t.step("g.join", [R[an[i]], R[bn[j]]], f"join {an[i]}{bn[j]}")
        pa = par_from(e1, 0, 1)
        pb = par_from(e2, 1, 2)
        p13 = t.step("I.30", i30(t, pa, pb), f"{an[0]}{bn[0]} and {an[2]}{bn[2]} are both parallel to {an[1]}{bn[1]}, so to one another")
        # backwards: the triangles O A1 B3, O A3 B1 are equal
        for u, w in ((an[0], bn[0]), (an[2], bn[2])):
            if not t.drawn(u, w):
                t.step("g.join", [R[u], R[w]], f"join {u}{w}")
        near = 0 if P.between(m[o], m[an[0]], m[an[2]]) else 2
        far = 2 if near == 0 else 0
        an_, af, bn_, bf = an[near], an[far], bn[near], bn[far]
        for u, w in ((an_, bf), (af, bn_)):
            if not t.drawn(u, w):
                t.step("g.join", [R[u], R[w]], f"join {u}{w}")
        c1 = t.step("I.37", [p13, R[an_], R[bn_], R[af], R[bf]],
                    f"the triangles {an_}{bn_}{af}, {an_}{bn_}{bf} are on the same base {an_}{bn_} and in the same parallels: they are equal")
        c2 = t.step("ax.common_figure", [R[o], R[an_], R[bn_]], f"the triangle {o}{an_}{bn_} is common")
        c3 = t.step("ax.add", [c1, c2], f"add it to both",
                    result=eq([tri(an_, bn_, af), tri(o, an_, bn_)], [tri(an_, bn_, bf), tri(o, an_, bn_)]))
        s1 = t.step("fig.area_split_tri", [R[bn_], R[o], R[af], R[an_]],
                    f"{an_} is on {o}{af}: the triangle {o}{af}{bn_} is the triangles {o}{an_}{bn_}, {an_}{af}{bn_}")
        s2 = t.step("fig.area_split_tri", [R[an_], R[o], R[bf], R[bn_]],
                    f"{bn_} is on {o}{bf}: the triangle {o}{an_}{bf} is the triangles {o}{an_}{bn_}, {an_}{bn_}{bf}")
        c4 = t.step("ax.subst", [c3, s1], f"together the first make up the triangle {o}{af}{bn_}", result=eq([tri(o, af, bn_)], [tri(an_, bn_, bf), tri(o, an_, bn_)]))
        c5 = t.step("ax.subst", [c4, s2], f"and the others the triangle {o}{an_}{bf}: these are equal", result=eq([tri(o, af, bn_)], [tri(o, an_, bf)]))
        c6 = t.step("ax.doubles", [c5], f"doubles of equals are equal")
        h13, h31 = tri_of(0, 2), tri_of(2, 0)
        x = t.step("ax.subst", [c6, h13], f"twice the triangle {o}{an[0]}{bn[2]} is the rectangle {p1}, {q3}",
                   out=tri(o, an[0], bn[2]))
        return t.step("ax.subst", [x, h31], f"and twice the triangle {o}{an[2]}{bn[0]} is the rectangle {q1}, {p3}: the rectangles {p1}, {q3} and {q1}, {p3} are equal",
                      out=tri(o, an[2], bn[0]))
