"""Lemma (Book II.3, proved from Book I): if a straight line be cut at random, the rectangle contained by the whole
and one of the parts is equal to the rectangle contained by the parts together with the square on the aforesaid
part. Euclid's figure: on the part CB describe the square CEFB (I.46); through A draw AK parallel to CE (I.31),
meeting FE produced at K. Then AF is cut by CE into AE and CF; AF is the rectangle contained by AB, BC (it is
contained by AB, BF, and BF equals BC), AE the rectangle contained by AC, CB (CE equals CB), CF the square on CB.

s4_ii3(t, A, B, C, reason, away=None): C is on the drawn straight line AB, between A and B. Writes the proof beneath
one step named "lem:rectangle_whole_and_part" and returns the ref of: the rectangle AB, BC equals the rectangle
AC, CB together with the square on CB. The square is described on the side of AB away from the point `away` (a
ref), if given."""


def s4_ii3(t, A, B, C, reason, away=None):
    a, b, c = (x.value["pt"] for x in (A, B, C))
    with t.use("lem:rectangle_whole_and_part", reason):
        m = t.coords
        e_, f_ = trace_fresh(t, 2)
        left = P.cross(P.sub(m[c], m[b]), P.sub(m[away.value["pt"]], m[b])) > 0 if away is not None else False
        if not left:
            sq = t.tool("c.I46", [B, C], e_ + f_, f"on {c}{b} describe the square {c}{e_}{f_}{b}")
        else:
            sq = t.tool("c.I46", [C, B], f_ + e_, f"on {c}{b} describe the square {c}{e_}{f_}{b}")
        E, F = t.points[e_], t.points[f_]
        R = {a: A, b: B, c: C, e_: E, f_: F}
        for x, y in ((c, e_), (e_, f_), (f_, b)):
            if not t.drawn(x, y):   # a side may lie along a line drawn already
                t.step("g.join", [R[x], R[y]], f"join {x}{y}")
        sqf = pick(sq, P.facts_of(sq.value)[0])
        nm = sqf.value[1]
        pgS, right, (q1, q2) = square_is_pg(t, sqf, nm, R, pars=True)
        for x, y, z in ((b, c, e_), (c, b, f_)):
            if ang(x, y, z) not in right:
                right[ang(x, y, z)] = t.step("def.square", [sqf], f"{nm} is a square, so its angle {x}{y}{z} is a right angle",
                                             result=eq([ang(x, y, z)], ["R"]))
        par_ = {frozenset(map(frozenset, (P.facts_of(q.value)[0][1], P.facts_of(q.value)[0][2]))): q for q in (q1, q2)}
        pCE_BF = par_[frozenset({frozenset(c + e_), frozenset(b + f_)})]
        pCB_EF = par_[frozenset({frozenset(c + b), frozenset(e_ + f_)})]
        eCE = t.step("def.square", [sqf], f"the sides {c}{e_} and {c}{b} of the square are equal",
                     result=eq([seg(c, e_)], [seg(c, b)]))
        eBF = t.step("def.square", [sqf], f"the sides {b}{f_} and {b}{c} of the square are equal",
                     result=eq([seg(b, f_)], [seg(b, c)]))
        # through A the parallel to CE, meeting FE produced at K
        m = t.coords
        hit = _line_meet(m[a], P.add_at(m[a], P.sub(m[e_], m[c]), 1.0), m[e_], m[f_])[0]
        x1 = trace_fresh(t, 1)[0]
        X1 = free_point(t, "c.I31.line", [A, C, E], x1, f"through {a} draw {a}{x1} parallel to {c}{e_}", avoid=[hit],
                        avoid_lines=[(m[e_], m[f_])])
        k_ = trace_fresh(t, 1)[0]
        K = line_meet(t, A, X1, F, E, k_)
        R[k_] = K
        pAK = t.step("fig.par_on_line", [pick(X1, P.par(a + x1, c + e_)), A, X1, K],
                     f"{k_} is on the parallel through {a}, so {a}{k_} is parallel to {c}{e_}")
        pAK_BF = t.step("I.30", i30(t, pAK, pCE_BF), f"{a}{k_} and {b}{f_} are both parallel to {c}{e_}, so they are parallel")
        gAC = t.step("def.parallelogram_from", [A, C, E, K, pCB_EF, pAK],
                     f"{a}{c} is parallel to {e_}{k_} and {a}{k_} to {c}{e_}: {a}{c}{e_}{k_} is a parallelogram")
        gAB = t.step("def.parallelogram_from", [A, B, F, K, pCB_EF, pAK_BF],
                     f"{a}{b} is parallel to {f_}{k_} and {a}{k_} to {b}{f_}: {a}{b}{f_}{k_} is a parallelogram")
        # ABFK is the rectangle AB, BC
        s = t.step("fig.same_angle", [C, B, F, A], f"{a} is on {b}{c}, so the angle {c}{b}{f_} is the angle {a}{b}{f_}")
        rB = t.step("ax.trans", [s, right[ang(c, b, f_)]], f"so the angle {a}{b}{f_} is a right angle")
        rAB = t.step("def.II.1", [gAB, rB, eBF], f"{a}{b}{f_}{k_} is right-angled at {b}: it is contained by {a}{b}, {b}{f_}, "
                     f"and {b}{f_} equals {b}{c}, so it is the rectangle {a}{b}, {b}{c}")
        # ACEK is the rectangle AC, CB
        s = t.step("I.13", [E, C, A, B], f"{e_}{c} stands on {a}{b}: the angles {e_}{c}{a} and {e_}{c}{b} together equal two right angles")
        s = t.step("ax.subst", [s, right[ang(b, c, e_)]], f"the angle {e_}{c}{b} is a right angle", out=ang(b, c, e_))
        rC = t.step("ax.cancel", [s], f"take a right angle from both: the angle {a}{c}{e_} is a right angle")
        rAC = t.step("def.II.1", [gAC, rC, eCE], f"{a}{c}{e_}{k_} is right-angled at {c}: it is contained by {a}{c}, {c}{e_}, "
                     f"and {c}{e_} equals {c}{b}, so it is the rectangle {a}{c}, {c}{b}")
        # CE cuts ABFK into ACEK and the square
        w = t.step("fig.area_split", [A, B, F, K, C, E], f"{c}{e_} cuts {a}{b}{f_}{k_} into {a}{c}{e_}{k_} and {c}{b}{f_}{e_}")
        fB = t.step("lem.square_figure", [sqf, C, B], f"the figure {c}{e_}{f_}{b} is the square on {c}{b}")
        w = t.step("ax.subst", [w, rAB], f"{a}{b}{f_}{k_} is the rectangle {a}{b}, {b}{c}", out=P.quad(a, b, f_, k_))
        w = t.step("ax.subst", [w, rAC], f"{a}{c}{e_}{k_} is the rectangle {a}{c}, {c}{b}", out=P.quad(a, c, e_, k_))
        return t.step("ax.subst", [w, fB], f"and {c}{b}{f_}{e_} is the square on {c}{b}: the rectangle {a}{b}, {b}{c} equals "
                      f"the rectangle {a}{c}, {c}{b} with the square on {c}{b}", out=P.quad(*nm))
