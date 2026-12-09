KIND = "relation"


def solve():
    # an isosceles triangle ABC, AB equal to AC; general: the apex angle neither right nor equal to a base angle
    g = {"A": pt("A", 0.46, 0.83), "B": pt("B", 0.2, 0.2), "C": pt("C", 0.8, 0.2)}
    # AC equal to AB: C at A's distance from A, on the base line
    import math
    ab = math.dist((0.46, 0.83), (0.2, 0.2))
    g["C"] = pt("C", 0.46 + math.sqrt(ab ** 2 - 0.63 ** 2), 0.2)
    g.update(segs("AB", "AC", "BC"))
    g.update(h1=eq([seg("A", "B")], [seg("A", "C")]),
             goal=[gt(["R", "R"], [ang("A", "B", "C"), ang("A", "C", "B")]),
                   gt(["R", "R"], [ang("B", "A", "C"), ang("A", "B", "C")]),
                   gt(["R", "R"], [ang("B", "A", "C"), ang("A", "C", "B")])])
    t, (A, B, C) = setup(g, "A", "B", "C")
    t.step("I.17", [A, B, C], "ABC is a triangle: its angles at B and C together are less than two right angles")
    t.step("I.17", [C, A, B], "its angles at A and B together are less than two right angles")
    t.step("I.17", [B, A, C], "its angles at A and C together are less than two right angles")
    return g, [("any_two_angles", t)]
