"""Lemma: in a four-sided figure with two opposite angles equal, the diagonal joining them, if it bisects the other
diagonal, is bisected by it. Proved from Book I: were one part of it greater, cut off from that part a part equal
to the other; the figure with the point cut off for a corner has its diagonals bisecting one another, so it is a
parallelogram (lem:quadrilateral_with_bisecting_diagonals_is_parallelogram) and its angle at that point equals the
opposite angle (I.34), so equals the angle at the end of the greater part; but the point lies within the triangle on
the other diagonal with that end for vertex, and so the angle at it is the greater (I.21)."""


def diagonal_joining_equal_opposite_angles_bisecting_other_is_bisected_by_it(t, A, B, C, D, E, eA, eBE, reason):
    """ABCD a four-sided figure (corners in order) with the angles DAB, BCD equal (eA), its diagonals AC, BD
    cutting at E, and BE equal to ED (eBE). Returns the step concluding AE equal to EC."""
    a, b, c, d, e = (x.value["pt"] for x in (A, B, C, D, E))
    with t.use("lem:diagonal_joining_equal_opposite_angles_bisecting_other_is_bisected_by_it", reason,
               inputs=[A, B, C, D, E, eA, eBE]):
        m = t.coords
        (w,) = trace_fresh(t, 1, prefer="FGHK")

        def supposed(big, small):
            # drawn as supposed: the part from E to `big` half as long again as the part to `small`
            f = {k: pt(k, *m[k]) for k in (a, b, c, d, e)}
            f[big] = pt(big, *P.add_at(m[e], P.sub(m[big], m[e]), 1.5 * P.dist(m[small], m[e])))
            f.update(segs(a + b, b + c, c + d, d + a, a + c, b + d))
            return f

        def argue(big, small):
            def go(sub, s_, args):
                eA_, eBE_ = args
                S = {k: sub.g(k) for k in (a, b, c, d, e)}
                W = sub.tool("c.I3.on", [S[big], S[e], S[e], S[small], s_], w,
                             f"{e}{big} is greater than {e}{small}: from {e}{big} cut off {e}{w} equal to {e}{small}")
                S[w] = W
                for x in (b, d):
                    sub.step("g.join", [W, S[x]], f"join {w}{x}")
                ew = pick(W, eq([seg(e, w)], [seg(e, small)]))
                # the figure W B small D in order: its diagonals W small and BD cut at E and bisect one another
                pg = quadrilateral_with_bisecting_diagonals_is_parallelogram(
                    sub, W, S[b], S[small], S[d], S[e], ew, eBE_,
                    f"{w}{e} equals {e}{small} and {b}{e} equals {e}{d}: the diagonals of {w}{b}{small}{d} bisect one "
                    f"another, so it is a parallelogram")
                k = sub.step("I.34", [pg], f"the opposite angles of the parallelogram {w}{b}{small}{d} are equal: the "
                             f"angle {b}{w}{d} equals the angle {b}{small}{d}")
                x = sub.step("ax.trans", [pick(k, eq([ang(b, w, d)], [ang(b, small, d)])), eA_],
                             f"and the angle {b}{small}{d} equals the angle {b}{big}{d}: so the angle {b}{w}{d} equals "
                             f"the angle {b}{big}{d}")
                y = sub.step("I.21", [S[big], S[b], S[d], W],
                             f"{w} lies within the triangle {big}{b}{d}, on {e}{big}: the angle {b}{w}{d} is greater than "
                             f"the angle {b}{big}{d}")
                sub.step("ax.absurd", [x, pick(y, gt([ang(b, w, d)], [ang(b, big, d)]))],
                         f"the angle {b}{w}{d} cannot both equal and be greater than the angle {b}{big}{d}: impossible")
            return go
        carried = [eA, eBE]
        n1 = t.suppose(gt([seg(a, e)], [seg(e, c)]), supposed(a, c), carried, f"suppose {a}{e} were greater than {e}{c}", argue(a, c))
        n2 = t.suppose(gt([seg(e, c)], [seg(a, e)]), supposed(c, a), carried, f"suppose {e}{c} were greater than {a}{e}", argue(c, a))
        return t.step("ax.trichotomy", [n1, n2], f"{a}{e} is neither greater nor less than {e}{c}: they are equal")
