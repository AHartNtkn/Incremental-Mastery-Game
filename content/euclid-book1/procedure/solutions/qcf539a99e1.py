KIND = "construction"


def solve():
    import math
    # the given straight line AB
    g = {"A": pt("A", 0.10, 0.62), "B": pt("B", 0.90, 0.55)}
    g.update(segs("AB"))
    goal = [eq([seg("A", "B")], [seg("A", "K")] * 7), eq([seg("A", "X")], [seg("A", "K")] * 6),
            eq([seg("B", "X")], [seg("A", "K")] * 5)]
    t, (A, B) = setup(g, "A", "B")
    th = math.radians(-31)
    u = 0.093
    c_at = (0.10 + u * math.cos(th), 0.62 + u * math.sin(th))
    Ps, w, parts = s0_divide_into_equal_parts(t, A, B, 7, "CDEFGHJ", "KLMNPQ", "abcdef", "ghjkmn", "pqstuv", c_at,
                                              "divide AB into seven equal parts, each the side of the unit the triangle's sides are measured by")
    K, L, M, N, Pp, Q = Ps
    part = dict(zip(("KL", "LM", "MN", "NP", "PQ", "QB"), parts))

    def run_of(pts, what):
        """The straight line from the first point to the last is the parts between them together, each equal to AK."""
        names_ = [x.value["pt"] for x in pts]
        a, z = names_[0], names_[-1]
        v = t.step("fig.seg_sum", [pts[0], pts[1], pts[-1]], f"{names_[1]} is on {a}{z}: {a}{z} is {a}{names_[1]} and {names_[1]}{z} together")
        for i in range(1, len(pts) - 2):
            s = t.step("fig.seg_sum", [pts[i], pts[i + 1], pts[-1]],
                       f"{names_[i + 1]} is on {names_[i]}{z}: {names_[i]}{z} is {names_[i]}{names_[i + 1]} and {names_[i + 1]}{z} together")
            v = t.step("ax.subst", [v, s], f"so {a}{z} is " + ", ".join(names_[j] + names_[j + 1] for j in range(i + 1)) + f" and {names_[i + 1]}{z} together",
                       out=seg(names_[i], z))
        for i in range(len(pts) - 1):
            x = names_[i] + names_[i + 1]
            if x in part:
                v = t.step("ax.subst", [v, part[x]], f"{x} is one of the parts, equal to AK: put AK for {x}", out=seg(*x))
        t.steps[-1]["reason"] += f": so {what}"
        return v

    aq = run_of([A, K, L, M, N, Pp, Q], "AQ is six times AK")
    bl = run_of([L, M, N, Pp, Q, B], "LB is five times AK")
    # the three straight lines AB, AQ, LB: any two together greater than the third
    Y = t.tool("c.I3", [t.produce(B, A, "produce BA beyond A"), B, A, A, Q], "Y", "from A on BA produced cut off AY equal to AQ")
    s = t.step("fig.seg_sum", [B, A, Y], "A is on BY: BY is BA and AY together")
    h1 = t.step("ax.whole_part_seg", [B, L, Y], "L is on BY: the whole BY is greater than its part BL")
    h1 = t.step("ax.subst", [h1, s], "so BA and AY together are greater than BL", out=seg("B", "Y"))
    h1 = t.step("ax.subst", [h1, pick(Y, P.facts_of(Y.value)[0])], "and AY equals AQ: AB and AQ together are greater than BL", out=seg("A", "Y"))
    Z = t.tool("c.I3", [t.produce(A, B, "produce AB beyond B"), A, B, B, L], "Z", "from B on AB produced cut off BZ equal to BL")
    s = t.step("fig.seg_sum", [A, B, Z], "B is on AZ: AZ is AB and BZ together")
    h2 = t.step("ax.whole_part_seg", [A, Q, Z], "Q is on AZ: the whole AZ is greater than its part AQ")
    h2 = t.step("ax.subst", [h2, s], "so AB and BZ together are greater than AQ", out=seg("A", "Z"))
    h2 = t.step("ax.subst", [h2, pick(Z, P.facts_of(Z.value)[0])], "and BZ equals BL: AB and BL together are greater than AQ", out=seg("B", "Z"))
    h3 = t.step("ax.whole_part_seg", [B, Q, L], "Q is on BL: the whole BL is greater than its part BQ")
    c = t.step("ax.common", [A, Q], "AQ equals itself")
    h3 = t.step("ax.add_unequal", [h3, c], "add AQ to both: AQ and BL together are greater than AQ and QB together")
    s = t.step("fig.seg_sum", [A, Q, B], "Q is on AB: AB is AQ and QB together")
    h3 = t.step("ax.subst", [h3, s], "so AQ and BL together are greater than AB",
                result=gt([seg("A", "Q"), seg("B", "L")], [seg("A", "B")]))
    X = t.tool("c.I22", [A, B, A, Q, B, L, h1, h2, h3], "X",
               "any two of AB, AQ, BL are together greater than the third: on AB construct the triangle ABX with AX equal to AQ and BX equal to BL")
    t.step("g.join", [A, X], "join AX")
    t.step("g.join", [B, X], "join BX")
    ax_ = t.step("ax.trans", [pick(X, P.facts_of(X.value)[0]), aq], "AX equals AQ, six times AK: AX is six times AK")
    bx_ = t.step("ax.trans", [pick(X, P.facts_of(X.value)[1]), bl], "BX equals BL, five times AK: BX is five times AK")
    t.step("g.state", [w, ax_, bx_], "the sides AB, AX, BX are seven, six and five times AK: they are as 7, 6 and 5, and AB, the given straight line, is the longest")
    g["goal"] = goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g, [("seven_equal_parts", t)]
