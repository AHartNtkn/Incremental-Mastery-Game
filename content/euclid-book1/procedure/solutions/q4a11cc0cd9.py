KIND = "construction"


def solve():
    # the given straight line AB
    g = {"A": pt("A", 0.08, 0.30), "B": pt("B", 0.92, 0.36)}
    g.update(segs("AB"))
    # what is asked: AN, where AB is seven times AK and AN is four times AK
    g["goal"] = [eq([seg("A", "B")], [seg("A", "K")] * 7), eq([seg("A", "N")], [seg("A", "K")] * 4)]
    t, (A, B) = setup(g, "A", "B")
    import math
    th = math.radians(33)
    u = 0.105
    c_at = (0.08 + u * math.cos(th), 0.30 + u * math.sin(th))
    Ps, w, parts = s0_divide_into_equal_parts(t, A, B, 7, "CDEFGHJ", "KLMNPQ", "abcdef", "ghjkmn", "STUVWX", c_at,
                                       "divide AB into seven equal parts")
    K, L, M, N = Ps[:4]
    # AN is four of the parts
    v = t.step("fig.seg_sum", [A, K, N], "K is on AN: AN is AK and KN together")
    s = t.step("fig.seg_sum", [K, L, N], "L is on KN: KN is KL and LN together")
    v = t.step("ax.subst", [v, s], "so AN is AK, KL and LN together", out=seg("K", "N"))
    s = t.step("fig.seg_sum", [L, M, N], "M is on LN: LN is LM and MN together")
    v = t.step("ax.subst", [v, s], "so AN is AK, KL, LM and MN together", out=seg("L", "N"))
    for x, e in zip(("KL", "LM", "MN"), parts):
        v = t.step("ax.subst", [v, e], f"{x} is one of the parts, equal to AK: put AK for {x}", out=seg(*x))
    t.step("g.state", [w, v], "AB is seven times AK and AN four times AK: AN is four sevenths of AB")
    return g, [("seven_equal_parts", t)]
