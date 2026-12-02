"""The DAG by containment (note 67 §3): calls by contract, union-over-items edges, reduction,
one new unit, availability, mutual containment as one task, provisional marks, minutes."""
import pathlib, sys, types, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import dag  # noqa: E402

P = types.SimpleNamespace(BASE={"ans"}, PRODUCTIONS={"a": {"role": "execute"}, "b": {"role": "execute"}, "c": {"role": "choose"},
                                                    "d": {"role": "execute"}, "e": {"role": "execute"}})
SPLIT = {"atoms": {k: {"steps": [k]} for k in "abcde"}}


def st(sig, rule, ins, kind="op", after=()):
    return {"sig": sig, "rule": rule, "kind": kind, "inputs": ins, "deps": [i[8:] for i in ins if i.startswith("product:")],
            "after": list(after), "options": 2 if kind == "decision" else 0, "mode": "entry", "template": "t"}


def item(fam, *methods):
    return {"family": fam, "layout_id": "L", "prompt_sentences": 1, "cap": {"kept": 2, "refused_per_site": 0, "undo": {"lesson": 0, "guide": 0, "test": 0}, "kept_at_commit": {"lesson": True, "guide": True, "test": True}, "done_after_act": True}, "budget": 2, "feedback": {"lesson": "No."},
            "methods": [{"method": f"m{k}", "steps": m} for k, m in enumerate(methods)], "script": []}


A = [st("a1", "a", ["given:x"]), st("s", "ans", ["product:a1"])]
AB = [st("a1", "a", ["given:x"]), st("b1", "b", ["product:a1", "given:y"]), st("s", "ans", ["product:b1"])]
ABB = [st("a1", "a", ["given:x"]), st("b1", "b", ["product:a1", "given:y"]), st("b2", "b", ["product:b1", "given:z"])]
ABBS = ABB + [st("s", "ans", ["product:b2"])]
# two methods, each with two steps the other lacks: no route is doable with one new unit (§7.14 item 4)
TWO = [[st("c1", "c", ["given:x"], "decision"), st("a1", "a", ["given:x"], after=["c1"])],
       [st("d1", "d", ["given:x"]), st("e1", "e", ["product:d1"])]]
BA = [st("b1", "b", ["given:x", "given:y"]), st("a1", "a", ["product:b1"])]   # b feeds a: not AB's wiring


class Embedding(unittest.TestCase):
    def test_wiring(self):
        r = dag.route_of
        self.assertTrue(dag.embeds(dag.strip_base(r({"steps": AB}), P.BASE), r({"steps": ABB})))
        self.assertFalse(dag.embeds(dag.strip_base(r({"steps": AB}), P.BASE), r({"steps": BA})))
        self.assertTrue(dag.embeds(dag.strip_base(r({"steps": A}), P.BASE), r({"steps": BA})))  # a on a product: a given may bind to it

    def test_binding_identity(self):
        # the provider feeds one x to both steps; a host feeding two different objects does not call it (§7.18 rule 3)
        r = dag.route_of
        prov = [st("a1", "a", ["given:x"]), st("b1", "b", ["given:x", "product:a1"])]
        same = [st("a1", "a", ["given:p"]), st("b1", "b", ["given:p", "product:a1"])]
        diff = [st("a1", "a", ["given:p"]), st("b1", "b", ["given:q", "product:a1"])]
        self.assertTrue(dag.embeds(r({"steps": prov}), r({"steps": same})))
        self.assertFalse(dag.embeds(r({"steps": prov}), r({"steps": diff})))


class Build(unittest.TestCase):
    def build(self, items, routes=None, eq=None):
        return dag.build({"schema": "compiled-items/1", "items": items}, SPLIT, P, routes, None, "fx", eq)

    def test_containment(self):
        d = self.build({"pa": item("FA", A), "pab": item("FAB", AB), "pabb": item("FABB", ABB)})
        n = {x["id"]: x for x in d["nodes"]}
        self.assertEqual(n["a"]["gate"], ["pa"])                  # realized single-step gate (C3)
        self.assertIn("generated_gate", n["b"])                   # generated, provisional (C3, C9)
        self.assertEqual(n["b"]["status"], "provisional")
        self.assertEqual(n["FAB"]["prereqs"], ["a", "b"])
        self.assertEqual(n["FABB"]["prereqs"], ["FAB"])           # transitive reduction (C5)
        self.assertTrue(n["FABB"]["composite"])                   # composite skill (C7), its own unit
        self.assertEqual(n["FABB"]["newUnit"], "FABB")
        self.assertEqual(n["FABB"]["components"], ["a", "b"])
        self.assertNotIn("c", n)                                  # a unit no route uses is not a node

    def test_least_realization_and_practice(self):
        d = self.build({"pab": item("F", AB), "pabb": item("F", ABBS)})
        n = {x["id"]: x for x in d["nodes"]}
        self.assertEqual(n["F"]["gate"], ["pab"])                 # least by constructor count (C2)

    def test_method_specific_steps_are_predecessors(self):
        # a step that runs on only some of a gate's routes (here each method's own steps) is taught by its own
        # step node first, so the family ships as a composition and introduces no unit twice
        d = self.build({"q": item("F", *TWO), "p": item("G", AB)})
        F = {x["id"]: x for x in d["nodes"]}["F"]
        self.assertEqual(sorted(F["prereqs"]), ["a", "c", "d", "e"])
        self.assertTrue(F["composite"])
        self.assertEqual(F["newUnit"], "F")
        units = [x["newUnit"] for x in d["nodes"]]
        self.assertEqual(len(units), len(set(units)))

    def test_alternative_realization(self):
        # with both realizations feasible, the least is the gate (L1)
        d = self.build({"q1": item("F", *TWO), "q2": item("F", ABBS)})
        self.assertEqual({x["id"]: x for x in d["nodes"]}["F"]["gate"], ["q1"])

    def test_step_node_provides_every_form(self):
        # a step node is called wherever its step runs, in any arity (pv.compose takes one input per digit)
        two = [st("b1", "b", ["given:x", "given:y"]), st("s", "ans", ["product:b1"])]
        three = [st("b1", "b", ["given:x", "given:y", "given:z"]), st("a1", "a", ["product:b1"]), st("s", "ans", ["product:a1"])]
        d = self.build({"pb": item("step:b", two), "q": item("H", three), "pa": item("step:a", A)})
        self.assertIn("b", {x["id"]: x for x in d["nodes"]}["H"]["prereqs"])

    def test_mutual_containment_is_refused(self):
        # two families with one body: a cycle of distinct nodes, refused (§7.13 item 2; note 35 L1, L2)
        with self.assertRaises(dag.DagError) as e:
            self.build({"p": item("F1", AB), "q": item("F2", AB)})
        self.assertIn("containment cycle", e.exception.args[0][0])

    def test_declared_equivalence_is_one_class(self):
        # the subject declares the two families one task: one node, both families on it (note 35 L1; note 67 C5)
        d = self.build({"p": item("F1", AB), "q": item("F2", AB)}, eq={"F2": "F1"})
        comp = [n for n in d["nodes"] if n.get("families") and "F1" in n["families"]]
        self.assertEqual(len(comp), 1)
        self.assertEqual(comp[0]["families"], ["F1", "F2"])
        self.assertEqual(comp[0]["gate"], ["p"])

    def test_bad_equivalence_is_refused(self):
        for eq in ({"F2": "F9"}, {"F2": "F2"}, {"F2": "F1", "F1": "F3"}):
            with self.assertRaises(dag.DagError) as e:
                self.build({"p": item("F1", AB), "q": item("F2", AB), "r": item("F3", A)}, eq=eq)
            self.assertIn("registry equivalence", e.exception.args[0][0])

    def test_certified_only_with_routes(self):
        d = self.build({"pa": item("FA", A)}, {"items": {"pa": {"certified": True}}})
        self.assertEqual(d["nodes"][0]["status"], "certified")
        d = self.build({"pa": item("FA", A)})
        self.assertEqual(d["nodes"][0]["status"], "provisional")

    def test_grouped_item_routes_as_one_member(self):
        # the compiler's G14 grouping poses n problems side by side, givens suffixed ~1..~n; containment reads one
        grouped = {"steps": [{"sig": f"a(given:x~{k})=1", "rule": "a", "kind": "op", "inputs": [f"given:x~{k}"], "deps": [], "after": []}
                             for k in (1, 2, 3)]}
        single = {"steps": [{"sig": "a(given:x)=1", "rule": "a", "kind": "op", "inputs": ["given:x"], "deps": [], "after": []}]}
        self.assertEqual(dag.route_of(grouped), dag.route_of(single))

    def test_minutes(self):
        import durations
        items = {"pa": item("FA", A)}
        tab = durations.table({"items": items}, {"box": {"commit:entry": [1, 2], "sentences": [0.5, 0.5], "extra_options": [0, 0], "done": [0, 0]}, "speed": [1, 1]})
        d = dag.build({"items": items}, SPLIT, P, None, tab, "fx")
        # decision 2026-12-01 "Lessons are priced at a careful correct run": walk + lesson + two tests, and a
        # review is a test and a walk, all at the typical run
        t = tab["items"]["pa"]["typical"] if "items" in tab else durations.item_row("pa", items["pa"], {"commit:entry": [1, 2], "sentences": [0.5, 0.5], "extra_options": [0, 0], "done": [0, 0]})["typical"]
        self.assertEqual(d["nodes"][0]["minutes"], {"lesson": t["walk"] + t["lesson"] + 2 * t["test"], "review": t["test"] + t["walk"]})
        # a scored item: two commits (a, base ans) at 2 each, one kept wrong one past budget (110 §4a) and the prompt line; the practice item: a kept and
        # the ending refusal at ans with its feedback line, a failed Done line at the start and after the commit (6); a review
        # is paid even when submitted empty, so its L is the prompt line alone (durations review 2)


if __name__ == "__main__":
    unittest.main()
