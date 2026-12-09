"""Lemma (III.3, the part used): the perpendicular from the centre of a circle on a chord
bisects it. Euclid's proof by Book I: the radii to the ends of the chord are equal, so the
angles at the ends are equal (I.5); the angles at the foot are right; and the triangles on
the two halves, having two angles equal and the radii opposite the right angles equal, are
equal (I.26)."""


def s0_radius_to(t, k, O, P, X, ons=None, reason=None):
    """OX equals OP, P the point the circle k (centre O) was drawn through and X on it (ons: name -> the
    step or datum saying a point is on k, for a point not marked or taken on it)."""
    On, Pn, Xn = (x.value["pt"] for x in (O, P, X))
    seen = t.__dict__.setdefault("s0_radii", {})
    if (On, Pn, Xn) in seen:
        return seen[(On, Pn, Xn)]
    on = (ons or {}).get(Xn)
    seen[(On, Pn, Xn)] = t.step("def.circle", [k, O, P, X] + ([on] if on is not None else []),
                  reason or f"{Xn} is on the circle with centre {On}: {On}{Xn} equals {On}{Pn}")
    return seen[(On, Pn, Xn)]


def s0_equal_radii(t, k, O, P, X, Y, ons=None):
    """OX equals OY, X and Y on the circle k with centre O drawn through P."""
    On, Pn, Xn, Yn = (x.value["pt"] for x in (O, P, X, Y))
    if Xn == Pn:
        return s0_radius_to(t, k, O, P, Y, ons)
    if Yn == Pn:
        return s0_radius_to(t, k, O, P, X, ons)
    seen = t.__dict__.setdefault("s0_radii", {})
    key = (On, Pn) + tuple(sorted((Xn, Yn)))
    if key in seen:
        return seen[key]
    a = s0_radius_to(t, k, O, P, X, ons)
    b = s0_radius_to(t, k, O, P, Y, ons)
    seen[key] = t.step("ax.trans", [a, b], f"{On}{Xn} and {On}{Yn} both equal the radius {On}{Pn}: they are equal")
    return seen[key]


def s0_perpendicular_from_centre_bisects_chord(t, k, O, P, A, B, E, rE, ons=None, reason=None):
    """The circle k with centre O drawn through P; A, B on it; E the foot of the perpendicular from O on
    AB (rE: the angle O E A is right; E between A and B). Returns the step concluding AE equals EB."""
    On, An, Bn, En = (x.value["pt"] for x in (O, A, B, E))
    R = t.points
    with t.use("lem:perpendicular_from_centre_bisects_chord",
               reason or f"{On}{En} is drawn from the centre at right angles to the chord {An}{Bn}: it bisects it"):
        for x in (A, B):
            if not t.drawn(On, x.value["pt"]):
                t.step("g.join", [O, x], f"join {On}{x.value['pt']}")
        rB = s0_equal_radii(t, k, O, P, A, B, ons)
        b = t.step("I.5", [rB], f"{On}{An} equals {On}{Bn}, so the angles {On}{An}{Bn} and {On}{Bn}{An} at the base are equal")
        a1 = t.step("fig.same_angle", [B, A, O, E], f"{En} is on {An}{Bn}, so the angle {On}{An}{Bn} is the angle {On}{An}{En}")
        a2 = t.step("fig.same_angle", [A, B, O, E], f"{En} is on {Bn}{An}, so the angle {On}{Bn}{An} is the angle {On}{Bn}{En}")
        e = t.step("ax.subst", [b, a1], f"so the angle {On}{An}{En} equals the angle {On}{Bn}{An}", out=ang(On, An, Bn))
        e = t.step("ax.subst", [e, a2], f"so the angle {On}{An}{En} equals the angle {On}{Bn}{En}", out=ang(On, Bn, An))
        rEB = _right_transfer(t, R, En, An, On, Bn, On, rE)
        r = t.step("ax.trans", [rE, rEB], f"the angles {On}{En}{An} and {On}{En}{Bn} are right angles, so they are equal")
        k1 = t.step("I.26", [e, r, rB, O, A, E, O, B, E],
                    f"two angles of the triangle {On}{An}{En} equal two angles of {On}{Bn}{En} each to each, and the sides {On}{An}, {On}{Bn} opposite the right angles are equal: {An}{En} equals {En}{Bn}")
        return pick(k1, eq([seg(An, En)], [seg(En, Bn)]))
