"""The skill graph from the stored worked solutions (P "The procedure", steps 3 and 4): every rule a solution
applies is a skill, every method included; A comes before B when every use of B involves A; edges wait for
every collected problem to be solved; the published prerequisites are the transitive reduction."""
import pathlib, sys, types, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import dag  # noqa: E402

P = types.SimpleNamespace(BASE={"ans"}, PRODUCTIONS={k: {"role": "execute"} for k in "abcde"})
SPLIT = {"atoms": {k: {"steps": [k]} for k in "abcde"}}


def st(sig, rule, ins, kind="op", after=(), pick=None, aux=None):
    s = {"sig": sig, "rule": rule, "kind": kind, "inputs": ins,
         "deps": [i[8:] for i in ins if i.startswith("product:")], "after": list(after)}
    if pick:
        s["pick"] = pick
    if aux:
        s["aux"] = aux
    return s


def item(fam, *methods, anchor=None):
    return {"family": fam, "methods": [{"method": f"m{k}", "steps": m} for k, m in enumerate(methods)],
            **({"anchor": anchor} if anchor else {})}


A = [st("a1", "a", ["given:x"]), st("s", "ans", ["product:a1"])]
AB = [st("a1", "a", ["given:x"]), st("b1", "b", ["product:a1", "given:y"]), st("s", "ans", ["product:b1"])]
ABC = AB[:2] + [st("c1", "c", ["product:b1"])]
B_ALONE = [st("b1", "b", ["given:x", "given:y"])]
D_E = [st("d1", "d", ["given:x"]), st("e1", "e", ["product:d1"])]
AC = [st("a1", "a", ["given:x"]), st("c1", "c", ["product:a1"])]


class Build(unittest.TestCase):
    def build(self, items, **kw):
        return dag.build({"items": items}, SPLIT, P, "fx", **kw)

    def nodes(self, items, **kw):
        return {x["id"]: x for x in self.build(items, **kw)["nodes"]}

    def test_every_use_involves(self):
        n = self.nodes({"p": item("F", ABC), "q": item("G", A), "r": item("H", D_E)})
        self.assertEqual(n["b"]["prereqs"], ["a"])
        self.assertEqual(n["c"]["prereqs"], ["b"])          # a -> c is implied by a -> b -> c: reduced away
        self.assertEqual(n["e"]["prereqs"], ["d"])
        self.assertEqual(n["a"]["prereqs"], [])

    def test_one_use_without_a_removes_the_edge(self):
        # b is used on a's product in one problem and on givens in another: not every use involves a
        n = self.nodes({"p": item("F", ABC), "q": item("G", B_ALONE), "r": item("H", D_E)})
        self.assertEqual(n["b"]["prereqs"], [])
        self.assertEqual(n["c"]["prereqs"], ["a", "b"])      # c reads b, which read a here: both, neither implied
        self.assertEqual(n["c"]["components"], ["c"])

    def test_every_method_is_kept(self):
        # a problem with two methods contributes both: no method is dropped because another solves the problem
        n = self.nodes({"q": item("F", AC, D_E), "p": item("G", ABC)})
        self.assertEqual(sorted(n), ["a", "b", "c", "d", "e"])
        self.assertEqual(n["c"]["prereqs"], ["a"])          # every use of c, across both problems, reads a

    def test_no_family_is_a_node(self):
        n = self.nodes({"p": item("F", ABC), "q": item("G", A), "r": item("H", D_E)})
        self.assertNotIn("F", n)
        self.assertTrue(all(not x["composite"] and x["components"] == [x["id"]] for x in n.values()))

    def test_anchors_give_no_uses(self):
        # a problem written to pose b on givens does not remove b's edge: it presents b, it is not a use
        items = {"p": item("F", ABC), "pb": item("step:b", B_ALONE, anchor="b"), "r": item("H", D_E)}
        n = self.nodes(items)
        self.assertEqual(n["b"]["prereqs"], ["a"])
        self.assertEqual(n["b"]["families"], ["step:b"])

    def test_a_choice_involves_its_step(self):
        split = {"atoms": {**SPLIT["atoms"], "aux:b": {"steps": ["aux:b"]}}}
        items = {"p": item("F", [AB[0], st("b1", "b", ["product:a1", "given:y"], aux=["aux:b"])]), "r": item("H", ABC, D_E)}
        n = {x["id"]: x for x in dag.build({"items": items}, split, P, "fx")["nodes"]}
        self.assertEqual(n["aux:b"]["prereqs"], ["b"])

    def test_unsolved_collected_problem_refuses(self):
        with self.assertRaises(dag.DagError) as e:
            self.build({"p": item("F", ABC), "r": item("H", D_E)}, collected={"p", "r", "unsolved"})
        self.assertIn("1 of 3 collected problems", e.exception.args[0][0])

    def test_skill_used_nowhere_refuses(self):
        # e appears only in a written anchor: no collected problem uses it
        items = {"p": item("F", ABC), "q": item("G", [st("d1", "d", ["given:x"])]), "pe": item("step:e", [st("e1", "e", ["given:x"])], anchor="e")}
        with self.assertRaises(dag.DagError) as e:
            self.build(items)
        self.assertIn("skill e is used in no collected problem", e.exception.args[0][0])

    def test_unknown_rule_refuses(self):
        with self.assertRaises(dag.DagError) as e:
            self.build({"p": item("F", [st("z1", "z", ["given:x"])])})
        self.assertIn("neither base nor a skill", e.exception.args[0][0])

    def test_status_follows_the_route_search(self):
        items = {"p": item("F", ABC), "r": item("H", D_E), "pa": item("step:a", A, anchor="a"),
                 "pb": item("step:b", B_ALONE, anchor="b")}
        n = self.nodes(items)
        self.assertEqual(n["a"]["status"], "provisional")      # no search, no certificate
        seen = []

        def sep(jobs):
            seen.extend(jobs)
            return {(v, i): {"status": "separated" if v == "a" else "shortcut"} for v, i, _, _ in jobs}
        n = self.nodes(items, separate=sep)
        self.assertEqual(n["a"]["status"], "certified")
        self.assertEqual(n["b"]["status"], "provisional")
        self.assertEqual(n["c"]["status"], "provisional")      # no written problem: nothing to search
        self.assertIn(("b", "pb", "b", ["a"]), seen)           # posed once its ancestors are held


class Traces(unittest.TestCase):
    def test_trace_wiring(self):
        q = {"id": "p", "givens": {"x": 1}}
        tr = {"method": "m", "steps": [{"id": "s1", "rule": "a", "inputs": ["given:x"], "result": 2},
                                       {"id": "s2", "rule": "b", "inputs": ["step:s1", "given:x"], "result": 3, "after": ["step:s1"]}]}
        m = dag.method_of(q, tr)["steps"]
        self.assertEqual(m[1]["inputs"], ["product:" + m[0]["sig"], "given:x"])
        self.assertEqual(m[1]["deps"], [m[0]["sig"]])
        self.assertEqual(m[1]["after"], [])


if __name__ == "__main__":
    unittest.main()
