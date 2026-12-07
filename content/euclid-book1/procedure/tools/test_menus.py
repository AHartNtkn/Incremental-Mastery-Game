"""Tests of the menu search (note 54 C1-C3, note 57 R1-R3, note 58) and of
the productions' contracts it relies on (trace review 4).

    python3 -m unittest content/euclid-book1/procedure/tools/test_menus.py
"""
import copy
import json
import pathlib
import sys
import math
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import menus as M  # noqa: E402

P = M.P
BANK = HERE.parent / "bank"
FAMS = {f["id"]: f for f in json.loads((HERE.parent / "families.json").read_text())}


def problem(pid):
    q = json.loads((BANK / f"{pid}.json").read_text())
    return q, M.palette_of(FAMS[q["family"]])


def menus(q, steps, pal):
    read = P.read_by_check(FAMS[q["family"]], q["params"], steps[-1]["result"], q["givens"], steps)
    return M.menus_for_trace(steps, q["givens"], pal, read)


def pt(n, x, y):
    return {"pt": n, "at": [x, y]}


def first(steps, rule):
    return next(st for st in steps if st["rule"] == rule)


class Menus(unittest.TestCase):
    def test_listed_results_are_rivals(self):
        """A production whose results are listed, not run (ax.subst), is found."""
        q, pal = problem("square_on_hypotenuse_angles")
        steps = copy.deepcopy(q["traces"][0]["steps"])
        menus(q, steps, pal)
        st = next(s for s in steps if s["rule"] == "I.32.sum" and s["id"] != steps[0]["id"])
        self.assertIn("ax.subst", st["pick"]["menu"])
        self.assertNotIn("complete", st["pick"])

    def test_scoped_step_ids(self):
        """A supposition's step ids do not take the outer trace's uses."""
        q, pal = problem("equiangular_is_equilateral")
        steps = copy.deepcopy(q["traces"][0]["steps"])
        menus(q, steps, pal)
        sup = next(s for s in steps if s.get("kind") == "suppose")
        i4 = first(sup["expansion"], "I.4")
        self.assertEqual(i4["pick"]["goal"], "=:t")

    def test_unsearchable_is_incomplete(self):
        """A palette production the search cannot evaluate marks the menu incomplete."""
        q, pal = problem("square_on_hypotenuse_angles")
        P.PRODUCTIONS["test.opaque"] = {"role": "infer", "check": lambda v, r: True}
        try:
            steps = copy.deepcopy(q["traces"][0]["steps"])
            menus(q, steps, pal | {"test.opaque"})
            self.assertIs(steps[0]["pick"]["complete"], False)
        finally:
            del P.PRODUCTIONS["test.opaque"]

    def test_declared_kinds_held(self):
        """A run that concludes a kind its production does not declare is refused."""
        prod = P.PRODUCTIONS["I.32.sum"]
        saved = prod["concludes"]
        prod["concludes"] = frozenset({"par"})
        try:
            pts = [{"pt": n, "at": xy} for n, xy in (("A", (0, 0)), ("B", (1, 0)), ("C", (0, 1)))]
            with self.assertRaises(P.ContractError):
                prod["run"](pts)
        finally:
            prod["concludes"] = saved

    def test_typed_port_refuses(self):
        """A fact of another kind at a typed port is refused."""
        with self.assertRaises(AssertionError):
            P.PRODUCTIONS["I.34"]["run"]([P.eq([P.seg("A", "B")], [P.seg("C", "D")])])

    def test_faulted_is_incomplete(self):
        """A production that fails other than by refusing marks the menu incomplete (review 4 M2)."""
        q, pal = problem("square_on_hypotenuse_angles")
        P.PRODUCTIONS["test.faulty"] = {"role": "infer", "run": lambda v: {}["x"],
                                        "ports": [["pt"]], "concludes": None}
        try:
            steps = copy.deepcopy(q["traces"][0]["steps"])
            menus(q, steps, pal | {"test.faulty"})
            self.assertIs(steps[0]["pick"]["complete"], False)
        finally:
            del P.PRODUCTIONS["test.faulty"]

    def test_last_goal_is_what_the_check_reads(self):
        """The last step's goal is the kinds the family's check reads (note 58)."""
        q, pal = problem("parallel_bisects_other_side")
        for tr in q["traces"]:
            last = tr["steps"][-1]
            self.assertEqual(last["pick"]["goal"], "=:s")

    def test_repeated_point_refused(self):
        """A transversal proposition refuses a line named by one point twice (review 4 S1)."""
        A, B, C, X = pt("A", 0, 0), pt("B", 1, 0), pt("C", 0, 1), pt("X", 1, 1)
        E, F = pt("E", 0.5, 0), pt("F", 0.2, 0.4)          # F off CX
        with self.assertRaises(AssertionError):
            P.PRODUCTIONS["I.29.alt"]["run"]([P.par("AB", "CX"), A, B, C, C, E, F, X])

    def test_one_point_two_roles_refused(self):
        """A production whose enunciation names different points refuses one point
        twice, by name or by place (review 4 S2, O2)."""
        A, B, C = pt("A", 0, 0), pt("B", 1, 0), pt("C", 0, 1)
        with self.assertRaises(AssertionError):
            P.PRODUCTIONS["fig.same_angle"]["run"]([A, B, C, A])
        with self.assertRaises(AssertionError):
            P.PRODUCTIONS["fig.same_angle"]["run"]([A, B, C, pt("Z", 0, 0)])

    def test_new_point_at_old_place_refused(self):
        """A construction landing on a drawn point is refused, under its own
        name or a new one: no method names a point once, and a fixed point's
        coincidence would need a stated datum (note 61 F3; review 8 M3)."""
        A, B, C = pt("A", 0, 0), pt("B", 1, 0), pt("C", 0, 1)
        # the foot from C on AB is A
        at, facts = P.WANT["c.I12"]([C, A, B], "A")
        self.assertFalse(P.PRODUCTIONS["c.I12"]["check"]([C, A, B], {"pt": "A", "at": list(at), "facts": facts}))
        at, facts = P.WANT["c.I12"]([C, A, B], "G")
        self.assertFalse(P.PRODUCTIONS["c.I12"]["check"]([C, A, B], {"pt": "G", "at": list(at), "facts": facts}))

    def test_one_place_one_tolerance(self):
        """One test says what one place is, in the builder and the productions (review 6 M1)."""
        import trace as T
        g = {"A": pt("A", 0, 0), "B": pt("B", 1, 0), "sAB": {"seg": "AB"}}
        t = T.Trace(g)
        with self.assertRaises(ValueError):
            t.step("g.point", [t.g("sAB"), t.g("A"), t.g("B")], "take a point N on AB", result=pt("N", 5e-8, 0))
        self.assertTrue(P.same_place((0, 0), (5e-8, 0)))
        with self.assertRaises(P.OutsideBox):
            T.Trace({"A": pt("A", 0, 0), "Z": pt("Z", 5e-8, 0)})        # given points at one place: outside the box (review 6 M3; note 65 K1 reading (a))

    def test_builder_refuses_a_given_place(self):
        """The builder refuses a tool's point at a given point's place, under a
        new name or the given point's own (review 6 M2; note 61 F3, review 8
        M3); the given M on AB is stated on it (trace review 10 M5)."""
        import trace as T
        g = {"A": pt("A", 0, 0), "B": pt("B", 1, 0), "M": pt("M", 0.5, 0), "sAB": {"seg": "AB"}, "l1": ["line", "AMB"]}
        t = T.Trace(g)
        with self.assertRaises(ValueError):
            t.tool("c.I10", [t.g("A"), t.g("B")], "N", "bisect AB")
        with self.assertRaises(ValueError):
            t.tool("c.I10", [t.g("A"), t.g("B")], "M", "bisect AB: the point of bisection is M")

    def test_meets_at_a_drawn_point(self):
        """Where two lines meet at a point already drawn, the recognition says so
        from the stated datum, and refuses to read it off the figure (review 6
        S1; note 61 F1-F2, review 8 S2)."""
        P_, K, C, D = pt("P", 0, 0), pt("K", 1, 0), pt("C", 1, -1), pt("D", 1, 1)
        self.assertEqual(P.PRODUCTIONS["rec.meets"]["run"]([P_, K, C, D, ["line", "CKD"]]), "at K, between C and D")
        with self.assertRaises(AssertionError):
            P.PRODUCTIONS["rec.meets"]["run"]([P_, K, C, D])
        self.assertIn("at K, between C and D", P.meets_options("P", "K", "C", "D"))
        self.assertNotIn("at K, at C", P.meets_options("P", "K", "C", "D"))

    def test_meeting_beyond_both_is_postulate_five(self):
        """The figure shows a meeting only on one of the two finite straight lines; beyond both, Postulate 5
        concludes it from the interior angles (note 157 R1-R2)."""
        P_, K, C, D = pt("P", 0, 0), pt("K", 1, 0.2), pt("C", 3, 2), pt("D", 3.5, 1.2)
        with self.assertRaises(AssertionError):
            P.PRODUCTIONS["rec.meets"]["run"]([P_, K, C, D])
        E, F, B, G = pt("E", 0, 0), pt("F", 0, 1), pt("B", 1, 0.1), pt("G", 1, 0.8)
        f = P.gt(["R", "R"], [P.ang("B", "E", "F"), P.ang("E", "F", "G")])
        self.assertEqual(P.PRODUCTIONS["post.5"]["run"]([f, B, G, E, F]), "beyond B, beyond G")
        with self.assertRaises(AssertionError):
            # the lines meet on the other side of EF
            P.PRODUCTIONS["post.5"]["run"]([f, pt("B", 1, -0.1), pt("G", 1, 1.2), E, F])

    def test_gesture_bindings(self):
        """A mark's bindings are the unnamed meetings of drawn objects; a point's are the other objects and
        the plane, never other places on its own object (note 147 §4)."""
        a = {"pt": {k: pt(k, x, y) for k, x, y in (("A", 0, 0), ("B", 2, 0), ("C", 0, 2), ("D", 2, 2))},
             "obj": [{"seg": "AD"}, {"seg": "BC"}, {"seg": "AB"}], "fact": []}
        self.assertEqual([tuple(r["at"]) for r in M._mark_bindings(a)], [(1.0, 1.0)])
        rs = M._point_bindings(a, {"pt": "X", "at": [1, 0], "on": [{"seg": "AB"}]})
        self.assertEqual(sorted(json.dumps(r.get("on")) for r in rs),
                         sorted(json.dumps(x) for x in (None, [{"seg": "AD"}], [{"seg": "BC"}])))

    def test_replay_holds_the_builders_refusals(self):
        """The replay reports a second join of a drawn line and a dead produce (review 6 M3)."""
        g = {"A": pt("A", 0, 0), "B": pt("B", 1, 0), "C": pt("C", 0, 1), "sAB": {"seg": "AB"}}
        steps = [{"id": "s1", "rule": "g.join", "inputs": ["given:A", "given:B"], "result": {"seg": "AB"}}]
        self.assertTrue(any("already drawn" in f for f in P.figure_findings(g, steps)))
        steps = [{"id": "s1", "rule": "g.produce", "inputs": ["given:sAB", "given:A", "given:B"], "result": {"ray": ["A", "B"]}}]
        self.assertTrue(any("beyond its end" in f for f in P.figure_findings(g, steps)))

    def test_same_and_equal_bases_separate(self):
        """I.39 is on one base and I.40 on two (review 4 S3)."""
        A, B, C, D = pt("A", 0, 0), pt("B", 1, 0), pt("C", 0.2, 1), pt("D", 0.6, 1)
        f = P.eq([P.tri("A", "B", "C")], [P.tri("A", "B", "D")])
        self.assertEqual(P.PRODUCTIONS["I.39"]["run"]([f, f, A, B, A, B, C, D]), P.par("CD", "AB"))
        with self.assertRaises(AssertionError):
            P.PRODUCTIONS["I.40"]["run"]([f, f, A, B, A, B, C, D])

    def test_port_count_held(self):
        """A production refuses inputs whose count its ports do not take (review 4 M1)."""
        pts = [pt(n, x, y) for n, (x, y) in zip("ABCDE", ((0, 0), (2, 0), (3, 1), (1, 2), (-1, 1)))]
        with self.assertRaises(AssertionError):
            P.PRODUCTIONS["fig.area_split"]["run"](pts + [pts[0], pts[2]])

    def test_builder_refuses_a_drawn_place(self):
        """The step builder refuses a new point at the place of any drawn point,
        an input of the step or not (review 5 S2)."""
        import trace as T
        g = {"A": pt("A", 0, 0), "B": pt("B", 1, 0), "sAB": {"seg": "AB"}}
        t = T.Trace(g)
        t.tool("c.I10", [t.g("A"), t.g("B")], "M", "bisect AB at M")
        with self.assertRaises(ValueError):
            t.tool("c.I10", [t.g("A"), t.g("B")], "N", "bisect AB again")
        with self.assertRaises(ValueError):
            t.step("g.point", [t.g("sAB"), t.g("A"), t.g("B")], "take a point N on AB", result=pt("N", 0.5, 0))

    def test_builder_refuses_a_drawn_line(self):
        """Joining a straight line already drawn is a step a learner does not take (review 5 S1)."""
        import trace as T
        g = {"A": pt("A", 0, 0), "B": pt("B", 1, 0), "C": pt("C", 2, 0), "sAC": {"seg": "AC"}, "l1": ["line", "ABC"]}
        t = T.Trace(g)
        with self.assertRaises(ValueError):
            t.step("g.join", [t.g("A"), t.g("B")], "join AB")

    def test_I11_at_an_end(self):
        """I.11 at an end of its straight line (as in I.46) is a binding (review 5 S3)."""
        A, B = pt("A", 0, 0), pt("B", 1, 0)
        at, facts = P.WANT["c.I11"]([A, A, B], "X")
        self.assertTrue(P.PRODUCTIONS["c.I11"]["check"]([A, A, B], {"pt": "X", "at": list(at), "facts": facts}))

    def test_free_point_on_its_line(self):
        """A construction whose point only names its line accepts any place on
        that line, and only there (note 61 F3)."""
        B, A, C = pt("B", 1, 0), pt("A", 0, 0), pt("C", 0, 1)
        at, facts = P.WANT["c.I9"]([B, A, C], "K")
        far = [3 * at[0], 3 * at[1]]
        self.assertTrue(P.PRODUCTIONS["c.I9"]["check"]([B, A, C], {"pt": "K", "at": far, "facts": facts}))
        self.assertFalse(P.PRODUCTIONS["c.I9"]["check"]([B, A, C], {"pt": "K", "at": [-at[0], -at[1]], "facts": facts}))
        self.assertFalse(P.PRODUCTIONS["c.I9"]["check"]([B, A, C], {"pt": "K", "at": [at[0], at[1] + 0.1], "facts": facts}))

    def test_snaps_to_exact_relations(self):
        """A figure within the angle margin of an exact relation is on it (note 61 F4)."""
        import solve
        iso = {"base": 0.5, "AD_over_AB": 0.3, "turn_deg": 0}
        self.assertEqual(solve._snap_iso(dict(iso, base_angle_deg=45.3))["base_angle_deg"], 45)
        self.assertEqual(solve._snap_iso(dict(iso, base_angle_deg=45.6))["base_angle_deg"], 45.6)
        p = solve._snap_bp({"AB": 0.4, "AD": 0.3, "angle_A_deg": 70, "u": 0.004, "v": 0.003})
        self.assertEqual((p["u"], p["v"]), (0.0, 0.0))
        p = solve._snap_bp({"AB": 0.4, "AD": 0.3, "angle_A_deg": 70, "u": 0.5, "v": 0.502})
        self.assertEqual((p["u"], p["v"], sorted(p["on"])), (0.5, 0.5, ["AEC", "BED"]))
        # the relation is stated with the problem (note 61 F2)
        p = solve._snap_bp({"AB": 0.4, "AD": 0.3, "angle_A_deg": 70, "u": 0.3, "v": 0.302})
        self.assertEqual(p["on"], ["AEC"])
        # a foot within the margin of C is at C (review 8 S1)
        p = solve._snap_iso(dict(iso, base_angle_deg=30, AD_over_AB=2 / 3 + 0.001))
        self.assertAlmostEqual(p["AD_over_AB"], (1 + math.tan(math.radians(30)) ** 2) / 2, places=12)

    def test_one_measure_per_form(self):
        """Three points on one line are measured by the bend at the middle
        point, read on the shorter arm; a right triangle with a short leg is
        near its two near points, not near a line (note 64 J1-J2)."""
        d = math.radians(1)
        A, B, C = (-1, 0), (0, 0), (math.cos(d), math.sin(d))
        self.assertAlmostEqual(P.bend_deg(A, B, C, 1.0), 1.0, places=6)
        self.assertAlmostEqual(P.bend_deg(B, C, A, 1.0), 1.0, places=6)   # whatever the order
        # the legs 1 and 0.01: the measure is the short leg's gap
        self.assertAlmostEqual(P.bend_deg((0, 1), (0, 0), (0.01, 0), 1.0), math.degrees(math.asin(0.01)), places=6)

    def test_snap_moves_in_the_figure(self):
        """A snap moves the point to the foot of its perpendicular, never far
        along the line in a skewed frame (note 64 J4; review 9 S1)."""
        import solve
        p = {"AB": 0.218737, "AD": 0.454008, "angle_A_deg": 3.439218, "turn_deg": 0, "u": 0.656962, "v": 1.973132}
        th = math.radians(p["angle_A_deg"])
        frame = lambda u, v: (u * p["AB"] + v * p["AD"] * math.cos(th), v * p["AD"] * math.sin(th))
        e0 = frame(p["u"], p["v"])
        try:
            q = solve._snap_bp(dict(p))
        except solve.OutsideBox:
            return
        s_ = P.scale_of([p["AB"], p["AD"]])
        self.assertTrue(P.within_margin(P.apart_deg(e0, frame(q["u"], q["v"]), s_)))

    def test_incidence_needs_a_datum(self):
        """A given point on a given line is a stated datum; without it the
        step that reads the incidence is refused (note 61 F2; review 9 S6)."""
        import solve, json
        f = solve.FAMILIES["midpoints_line_parallel"]
        saved = f["hyp"]["lines"]
        # the traced problem's own parameters, from the bank (the sample stage's domain/bank_params.json is
        # outside the skill side's checkout, procedure/tasks.md §4)
        spec = json.loads((HERE.parent / "bank" / "midpoints_line_parallel.json").read_text())
        try:
            f["hyp"]["lines"] = []
            with self.assertRaises(ValueError):
                solve.SOLVERS["midpoints_line_parallel"](dict(spec["params"]))
        finally:
            f["hyp"]["lines"] = saved
        solve.SOLVERS["midpoints_line_parallel"](dict(spec["params"]))

    def test_two_relations_snap_only_to_a_near_meeting(self):
        """Within the margin of two lines whose meeting is farther than the
        margin, or is degenerate, the configuration is outside the box (note 62
        G4, review 8 S4)."""
        import solve
        with self.assertRaises(solve.OutsideBox):
            solve._snap_bp({"AB": 0.4, "AD": 0.4, "angle_A_deg": 3, "u": 0.6, "v": 0.1})
        # the scale is a fifth of the longest given length, PD (note 64 J5):
        # P is 0.4·k·tan 1° from both lines through B, within the margin
        t1, k = math.tan(math.radians(1)), 0.25
        with self.assertRaises(solve.OutsideBox):
            solve._snap_rect({"width": 0.4, "height": 0.4, "u": 1 + k * t1, "v": -k * t1})

    def test_every_hypothesis_used_with_the_right_angle(self):
        """Each case of the perpendiculars' family uses every hypothesis, the
        stated right angle included: nothing is read off the figure (review 7 S2)."""
        import solve
        for th in (30, 45, 60):
            g, out = solve.SOLVERS["isosceles_perpendiculars_sum"]({"base": 0.5, "base_angle_deg": th, "AD_over_AB": 0.3, "turn_deg": 20})
            used = {str(i).split("#")[0] for _, t in out for st in t.steps for i in st["inputs"]}
            for k in g:
                if k.startswith("h"):
                    self.assertIn(f"given:{k}", used, (th, k))

    def test_mark_never_names_a_drawn_point(self):
        """Only a construction names a drawn point once; a mark or a point taken
        under a drawn point's name is refused (review 7 M1)."""
        import trace as T
        g = {"A": pt("A", 0, 0), "B": pt("B", 1, 0), "E": pt("E", 0.5, 0), "sAB": {"seg": "AB"}, "l1": ["line", "AEB"]}
        t = T.Trace(g)
        with self.assertRaises(ValueError):
            t.step("g.point", [t.g("sAB"), t.g("A"), t.g("B")], "take E on AB", result=pt("E", 0.5, 0))

    def test_item_readings_are_the_items(self):
        """The box reads the item's figure: two drawn lines through a point
        within the margin of one straight line are left out unless a snap
        has stated them, whatever a method would draw (note 65 K1; review 10
        S1, S3)."""
        import solve
        p = {"k": 4, "th1": 10, "th2": 100, "th3": 189.2, "th4": 300, "turn_deg": 0}
        for i in range(5, 23):
            p[f"th{i}"] = 0
        q = solve._snap_about(dict(p))
        self.assertEqual(q["on"], ["ABF"])          # the lines at 10° and 189.2° are one
        self.assertEqual(q["th3"], 190)
        g = {"B": pt("B", 0, 0), "A": pt("A", 1, 0), "E": pt("E", -1, 0.01), "sBA": {"seg": "BA"}, "sBE": {"seg": "BE"}}
        self.assertTrue(any(P.within_margin(d) for d, _ in P.item_readings(g)))
        g["l1"] = ["line", "ABE"]
        g["E"] = pt("E", -1, 0)
        self.assertFalse(any(P.within_margin(d) for d, _ in P.item_readings(g)))

    def test_the_items_figure_and_closed_snaps(self):
        """The item's figure holds the points the conclusion names, built from
        the family's declared construction, with the lines it names through
        them; a snapped figure snaps to itself (note 70 L1, L2)."""
        import solve
        fam = FAMS["quad_bisectors_angle"]
        g, _ = solve.SOLVERS["quad_bisectors_angle"]({"Ax": 0.3, "Ay": 0.3, "Bx": 0.7, "By": 0.3,
                                                     "Cx": 0.75, "Cy": 0.7, "Dx": 0.25, "Dy": 0.65})
        sf = P.statement_figure(g, fam)
        self.assertEqual(list(sf["pts"]), ["O"])
        self.assertEqual(sorted(sf["segs"]), [("A", "O"), ("B", "O")])
        p = {"k": 4, "th1": 10, "th2": 100, "th3": 189.2, "th4": 300, "turn_deg": 0}
        for i in range(5, 23):
            p[f"th{i}"] = 0
        q = solve._snap_about(dict(p))
        self.assertEqual(solve._snap_about(dict(q)), q)

    def test_a_reading_through_a_known_line(self):
        """Whether O lies on AB, where the trace holds O on AC, is whether B
        lies on AC: the largest of the two gaps (note 74 Q2). A parallelogram whose centre is near its long sides,
        but whose corners pass the angle stop, is kept, and the stored
        method passes; nothing reads its inside (note 73 P1)."""
        import solve
        a, b, c = (0.0, 0.0), (1.0, 0.0), (2.0, 0.06)
        o = (1.0, 0.03)
        old = dict(P.READING)
        try:
            P.READING.update(scale=1.0, log=[], known=({"A": a, "B": b, "C": c, "O": o}, [{"A", "O", "C"}, {"A", "B"}]))
            P.collinear(a, b, o, ask=2)
            (_, d, _), = P.READING["log"]
        finally:
            P.READING.clear(); P.READING.update(old)
        # B's gap from the held line AOC, never a bend over its named extent
        self.assertAlmostEqual(d, max(P.off_line_deg(o, a, b, 1.0), P.off_line_deg(b, a, c, 1.0)))
        # a held line through a pair within the margin of one place, and
        # nothing else, fixes no line: the reading is the pair's distance,
        # whichever point it asks about; a held line that also holds a point
        # apart is seen, and the gap from it is read (note 83 R5)
        x = (0.005, 0.0)
        z = (math.cos(math.radians(20)), math.sin(math.radians(20)))
        for held, near in (([{"A", "X"}], True), ([{"A", "B", "X"}], False)):
            try:
                P.READING.update(scale=1.0, log=[], known=({"A": a, "B": b, "X": x, "Z": z}, held))
                P.collinear(x, a, z, ask=2)
                (_, d2, _), = P.READING["log"]
            finally:
                P.READING.clear(); P.READING.update(old)
            self.assertEqual(P.within_margin(d2), near, (held, d2))
        self.assertFalse(hasattr(P, "area_regions"))
        # Angles at least 2 degrees: a named figure whose centre the methods construct is read at half
        # the bend (decision 2026-11-27), so the earlier 1.56 and 1.77 degree pins now fall outside the box.
        for p in ({"AB": 0.221, "AD": 0.5204, "angle_A_deg": 2.2, "turn_deg": 270, "u": 1.9, "v": 0.0, "on": ["ABE"]},
                  {"AB": 0.29263, "AD": 0.59098, "turn_deg": 173.05226, "angle_A_deg": 2.2, "u": -0.91478, "v": 0.53699}):
            solve.SOLVERS["bisect_parallelogram_from_point"](dict(p))

    def test_a_placement_is_checked_by_position(self):
        """The check places a constructed point by its distance from where
        the family declares it, as for a midpoint, so that coordinates
        rounded near a corner are not refused (note 56; decisions,
        trace review 11 applied)."""
        m = {"D": (0.483135983, 0.485360606), "A": (0.57253811, 0.555150518), "B": (0.519401685, 0.516056126),
             "C": (0.44154174, 0.456495832), "O": (0.519965978, 0.515303986)}
        self.assertTrue(P._where("bisectors_meet", ["O", "D", "A", "B", "A", "B", "C"], m))

    def test_one_move_measure(self):
        """A snap's move is measured on the points after the best similarity,
        whatever the relation: a whole-figure turn or scaling is no move, and
        a right-angle snap that jumps the apex is refused (note 65 K2; review
        10 S2)."""
        import solve
        a = {"A": (0, 0), "B": (1, 0), "C": (0.5, 0.5)}
        b = {k: (2 * x - y + 3, x + 2 * y) for k, (x, y) in a.items()}
        self.assertAlmostEqual(P.snap_move(a, b, 1.0)[0], 0.0, places=6)
        p = {"base": 0.8, "base_angle_deg": 45.49, "AD_over_AB": 0.2, "turn_deg": 0}
        with self.assertRaises(solve.OutsideBox):
            solve.SOLVERS["isosceles_perpendiculars_sum"](dict(p))

    def test_point_on_line_reads_the_gap(self):
        """Whether one point lies on the line of two others is measured by
        that point's gap, not by the bend at a short arm (note 64 J2; review
        10 M1)."""
        log = []
        P.READING.update(log=log, scale=1.0)
        try:
            P.on_ray((2.0, 0.05), (0, 0), (0.1, 0))
        finally:
            P.READING.update(log=None, scale=None)
        off = [d for k, d, _ in log if k == "off a line"]
        self.assertAlmostEqual(off[0], math.degrees(math.asin(0.05)), places=6)


    def test_every_collinear_call_names_its_question(self):
        """Every reading of three points on one line says which point it
        asks about (a point on a line, by its gap), except the triangle
        test, which asks whether the three make a triangle (by the bend)
        (note 64 J2; trace review 12 M3)."""
        import re
        src = (HERE.parent / "productions.py").read_text()
        calls = [(src.count("\n", 0, m.start()) + 1, m.group(0)) for m in re.finditer(r"(?<!def )collinear\([^\n]*", src)]
        bare = [(n, c) for n, c in calls if "ask=" not in c]
        self.assertEqual([c for n, c in bare], ["collinear(p, q, r)"])
        self.assertIn("def triangle(", src.split("\n")[bare[0][0] - 4] + src.split("\n")[bare[0][0] - 3])

    def test_port_sorts_are_what_the_runs_take(self):
        """A port's sort is the set of carriers its run accepts: a drawn
        object by its kind, a line's point and pairs of ends, a fact port by
        the kind it reads (note 69 §5; trace review 12 M4)."""
        sys.path.insert(0, str(HERE.parents[3] / "procedure"))
        import construct
        pt = lambda n: {"pt": n, "at": [0, 0]}
        seg, ray, circ = {"seg": "AB"}, {"ray": ["A", "B"]}, {"circle": ["A", "B"]}
        self.assertTrue(construct.fits(P, "g.produce", [seg, pt("A"), pt("B")]))
        self.assertFalse(construct.fits(P, "g.produce", [circ, pt("A"), pt("B")]))
        self.assertTrue(construct.fits(P, "def.circle", [circ, pt("A"), pt("B"), pt("C")]))
        self.assertFalse(construct.fits(P, "def.circle", [ray, pt("A"), pt("B"), pt("C")]))
        self.assertFalse(construct.fits(P, "c.I3", [seg] + [pt(c) for c in "ABCD"]))
        line = ["line", "ABC"]
        self.assertTrue(construct.fits(P, "rec.on_line", [pt(c) for c in "XAB"] + [line]))
        self.assertTrue(construct.fits(P, "rec.on_line", [pt(c) for c in "XABCD"]))
        self.assertFalse(construct.fits(P, "rec.on_line", [pt(c) for c in "XABC"]))
        both = ["and", line, ["line", "ABD"]]
        self.assertFalse(construct.fits(P, "rec.meets", [pt(c) for c in "PKCD"] + [both]))
        self.assertTrue(construct.fits(P, "rec.meets", [pt(c) for c in "PKCD"] + [line]))

    def test_a_declared_edge_passes_the_box(self):
        # A θ on its declared range's edge meets the stated bound exactly; the
        # stored figure, rounded to 9 places, must not be left out for it
        # (note 106 §10.2, row edge_rounding). Off the bound by more than the
        # rounding error, the figure is still left out.
        import random
        import sweep
        for edge in (0.2, 0.8):
            random.seed(1)
            for _ in range(100):
                p = {"side": random.uniform(0.2, 0.5), "turn_deg": random.uniform(0, 360),
                     "BE_over_side": edge, "mirror": random.random() < 0.5}
                self.assertEqual(sweep.run("square_secant_exceeds_diagonal", p), "pass", p)
        fam = {"bounds": [{"ratio": ["BE", "AB"], "range": [0.2, 5]}]}
        g = {"A": pt("A", 0, 0), "B": pt("B", 1, 0), "E": pt("E", 1, 0.19999)}
        (ok, _, v), = P.stated_bounds(g, fam)
        self.assertFalse(ok, v)
        g["E"] = pt("E", 1, 0.199999998)   # 2e-9 under: past the old 1e-9 slack, within rounding
        (ok, _, v), = P.stated_bounds(g, fam)
        self.assertTrue(ok, v)


if __name__ == "__main__":
    unittest.main()
