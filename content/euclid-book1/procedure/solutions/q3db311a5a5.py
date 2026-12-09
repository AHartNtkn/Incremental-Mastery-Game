KIND = "relation"


def solve():
    # the angle AOB, OC its bisector, OD within the angle (here between OC and OB)
    O0 = (0.45, 0.25)
    pol = lambda deg, r: (O0[0] + r * math.cos(math.radians(deg)), O0[1] + r * math.sin(math.radians(deg)))
    g = {"O": pt("O", *O0), "A": pt("A", *pol(12, 0.55)), "B": pt("B", *pol(118, 0.5)),
         "C": pt("C", *pol(65, 0.6)), "D": pt("D", *pol(93, 0.42))}
    g.update(segs("OA", "OB", "OC", "OD"))
    g.update(h1=eq([ang("A", "O", "C")], [ang("C", "O", "B")]))
    goal = (eq([ang("D", "O", "A")], [ang("D", "O", "B"), ang("D", "O", "C"), ang("D", "O", "C")]))
    t, (O, A, B, C, D) = setup(g, *"OABCD")
    t.step("rec.between", [O, A, D, C], "OC lies within the angle AOD: OD falls within the angle COB, on the side of OC towards OB",
           decision=(["OC", "OD"], "whether OD falls within the angle COB (OC then lies within AOD) or within the angle AOC (OD then lies within AOC)"))
    s1 = t.step("fig.ang_sum", [A, O, D, C], "OC is within the angle AOD: the angle AOD is the angles AOC, COD together")
    s2 = t.step("fig.ang_sum", [C, O, B, D], "OD is within the angle COB: the angle COB is the angles COD, DOB together")
    s3 = t.step("ax.subst", [s1, t.g("h1")], "OC bisects the angle AOB, so the angle AOC equals the angle COB: the angle AOD is the angles COB, COD together",
                out=ang("A", "O", "C"))
    t.step("ax.subst", [s3, s2], "the angle COB is the angles COD, DOB together: so the angle AOD is the angle DOB and twice the angle COD, and its excess over DOB is double the angle DOC",
           out=ang("C", "O", "B"))
    g["goal"] = goal   # set last: the step builder reads every given (trace.Trace, solve._par_refs)
    return g, [("angle_sums", t)]
