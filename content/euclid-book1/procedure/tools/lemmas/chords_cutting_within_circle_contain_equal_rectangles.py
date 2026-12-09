"""Lemma (III.35, proved from Book I): if in a circle two straight lines cut one another, the rectangle contained by
the segments of the one equals the rectangle contained by the segments of the other. Euclid's proof by Book I and the
lemmas of Book II: from the centre K the perpendicular on each chord bisects it (lem:perpendicular_from_centre_bisects_chord),
and a chord through the centre, a diameter, is bisected there, the radii to its ends being equal; the chord is cut
equally at the foot M (the centre, for a diameter) and unequally at the meeting point V, so the rectangle of its
segments with the square on MV equals the square on its half (lem:rectangle_unequal_parts_with_square_between); the
square on the radius is the squares on KM and the half, and the square on KV the squares on KM and MV (I.47), while
the half of a diameter is itself a radius: so the rectangle of the segments with the square on KV equals the square
on the radius, for each chord, and the square on KV is common."""


def chords_cutting_within_circle_contain_equal_rectangles(t, k, K, W0, A, E, B, D, V, reason, ons=None, as_rect=None,
                                                         diameter=None):
    """The circle k with centre K drawn through W0; A, E, B, D on it (ons: name -> the step or datum saying a point
    is on it, for a point neither marked on it nor W0); the chords AE and BD drawn, cutting at V within the circle.
    Returns the step concluding the rectangle of the segments of AE equals the rectangle of the segments of BD.
    `as_rect`: for each chord, a dict from a segment (VA, VE; VB, VD) to the fact that it equals another straight
    line; the rectangle of that chord is then read as the rectangle contained by the lines its segments equal (Book
    II Def. 1), as lem:rectangle_unequal_parts_with_square_between reads it. `diameter`: 0 or 1, the chord (AE or BD)
    the figure constructed through the centre K; V is then not K."""
    Kn, Wn, Vn = (x.value["pt"] for x in (K, W0, V))
    ins = [k, K, W0, A, E, B, D, V] + ons_of(ons)
    with t.use("lem:chords_cutting_within_circle_contain_equal_rectangles", reason, inputs=ins + [f for p in (as_rect or ()) for f in p.values()]):
        R = t.points

        def chord(X, Y, rename, through_centre):
            Xn, Yn = X.value["pt"], Y.value["pt"]
            if through_centre:
                # a diameter: the radii KX, KY are equal, so the centre bisects it
                M, Mn, rX = K, Kn, None
                h = equal_radii(t, k, K, W0, X, Y, ons)
            else:
                Mn = fresh_names(t, 1)[0]
                M = t.tool("c.I12", [K, X, Y], Mn, f"from the centre {Kn} let fall {Kn}{Mn} perpendicular to the chord {Xn}{Yn}")
                rX = pick(M, eq([ang(Kn, Mn, Xn)], ["R"]))
                h = perpendicular_from_centre_bisects_chord(t, k, K, W0, X, Y, M, rX, ons)
            m = t.coords
            # which half of the chord the meeting point lies on
            sideX = P.between(m[Mn], m[Vn], m[Xn])
            t.step("rec.ray", [M, X, V], f"{Vn} lies between {Mn} and {Xn}" if sideX else f"{Vn} lies between {Mn} and {Yn}",
                   decision=(["same", "opposite"], f"whether {Vn} lies on the half {Mn}{Xn} of the chord or on the half {Mn}{Yn}"))
            Near, Far = (X, Y) if sideX else (Y, X)
            nn, fn = Near.value["pt"], Far.value["pt"]
            hC = h
            if not through_centre and not t.drawn(Kn, Mn):
                t.step("g.join", [K, M], f"join {Kn}{Mn}")
            sq5 = rectangle_unequal_parts_with_square_between(
                t, Far, Near, M, V, hC,
                f"{fn}{nn} is cut equally at {Mn} and unequally at {Vn}: the square on {Mn}{nn} equals the rectangle {fn}{Vn}, {Vn}{nn} with the square on {Mn}{Vn}",
                away=None if through_centre else K, as_rect=rename(fn, nn) if rename else None)
            if through_centre:
                # the half Knn is a radius: the square on it is already the square on a radius
                w = sq5
            else:
                rN = _right_transfer(t, R, Mn, Xn, Kn, nn, Kn, rX)
                rV = t.step("fig.same_angle", [Near, M, K, V], f"{Vn} is on {Mn}{nn}, so the angle {Kn}{Mn}{Vn} is the angle {Kn}{Mn}{nn}")
                rV = t.step("ax.trans", [rN, rV], f"so the angle {Kn}{Mn}{Vn} is a right angle")
                if not t.drawn(Kn, nn):
                    t.step("g.join", [K, Near], f"join {Kn}{nn}")
                if not t.drawn(Kn, Vn):
                    t.step("g.join", [K, V], f"join {Kn}{Vn}")
                q1 = t.step("I.47", [rN], f"{Kn}{Mn}{nn} is right-angled at {Mn}: the square on {Kn}{nn} equals the squares on {Kn}{Mn}, {Mn}{nn}")
                q2 = t.step("I.47", [rV], f"{Kn}{Mn}{Vn} is right-angled at {Mn}: the square on {Kn}{Vn} equals the squares on {Kn}{Mn}, {Mn}{Vn}")
                w = t.step("ax.subst", [q1, sq5], f"put the rectangle with the square on {Mn}{Vn} for the square on {Mn}{nn}",
                           out="S:" + "".join(sorted(Mn + nn)))
                w = t.step("ax.subst", [w, q2], f"put the square on {Kn}{Vn} for the squares on {Kn}{Mn}, {Mn}{Vn}: the square on {Kn}{nn} "
                           f"equals the rectangle {fn}{Vn}, {Vn}{nn} with the square on {Kn}{Vn}", out="S:" + "".join(sorted(Kn + Mn)))
            if nn != Wn:
                r = radius_to(t, k, K, W0, Near, ons)
                s = t.step("lem.sq_of_equal", [r], f"{Kn}{nn} equals the radius {Kn}{Wn}, so the squares on them are equal")
                w = t.step("ax.subst", [w, s], f"so the square on the radius {Kn}{Wn} equals the rectangle with the square on {Kn}{Vn}",
                           out="S:" + "".join(sorted(Kn + nn)))
            return w, (fn, nn)

        def renamer(i):
            if not as_rect:
                return None
            def pair(fn, nn):
                eU, eW = as_rect[i].get(seg(fn, Vn)), as_rect[i].get(seg(Vn, nn))
                return None if eU is None and eW is None else (eU, eW)
            return pair

        w1, o1 = chord(A, E, renamer(0), diameter == 0)
        w2, o2 = chord(B, D, renamer(1), diameter == 1)
        w = t.step("ax.trans", [w1, w2], f"each rectangle with the square on {Kn}{Vn} equals the square on the radius")
        return t.step("ax.cancel", [w], f"take the square on {Kn}{Vn} from both: the rectangles are equal")
