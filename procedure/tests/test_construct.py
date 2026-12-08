"""The constructions of procedure/construct.py: each refuses what its rule forbids and produces what
its rule determines. Run: python3 -m unittest discover procedure/tests"""
import itertools
import random, json, pathlib, shutil, sys, tempfile, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import construct  # noqa: E402
from construct import ConstructionError  # noqa: E402
from check import Checker  # noqa: E402


class P:
    PRODUCTIONS = {"x": {"role": "execute"}, "y": {"role": "execute"}, "c1": {"role": "choose"}, "c2": {"role": "choose"},
                   "b": {"role": "execute", "gesture": "tap", "base": "tapping"}}
    BASE = {"b"}


class Split(unittest.TestCase):
    rows = {"q1/m": ["x", "c1", "c2"], "q2/m": ["y", "c1", "c2"]}

    def test_singletons_named_by_step_type(self):
        self.assertEqual(construct.split(self.rows, P)["atoms"],
                         {s: {"steps": [s]} for s in ["c1", "c2", "x", "y"]})

    def test_merge_needs_certificate(self):
        with self.assertRaisesRegex(ConstructionError, "stopping certificate"):
            construct.split(self.rows, P, [{"id": "C", "steps": ["c1", "c2"]}])

    def test_merge_with_certificate(self):
        a = construct.split(self.rows, P, [{"id": "C", "steps": ["c1", "c2"], "certificate": "no item poses one without the other"}])["atoms"]
        self.assertEqual(a["C"]["steps"], ["c1", "c2"])

    def test_merge_of_executions_refused(self):
        with self.assertRaisesRegex(ConstructionError, "§7.17 item 2"):
            construct.split({"q/m": ["x", "y"]}, P, [{"id": "X", "steps": ["x", "y"], "certificate": "c"}])

    def test_merge_needs_choose_or_scope_roles(self):
        # procedure-p review 1 F4: §7.17 item 2 merges only choices and scopes; an unknown role is refused
        Q = type("Q", (), {"PRODUCTIONS": {"c1": {"role": "choose"}, "z": {}}, "BASE": set()})
        with self.assertRaisesRegex(ConstructionError, "not choose or scope"):
            construct.split({"q/m": ["c1", "z"]}, Q, [{"id": "C", "steps": ["c1", "z"], "certificate": "c"}])

    def test_merge_of_separated_types_refused(self):
        with self.assertRaisesRegex(ConstructionError, "already separates"):
            construct.split({"q1/m": ["c1"], "q2/m": ["c1", "c2"]}, P, [{"id": "C", "steps": ["c1", "c2"], "certificate": "c"}])


class Lines(unittest.TestCase):
    def test_choice_named_by_option(self):
        # a choice is named by what is decided and the option picked (P naming rule 3)
        s = {"rule": "c1", "kind": "decision", "result": "carry", "options": ["carry", "no carry"]}
        self.assertEqual(construct.line_units(s, P), ["c1=carry"])

    def test_pick_and_its_step_are_one(self):
        # a line that picks a rival result and uses it is one step, not the pick and the rule apart
        s = {"rule": "x", "pick": {"goal": "g", "menu": ["x", "y"]}}
        self.assertEqual(construct.line_units(s, P), ["pick:g:x"])

    def test_quirk_left_out(self):
        class Q(P):
            ONE_PROBLEM = {"y": {"quirk": "one problem's figure"}}
        self.assertEqual(construct.step_types([{"rule": "x"}, {"rule": "y"}], Q), ["x"])

    def test_sentence(self):
        self.assertTrue(construct.holds_sentence({"s": ["Ann has three apples"]}))
        self.assertFalse(construct.holds_sentence({"n": 3, "u": "cm", "w": "meters"}))


class Anchors(unittest.TestCase):
    def test_sampled_rows_place_but_written_problems_anchor(self):
        # note 147 C5: a sampled row that isolates an atom places it; the anchor is the problem written for its step
        rows = {"q1/m": ["x"], "q2/m": ["x", "y", "c1"]}
        aof = {s: s for s in ["x", "y", "c1"]}
        asked = []
        an = construct.anchor_order(rows, aof, lambda a, row, t: asked.append((a, row)) or {"id": f"anchor-{a}", "traces": [{"steps": [{"rule": t}]}]}, P)
        self.assertEqual(an["order"][0], "x")
        self.assertEqual(an["anchors"]["x"], "anchor-x")
        self.assertEqual(asked, [("x", "q1/m"), ("y", "q2/m"), ("c1", "q2/m")])   # q2 isolates c1 once y is placed
        self.assertEqual(an["anchors"]["c1"], "anchor-c1")
        # every atom's anchor has only earlier atoms besides it
        pos = {a: i for i, a in enumerate(an["order"])}
        for a, q in an["anchors"].items():
            if q.startswith("anchor-"):
                continue
            atoms = set(rows[q + "/m"])
            self.assertTrue(all(pos[b] < pos[a] for b in atoms - {a}))


def _dec(**kw):
    return {"role": "choose", "run": lambda v: "carry" if v[0] >= 10 else "no carry",
            "in_bounds": lambda v: 0 <= v[0] <= 18, **kw}


class Decisions(unittest.TestCase):
    """Note 77 (decision 2026-11-26 'A computed decision is one unit, keyed by its feature')."""

    def test_run_and_picks_refused(self):
        with self.assertRaisesRegex(ConstructionError, "has a run and picks"):
            construct.decision_declarations({"d": _dec(picks="carry")})
        construct.decision_declarations({"d": _dec(), "m": {"role": "choose", "picks": "add first"}})   # a method choice keeps picks

    def test_bad_domain_refused(self):
        for dom, why in (([[30]], "outside its in_bounds"), ([], "non-empty list"), ([5], "non-empty list")):
            with self.assertRaisesRegex(ConstructionError, why):
                construct.decision_declarations({"d": _dec(domain=dom)})
        with self.assertRaisesRegex(ConstructionError, "run fails"):
            construct.decision_declarations({"d": {"role": "choose", "run": lambda v: 1 // v[0], "domain": [[0]]}})
        with self.assertRaisesRegex(ConstructionError, "only a production with a run"):
            construct.decision_declarations({"x": {"role": "execute", "domain": [[1]]}})

    def bank(self, *cols):
        return [{"id": f"q{i}", "givens": {"a": c}, "traces": [{"method": "m", "steps": [
            {"id": "s1", "rule": "d", "kind": "decision", "inputs": ["given:a"], "result": "carry" if c >= 10 else "no carry"}]}]}
            for i, c in enumerate(cols)]

    def anchors(self, prod, cols, support=None, bound=1.0):
        Q = type("Q", (), {"PRODUCTIONS": {"d": prod, "x": {"role": "execute"}}, "BASE": set()})
        rows = {f"q{i}/m": ["d"] for i in range(len(cols))}
        asked = []
        def write(a, row, t):
            asked.append(a)
            return {"id": f"anchor-{a}", "traces": [{"steps": [{"rule": t}]}]}
        an = construct.anchor_order(rows, {"d": "d"}, write, Q, inputs=construct.decision_inputs(self.bank(*cols), Q), support=support, bound=bound)
        return an, asked

    def test_one_outcome_sample_does_not_anchor_a_decision(self):
        # rule 3 step 2: the bank shows both outcomes, no support is computed, so the anchor is written over Θ
        an, asked = self.anchors(_dec(), [12, 3])
        self.assertEqual(asked, ["d"])
        self.assertEqual(an["problems"][0]["theta"], [[12], [3]])

    def test_declared_domain_joins_theta_and_must_cover_the_bank(self):
        an, _ = self.anchors(_dec(domain=[[0], [10], [12]]), [12])
        self.assertEqual(an["problems"][0]["theta"], [[12], [0], [10]])
        with self.assertRaisesRegex(ConstructionError, "omits outcomes the bank shows"):
            self.anchors(_dec(domain=[[0], [1]]), [12])
        # procedure-p review 5 F1: a domain that with the bank still gives one outcome cannot make a separating anchor
        with self.assertRaisesRegex(ConstructionError, "one outcome only"):
            self.anchors(_dec(domain=[[13], [14]]), [12])




    def test_sampled_row_anchors_when_its_support_separates(self):
        an, asked = self.anchors(_dec(), [12, 3], support=lambda a, row, placed: ["carry", "no carry"])
        self.assertEqual((an["anchors"], asked), ({"d": "anchor-d"}, ["d"]))
        an, asked = self.anchors(_dec(), [12, 3], support=lambda a, row, placed: ["carry"])
        self.assertEqual(asked, ["d"])

    def test_stored_theta_must_be_the_constructed_one(self):
        Q = type("Q", (), {"PRODUCTIONS": {"d": _dec()}, "BASE": set()})
        with self.assertRaisesRegex(ConstructionError, "theta that is not"):
            construct.anchor_order({"q0/m": ["d"], "q1/m": ["d"]}, {"d": "d"},
                                   lambda a, r, t: {"id": "w", "theta": [[3]], "traces": [{"steps": [{"rule": t}]}]}, Q,
                                   inputs=construct.decision_inputs(self.bank(12, 3), Q))

    def test_decision_without_inputs_refused(self):
        Q = type("Q", (), {"PRODUCTIONS": {"d": _dec()}, "BASE": set()})
        with self.assertRaisesRegex(ConstructionError, "needs the bank's inputs"):
            construct.anchor_order({"q0/m": ["d"]}, {"d": "d"}, lambda *a: None, Q)


class JointSelection(unittest.TestCase):
    def test_feasible_on_the_declared_law_ranked_on_e(self):
        # note 78: a check that accepts every value of R_T ranks at e = 0 but stays feasible by rule 8
        ct = {"cnt.choose": [{"mode": "drag", "template": "board", "e": 0, "e_declared": 0.999956, "carrier": "board:cnt.choose"}]}
        best = construct.joint_best(ct, {"f": [{"id": "L"}]}, ["cnt.choose"], ["f"])
        self.assertEqual(best[1]["cnt.choose"]["template"], "board")
        ct["cnt.choose"][0]["e_declared"] = 0
        self.assertIsNone(construct.joint_best(ct, {"f": [{"id": "L"}]}, ["cnt.choose"], ["f"]))

    def test_fewest_carriers_breaks_the_remaining_tie(self):
        # note 81 §3: the tray is in the build anyway, so the ones digit joining it adds no carrier
        drag = lambda t, k: {"mode": "drag", "template": t, "e": 0.9, "carrier": k}
        ct = {"pv.zero": [drag("tray", "tray")], "pv.ones": [drag("board", "board:pv.ones"), drag("tray", "tray")],
              "pv.tens": [drag("board", "board:pv.tens")]}
        best = construct.joint_best(ct, {"f": [{"id": "L"}]}, sorted(ct), ["f"])
        self.assertEqual({r: c["template"] for r, c in best[1].items()}, {"pv.zero": "tray", "pv.ones": "tray", "pv.tens": "board"})
        self.assertEqual(best[0], construct.brute_best(ct, {"f": [{"id": "L"}]}, sorted(ct), ["f"])[0])

    def test_null_carrier_counts_none(self):
        # note 81 §3: a drop onto the item's own objects is no interface rule
        drag = lambda t, k: {"mode": "drag", "template": t, "e": 0.9, "carrier": k}
        ct = {"a": [drag("board", "board:a"), drag("card-drop", None)], "b": [drag("board", "board:b")]}
        best = construct.joint_best(ct, {"f": [{"id": "L"}]}, ["a", "b"], ["f"])
        self.assertEqual(best[1]["a"]["template"], "card-drop")
        self.assertEqual(best[0][0][-1], 1)

    def test_candidate_without_carrier_refused(self):
        with self.assertRaisesRegex(ConstructionError, "without a 'carrier'"):
            construct.joint_best({"r": [{"mode": "drag", "template": "f", "e": 1}]}, {"f": [{"id": "L"}]}, ["r"], ["f"])


class Signature(unittest.TestCase):
    def test_declared_base_must_match_the_base_reasons(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        try:
            (tmp / "productions.py").write_text('PRODUCTIONS = {"a": dict(role="execute", base="r"), "b": dict(role="execute")}\nBASE = {"a", "b"}\n')
            with self.assertRaisesRegex(ConstructionError, "BASE is read from"):
                construct.signature(tmp)
            (tmp / "productions.py").write_text('PRODUCTIONS = {"a": dict(role="execute", base="r"), "b": dict(role="execute")}\n')
            self.assertEqual(construct.signature(tmp).BASE, {"a"})
        finally:
            shutil.rmtree(tmp)






class FreeCommits(unittest.TestCase):
    """note 91 rule 1: e is the least over the required commits; a type with none (every commit free) has
    e null, listed free commits, and never limits the build."""
    def test_feasibility_and_ranking(self):
        free = {"mode": "drag", "template": "a", "e": None, "free_commits": ["p:0:s1"], "carrier": None}
        self.assertTrue(construct._feasible(free))
        self.assertEqual(construct._e(free), float("inf"))
        with self.assertRaises(ConstructionError):
            construct._feasible({"mode": "drag", "template": "a", "e": None, "carrier": None})
        tys, lays = construct.select({"types": {"r": [free, {"mode": "drag", "template": "b", "e": 0.5, "carrier": None}]},
                                      "layouts": {"f": [{"id": "L"}]}}, ["r"], ["f"])
        self.assertEqual(tys["r"], {"mode": "drag", "template": "a", "min_evidence": None, "free_commits": ["p:0:s1"]})


class Reproduction(unittest.TestCase):
    """check.py reproduces the constructions on the stored sources. Since the project lead's 2026-12-01 choice
    ("Allow single-step problems for every skill, relaxing the anchor check"), a written anchor where a
    sampled problem already anchors the atom is allowed, so every DAG node has a single-step item."""
    def test_written_anchor_where_not_missing_is_allowed(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        try:
            shutil.copytree(HERE / "fixture", tmp / "s")
            p = tmp / "s" / "procedure"
            q = json.loads((p / "bank" / "p3.json").read_text())
            q.update(id="anchor-x", written_anchor="u.write_ones")
            (p / "bank" / "anchor-x.json").write_text(json.dumps(q))
            e = Checker(tmp / "s").run()
            self.assertFalse(any("write anchors only where missing" in x or "but a sampled problem anchors it" in x for x in e), e)
        finally:
            shutil.rmtree(tmp)


class Ports(unittest.TestCase):
    """note 69 §5: the sort of carrier each input port takes, declared as data."""
    class S:
        SORTS = {"pt": lambda x: isinstance(x, str), "fact": lambda x: isinstance(x, tuple), "n": lambda x: isinstance(x, int)}
        REFINE = {"fact": lambda x: x[0]}
        PRODUCTIONS = {
            "two": {"role": "execute", "arity": 2, "ports": [["n", "n"]]},
            "par": {"role": "infer", "arity": None, "ports": [["fact:par|pg", "pt{1,None}"]]},
            "facts": {"role": "infer", "arity": None, "ports": [["pt", "fact*"]]},
            "ex": {"role": "infer", "arity": None, "extras": 1, "ports": [["fact"]]},
            "alt": {"role": "infer", "arity": None, "ports": [["n"], ["pt", "pt"]]},
        }

    def test_table_is_data(self):
        t = construct.port_table(self.S)
        self.assertEqual(t["sorts"], ["fact", "n", "pt"])
        self.assertEqual(t["productions"]["par"], {"ports": [["fact:par|pg", "pt{1,None}"]], "extras": None})
        json.dumps(t)

    def test_fits(self):
        f = lambda r, v: construct.fits(self.S, r, v)
        self.assertTrue(f("two", [1, 2]))
        self.assertFalse(f("two", [1, "A"]))
        self.assertFalse(f("two", [1]))
        self.assertTrue(f("par", [("pg",), "A", "B"]))
        self.assertFalse(f("par", [("sq",), "A"]))
        self.assertFalse(f("par", [("par",)]))
        self.assertTrue(f("facts", ["A", ("x",), ("y",)]))
        self.assertFalse(f("facts", ["A"]))
        self.assertTrue(f("ex", [("x",), "anything", 3]))
        self.assertTrue(f("alt", [3]) and f("alt", ["A", "B"]))
        self.assertFalse(f("alt", [3, 4]))

    def refuses(self, prods, needle, require_all=True):
        S = type("S", (), {"SORTS": self.S.SORTS, "REFINE": {}, "PRODUCTIONS": prods})
        with self.assertRaises(ConstructionError) as c:
            construct.port_table(S, require_all)
        self.assertIn(needle, str(c.exception))

    def test_refusals(self):
        self.refuses({"a": {"arity": 1}}, "'a' declares no ports")
        self.refuses({"a": {"arity": 2, "ports": [["n"]]}}, "has arity 2")
        self.refuses({"a": {"ports": [["n*", "n"]]}}, "before its last port")
        self.refuses({"a": {"ports": [["q"]]}}, "'q' is not in SORTS")
        self.refuses({"a": {"ports": [["fact:par"]]}}, "has no REFINE")
        self.refuses({"a": {"ports": [["n{3,1}"]]}}, "at most fewer")
        self.refuses({"a": {"ports": []}}, "non-empty list")
        S = type("S", (), {"SORTS": self.S.SORTS, "PRODUCTIONS": {"a": {"arity": 1}}})
        self.assertEqual(construct.port_table(S, require_all=False)["productions"], {})


class JointBestEmpty(unittest.TestCase):
    def test_no_rules(self):
        # procedure-p review 1 F4: no step types is a build with layouts only, not a ValueError
        best = construct.joint_best({}, {"f": [{"id": "L1", "cert_cost": 2}, {"id": "L2", "cert_cost": 1}]}, [], ["f"])
        self.assertEqual(best[2]["f"]["id"], "L1")          # a layout is only checked; the least id is taken
        self.assertEqual(best, construct.brute_best({}, {"f": [{"id": "L1", "cert_cost": 2}, {"id": "L2", "cert_cost": 1}]}, [], ["f"]))


if __name__ == "__main__":
    unittest.main()
