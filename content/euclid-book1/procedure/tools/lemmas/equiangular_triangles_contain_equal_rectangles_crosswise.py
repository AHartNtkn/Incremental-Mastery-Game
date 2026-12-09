"""Lemma (the part of VI.4 Book I proves, as DOMAIN.md reads it): in equiangular triangles the rectangle contained by
a side of the one and a side of the other about the equal angles, taken crosswise, are equal. If the angles at V1
and V2 are equal and the angles at A1 and A2, the rectangle V1A1, V2B2 equals the rectangle V1B1, V2A2. Proved by
Book I: on A1V1 produced cut off V1E equal to V2B2, on B1V1 produced V1D equal to V2A2; the triangle V1DE equals
V2A2B2 (I.15, I.4), so the angle V1DE equals the angle at A1, and A1, B1, E, D lie on one circle (the converse of
III.21, lem:equal_angles_on_same_base_lie_on_one_circle, on whichever of the bases B1E, A1D the angle is less than a
right angle, so that it stands in the greater segment); the chords A1E, B1D cut at V1 within it, and contain equal
rectangles (lem:chords_cutting_within_circle_contain_equal_rectangles)."""


def cut_off_beyond(t, A, V, X, Y, name):
    """On the straight line AV produced beyond V cut off VN equal to XY (I.3), N named `name`. Where the straight
    line is not yet drawn beyond V, AV is produced (Post. 2) and the part cut off (c.I3). Where a drawn straight line
    of the figure already runs on beyond V, I.3 is done as Euclid does it: at V the straight line VM equal to XY is
    placed (I.2), the circle about V through M is described, and N is marked where it meets the drawn line (produced
    beyond its end, where the circle falls beyond it). Returns the step concluding VN equals XY."""
    a, v, x, y = (p.value["pt"] for p in (A, V, X, Y))
    m = t.coords
    u = P.sub(m[v], m[a])
    L = math.hypot(*u)
    u = (u[0] / L, u[1] / L)
    ell = math.dist(m[x], m[y])
    near = P.add_at(m[v], u, 1e-3 * t.scale)
    if t.on_drawn(a, v, near) is None and (t.segs.get("".join(sorted(a + v))) or not t.drawn(a, v)):
        ray = t.produce(A, V, f"produce {a}{v} beyond {v}")
        N = t.tool("c.I3", [ray, A, V, X, Y], name, f"cut off {v}{name} equal to {x}{y}")
        return pick(N, eq([seg(v, name)], [seg(x, y)]))
    R = t.points
    mn = fresh_names(t, 1, avoid=name)[0]
    M = t.tool("c.I2", [V, X, Y], mn, f"at {v} place {v}{mn} equal to {x}{y}")
    c = t.step("g.circle", [V, M], f"with centre {v} and distance {v}{mn} describe a circle")
    at = P.add_at(m[v], u, ell)
    obj = t.on_drawn(a, v, at)
    if obj is None:
        # the drawn straight line beyond V ends short of the circle: produce it beyond that end
        ends = [o for o in t.objs if o[0] == "seg" and P.collinear(m[a], m[v], m[o[1]]) and P.collinear(m[a], m[v], m[o[2]])]
        far = max((p for o in ends for p in o[1:3]), key=lambda p: P.dot(P.sub(m[p], m[v]), u))
        other = [p for o in ends for p in o[1:3] if p != far and (far in o[1:3])][0]
        obj = t.produce(R[other], R[far], f"produce {other}{far} beyond {far}")
        ends_ = (other, far)
    else:
        ends_ = tuple(obj.value.get("seg") or obj.value.get("ray"))
    N = t.step("g.mark", [c, obj, V, M] + [R[p] for p in ends_], f"mark {name}, where the circle meets {a}{v} produced beyond {v}",
               result=pt(name, *at))
    r = t.step("def.circle", [c, V, M, N], f"{name} is on the circle: {v}{name} equals {v}{mn}")
    return t.step("ax.trans", [r, pick(M, eq([seg(v, mn)], [seg(x, y)]))], f"and {v}{mn} equals {x}{y}: so {v}{name} equals {x}{y}")


def equiangular_triangles_contain_equal_rectangles_crosswise(t, V1, A1, B1, V2, A2, B2, eV, eA, reason, as_rect=None):
    """eV: the angle A1 V1 B1 equals the angle A2 V2 B2; eA: the angle V1 A1 B1 equals the angle V2 A2 B2.
    Returns the step concluding the rectangle V1A1, V2B2 equals the rectangle V1B1, V2A2. `as_rect`: a dict from a
    side among V1A1, V2B2, V1B1, V2A2 to the fact that it equals another straight line; the rectangles are then
    read as contained by those lines (Book II Def. 1)."""
    v1, a1, b1, v2, a2, b2 = (x.value["pt"] for x in (V1, A1, B1, V2, A2, B2))
    as_rect = as_rect or {}
    with t.use("lem:equiangular_triangles_contain_equal_rectangles_crosswise", reason,
               inputs=[V1, A1, B1, V2, A2, B2, eV, eA] + list(as_rect.values())):
        R = t.points
        e_, d_ = fresh_names(t, 2)
        for x, y in ((v2, a2), (v2, b2)):
            if not t.drawn(x, y):
                t.step("g.join", [R[x], R[y]], f"join {x}{y}")
        eE = cut_off_beyond(t, A1, V1, V2, B2, e_)
        eD = cut_off_beyond(t, B1, V1, V2, A2, d_)
        E, D = R[e_], R[d_]
        t.step("g.join", [D, E], f"join {d_}{e_}")
        x = t.step("I.15", [A1, E, B1, D, V1], f"{a1}{e_} and {b1}{d_} cut at {v1}: the vertical angles {a1}{v1}{b1}, {e_}{v1}{d_} are equal")
        x = t.step("ax.trans", [x, eV], f"so the angle {d_}{v1}{e_} equals the angle {a2}{v2}{b2}")
        k = t.step("I.4", [eD, eE, x], f"{d_}{v1}, {v1}{e_} equal {a2}{v2}, {v2}{b2} and contain equal angles: the triangles {v1}{d_}{e_}, {v2}{a2}{b2} are equal in every respect")
        y = t.step("ax.trans", [pick(k, eq([ang(v1, d_, e_)], [ang(v2, a2, b2)])), eA],
                   f"so the angle {v1}{d_}{e_} equals the angle {v2}{a2}{b2}, which equals the angle {v1}{a1}{b1}")
        m = t.coords
        # the angle at A1 on the base B1E, against a right angle
        u, w = P.sub(m[b1], m[a1]), P.sub(m[e_], m[a1])
        acute = P.dot(u, w) > 0
        opts = [f"on the base {b1}{e_}", f"on the base {a1}{d_}"]
        t.plan(opts, opts[0] if acute else opts[1], f"whether the angle {b1}{a1}{e_} is less than a right angle",
               f"the angle {b1}{a1}{e_} is {'less' if acute else 'not less'} than a right angle: "
               f"{'it stands' if acute else 'the angle ' + a1 + b1 + d_ + ' stands'} in the greater segment of its base")
        if acute:
            s1 = t.step("fig.same_angle", [V1, D, E, B1], f"{b1} is on {d_}{v1} produced, so the angle {v1}{d_}{e_} is the angle {b1}{d_}{e_}")
            s2 = t.step("fig.same_angle", [V1, A1, B1, E], f"{e_} is on {a1}{v1} produced, so the angle {v1}{a1}{b1} is the angle {e_}{a1}{b1}")
            q = t.step("ax.subst", [y, s1], f"so the angle {b1}{d_}{e_} equals the angle {v1}{a1}{b1}", out=ang(v1, d_, e_))
            q = t.step("ax.subst", [q, s2], f"which is the angle {b1}{a1}{e_}: {d_} and {a1} see {b1}{e_} under equal angles", out=ang(v1, a1, b1))
            base, P1, Q1 = (B1, E), A1, D
        else:
            # the third angles: at E in V1DE and at B1 in V1A1B1
            s_1 = t.step("I.32.sum", [V1, D, E], f"the three angles of the triangle {v1}{d_}{e_} together equal two right angles")
            s_2 = t.step("I.32.sum", [V1, A1, B1], f"the three angles of the triangle {v1}{a1}{b1} together equal two right angles")
            w_ = t.step("ax.trans", [s_1, s_2], f"so the angles of {v1}{d_}{e_} together equal the angles of {v1}{a1}{b1} together")
            vv = t.step("I.15", [A1, E, B1, D, V1], f"the vertical angles {a1}{v1}{b1}, {e_}{v1}{d_} are equal")
            w_ = t.step("ax.subst", [w_, vv], f"put the angle {a1}{v1}{b1} for its equal {e_}{v1}{d_}", out=ang(e_, v1, d_))
            w_ = t.step("ax.subst", [w_, y], f"put the angle {v1}{a1}{b1} for its equal {v1}{d_}{e_}", out=ang(v1, d_, e_))
            w_ = t.step("ax.cancel", [w_], f"take the equal angles away: the angle {v1}{e_}{d_} equals the angle {v1}{b1}{a1}")
            s1 = t.step("fig.same_angle", [V1, E, D, A1], f"{a1} is on {e_}{v1} produced, so the angle {v1}{e_}{d_} is the angle {a1}{e_}{d_}")
            s2 = t.step("fig.same_angle", [V1, B1, A1, D], f"{d_} is on {b1}{v1} produced, so the angle {v1}{b1}{a1} is the angle {d_}{b1}{a1}")
            q = t.step("ax.subst", [w_, s1], f"so the angle {a1}{e_}{d_} equals the angle {v1}{b1}{a1}", out=ang(v1, e_, d_))
            q = t.step("ax.subst", [q, s2], f"which is the angle {d_}{b1}{a1}: {e_} and {b1} see {a1}{d_} under equal angles", out=ang(v1, b1, a1))
            base, P1, Q1 = (A1, D), B1, E
        X, Y = base
        kc, F, _, ons = circle_described_about_triangle(t, X, Y, P1, f"describe a circle about the triangle {X.value['pt']}{Y.value['pt']}{P1.value['pt']}")
        m = t.coords
        # the places Q1 is drawn at in the supposed figures: nearer the base and farther, on its side
        mid = ((m[X.value["pt"]][0] + m[Y.value["pt"]][0]) / 2, (m[X.value["pt"]][1] + m[Y.value["pt"]][1]) / 2)
        qq = m[Q1.value["pt"]]
        at_in = (mid[0] + 0.7 * (qq[0] - mid[0]), mid[1] + 0.7 * (qq[1] - mid[1]))
        at_out = (mid[0] + 1.4 * (qq[0] - mid[0]), mid[1] + 1.4 * (qq[1] - mid[1]))
        on_q = equal_angles_on_same_base_lie_on_one_circle(t, kc, F, X, Y, P1, Q1, q, ons[Y.value["pt"]], ons[P1.value["pt"]], at_in, at_out)
        ons = dict(ons)
        ons[Q1.value["pt"]] = on_q
        W0 = X
        ons.pop(W0.value["pt"], None)

        def chain(f, cut, other):
            """f: the cut-off segment `cut` equals the side `other` of the second triangle; read on as as_rect says."""
            g = as_rect.get(other)
            if g is None:
                return f
            z = [x for x in P.eq_sides_of(P.one_fact(g.value)) if x != [other]][0][0][2:]
            return t.step("ax.trans", [f, g], f"{cut[2:]} equals {other[2:]}, which equals {z}")
        r1 = {seg(v1, a1): as_rect.get(seg(v1, a1)), seg(v1, e_): chain(eE, seg(v1, e_), seg(v2, b2))}
        r2 = {seg(v1, b1): as_rect.get(seg(v1, b1)), seg(v1, d_): chain(eD, seg(v1, d_), seg(v2, a2))}
        r1 = {k_: v_ for k_, v_ in r1.items() if v_ is not None}
        r2 = {k_: v_ for k_, v_ in r2.items() if v_ is not None}
        return chords_cutting_within_circle_contain_equal_rectangles(
            t, kc, F, W0, A1, E, B1, D, V1, f"the chords {a1}{e_}, {b1}{d_} cut at {v1} within the circle: the rectangles of their segments are equal",
            ons=ons, as_rect=[r1, r2])
