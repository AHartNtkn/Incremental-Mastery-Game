"""Lemma: two triangles on one base PQ whose straight line (produced if need be) bisects the straight line UV
joining their vertices are equal. Proved from Book I by I.38: the triangles with the vertex P on the halves UE, EV
are equal, and so are those with the vertex Q; the triangles UPQ, VPQ are put together from them, by adding where
E falls between P and Q, by taking away where it falls on PQ produced."""


def triangles_on_one_base_whose_line_bisects_join_of_vertices_are_equal(t, U, V, Pp, Q, E, eUE, reason):
    """U, V on opposite sides of the straight line PQ; E on PQ (produced if need be) and on UV, with UE equal to EV
    (eUE). Returns the step concluding the triangles UPQ, VPQ equal."""
    u, v, p, q, e = (x.value["pt"] for x in (U, V, Pp, Q, E))
    with t.use("lem:triangles_on_one_base_whose_line_bisects_join_of_vertices_are_equal", reason,
               inputs=[U, V, Pp, Q, E, eUE]):
        m = t.coords
        R = {u: U, v: V, p: Pp, q: Q, e: E}

        def halves(X):
            """The triangles with the vertex X on the halves UE, EV, between the same parallels once the parallel to
            UV is drawn through X."""
            for y in (u, v):
                if not t.drawn(X, y):
                    t.step("g.join", [R[X], R[y]], f"join {X}{y}")
            n = trace_fresh(t, 1, prefer="KLMN")[0]
            K = free_point(t, "c.I31.line", [R[X], U, V], n,
                           f"through {X} draw {X}{n} parallel to {u}{v}, so that the triangles with the vertex {X} on "
                           f"{u}{v} lie between the same parallels")
            R[n] = K
            return t.step("I.38", [eUE, pick(K, P.par(X + n, u + v)), U, E, E, V, R[X], R[X]],
                          f"{u}{e} equals {e}{v}, in the one straight line {u}{v}: the triangles {X}{u}{e}, {X}{e}{v} "
                          f"with the vertex {X} are equal")
        if P.between(m[p], m[e], m[q]):
            s1, s2 = halves(p), halves(q)
            s3 = t.step("ax.add", [s1, s2], f"add the equal triangles {q}{u}{e}, {q}{e}{v} to the equal triangles {p}{u}{e}, {p}{e}{v}",
                        result=eq([tri(p, u, e), tri(q, u, e)], [tri(p, e, v), tri(q, e, v)]))
            s4 = t.step("fig.area_split_tri", [U, Pp, Q, E], f"{e} is on {p}{q}: the triangle {u}{p}{q} is the triangles {u}{p}{e}, {u}{e}{q}")
            s5 = t.step("fig.area_split_tri", [V, Pp, Q, E], f"and the triangle {v}{p}{q} is the triangles {v}{p}{e}, {v}{e}{q}")
            s6 = t.step("ax.subst", [s3, s4], f"the first two make up the triangle {u}{p}{q}", out=tri(p, u, e))
            return t.step("ax.subst", [s6, s5], f"and the other two the triangle {v}{p}{q}: the triangles {u}{p}{q}, {v}{p}{q} are equal",
                          out=tri(p, e, v))
        # E on PQ produced: the nearer end of PQ lies between the farther and E
        near, far = (q, p) if P.between(m[p], m[q], m[e]) else (p, q)
        s1, s2 = halves(far), halves(near)
        s3 = t.step("fig.area_split_tri", [U, R[far], E, R[near]],
                    f"{near} is on {far}{e}: the triangle {u}{far}{e} is the triangles {u}{far}{near}, {u}{near}{e}")
        s4 = t.step("fig.area_split_tri", [V, R[far], E, R[near]],
                    f"and the triangle {v}{far}{e} is the triangles {v}{far}{near}, {v}{near}{e}")
        s5 = t.step("ax.subst", [s1, s3], f"put the triangles {u}{far}{near}, {u}{near}{e} for {far}{u}{e}", out=tri(far, u, e))
        s6 = t.step("ax.subst", [s5, s4], f"and {v}{far}{near}, {v}{near}{e} for {far}{e}{v}", out=tri(far, e, v))
        return t.step("ax.subtract", [s6, s2], f"take away the equal triangles {near}{u}{e}, {near}{e}{v}: the triangles "
                      f"{u}{p}{q}, {v}{p}{q} are equal", result=eq([tri(u, p, q)], [tri(v, p, q)]))
