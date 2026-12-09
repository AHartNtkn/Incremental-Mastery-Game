# A lemma of the s6 solutions (tools/lemmas/): a straight line from the vertex of a triangle to the middle of
# its base bisects every straight line parallel to the base that meets the triangle's sides. Proved from Book I
# by I.38 and I.39: the triangles on the halves of the base give equal triangles OxY, OzY on the median, and
# equal triangles on the median, on one side of it, would put a part of the parallel parallel to the median.


def s6_median_bisects_parallel(t, O, X, Y, Z, x, y, z, eXY, p_low, p_OB, p_Ox, reason):
    """O the vertex, XZ the base with Y on it and XY equal to YZ (eXY); x on OX, z on OZ and y on OY on one
    straight line parallel to the base (p_low: that line parallel to the base line); p_OB a straight line through
    O parallel to the base line, p_Ox the same straight line parallel to the line xz. Returns the step
    concluding xy equal to yz."""
    n = {k: r.value["pt"] for k, r in dict(O=O, X=X, Y=Y, Z=Z, x=x, y=y, z=z).items()}
    nO, nX, nY, nZ, nx, ny, nz = (n[k] for k in ("O", "X", "Y", "Z", "x", "y", "z"))
    lO = next(L for L in p_OB.value[1:] if nO in L)          # the parallel through O
    lB = next(L for L in p_OB.value[1:] if nO not in L)      # the base line
    lx = next(L for L in p_Ox.value[1:] if nO not in L)      # the line xz
    with t.use("lem:median_bisects_parallel", reason):
        t.step("g.join", [x, Y], f"join {nx}{nY}")
        t.step("g.join", [z, Y], f"join {nz}{nY}")
        s1 = t.step("I.38", [eXY, p_low, X, Y, Y, Z, x, z],
                    f"{nX}{nY} equals {nY}{nZ}, in one straight line, and {nx}, {nz} are on {lx}, parallel to {lB}: "
                    f"the triangles {nx}{nX}{nY} and {nz}{nY}{nZ} are equal")
        s2 = t.step("I.38", [eXY, p_OB, X, Y, Y, Z, O, O],
                    f"and {nO} is on {lO}, parallel to {lB}: the triangles {nO}{nX}{nY} and {nO}{nY}{nZ} are equal")
        s3 = t.step("fig.area_split_tri", [Y, O, X, x], f"{nx} is on {nO}{nX}: the triangle {nO}{nX}{nY} is the triangles {nO}{nx}{nY} and {nx}{nX}{nY}")
        s4 = t.step("fig.area_split_tri", [Y, O, Z, z], f"{nz} is on {nO}{nZ}: the triangle {nO}{nY}{nZ} is the triangles {nO}{nz}{nY} and {nz}{nY}{nZ}")
        s5 = t.step("ax.subst", [s2, s3], f"put the triangles {nO}{nx}{nY}, {nx}{nX}{nY} for {nO}{nX}{nY}", out=tri(nO, nX, nY))
        s6 = t.step("ax.subst", [s5, s4], f"and {nO}{nz}{nY}, {nz}{nY}{nZ} for {nO}{nY}{nZ}", out=tri(nO, nY, nZ))
        s7 = t.step("ax.subtract", [s6, s1], f"take away the equal triangles {nx}{nX}{nY}, {nz}{nY}{nZ}: the triangles {nO}{nx}{nY}, {nO}{nz}{nY} on {nO}{nY} are equal",
                    result=eq([tri(nO, nx, nY)], [tri(nO, nz, nY)]))
        # equal triangles on OY on opposite sides: the parallel is bisected at y
        m = t.coords
        # the supposed figure (not drawn to scale): the points the argument and its carried parallels name, the
        # part supposed the greater drawn so
        figure = {k: pt(k, *m[k]) for k in {nO, nY, nx, ny, nz} | set(lO + lx + lB)}
        # its name: one the problem's own points do not have, so the argument names no point of the problem
        # but its own (the trace's other letters name points of earlier arguments, out of this figure)
        nw = next(c for c in "EFGHKLMNPQSTUVWXYZ" + "".join(trace.NAMES) if c != "R" and c not in figure and c not in t.givens)

        def supposed(longer):
            f = dict(figure)
            ax_ = P.add_at(m[ny], P.sub(m[longer], m[ny]), 1.4 * P.dist(m[longer], m[ny]))
            f[longer] = pt(longer, *ax_)
            return f

        def argue(sub, s_, args, big, small):
            e, pOx, plow = args
            R = {k: sub.g(k) for k in (nO, nY, ny, nx, nz)}
            W = sub.tool("c.I3.on", [R[big], R[ny], R[ny], R[small], s_], nw,
                         f"{ny}{big} is greater than {ny}{small}: from {ny}{big} cut off {ny}{nw} equal to {ny}{small}")
            sub.step("g.join", [R[nO], W], f"join {nO}{nw}")
            sub.step("g.join", [R[nY], W], f"join {nY}{nw}")
            ew = pick(W, eq([seg(ny, nw)], [seg(ny, small)]))
            a1 = sub.step("I.38", [ew, pOx, W, R[ny], R[ny], R[small], R[nO], R[nO]],
                          f"{nw}{ny} equals {ny}{small}, in one straight line, and {nO} is on {lO}, parallel to {lx}: the triangles {nO}{nw}{ny}, {nO}{ny}{small} are equal")
            a2 = sub.step("I.38", [ew, plow, W, R[ny], R[ny], R[small], R[nY], R[nY]],
                          f"and {nY} is on {lB}, parallel to {lx}: the triangles {nY}{nw}{ny}, {nY}{ny}{small} are equal")
            a3 = sub.step("ax.add", [a1, a2], "add the equal triangles",
                          result=eq([tri(nO, nw, ny), tri(nY, nw, ny)], [tri(nO, ny, small), tri(nY, ny, small)]))
            a4 = sub.step("fig.area_split_tri", [W, R[nO], R[nY], R[ny]], f"{ny} is on {nO}{nY}: the triangle {nO}{nw}{nY} is the triangles {nO}{nw}{ny}, {nY}{nw}{ny}")
            a5 = sub.step("fig.area_split_tri", [R[small], R[nO], R[nY], R[ny]], f"and the triangle {nO}{small}{nY} is the triangles {nO}{small}{ny}, {nY}{small}{ny}")
            a6 = sub.step("ax.subst", [a3, a4], f"the first two make up the triangle {nO}{nw}{nY}", out=tri(nO, nw, ny))
            a7 = sub.step("ax.subst", [a6, a5], f"and the other two the triangle {nO}{small}{nY}: these are equal", out=tri(nO, ny, small))
            a8 = sub.step("ax.trans", [a7, e], f"and {nO}{small}{nY} equals {nO}{big}{nY}: so {nO}{nw}{nY} equals {nO}{big}{nY}")
            # the apexes in the order the equality names the triangles
            apex = [R[big], W] if nw in P.letters(a8.value[2][0]) else [W, R[big]]
            a9 = sub.step("I.39", [a8, a8, R[nO], R[nY], R[nO], R[nY]] + apex,
                          f"the equal triangles {nO}{big}{nY}, {nO}{nw}{nY} are on the same base {nO}{nY} and on the same side of it: {big}{nw} is parallel to {nO}{nY}")
            R[nw] = W
            sub.step("def.I.23", [a9, R[ny]] + [R[c] for L in a9.value[1:] for c in L],
                     f"but {big}{nw} produced meets {nO}{nY} at {ny}, and parallels never meet: impossible")

        carried = [s7, p_Ox, p_low]
        n1 = t.suppose(gt([seg(nx, ny)], [seg(ny, nz)]), supposed(nx), carried, f"suppose {nx}{ny} were greater than {ny}{nz}",
                       lambda sub, s_, args: argue(sub, s_, args, nx, nz))
        n2 = t.suppose(gt([seg(ny, nz)], [seg(nx, ny)]), supposed(nz), carried, f"suppose {ny}{nz} were greater than {nx}{ny}",
                       lambda sub, s_, args: argue(sub, s_, args, nz, nx))
        return t.step("ax.trichotomy", [n1, n2], f"{nx}{ny} is neither greater nor less than {ny}{nz}: they are equal")
