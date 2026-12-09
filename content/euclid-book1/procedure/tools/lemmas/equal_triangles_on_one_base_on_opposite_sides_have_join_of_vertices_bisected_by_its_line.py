"""Lemma: equal triangles UPQ, VPQ on one base PQ and on opposite sides of it have the straight line UV joining
their vertices bisected by the straight line PQ (produced if need be). Proved from Book I: were one part of UV
greater, the part of it equal to the other cut off from it would give a triangle on PQ equal to the triangle on PQ
with the vertex at its end (lem:triangles_on_one_base_whose_line_bisects_join_of_vertices_are_equal), on the same
side; equal triangles on one base and on one side are between the same parallels (I.39), and that parallel would
meet PQ."""


def equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line(t, U, V, Pp, Q, E, eT, reason):
    """U, V on opposite sides of the straight line PQ, E where UV meets it (produced if need be), and the triangles
    UPQ, VPQ equal (eT). Returns the step concluding UE equal to EV."""
    u, v, p, q, e = (x.value["pt"] for x in (U, V, Pp, Q, E))
    with t.use("lem:equal_triangles_on_one_base_on_opposite_sides_have_join_of_vertices_bisected_by_its_line", reason,
               inputs=[U, V, Pp, Q, E, eT]):
        m = t.coords
        (w,) = trace_fresh(t, 1, prefer="FGHK")

        def supposed(big, small):
            # drawn as supposed: the part from E to `big` half as long again as the part to `small`
            f = {k: pt(k, *m[k]) for k in (u, v, p, q, e)}
            f[big] = pt(big, *P.add_at(m[e], P.sub(m[big], m[e]), 1.5 * P.dist(m[small], m[e])))
            # the straight lines drawn among these points, and UV and PQ
            f.update(segs(u + v, p + q, *[x + y for x in (u, v) for y in (p, q) if t.drawn(x, y)]))
            return f

        def argue(big, small):
            def go(sub, s_, args):
                (eq_,) = args
                S = {k: sub.g(k) for k in (u, v, p, q, e)}
                W = sub.tool("c.I3.on", [S[big], S[e], S[e], S[small], s_], w,
                             f"{e}{big} is greater than {e}{small}: from {e}{big} cut off {e}{w} equal to {e}{small}")
                sub.step("g.join", [S[p], W], f"join {p}{w}")
                sub.step("g.join", [S[q], W], f"join {q}{w}")
                ew = pick(W, eq([seg(e, w)], [seg(e, small)]))
                a1 = triangles_on_one_base_whose_line_bisects_join_of_vertices_are_equal(
                    sub, W, S[small], S[p], S[q], S[e], ew,
                    f"{p}{q} bisects {w}{small} at {e}: the triangles {w}{p}{q}, {small}{p}{q} are equal")
                a2 = sub.step("ax.trans", [a1, eq_], f"so the triangle {w}{p}{q} equals the triangle {big}{p}{q}")
                apex = [S[big], W] if w in P.letters(a2.value[2][0]) else [W, S[big]]
                a3 = sub.step("I.39", [a2, a2, S[p], S[q], S[p], S[q]] + apex,
                              f"the equal triangles {big}{p}{q}, {w}{p}{q} are on the same base {p}{q} and on the same side "
                              f"of it: {big}{w} is parallel to {p}{q}")
                S[w] = W
                sub.step("def.I.23", [a3, S[e]] + [S[c] for L in a3.value[1:] for c in L],
                         f"but {big}{w} produced meets {p}{q} at {e}, and parallels never meet: impossible")
            return go
        n1 = t.suppose(gt([seg(u, e)], [seg(e, v)]), supposed(u, v), [eT], f"suppose {u}{e} were greater than {e}{v}", argue(u, v))
        n2 = t.suppose(gt([seg(e, v)], [seg(u, e)]), supposed(v, u), [eT], f"suppose {e}{v} were greater than {u}{e}", argue(v, u))
        return t.step("ax.trichotomy", [n1, n2], f"{u}{e} is neither greater nor less than {e}{v}: they are equal")
