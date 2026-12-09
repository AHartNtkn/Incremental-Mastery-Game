"""Lemma (Book II.3, with the whole's second side any straight line equal to the part; proved from Book I by
Euclid's own figure): if a straight line AB be cut at random at C, and W equals CB, the rectangle contained by AB
and W equals the rectangle contained by AC, CB together with the square on CB. (Where W is CB itself this is
II.3, tools/lemmas/s4_ii3.py; this lemma is used where the rectangle is named by a line equal to the part.)

s8_rect_whole_and_line_equal_to_part(t, A, C, B, reason, side, whole=None, flip=False): C lies on the drawn
straight line AB between A and B; `side` is the fact stating CB equal to W. Describes the square CBED on CB (I.46), draws through A the
parallel to CD meeting ED produced at F (I.31), and reads the figure ABEF as the rectangle AB, W (it is
right-angled at B, and BE equals CB, which equals W), the figure ACDF as the rectangle AC, CB, and CBED as the
square on CB (Book II Def. 1, I.34). Writes the solution beneath one step named
"lem:rectangle_whole_and_line_equal_to_part" and returns the ref of: the rectangle AB, W equals the rectangle
AC, CB with the square on CB. `whole`, a fact stating AB equal to a straight line U, reads the whole rectangle as
the rectangle U, W (the definition reads a rectangle by straight lines equal to its sides). `flip` describes the
square on the other side of AB (on the right of the direction C to B rather than the left)."""


def solve_line_meet_place(m, a, k, e, d):
    """Where the straight line through the point a and the place k meets the straight line ed."""
    return _line_meet(m[a], k, m[e], m[d])[0]


def s8_rect_whole_and_line_equal_to_part(t, A, C, B, reason, side, whole=None, flip=False):
    a, c, b = (x.value["pt"] for x in (A, C, B))
    e, d, f = trace_fresh(t, 3)
    q = P.quad
    with t.use("lem:rectangle_whole_and_line_equal_to_part", reason):
        sq = t.tool("c.I46", [B, C] if flip else [C, B], d + e if flip else e + d, f"on {c}{b} describe the square {c}{b}{e}{d}")
        E, D = t.points[e], t.points[d]
        R = {a: A, b: B, c: C, e: E, d: D}
        for x, y in ((b, e), (e, d), (d, c)):
            t.step("g.join", [R[x], R[y]], f"join {x}{y}")
        sqf = pick(sq, ["sq", P.fig_name("sq", c + b + e + d)])
        pg, right, (pCD_BE, pCB_DE) = square_is_pg(t, sqf, c + b + e + d, R, pars=True)
        # through A the parallel to CD, meeting ED produced at F
        k_ = trace_fresh(t, 1, avoid=(f,))[0]
        m = t.coords
        hit = solve_line_meet_place(m, a, P.WANT["c.I31.line"]([A.value, C.value, D.value], k_)[0], e, d)
        K_ = free_point(t, "c.I31.line", [A, C, D], k_, f"through {a} draw a straight line parallel to {c}{d}",
                        avoid=[hit], avoid_lines=[(m[e], m[d])])
        line = {"K": K_, "aux": k_, "fact": pick(K_, P.par(a + k_, c + d)), "rays": {}}
        F, pAF, _ = parallel_meet(t, A, C, D, E, D, f, None, line=line)
        pAF_BE = t.step("I.30", i30(t, pAF, pCD_BE), f"{a}{f} and {b}{e} are both parallel to {c}{d}, so they are parallel to one another")
        x = t.step("fig.par_on_line", [pCB_DE, B, C, A], f"{a} is on {b}{c} produced: {b}{a} is parallel to {d}{e}")
        pAB_FE = t.step("fig.par_on_line", [x, E, D, F], f"{f} is on {e}{d} produced: {e}{f} is parallel to {b}{a}")
        x = t.step("fig.par_on_line", [pCB_DE, C, B, A], f"{a} is on {b}{c} produced: {c}{a} is parallel to {d}{e}")
        pAC_FD = t.step("fig.par_on_line", [x, D, E, F], f"{f} is on {e}{d} produced: {d}{f} is parallel to {c}{a}")
        pgW = t.step("def.parallelogram_from", [A, B, E, F, pAB_FE, pAF_BE],
                     f"{a}{b} is parallel to {f}{e} and {a}{f} to {b}{e}: {a}{b}{e}{f} is a parallelogram")
        pgP = t.step("def.parallelogram_from", [A, C, D, F, pAC_FD, pAF],
                     f"{a}{c} is parallel to {f}{d} and {a}{f} to {c}{d}: {a}{c}{d}{f} is a parallelogram")
        # the right angles at B and at C
        rB = t.step("fig.same_angle", [C, B, E, A], f"{a} is on {b}{c} produced, so the angle {a}{b}{e} is the angle {c}{b}{e}")
        rB = t.step("ax.trans", [right[ang(c, b, e)], rB], f"so the angle {a}{b}{e} is a right angle")
        rC = t.step("I.13", [D, C, A, B], f"{d}{c} stands on the straight line {a}{b}: the angles {d}{c}{a}, {d}{c}{b} together are two right angles")
        rC = t.step("ax.subst", [rC, right[ang(b, c, d)]], f"the angle {d}{c}{b} is a right angle", out=ang(b, c, d))
        rC = t.step("ax.cancel", [rC], f"take a right angle from both: the angle {a}{c}{d} is a right angle")
        eBE = t.step("def.square", [sqf], f"{b}{e} equals {c}{b}, sides of the square", result=eq([seg(b, e)], [seg(b, c)]))
        eCD = t.step("def.square", [sqf], f"{c}{d} equals {c}{b}, sides of the square", result=eq([seg(c, d)], [seg(b, c)]))
        u, v = P.eq_sides_of(P.one_fact(side.value))
        w = (v if u == [seg(b, c)] else u)[0][2:]
        eBE = t.step("ax.trans", [eBE, side], f"and {c}{b} equals {w}: {b}{e} equals {w}")
        if whole is not None:
            u, v = P.eq_sides_of(P.one_fact(whole.value))
            U = (v if u == [seg(a, b)] else u)[0][2:]
            whole_txt = f"{U}, {w}"
            why = f"it is contained by {a}{b}, {b}{e}, and {a}{b} equals {U}, {b}{e} equals {w}"
        else:
            whole_txt = f"{a}{b}, {w}"
            why = f"it is contained by {a}{b}, {b}{e}, and {b}{e} equals {w}"
        rW = t.step("def.II.1", [pgW, rB, eBE] + ([whole] if whole is not None else []),
                    f"{a}{b}{e}{f} is right-angled at {b}: {why}, so it is the rectangle {whole_txt}")
        rP = t.step("def.II.1", [pgP, rC, eCD],
                    f"{a}{c}{d}{f} is right-angled at {c}: it is contained by {a}{c}, {c}{d}, and {c}{d} equals {c}{b}, so it is the rectangle {a}{c}, {c}{b}")
        sqq = t.step("lem.square_figure", [sqf, C, B], f"the figure {c}{b}{e}{d} is the square on {c}{b}")
        x = t.step("fig.area_split", [A, B, E, F, C, D], f"{c}{d} cuts {a}{b}{e}{f} into {a}{c}{d}{f} and {c}{b}{e}{d}")
        x = t.step("ax.subst", [x, rW], f"{a}{b}{e}{f} is the rectangle {whole_txt}", out=q(a, b, e, f))
        x = t.step("ax.subst", [x, rP], f"{a}{c}{d}{f} is the rectangle {a}{c}, {c}{b}", out=q(a, c, d, f))
        return t.step("ax.subst", [x, sqq],
                      f"and {c}{b}{e}{d} is the square on {c}{b}: the rectangle {whole_txt} equals the rectangle {a}{c}, {c}{b} with the square on {c}{b}",
                      out=q(c, b, e, d))
