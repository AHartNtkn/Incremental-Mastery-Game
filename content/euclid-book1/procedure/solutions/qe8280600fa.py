KIND = "construction"


def _cl(c, r, p, q, far=True):
    """Where the circle (c, r) meets the straight line pq: the meeting farther along from p to q, or the nearer."""
    u = (q[0] - p[0], q[1] - p[1])
    n = math.hypot(*u)
    u = (u[0] / n, u[1] / n)
    w = (p[0] - c[0], p[1] - c[1])
    b = w[0] * u[0] + w[1] * u[1]
    k = -b + (1 if far else -1) * math.sqrt(b * b - (w[0] ** 2 + w[1] ** 2 - r * r))
    return (p[0] + k * u[0], p[1] + k * u[1])


def solve():
    # the base BC, the given angle XYZ, the given straight line UV
    a = math.radians(52)
    g = {"B": pt("B", 0.28, 0.3), "C": pt("C", 0.74, 0.27), "Y": pt("Y", 0.08, 0.7), "Z": pt("Z", 0.33, 0.72),
         "X": pt("X", 0.08 + 0.22 * math.cos(a + 0.08), 0.7 + 0.22 * math.sin(a + 0.08)),
         "U": pt("U", 0.18, 0.58), "V": pt("V", 0.88, 0.66)}
    g.update(segs("BC", "XY", "YZ", "UV"))
    goal = eq([ang("B", "A", "C")], [ang("X", "Y", "Z")])
    t, (B, C, X, Y, Z, U, V) = setup(g, *"BCXYZUV")
    m = t.coords
    # at B the angle CBD equal to the given angle, on the side of BC away from the line UV
    order = next(o for o in ((X, Y, Z), (Z, Y, X))
                 if not P.same_side(P.WANT["c.I23"]([B.value, C.value] + [v.value for v in o], "D")[0], m["U"], m["B"], m["C"]))
    D = free_point(t, "c.I23", [B, C] + list(order), "D", "at the point B on BC construct the angle DBC equal to the angle XYZ, on the side of BC away from UV")
    t.step("g.join", [B, D], "join BD")
    # where the centre lies: on the perpendicular to BD at B, and on the perpendicular bisecting BC
    Mid = t.tool("c.I10", [B, C], "M", "bisect BC at M")
    # the centre's place, for naming the points on the perpendiculars beyond it
    mb = (m["B"][0] + m["C"][0]) / 2, (m["B"][1] + m["C"][1]) / 2
    d_bc = P.sub(m["C"], m["B"])
    nrm = (-d_bc[1], d_bc[0]) if P.same_side((mb[0] - d_bc[1], mb[1] + d_bc[0]), m["U"], m["B"], m["C"]) else (d_bc[1], -d_bc[0])
    half = P.dist(m["B"], m["C"]) / 2
    ang_d = P.PRODUCTIONS  # noqa
    gv = math.atan2(abs(P.cross(P.sub(m["X"], m["Y"]), P.sub(m["Z"], m["Y"]))), P.dot(P.sub(m["X"], m["Y"]), P.sub(m["Z"], m["Y"])))
    hgt = half / math.tan(gv)
    nl = math.hypot(*nrm)
    o_at = (mb[0] + nrm[0] / nl * hgt, mb[1] + nrm[1] / nl * hgt)
    perp_b = next(o for o in ((B, B, D), (B, D, B))
                  if P.same_side(P.WANT["c.I11"]([v.value for v in o], "E")[0], m["U"], m["B"], m["C"]))
    E = free_point(t, "c.I11", list(perp_b), "E", "at the point B draw BE at right angles to BD, on the side of BC towards UV",
                   avoid=[o_at], past=[o_at])
    perp_m = next(o for o in ((Mid, B, C), (Mid, C, B))
                  if P.same_side(P.WANT["c.I11"]([v.value for v in o], "F")[0], m["U"], m["B"], m["C"]))
    F = free_point(t, "c.I11", list(perp_m), "F", "at the point M draw MF at right angles to BC, on the side towards UV",
                   avoid=[o_at], past=[o_at])
    O = line_meet(t, B, E, Mid, F, "O")
    k = t.step("g.circle", [O, B], "with centre O and distance OB describe a circle")
    A = t.step("g.mark", [k, t.segs["UV"], O, B, U, V], "mark A, where the circle cuts the given straight line UV",
               result=pt("A", *_cl(m["O"], P.dist(m["O"], m["B"]), m["U"], m["V"], far=True)),
               free="either meeting of the circle with UV: the same argument")
    for x, y in ((A, B), (A, C)):
        t.step("g.join", [x, y], f"join {x.value['pt']}{y.value['pt']}")
    # OC equals OB: the triangles OMB and OMC
    s1 = t.step("fig.same_angle", [F, Mid, B, O], "O is on MF, so the angle BMO is the angle BMF, a right angle")
    bmo = t.step("ax.trans", [s1, pick(F, P.facts_of(F.value)[0])], "so the angle BMO is a right angle")
    s2 = t.step("I.13", [O, Mid, B, C], "OM stands on the straight line BC: the angles OMB, OMC together are two right angles")
    cmo = t.step("ax.subtract", [s2, bmo], "take away the right angle OMB: the angle OMC is a right angle", result=eq([ang("O", "M", "C")], ["R"]))
    s3 = t.step("ax.trans", [bmo, cmo], "so the angles OMB, OMC are equal")
    s4 = t.step("ax.common", [O, Mid], "OM is common to the triangles OMB and OMC")
    t1 = t.step("I.4", [pick(Mid, P.facts_of(Mid.value)[0]), s4, s3],
                "BM, MO equal CM, MO and contain equal angles: the triangles OMB and OMC are equal in every respect")
    ob_oc = pick(t1, eq([seg("O", "B")], [seg("O", "C")]))
    oa = t.step("def.circle", [k, O, B, A], "A is on the circle with centre O through B, so OA equals OB")
    # the angle BOC is double the angle CBD
    s5 = t.step("fig.same_angle", [E, B, D, O], "O is on BE, so the angle DBO is the angle DBE, a right angle")
    dbo = t.step("ax.trans", [s5, pick(E, P.facts_of(E.value)[0])], "so the angle DBO is a right angle")
    boc = s8_chord_perpendicular_half_centre_angle(t, O, B, C, D, ob_oc, dbo,
                                                   "BD is at right angles to the radius OB, and OC equals OB: the angle BOC is double the angle CBD")
    # the angle BAC is half the angle BOC
    c_on = t.step("def.circle", [k, O, B, C, ob_oc], "OC equals OB, the radius: C is on the circle with centre O through B")
    w = s0_angle_at_centre_double(t, k, O, B, A, B, C, ons={"C": c_on},
                                  reason="A and C are on the circle with centre O through B: the angle BOC at the centre is double the angle BAC at the circumference")
    w = t.step("ax.trans", [w, boc], "the angle BOC is double the angle CBD: so twice the angle BAC is twice the angle CBD")
    w = t.step("ax.halves", [w], "halves of equals: the angle BAC equals the angle CBD")
    t.step("ax.trans", [w, pick(D, P.facts_of(D.value)[0])], "the angle CBD was made equal to the angle XYZ: so the triangle ABC on the base BC has its vertical angle BAC equal to the given angle, and its vertex A on the given straight line")
    g["goal"] = goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g, [("angle_in_segment", t)]
