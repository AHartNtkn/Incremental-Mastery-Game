KIND = "relation"

# The triangle ABC, and E, F each beyond one of the sides AB, BC (the difference of the triangles AXB, BXC is
# then the triangle on the side X is not beyond less the other, or that other less it, whichever is the
# greater). With EF parallel to AC the two points lie on one side of AC, so the configurations are: each point
# beyond BC or beyond AB, and both on B's side of AC or both beyond it. Beyond BC on B's side of AC, the point
# makes with A, B, C a four-sided figure; beyond BC and beyond AC, it lies in the angle vertically opposite the
# angle C, and C lies within the triangle ABX (likewise beyond AB, with A). Swapping the names A and C carries
# a point beyond AB into one beyond BC, so the traces are: both beyond BC; one beyond each, on B's side of AC;
# both beyond BC and AC; one beyond each and beyond AC.
A0, B0, C0 = (0.30, 0.82), (0.16, 0.36), (0.80, 0.42)


def _along(P0, s):
    """The place s along the parallel to AC through P0."""
    return (P0[0] + s * (C0[0] - A0[0]), P0[1] + s * (C0[1] - A0[1]))


def _figure(E0, F0, h1):
    g = {"A": pt("A", *A0), "B": pt("B", *B0), "C": pt("C", *C0), "E": pt("E", *E0), "F": pt("F", *F0)}
    g.update(segs("AB", "BC", "CA", "AE", "BE", "CE", "AF", "BF", "CF"))
    g.update(h1=h1, goal=P.par("EF", "AC"))
    return g


def _where(t, A, B, C, X):
    """Read where X lies: beyond BC or beyond AB, and on B's side of AC or beyond it."""
    x = X.value["pt"]
    s1 = t.step("rec.side", [B, C, A, X], "", decision=(["opposite", "same"],
                f"whether {x} lies beyond BC from A (the triangle B{x}C is then the one on the far side) or on A's side of it, and so beyond AB"))
    t.steps[-1]["reason"] = f"{x} and A lie on {s1.value} sides of BC" if s1.value == "opposite" else f"{x} and A lie on the same side of BC: {x} is beyond AB"
    s2 = t.step("rec.side", [A, C, B, X], "", decision=(["same", "opposite"],
                f"whether {x} lies on B's side of AC (with A, B, C it makes a four-sided figure) or beyond AC (a corner of ABC then lies within a triangle with the corner {x})"))
    t.steps[-1]["reason"] = f"{x} and B lie on the same side of AC" if s2.value == "same" else f"{x} and B lie on opposite sides of AC"


def _within(t, U, W, X, V, ref_K):
    """V lies within the triangle UWX: WV produced beyond V meets UX at K. The triangle UWX is the triangles UWV,
    XWV and UVX together. Returns the step stating it."""
    u, w, x, v, k = (r.value["pt"] for r in (U, W, X, V, ref_K))
    s1 = t.step("fig.area_split_tri", [W, U, X, ref_K], f"{k} is on {u}{x}: the triangle {w}{u}{x} is the triangles {w}{u}{k}, {w}{k}{x}")
    s2 = t.step("fig.area_split_tri", [U, W, ref_K, V], f"{v} is on {w}{k}: the triangle {u}{w}{k} is the triangles {u}{w}{v}, {u}{v}{k}")
    s3 = t.step("fig.area_split_tri", [X, W, ref_K, V], f"{v} is on {w}{k}: the triangle {x}{w}{k} is the triangles {x}{w}{v}, {x}{v}{k}")
    s4 = t.step("fig.area_split_tri", [V, U, X, ref_K], f"{k} is on {u}{x}: the triangle {v}{u}{x} is the triangles {v}{u}{k}, {v}{k}{x}")
    s = t.step("ax.subst", [s1, s2], f"put the triangles {u}{w}{v}, {u}{v}{k} for the triangle {w}{u}{k}", out=tri(w, u, k))
    s = t.step("ax.subst", [s, s3], f"and the triangles {x}{w}{v}, {x}{v}{k} for the triangle {w}{k}{x}", out=tri(w, k, x))
    return t.step("ax.subst", [s, s4], f"the triangles {u}{v}{k}, {v}{k}{x} together are the triangle {u}{v}{x}: so the triangle {u}{w}{x} is the triangles {u}{w}{v}, {x}{w}{v}, {u}{v}{x} together",
                  result=eq([tri(u, w, x)], [tri(u, w, v), tri(x, w, v), tri(u, v, x)]))


def _i39(t, s, A, C, E, F):
    return t.step("I.39", [s, s, A, C, A, C, E, F],
                  "the equal triangles AEC and AFC stand on the same base AC on the same side of it, so they are between the same parallels: EF is parallel to AC")


def _both_beyond_bc():
    lam = 0.42
    E0 = (0.36, 0.25)
    F0 = (E0[0] + lam * (C0[0] - A0[0]), E0[1] + lam * (C0[1] - A0[1]))
    g = _figure(E0, F0, eq([tri("A", "E", "B"), tri("B", "F", "C")], [tri("A", "F", "B"), tri("B", "E", "C")]))
    t, (A, B, C, E, F) = setup(g, *"ABCEF")
    _where(t, A, B, C, E)
    _where(t, A, B, C, F)
    e1 = t.step("fig.area_split", [A, B, E, C, A, E], "the diagonal AE divides the four-sided figure ABEC into the triangles ABE and AEC")
    e2 = t.step("fig.area_split", [A, B, E, C, B, C], "the diagonal BC divides the four-sided figure ABEC into the triangles ABC and BEC")
    e3 = t.step("ax.trans", [e1, e2], "so the triangles ABE, AEC together equal the triangles ABC, BEC together")
    f1 = t.step("fig.area_split", [A, B, F, C, A, F], "the diagonal AF divides the four-sided figure ABFC into the triangles ABF and AFC")
    f2 = t.step("fig.area_split", [A, B, F, C, B, C], "the diagonal BC divides the four-sided figure ABFC into the triangles ABC and BFC")
    f3 = t.step("ax.trans", [f1, f2], "so the triangles ABF, AFC together equal the triangles ABC, BFC together")
    s1 = t.step("ax.add", [e3, t.g("h1")], "add these equals to the hypothesis: ABE, AEC, AFB, BEC together equal ABC, BEC, AEB, BFC together",
                result=eq([tri("A", "B", "E"), tri("A", "E", "C"), tri("A", "F", "B"), tri("B", "E", "C")],
                          [tri("A", "B", "C"), tri("B", "E", "C"), tri("A", "E", "B"), tri("B", "F", "C")]))
    s3 = t.step("ax.cancel", [s1], "take the triangles ABE and BEC, which are on both sides, from both: AEC, AFB together equal ABC, BFC together")
    s4 = t.step("ax.trans", [s3, f3], "and ABF, AFC together equal the same: so AFB, AEC together equal ABF, AFC together")
    s5 = t.step("ax.cancel", [s4], "take the triangle ABF from both: the triangles AEC and AFC are equal")
    _i39(t, s5, A, C, E, F)
    return g, t


def _one_beyond_each():
    P0 = (B0[0] - 0.13 * (0.55 - B0[0]), B0[1] - 0.13 * (0.62 - B0[1]))
    E0, F0 = _along(P0, 0.62), _along(P0, -0.36)
    g = _figure(E0, F0, eq([tri("A", "E", "B"), tri("A", "F", "B")], [tri("B", "E", "C"), tri("B", "F", "C")]))
    t, (A, B, C, E, F) = setup(g, *"ABCEF")
    _where(t, A, B, C, E)
    _where(t, A, B, C, F)
    e1 = t.step("fig.area_split", [A, B, E, C, A, E], "the diagonal AE divides the four-sided figure ABEC into the triangles ABE and AEC")
    e2 = t.step("fig.area_split", [A, B, E, C, B, C], "the diagonal BC divides the four-sided figure ABEC into the triangles ABC and BEC")
    e3 = t.step("ax.trans", [e1, e2], "so the triangles ABE, AEC together equal the triangles ABC, BEC together")
    f1 = t.step("fig.area_split", [A, F, B, C, A, B], "the diagonal AB divides the four-sided figure AFBC into the triangles AFB and ABC")
    f2 = t.step("fig.area_split", [A, F, B, C, F, C], "the diagonal FC divides the four-sided figure AFBC into the triangles AFC and FBC")
    f3 = t.step("ax.trans", [f2, f1], "so the triangles AFC, FBC together equal the triangles AFB, ABC together")
    s1 = t.step("ax.add", [f3, t.g("h1")], "add the hypothesis to these equals: AFC, FBC, AEB, AFB together equal AFB, ABC, BEC, BFC together",
                result=eq([tri("A", "F", "C"), tri("F", "B", "C"), tri("A", "E", "B"), tri("A", "F", "B")],
                          [tri("A", "F", "B"), tri("A", "B", "C"), tri("B", "E", "C"), tri("B", "F", "C")]))
    s2 = t.step("ax.cancel", [s1], "take the triangles AFB and FBC, which are on both sides, from both: AFC, AEB together equal ABC, BEC together")
    s3 = t.step("ax.trans", [s2, e3], "and ABE, AEC together equal the same: so AFC, AEB together equal ABE, AEC together")
    s4 = t.step("ax.cancel", [s3], "take the triangle ABE from both: the triangles AFC and AEC are equal")
    _i39(t, s4, A, C, E, F)
    return g, t


def _beyond_ac(far_f):
    """E, F beyond AC; E in the angle vertically opposite the angle C; F there too, or (far_f) in the angle
    vertically opposite the angle A."""
    P0 = (C0[0] + 0.10 * (0.55 - B0[0]), C0[1] + 0.10 * (0.62 - B0[1]))
    E0 = _along(P0, 0.10)
    F0 = _along(P0, -1.12) if far_f else _along(P0, 0.30)
    h1 = eq([tri("A", "E", "B"), tri("A", "F", "B")], [tri("B", "E", "C"), tri("B", "F", "C")]) if far_f else \
        eq([tri("A", "E", "B"), tri("B", "F", "C")], [tri("A", "F", "B"), tri("B", "E", "C")])
    g = _figure(E0, F0, h1)
    t, (A, B, C, E, F) = setup(g, *"ABCEF")
    _where(t, A, B, C, E)
    _where(t, A, B, C, F)
    K = line_meet(t, B, C, A, E, "K")
    e = _within(t, A, B, E, C, K)
    if not far_f:
        L = line_meet(t, B, C, A, F, "L")
        f = _within(t, A, B, F, C, L)
        s = t.step("ax.subst", [t.g("h1"), e], "put the triangles ABC, EBC, ACE for the triangle AEB in the hypothesis", out=tri("A", "E", "B"))
        s = t.step("ax.subst", [s, f], "and the triangles ABC, FBC, ACF for the triangle AFB", out=tri("A", "F", "B"))
        s = t.step("ax.cancel", [s], "take the triangles ABC, BEC and BFC, which are on both sides, from both: the triangles ACE and ACF are equal")
    else:
        L = line_meet(t, B, A, C, F, "L")
        f = _within(t, C, B, F, A, L)
        s = t.step("ax.subst", [t.g("h1"), e], "put the triangles ABC, EBC, ACE for the triangle AEB in the hypothesis", out=tri("A", "E", "B"))
        s = t.step("ax.subst", [s, f], "and the triangles CBA, FBA, CAF for the triangle BFC", out=tri("B", "F", "C"))
        s = t.step("ax.cancel", [s], "take the triangles ABC, BEC and AFB, which are on both sides, from both: the triangles ACE and ACF are equal")
    _i39(t, s, A, C, E, F)
    return g, t


def solve():
    out = []
    first = None
    for name, make in (("both_beyond_BC", _both_beyond_bc), ("one_beyond_each_side", _one_beyond_each),
                       ("both_opposite_the_angle_C", lambda: _beyond_ac(False)),
                       ("opposite_the_angles_C_and_A", lambda: _beyond_ac(True))):
        g, t = make()
        if first is None:
            first = g
        else:
            t.goal = g["goal"]
        out.append((name, t))
    return first, out
