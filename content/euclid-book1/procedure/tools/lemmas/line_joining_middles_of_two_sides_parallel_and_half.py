"""Lemma: the straight line joining the middle points of two sides of a triangle is parallel to the third side
and half of it. Proved from Book I (I.15, I.4, I.27, I.33), Euclid's way of doubling the line."""


def line_joining_middles_of_two_sides_parallel_and_half(t, A, B, C, D, E, hD, hE, reason):
    """The triangle ABC; D on AB with AD equal to DB (the ref hD), E on AC with AE equal to EC (hE). Returns the refs of DE parallel to BC and of
    BC equal to DE, DE together."""
    a, b, c, d, e = (x.value["pt"] for x in (A, B, C, D, E))
    with t.use("lem:line_joining_middles_of_two_sides_parallel_and_half", reason, inputs=[A, B, C, D, E, hD, hE]):
        if not t.drawn(d, e):
            t.step("g.join", [D, E], f"join {d}{e}")
        ray = t.produce(D, E, f"produce {d}{e} beyond {e}")
        f = fresh_names(t, 1)[0]
        F = t.tool("c.I3", [ray, D, E, D, E], f, f"from {d}{e} produced cut off {e}{f} equal to {d}{e}")
        t.step("g.join", [C, F], f"join {c}{f}")
        eEF = pick(F, eq([seg(e, f)], [seg(d, e)]))
        v = t.step("I.15", [D, F, A, C, E], f"{d}{f} and {a}{c} cut at {e}: the vertical angles {d}{e}{a} and {f}{e}{c} are equal")
        k = t.step("I.4", [hE, eEF, v], f"{a}{e}, {e}{d} equal {c}{e}, {e}{f} and contain equal angles: the triangles "
                   f"{a}{e}{d} and {c}{e}{f} are equal in every respect")
        x1 = t.step("fig.same_angle", [E, A, D, C], f"{e} is on {a}{c}, so the angle {d}{a}{e} is the angle {d}{a}{c}")
        x2 = t.step("fig.same_angle", [E, C, F, A], f"{e} is on {c}{a}, so the angle {e}{c}{f} is the angle {a}{c}{f}")
        x3 = t.step("ax.trans", [x1, pick(k, eq([ang(d, a, e)], [ang(e, c, f)]))], f"so the angle {d}{a}{c} equals the angle {e}{c}{f}")
        x4 = t.step("ax.trans", [x3, x2], f"and so equals the angle {a}{c}{f}")
        p1 = t.step("I.27", [x4, D, B, C, F, A, C], f"{a}{c} falls on {a}{b} and {c}{f} making the alternate angles "
                    f"{d}{a}{c} and {a}{c}{f} equal: {d}{b} is parallel to {c}{f}")
        e1 = t.step("ax.trans", [hD, pick(k, eq([seg(a, d)], [seg(c, f)]))], f"{d}{b} and {c}{f} both equal {a}{d}, so {d}{b} equals {c}{f}")
        q = t.step("I.33", [e1, p1, D, B, F, C], f"{d}{b} and {f}{c} are equal and parallel, so {d}{f} and {b}{c}, which join "
                   f"their ends, are equal and parallel")
        par_ = t.step("fig.par_on_line", [pick(q, P.par(b + c, d + f)), D, F, E], f"{e} is on {d}{f}, so {d}{e} is parallel to {b}{c}")
        s1 = t.step("fig.seg_sum", [D, E, F], f"{e} is on {d}{f}, so {d}{f} is {d}{e}, {e}{f} together")
        s2 = t.step("ax.subst", [s1, eEF], f"{e}{f} equals {d}{e}: {d}{f} is twice {d}{e}", out=seg(e, f))
        half = t.step("ax.trans", [pick(q, eq([seg(b, c)], [seg(d, f)])), s2], f"so {b}{c} is twice {d}{e}")
        return par_, half
