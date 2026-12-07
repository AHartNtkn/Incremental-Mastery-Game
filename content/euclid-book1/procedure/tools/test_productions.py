"""Tests of the productions added so that Π holds every statement of Book I
(note 134 §3 step 0): each theorem on a figure where its hypotheses hold and
one where they do not, each construction's place and facts, and a figure
construction's points taken by later steps.

    python3 -m unittest content/euclid-book1/procedure/tools/test_productions.py
"""
import math
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[3] / "procedure"))
import trace as T  # noqa: E402
import menus as M  # noqa: E402
from check import Checker  # noqa: E402

P = T.P


def pt(n, x, y):
    return {"pt": n, "at": [x, y]}


def true_in(facts, *points):
    """Every fact holds on the coordinates of the points (trace.numeric)."""
    m = {p["pt"]: tuple(p["at"]) for p in points}
    return all(T.numeric(f, m) for f in P.facts_of(facts))


def run(rule, vals):
    return P.PRODUCTIONS[rule]["run"](vals)


class Theorems(unittest.TestCase):
    def test_I7(self):
        A, B, C, D = pt("A", 0, 0), pt("B", 4, 0), pt("C", 1, 2), pt("D", 3, 2)
        f1 = P.eq([P.seg("A", "C")], [P.seg("A", "D")])
        f2 = P.eq([P.seg("B", "C")], [P.seg("B", "D")])
        self.assertEqual(run("I.7", [f1, f2, A, B, C, D]), ["absurd"])
        self.assertTrue(P.PRODUCTIONS["I.7"].get("contradiction"))
        with self.assertRaises(AssertionError):      # D on the other side of AB
            run("I.7", [f1, f2, A, B, C, pt("D", 3, -2)])
        with self.assertRaises(AssertionError):      # one point given twice
            run("I.7", [f1, f2, A, B, C, pt("C", 1, 2)])

    def test_I14(self):
        A, B, C, D = pt("A", 1, 2), pt("B", 0, 0), pt("C", -1, 0), pt("D", 2, 0)
        f = P.eq([P.ang("A", "B", "C"), P.ang("A", "B", "D")], ["R", "R"])
        r = run("I.14", [f, A, B, C, D])
        self.assertEqual(r, ["line", "CBD"])
        self.assertTrue(true_in(r, A, B, C, D))
        # the proved straight line is one the trace then knows (note 61 F2)
        self.assertIn({"B", "C", "D"}, P.step_lines("I.14", [f, A, B, C, D], r))
        with self.assertRaises(AssertionError):      # C and D on the same side of AB
            run("I.14", [f, A, B, C, pt("D", -1, 1)])

    def test_I21(self):
        A, B, C, D = pt("A", 0, 3), pt("B", -2, 0), pt("C", 2, 0), pt("D", 0, 1)
        r = run("I.21", [A, B, C, D])
        self.assertEqual(r, [P.gt([P.seg("A", "B"), P.seg("A", "C")], [P.seg("B", "D"), P.seg("C", "D")]),
                             P.gt([P.ang("B", "D", "C")], [P.ang("B", "A", "C")])])
        self.assertTrue(true_in(r, A, B, C, D))
        with self.assertRaises(AssertionError):      # D outside the triangle
            run("I.21", [A, B, C, pt("D", 0, -1)])

    def _two(self, deg):
        s = math.radians(deg)
        return (pt("A", 0, 0), pt("B", 2, 0), pt("C", 0, 2),
                pt("D", 5, 0), pt("E", 7, 0), pt("F", 5 + 2 * math.cos(s), 2 * math.sin(s)))

    def test_I24(self):
        A, B, C, D, E, F = self._two(60)
        f1 = P.eq([P.seg("A", "B")], [P.seg("D", "E")])
        f2 = P.eq([P.seg("A", "C")], [P.seg("D", "F")])
        f3 = P.gt([P.ang("B", "A", "C")], [P.ang("E", "D", "F")])
        r = run("I.24", [f1, f2, f3, A, B, C, D, E, F])
        self.assertEqual(r, P.gt([P.seg("B", "C")], [P.seg("E", "F")]))
        self.assertTrue(true_in(r, A, B, C, D, E, F))
        # the step builder reads the triangles off the facts
        self.assertEqual(sorted(P.PRODUCTIONS["I.24"]["triangles"][1]([f1, f2, f3])), ["BAC", "EDF"])
        with self.assertRaises(AssertionError):      # the sides are not about the angles
            run("I.24", [P.eq([P.seg("B", "C")], [P.seg("D", "E")]), f2, f3, A, B, C, D, E, F])

    def test_I25(self):
        A, B, C, D, E, F = self._two(60)
        f1 = P.eq([P.seg("A", "B")], [P.seg("D", "E")])
        f2 = P.eq([P.seg("A", "C")], [P.seg("D", "F")])
        f3 = P.gt([P.seg("B", "C")], [P.seg("E", "F")])
        r = run("I.25", [f1, f2, f3, A, B, C, D, E, F])
        self.assertEqual(r, P.gt([P.ang("B", "A", "C")], [P.ang("E", "D", "F")]))
        self.assertTrue(true_in(r, A, B, C, D, E, F))
        with self.assertRaises(AssertionError):      # the bases are not the equal sides' ends
            run("I.25", [f1, f2, P.gt([P.seg("A", "B")], [P.seg("E", "F")]), A, B, C, D, E, F])

    def test_I41(self):
        A, B, C, D, E = pt("A", 0, 0), pt("B", 4, 0), pt("C", 5, 2), pt("D", 1, 2), pt("E", 3, 2)
        fp, fg = P.par("AB", "CD"), ["pg", P.fig_name("pg", "ABCD")]
        r = run("I.41", [fp, fg, A, B, C, D, E])
        self.assertEqual(r, P.eq([P.quad("A", "B", "C", "D")], [P.tri("A", "B", "E"), P.tri("A", "B", "E")]))
        self.assertTrue(true_in(r, A, B, C, D, E))
        self.assertEqual(P.fact_kind(r), "=:qt")
        # the vertex may be a corner of the parallelogram
        self.assertEqual(run("I.41", [fp, fg, A, B, C, D, pt("C", 5, 2)]),
                         P.eq([P.quad("A", "B", "C", "D")], [P.tri("A", "B", "C"), P.tri("A", "B", "C")]))
        with self.assertRaises(AssertionError):      # not the corners in order
            run("I.41", [fp, fg, A, C, B, D, E])

    def test_I43(self):
        pts = dict(A=(0, 0), B=(4, 0), C=(6, 3), D=(2, 3), E=(1, 0), F=(4.5, 0.75), G=(3, 3), H=(0.5, 0.75), K=(1.5, 0.75))
        ps = [pt(k, *pts[k]) for k in "ABCDEFGHK"]
        facts = [["pg", P.fig_name("pg", x)] for x in ("ABCD", "AEKH", "CFKG")]
        r = run("I.43", facts + ps)
        self.assertEqual(r, P.eq([P.quad("E", "B", "F", "K")], [P.quad("H", "K", "G", "D")]))
        self.assertTrue(true_in(r, *ps))
        with self.assertRaises(AssertionError):      # the parallelograms swapped at A and C
            run("I.43", [facts[0], facts[2], facts[1]] + ps)


class Constructions(unittest.TestCase):
    def tool(self, rule, vals, name, at=None):
        a, facts = P.WANT[rule](vals, name)
        at = a if at is None else at
        return {"pt": name, "at": list(at), "facts": facts}

    def test_I2(self):
        A, B, C = pt("A", 0, 0), pt("B", 3, 0), pt("C", 5, 1)
        r = self.tool("c.I2", [A, B, C], "L")
        self.assertTrue(P.PRODUCTIONS["c.I2"]["check"]([A, B, C], r))
        self.assertEqual(r["facts"], [P.eq([P.seg("A", "L")], [P.seg("B", "C")])])
        self.assertTrue(true_in(r, A, B, C, r))
        self.assertFalse(P.PRODUCTIONS["c.I2"]["check"]([A, B, C], dict(r, at=[r["at"][0] + 0.1, r["at"][1]])))

    def test_I22(self):
        F, G = pt("F", 0, 0), pt("G", 4, 0)
        A, B, C, D = pt("A", 10, 0), pt("B", 13, 0), pt("C", 10, 5), pt("D", 12, 5)
        s = P.seg
        fs = [P.gt([s("F", "G"), s("A", "B")], [s("C", "D")]), P.gt([s("A", "B"), s("C", "D")], [s("F", "G")]),
              P.gt([s("F", "G"), s("C", "D")], [s("A", "B")])]
        vals = [F, G, A, B, C, D] + fs
        r = self.tool("c.I22", vals, "K")
        self.assertTrue(P.PRODUCTIONS["c.I22"]["check"](vals, r))
        self.assertTrue(true_in(r, F, G, A, B, C, D, r))
        self.assertGreater(r["at"][1], 0)                       # on the left of F to G
        with self.assertRaises(AssertionError):                 # not the three inequalities
            P.WANT["c.I22"]([F, G, A, B, C, D] + fs[:2] + [fs[0]], "K")

    def test_I23(self):
        s = math.radians(40)
        A, B = pt("A", 0, 0), pt("B", 1, 0)
        D, C, E = pt("D", 4 + math.cos(s), math.sin(s)), pt("C", 4, 0), pt("E", 6, 0)
        r = self.tool("c.I23", [A, B, D, C, E], "F")
        self.assertTrue(true_in(r, A, B, C, D, E, r))
        self.assertGreater(r["at"][1], 0)
        # a free point: anywhere on the arm AF, and only there (note 61 F3)
        self.assertTrue(P.PRODUCTIONS["c.I23"]["check"]([A, B, D, C, E], dict(r, at=[3 * r["at"][0], 3 * r["at"][1]])))
        self.assertFalse(P.PRODUCTIONS["c.I23"]["check"]([A, B, D, C, E], dict(r, at=[-r["at"][0], -r["at"][1]])))
        # the order of D and E chooses the side of AB
        r2 = self.tool("c.I23", [A, B, E, C, D], "F")
        self.assertLess(r2["at"][1], 0)
        self.assertTrue(true_in(r2, A, B, C, D, E, r2))

    def points(self, rule, vals, names_):
        ats, facts = P.WANT[rule](vals, names_)
        return {"points": {k: list(ats[k]) for k in names_}, "facts": facts}

    def test_I46(self):
        A, B = pt("A", 0, 0), pt("B", 2, 0)
        r = self.points("c.I46", [A, B], "CD")
        self.assertEqual(r["points"], {"C": [2, 2], "D": [0, 2]})
        self.assertEqual(r["facts"], [["sq", P.fig_name("sq", "ABCD")]])
        self.assertTrue(P.PRODUCTIONS["c.I46"]["check"]([A, B], r))
        self.assertFalse(P.PRODUCTIONS["c.I46"]["check"]([A, B], {"points": {"C": [2, 2], "D": [0, 2.1]}, "facts": r["facts"]}))
        self.assertFalse(P.PRODUCTIONS["c.I46"]["check"]([A, B], {"points": {"C": [2, 2]}, "facts": r["facts"]}))

    def test_I42(self):
        A, B, C = pt("A", 1, 3), pt("B", 0, 0), pt("C", 4, 0)
        s = math.radians(70)
        U, V, W = pt("U", 8 + math.cos(s), math.sin(s)), pt("V", 8, 0), pt("W", 9, 0)
        r = self.points("c.I42", [A, B, C, U, V, W], "EFG")
        self.assertTrue(P.PRODUCTIONS["c.I42"]["check"]([A, B, C, U, V, W], r))
        ps = [A, B, C, U, V, W] + P.result_points(r)
        self.assertTrue(true_in(r["facts"], *ps))
        self.assertAlmostEqual(r["points"]["F"][1], 3)        # F on the parallel through A
        self.assertIn({"B", "E", "C"}, P.step_lines("c.I42", [A, B, C, U, V, W], r))

    def test_I44(self):
        A, B = pt("A", 0, 0), pt("B", 3, 0)
        s = math.radians(60)
        U, V, W = pt("U", 8 + math.cos(s), math.sin(s)), pt("V", 8, 0), pt("W", 7, 0)
        Pp, Q, R = pt("P", 0, 5), pt("Q", 4, 5), pt("R", 1, 8)
        vals = [A, B, U, V, W, Pp, Q, R]
        r = self.points("c.I44", vals, "XY")
        self.assertTrue(P.PRODUCTIONS["c.I44"]["check"](vals, r))
        self.assertTrue(true_in(r["facts"], *vals, *P.result_points(r)))

    def test_I45(self):
        A, B = pt("A", 0, 0), pt("B", 3, 0)
        U, V, W = pt("U", 8, 1), pt("V", 8, 0), pt("W", 7, 0)
        fig = [pt("P", 0, 5), pt("Q", 4, 5), pt("R", 5, 8), pt("S", 1, 7)]
        vals = [A, B, U, V, W] + fig
        r = self.points("c.I45", vals, "XY")
        self.assertTrue(P.PRODUCTIONS["c.I45"]["check"](vals, r))
        self.assertTrue(true_in(r["facts"], *vals, *P.result_points(r)))
        with self.assertRaises(AssertionError):                 # a re-entrant angle
            P.WANT["c.I45"]([A, B, U, V, W, pt("P", 0, 5), pt("Q", 4, 5), pt("R", 2, 6), pt("S", 2, 9)], "XY")

    def test_declared(self):
        """Every new production has its ports and the kinds it concludes."""
        for r in ("I.7", "I.14", "I.21", "I.24", "I.25", "I.41", "I.43",
                  "c.I2", "c.I22", "c.I23", "c.I42", "c.I44", "c.I45", "c.I46"):
            self.assertIn("ports", P.PRODUCTIONS[r], r)
            self.assertIsNotNone(P.PRODUCTIONS[r]["concludes"], r)

    def test_menu_search_reads_a_figure_construction(self):
        """The menu search runs a construction that makes several points (stand-in names)."""
        A, B = pt("A", 0, 0), pt("B", 2, 0)
        self.assertEqual(P.kinds_of(M.try_rule("c.I46", [A, B], {})[0]), frozenset({"sq"}))


class FigureConstructionInATrace(unittest.TestCase):
    def test_points_taken_by_later_steps(self):
        """The step builder names each point of c.I46, a later step takes it as
        "#X", and the replay and the figure checks read it."""
        g = {"A": pt("A", 0, 0), "B": pt("B", 2, 0), "sAB": {"seg": "AB"}}
        t = T.Trace(g)
        sq = t.tool("c.I46", [t.g("A"), t.g("B")], "CD", "on AB describe the square ABCD")
        self.assertEqual(t.points["C"].ref, sq.ref + "#C")
        t.step("g.join", [t.points["C"], t.points["D"]], "join CD")
        self.assertEqual(P.figure_findings(g, t.steps), [])
        ch = Checker(HERE)
        ch.steps_ok("test", t.steps, {"given": g}, P)
        self.assertEqual(ch.errors, [])
        with self.assertRaises(ValueError):          # one name, one place
            t.tool("c.I46", [t.g("A"), t.g("B")], "EF", "again")


class CircleDefinitions(unittest.TestCase):
    """The circle block: each definition of Books III and IV on a figure where
    it holds, one where it refuses, and its statements true on the coordinates."""

    def circle(self, c, p):
        return {"circle": [c["pt"], p["pt"]]}

    def on(self, n, x, y, o):
        return dict(pt(n, x, y), on=[o])

    def test_def_circle_readings(self):
        O, A = pt("O", 0, 0), pt("A", 2, 0)
        k = self.circle(O, A)
        Q = self.on("Q", 0, 2, k)
        self.assertEqual(run("def.circle", [k, O, A, Q]), P.eq([P.seg("A", "O")], [P.seg("O", "Q")]))
        X, Y, Z = pt("X", 1, 1), pt("Y", 3, 1), pt("Z", 0, -2)
        r_in = run("def.circle", [k, O, A, X, P.gt([P.seg("O", "A")], [P.seg("O", "X")])])
        self.assertEqual(r_in, ["in", "X", "OA"])
        self.assertEqual(run("def.circle", [k, O, A, Y, P.gt([P.seg("O", "Y")], [P.seg("O", "A")])]), ["out", "Y", "OA"])
        r_on = run("def.circle", [k, O, A, Z, P.eq([P.seg("O", "Z")], [P.seg("O", "A")])])
        self.assertEqual(r_on, ["on", "Z", "OA"])
        self.assertEqual(run("def.circle", [k, O, A, Z, r_on]), P.eq([P.seg("A", "O")], [P.seg("O", "Z")]))
        self.assertEqual(run("def.circle", [k, O, A, X, ["not", ["out", "X", "OA"]]]),
                         ["not", P.gt([P.seg("O", "X")], [P.seg("O", "A")])])
        self.assertTrue(true_in([r_in, r_on, ["out", "Y", "OA"]], O, A, X, Y, Z))
        with self.assertRaises(AssertionError):      # a point that only measures the radius is not on it
            run("def.circle", [k, O, A, pt("Q", 0, 2)])
        with self.assertRaises(AssertionError):      # not the distance of X
            run("def.circle", [k, O, A, X, P.gt([P.seg("O", "A")], [P.seg("O", "Y")])])

    def test_def_III_1_arc(self):
        """Arcs compared by the angles at the centres, in one circle and in equal circles."""
        O, A = pt("O", 0, 0), pt("A", 2, 0)
        k = self.circle(O, A)
        c = lambda n, deg: self.on(n, 2 * math.cos(math.radians(deg)), 2 * math.sin(math.radians(deg)), k)
        B, X, C, E, Y, F = c("B", 30), c("X", 80), c("C", 130), c("E", 200), c("Y", 220), c("F", 240)
        g = P.gt([P.ang("B", "O", "C")], [P.ang("E", "O", "F")])
        r = run("def.III.1.arc", [k, O, k, O, g, B, X, C, E, Y, F])
        self.assertEqual(r, P.gt(["u:OABXC"], ["u:OAEYF"]))
        self.assertTrue(true_in(r, O, A, B, X, C, E, Y, F))
        with self.assertRaises(AssertionError):      # X not within the angle at the centre: the other arc
            run("def.III.1.arc", [k, O, k, O, g, B, c("Z", 300), C, E, Y, F])
        with self.assertRaises(AssertionError):      # two circles not given equal
            Q, D = pt("Q", 6, 0), pt("D", 8, 0)
            k2 = self.circle(Q, D)
            run("def.III.1.arc", [k, O, k2, Q, g, B, X, C, E, Y, F])

    def test_def_III_10(self):
        O, A = pt("O", 0, 0), pt("A", 2, 0)
        k = self.circle(O, A)
        X, Y = self.on("X", 0, 2, k), self.on("Y", -1.2, 1.6, k)
        r = run("def.III.10", [k, O, A, X, Y])
        self.assertEqual(r, ["sector", "OA", "AXY"])
        self.assertTrue(true_in(r, O, A, X, Y))
        self.assertEqual(P._lines_named(r), [("O", "A"), ("O", "Y")])
        with self.assertRaises(AssertionError):      # X not on the circle
            run("def.III.10", [k, O, A, pt("X", 0, 1), Y])
        with self.assertRaises(AssertionError):      # X not within the angle AOY
            run("def.III.10", [k, O, A, self.on("X", 0, -2, k), self.on("Y", -1.2, 1.6, k)])

    def test_def_III_1(self):
        O, A, Q, B = pt("O", 0, 0), pt("A", 2, 0), pt("Q", 5, 0), pt("B", 7, 0)
        k1, k2 = self.circle(O, A), self.circle(Q, B)
        f = P.eq([P.seg("O", "A")], [P.seg("Q", "B")])
        r = run("def.III.1", [k1, k2, f])
        self.assertEqual(r, P.eq(["c:OA"], ["c:QB"]))
        self.assertEqual(P.fact_kind(r), "=:c")
        self.assertTrue(true_in(r, O, A, Q, B))
        self.assertEqual(run("def.III.1", [r]), P.eq([P.seg("A", "O")], [P.seg("B", "Q")]))
        with self.assertRaises(AssertionError):      # not their radii
            run("def.III.1", [k1, k2, P.eq([P.seg("O", "Q")], [P.seg("A", "B")])])

    def test_def_III_2(self):
        O, A = pt("O", 0, 0), pt("A", 0, -2)
        k = self.circle(O, A)
        U, X = pt("U", 3, -2), pt("X", 1.5, -2)
        X = dict(X, on=[{"seg": "AU"}])
        r = run("def.III.2", [k, O, A, A, U, X, ["out", "X", "OA"]])
        self.assertEqual(r, ["touch", "OA", "AU"])
        self.assertTrue(true_in(r, O, A, U, X))
        self.assertEqual(run("def.III.2", [r, A, U, X]), ["not", ["in", "X", "OA"]])
        self.assertTrue(true_in(["not", ["in", "X", "OA"]], O, A, X))
        with self.assertRaises(AssertionError):      # X off the straight line
            run("def.III.2", [k, O, A, A, U, pt("X", 1.5, -1), ["out", "X", "OA"]])
        with self.assertRaises(AssertionError):      # T not on the circle by any step
            run("def.III.2", [k, O, A, pt("T", 2, 0), U, X, ["out", "X", "OA"]])

    def test_def_III_3(self):
        O, A, Q = pt("O", 0, 0), pt("A", 2, 0), pt("Q", 3, 0)
        k1 = self.circle(O, A)
        k2 = self.circle(Q, A)
        X = self.on("X", 3, 1, k2)
        r = run("def.III.3", [k1, O, A, k2, Q, A, A, X, ["out", "X", "OA"]])
        self.assertEqual(r, ["touch_out", "OA", "QA", "A"])
        self.assertTrue(true_in(r, O, A, Q, X))
        self.assertEqual(run("def.III.3", [r, X]), ["not", ["in", "X", "OA"]])
        Q2 = pt("Q", 1, 0)
        k3 = self.circle(Q2, A)
        Y = self.on("Y", 1, 1, k3)
        r2 = run("def.III.3", [k1, O, A, k3, Q2, A, A, Y, ["in", "Y", "OA"]])
        self.assertEqual(r2, ["touch_in", "OA", "QA", "A"])
        self.assertTrue(true_in(r2, O, A, Q2, Y))
        self.assertEqual(run("def.III.3", [r2, Y]), ["not", ["out", "Y", "OA"]])
        with self.assertRaises(AssertionError):      # X not on the second circle
            run("def.III.3", [k1, O, A, k2, Q, A, A, pt("X", 3, 1), ["out", "X", "OA"]])

    def test_def_III_4_5(self):
        O = pt("O", 0, 0)
        A, B, E = pt("A", -1, 1), pt("B", 1, 1), pt("E", 0, 1)
        C, D, F = pt("C", -1, -1), pt("D", 1, -1), pt("F", 0, -1)
        G, H, K = pt("G", -1, -1.5), pt("H", 1, -1.5), pt("K", 0, -1.5)
        rE, rF, rK = (P.eq([P.ang("O", x, y)], ["R"]) for x, y in (("E", "A"), ("F", "C"), ("K", "G")))
        r = run("def.III.4", [P.eq([P.seg("O", "E")], [P.seg("O", "F")]), rE, rF, O, E, A, B, O, F, C, D])
        self.assertEqual(r, ["eqdist", "OAB", "OCD"])
        self.assertTrue(true_in(r, O, A, B, C, D))
        self.assertEqual(run("def.III.4", [r, rE, rF, O, E, A, B, O, F, C, D]),
                         P.eq([P.seg("E", "O")], [P.seg("F", "O")]))
        r5 = run("def.III.5", [P.gt([P.seg("O", "K")], [P.seg("O", "E")]), rE, rK, O, E, A, B, O, K, G, H])
        self.assertEqual(r5, ["farther", "OGH", "OAB"])
        self.assertTrue(true_in(r5, O, A, B, G, H))
        self.assertEqual(run("def.III.5", [r5, rE, rK, O, E, A, B, O, K, G, H]),
                         P.gt([P.seg("K", "O")], [P.seg("E", "O")]))
        with self.assertRaises(AssertionError):      # the foot is off the straight line
            run("def.III.4", [P.eq([P.seg("O", "E")], [P.seg("O", "F")]), rE, rF, O, E, A, B, O, F, C, pt("D", 1, -2)])

    def segment_figure(self):
        O, A = pt("O", 0, 0), pt("A", -2, 0)
        k = self.circle(O, A)
        s = math.sqrt(3)
        B, D, E = self.on("B", 1, s, k), self.on("D", 0, -2, k), self.on("E", 1, -s, k)
        return O, A, k, B, D, E

    def test_def_III_6_8(self):
        O, A, k, B, D, E = self.segment_figure()
        sg = run("def.III.6", [k, A, D, B])
        self.assertEqual(sg, ["segment", "OA", "ADB"])
        self.assertTrue(true_in(sg, O, A, B, D))
        r = run("def.III.8", [sg, A, D, B, E])
        self.assertEqual(r, ["angle_in", P.ang("A", "E", "B"), "OA", "ADB"])
        self.assertTrue(true_in(r, O, A, B, D, E))
        self.assertEqual(run("def.III.8", [sg, A, D, B, D]), ["angle_in", P.ang("A", "D", "B"), "OA", "ADB"])
        with self.assertRaises(AssertionError):      # E on the other side of the base
            run("def.III.8", [sg, A, D, B, self.on("E", 0, 2, k)])
        with self.assertRaises(AssertionError):      # a point not on the circle
            run("def.III.6", [k, A, pt("D", 0, -2), B])
        # a point on the circle by a fact
        F = pt("F", 2, 0)
        self.assertEqual(run("def.III.6", [k, A, F, B, ["on", "F", "OA"]]), ["segment", "OA", "AFB"])

    def test_def_III_11(self):
        O, A, k, B, D, E = self.segment_figure()
        # a second circle through A and B, centre Q on the perpendicular bisector of AB
        mid = (-0.5, math.sqrt(3) / 2)
        Q = pt("Q", mid[0] + 1.5 * math.sqrt(3) / 2 * 0.6, mid[1] - 1.5 * 0.5 * 0.6)
        k2 = {"circle": ["Q", "A"]}
        r2 = P.dist((Q["at"][0], Q["at"][1]), (-2, 0))
        G = dict(pt("G", Q["at"][0], Q["at"][1] - r2), on=[k2])
        B = dict(B, on=[k, k2])
        s1 = run("def.III.6", [k, A, D, B])
        s2 = run("def.III.6", [k2, A, G, B])
        g1 = run("def.III.8", [s1, A, D, B, D])
        g2 = run("def.III.8", [s2, A, G, B, G])
        e = P.eq([P.ang("A", "D", "B")], [P.ang("A", "G", "B")])
        sim = run("def.III.11", [g1, g2, e])
        self.assertEqual(sim[0], "similar")
        self.assertEqual(run("def.III.11", [sim, g2, g1]), e)
        with self.assertRaises(AssertionError):      # one segment twice
            run("def.III.11", [g1, g1, P.eq([P.ang("A", "D", "B")], [P.ang("A", "D", "B")])])

    def test_def_IV_7(self):
        O, A = pt("O", 0, 0), pt("A", 2, 0)
        k = self.circle(O, A)
        B = self.on("B", 0, 2, k)
        r = run("def.IV.7", [k, A, B])
        self.assertEqual(r, ["fit", "AB", "OA"])
        self.assertTrue(true_in(r, O, A, B))
        self.assertEqual(run("def.IV.7", [r, B]), ["on", "B", "OA"])
        with self.assertRaises(AssertionError):
            run("def.IV.7", [k, A, pt("B", 0, 2)])

    def test_def_IV_3_6(self):
        O, A = pt("O", 0, 0), pt("A", 2, 0)
        k = self.circle(O, A)
        B, C = self.on("B", 0, 2, k), pt("C", -2, 0)
        on_C = ["on", "C", "OA"]
        r3 = run("def.IV.3", [k, A, B, C, on_C])
        self.assertEqual(r3, ["in_circle", "ABC", "OA"])
        r6 = run("def.IV.6", [k, A, B, C, on_C])
        self.assertEqual(r6, ["circle_about", "OA", "ABC"])
        self.assertTrue(true_in([r3, r6], O, A, B, C))
        self.assertEqual(run("def.IV.3", [r3, C]), on_C)
        with self.assertRaises(AssertionError):      # C on it by no step
            run("def.IV.6", [k, A, B, C])

    def tangent_square(self):
        O, A = pt("O", 0, 0), pt("A", 1, 0)
        k = self.circle(O, A)
        V = [pt(n, x, y) for n, x, y in (("P", 1, -1), ("Q", 1, 1), ("R", -1, 1), ("S", -1, -1))]
        T = [A] + [self.on(n, x, y, k) for n, x, y in (("B", 0, 1), ("C", -1, 0), ("D", 0, -1))]
        tf = [["touch", "OA", "AQ"], ["touch", "OA", "BR"], ["touch", "OA", "CS"], ["touch", "OA", "DP"]]
        return O, A, V, T, tf

    def test_def_IV_4_5(self):
        O, A, V, T, tf = self.tangent_square()
        self.assertTrue(true_in(tf, O, A, *V, *T))
        r4 = run("def.IV.4", V + T + tf)
        self.assertEqual(r4, ["about_circle", P.fig_name("q", "PQRS"), "OA"])
        r5 = run("def.IV.5", V + T + tf)
        self.assertEqual(r5, ["circle_in", "OA", P.fig_name("q", "PQRS")])
        self.assertTrue(true_in([r4, r5], O, A, *V, *T))
        with self.assertRaises(AssertionError):      # a side's touching missing
            run("def.IV.4", V + T + tf[:3] + [tf[0]])

    def test_def_IV_1(self):
        V = [pt(n, x, y) for n, x, y in (("A", 0, 0), ("B", 4, 0), ("C", 4, 4), ("D", 0, 4))]
        W = [pt(n, x, y) for n, x, y in (("E", 1, 0), ("F", 4, 1), ("G", 3, 4), ("H", 0, 3))]
        r = run("def.IV.1", V + W)
        self.assertEqual(r, ["in_fig", "EFGH", "ABCD"])
        self.assertTrue(true_in(r, *V, *W))
        with self.assertRaises(AssertionError):      # a corner off its side
            run("def.IV.1", V + W[:3] + [pt("H", 1, 3)])

    def test_circle_declared(self):
        for r in ("def.III.1", "def.III.2", "def.III.3", "def.III.4", "def.III.5", "def.III.6", "def.III.8",
                  "def.III.11", "def.IV.1", "def.IV.3", "def.IV.4", "def.IV.5", "def.IV.6", "def.IV.7"):
            self.assertIn("ports", P.PRODUCTIONS[r], r)
            self.assertIsNotNone(P.PRODUCTIONS[r]["concludes"], r)

    def test_lines_named(self):
        """A circle statement speaks of its straight lines (they must be drawn)."""
        self.assertEqual(P._lines_named(["touch", "OA", "AU"]), [("A", "U")])
        self.assertEqual(P._lines_named(["segment", "OA", "ADB"]), [("A", "B")])

    def test_sq_greater(self):
        """The greater line has the greater square, and back; true on the coordinates."""
        s, q = P.seg, P.sq
        run = P.PRODUCTIONS["lem.sq_greater"]["run"]
        self.assertEqual(run([P.gt([s("A", "B")], [s("C", "D")])]), P.gt([q("A", "B")], [q("C", "D")]))
        self.assertEqual(run([P.gt([q("A", "B")], [q("C", "D")])]), P.gt([s("A", "B")], [s("C", "D")]))
        with self.assertRaises(AssertionError):                 # a sum is not one line
            run([P.gt([s("A", "B"), s("B", "C")], [s("C", "D")])])
        with self.assertRaises(AssertionError):                 # an equality is not an inequality
            run([P.eq([s("A", "B")], [s("C", "D")])])
        m = {"A": (0, 0), "B": (3, 0), "C": (0, 1), "D": (2, 1)}
        self.assertTrue(T.numeric(run([P.gt([s("A", "B")], [s("C", "D")])]), m))

    def test_I24_at_one_vertex(self):
        """I.24 with both angles at one point (two triangles sharing a vertex
        and a side, as from a point on a diameter): the greater base."""
        s, a = P.seg, P.ang
        f1 = P.eq([s("C", "O")], [s("C", "O")])
        f2 = P.eq([s("C", "R")], [s("C", "S")])
        f3 = P.gt([a("O", "C", "S")], [a("O", "C", "R")])
        self.assertEqual(P._I24([f1, f2, f3]), P.gt([s("O", "S")], [s("O", "R")]))
        with self.assertRaises(AssertionError):                 # one angle given twice
            P._I24([f1, f2, P.gt([a("O", "C", "S")], [a("O", "C", "S")])])


class AreaDefinitions(unittest.TestCase):
    """Book II Defs. 1 and 2 (the area group): each on a figure where it
    applies, one where it refuses, its conclusion true on the coordinates."""

    def test_def_II_1(self):
        ps = [pt("A", 0, 0), pt("B", 4, 0), pt("C", 4, 3), pt("D", 0, 3)]
        fg = ["pg", P.fig_name("pg", "ABCD")]
        r = run("def.II.1", [fg, P.eq([P.ang("B", "A", "D")], ["R"])])
        self.assertEqual(r, P.eq([P.quad("A", "B", "C", "D")], [P.rect("A", "B", "A", "D")]))
        self.assertEqual(P.rect("A", "B", "A", "D"), "r:ABAD")
        self.assertEqual(P.fact_kind(r), "=:qr")
        self.assertTrue(true_in(r, *ps))
        with self.assertRaises(AssertionError):      # an angle not at a corner between its sides
            run("def.II.1", [fg, P.eq([P.ang("A", "B", "D")], ["R"])])
        with self.assertRaises(AssertionError):      # not a right angle
            run("def.II.1", [fg, P.eq([P.ang("B", "A", "D")], [P.ang("B", "C", "D")])])

    def test_def_II_2(self):
        pts = dict(A=(0, 0), B=(4, 0), C=(6, 3), D=(2, 3), E=(1, 0), F=(4.5, 0.75), G=(3, 3), H=(0.5, 0.75), K=(1.5, 0.75))
        ps = [pt(k, *pts[k]) for k in "ABCDEFGHK"]
        facts = [["pg", P.fig_name("pg", x)] for x in ("ABCD", "AEKH", "CFKG")]
        r = run("def.II.2", facts + ps)
        self.assertEqual(r, P.eq([P.gnomon("E", "B", "C", "D", "H", "K")],
                                 [P.quad("C", "F", "K", "G"), P.quad("E", "B", "F", "K"), P.quad("H", "K", "G", "D")]))
        self.assertEqual(P.fact_kind(r), "=:nq")
        self.assertTrue(true_in(r, *ps))
        with self.assertRaises(AssertionError):      # the parallelograms swapped at A and C
            run("def.II.2", [facts[0], facts[2], facts[1]] + ps)
        with self.assertRaises(AssertionError):      # K off the diameter
            run("def.II.2", facts + ps[:8] + [pt("K", 1.5, 1.5)])

    def test_rect_of_equal(self):
        # BDGH contained by BD, BH with BH equal to DC: the rectangle BD, BH is the rectangle BD, DC
        ps = [pt("B", 0, 0), pt("D", 2, 0), pt("C", 5, 0), pt("H", 0, -3), pt("G", 2, -3)]
        same = P.eq([P.seg("B", "D")], [P.seg("B", "D")])
        eBH = P.eq([P.seg("B", "H")], [P.seg("C", "D")])
        r = P.PRODUCTIONS["lem.rect_of_equal"]["options"]([same, eBH])
        self.assertEqual(r, [P.eq([P.rect("B", "D", "B", "H")], [P.rect("B", "D", "D", "C")])])
        self.assertEqual(P.fact_kind(r[0]), "=:r")
        self.assertTrue(true_in(r, *ps))
        self.assertTrue(P.PRODUCTIONS["lem.rect_of_equal"]["check"]([same, eBH], r[0]))
        # two equalities: both pairings say something, each true
        e1, e2 = P.eq([P.seg("B", "D")], [P.seg("G", "H")]), eBH
        rs = P.PRODUCTIONS["lem.rect_of_equal"]["options"]([e1, e2])
        self.assertEqual(len(rs), 2)
        self.assertTrue(true_in(rs, *ps))
        with self.assertRaises(AssertionError):      # not equalities of straight lines
            P.PRODUCTIONS["lem.rect_of_equal"]["options"]([same, P.eq([P.ang("B", "D", "G")], ["R"])])
        with self.assertRaises(AssertionError):      # nothing to say: the rectangles are one
            P.PRODUCTIONS["lem.rect_of_equal"]["options"]([same, same])

    # --- quad: the common figure and the denial of a denial
    def test_common_figure(self):
        ps = [pt("A", 0, 0), pt("B", 4, 0), pt("C", 5, 3), pt("D", 1, 3)]
        r = run("ax.common_figure", ps)
        self.assertEqual(r, ["=", [P.quad(*"ABCD")], [P.quad(*"ABCD")]])
        self.assertEqual(P.fact_kind(r), "=:q")
        self.assertTrue(true_in(r, *ps))
        r = run("ax.common_figure", ps[:3])
        self.assertEqual(r, ["=", [P.tri(*"ABC")], [P.tri(*"ABC")]])
        self.assertTrue(true_in(r, *ps))
        with self.assertRaises(AssertionError):      # the corners out of order: not a figure
            run("ax.common_figure", [ps[0], ps[2], ps[1], ps[3]])
        with self.assertRaises(AssertionError):      # three points on one straight line
            run("ax.common_figure", [pt("A", 0, 0), pt("B", 1, 0), pt("C", 2, 0)])

    def test_not_not(self):
        ps = [pt("A", 0, 0), pt("K", 1, 1), pt("C", 2, 2)]
        r = run("ax.not_not", [["not", ["not", ["line", "AKC"]]]])
        self.assertEqual(r, ["line", "AKC"])
        self.assertTrue(true_in(r, *ps))
        with self.assertRaises(AssertionError):      # a single denial is not a positive statement
            run("ax.not_not", [["not", ["line", "AKC"]]])

    def test_quad_declared(self):
        for r in ("ax.common_figure", "ax.not_not"):
            self.assertIn("ports", P.PRODUCTIONS[r], r)

    def test_area_declared(self):
        for r in ("def.II.1", "def.II.2", "lem.rect_of_equal"):
            self.assertIn("ports", P.PRODUCTIONS[r], r)
            self.assertIsNotNone(P.PRODUCTIONS[r]["concludes"], r)


# --- segs: neither equal nor less, therefore greater
class Trichotomy(unittest.TestCase):
    def test_trichotomy(self):
        AB, CD = [P.seg("A", "B")], [P.seg("C", "D")]
        ne = ["not", P.eq(AB, CD)]
        nl = ["not", P.gt(CD, AB)]
        self.assertEqual(run("ax.trichotomy", [ne, nl]), P.gt(AB, CD))
        self.assertEqual(run("ax.trichotomy", [nl, ne]), P.gt(AB, CD))
        # arcs, as in the converse of III.28's argument
        u, w = ["u:OAAXB"], ["u:OAAZC"]
        self.assertEqual(run("ax.trichotomy", [["not", P.eq(u, w)], ["not", P.gt(w, u)]]), P.gt(u, w))
        with self.assertRaises(AssertionError):      # not the same two magnitudes
            run("ax.trichotomy", [ne, ["not", P.gt([P.seg("E", "F")], AB)]])
        with self.assertRaises(AssertionError):      # an inequality held, not denied
            run("ax.trichotomy", [ne, P.gt(CD, AB)])
        self.assertEqual(P.RELATION["ax.trichotomy"], ">")
        self.assertIn("ports", P.PRODUCTIONS["ax.trichotomy"])


if __name__ == "__main__":
    unittest.main()


class NotTheCard(unittest.TestCase):
    """Note 149 R2: the commit that a card is not the one at a site where it has a binding of the needed
    statement's kind but none concluding the statement needed."""
    def site(self):
        A, B, C = pt("A", 0.1, 0.1), pt("B", 0.5, 0.1), pt("C", 0.2, 0.5)
        D, E, F = pt("D", 0.6, 0.6), pt("E", 1.0, 0.6), pt("F", 0.7, 1.0)
        facts = [P.eq(["s:AB"], ["s:DE"]), P.eq(["s:BC"], ["s:EF"]), P.eq(["a:ABC"], ["a:DEF"])]
        return [A, B, C, D, E, F, {"seg": "AB"}, {"seg": "BC"}, {"seg": "AC"}, {"seg": "DE"}, {"seg": "EF"},
                {"seg": "DF"}] + facts

    def test_negative_holds(self):
        r = {"not": "I.4", "needed": P.eq(["s:AB"], ["s:AC"])}
        self.assertTrue(P.PRODUCTIONS["pick.not"]["check"](self.site(), r))

    def test_positive_refused(self):
        r = {"not": "I.4", "needed": P.eq(["s:AC"], ["s:DF"])}
        self.assertFalse(P.PRODUCTIONS["pick.not"]["check"](self.site(), r))
