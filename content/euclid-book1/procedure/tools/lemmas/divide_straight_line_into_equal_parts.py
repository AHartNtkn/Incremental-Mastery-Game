"""Lemma: to divide a given finite straight line into a given number of equal parts (the problem Book VI.9 answers
with proportion), done and proved by Book I alone. Draw from one end A any straight line AC, cut off on it equal
parts AC, CC2, C2C3 and so on (each circle about the last point through the one before, Post. 3 and Def. 15), join
the last point to the other end B, and through the other points draw parallels to it (I.31) meeting AB. Each later
part of AB equals the first part (lem:parallels_through_equal_parts_cut_off_equal_parts), so AB is that many times
the first part."""


def divide_straight_line_into_equal_parts(t, A, B, n, pnames, c_at, reason=None):
    """Divide AB into n equal parts. c_at: the place of the point C taken anywhere off AB; pnames: the names of the
    n-1 points of division on AB, which are kept for the solution. Returns (the points of division as refs, the step
    concluding AB equals n times AP1, the steps concluding each later part equals AP1)."""
    An, Bn = A.value["pt"], B.value["pt"]
    with t.use("lem:divide_straight_line_into_equal_parts", reason or f"divide {An}{Bn} into {n} equal parts",
               inputs=[A, B], keeps=list(pnames)):
        m = t.coords
        cnames = fresh_names(t, n)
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
            f = free_point(t, "c.I31.line", [ck, Cn, B], fresh_names(t, 1)[0],
                           f"through {cnames[k]} draw a straight line parallel to {cnames[-1]}{Bn}",
                           avoid_lines=[(m[An], m[Bn])])
            Fs.append(f)
            Ps.append(line_meet(t, ck, f, A, B, pnames[k]))
        P_all = [A] + Ps + [B]
        L = [None] + [pick(Fs[k], P.facts_of(Fs[k].value)[0]) for k in range(n - 1)]   # L[k+1]: Ck+1 Pk+1 // Cn B
        # each part equals the first
        parts = [parallels_through_equal_parts_cut_off_equal_parts(t, A, C, P_all[1], P_all[k], P_all[k + 1], Cs[k - 1], Cs[k],
                                                                   L[1], L[k], L[k + 1] if k + 1 < n else None, unit[k - 1])
                 for k in range(1, n)]
        # AB is n times AP1
        w = t.step("fig.seg_sum", [A, P_all[1], B], f"{pnames[0]} is on {An}{Bn}: {An}{Bn} is {An}{pnames[0]} and {pnames[0]}{Bn} together")
        for k in range(1, n):
            Pk, Pk1 = P_all[k], P_all[k + 1]
            nPk, nPk1 = Pk.value["pt"], Pk1.value["pt"]
            if k + 1 < n:
                s = t.step("fig.seg_sum", [Pk, Pk1, B], f"{nPk1} is on {nPk}{Bn}: {nPk}{Bn} is {nPk}{nPk1} and {nPk1}{Bn} together")
                w = t.step("ax.subst", [w, s], f"so {An}{Bn} is " + ", ".join(f"{P_all[j].value['pt']}{P_all[j + 1].value['pt']}" for j in range(k + 1)) + f" and {nPk1}{Bn} together", out=seg(nPk, Bn))
            w = t.step("ax.subst", [w, parts[k - 1]], f"put {An}{pnames[0]} for its equal {nPk}{nPk1}", out=seg(nPk, nPk1))
    # the points as they come back to the figure that uses the lemma
    return [t.points[x] for x in pnames], w, parts
