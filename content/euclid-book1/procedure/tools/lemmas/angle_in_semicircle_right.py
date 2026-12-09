"""Lemma (Book III.31, its first part, proved from Book I): the angle in a semicircle is a right angle.

angle_in_semicircle_right(t, k, M, A, B, E, reason): the circle k has centre M and was drawn through A; B is on it with M
between A and B (AB a diameter); E is a point of the circle other than A and B, and EA, EB are drawn. Returns the ref of the conclusion that the angle
AEB is a right angle.

Options: `through`, the point the circle was drawn through where it is not A; `ons` (name -> the step or datum
saying a point is on k, where it was not marked or taken on it)."""


def angle_in_semicircle_right(t, k, M, A, B, E, reason, through=None, ons=None):
    m, a, b, e = (x.value["pt"] for x in (M, A, B, E))
    extra = ([through] if through is not None else []) + ons_of(ons)
    with t.use("lem:angle_in_semicircle_right", reason, inputs=[k, M, A, B, E] + extra):
        if not t.drawn(e, m):
            t.step("g.join", [E, M], f"join {e}{m}")
        if through is None and not ons:
            r1 = t.step("def.circle", [k, M, A, E], f"{e} is on the circle with centre {m} through {a}, so {m}{e} equals {m}{a}")
            r2 = t.step("def.circle", [k, M, A, B], f"{b} is on the circle with centre {m} through {a}, so {m}{b} equals {m}{a}")
            r3 = t.step("ax.trans", [r1, r2], f"so {m}{e} equals {m}{b}")
        else:
            W = through if through is not None else A
            r1 = equal_radii(t, k, M, W, A, E, ons)
            r3 = equal_radii(t, k, M, W, E, B, ons)
        i1 = t.step("I.5", [r1], f"{m}{a} equals {m}{e}, so the angles {m}{a}{e} and {m}{e}{a} at the base of the triangle {m}{a}{e} are equal")
        i2 = t.step("I.5", [r3], f"{m}{e} equals {m}{b}, so the angles {m}{e}{b} and {m}{b}{e} at the base of the triangle {m}{e}{b} are equal")
        w = t.step("fig.ang_sum", [A, E, B, M], f"{m} is on {a}{b}, within the angle {a}{e}{b}: the angle {a}{e}{b} is the angles {a}{e}{m} and {m}{e}{b} together")
        s = t.step("I.32.sum", [E, A, B], f"the three angles of the triangle {e}{a}{b} together equal two right angles")
        x1 = t.step("fig.same_angle", [B, A, E, M], f"{m} is on {a}{b}, so the angle {e}{a}{b} is the angle {e}{a}{m}")
        x2 = t.step("fig.same_angle", [A, B, E, M], f"{m} is on {b}{a}, so the angle {e}{b}{a} is the angle {e}{b}{m}")
        s = t.step("ax.subst", [s, x1], f"put the angle {e}{a}{m} for the angle {e}{a}{b}", out=P.ang(e, a, b))
        s = t.step("ax.subst", [s, x2], f"put the angle {e}{b}{m} for the angle {e}{b}{a}", out=P.ang(e, b, a))
        s = t.step("ax.subst", [s, i1], f"put the angle {a}{e}{m} for the equal angle {e}{a}{m}", out=P.ang(e, a, m))
        s = t.step("ax.subst", [s, i2], f"put the angle {m}{e}{b} for the equal angle {e}{b}{m}", out=P.ang(e, b, m))
        s = t.step("ax.subst", [s, w], f"the angles {a}{e}{m}, {m}{e}{b} together are the angle {a}{e}{b}: so twice the angle {a}{e}{b} equals two right angles",
                   out=P.ang(a, e, m))
        return t.step("ax.halves", [s], f"halves of equals are equal: the angle {a}{e}{b} is a right angle")
