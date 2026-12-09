"""Lemma (Book III.18, proved from Book I): a straight line touching a circle is at right angles to the
straight line drawn from the centre to the point of contact.

tangent_at_right_angles_to_radius(t, k, O, P, T, U, W, touch, reason, radius=None): the circle k has centre O and was drawn through P; the
straight line TU touches it at T (the fact `touch`, ["touch", "OP", "TU"]); W is a point of TU other than T
(W may be U); `radius`, where T is not P, is the step that found OT equal to OP, if the solution has it
already (else the lemma finds it). Returns the ref of the conclusion
that the angle OTW is a right angle.

The proof is III.18's, by Book I alone: if the angle OTW were less than a right angle, the perpendicular from
O on TW would fall on TW at a point F other than T; the angle OFT is right, so greater than OTF, and OT, the
radius, would be greater than OF (I.19): F would be within the circle, but every point of a touching line
other than T is not within it (III Def. 2). If OTW were greater than a right angle, the perpendicular would
fall on WT produced, OTF would be less than a right angle (I.13), and the same follows."""


def tangent_at_right_angles_to_radius(t, k, O, P, T, U, W, touch, reason, radius=None):
    o, p, tt, u, w = (x.value["pt"] for x in (O, P, T, U, W))
    with t.use("lem:tangent_at_right_angles_to_radius", reason,
               inputs=[k, O, P, T, U, W, touch] + ([radius] if radius is not None else [])):
        if not t.drawn(o, tt):
            # the radius to the contact may be drawn already where the lemma is used
            t.step("g.join", [O, T], f"join {o}{tt}")
        if tt != p and radius is None:
            radius = t.step("def.circle", [k, O, P, T], f"{tt} is on the circle with centre {o} through {p}, so {o}{tt} equals {o}{p}")
        (f,) = fresh_names(t, 1)

        def figure(obtuse):
            fg = {o: pt(o, 0.2, 0.2), tt: pt(tt, 0.45, 0.25) if obtuse else pt(tt, 0.6, 0.2)}
            wv = (0.75, 0.75) if obtuse else (0.45, 0.75)
            fg[w] = pt(w, *wv)
            if u != w:
                T0 = fg[tt]["at"]
                fg[u] = pt(u, T0[0] + 1.5 * (wv[0] - T0[0]), T0[1] + 1.5 * (wv[1] - T0[1]))
            if p != tt:
                fg[p] = pt(p, 0.05, 0.45)
            fg["k"] = {"circle": [o, p]}
            return fg

        def close(sub, gt_rad, args):
            """OT greater than OF, with F a point of the touching line: F would be within the circle."""
            O_, P_, T_, U_ = (sub.g(x) for x in (o, p, tt, u))
            F_ = sub.points[f]
            if radius is not None:
                gt_rad = sub.step("ax.subst", [gt_rad, args[1]], f"{o}{tt} equals {o}{p}, the radius: so {o}{p} would be greater than {o}{f}",
                                  out=seg(o, tt))
            d = sub.step("def.III.2", [args[0], T_, U_, F_],
                         f"{tt}{u} touches the circle at {tt}, and {f} is a point of it other than {tt}: {f} is not within the circle")
            n = sub.step("def.circle", [sub.g("k"), O_, P_, F_, d], f"so {o}{f} is not less than {o}{p}, the radius")
            sub.step("ax.absurd", [gt_rad, n], f"but {o}{f} would be less than the radius: impossible")

        def acute(sub, s_, args):
            O_, T_, W_ = (sub.g(x) for x in (o, tt, w))
            F_ = sub.tool("c.I12", [O_, T_, W_], f, f"from {o} draw {o}{f} perpendicular to {tt}{w}")
            r = pick(F_, F_.value["facts"][0])
            a = sub.step("fig.same_angle", [W_, T_, O_, F_], f"{f} is on {tt}{w}: the angle {o}{tt}{w} is the angle {o}{tt}{f}")
            s1 = sub.step("ax.subst", [s_, a], f"so a right angle would be greater than the angle {o}{tt}{f}", out=ang(o, tt, w))
            s2 = sub.step("ax.subst", [s1, r], f"the angle {o}{f}{tt} is a right angle: so it would be greater than the angle {o}{tt}{f}", out="R")
            s3 = sub.step("I.19", [s2], f"the greater angle of the triangle {o}{tt}{f} has the greater side opposite it: {o}{tt} would be greater than {o}{f}")
            close(sub, s3, args)

        def obtuse(sub, s_, args):
            O_, T_, W_ = (sub.g(x) for x in (o, tt, w))
            F_ = sub.tool("c.I12", [O_, T_, W_], f, f"from {o} draw {o}{f} perpendicular to {w}{tt} produced")
            r = pick(F_, F_.value["facts"][0])
            s1 = sub.step("I.13", [O_, T_, W_, F_], f"{o}{tt} stands on the straight line {w}{f}: the angles {o}{tt}{w}, {o}{tt}{f} together equal two right angles")
            c = sub.step("ax.common", [O_, T_, F_], f"the angle {o}{tt}{f} equals itself")
            s2 = sub.step("ax.add_unequal", [s_, c],
                          f"add the angle {o}{tt}{f} to both: the angles {o}{tt}{w}, {o}{tt}{f} together would be greater than a right angle and the angle {o}{tt}{f}")
            s3 = sub.step("ax.subst", [s2, s1], f"those two angles are two right angles: two right angles would be greater than a right angle and the angle {o}{tt}{f}",
                          out=ang(o, tt, w))
            s4 = sub.step("ax.cancel", [s3], f"take a right angle from both: a right angle would be greater than the angle {o}{tt}{f}")
            s5 = sub.step("ax.subst", [s4, r], f"the angle {o}{f}{tt} is a right angle: so it would be greater than the angle {o}{tt}{f}", out="R")
            s6 = sub.step("I.19", [s5], f"the greater angle of the triangle {o}{tt}{f} has the greater side opposite it: {o}{tt} would be greater than {o}{f}")
            close(sub, s6, args)

        carried = [touch] + ([radius] if radius is not None else [])
        na = t.suppose(gt(["R"], [ang(o, tt, w)]), figure(False), carried,
                       f"suppose the angle {o}{tt}{w} were less than a right angle", acute)
        no = t.suppose(gt([ang(o, tt, w)], ["R"]), figure(True), carried,
                       f"suppose the angle {o}{tt}{w} were greater than a right angle", obtuse)
        return t.step("ax.trichotomy", [no, na],
                      f"the angle {o}{tt}{w} is neither greater nor less than a right angle: it is a right angle")
