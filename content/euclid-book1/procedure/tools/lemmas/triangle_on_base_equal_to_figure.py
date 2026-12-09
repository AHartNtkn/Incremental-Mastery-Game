"""Lemma (a construction from Book I, I.41-I.45): on a given straight line to describe a triangle equal to a given
rectilineal figure.

triangle_on_base_equal_to_figure(t, D, E, M, eDM, angle, fig, names, reason): DE is drawn and M bisects it (eDM: DM equals ME);
`angle` is three points U, V, W of a given angle and `fig` the corners of the given figure in order (four or more).
Applies to DM, in the angle UVW, the parallelogram DM X Y equal to the figure (I.45), and shows that the triangle
DEX equals the figure. `names` are the two letters for X and Y; X is kept for the solution. Returns (the ref of X, the ref of the
conclusion)."""


def triangle_on_base_equal_to_figure(t, D, E, M, eDM, angle, fig, names, reason):
    d, e, m = (x.value["pt"] for x in (D, E, M))
    x, y = names
    fn = "".join(p.value["pt"] for p in fig)
    with t.use("lem:triangle_on_base_equal_to_figure", reason, inputs=[D, E, M, eDM] + list(angle) + list(fig), keeps=[x]):
        u, v, w = (p.value["pt"] for p in angle)
        r = t.tool("c.I45", [D, M] + list(angle) + list(fig), names,
                   f"to the straight line {d}{m} apply, in the angle {u}{v}{w}, the parallelogram {d}{m}{x}{y} equal to the figure {fn}")
        X, Y = t.points[x], t.points[y]
        for a, b in ((M, X), (X, Y), (Y, D), (D, X), (E, X)):
            t.step("g.join", [a, b], f"join {a.value['pt']}{b.value['pt']}")
        pg = pick(r, ["pg", P.fig_name("pg", d + m + x + y)])
        p1 = t.step("def.parallelogram", [pg], f"the opposite sides {d}{m} and {x}{y} of the parallelogram {d}{m}{x}{y} are parallel",
                    result=P.par(d + m, x + y))
        d1 = t.step("I.41", [p1, pg, D, M, X, Y, X],
                    f"the parallelogram {d}{m}{x}{y} and the triangle {d}{m}{x} are on the same base {d}{m} and between the same parallels {d}{m} and {x}{y}: the parallelogram is double of the triangle")
        e1 = t.step("I.38", [eDM, p1, D, M, M, E, X, X],
                    f"the triangles {d}{m}{x} and {m}{e}{x} are on the equal bases {d}{m} and {m}{e} in one straight line and between the same parallels: they are equal")
        s = t.step("fig.area_split_tri", [X, D, E, M], f"{m} is on {d}{e}: the triangle {d}{e}{x} is made up of {d}{m}{x} and {m}{e}{x}")
        s = t.step("ax.subst", [s, e1], f"put {d}{m}{x} for its equal {m}{e}{x}: the triangle {d}{e}{x} is double of {d}{m}{x}", out=P.tri(m, e, x))
        s = t.step("ax.trans", [d1, s], f"both are double of the triangle {d}{m}{x}: the triangle {d}{e}{x} equals the parallelogram {d}{m}{x}{y}")
        s = t.step("ax.trans", [s, pick(r, eq([P.quad(d, m, x, y)], [P.quad(*fn)]))],
                   f"and the parallelogram equals the figure {fn}: so the triangle {d}{e}{x} equals the figure {fn}")
    # the vertex as it comes back to the figure that uses the lemma
    return t.points[x], s
