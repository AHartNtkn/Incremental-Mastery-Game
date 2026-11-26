"""The constructions of procedure/construct.py: each refuses what its rule forbids and produces what
its rule determines. Run: python3 -m unittest discover procedure/tests"""
import itertools, json, pathlib, shutil, sys, tempfile, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import construct  # noqa: E402
from construct import ConstructionError  # noqa: E402
from check import Checker  # noqa: E402


class P:
    PRODUCTIONS = {"x": {"role": "execute"}, "y": {"role": "execute"}, "c1": {"role": "choose"}, "c2": {"role": "choose"},
                   "b": {"role": "execute", "gesture": "tap"}}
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

    def test_merge_of_separated_types_refused(self):
        with self.assertRaisesRegex(ConstructionError, "already separates"):
            construct.split({"q1/m": ["c1"], "q2/m": ["c1", "c2"]}, P, [{"id": "C", "steps": ["c1", "c2"], "certificate": "c"}])


class Anchors(unittest.TestCase):
    def test_sampled_first_then_written_where_missing(self):
        rows = {"q1/m": ["x"], "q2/m": ["x", "y", "c1"]}
        aof = {s: s for s in ["x", "y", "c1"]}
        asked = []
        an = construct.anchor_order(rows, aof, lambda a, row, t: asked.append((a, row)) or {"id": f"anchor-{a}", "traces": [{"steps": [{"rule": t}]}]}, P)
        self.assertEqual(an["order"][0], "x")
        self.assertEqual(an["anchors"]["x"], "q1")
        self.assertEqual(asked, [("y", "q2/m")])      # one written; then q2 isolates c1
        self.assertEqual(an["anchors"]["c1"], "q2")
        # every atom's anchor has only earlier atoms besides it
        pos = {a: i for i, a in enumerate(an["order"])}
        for a, q in an["anchors"].items():
            if q.startswith("anchor-"):
                continue
            atoms = set(rows[q + "/m"])
            self.assertTrue(all(pos[b] < pos[a] for b in atoms - {a}))


class Signature(unittest.TestCase):
    def test_declared_base_must_be_the_derived_one(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        try:
            (tmp / "productions.py").write_text('PRODUCTIONS = {"a": dict(role="execute", gesture="g"), "b": dict(role="execute")}\nBASE = {"a", "b"}\n')
            with self.assertRaisesRegex(ConstructionError, "BASE is derived"):
                construct.signature(tmp)
            (tmp / "productions.py").write_text('PRODUCTIONS = {"a": dict(role="execute", gesture="g"), "b": dict(role="execute")}\n')
            self.assertEqual(construct.signature(tmp).BASE, {"a"})
        finally:
            shutil.rmtree(tmp)


class Supports(unittest.TestCase):
    fam = {"id": "f", "params": {"a": {"range": [1, 9]}, "b": {"values": [2, 3, 5, 7]}}}

    def test_enumeration_is_the_declared_set(self):
        th = construct.enumerated_support(self.fam)
        self.assertEqual(len(th), 9 * 4)
        self.assertEqual(len(construct.enumerated_support(self.fam, [{"a": 1, "b": 2}])), 35)

    def test_cells_partition_and_cover(self):
        cells = construct.cells_from_cuts(self.fam, {"a": [4, 8], "b": [5]})
        self.assertEqual(len(cells), 6)
        dom = construct.param_domain(self.fam)
        for t in itertools.product(dom["a"], dom["b"]):
            inside = [c for c in cells if c["box"]["a"][0] <= t[0] <= c["box"]["a"][1] and c["box"]["b"][0] <= t[1] <= c["box"]["b"][1]]
            self.assertEqual(len(inside), 1, t)
        for c in cells:
            r = c["representative"]
            self.assertTrue(all(c["box"][k][0] <= r[k] <= c["box"][k][1] for k in r))

    def test_bad_cut_refused(self):
        with self.assertRaises(ConstructionError):
            construct.cells_from_cuts(self.fam, {"b": [4]})


class Reproduction(unittest.TestCase):
    """check.py reproduces the constructions on the stored sources: a written anchor where a
    sampled problem already anchors the atom is caught."""
    def test_written_anchor_where_not_missing(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        try:
            shutil.copytree(HERE / "fixture", tmp / "s")
            p = tmp / "s" / "procedure"
            q = json.loads((p / "bank" / "p3.json").read_text())
            q.update(id="anchor-x", written_anchor="u.write_ones")
            (p / "bank" / "anchor-x.json").write_text(json.dumps(q))
            e = Checker(tmp / "s").run()
            self.assertTrue(any("write anchors only where missing" in x for x in e), e)
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
