"""Lemma (the converse of lem:rectangles_cut_off_by_perpendiculars, proved from Book I): in a triangle VPQ with the
angle at V acute, let F be the foot of the perpendicular from P on VQ; a point H of VP for which the rectangle VP, VH
equals the rectangle VQ, VF is the foot of the perpendicular from Q on VP. Were the angle VHQ less than a right angle,
the perpendicular from Q would fall on VP at J between V and H; were it greater, at J on VH produced beyond H;
either way the rectangle VP, VJ equals the rectangle VQ, VF (lem:rectangles_cut_off_by_perpendiculars), so equals
the rectangle VP, VH, though one of VH, VJ is a part of the other and its rectangle with VP is the less
(lem:rectangle_on_greater_straight_line_greater). So the angle VHQ is a right angle."""


def point_cutting_off_equal_rectangle_is_foot_of_perpendicular(t, V, Pv, Qv, F, H, rF, e, reason):
    """V, P, Q a triangle with the angle at V acute; F on VQ (between V and Q, or on VQ produced beyond Q) with the
    angle V F P a right angle (rF); H on the straight line VP, on the ray from V through P, which the trace knows;
    e: the rectangle VP, VH equals the rectangle VQ, VF. Returns the step concluding that the angle V H Q is a right
    angle."""
    v, p, q, f, h = (x.value["pt"] for x in (V, Pv, Qv, F, H))
    assert f != q
    with t.use("lem:point_cutting_off_equal_rectangle_is_foot_of_perpendicular", reason, inputs=[V, Pv, Qv, F, H, rF, e]):
        m = t.coords
        jn = fresh_names(t, 1)[0]
        named = list(dict.fromkeys([v, p, q, f, h]))
        foot = _pcoer_foot(m[q], m[v], m[p])
        dfoot = math.dist(m[v], foot)

        def figure(acute):
            # the supposed figure (not drawn to scale): H moved along VP so that the perpendicular from Q falls
            # between V and H (the angle VHQ acute) or beyond H (obtuse); H stays on the ray from V through P
            fg = {n: pt(n, *m[n]) for n in named}
            fg[h] = pt(h, *P.add_at(m[v], P.sub(m[p], m[v]), dfoot * (1.6 if acute else 0.6)))
            for a, b in ((v, p), (v, q), (p, f), (q, h)):
                fg["s" + a + b] = {"seg": "".join(sorted(a + b))}
            fg["l" + v + f + q] = P.line_fact(v, f, q)
            fg["l" + v + h + p] = P.line_fact(v, h, p)
            return fg

        def argue(acute):
            def run(sub, sup, args):
                e_, rF_ = args
                V_, P_, Q_, F_, H_ = (sub.g(n) for n in (v, p, q, f, h))
                J = sub.tool("c.I12", [Q_, V_, P_], jn, f"from {q} let fall {q}{jn} perpendicular on {v}{p}")
                rJ = pick(J, J.value["facts"][0])
                if not sub.drawn(q, jn):
                    sub.step("g.join", [Q_, J], f"join {q}{jn}")
                sqP = square_out(sub, v, p, q)
                sqQ = square_out(sub, v, q, p)
                w = rectangles_cut_off_by_perpendiculars(sub, V_, P_, Q_, F_, J, rF_, rJ, sqP, sqQ,
                        f"the perpendiculars {p}{f} on {v}{q} and {q}{jn} on {v}{p} cut off at {v} equal rectangles: the rectangle {v}{q}, {v}{f} equals the rectangle {v}{p}, {v}{jn}")
                w = sub.step("ax.trans", [e_, w], f"the rectangle {v}{p}, {v}{h} equals the rectangle {v}{q}, {v}{f}, which equals the rectangle {v}{p}, {v}{jn}")
                if acute:
                    g_ = rectangle_on_greater_straight_line_greater(sub, V_, J, H_, V_, P_,
                            f"{jn} lies between {v} and {h}: the rectangle {v}{h}, {v}{p} is greater than the rectangle {v}{jn}, {v}{p}")
                else:
                    g_ = rectangle_on_greater_straight_line_greater(sub, V_, H_, J, V_, P_,
                            f"{h} lies between {v} and {jn}: the rectangle {v}{jn}, {v}{p} is greater than the rectangle {v}{h}, {v}{p}")
                sub.step("ax.absurd", [g_, w], "but they are equal: impossible")
            return run
        na = t.suppose(gt(["R"], [ang(v, h, q)]), figure(True), [e, rF],
                       f"suppose the angle {v}{h}{q} were less than a right angle: the perpendicular from {q} on {v}{p} would fall between {v} and {h}",
                       argue(True))
        no = t.suppose(gt([ang(v, h, q)], ["R"]), figure(False), [e, rF],
                       f"suppose the angle {v}{h}{q} were greater than a right angle: the perpendicular from {q} on {v}{p} would fall beyond {h}",
                       argue(False))
        return t.step("ax.trichotomy", [no, na], f"the angle {v}{h}{q} is neither greater nor less than a right angle: it is a right angle")


def _pcoer_foot(p, a, b):
    w = P.sub(b, a)
    k = P.dot(P.sub(p, a), w) / P.dot(w, w)
    return (a[0] + k * w[0], a[1] + k * w[1])
