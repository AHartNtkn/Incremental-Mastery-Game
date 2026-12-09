"""Lemma: a triangle is half the rectangle contained by its base and its height. The triangle XYZ, with F the foot
of the perpendicular from Z on the straight line XY: twice the triangle XYZ equals the rectangle contained by XY and
FZ. Proved from Book I: through Z the parallel to XY, through X and Y the parallels to FZ, make the parallelogram
XYY'X' on XY in the same parallels as the triangle, so double of it (I.41); its angle at X is right (I.29, I.13), so
it is the rectangle contained by XY and XX' (Book II Def. 1), and XX' equals FZ, the opposite side of the
parallelogram FXX'Z (I.34). Where the perpendicular falls at X (the angle at X right), X' is Z itself."""


def triangle_half_rectangle_of_base_and_height(t, X, Y, Z, F, rF, reason, sides=()):
    """X, Y the ends of the base, Z the vertex; F on the straight line XY (drawn as far as F) with a right angle at F
    between FZ and the straight line XY (rF: the angle ZFX or ZFY, or any angle ZFW with W on XY), or F is X with the
    angle ZXY right (rF). `sides`: facts XY equal to a straight line U, or FZ (XZ) equal to a straight line V; the
    rectangle is then read as contained by U or V (Book II Def. 1 reads a rectangle by straight lines equal to its
    sides). Returns the ref of: the rectangle XY, FZ (or U, V) equals the triangle XYZ twice."""
    x, y, z, f = (r.value["pt"] for r in (X, Y, Z, F))
    with t.use("lem:triangle_half_rectangle_of_base_and_height", reason, inputs=[X, Y, Z, F, rF] + list(sides)):
        R = dict(t.points)
        # each name is taken when its point is made: a helper that draws a line names its own points meanwhile
        k_, xp = fresh_names(t, 2, avoid=x + y + z + f)
        # through Z the parallel to XY
        m = t.coords
        # the corners the parallels through X and Y will meet it at, which its naming point keeps away from
        corners = [(m[w][0] + m[z][0] - m[f][0], m[w][1] + m[z][1] - m[f][1])
                   for w in (x, y)]
        K = free_point(t, "c.I31.line", [Z, X, Y], k_, f"through {z} draw a straight line parallel to {x}{y}", avoid=corners)
        lz = {"K": K, "aux": k_, "fact": pick(K, P.par(z + k_, x + y)), "rays": {}}
        R[k_] = lz["K"]
        foot_at_x = f == x
        if foot_at_x:
            xp, XP = z, Z
        else:
            XP, pXX, _ = parallel_meet(t, X, F, Z, Z, lz["K"], xp, None,
                                       line_reason=f"through {x} draw a straight line parallel to {f}{z}")
        R[xp] = XP
        yp = fresh_names(t, 1, avoid=x + y + z + f + xp)[0]
        YP, pYY, _ = parallel_meet(t, Y, X if foot_at_x else F, Z, Z, lz["K"], yp, None,
                                   line_reason=f"through {y} draw a straight line parallel to {x if foot_at_x else f}{z}")
        R[yp] = YP
        if foot_at_x:
            pXY = pYY
        else:
            pXY = t.step("I.30", i30(t, pXX, pYY), f"{x}{xp} and {y}{yp} are both parallel to {f}{z}, so to one another")
        q = t.step("fig.par_on_line", [lz["fact"], Z, R[k_], YP], f"{yp} is on the parallel through {z}: {z}{yp} is parallel to {x}{y}")
        top = q
        if not foot_at_x:
            top = t.step("fig.par_on_line", [q, Z, YP, XP], f"{xp} is on it too: {xp}{yp} is parallel to {x}{y}")
        pg = t.step("def.parallelogram_from", [X, Y, YP, XP, top, pXY],
                    f"{x}{y} is parallel to {xp}{yp} and {x}{xp} to {y}{yp}: {x}{y}{yp}{xp} is a parallelogram")
        eqs = list(sides)
        if foot_at_x:
            right = rF
        else:
            # the right angle at F carried to the angle Z F X
            fr = P.one_fact(rF.value)
            a_ = next(s for s in (fr[1] + fr[2]) if s.startswith("a:"))
            u_, v_, w_ = P.letters(a_)
            w0 = u_ if w_ == z else w_
            rZFX = _right_transfer(t, R, f, w0, z, x, z, rF)
            # X X' and F Z are parallel, and F X falls on them
            e1 = t.step("I.29.int", [pXX, F, Z, X, XP, F, X],
                        f"{f}{x} falls on the parallels {f}{z}, {x}{xp}: the interior angles {z}{f}{x}, {f}{x}{xp} together equal two right angles")
            e1 = t.step("ax.subst", [e1, rZFX], f"the angle {z}{f}{x} is a right angle", out=ang(z, f, x))
            rFXX = t.step("ax.cancel", [e1], f"take one right angle from both: the angle {f}{x}{xp} is a right angle")
            right = _right_transfer(t, R, x, f, xp, y, xp, rFXX)
            # X X' equals F Z: F X X' Z is a parallelogram
            q2 = t.step("fig.par_on_line", [lz["fact"], Z, R[k_], XP], f"{xp} is on the parallel through {z}: {z}{xp} is parallel to {x}{y}")
            q3 = t.step("fig.par_on_line", [q2, X, Y, F], f"{f} is on {x}{y}: {x}{f} is parallel to {z}{xp}")
            pg2 = t.step("def.parallelogram_from", [F, X, XP, Z, q3, pXX],
                         f"{f}{x} is parallel to {z}{xp} and {f}{z} to {x}{xp}: {f}{x}{xp}{z} is a parallelogram")
            s34 = t.step("I.34", [pg2], f"the opposite sides of the parallelogram {f}{x}{xp}{z} are equal")
            eqs = [pick(s34, eq([seg(x, xp)], [seg(f, z)]))] + eqs
        rq = t.step("def.II.1", [pg, right] + eqs,
                    f"{x}{y}{yp}{xp} is right-angled at {x}: it is the rectangle contained by its sides at {x}, or the straight lines equal to them")
        tw = t.step("I.41", [top, pg, X, Y, YP, XP, Z],
                    f"the parallelogram {x}{y}{yp}{xp} and the triangle {x}{y}{z} are on the same base {x}{y} and in the same parallels: the parallelogram is double of the triangle")
        return t.step("ax.subst", [tw, rq], f"so the rectangle equals the triangle {x}{y}{z} twice", out=P.quad(x, y, yp, xp))
