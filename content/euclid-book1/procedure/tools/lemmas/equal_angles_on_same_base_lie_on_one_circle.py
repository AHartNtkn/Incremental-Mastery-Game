"""Lemma (the converse of III.21): if a point Q on the same side of AB as P sees AB under an
angle equal to the angle APB, then Q lies on the circle through A, B, P. Proved by Book I
with lem:angles_in_same_segment_greater_than_semicircle_equal, by contradiction: were Q within the circle, AQ
produced would meet it at a point Q' with the angle AQ'B equal to APB, so to AQB, while AQB,
an exterior angle of the triangle BQQ', is greater than AQ'B (I.16); were Q without, AQ
would meet it at Q' between A and Q, and then the exterior angle AQ'B would be greater than
AQB (I.16) though equal to it. Neither within nor without, Q is on the circle (Def. 15)."""


def equal_angles_on_same_base_lie_on_one_circle(t, kc, F, A, B, Pp, Q, e_angles, oB, oP, at_in, at_out, reason=None,
                                               segment="greater", right=None):
    """kc: the circle about F drawn through A, with B and P on it (oB, oP: the steps saying so); Q on the
    same side of AB as P; e_angles: the angle AQB equals the angle APB. at_in, at_out: the places Q is
    drawn at in the two supposed figures (within the circle and without it, on the same side of AB as P;
    a supposed figure is not drawn to scale). Returns the step concluding Q is on kc.

    `segment`: the segment of kc on AB that P is in, which decides how the angle at P is compared with the angle at
    the point marked on the circle: "greater" than a semicircle (lem:angles_in_same_segment_greater_than_semicircle_equal), "less"
    (lem:angles_in_same_segment_less_than_semicircle_equal), or "semicircle", F on AB (both are right angles,
    lem:angle_in_semicircle_right; `right` is the step saying the angle APB is right)."""
    Fn, An, Bn, Pn, Qn = (x.value["pt"] for x in (F, A, B, Pp, Q))
    cn = "".join(kc.value["circle"])
    with t.use("lem:equal_angles_on_same_base_lie_on_one_circle",
               reason or f"{Qn} and {Pn} see {An}{Bn} under equal angles on the same side of it: {Qn} is on the circle through {An}, {Bn}, {Pn}",
               inputs=[kc, F, A, B, Pp, Q, e_angles, oB, oP] + ([right] if right is not None else [])):
        m = t.coords

        def figure(q_at):
            f = {n: pt(n, *m[n]) for n in (Fn, An, Bn, Pn)}
            f[Qn] = pt(Qn, *q_at)
            f["kc"] = {"circle": [Fn, An]}
            f.update(segs(An + Bn))
            return f

        def common(sub, args):
            ons = {Bn: args[1], Pn: args[2]}
            k_ = sub.g("kc")
            F_, A_, B_, P_, Q_ = (sub.g(x) for x in (Fn, An, Bn, Pn, Qn))
            return ons, k_, F_, A_, B_, P_, Q_

        def same(sub, ons, k_, F_, A_, B_, P_, X, args):
            # the angle APB equals the angle AXB, X marked on the circle on the same side of AB as P
            if segment == "greater":
                return angles_in_same_segment_greater_than_semicircle_equal(sub, k_, F_, A_, A_, B_, P_, X, ons)
            if segment == "less":
                return angles_in_same_segment_less_than_semicircle_equal(sub, k_, F_, A_, A_, B_, P_, X, ons)
            Xn = X.value["pt"]
            r = angle_in_semicircle_right(sub, k_, F_, A_, B_, X, f"{Fn} is on {An}{Bn}: the angle {An}{Xn}{Bn} in the semicircle is a right angle",
                                          ons={Bn: ons[Bn]})
            return sub.step("ax.trans", [args[3], r], f"the angles {An}{Pn}{Bn} and {An}{Xn}{Bn} are both right angles: they are equal")

        def within(sub, s_, args):
            ons, k_, F_, A_, B_, P_, Q_ = common(sub, args)
            Xn = fresh_names(sub, 1)[0]
            ray = sub.produce(A_, Q_, f"produce {An}{Qn} beyond {Qn}")
            x = ray_circle(sub.coords, An, Qn, Fn, An)
            X = sub.step("g.mark", [ray, k_, A_, Q_, F_, A_], f"mark {Xn}, where it meets the circle", result=pt(Xn, *x))
            sub.step("g.join", [B_, Q_], f"join {Bn}{Qn}")
            sub.step("g.join", [B_, X], f"join {Bn}{Xn}")
            e = same(sub, ons, k_, F_, A_, B_, P_, X, args)
            e = sub.step("ax.trans", [args[0], e], f"so the angle {An}{Qn}{Bn} equals the angle {An}{Xn}{Bn}")
            g16 = sub.step("I.16", [B_, X, Q_, A_], f"{Xn}{Qn} of the triangle {Bn}{Xn}{Qn} is produced to {An}: the exterior angle {Bn}{Qn}{An} is greater than each interior and opposite angle")
            s = sub.step("fig.same_angle", [A_, X, B_, Q_], f"{Qn} is on {Xn}{An}, so the angle {Bn}{Xn}{Qn} is the angle {Bn}{Xn}{An}")
            g16 = sub.step("ax.subst", [pick(g16, gt([ang(Bn, Qn, An)], [ang(Bn, Xn, Qn)])), s],
                           f"so the angle {An}{Qn}{Bn} is greater than the angle {An}{Xn}{Bn}", out=ang(Bn, Xn, Qn))
            sub.step("ax.absurd", [e, g16], "the same angle both equal to and greater than another: impossible")

        def without(sub, s_, args):
            ons, k_, F_, A_, B_, P_, Q_ = common(sub, args)
            Xn = fresh_names(sub, 1)[0]
            j = sub.step("g.join", [A_, Q_], f"join {An}{Qn}")
            x = ray_circle(sub.coords, An, Qn, Fn, An)
            X = sub.step("g.mark", [j, k_, A_, Q_, F_, A_], f"mark {Xn}, where it meets the circle", result=pt(Xn, *x))
            sub.step("g.join", [B_, Q_], f"join {Bn}{Qn}")
            sub.step("g.join", [B_, X], f"join {Bn}{Xn}")
            e = same(sub, ons, k_, F_, A_, B_, P_, X, args)
            e = sub.step("ax.trans", [args[0], e], f"so the angle {An}{Qn}{Bn} equals the angle {An}{Xn}{Bn}")
            g16 = sub.step("I.16", [B_, Q_, X, A_], f"{Qn}{Xn} of the triangle {Bn}{Qn}{Xn} is produced to {An}: the exterior angle {Bn}{Xn}{An} is greater than each interior and opposite angle")
            s = sub.step("fig.same_angle", [A_, Q_, B_, X], f"{Xn} is on {Qn}{An}, so the angle {Bn}{Qn}{Xn} is the angle {Bn}{Qn}{An}")
            g16 = sub.step("ax.subst", [pick(g16, gt([ang(Bn, Xn, An)], [ang(Bn, Qn, Xn)])), s],
                           f"so the angle {An}{Xn}{Bn} is greater than the angle {An}{Qn}{Bn}", out=ang(Bn, Qn, Xn))
            sub.step("ax.absurd", [e, g16], "the same angle both equal to and greater than another: impossible")

        carried = [e_angles, oB, oP] + ([right] if right is not None else [])
        n_in = t.suppose(["in", Qn, cn], figure(at_in), carried,
                         f"suppose {Qn} were within the circle", within)
        n_out = t.suppose(["out", Qn, cn], figure(at_out), carried,
                          f"suppose {Qn} were without the circle", without)
        a = t.step("def.circle", [kc, F, A, Q, n_in], f"{Qn} is not within the circle: {Fn}{Qn} is not less than the radius {Fn}{An}")
        b = t.step("def.circle", [kc, F, A, Q, n_out], f"{Qn} is not without the circle: {Fn}{Qn} is not greater than the radius {Fn}{An}")
        c = t.step("ax.trichotomy", [a, b], f"so {Fn}{Qn} equals the radius {Fn}{An}")
        return t.step("def.circle", [kc, F, A, Q, c], f"{Fn}{Qn} equals the radius: {Qn} is on the circle")

