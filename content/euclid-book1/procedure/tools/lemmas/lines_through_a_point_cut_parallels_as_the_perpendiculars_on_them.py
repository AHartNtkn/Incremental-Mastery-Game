"""Lemma (Book VI.4 for parallels, read by rectangles as DOMAIN.md reads a proportion): two straight lines through a
point K meet two parallel straight lines, the one at A and s, the other at B and x (K, A, B on one straight line,
K, s, x on the other); KK' and KK'' are the perpendiculars from K on the parallels. Then As is to Bx as KK' is to
KK'': the rectangle As, KK'' equals the rectangle Bx, KK'.

Proved from Book I. The triangles KAx, KBs are equal: with the triangles on As (or on Bx) between the parallels,
which are equal (I.37), they make up equal wholes, or are left from equal wholes when a common triangle is taken
away. Through s draw the parallel to KB, meeting Bx at s'; ABs's is a parallelogram, so Bs' equals As (I.34), and the
triangle KBs' equals the triangle KBs, on the base KB and in the same parallels (I.37). The triangle KBs' has the
height KK'' on its base Bs', so twice it is the rectangle Bs', KK'', that is As, KK''
(lem:triangle_half_rectangle_of_base_and_height). Likewise, through x the parallel to KA meeting As at x', twice the
triangle KAx', which equals KAx, is the rectangle Bx, KK'. So both rectangles are twice the one triangle KAx."""


def lines_through_a_point_cut_parallels_as_the_perpendiculars_on_them(t, K, A, B, s, x, par, K1, r1, K2, r2, reason):
    """K, A, B on one straight line and K, s, x on another (each point apart from K); par: As parallel to Bx (any
    statement of those two straight lines); K1 the foot of the perpendicular from K on the straight line As (r1: a
    right angle at K1 between K1K and that line), K2 the foot of the one on Bx (r2). Returns the ref of: the
    rectangle As, KK2 equals the rectangle Bx, KK1."""
    k, a, b, s_, x_, k1, k2 = (r.value["pt"] for r in (K, A, B, s, x, K1, K2))
    with t.use("lem:lines_through_a_point_cut_parallels_as_the_perpendiculars_on_them", reason,
               inputs=[K, A, B, s, x, par, K1, r1, K2, r2]):
        m = t.coords
        R = dict(t.points)
        for u, w in ((a, s_), (b, x_), (k, a), (k, b), (k, s_), (k, x_), (a, x_), (b, s_)):
            if not t.drawn(u, w):
                t.step("g.join", [R[u], R[w]], f"join {u}{w}")
        # the triangles KAx and KBs are equal
        if P.between(m[a], m[k], m[b]):
            c1 = t.step("I.37", [par, A, s, x, B], f"the triangles {a}{s_}{x_}, {a}{s_}{b} are on the same base {a}{s_} and in the same parallels: they are equal")
            d1 = t.step("fig.area_split_tri", [A, s, x, K], f"{k} is on {s_}{x_}: the triangle {a}{s_}{x_} is the triangles {a}{s_}{k}, {a}{k}{x_}")
            d2 = t.step("fig.area_split_tri", [s, A, B, K], f"{k} is on {a}{b}: the triangle {s_}{a}{b} is the triangles {s_}{a}{k}, {s_}{k}{b}")
            y = t.step("ax.subst", [c1, d1], f"put the triangles {a}{s_}{k}, {a}{k}{x_} for {a}{s_}{x_}", out=tri(a, s_, x_))
            y = t.step("ax.subst", [y, d2], f"and {s_}{a}{k}, {s_}{k}{b} for {s_}{a}{b}", out=tri(a, b, s_))
            t1 = t.step("ax.cancel", [y], f"take away the common triangle {a}{k}{s_}: the triangles {k}{a}{x_}, {k}{b}{s_} are equal")
        else:
            # K without the parallels: the triangles on the base on the nearer parallel, with the triangle at K added
            if P.between(m[k], m[a], m[b]):
                n1, n2, f1, f2, pn = a, s_, b, x_, (A, s, B, x)
            else:
                n1, n2, f1, f2, pn = b, x_, a, s_, (B, x, A, s)
            N1, N2, F1, F2 = pn
            c1 = t.step("I.37", [par, N1, N2, F1, F2], f"the triangles {n1}{n2}{f1}, {n1}{n2}{f2} are on the same base {n1}{n2} and in the same parallels: they are equal")
            d1 = t.step("fig.area_split_tri", [N2, K, F1, N1], f"{n1} is on {k}{f1}: the triangle {k}{f1}{n2} is the triangles {k}{n1}{n2}, {n1}{f1}{n2}")
            d2 = t.step("fig.area_split_tri", [N1, K, F2, N2], f"{n2} is on {k}{f2}: the triangle {k}{n1}{f2} is the triangles {k}{n1}{n2}, {n1}{n2}{f2}")
            c2 = t.step("ax.common_figure", [K, N1, N2], f"the triangle {k}{n1}{n2} is common")
            y = t.step("ax.add", [c1, c2], "add it to both",
                       result=eq([tri(n1, n2, f1), tri(k, n1, n2)], [tri(n1, n2, f2), tri(k, n1, n2)]))
            y = t.step("ax.subst", [y, d1], f"together the first make up the triangle {k}{f1}{n2}", result=eq([tri(k, f1, n2)], [tri(n1, n2, f2), tri(k, n1, n2)]))
            t1 = t.step("ax.subst", [y, d2], f"and the others the triangle {k}{n1}{f2}: the triangles {k}{a}{x_}, {k}{b}{s_} are equal",
                        result=eq([tri(k, f1, n2)], [tri(k, n1, f2)]))
        # each triangle moved along KAB onto the other parallel, its base made equal to the other part cut off
        sp, xp = fresh_names(t, 2, avoid=set(m))

        def moved(V, W, U, Z, name, Kf, rf):
            """V on the straight line As or Bx, W the point of KAB on it, U the point of KAB on the other parallel, Z
            the other point there: through V the parallel to KAB meets the parallel UZ at `name`; UW V name is a
            parallelogram, so U name equals WV, and the triangle K U name equals K U V; twice it is the rectangle
            W V, K Kf. Returns (the triangles' equality, the rectangle equal to the triangle K U name twice)."""
            v, w, u, z = (r.value["pt"] for r in (V, W, U, Z))
            N, f, _ = parallel_meet(t, V, K, U, U, Z, name, None,
                                    line_reason=f"through {v} draw a straight line parallel to {k}{u}")
            R[name] = N
            g1 = t.step("fig.par_on_line", [f, U, K, W], f"{w} is on {k}{u}: {v}{name} is parallel to {w}{u}")
            g2 = t.step("fig.par_on_line", [par, U, Z, N], f"{name} is on {u}{z}: {u}{name} is parallel to {w}{v}")
            pg = t.step("def.parallelogram_from", [W, U, N, V, g1, g2],
                        f"{w}{u} is parallel to {v}{name} and {u}{name} to {w}{v}: {w}{u}{name}{v} is a parallelogram")
            o34 = t.step("I.34", [pg], f"the opposite sides of the parallelogram {w}{u}{name}{v} are equal: {u}{name} equals {w}{v}")
            eN = pick(o34, eq([seg(u, name)], [seg(w, v)]))
            if not t.drawn(k, name):
                t.step("g.join", [K, N], f"join {k}{name}")
            e = t.step("I.37", [f, K, U, V, N], f"the triangles {k}{u}{v}, {k}{u}{name} are on the same base {k}{u} and in the same parallels: they are equal")
            h = triangle_half_rectangle_of_base_and_height(
                t, U, N, K, Kf, rf, f"the triangle {k}{u}{name} has the height {k}{Kf.value['pt']} on its base {u}{name}: twice it is the "
                f"rectangle {u}{name}, {k}{Kf.value['pt']}, that is {w}{v}, {k}{Kf.value['pt']}", sides=[eN])
            return e, h

        e1, h1 = moved(s, A, B, x, sp, K2, r2)
        e2, h2 = moved(x, B, A, s, xp, K1, r1)
        y = t.step("ax.trans", [e1, t1], f"so the triangle {k}{b}{sp} equals the triangle {k}{a}{x_}")
        y = t.step("ax.trans", [y, e2], f"which equals the triangle {k}{a}{xp}")
        y = t.step("ax.doubles", [y], "doubles of equals are equal")
        y = t.step("ax.subst", [y, h1], f"twice the triangle {k}{b}{sp} is the rectangle {a}{s_}, {k}{k2}", out=tri(k, b, sp))
        return t.step("ax.subst", [y, h2], f"and twice the triangle {k}{a}{xp} the rectangle {b}{x_}, {k}{k1}: these rectangles are equal",
                      out=tri(k, a, xp))
