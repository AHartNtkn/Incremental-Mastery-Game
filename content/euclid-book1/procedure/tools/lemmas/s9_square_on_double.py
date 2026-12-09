"""Lemma (Book II.4's corollary for a line bisected, proved from Book I): the square on a straight line is four
times the square on its half.

s9_square_on_double(t, B, C, D, eBD, reason): D is on the drawn straight line BC, between B and C, and eBD is the
fact that BD equals DC. Writes the proof beneath one step named "lem:square_on_line_four_times_square_on_half"
and returns the ref of the conclusion that the square on BC equals four times the square on BD.

The proof: at D set up DX at right angles to BC and equal to DB; then XB and XC each have the square double the
square on BD (I.47), and the angle BXC is right (I.5, I.32), so the square on BC is the two together (I.47)."""


def s9_square_on_double(t, B, C, D, eBD, reason, away=None):
    """`away`: a point of the figure; the perpendicular at D is set up on the other side of BC from it, so that
    it is not drawn along a straight line the figure has already."""
    b, c, d = (x.value["pt"] for x in (B, C, D))
    sq = P.sq
    with t.use("lem:square_on_line_four_times_square_on_half", reason):
        m = t.coords
        # c.I11 sets the perpendicular up on the left of the direction from its first end to its second
        U, V = (B, C) if away is None or P.side(m[away.value["pt"]], m[b], m[c]) < 0 else (C, B)
        u_, v_ = U.value["pt"], V.value["pt"]
        k_ = s9_letters(t, 1)[0]
        K = free_point(t, "c.I11", [D, U, V], k_, f"at {d} draw {d}{k_} at right angles to {b}{c}")
        jK = t.step("g.join", [D, K], f"join {d}{k_}")
        circ = t.step("g.circle", [D, B], f"with centre {d} and distance {d}{b} describe a circle")
        u = P.sub(m[k_], m[d])
        r = P.dist(m[d], m[b]) / math.hypot(*u)
        x = s9_letters(t, 1)[0]
        X = t.step("g.mark", [circ, jK, D, B, D, K], f"mark {x} where the circle meets {d}{k_}",
                   result=pt(x, m[d][0] + r * u[0], m[d][1] + r * u[1]))
        eX = t.step("def.circle", [circ, D, B, X], f"{d}{x} is drawn from the centre to the circle, so it equals {d}{b}")
        a = t.step("fig.same_angle", [K, D, U, X], f"{x} is on {d}{k_}, so the angle {u_}{d}{x} is the angle {u_}{d}{k_}")
        rU = t.step("ax.trans", [a, pick(K, eq([ang(u_, d, k_)], ["R"]))], f"so the angle {u_}{d}{x} is a right angle")
        t.step("g.join", [B, X], f"join {b}{x}")
        t.step("g.join", [C, X], f"join {c}{x}")
        s = t.step("I.13", [X, D, U, V], f"{x}{d} stands on {b}{c} at {d}: the angles {x}{d}{u_}, {x}{d}{v_} together equal two right angles")
        s = t.step("ax.subst", [s, rU], f"the angle {x}{d}{u_} is a right angle", out=ang(u_, d, x))
        rV = t.step("ax.cancel", [s], f"take one right angle from both: the angle {x}{d}{v_} is a right angle")
        rB, rC = (rU, rV) if U is B else (rV, rU)
        eC = t.step("ax.trans", [eX, eBD], f"{d}{x} and {d}{c} both equal {d}{b}, so {d}{x} equals {d}{c}")
        # the squares on XB and XC
        q1 = t.step("I.47", [rB], f"{b}{d}{x} is right-angled at {d}: the square on {b}{x} equals the squares on {b}{d}, {d}{x}")
        e1 = t.step("lem.sq_of_equal", [eX], f"{d}{x} equals {d}{b}, so the squares on them are equal")
        q1 = t.step("ax.subst", [q1, e1], f"put the square on {b}{d} for the square on {d}{x}: the square on {b}{x} is twice the square on {b}{d}",
                    out=sq(d, x))
        q2 = t.step("I.47", [rC], f"{c}{d}{x} is right-angled at {d}: the square on {c}{x} equals the squares on {c}{d}, {d}{x}")
        e2 = t.step("lem.sq_of_equal", [eBD], f"{b}{d} equals {d}{c}, so the squares on them are equal")
        q2 = t.step("ax.subst", [q2, e2], f"put the square on {b}{d} for the square on {c}{d}", out=sq(c, d))
        q2 = t.step("ax.subst", [q2, e1], f"put the square on {b}{d} for the square on {d}{x}: the square on {c}{x} is twice the square on {b}{d}",
                    out=sq(d, x))
        # the angle BXC is right
        i1 = t.step("I.5", [eX], f"{d}{b} equals {d}{x}, so the angles {d}{b}{x}, {d}{x}{b} at the base of the triangle {d}{b}{x} are equal")
        i2 = t.step("I.5", [eC], f"{d}{x} equals {d}{c}, so the angles {d}{x}{c}, {d}{c}{x} at the base of the triangle {d}{x}{c} are equal")
        w = t.step("fig.ang_sum", [B, X, C, D], f"{d} is on {b}{c}, within the angle {b}{x}{c}: the angle {b}{x}{c} is the angles {b}{x}{d}, {d}{x}{c} together")
        s = t.step("I.32.sum", [X, B, C], f"the three angles of the triangle {x}{b}{c} together equal two right angles")
        y1 = t.step("fig.same_angle", [C, B, X, D], f"{d} is on {b}{c}, so the angle {x}{b}{c} is the angle {x}{b}{d}")
        y2 = t.step("fig.same_angle", [B, C, X, D], f"{d} is on {c}{b}, so the angle {x}{c}{b} is the angle {x}{c}{d}")
        s = t.step("ax.subst", [s, y1], f"put the angle {x}{b}{d} for the angle {x}{b}{c}", out=ang(x, b, c))
        s = t.step("ax.subst", [s, y2], f"put the angle {x}{c}{d} for the angle {x}{c}{b}", out=ang(x, c, b))
        s = t.step("ax.subst", [s, i1], f"put the equal angle {b}{x}{d} for the angle {x}{b}{d}", out=ang(x, b, d))
        s = t.step("ax.subst", [s, i2], f"put the equal angle {d}{x}{c} for the angle {x}{c}{d}", out=ang(x, c, d))
        s = t.step("ax.subst", [s, w], f"the angles {b}{x}{d}, {d}{x}{c} together are the angle {b}{x}{c}: so twice the angle {b}{x}{c} equals two right angles",
                   out=ang(b, x, d))
        rX = t.step("ax.halves", [s], f"halves of equals are equal: the angle {b}{x}{c} is a right angle")
        q = t.step("I.47", [rX], f"{b}{x}{c} is right-angled at {x}: the square on {b}{c} equals the squares on {b}{x}, {x}{c}")
        q = t.step("ax.subst", [q, q1], f"put twice the square on {b}{d} for the square on {b}{x}", out=sq(b, x))
        return t.step("ax.subst", [q, q2], f"and twice the square on {b}{d} for the square on {c}{x}: the square on {b}{c} is four times the square on {b}{d}",
                      out=sq(c, x))
