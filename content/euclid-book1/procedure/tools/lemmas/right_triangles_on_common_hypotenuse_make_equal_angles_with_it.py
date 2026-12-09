"""Lemma: two right-angled triangles on one hypotenuse, with a side about the right angles equal, have their other
sides equal and make equal angles with the hypotenuse at its end where those sides meet. (Two straight lines touching
a circle from one point are such sides: the radii to the points of contact are the equal sides, at right angles to
the touching lines.) The remaining sides are equal by lem:right_triangles_hypotenuse_and_side; the triangles then
have their three sides equal, so the angles are equal (I.8)."""


def right_triangles_on_common_hypotenuse_make_equal_angles_with_it(t, c, V, T1, T2, r1, r2, e12, reason):
    """The angles c T1 V and c T2 V are right (r1, r2) and c T1 equals c T2 (e12): returns the steps concluding VT1
    equals VT2 and the angle T1 V c equals the angle T2 V c."""
    nc, nV, n1, n2 = (x.value["pt"] for x in (c, V, T1, T2))
    out = {}
    with t.use("lem:right_triangles_on_common_hypotenuse_make_equal_angles_with_it", reason,
               inputs=[c, V, T1, T2, r1, r2, e12]):
        e = right_triangles_hypotenuse_and_side(t, r1, r2, None, e12,
                                                f"the triangles {nc}{n1}{nV}, {nc}{n2}{nV} are right-angled at {n1}, {n2}, with the hypotenuse {nc}{nV} common and {nc}{n1} equal to {nc}{n2}: {nV}{n1} equals {nV}{n2}")
        if not t.drawn(nV, nc):
            t.step("g.join", [V, c], f"join {nV}{nc}")
        cm = t.step("ax.common", [V, c], f"{nV}{nc} is common to the triangles {nV}{n1}{nc}, {nV}{n2}{nc}")
        b = t.step("I.8", [cm, e, e12], f"{nc}{nV}, {nV}{n1} equal {nc}{nV}, {nV}{n2} and the base {nc}{n1} equals the base {nc}{n2}: the angles {n1}{nV}{nc}, {n2}{nV}{nc} are equal")
        out.update(e=e, b=b)
    return out["e"], out["b"]
