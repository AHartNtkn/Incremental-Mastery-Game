"""Lemma: to divide a given finite straight line into a given number of equal parts (the
problem Book VI.9 answers with proportion), done and proved by Book I alone. Draw from one
end A any straight line AC, cut off on it equal parts AC, CC2, C2C3 and so on (each circle
about the last point through the one before, Post. 3 and Def. 15), join the last point to the
other end B, and through the other points draw parallels to it (I.31) meeting AB. Each later
part of AB equals the first part (lem:parallels_through_equal_parts_cut_off_equal_parts: a
parallelogram (I.30, I.34) and two triangles with two angles and a side equal (I.29, I.26)),
so AB is that many times the first part."""


def s0_divide_into_equal_parts(t, A, B, n, cnames, pnames, fnames, gnames, knames, c_at, reason=None):
    """Divide AB into n equal parts. c_at: the place of the point C taken anywhere off AB. cnames: the n
    names of the points cut off on AC (the first is C); pnames: the n-1 points of division on AB; fnames,
    gnames: the points naming the parallels through the points of AC, and through the points of AB;
    knames: the points where these meet the next parallel. Returns (the points of division as refs, the
    step concluding AB equals n times AP1, the steps concluding each later part equals AP1)."""
    An, Bn = A.value["pt"], B.value["pt"]
    m = t.coords
    with t.use("lem:divide_straight_line_into_equal_parts",
               reason or f"divide {An}{Bn} into {n} equal parts"):
        C = t.step("g.point", [], f"take any point {cnames[0]} not on the straight line {An}{Bn}", result=pt(cnames[0], *c_at),
                   free="any point off AB: the same construction")
        ray = t.produce(A, C, f"produce {An}{cnames[0]} beyond {cnames[0]}")
        Cs, unit = [C], []
        # the equal parts on AC: each circle about the last point through the one before
        u = P.sub(t.coords[cnames[0]], t.coords[An])
        prev = A
        for k in range(1, n):
            cur = Cs[-1]
            kc = t.step("g.circle", [cur, prev], f"with centre {cur.value['pt']} and distance {cur.value['pt']}{prev.value['pt']} describe a circle")
            at = (t.coords[An][0] + (k + 1) * u[0], t.coords[An][1] + (k + 1) * u[1])
            nxt = t.step("g.mark", [kc, ray, cur, prev, A, C], f"mark {cnames[k]} where it cuts {An}{cnames[0]} produced",
                         result=pt(cnames[k], *at))
            e = t.step("def.circle", [kc, cur, prev, nxt],
                       f"{cnames[k]} is on the circle about {cur.value['pt']} through {prev.value['pt']}: {cur.value['pt']}{cnames[k]} equals {cur.value['pt']}{prev.value['pt']}")
            if unit:
                e = t.step("ax.trans", [e, unit[-1]], f"and that equals {An}{cnames[0]}: so {cur.value['pt']}{cnames[k]} equals {An}{cnames[0]}")
            unit.append(e)
            Cs.append(nxt)
            prev = cur
        Cn = Cs[-1]
        t.step("g.join", [Cn, B], f"join {cnames[-1]}{Bn}")
        # the parallels through the other points of AC, meeting AB
        Fs, Ps = [], []
        for k in range(n - 1):
            ck = Cs[k]
            f = free_point(t, "c.I31.line", [ck, Cn, B], fnames[k],
                           f"through {cnames[k]} draw a straight line parallel to {cnames[-1]}{Bn}",
                           avoid_lines=[(m[An], m[Bn])])
            Fs.append(f)
            p = line_meet(t, ck, f, A, B, pnames[k])
            Ps.append(p)
        P_all = [A] + Ps + [B]
        L = [None] + [pick(Fs[k], P.facts_of(Fs[k].value)[0]) for k in range(n - 1)]   # L[k+1]: Ck+1 Pk+1 // Cn B
        # each part equals the first
        parts = []
        for k in range(1, n):
            Pk, Pk1, Ck, Ck1 = P_all[k], P_all[k + 1], Cs[k - 1], Cs[k]
            nPk, nPk1, nCk, nCk1 = (x.value["pt"] for x in (Pk, Pk1, Ck, Ck1))
            with t.use("lem:parallels_through_equal_parts_cut_off_equal_parts",
                       f"{nCk}{nCk1} equals {An}{cnames[0]}, and the parallels through their ends cut AB: {nPk}{nPk1} equals {An}{pnames[0]}"):
                g = free_point(t, "c.I31.line", [Pk, A, C], gnames[k - 1],
                               f"through {nPk} draw a straight line parallel to {An}{cnames[0]}",
                               avoid_lines=[(m[An], m[Bn])])
                K = line_meet(t, Pk, g, Ck1, Pk1, knames[k - 1])
                nK = knames[k - 1]
                # CkPk and Ck1K are parallel
                if k + 1 < n:
                    p2 = t.step("I.30", i30(t, L[k], L[k + 1]),
                                f"{nCk}{nPk} and {nCk1}{nPk1} are both parallel to {cnames[-1]}{Bn}: they are parallel to one another")
                else:
                    p2 = L[k]
                p1 = pick(g, P.facts_of(g.value)[0])
                pg = t.step("def.parallelogram_from", [Ck, Ck1, K, Pk, p1, p2],
                            f"{nCk}{nCk1}{nK}{nPk} has its opposite sides parallel: it is a parallelogram")
                s34 = t.step("I.34", [pg], f"the opposite sides {nPk}{nK} and {nCk}{nCk1} of the parallelogram are equal")
                eK = pick(s34, P.facts_of(s34.value)[0])
                eK = t.step("ax.trans", [eK, unit[k - 1]], f"and {nCk}{nCk1} equals {An}{cnames[0]}: so {nPk}{nK} equals {An}{cnames[0]}")
                # the angles at Pk and at A
                a1 = t.step("I.29.ext", [p1, Pk, K, A, C, Pk, A, Pk1],
                            f"AB falls on the parallels {nPk}{nK} and {An}{cnames[0]}: the exterior angle {nPk1}{nPk}{nK} equals the interior and opposite angle {nPk}{An}{cnames[0]}")
                if k > 1:
                    s = t.step("fig.same_angle", [Pk, A, C, P_all[1]],
                               f"{pnames[0]} is on {An}{nPk}, so the angle {nPk}{An}{cnames[0]} is the angle {pnames[0]}{An}{cnames[0]}")
                    a1 = t.step("ax.trans", [a1, s], f"so the angle {nPk1}{nPk}{nK} equals the angle {pnames[0]}{An}{cnames[0]}")
                # the angles at Pk1 and at P1
                if k == 1:
                    par1 = p2
                elif k + 1 < n:
                    par1 = t.step("I.30", i30(t, L[1], L[k + 1]),
                                  f"{cnames[0]}{pnames[0]} and {nCk1}{nPk1} are both parallel to {cnames[-1]}{Bn}: they are parallel to one another")
                else:
                    par1 = L[1]
                a2 = t.step("I.29.ext", [par1, P_all[1], C, Pk1, K, P_all[1], Pk1, A],
                            f"AB falls on the parallels {pnames[0]}{cnames[0]} and {nPk1}{nK}: the exterior angle {An}{pnames[0]}{cnames[0]} equals the interior and opposite angle {pnames[0]}{nPk1}{nK}")
                if k > 1:
                    s = t.step("fig.same_angle", [P_all[1], Pk1, K, Pk],
                               f"{nPk} is on {nPk1}{pnames[0]}, so the angle {pnames[0]}{nPk1}{nK} is the angle {nPk}{nPk1}{nK}")
                    a2 = t.step("ax.trans", [a2, s], f"so the angle {An}{pnames[0]}{cnames[0]} equals the angle {nPk}{nPk1}{nK}")
                k26 = t.step("I.26", [a1, a2, eK, A, C, P_all[1], Pk, K, Pk1],
                             f"two angles of the triangle {An}{cnames[0]}{pnames[0]} equal two angles of {nPk}{nK}{nPk1} each to each, and the sides {An}{cnames[0]}, {nPk}{nK} opposite the equal angles at {pnames[0]} and {nPk1} are equal: {nPk}{nPk1} equals {An}{pnames[0]}")
                parts.append(pick(k26, eq([seg(An, pnames[0])], [seg(nPk, nPk1)])))
        # AB is n times AP1
        w = t.step("fig.seg_sum", [A, P_all[1], B], f"{pnames[0]} is on {An}{Bn}: {An}{Bn} is {An}{pnames[0]} and {pnames[0]}{Bn} together")
        for k in range(1, n):
            Pk, Pk1 = P_all[k], P_all[k + 1]
            nPk, nPk1 = Pk.value["pt"], Pk1.value["pt"]
            if k + 1 < n:
                s = t.step("fig.seg_sum", [Pk, Pk1, B], f"{nPk1} is on {nPk}{Bn}: {nPk}{Bn} is {nPk}{nPk1} and {nPk1}{Bn} together")
                w = t.step("ax.subst", [w, s], f"so {An}{Bn} is " + ", ".join(f"{P_all[j].value['pt']}{P_all[j + 1].value['pt']}" for j in range(k + 1)) + f" and {nPk1}{Bn} together", out=seg(nPk, Bn))
            w = t.step("ax.subst", [w, parts[k - 1]], f"put {An}{pnames[0]} for its equal {nPk}{nPk1}", out=seg(nPk, nPk1))
        return Ps, w, parts
