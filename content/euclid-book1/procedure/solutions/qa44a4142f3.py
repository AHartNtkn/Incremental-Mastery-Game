KIND = "construction"


def solve():
    # given: the diagonal AC, the other diagonal's length XY, and the angle LMN at which they are to cut
    g = {"A": pt("A", 0.12, 0.38), "C": pt("C", 0.7, 0.47),
         "X": pt("X", 0.18, 0.86), "Y": pt("Y", 0.6, 0.93),
         "M": pt("M", 0.78, 0.78), "N": pt("N", 0.95, 0.78),
         "L": pt("L", 0.78 + 0.13 * math.cos(math.radians(64)), 0.78 + 0.13 * math.sin(math.radians(64)))}
    g.update(segs("AC", "XY", "ML", "MN"))
    g.update(goal=[["pg", P.fig_name("pg", "ABCD")], eq([seg("B", "D")], [seg("X", "Y")]),
                   eq([ang("A", "O", "B")], [ang("L", "M", "N")])])
    t, (A, C, X, Y, M, N, L) = setup(g, *"ACXYMNL")
    O = t.tool("c.I10", [A, C], "O", "bisect the given diagonal AC at O: the diagonals of a parallelogram bisect one another")
    Z = t.tool("c.I10", [X, Y], "Z", "bisect the other given diagonal XY at Z")
    W = t.tool("c.I2", [O, X, Z], "W", "at the point O place the straight line OW equal to XZ, half the other diagonal",
               free="the end of XZ the point O is joined to, and the side of the equilateral triangle: the same argument")
    cO = t.step("g.circle", [O, W], "with centre O and distance OW describe a circle")
    # the arm of the angle is drawn far enough to cut the circle
    O_, W_ = t.coords["O"], t.coords["W"]
    at0 = P.WANT["c.I23"]([O.value, A.value, L.value, M.value, N.value], "K")[0]
    k = 1.5 * math.dist(O_, W_) / math.dist(O_, at0)
    K = t.tool("c.I23", [O, A, L, M, N], "K", "at the point O on OA make the angle KOA equal to the given angle LMN, its arm OK long enough to cut the circle",
               at=(O_[0] + k * (at0[0] - O_[0]), O_[1] + k * (at0[1] - O_[1])))
    ok = t.step("g.join", [O, K], "draw OK")
    B = t.step("g.mark", [ok, cO, O, K, W], "mark B, where the circle cuts OK", result=pt("B", *_meet_circle(t, "O", "K", "W")))
    e1 = t.step("def.circle", [cO, O, W, B], "O is the centre of the circle through W and B: OB equals OW")
    e2 = t.step("ax.trans", [e1, pick(W, eq([seg("O", "W")], [seg("X", "Z")]))], "OW equals XZ, so OB equals XZ")
    ray = t.produce(K, O, "produce KO beyond O")
    D = t.tool("c.I3", [ray, K, O, O, B], "D", "from KO produced beyond O cut off OD equal to OB")
    for p, q in ("AB", "BC", "CD", "DA"):
        t.step("g.join", [t.points[p], t.points[q]], f"join {p}{q}")
    pg = quadrilateral_with_bisecting_diagonals_is_parallelogram(t, A, B, C, D, O, pick(O, eq([seg("A", "O")], [seg("C", "O")])),
                                          pick(D, eq([seg("D", "O")], [seg("B", "O")])),
                                          "the diagonals AC, BD bisect one another at O")
    # BD equals XY
    b1 = t.step("fig.seg_sum", [B, O, D], "O is on BD: BD is BO, OD together")
    b2 = t.step("fig.seg_sum", [X, Z, Y], "Z is on XY: XY is XZ, ZY together")
    b3 = t.step("ax.trans", [pick(D, eq([seg("D", "O")], [seg("B", "O")])), e2], "OD equals OB, which equals XZ: OD equals XZ")
    b4 = t.step("ax.trans", [b3, pick(Z, eq([seg("X", "Z")], [seg("Y", "Z")]))], "XZ equals ZY: OD equals ZY")
    b5 = t.step("ax.add", [e2, b4], "add: BO, OD together equal XZ, ZY together",
                result=eq([seg("B", "O"), seg("D", "O")], [seg("X", "Z"), seg("Y", "Z")]))
    b6 = t.step("ax.trans", [b1, b5], "so BD equals XZ, ZY together")
    b7 = t.step("ax.trans", [b6, b2], "and so BD equals XY")
    # the diagonals cut at the given angle
    a1 = t.step("fig.same_angle", [K, O, A, B], "B is on OK, so the angle KOA is the angle BOA")
    a2 = t.step("ax.trans", [a1, pick(K, eq([ang("K", "O", "A")], [ang("L", "M", "N")]))],
                "the angle KOA equals the given angle LMN: so the diagonals cut at the angle AOB equal to LMN")
    t.step("g.state", [pg, b7, a2], "ABCD is a parallelogram whose diagonals AC, BD equal the given diagonals and cut at the given angle")
    return g, [("half_diagonals", t)]


def _meet_circle(t, o, k, w):
    O_, K_, W_ = (t.coords[n] for n in (o, k, w))
    r = math.dist(O_, W_)
    d = math.dist(O_, K_)
    return O_[0] + r * (K_[0] - O_[0]) / d, O_[1] + r * (K_[1] - O_[1]) / d

