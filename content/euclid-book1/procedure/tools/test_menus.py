"""Tests of the menu search (note 54 C1-C3, note 57 R1-R3).

    python3 -m unittest content/euclid-book1/procedure/tools/test_menus.py
"""
import copy
import json
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import menus as M  # noqa: E402

P = M.P
BANK = HERE.parent / "bank"
FAMS = {f["id"]: f for f in json.loads((HERE.parent / "domain" / "families.json").read_text())}


def problem(pid):
    q = json.loads((BANK / f"{pid}.json").read_text())
    return q, M.palette_of(FAMS[q["family"]])


def first(steps, rule):
    return next(st for st in steps if st["rule"] == rule)


class Menus(unittest.TestCase):
    def test_listed_results_are_rivals(self):
        """A production whose results are listed, not run (ax.subst), is found."""
        q, pal = problem("cop1888_10b")
        steps = copy.deepcopy(q["traces"][0]["steps"])
        M.menus_for_trace(steps, q["givens"], pal)
        st = next(s for s in steps if s["rule"] == "I.32.sum" and s["id"] != steps[0]["id"])
        self.assertIn("ax.subst", st["pick"]["menu"])
        self.assertNotIn("complete", st["pick"])

    def test_scoped_step_ids(self):
        """A supposition's step ids do not take the outer trace's uses."""
        q, pal = problem("cop1889_2")
        steps = copy.deepcopy(q["traces"][0]["steps"])
        M.menus_for_trace(steps, q["givens"], pal)
        sup = next(s for s in steps if s.get("kind") == "suppose")
        i4 = first(sup["expansion"], "I.4")
        self.assertEqual(i4["pick"]["goal"], "=:t")

    def test_unsearchable_is_incomplete(self):
        """A palette production the search cannot evaluate marks the menu incomplete."""
        q, pal = problem("cop1888_10b")
        P.PRODUCTIONS["test.opaque"] = {"role": "infer", "check": lambda v, r: True}
        try:
            steps = copy.deepcopy(q["traces"][0]["steps"])
            M.menus_for_trace(steps, q["givens"], pal | {"test.opaque"})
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


if __name__ == "__main__":
    unittest.main()
