"""Each planted violation must make the procedure check fail. Run: python3 -m unittest discover procedure/tests"""
import json, pathlib, shutil, sys, tempfile, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from check import Checker  # noqa: E402


class PlantedViolations(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        shutil.copytree(HERE / "fixture", self.tmp / "s")
        self.p = self.tmp / "s" / "procedure"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def errs(self):
        return Checker(self.tmp / "s").run()

    def edit(self, rel, fn):
        f = self.p / rel
        d = json.loads(f.read_text())
        fn(d)
        f.write_text(json.dumps(d))

    def assertFails(self, needle):
        e = self.errs()
        self.assertTrue(any(needle in x for x in e), f"expected a finding containing {needle!r}, got {e}")

    def test_fixture_passes(self):
        self.assertEqual(self.errs(), [])

    def test_no_procedure_dir(self):
        shutil.rmtree(self.p)
        self.assertFails("not produced by procedure P")

    def test_no_domain(self):
        (self.p / "domain" / "families.json").unlink()
        self.assertFails("note 39 S4")

    def test_answer_only_step(self):
        # "Write 42.": a step whose rule is the answer, not a production over stated inputs
        self.edit("bank/p1.json", lambda d: d["traces"][0].update(steps=[
            {"id": "s1", "rule": "answer", "inputs": [], "result": 42, "reason": "write 42"}]))
        self.assertFails("not a registered production")

    def test_wrong_result(self):
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][1].update(result=3))
        self.assertFails("does not follow from its inputs")

    def test_missing_reason(self):
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][1].pop("reason"))
        self.assertFails("has no 'reason'")

    def prod_edit(self, old, new):
        f = self.p / "productions.py"
        src = f.read_text()
        assert old in src
        f.write_text(src.replace(old, new))

    def test_base_without_gesture(self):
        self.prod_edit(', gesture="drop_sum_tile3"', "")
        self.assertFails("names no interface gesture")

    def test_gesture_not_base(self):
        self.prod_edit('"u.carry": dict(role="execute", arity=1, run=lambda v: v[0] // 10)', '"u.carry": dict(role="execute", arity=1, run=lambda v: v[0] // 10, gesture="g")')
        self.assertFails("but is not in BASE")

    def test_out_of_bounds_base(self):
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][0].update(inputs=["given:a1", "step:s9"]))
        self.assertFails("is not a given, an earlier step")

    def test_unit_from_names(self):
        # a unit declared from a topic name, used by no trace
        self.edit("split.json", lambda d: d["atoms"].update({"A.place_value": {"steps": ["topic.place_value"]}}))
        self.assertFails("which no stored trace uses")

    def test_step_type_without_atom(self):
        self.edit("split.json", lambda d: d["atoms"].pop("A.carry"))
        self.assertFails("is in no atom")

    def test_merge_of_executions(self):
        def f(d):
            d["atoms"].pop("A.carry")
            d["atoms"]["A.ones"]["steps"].append("u.carry")
            d["atoms"]["A.ones"]["certificate"] = "searched"
        self.edit("split.json", f)
        self.assertFails("§7.15 item 9")

    def test_bad_anchor(self):
        self.edit("anchors.json", lambda d: d["anchors"].update({"A.ones": "p1"}))
        self.assertFails("is not an anchor")

    def test_dag_unit_not_an_atom(self):
        (self.tmp / "s" / "dag.json").write_text(json.dumps({"nodes": [{"id": "n", "newUnit": "geo.perim", "components": ["geo.perim"]}]}))
        self.assertFails("not an atom produced by P")

    def test_decision_needs_options(self):
        self.edit("bank/p3.json", lambda d: d["traces"][0]["steps"][1].update(kind="decision"))
        self.assertFails("decision without")


if __name__ == "__main__":
    unittest.main()
