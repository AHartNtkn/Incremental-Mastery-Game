"""Lemma (from III Def. 2 and III.18, proved by Book I alone): a straight line touching a circle meets it at the
point of contact only; any other point of the touching line is not on the circle.

touching_line_meets_circle_only_at_contact(t, k, C, A, T, U, X, touch, line, reason, radius=None): the circle k
has centre C and was drawn through A; the straight line TU touches it at T (the fact `touch`,
["touch", "CA", "TU"]); X is a point of the straight line TU other than T, and `line` is the fact that T, U and X
lie on one straight line; `radius`, where T is not A, is the step that found CT equal to CA, if the solution has
it already. Returns the ref of the conclusion that X is not on the circle.

The proof: were X on the circle, CX and CT would be radii, so equal, and the angles CTX, CXT at the base of the
triangle CTX equal (I.5); but the touching line is at right angles to the radius CT (III.18, proved from Book I in
tangent_at_right_angles_to_radius), so the angle CXT would be a right angle too, and two angles of the triangle
would make two right angles, which I.17 denies."""


def touching_line_meets_circle_only_at_contact(t, k, C, A, T, U, X, touch, line, reason, radius=None):
    c, a, tt, u, x = (p.value["pt"] for p in (C, A, T, U, X))
    cn = c + a
    with t.use("lem:touching_line_meets_circle_only_at_contact", reason,
               inputs=[k, C, A, T, U, X, touch, line] + ([radius] if radius is not None else [])):

        def figure():
            # the supposed figure: X on the touching line beyond T from U, and (as supposed) on the circle
            fg = {c: pt(c, 0.5, 0.55), tt: pt(tt, 0.5, 0.3), u: pt(u, 0.15, 0.3), x: pt(x, 0.8, 0.3)}
            if a != tt:
                fg[a] = pt(a, 0.25, 0.42)
                fg[tt] = dict(fg[tt], on=[{"circle": [c, a]}])
            fg["k"] = {"circle": [c, a]}
            fg["l1"] = ["line", u + tt + x]
            return fg

        def argue(sub, sup, args):
            K_ = sub.g("k")
            C_, A_, T_, U_, X_ = (sub.g(p) for p in (c, a, tt, u, x))
            touch_ = args[0]
            rX = sub.step("def.circle", [K_, C_, A_, X_, sup], f"{x} would be on the circle: {c}{x} would equal {c}{a}, the radius")
            if tt == a:
                e = rX
            else:
                rT = args[1] if radius is not None else \
                    sub.step("def.circle", [K_, C_, A_, T_], f"{tt} is on the circle: {c}{tt} equals {c}{a}")
                e = sub.step("ax.trans", [rT, rX], f"{c}{tt} and {c}{x} would both equal the radius {c}{a}: they would be equal")
            right = tangent_at_right_angles_to_radius(
                sub, K_, C_, A_, T_, U_, X_, touch_,
                f"{tt}{u} touches the circle at {tt}, so it is at right angles to the radius {c}{tt}: the angle {c}{tt}{x} is a right angle",
                radius=None if tt == a else (args[1] if radius is not None else rT))
            sub.step("g.join", [C_, X_], f"join {c}{x}")
            base = sub.step("I.5", [e], f"{c}{tt} would equal {c}{x}: the angles {c}{tt}{x} and {c}{x}{tt} at the base of the triangle {c}{tt}{x} would be equal")
            s1 = sub.step("I.17", [C_, T_, X_], f"the angles {c}{tt}{x} and {c}{x}{tt} of the triangle {c}{tt}{x} are together less than two right angles")
            s2 = sub.step("ax.subst", [s1, right], f"the angle {c}{tt}{x} is a right angle",
                          result=gt(["R", "R"], ["R", ang(c, x, tt)]))
            s3 = sub.step("ax.cancel", [s2], f"take one right angle from both: the angle {c}{x}{tt} is less than a right angle")
            s4 = sub.step("ax.trans", [base, right], f"but the angle {c}{x}{tt} would equal the angle {c}{tt}{x}, a right angle")
            sub.step("ax.absurd", [s4, s3], f"the angle {c}{x}{tt} would be a right angle and less than a right angle: impossible")

        carried = [touch] + ([radius] if radius is not None else [])
        return t.suppose(["on", x, cn], figure(), carried,
                         f"suppose {x}, a point of the touching line other than {tt}, were on the circle", argue)
