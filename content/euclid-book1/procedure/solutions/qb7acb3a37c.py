KIND = "relation"


def solve():
    # two triangles laid apart, unrelated by the statement except for the given sums
    # ABC with angles of 62 and 49 degrees at A and B; DEF with 78 and 33 at D and E, of another size and turn
    def tri_at(P0, base, turn, a_deg, b_deg):
        ca, sa = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        Q0 = (P0[0] + base * ca, P0[1] + base * sa)
        c = math.radians(180 - a_deg - b_deg)
        side = base * math.sin(math.radians(b_deg)) / math.sin(c)
        th = math.radians(turn + a_deg)
        return P0, Q0, (P0[0] + side * math.cos(th), P0[1] + side * math.sin(th))
    a, b, c = tri_at((0.06, 0.22), 0.36, 4, 62, 49)
    d, e, f = tri_at((0.57, 0.33), 0.33, -12, 78, 33)
    g = {k: pt(k, *v) for k, v in zip("ABCDEF", (a, b, c, d, e, f))}
    g.update(segs("AB", "BC", "CA", "DE", "EF", "FD"))
    g.update(h1=eq([ang("B", "A", "C"), ang("A", "B", "C")], [ang("E", "D", "F"), ang("D", "E", "F")]),
             goal=eq([ang("A", "C", "B")], [ang("D", "F", "E")]))
    t, (A, B, C, D, E, F) = setup(g, *"ABCDEF")
    s1 = t.step("I.32.sum", [A, B, C], "the three angles of the triangle ABC together equal two right angles")
    s2 = t.step("I.32.sum", [D, E, F], "the three angles of the triangle DEF together equal two right angles")
    s3 = t.step("ax.trans", [s1, s2], "both equal two right angles: the three angles of ABC together equal the three angles of DEF together")
    t.step("ax.subtract", [s3, t.g("h1")],
           "take the equal sums of the angles at A, B and at D, E from both: the remaining angles ACB and DFE are equal",
           result=eq([ang("A", "C", "B")], [ang("D", "F", "E")]))
    return g, [("angle_sum", t)]
