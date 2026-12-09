KIND = "relation"

# Given: the circle APB (centre C, drawn through A) is inverted with respect to the external point O, the square
# of the inversion being the square on OK, into the circle A'P'B' (centre D, drawn through B, the inverse of A);
# OQ touches the circle APB at Q; U is the inverse of Q (the statement's Q'). Asked: OU touches the circle
# A'P'B'. Inverse points and the inverse figure enter by their definitions (productions_t10.py).
#
# The proof without limits, by Book I: U is on the inverse circle (the inverse of a point of APB). Were the
# angle DUO not a right angle, the straight line OU would meet the inverse circle again at a point V
# (line_making_acute_angle_with_radius_meets_circle_again, on the side of the acute angle the radius DU makes
# with it); V, a point of the inverse circle, is the inverse of a point X of APB, which lies on OV, that is on
# the touching line OQ; but the touching line meets APB at Q only (touching_line_meets_circle_only_at_contact).
# So the angle DUO is right, and OU, at right angles to the radius DU at its end, touches the circle (III.16).
# The proof with the method of limits is not written: limits are outside Book I (DOMAIN.md, "An item is out").
#
# Two figures, as U falls between O and Q (the square of the inversion less than the square on the tangent OQ)
# or beyond Q (greater): OU is then OQ itself or OQ produced. At the boundary between them (the square of the
# inversion equal to the square on OQ) Q is its own inverse and the inverse circle is APB itself, its centre C:
# the steps are those of the first figure with U named Q and D named C, so that figure needs no trace of its
# own. The tangent from O on the other side of OC gives the same figures turned over.

CONFIGS = {"between": 0.6, "beyond": 1.5}


def _figure(lam):
    """The real figure: O, the circle APB (centre C, through A), the contact Q, K with the square on OK the
    square of the inversion (lam times the square on OQ), U the inverse of Q, the inverse circle (centre D,
    through B, the inverse of A)."""
    O, C, r = (0.08, 0.42), (0.52, 0.56), 0.15
    d = math.dist(O, C)
    L = math.sqrt(d * d - r * r)
    base = math.atan2(C[1] - O[1], C[0] - O[0])
    th = base - math.asin(r / d)
    Q = (O[0] + L * math.cos(th), O[1] + L * math.sin(th))
    k2 = lam * L * L
    inv = lambda p: _inverse_place(O, k2, p)
    A = (C[0] + r * math.cos(2.2), C[1] + r * math.sin(2.2))
    U = inv(Q)
    D = (O[0] + lam * (C[0] - O[0]), O[1] + lam * (C[1] - O[1]))
    B = inv(A)
    K = (O[0] + math.sqrt(k2) * math.cos(-2.2), O[1] + math.sqrt(k2) * math.sin(-2.2))
    return [("O", O), ("K", K), ("C", C), ("A", A), ("Q", Q), ("D", D), ("B", B), ("U", U)]


def _inverse_place(O, k2, p):
    s = k2 / ((p[0] - O[0]) ** 2 + (p[1] - O[1]) ** 2)
    return (O[0] + s * (p[0] - O[0]), O[1] + s * (p[1] - O[1]))


def _givens(cfg):
    lam = CONFIGS[cfg]
    pts = _figure(lam)
    xs = [p[0] for _, p in pts]
    ys = [p[1] for _, p in pts]
    s = 0.84 / max(max(xs) - min(xs), max(ys) - min(ys))
    g = {n: pt(n, 0.08 + s * (x - min(xs)), 0.08 + s * (y - min(ys))) for n, (x, y) in pts}
    k1, k2 = {"circle": ["C", "A"]}, {"circle": ["D", "B"]}
    g["Q"] = dict(g["Q"], on=[k1])
    m = {n: tuple(v["at"]) for n, v in g.items() if P.is_point(v)}
    g.update(k1=k1, k2=k2, sOQ={"seg": "OQ"},
             h1=["out", "O", "CA"], h2=["inverse_figure", "OK", "CA", "DB"], h3=["inverse", "OK", "AB"],
             h4=["touch", "CA", "QO"], h5=["inverse", "OK", "QU"], l1=["line", P.order_on_line(["O", "U", "Q"], m)],
             goal=["touch", "DB", "UO"])
    return g


def _sub_figure(cfg, obtuse):
    """The supposed figure (not drawn to scale): O, U, Q on one straight line, the radius DU making with UO the
    angle supposed (acute or obtuse)."""
    ux = {"between": 0.35, "beyond": 0.75}[cfg]
    k1, k2 = {"circle": ["C", "A"]}, {"circle": ["D", "B"]}
    fg = {"O": pt("O", 0.1, 0.5), "Q": pt("Q", 0.55, 0.5), "C": pt("C", 0.55, 0.75), "A": pt("A", 0.38, 0.68),
          "K": pt("K", 0.1, 0.5 - math.sqrt(0.45 * (ux - 0.1))), "B": pt("B", ux + 0.02, 0.62), "U": pt("U", ux, 0.5),
          "D": pt("D", ux + (0.08 if obtuse else -0.08), 0.3)}
    fg["Q"] = dict(fg["Q"], on=[k1])
    fg.update(k1=k1, k2=k2, sOQ={"seg": "OQ"}, sDU={"seg": "DU"}, l1=["line", "OUQ" if cfg == "between" else "OQU"])
    if cfg == "beyond":
        fg["rOQ"] = {"ray": ["O", "Q"]}
    return fg


def _core(sub, V, onV, args):
    """V, a second point of the inverse circle on the straight line OU: its inverse X is a point of APB on the
    touching line OQ other than Q, which cannot be."""
    touch, invfig = args[0], args[1]
    O_, K_, Q_, C_, A_ = (sub.g(n) for n in "OKQCA")
    v = V.value["pt"]
    (x,) = trace_fresh(sub, 1, prefer="XYZ")
    m = sub.coords
    at = _inverse_place(m["O"], P.dist(m["O"], m["K"]) ** 2, m[v])
    facts = [["on", x, "CA"], ["inverse", "OK", "".join(sorted(x + v))],
             ["line", P.order_on_line(["O", x, v], {"O": m["O"], x: at, v: m[v]})]]
    X = sub.step("def.inverse_figure", [invfig, O_, K_, V, onV],
                 f"{v} is a point of the circle into which APB is inverted (so not O, which is no point's inverse): it is the inverse of a point {x} of APB, on the ray from O through {v}",
                 result={"pt": x, "at": [round(at[0], 12), round(at[1], 12)], "facts": facts})
    line = sub.step("post.1.one_line", [pick(X, facts[2]), O_, V, Q_, X],
                    f"{v} is on the straight line OU, which is OQ: so {x}, on O{v}, is on the touching line OQ")
    no = touching_line_meets_circle_only_at_contact(
        sub, sub.g("k1"), C_, A_, Q_, O_, X, touch, line,
        f"OQ touches APB at Q, and {x} is another point of it ({x} is not Q, whose inverse is U, not {v}): {x} is not on APB")
    sub.step("ax.absurd", [pick(X, facts[0]), no], f"{x} would be on APB and not on it: impossible")


def _trace(cfg):
    g = _givens(cfg)
    t = Trace(g)
    O, K, C, A, Q, D, B, U = (t.g(n) for n in "OKCAQDBU")
    t.step("rec.ray", [Q, O, U], "U lies between O and Q" if cfg == "between" else "U lies on OQ produced beyond Q",
           decision=(["same", "opposite"], "whether the inverse U of Q falls between O and Q or beyond Q"))
    onU = t.step("def.inverse_figure", [t.g("h2"), Q, U, t.g("h5")],
                 "Q is on APB and U is its inverse: U is on the circle A'P'B' into which APB is inverted",
                 result=["on", "U", "DB"])
    rU = t.step("def.circle", [t.g("k2"), D, B, U, onU], f"U is on the circle with centre D: DU equals DB")
    if cfg == "beyond":
        side = t.produce(O, Q, "produce OQ beyond Q: U is on it")
    else:
        side = t.g("sOQ")
    t.step("g.join", [D, U], f"join DU")
    carried = [t.g("h4"), t.g("h2"), rU]

    def acute(sub, sup, args):
        S = sub.g
        V, onV = line_making_acute_angle_with_radius_meets_circle_again(
            sub, S("k2"), S("D"), S("B"), S("U"), S("O"), S("rOQ") if cfg == "beyond" else S("sOQ"), sup,
            f"the angle DUO would be acute: the straight line UO would meet the circle A'P'B' again", radius=args[2])
        _core(sub, V, onV, args)

    def obtuse(sub, sup, args):
        S = sub.g
        D_, U_, O_ = S("D"), S("U"), S("O")
        if cfg == "between":
            W, line = S("Q"), S("sOQ")
        else:
            line = S("rOQ")
            (w,) = trace_fresh(sub, 1, prefer="WYZ")
            m = sub.coords
            at = tuple(m["U"][j] + 0.6 * (m["U"][j] - m["O"][j]) for j in (0, 1))
            W = sub.step("g.point", [line, S("O"), S("Q")], f"take a point {w} on OQ produced, beyond U", result=pt(w, *at),
                         free=f"any point of OQ produced beyond U: the same argument")
        w = W.value["pt"]
        s1 = sub.step("I.13", [D_, U_, O_, W], f"DU stands on the straight line O{w}: the angles DUO and DU{w} together equal two right angles")
        c = sub.step("ax.common", [D_, U_, W], f"the angle DU{w} equals itself")
        s2 = sub.step("ax.add_unequal", [sup, c],
                      f"add the angle DU{w} to both: the angles DUO, DU{w} together would be greater than a right angle and the angle DU{w}")
        s3 = sub.step("ax.subst", [s2, s1], f"those two angles are two right angles: two right angles would be greater than a right angle and the angle DU{w}",
                      out=ang("D", "U", "O"))
        s4 = sub.step("ax.cancel", [s3], f"take a right angle from both: the angle DU{w} would be less than a right angle")
        V, onV = line_making_acute_angle_with_radius_meets_circle_again(
            sub, S("k2"), D_, S("B"), U_, W, line, s4,
            f"the angle DU{w} would be acute: the straight line U{w} would meet the circle A'P'B' again", radius=args[2])
        _core(sub, V, onV, args)

    na = t.suppose(gt(["R"], [ang("D", "U", "O")]), _sub_figure(cfg, False), carried,
                   f"suppose the angle DUO were less than a right angle", acute)
    no = t.suppose(gt([ang("D", "U", "O")], ["R"]), _sub_figure(cfg, True), carried,
                   f"suppose the angle DUO were greater than a right angle", obtuse)
    rt = t.step("ax.trichotomy", [no, na], f"the angle DUO is neither greater nor less than a right angle: it is a right angle")
    line_at_right_angles_to_radius_at_its_end_touches(
        t, t.g("k2"), D, B, U, O, side, rt, "O", 0.3, to_radius=rU, on_T=onU,
        reason=f"OU is at right angles to the radius DU at its end U: it touches the circle A'P'B' at U")
    return g, t


def solve():
    out = []
    g0 = None
    for cfg in ("between", "beyond"):
        g, t = _trace(cfg)
        if g0 is None:
            g0 = g
        out.append((f"perpendicular_reductio_{cfg}", t))
    return g0, out
