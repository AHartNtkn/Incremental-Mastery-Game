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


if __name__ == "__main__":
    unittest.main()
