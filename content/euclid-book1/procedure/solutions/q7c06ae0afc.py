KIND = "construction"

# Given: the straight line XY, the perimeter, and the acute angle HKL. Asked: a right-angled triangle with
# that perimeter and one of its acute angles equal to HKL. On XY stand a triangle ZXY whose angles at X and
# Y are half the given angle and half a right angle; the straight lines from Z making with ZX and ZY the
# angles ZXY and ZYX cut XY at B and C, and ZBC is the triangle.


def solve():
    X0, Y0 = (0.08, 0.2), (0.9, 0.2)
    K0, alpha = (0.1, 0.62), 52
    H0 = (K0[0] + 0.24 * math.cos(math.radians(8)), K0[1] + 0.24 * math.sin(math.radians(8)))
    L0 = (K0[0] + 0.2 * math.cos(math.radians(8 + alpha)), K0[1] + 0.2 * math.sin(math.radians(8 + alpha)))
    g = {k: pt(k, *v) for k, v in zip("XYHKL", (X0, Y0, H0, K0, L0))}
    g.update(segs("XY", "HK", "KL"))
    g.update(h1=gt(["R"], [ang("H", "K", "L")]),
             goal=[eq([ang("B", "C", "Z")], ["R"]), eq([ang("C", "B", "Z")], [ang("H", "K", "L")]),
                   eq([seg("Z", "B"), seg("B", "C"), seg("C", "Z")], [seg("X", "Y")])])
    t, (X, Y, H, K, L) = setup(g, *"XYHKL")
    m = t.coords
    # where the triangle's vertex will be: the arms from X and Y at half the given angle and half a right angle
    a1, a2 = math.radians(alpha / 2), math.radians(45)
    d = math.dist(X0, Y0)
    zx = d * math.tan(a2) / (math.tan(a1) + math.tan(a2))
    Z0 = (X0[0] + zx, X0[1] + zx * math.tan(a1))
    N = free_point(t, "c.I9", [H, K, L], "N", "bisect the given angle HKL by the straight line KN")
    Q = free_point(t, "c.I23", [X, Y, L, K, N], "Q", "on XY at X construct the angle QXY equal to the angle LKN, half the given angle",
                   past=[Z0])
    S = free_point(t, "c.I11", [Y, X, Y], "S", "at Y draw YS at right angles to XY")
    T = free_point(t, "c.I9", [X, Y, S], "T", "bisect the right angle XYS by the straight line YT", past=[Z0])
    t.step("g.join", [X, Q], "draw XQ")
    t.step("g.join", [Y, T], "draw YT")
    Z = line_meet(t, X, Q, Y, T, "Z")
    # on ZX at Z the angle XZF equal to ZXY, and on ZY at Z the angle YZG equal to ZYX: their arms cut XY at B and C
    F = free_point(t, "c.I23", [Z, X, Z, X, Y], "F", "on ZX at Z construct the angle FZX equal to the angle ZXY, towards Y")
    B = line_meet(t, Z, F, X, Y, "B")
    G = free_point(t, "c.I23", [Z, Y, Z, Y, X], "G", "on ZY at Z construct the angle GZY equal to the angle ZYX, towards X")
    C = line_meet(t, Z, G, X, Y, "C")
    # ZB equals BX and ZC equals CY
    s1 = t.step("fig.same_angle", [F, Z, X, B], "B is on ZF, so the angle BZX is the angle FZX")
    s2 = t.step("fig.same_angle", [Y, X, Z, B], "B is on XY, so the angle BXZ is the angle YXZ")
    s3 = t.step("ax.trans", [s1, pick(F, F.value["facts"][0])], "so the angle BZX equals the angle YXZ")
    s4 = t.step("ax.trans", [s3, s2], "and so equals the angle BXZ")
    s5 = t.step("I.6", [s4], "the angles BZX and BXZ are equal, so BZ equals BX")
    s6 = t.step("fig.same_angle", [G, Z, Y, C], "C is on ZG, so the angle CZY is the angle GZY")
    s7 = t.step("fig.same_angle", [X, Y, Z, C], "C is on YX, so the angle CYZ is the angle XYZ")
    s8 = t.step("ax.trans", [s6, pick(G, G.value["facts"][0])], "so the angle CZY equals the angle XYZ")
    s9 = t.step("ax.trans", [s8, s7], "and so equals the angle CYZ")
    s10 = t.step("I.6", [s9], "the angles CZY and CYZ are equal, so CZ equals CY")
    # the angle at B is the given angle
    s11 = t.step("I.32.ext", [Z, X, B, C], "XB of the triangle ZXB is produced to C: the exterior angle ZBC equals the angles XZB, ZXB together")
    s12 = t.step("ax.subst", [s11, s4], "the angle XZB equals the angle ZXB: the angle ZBC is twice the angle ZXB", out=ang("B", "Z", "X"))
    s13 = s2
    s14 = t.step("fig.same_angle", [Q, X, Y, Z], "Z is on XQ, so the angle ZXY is the angle QXY")
    s15 = t.step("ax.trans", [s13, s14], "so the angle ZXB is the angle QXY")
    s16 = t.step("ax.trans", [s15, pick(Q, eq([ang("Q", "X", "Y")], [ang("L", "K", "N")]))], "which equals the angle LKN")
    s16 = t.step("ax.doubles", [s16], "so twice the angle ZXB is twice the angle LKN")
    s17 = t.step("ax.subst", [s12, s16], "so the angle ZBC is twice the angle LKN", out=ang("B", "X", "Z"))
    s18 = t.step("fig.ang_sum", [H, K, L, N], "KN lies inside the angle HKL, so that angle is made up of HKN and NKL")
    s19 = t.step("ax.subst", [s18, pick(N, eq([ang("H", "K", "N")], [ang("N", "K", "L")]))],
                 "the angles HKN and NKL are equal: the angle HKL is twice the angle LKN", out=ang("H", "K", "N"))
    s20 = t.step("ax.trans", [s17, s19], "so the angle ZBC equals the given angle HKL")
    # the angle at C is a right angle
    s21 = t.step("I.32.ext", [Z, Y, C, B], "YC of the triangle ZYC is produced to B: the exterior angle ZCB equals the angles YZC, ZYC together")
    s22 = t.step("ax.subst", [s21, s9], "the angle YZC equals the angle ZYC: the angle ZCB is twice the angle ZYC", out=ang("C", "Z", "Y"))
    s23 = t.step("fig.same_angle", [T, Y, X, Z], "Z is on YT, so the angle ZYX is the angle TYX")
    s24 = t.step("ax.trans", [s7, s23], "so the angle ZYC is the angle TYX")
    s24 = t.step("ax.doubles", [s24], "so twice the angle ZYC is twice the angle TYX")
    s25 = t.step("ax.subst", [s22, s24], "so the angle ZCB is twice the angle XYT", out=ang("C", "Y", "Z"))
    s26 = t.step("fig.ang_sum", [X, Y, S, T], "YT lies inside the angle XYS, so that angle is made up of XYT and TYS")
    s27 = t.step("ax.subst", [s26, pick(T, eq([ang("X", "Y", "T")], [ang("T", "Y", "S")]))],
                 "the angles XYT and TYS are equal: the angle XYS is twice the angle XYT", out=ang("S", "Y", "T"))
    s28 = t.step("ax.trans", [s25, s27], "so the angle ZCB equals the angle XYS")
    s29 = t.step("ax.trans", [s28, pick(S, eq([ang("X", "Y", "S")], ["R"]))], "which is a right angle: the angle ZCB is a right angle")
    # the perimeter is XY
    s30 = t.step("fig.seg_sum", [X, B, Y], "B is on XY: XY is XB and BY together")
    s31 = t.step("fig.seg_sum", [B, C, Y], "C is on BY: BY is BC and CY together")
    s32 = t.step("ax.subst", [s30, s31], "so XY is XB, BC and CY together", out=seg("B", "Y"))
    s33 = t.step("ax.subst", [s32, s5], "XB equals ZB", out=seg("B", "X"))
    t.step("ax.subst", [s33, s10], "and CY equals CZ: so ZB, BC and CZ together, the sides of the triangle ZBC, equal XY", out=seg("C", "Y"))
    return g, [("half_angles_on_the_perimeter", t)]
