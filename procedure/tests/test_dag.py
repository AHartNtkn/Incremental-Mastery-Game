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
        self.assertIsNone(n["FABB"]["newUnit"])                   # composition node (C7)
        self.assertEqual(n["FABB"]["components"], ["a", "b"])
        self.assertNotIn("c", n)                                  # a unit no route uses is not a node

    def test_least_realization_and_practice(self):
        d = self.build({"pab": item("F", AB), "pabb": item("F", ABBS)})
        n = {x["id"]: x for x in d["nodes"]}
        self.assertEqual(n["F"]["gate"], ["pab"])                 # least by constructor count (C2)

    def test_method_specific_steps_refused(self):
        with self.assertRaises(dag.DagError) as e:
            self.build({"q": item("F", *TWO)})
        self.assertIn("no realization of it in the bank can ship", e.exception.args[0][0])

    def test_alternative_realization(self):
        d = self.build({"q1": item("F", *TWO), "q2": item("F", ABBS)})
        self.assertEqual({x["id"]: x for x in d["nodes"]}["F"]["gate"], ["q2"])   # the least feasible one (L1)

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

    def test_publish_keeps_ids(self):
        # rule 15: growth keeps every node id, unit id and node's components; anything else needs a fresh start
        old = self.build({"pa": item("FA", A), "pab": item("FAB", AB)})
        grown = self.build({"pa": item("FA", A), "pab": item("FAB", AB), "pabb": item("FABB", ABB)})
        self.assertEqual(dag.continuity(old, grown), [])
        h0 = lambda c: c == "h0"                                     # the commit that holds the previous graph
        dag.publish_check(old, h0, grown, None)
        dag.publish_check(None, None, old, None)                    # no previous graph
        shrunk = self.build({"pa": item("FA", A)})
        lost = dag.continuity(old, shrunk)
        self.assertTrue(any("unit b" in x for x in lost))
        for decl in (None, {"abandons": "other", "why": "re-split"}, {"abandons": "h0", "why": " "}):
            with self.assertRaises(dag.DagError) as e:
                dag.publish_check(old, h0, shrunk, decl, "h0")
            self.assertIn("strand saved towns", e.exception.args[0][0])
            self.assertIn('"abandons": "h0"', e.exception.args[0][0])
        dag.publish_check(old, h0, shrunk, {"abandons": "h0", "why": "re-split of b"})
        with self.assertRaises(dag.DagError):
            dag.publish_check(None, h0, old, None)                   # recorded but no longer readable
        moved = {**old, "nodes": [{**n, "components": n["components"] + ["z"]} for n in old["nodes"]]}
        self.assertTrue(any("components change" in x for x in dag.continuity(old, moved)))

    def test_certified_only_with_routes(self):
        d = self.build({"pa": item("FA", A)}, {"items": {"pa": {"certified": True}}})
        self.assertEqual(d["nodes"][0]["status"], "certified")
        d = self.build({"pa": item("FA", A)})
        self.assertEqual(d["nodes"][0]["status"], "provisional")

    def test_minutes(self):
        import durations
        items = {"pa": item("FA", A)}
        tab = durations.table({"items": items}, {"box": {"commit:entry": [1, 2], "sentences": [0.5, 0.5], "extra_options": [0, 0], "done": [0, 0]}, "speed": [1, 1]})
        d = dag.build({"items": items}, SPLIT, P, None, tab, "fx")
        self.assertEqual(d["nodes"][0]["minutes"], {"lesson": 6 + 3 * 6.5, "review": 6.5})
        # a scored item: two commits (a, base ans) at 2 each, one kept wrong one past budget (110 §4a) and the prompt line; the practice item: a kept and
        # the ending refusal at ans with its feedback line, a failed Done line at the start and after the commit (6); a review
        # is paid even when submitted empty, so its L is the prompt line alone (durations review 2)


if __name__ == "__main__":
    unittest.main()
