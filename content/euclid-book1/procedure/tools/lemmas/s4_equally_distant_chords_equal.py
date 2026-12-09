"""Lemma (III.14, the converse part): in a circle chords equally distant from the centre are equal. Euclid's
proof by Book I: the perpendiculars from the centre bisect the chords (lem:perpendicular_from_centre_bisects_chord);
the square on each radius is the squares on the perpendicular and the half chord (I.47); the radii are equal and
the perpendiculars are equal, so the squares on the half chords are equal, and so are the half chords, and the
chords, their doubles.

s4_equally_distant_chords_equal(t, k, O, P, A, B, C, D, E, F, rE, rF, eOE_OF, ons=None, reason=None): the circle k
with centre O drawn through P; A, B, C, D on it (ons: name -> the step or datum saying a point is on it, where it
was not marked or taken on it); E, F the feet of the perpendiculars from O on AB, CD (rE: the angle O E A right;
rF: the angle O F C right), each between the ends of its chord; eOE_OF: OE equals OF. Writes the proof beneath one
step named "lem:equally_distant_chords_equal" and returns the step concluding AB equals CD."""


def s4_equally_distant_chords_equal(t, k, O, P, A, B, C, D, E, F, rE, rF, eOE_OF, ons=None, reason=None):
    On, An, Bn, Cn, Dn, En, Fn = (x.value["pt"] for x in (O, A, B, C, D, E, F))
    with t.use("lem:equally_distant_chords_equal",
               reason or f"the chords {An}{Bn} and {Cn}{Dn} are equally distant from the centre: they are equal"):
        hE = s0_perpendicular_from_centre_bisects_chord(t, k, O, P, A, B, E, rE, ons)
        hF = s0_perpendicular_from_centre_bisects_chord(t, k, O, P, C, D, F, rF, ons)
        q1 = t.step("I.47", [rE], f"the triangle {On}{En}{An} is right-angled at {En}: the square on {On}{An} equals the squares on {On}{En} and {En}{An}")
        q2 = t.step("I.47", [rF], f"the triangle {On}{Fn}{Cn} is right-angled at {Fn}: the square on {On}{Cn} equals the squares on {On}{Fn} and {Fn}{Cn}")
        rC = s0_equal_radii(t, k, O, P, A, C, ons)
        sq1 = t.step("lem.sq_of_equal", [rC], f"{On}{An} equals {On}{Cn}, so the squares on them are equal")
        s = t.step("ax.trans", [q1, sq1], f"so the square on {On}{Cn} equals the squares on {On}{En} and {En}{An}")
        s = t.step("ax.trans", [s, q2], f"so the squares on {On}{En}, {En}{An} together equal the squares on {On}{Fn}, {Fn}{Cn} together")
        sq2 = t.step("lem.sq_of_equal", [eOE_OF], f"{On}{En} equals {On}{Fn}, so the squares on them are equal")
        s = t.step("ax.subtract", [s, sq2], f"take the equal squares on {On}{En} and {On}{Fn} away: the squares on {En}{An} and {Fn}{Cn} are equal")
        h = t.step("lem.equal_squares", [s], f"equal squares stand on equal straight lines: {An}{En} equals {Cn}{Fn}")
        s1 = t.step("fig.seg_sum", [A, E, B], f"{En} is on {An}{Bn}: {An}{Bn} is {An}{En} and {En}{Bn} together")
        s1 = t.step("ax.subst", [s1, hE], f"{En}{Bn} equals {An}{En}: so {An}{Bn} is twice {An}{En}", out=seg(Bn, En))
        s2 = t.step("fig.seg_sum", [C, F, D], f"{Fn} is on {Cn}{Dn}: {Cn}{Dn} is {Cn}{Fn} and {Fn}{Dn} together")
        s2 = t.step("ax.subst", [s2, hF], f"{Fn}{Dn} equals {Cn}{Fn}: so {Cn}{Dn} is twice {Cn}{Fn}", out=seg(Dn, Fn))
        s1 = t.step("ax.subst", [s1, h], f"{An}{En} equals {Cn}{Fn}", out=seg(An, En))
        s1 = t.step("ax.subst", [s1, h], f"so {An}{Bn} is twice {Cn}{Fn}", out=seg(An, En))
        return t.step("ax.trans", [s1, s2], f"and so is {Cn}{Dn}: {An}{Bn} equals {Cn}{Dn}")
