"""Lemma: in a right-angled triangle the middle point of the side opposite the right angle is as far from the right
angle as from the ends of that side (the converse of lem:angle_in_semicircle_right), proved from Book I."""


def middle_of_hypotenuse_as_far_from_right_angle_as_from_ends(t, A, F, C, N, eAN, rF, reason):
    """In the triangle AFC right-angled at F, the middle point N of AC is as far from F as from A:
    NF equals NA. eAN states AN = NC, rF the angle AFC a right angle; FN is drawn. Book I proves it: FN
    produced to G, with NG equal to FN, makes the triangles ANF, CNG equal (I.15, I.4), so AF is equal and
    parallel to CG (I.27), the angle FCG is right (I.29), the triangles AFC, GCF are equal (I.4), and FG,
    twice FN, equals AC, twice AN. Returns the ref of NF = NA."""
    a, f, c, n = (x.value["pt"] for x in (A, F, C, N))
    with t.use("lem:middle_of_hypotenuse_as_far_from_right_angle_as_from_ends", reason, inputs=[A, F, C, N, eAN, rF]):
        G_ = fresh_names(t, 1)[0]
        ray = t.produce(F, N, f"produce {f}{n} beyond {n}")
        G = t.tool("c.I3", [ray, F, N, F, N], G_, f"from {f}{n} produced cut off {n}{G_} equal to {f}{n}")
        g = G_
        t.step("g.join", [C, G], f"join {c}{g}")
        eNG = pick(G, eq([seg(n, g)], [seg(f, n)]))
        v = t.step("I.15", [A, C, F, G, N], f"{a}{c} and {f}{g} cut at {n}: the vertical angles {a}{n}{f}, {c}{n}{g} are equal")
        k = t.step("I.4", [eAN, eNG, v], f"{a}{n}, {n}{f} equal {c}{n}, {n}{g} and contain equal angles: "
                   f"the triangles {a}{n}{f} and {c}{n}{g} are equal in every respect")
        s1 = t.step("fig.same_angle", [C, A, F, N], f"{n} is on {a}{c}, so the angle {n}{a}{f} is the angle {c}{a}{f}")
        s2 = t.step("fig.same_angle", [A, C, G, N], f"{n} is on {c}{a}, so the angle {n}{c}{g} is the angle {a}{c}{g}")
        s3 = t.step("ax.trans", [s1, pick(k, eq([ang(n, a, f)], [ang(n, c, g)]))], f"so the angle {c}{a}{f} equals the angle {n}{c}{g}")
        s4 = t.step("ax.trans", [s3, s2], f"and so the alternate angles {c}{a}{f}, {a}{c}{g} are equal")
        p = t.step("I.27", [s4, F, A, C, G, A, C], f"{a}{c} falls on {a}{f} and {c}{g} making the alternate angles equal: {a}{f} is parallel to {c}{g}")
        i = t.step("I.29.int", [p, F, A, C, G, F, C],
                   f"{f}{c} falls on the parallels {a}{f}, {c}{g}: the interior angles {a}{f}{c}, {f}{c}{g} on one side together equal two right angles")
        r1 = t.step("ax.subtract", [i, rF], f"the angle {a}{f}{c} is a right angle, so the angle {f}{c}{g} is a right angle",
                    result=eq([ang(f, c, g)], ["R"]))
        r2 = t.step("ax.trans", [rF, r1], f"so the angles {a}{f}{c}, {g}{c}{f} are equal, each a right angle")
        cm = t.step("ax.common", [F, C], f"{f}{c} is common to the triangles {a}{f}{c} and {g}{c}{f}")
        k2 = t.step("I.4", [pick(k, eq([seg(a, f)], [seg(c, g)])), cm, r2],
                    f"{a}{f}, {f}{c} equal {g}{c}, {c}{f} and contain right angles: the bases {a}{c} and {g}{f} are equal")
        q1 = t.step("fig.seg_sum", [F, N, G], f"{n} is on {f}{g}: {f}{g} is {f}{n}, {n}{g} together")
        q2 = t.step("ax.subst", [q1, eNG], f"{n}{g} equals {f}{n}: {f}{g} is {f}{n} twice", result=eq([seg(f, g)], [seg(f, n), seg(f, n)]))
        q3 = t.step("fig.seg_sum", [A, N, C], f"{n} is on {a}{c}: {a}{c} is {a}{n}, {n}{c} together")
        q4 = t.step("ax.subst", [q3, eAN], f"{n}{c} equals {a}{n}: {a}{c} is {a}{n} twice", result=eq([seg(a, c)], [seg(a, n), seg(a, n)]))
        q5 = t.step("ax.trans", [q4, pick(k2, eq([seg(a, c)], [seg(f, g)]))], f"so {f}{g} is {a}{n} twice")
        q6 = t.step("ax.trans", [q5, q2], f"so {f}{n} twice equals {a}{n} twice")
        return t.step("ax.halves", [q6], f"halves of equals are equal: {n}{f} equals {n}{a}")
