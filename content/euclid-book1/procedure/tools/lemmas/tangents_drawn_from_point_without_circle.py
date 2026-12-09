"""Lemma (III.17, Euclid's construction, proved from Book I): from a point without a circle to draw the two
straight lines touching the circle. Join the point Z to the centre O, cutting the circle at E; about O through Z
describe a circle; at E draw the straight line at right angles to OZ, meeting that circle at G and H on either side
of OZ; OG and OH cut the given circle at T and S. The triangles OEG, OTZ have OE, OG equal to OT, OZ and the angle
at O common, so the angle OTZ equals the right angle OEG (I.4); ZT, at right angles to the radius OT at its end,
touches the circle (lem:line_at_right_angles_to_radius_at_its_end_touches), and so does ZS."""


def tangents_drawn_from_point_without_circle(t, k, O, A, Z, names=None, reason=None):
    """The circle k with centre O drawn through A; Z a point without it, the straight line OZ cutting it between O
    and Z. Draws the two straight lines touching k from Z, their points of contact named by `names` (two letters,
    else fresh). Returns, for each point of contact X in turn: (X, the step saying the angle OXZ is right, the step
    saying ZX touches k at X, the step saying OX equals OA). The points of contact are kept for the solution."""
    o, a, z = (x.value["pt"] for x in (O, A, Z))
    tt, ss = names or trace_fresh(t, 2, prefer="TS")
    out = []
    with t.use("lem:tangents_drawn_from_point_without_circle",
               reason or f"from {z}, without the circle, draw the two straight lines {z}{tt}, {z}{ss} touching it",
               inputs=[k, O, A, Z], keeps=[tt, ss]):
        m = t.coords
        e, n_, gg, hh = trace_fresh(t, 4, avoid=tt + ss, prefer="ENGH")
        sOZ = t.step("g.join", [O, Z], f"join {o}{z}") if not t.drawn(o, z) else None
        if sOZ is None:
            sOZ = t.segs.get("".join(sorted(o + z)))
        r = math.dist(m[o], m[a])
        d = math.dist(m[o], m[z])
        E0 = (m[o][0] + r * (m[z][0] - m[o][0]) / d, m[o][1] + r * (m[z][1] - m[o][1]) / d)
        E = t.step("g.mark", [sOZ, k, O, Z, O, A], f"mark {e} where {o}{z} cuts the circle", result=pt(e, *E0))
        eE = radius_to(t, k, O, A, E)
        kZ = t.step("g.circle", [O, Z], f"with centre {o} and distance {o}{z} describe a circle")
        R = math.dist(m[o], m[z])
        h = math.sqrt(R * R - r * r)
        w = P.sub(m[z], m[o])
        u = (-w[1] / d, w[0] / d)
        G0 = (E0[0] + h * u[0], E0[1] + h * u[1])
        H0 = (E0[0] - h * u[0], E0[1] - h * u[1])
        N = free_point(t, "c.I11", [E, O, Z], n_, f"at {e} draw {e}{n_} at right angles to {o}{z}", past=[G0])
        rN = pick(N, N.value["facts"][0])
        sEN = t.step("g.join", [E, N], f"join {e}{n_}")
        G = t.step("g.mark", [sEN, kZ, E, N, O, Z], f"mark {gg} where it meets the circle about {o} through {z}",
                   result=pt(gg, *G0))
        ray2 = t.produce(N, E, f"produce {n_}{e} beyond {e}")
        H = t.step("g.mark", [ray2, kZ, N, E, O, Z], f"mark {hh} where it meets the circle on the other side of {o}{z}",
                   result=pt(hh, *H0))
        for X_, xn, nm, X0 in ((G, gg, tt, G0), (H, hh, ss, H0)):
            sOX = t.step("g.join", [O, X_], f"join {o}{xn}")
            dx = math.dist(m[o], X0)
            T0 = (m[o][0] + r * (X0[0] - m[o][0]) / dx, m[o][1] + r * (X0[1] - m[o][1]) / dx)
            T = t.step("g.mark", [sOX, k, O, X_, O, A], f"mark {nm} where {o}{xn} cuts the circle", result=pt(nm, *T0))
            side = t.step("g.join", [Z, T], f"join {z}{nm}")
            # the angle OEX is right
            if X_ is G:
                x = t.step("fig.same_angle", [N, E, O, G], f"{xn} is on {e}{n_}, so the angle {o}{e}{xn} is the angle {o}{e}{n_}")
                rX = t.step("ax.trans", [rN, x], f"so the angle {o}{e}{xn} is a right angle")
            else:
                x = t.step("I.13", [O, E, N, H], f"{o}{e} stands on the straight line {n_}{hh}: the angles {o}{e}{n_}, "
                           f"{o}{e}{hh} together equal two right angles")
                x = t.step("ax.subst", [x, rN], f"the angle {o}{e}{n_} is a right angle", out=ang(o, e, n_))
                rX = t.step("ax.cancel", [x], f"take a right angle from both: the angle {o}{e}{hh} is a right angle")
            eT = radius_to(t, k, O, A, T)
            eTE = t.step("ax.trans", [eT, eE], f"{o}{nm} and {o}{e} both equal the radius {o}{a}: they are equal")
            eX = t.step("def.circle", [kZ, O, Z, X_], f"{xn} is on the circle about {o} through {z}: {o}{xn} equals {o}{z}")
            s1 = t.step("fig.same_angle", [X_, O, E, T], f"{nm} is on {o}{xn}, so the angle {e}{o}{nm} is the angle {e}{o}{xn}")
            s2 = t.step("fig.same_angle", [E, O, T, Z], f"{e} is on {o}{z}, so the angle {nm}{o}{z} is the angle {nm}{o}{e}")
            s3 = t.step("ax.trans", [s1, s2], f"so the angle {e}{o}{xn} equals the angle {nm}{o}{z}")
            k4 = t.step("I.4", [eTE, eX, s3],
                        f"{o}{e}, {o}{xn} equal {o}{nm}, {o}{z} and contain equal angles: the triangles {o}{e}{xn} and "
                        f"{o}{nm}{z} are equal in every respect")
            x = pick(k4, eq([ang(o, e, xn)], [ang(o, nm, z)]))
            rT = t.step("ax.trans", [rX, x], f"so the angle {o}{nm}{z} equals the right angle {o}{e}{xn}: it is a right angle")
            touch = line_at_right_angles_to_radius_at_its_end_touches(
                t, k, O, A, T, Z, side, rT, z, 0.5, to_radius=eT,
                reason=f"{z}{nm} is at right angles to the radius {o}{nm} at its end {nm}: it touches the circle at {nm}")
            out.append((T, rT, touch, eT))
    return [(t.points[x[0].value["pt"]],) + x[1:] for x in out]
