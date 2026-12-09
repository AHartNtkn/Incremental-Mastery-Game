"""Lemma: if two triangles have two sides equal to two sides each to each, and the angles opposite one pair of the
equal sides equal, but the third sides unequal, the angles opposite the other pair of equal sides together make two
right angles. Proved from Book I: from the greater third side cut off a part equal to the less (I.3); the triangle
so cut off is equal to the other triangle in every respect (I.4), and the triangle left over is isosceles (I.5), so
the angles at the point cut off, which make two right angles (I.13), are the two angles named."""


def two_sides_and_angle_opposite_one_equal_with_third_sides_unequal_make_other_opposite_angles_two_right_angles(
        t, X, Y, Z, X2, Y2, Z2, eXY, eYZ, eX, gZ, reason):
    """The triangles XYZ, X2Y2Z2 (X2 may be X) with XY equal to X2Y2 (eXY), YZ equal to Y2Z2 (eYZ), the angles YXZ,
    Y2X2Z2 equal (eX), and X2Z2 greater than XZ (gZ). Returns the step concluding the angles XZY, X2Z2Y2 together
    equal to two right angles."""
    x, y, z, x2, y2, z2 = (r.value["pt"] for r in (X, Y, Z, X2, Y2, Z2))
    with t.use("lem:two_sides_and_angle_opposite_one_equal_with_third_sides_unequal_make_other_opposite_angles_two_right_angles",
               reason, inputs=[X, Y, Z, X2, Y2, Z2, eXY, eYZ, eX, gZ]):
        (w,) = trace_fresh(t, 1, prefer="GHKL")
        W = t.tool("c.I3.on", [Z2, X2, X, Z, gZ], w, f"{x2}{z2} is greater than {x}{z}: from {x2}{z2} cut off {x2}{w} equal to {x}{z}")
        t.step("g.join", [Y2, W], f"join {y2}{w}")
        a = t.step("fig.same_angle", [Z2, X2, Y2, W], f"{w} is on {x2}{z2}, so the angle {y2}{x2}{w} is the angle {y2}{x2}{z2}")
        a = t.step("ax.trans", [a, eX], f"so the angle {y2}{x2}{w} equals the angle {y}{x}{z}")
        k = t.step("I.4", [eXY, pick(W, eq([seg(x2, w)], [seg(x, z)])), a],
                   f"{y2}{x2}, {x2}{w} equal {y}{x}, {x}{z} and contain equal angles: the triangles {y2}{x2}{w}, {y}{x}{z} are "
                   f"equal in every respect, so {y2}{w} equals {y}{z} and the angle {x2}{w}{y2} equals the angle {x}{z}{y}")
        e = t.step("ax.trans", [pick(k, eq([seg(y2, w)], [seg(y, z)])), eYZ], f"so {y2}{w} equals {y2}{z2}")
        i5 = t.step("I.5", [e], f"{y2}{w} equals {y2}{z2}: the angles {y2}{w}{z2}, {y2}{z2}{w} at the base are equal")
        s = t.step("I.13", [Y2, W, X2, Z2], f"{y2}{w} stands on {x2}{z2} at {w}: the angles {y2}{w}{x2}, {y2}{w}{z2} together make "
                   f"two right angles")
        s = t.step("ax.subst", [s, pick(k, eq([ang(x2, w, y2)], [ang(x, z, y)]))], f"put the angle {x}{z}{y} for the angle "
                   f"{x2}{w}{y2}", out=ang(x2, w, y2))
        s = t.step("ax.subst", [s, i5], f"and the angle {y2}{z2}{w} for the angle {y2}{w}{z2}", out=ang(y2, w, z2))
        b = t.step("fig.same_angle", [X2, Z2, Y2, W], f"{w} is on {z2}{x2}, so the angle {y2}{z2}{w} is the angle {y2}{z2}{x2}")
        return t.step("ax.subst", [s, b], f"which is the angle {x2}{z2}{y2}: the angles {x}{z}{y}, {x2}{z2}{y2} together make two "
                      f"right angles", out=ang(y2, z2, w))
