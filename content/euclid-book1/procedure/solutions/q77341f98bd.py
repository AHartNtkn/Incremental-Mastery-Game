KIND = "relation"


def solve():
    # the straight line AB, the point C in it, and two straight lines CD, CE drawn from C on one side of AB
    g = {"A": pt("A", 0.1, 0.25), "B": pt("B", 0.9, 0.31), "C": pt("C", 0.42, 0.274),
         "D": pt("D", 0.37, 0.78), "E": pt("E", 0.66, 0.71)}
    g.update(segs("AB", "CD", "CE"))
    g.update(l1=P.line_fact("A", "C", "B"))
    both = [eq([ang("D", "C", "B")], ["R"]), eq([ang("E", "C", "B")], ["R"])]
    g["goal"] = ["not", both]
    t, (A, B, C, D, E) = setup(g, *"ABCDE")
    fig = {"A": pt("A", 0.1, 0.25), "B": pt("B", 0.9, 0.25), "C": pt("C", 0.42, 0.25),
           "D": pt("D", 0.36, 0.75), "E": pt("E", 0.66, 0.7)}
    fig.update(segs("AB", "CD", "CE"))
    fig.update(l1=P.line_fact("A", "C", "B"))

    def argue(sub, s_, args):
        A_, B_, C_, D_, E_ = (sub.g(x) for x in "ABCDE")
        s1 = sub.step("ax.trans", [s_[0], s_[1]],
                      "the angles DCB and ECB would each be a right angle, and all right angles are equal: so the angle DCB would equal the angle ECB")
        s2 = sub.step("fig.ang_sum", [D_, C_, B_, E_],
                      "CE lies within the angle DCB, so that angle is made up of the angles DCE and ECB")
        s3 = sub.step("ax.whole_part_sum", [s2], "the whole angle DCB is greater than its part ECB")
        sub.step("ax.absurd", [s1, pick(s3, gt([ang("D", "C", "B")], [ang("E", "C", "B")]))],
                 "the angle DCB would be both equal to and greater than the angle ECB, which is impossible")

    t.suppose(both, fig, [],
              "suppose, if possible, that the two straight lines CD and CE drawn from C on one side of AB were both at right angles to AB",
              argue)
    return g, [("reductio", t)]
