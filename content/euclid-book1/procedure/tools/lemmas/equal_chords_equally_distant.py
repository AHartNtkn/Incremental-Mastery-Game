"""Lemma (III.14, the part used): in a circle equal chords are equally distant from the
centre. Euclid's proof by Book I: the perpendiculars from the centre bisect the chords
(lem:perpendicular_from_centre_bisects_chord), so the halves are equal (halves of equals);
the square on each radius is the squares on the perpendicular and the half chord (I.47);
the radii are equal, so the squares on the perpendiculars are equal, and so are they."""


def equal_chords_equally_distant(t, k, O, P, A, B, C, D, E, F, rE, rF, eAB_CD, ons=None, reason=None):
    """The circle k with centre O drawn through P; A, B, C, D on it (ons: name -> the step or datum saying
    a point is on it, where it was not marked or taken on it); AB equals CD (eAB_CD); E, F the feet of the
    perpendiculars from O on AB, CD (rE: the angle O E A right; rF: the angle O F C right). Returns the
    step concluding OE equals OF."""
    On, An, Bn, Cn, Dn, En, Fn = (x.value["pt"] for x in (O, A, B, C, D, E, F))
    with t.use("lem:equal_chords_equally_distant",
               reason or f"the chords {An}{Bn} and {Cn}{Dn} are equal: they are equally distant from the centre",
               inputs=[k, O, P, A, B, C, D, E, F, rE, rF, eAB_CD] + ons_of(ons)):
        for x in (E, F):
            if not t.drawn(On, x.value["pt"]):
                t.step("g.join", [O, x], f"join {On}{x.value['pt']}")
        hE = perpendicular_from_centre_bisects_chord(t, k, O, P, A, B, E, rE, ons)
        hF = perpendicular_from_centre_bisects_chord(t, k, O, P, C, D, F, rF, ons)
        s1 = t.step("fig.seg_sum", [A, E, B], f"{En} is on {An}{Bn}: {An}{Bn} is {An}{En} and {En}{Bn} together")
        s1 = t.step("ax.subst", [s1, hE], f"{En}{Bn} equals {An}{En}: so {An}{Bn} is twice {An}{En}", out=seg(Bn, En))
        s2 = t.step("fig.seg_sum", [C, F, D], f"{Fn} is on {Cn}{Dn}: {Cn}{Dn} is {Cn}{Fn} and {Fn}{Dn} together")
        s2 = t.step("ax.subst", [s2, hF], f"{Fn}{Dn} equals {Cn}{Fn}: so {Cn}{Dn} is twice {Cn}{Fn}", out=seg(Dn, Fn))
        s3 = t.step("ax.trans", [s1, eAB_CD], f"{An}{Bn} equals {Cn}{Dn}: so twice {An}{En} equals {Cn}{Dn}")
        s3 = t.step("ax.subst", [s3, s2], f"and {Cn}{Dn} is twice {Cn}{Fn}", out=seg(Cn, Dn))
        eAC = t.step("ax.halves", [s3], f"halves of equals are equal: {An}{En} equals {Cn}{Fn}")
        q1 = t.step("I.47", [rE], f"the triangle {On}{En}{An} is right-angled at {En}: the square on {On}{An} equals the squares on {On}{En} and {En}{An}")
        q2 = t.step("I.47", [rF], f"the triangle {On}{Fn}{Cn} is right-angled at {Fn}: the square on {On}{Cn} equals the squares on {On}{Fn} and {Fn}{Cn}")
        rC = equal_radii(t, k, O, P, A, C, ons)
        sq1 = t.step("lem.sq_of_equal", [rC], f"{On}{An} equals {On}{Cn}, so the squares on them are equal")
        s4 = t.step("ax.trans", [q1, sq1], f"so the square on {On}{Cn} equals the squares on {On}{En} and {En}{An}")
        s4 = t.step("ax.trans", [s4, q2], f"so the squares on {On}{En}, {En}{An} together equal the squares on {On}{Fn}, {Fn}{Cn} together")
        sq2 = t.step("lem.sq_of_equal", [eAC], f"{An}{En} equals {Cn}{Fn}, so the squares on them are equal")
        s5 = t.step("ax.subtract", [s4, sq2], f"take the equal squares on {En}{An} and {Fn}{Cn} away: the squares on {On}{En} and {On}{Fn} are equal")
        return t.step("lem.equal_squares", [s5], f"equal squares stand on equal straight lines: {On}{En} equals {On}{Fn}")
