"""Lemma (the converse part of III.16, proved by Book I alone): a straight line drawn through a point of a circle
making an acute angle with the radius there meets the circle again, on the side of the acute angle.

line_making_acute_angle_with_radius_meets_circle_again(t, k, D, B, T, U, side, acute, reason, radius=None,
name=None): the circle k has centre D and was drawn through B; T is on it, and `radius`, where T is not B, says DT
equals DB; `side` is a drawn straight line (finite or produced) through T and U; `acute` says the angle DTU is
less than a right angle. Constructs the point V where the straight line TU, produced beyond U if need be, meets
the circle again, and returns (V, the step concluding that V is on the circle).

The construction and proof: from D let fall DF perpendicular to TU (I.12); with centre F and distance FT describe a
circle (Post. 3), meeting the straight line TU again at V (the drawn line produced, Post. 2, where V is beyond it). FV equals FT, the
angles DFT and DFV are right angles (I.13), and DF is common, so DV equals DT (I.4), the radius: V is on the
circle (Def. 15)."""


def line_making_acute_angle_with_radius_meets_circle_again(t, k, D, B, T, U, side, acute, reason, radius=None,
                                                           name=None):
    d, b, tt, u = (p.value["pt"] for p in (D, B, T, U))
    (v,) = [name] if name else trace_fresh(t, 1, prefer="VWXYZ")
    with t.use("lem:line_making_acute_angle_with_radius_meets_circle_again", reason,
               inputs=[k, D, B, T, U, side, acute] + ([radius] if radius is not None else []), keeps=[v]):
        R = t.points
        m = t.coords
        (f,) = trace_fresh(t, 1, avoid=v, prefer="FGHLMN")
        F = t.tool("c.I12", [D, T, U], f, f"from {d} draw {d}{f} perpendicular to {tt}{u}")
        rT = pick(F, F.value["facts"][0])
        kF = t.step("g.circle", [F, T], f"with centre {f} and distance {f}{tt} describe a circle")
        at = tuple(2 * m[f][j] - m[tt][j] for j in (0, 1))
        # the drawn straight line through T and U, produced beyond its end on U's side where the circle meets it
        # beyond that end
        line = side
        ends = side.value.get("seg") or side.value.get("ray")
        if not P._on(P._obj_pts(side.value, m), at):
            assert "seg" in side.value, "the circle meets the straight line beyond the drawn line"
            a, e = sorted(ends, key=lambda z: P.dot(P.sub(m[z], m[tt]), P.sub(m[u], m[tt])))
            line = t.step("g.produce", [side, R[a], R[e]], f"produce {a}{e} beyond {e}")
            ends = [a, e]
        V = t.step("g.mark", [kF, line, F, T] + [R[z] for z in ends],
                   f"mark {v}, where that circle meets the straight line {tt}{u} again", result=pt(v, *at))
        eV = t.step("def.circle", [kF, F, T, V], f"{f}{v} and {f}{tt} are radii of the circle with centre {f}: they are equal")
        x = t.step("I.13", [D, F, T, V], f"{d}{f} stands on the straight line {tt}{v}: the angles {d}{f}{tt} and {d}{f}{v} together equal two right angles")
        x = t.step("ax.subst", [x, rT], f"the angle {d}{f}{tt} is a right angle", out=ang(d, f, tt))
        rV = t.step("ax.cancel", [x], f"take one right angle from both: the angle {d}{f}{v} is a right angle")
        a2 = t.step("ax.trans", [rT, rV], f"the angles {d}{f}{tt} and {d}{f}{v} are right angles, so equal")
        if not t.drawn(d, tt):
            t.step("g.join", [D, T], f"join {d}{tt}")
        t.step("g.join", [D, V], f"join {d}{v}")
        c = t.step("ax.common", [D, F], f"{d}{f} is common to the triangles {d}{f}{tt} and {d}{f}{v}")
        s = t.step("I.4", [eV, c, a2],
                   f"{tt}{f}, {f}{d} equal {v}{f}, {f}{d} and contain equal angles: the triangles {d}{f}{tt} and {d}{f}{v} are equal in every respect")
        e = pick(s, eq([seg(d, tt)], [seg(d, v)]))
        if radius is not None:
            e = t.step("ax.trans", [radius, e], f"{d}{tt} equals {d}{b}, the radius: so {d}{v} equals {d}{b}")
        on = t.step("def.circle", [k, D, B, V, e], f"{d}{v} equals the radius {d}{b}: {v} is on the circle")
    return t.points[v], on
