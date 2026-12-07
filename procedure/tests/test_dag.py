"""The DAG by containment (note 67 §3): calls by contract, union-over-items edges, reduction,
one new unit, availability, mutual containment as one task, provisional marks."""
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
    def build(self, items, eq=None):
        return dag.build({"items": items}, SPLIT, P, "fx", eq)

    def test_containment(self):
        d = self.build({"pa": item("FA", A), "pab": item("FAB", AB), "pabb": item("FABB", ABB)})
        n = {x["id"]: x for x in d["nodes"]}
        self.assertEqual(n["a"]["defined_by"], ["pa"])                  # realized single-step gate (C3)
        self.assertIn("generated_gate", n["b"])                   # generated, provisional (C3, C9)
        self.assertEqual(n["b"]["status"], "provisional")
        # a combination that adds no unit over the skills it calls is a problem of D, not a node (C2; note 147)
        self.assertNotIn("FAB", n)
        self.assertNotIn("FABB", n)
        self.assertTrue(any("note 147" in x for x in d["notes"]))
        self.assertNotIn("c", n)                                  # a unit no route uses is not a node

    def test_status_follows_the_route_search(self):
        # certified only where every gate item separates its unit (note 158); no search, no certificate
        items = {"pa": item("FA", A), "pab": item("FAB", AB)}
        n = {x["id"]: x for x in self.build(items)["nodes"]}
        self.assertEqual(n["a"]["status"], "provisional")
        seen = []

        def sep(jobs):
            seen.extend(jobs)
            return {(v, i): {"status": "separated" if v == "a" else "shortcut"} for v, i, _, _ in jobs}
        d = dag.build({"items": items}, SPLIT, P, "fx", None, separate=sep)
        n = {x["id"]: x for x in d["nodes"]}
        self.assertEqual(n["a"]["status"], "certified")
        self.assertEqual(n["b"]["status"], "provisional")          # generated gate: nothing to search
        self.assertEqual([(v, i, u) for v, i, u, _ in seen], [("a", "pa", "a")])
        self.assertIn(("a", "pa"), d["_routes"])

    def test_least_realization_and_practice(self):
        d = self.build({"pab": item("F", AB), "pabb": item("F", ABBS)})
        n = {x["id"]: x for x in d["nodes"]}
        self.assertNotIn("F", n)                                        # adds no unit (note 147)
        self.assertEqual(sorted(n), ["a", "b"])

    def test_one_method_per_problem(self):
        # a problem with two methods: each is its own way of doing it, and the bag keeps the one whose units the
        # other problems already need (fewest units); the other method's units are not skills (note 144)
        d = self.build({"q": item("F", *TWO), "p": item("G", AB), "pc": item("step:c", [st("c1", "c", ["given:x"], "decision")])})
        n = {x["id"]: x for x in d["nodes"]}
        self.assertNotIn("F", n)                            # its kept method adds no unit (note 147)
        self.assertEqual(sorted(n), ["a", "b", "c"])        # the method needing c alone beside a, not d and e
        self.assertNotIn("d", n)
        self.assertNotIn("e", n)

    def test_fewest_units_then_fewest_steps(self):
        # neither method's units are needed elsewhere: both add two; the shorter route wins the tie on units
        longer = [st("d1", "d", ["given:x"]), st("e1", "e", ["product:d1"]), st("e2", "e", ["product:e1"])]
        items, kept, dropped = dag.choose_methods({"q": item("F", TWO[0], longer)},
                                                  {k: k for k in "abcde"}, P.BASE)
        self.assertEqual(kept, {"a", "c"})
        self.assertEqual(dropped, {"d", "e"})
        self.assertEqual(len(items["q"]["methods"]), 1)

    def test_tie_takes_the_first_by_name(self):
        # equal units and steps cost the same until durations are measured: the first set by name is taught
        items, kept, dropped = dag.choose_methods({"q": item("F", *TWO)}, {k: k for k in "abcde"}, P.BASE)
        self.assertEqual(len(dag.choose_methods.ties), 2)
        self.assertEqual(kept, set(dag.choose_methods.ties[0]))

    def test_step_node_provides_every_form(self):
        # a step node is called wherever its step runs, in any arity (pv.compose takes one input per digit)
        two = [st("b1", "b", ["given:x", "given:y"]), st("s", "ans", ["product:b1"])]
        three = [st("b1", "b", ["given:x", "given:y", "given:z"]), st("a1", "a", ["product:b1"]), st("s", "ans", ["product:a1"])]
        d = self.build({"pb": item("step:b", two), "q": item("H", three), "pa": item("step:a", A)})
        # H calls b in its three-input form, so its gate adds no unit and it is not a node (note 147); were the
        # form not provided, b would be H's new unit and H a node
        self.assertNotIn("H", {x["id"]: x for x in d["nodes"]})

    def test_mutual_containment_is_refused(self):
        # two families with one body: a cycle of distinct nodes, refused (§7.13 item 2; note 35 L1, L2)
        with self.assertRaises(dag.DagError) as e:
            self.build({"p": item("F1", AB), "q": item("F2", AB)})
        self.assertIn("containment cycle", e.exception.args[0][0])

    def test_declared_equivalence_is_one_class(self):
        # the subject declares the two families one task: one node, both families on it (note 35 L1; note 67 C5)
        d = self.build({"p": item("F1", AB), "q": item("F2", AB)}, eq={"F2": "F1"})
        # no cycle is refused; the one class adds no unit, so it is a problem of D (note 147)
        self.assertEqual(sorted(x["id"] for x in d["nodes"]), ["a", "b"])

    def test_bad_equivalence_is_refused(self):
        for eq in ({"F2": "F9"}, {"F2": "F2"}, {"F2": "F1", "F1": "F3"}):
            with self.assertRaises(dag.DagError) as e:
                self.build({"p": item("F1", AB), "q": item("F2", AB), "r": item("F3", A)}, eq=eq)
            self.assertIn("registry equivalence", e.exception.args[0][0])


    def test_grouped_item_routes_as_one_member(self):
        # the compiler's G14 grouping poses n problems side by side, givens suffixed ~1..~n; containment reads one
        grouped = {"steps": [{"sig": f"a(given:x~{k})=1", "rule": "a", "kind": "op", "inputs": [f"given:x~{k}"], "deps": [], "after": []}
                             for k in (1, 2, 3)]}
        single = {"steps": [{"sig": "a(given:x)=1", "rule": "a", "kind": "op", "inputs": ["given:x"], "deps": [], "after": []}]}
        self.assertEqual(dag.route_of(grouped), dag.route_of(single))

        # a scored item: two commits (a, base ans) at 2 each, one kept wrong one past budget (110 §4a) and the prompt line; the practice item: a kept and
        # the ending refusal at ans with its feedback line, a failed Done line at the start and after the commit (6); a review
        # is paid even when submitted empty, so its L is the prompt line alone (durations review 2)


if __name__ == "__main__":
    unittest.main()


class Traces(unittest.TestCase):
    def test_trace_wiring(self):
        q = {"id": "p", "givens": {"x": 1}}
        tr = {"method": "m", "steps": [{"id": "s1", "rule": "a", "inputs": ["given:x"], "result": 2},
                                       {"id": "s2", "rule": "b", "inputs": ["step:s1", "given:x"], "result": 3, "after": ["step:s1"]}]}
        m = dag.method_of(q, tr)["steps"]
        self.assertEqual(m[1]["inputs"], ["product:" + m[0]["sig"], "given:x"])
        self.assertEqual(m[1]["deps"], [m[0]["sig"]])
        self.assertEqual(m[1]["after"], [])
