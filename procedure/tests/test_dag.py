"""The skill graph from the stored worked solutions (P "Find skills by solving problems", "Where the graph
starts", "The graph", "A skill isn't one problem's quirk", "When a combination is its own skill", steps 3-4).

Families of the fixture are built from letters; a trace is a list of steps, each a rule and the chain of calls
it sits in. Calls are named by what they were called for."""
import pathlib, sys, types, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import dag  # noqa: E402

P = types.SimpleNamespace(BASE={"ans", "fact"})


def fam(fid, checker, givens, story=False):
    return {"id": fid, "checker": checker, "givens": list(givens) + (["story"] if story else []),
            "requested": f"the {checker}"}


def trace(*steps, calls=(), taken=()):
    """steps: (rule, [call ids]); calls: (id, name, parent[, the methods the call took]); taken: the methods taken
    outside every call. A method left unsaid is the usual one."""
    return {"steps": [{"rule": r, **({"in": list(c)} if c else {})} for r, c in steps],
            "calls": [{"id": c[0], "name": c[1], "parent": c[2], "params": [], **({"method": list(c[3])} if len(c) > 3 else {})}
                      for c in calls],
            **({"taken": list(taken)} if taken else {})}


def item(i, family, *traces, **kw):
    return i, {"id": i, "family": family, "traces": list(traces), **kw}


def nodes(fams, *items):
    return {n["id"]: n for n in dag.build({f["id"]: f for f in fams}, dict(items), P, "fx")[0]["nodes"]}


SUM = fam("sum", "sum", ["a", "b"])
SUM_STORY = fam("sum_story", "sum", ["a", "b"], story=True)
TWICE = fam("twice", "twice", ["a"])
TOTAL = fam("total", "total", ["a", "b", "c"])


class Forms(unittest.TestCase):
    def test_a_story_does_not_change_the_form(self):
        n = nodes([SUM, SUM_STORY], item("p", "sum", trace(("add", []), ("ans", []))),
                  item("q", "sum_story", trace(("add", []), ("ans", []))))
        self.assertEqual(list(n), ["sum(a, b)"])
        self.assertEqual(n["sum(a, b)"]["problems"], 2)

    def test_different_givens_are_different_forms(self):
        n = nodes([SUM, TOTAL], item("p", "sum", trace(("add", []))), item("q", "sum", trace(("add", []))),
                  item("r", "total", trace(("add", []), ("add2", []))), item("s", "total", trace(("add", []), ("add2", []))))
        self.assertEqual(sorted(n), ["sum(a, b)", "total(a, b, c)"])

    def test_base_steps_are_no_skill(self):
        n = nodes([SUM], item("p", "sum", trace(("fact", []), ("ans", []))))
        self.assertEqual(n, {})                      # nothing but base: practice of the base, no skill

    def test_a_step_marked_base_is_no_skill(self):
        # a rule is base only within the base list's bounds: the solver marks those steps, and only those
        small = trace(("add", []), ("ans", []))
        small["steps"][0]["base"] = "add_within_1000"
        big = trace(("add", []), ("ans", []))
        n = nodes([SUM, TOTAL], item("p", "sum", small), item("p2", "sum", small),
                  item("q", "total", big), item("q2", "total", big))
        # one rule is both forms' whole solution, so one skill; only the problems where it is not base are its
        self.assertEqual(len(n), 1)
        self.assertEqual(list(n.values())[0]["problems"], 2)
        self.assertEqual(list(n.values())[0]["own_rules"], ["add"])

    def test_no_family_wording_reaches_the_graph(self):
        # family ids and wording describe collected problems and stay on the skill side (procedure/tasks.md)
        a = {**fam("rider_one", "family", ["A", "B"]), "goal": [["=", "AB", "BA"]], "requested": "secret one"}
        b = {**fam("rider_two", "family", ["A", "B"]), "goal": [["=", "BA", "AB"]], "requested": "secret two"}
        out, forms = dag.build({"rider_one": a, "rider_two": b},
                               dict([item("p", "rider_one", trace(("x", []))), item("q", "rider_two", trace(("y", [])))]), P)
        text = str(out)
        self.assertNotIn("rider", text)
        self.assertNotIn("secret", text)
        self.assertEqual(len(out["nodes"]), 2)
        self.assertTrue(all(n["id"].startswith("family(A, B) with ") for n in out["nodes"]))
        self.assertEqual(sorted(f["families"][0] for f in forms.values()), ["rider_one", "rider_two"])


class Uses(unittest.TestCase):
    def test_a_rule_that_is_a_forms_whole_solution_is_that_skill(self):
        # "add" alone solves sum; total's add step uses sum's skill, so sum comes before total
        n = nodes([SUM, TOTAL], item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("q", "total", trace(("add", []), ("carry", []))), item("q2", "total", trace(("add", []), ("carry", []))))
        self.assertEqual(n["total(a, b, c)"]["prereqs"], ["sum(a, b)"])
        self.assertEqual(n["total(a, b, c)"]["own_rules"], ["carry"])

    def test_a_call_that_is_a_forms_whole_solution_is_that_skill(self):
        # twice is solved by one call of "double" with two own steps; total calls "double" inside its solution
        dbl = trace(("x", ["c0"]), ("y", ["c0"]), calls=[("c0", "double", None)])
        n = nodes([TWICE, TOTAL], item("p", "twice", dbl), item("p2", "twice", dbl),
                  item("q", "total", trace(("x", ["c0"]), ("y", ["c0"]), ("z", []), ("z", []), calls=[("c0", "double", None)])),
                  item("q2", "total", trace(("x", ["c0"]), ("y", ["c0"]), ("z", []), calls=[("c0", "double", None)])))
        self.assertEqual(n["total(a, b, c)"]["prereqs"], ["twice(a)"])
        self.assertEqual(n["total(a, b, c)"]["own_rules"], ["z"])
        self.assertEqual(n["twice(a)"]["own_rules"], ["x", "y"])

    def test_a_form_is_a_call_only_where_every_problem_of_it_is(self):
        # est multiplies then compares; in one of its problems the product is all base, so that solution is the
        # compare call alone. A form is the same whatever its values: est is not the compare skill, it is practice
        # of multiplying and comparing
        c = [("c1", "mul", None), ("c0", "c", None)]
        n = nodes([fam("cmp", "cmp", ["a", "b"]), fam("prod", "prod", ["a", "b"]), fam("est", "est", ["a", "b", "m"])],
                  item("p", "cmp", trace(("x", ["c0"]), calls=[("c0", "c", None)])),
                  item("p2", "cmp", trace(("x", ["c0"]), calls=[("c0", "c", None)])),
                  item("m", "prod", trace(("m", ["c1"]), calls=[("c1", "mul", None)])),
                  item("m2", "prod", trace(("m", ["c1"]), calls=[("c1", "mul", None)])),
                  item("e", "est", trace(("m", ["c1"]), ("x", ["c0"]), calls=c)),
                  item("e2", "est", trace(("fact", ["c1"]), ("x", ["c0"]), calls=c)))
        self.assertEqual(sorted(n), ["cmp(a, b)", "prod(a, b)"])
        self.assertEqual(n["cmp(a, b)"]["own_rules"], ["x"])

    def test_forms_whose_whole_solution_is_one_call_are_one_skill(self):
        # cmp and rel ask different questions; each is answered by one call of the same method, which rel's
        # problems need less of: one skill, whose problems are both forms'
        c = [("c0", "c", None)]
        n = nodes([fam("cmp", "cmp", ["a", "b"]), fam("rel", "rel", ["a", "b", "c"])],
                  item("p", "cmp", trace(("x", ["c0"]), ("y", ["c0"]), calls=c)),
                  item("p2", "cmp", trace(("x", ["c0"]), ("y", ["c0"]), calls=c)),
                  item("r", "rel", trace(("x", ["c0"]), calls=c)), item("r2", "rel", trace(("x", ["c0"]), calls=c)))
        self.assertEqual(len(n), 1)
        self.assertEqual(list(n.values())[0]["problems"], 4)

    def test_picking_one_out_of_many_is_a_skill_only_with_more(self):
        # among states which given meets a test; its tests only decide which given the answer states, so it needs
        # nothing beyond what it uses (here the base). next tests too, but states a value it made: a skill
        def among(i):
            return item(i, "among", {"steps": [
                {"id": "s1", "rule": "eq", "inputs": ["given:xs#0", "given:t"], "result": False},
                {"id": "s2", "rule": "eq", "inputs": ["given:xs#1", "given:t"], "result": True},
                {"id": "s3", "rule": "ans", "inputs": ["given:xs#1"], "result": 5}], "calls": []}, givens={"xs": [3, 5], "t": 5})

        def nxt(i):
            return item(i, "next", {"steps": [
                {"id": "s1", "rule": "eq", "inputs": ["given:xs#0", "given:xs#1"], "result": True},
                {"id": "s2", "rule": "step", "inputs": ["given:xs#1"], "result": 7},
                {"id": "s3", "rule": "ans", "inputs": ["step:s2"], "result": 7}], "calls": []}, givens={"xs": [3, 5]})
        n = nodes([fam("among", "among", ["xs", "t"]), fam("next", "next", ["xs"])], among("a"), among("a2"), nxt("b"), nxt("b2"))
        self.assertEqual(sorted(n), ["next(xs)"])

    def test_what_a_problem_gives_makes_cases_not_skills(self):
        # P "Find skills by solving problems": problems that differ only in what they give and are solved by the same
        # method are one skill, even where what they give calls for a step other problems don't need
        n = nodes([SUM, TWICE, TOTAL],
                  item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("t", "twice", trace(("dbl", []))), item("t2", "twice", trace(("dbl", []))),
                  item("q", "total", trace(("add", []), ("z", []))), item("q2", "total", trace(("add", []), ("z", []))),
                  item("r", "total", trace(("add", []), ("dbl", []), ("z", []))), item("r2", "total", trace(("add", []), ("dbl", []), ("z", []))))
        self.assertEqual(sorted(k for k in n if k.startswith("total(")), ["total(a, b, c)"])
        self.assertEqual(n["total(a, b, c)"]["problems"], 4)
        # an edge only where doing the skill always involves the other: every case adds, only some double
        self.assertEqual(n["total(a, b, c)"]["prereqs"], ["sum(a, b)"])
        # but the problems that double need twice's skill, and the skill says so
        self.assertEqual(n["total(a, b, c)"]["case_uses"], ["twice(a)"])

    def test_one_question_with_givens_written_differently_is_one_skill(self):
        # total and total_written ask the same question with a given written differently; the second's problems
        # also double: a case of the one skill, and its double awaits the material's verdict
        written = dict(fam("total_written", "total", ["a", "b", "c"]), notation={"a": "words"})
        n = nodes([SUM, TWICE, TOTAL, written],
                  item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("t", "twice", trace(("dbl", []))), item("t2", "twice", trace(("dbl", []))),
                  item("q", "total", trace(("add", []), ("z", []))), item("q2", "total", trace(("add", []), ("z", []))),
                  item("r", "total_written", trace(("add", []), ("dbl", []), ("z", []))),
                  item("r2", "total_written", trace(("add", []), ("dbl", []), ("z", []))))
        totals = [k for k in n if k.startswith("total(")]
        self.assertEqual(len(totals), 1)
        self.assertEqual(n[totals[0]]["problems"], 4)
        self.assertEqual(n[totals[0]]["prereqs"], ["sum(a, b)"])
        self.assertEqual([c["case"] for c in dag.build.candidates], ["total_written | twice"])

    def test_a_one_problem_skill_the_material_calls_a_quirk_is_left_out(self):
        # big has one collected problem; with the verdict "quirk" its own step w is left out and what used it
        # uses sum; with no verdict it stays and awaits one
        big, top = fam("big", "big", ["a", "b", "c", "d"]), fam("top", "top", ["a"])
        its = [item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
               item("r", "big", trace(("add", []), ("w", []))),
               item("s", "top", trace(("add", ["c0"]), ("w", ["c0"]), ("v", []), calls=[("c0", "bg", None)])),
               item("s2", "top", trace(("add", ["c0"]), ("w", ["c0"]), ("v", []), calls=[("c0", "bg", None)]))]
        n = nodes([SUM, big, top], *its)
        self.assertIn("big(a, b, c, d)", n)
        self.assertEqual([q["skill"] for q in dag.build.quirks], ["big"])
        P.QUIRKS = {"big": "quirk"}
        try:
            n = nodes([SUM, big, top], *its)
        finally:
            del P.QUIRKS
        self.assertNotIn("big(a, b, c, d)", n)
        self.assertEqual(n["top(a)"]["prereqs"], ["sum(a, b)"])

    def test_two_methods_of_one_problem_are_two_skills(self):
        n = nodes([SUM, TWICE, TOTAL],
                  item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("t", "twice", trace(("dbl", []))), item("t2", "twice", trace(("dbl", []))),
                  item("q", "total", trace(("add", []), ("z", [])), trace(("dbl", []), ("z", []), taken=["doubling"])),
                  item("q2", "total", trace(("add", []), ("z", [])), trace(("dbl", []), ("z", []), taken=["doubling"])))
        self.assertEqual(sorted(k for k in n if k.startswith("total(")), ["total(a, b, c)", "total(a, b, c) by doubling"])
        self.assertEqual(sorted(tuple(n[k]["prereqs"]) for k in ("total(a, b, c)", "total(a, b, c) by doubling")), [("sum(a, b)",), ("twice(a)",)])

    def test_different_questions_answered_by_one_method_are_one_skill(self):
        # total and big ask different questions, but both are solved by sum then z: one skill; other, solved by
        # sum then w, is another
        big, other = fam("big", "big", ["a", "b", "c", "d"]), fam("other", "other", ["a", "b", "c"])
        n = nodes([SUM, TOTAL, big, other],
                  item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("q", "total", trace(("add", []), ("z", []))), item("q2", "total", trace(("add", []), ("z", []))),
                  item("r", "big", trace(("add", []), ("z", []))), item("r2", "big", trace(("add", []), ("z", []))),
                  item("s", "other", trace(("add", []), ("w", []))), item("s2", "other", trace(("add", []), ("w", []))))
        joined = [k for k in n if k.startswith(("total(", "big("))]
        self.assertEqual(len(joined), 1)
        self.assertEqual(n[joined[0]]["problems"], 4)
        self.assertEqual(n[joined[0]]["prereqs"], ["sum(a, b)"])
        self.assertIn("other(a, b, c)", n)

    def test_a_form_with_no_step_of_its_own_is_practice(self):
        # total only uses sum's skill twice: practice of sum, no node; a form that uses total depends on sum
        fourth = fam("big", "big", ["a", "b", "c", "d"])
        n = nodes([SUM, TOTAL, fourth],
                  item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("q", "total", trace(("add", ["c0"]), ("add", ["c0"]), calls=[("c0", "tot", None)])),
                  item("q2", "total", trace(("add", ["c0"]), ("add", ["c0"]), calls=[("c0", "tot", None)])),
                  item("r", "big", trace(("add", ["c0"]), ("add", ["c0"]), ("w", []), calls=[("c0", "tot", None)])),
                  item("r2", "big", trace(("add", ["c0"]), ("add", ["c0"]), ("w", []), calls=[("c0", "tot", None)])))
        self.assertNotIn("total(a, b, c)", n)
        self.assertEqual(n["big(a, b, c, d)"]["prereqs"], ["sum(a, b)"])

    def test_a_practice_form_used_as_a_whole_stands_for_what_that_use_needed(self):
        # total is practice: its small case is all base, its large case adds (sum's skill). Every problem of big
        # adds a large total, so big comes after sum, though total's small case needs nothing
        n = nodes([SUM, TOTAL, fam("big", "big", ["a", "b", "c", "d"])],
                  item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("q", "total", trace(("fact", ["c0"]), calls=[("c0", "tot", None)])),
                  item("q2", "total", trace(("add", ["c0"]), calls=[("c0", "tot", None)])),
                  item("r", "big", trace(("w", []), ("add", ["c0"]), calls=[("c0", "tot", None)])),
                  item("r2", "big", trace(("w", []), ("add", ["c0"]), calls=[("c0", "tot", None)])))
        self.assertNotIn("total(a, b, c)", n)
        self.assertEqual(n["big(a, b, c, d)"]["prereqs"], ["sum(a, b)"])

    def test_a_case_the_material_teaches_separately_stays_its_own_skill(self):
        # prod's problems that total their parts are a case the material teaches separately (their total is all
        # base here, so the case uses no skill to tell it apart); prod_known, the same question written differently,
        # is solved like the other case, and joining it must not join the two cases
        known = dict(fam("prod_known", "prod", ["a", "b"]), notation={"a": "words"})
        P.CASES = {"prod | total": "separate"}
        try:
            n = nodes([SUM, TOTAL, fam("prod", "prod", ["a", "b"]), known],
                      item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                      item("q", "total", trace(("fact", ["c0"]), calls=[("c0", "tot", None)])),
                      item("q2", "total", trace(("add", ["c0"]), calls=[("c0", "tot", None)])),
                      item("r", "prod", trace(("pt", []))), item("r2", "prod", trace(("pt", []))),
                      item("s", "prod", trace(("pt", []), ("pz", []), ("fact", ["c0"]), calls=[("c0", "tot", None)])),
                      item("s2", "prod", trace(("pt", []), ("pz", []), ("fact", ["c0"]), calls=[("c0", "tot", None)])),
                      item("k", "prod_known", trace(("pt", []))), item("k2", "prod_known", trace(("pt", []))))
        finally:
            del P.CASES
        self.assertEqual(sorted(v["problems"] for k, v in n.items() if k.startswith("prod(")), [2, 4])

    def test_one_problems_quirk_is_left_out(self):
        n = nodes([SUM, TOTAL], item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("q", "total", trace(("add", []), ("z", []), ("odd", []))),
                  item("q2", "total", trace(("add", []), ("z", []))))
        self.assertEqual(n["total(a, b, c)"]["own_rules"], ["z"])
        self.assertEqual(n["total(a, b, c)"]["problems"], 2)

    def test_problems_we_wrote_make_no_form(self):
        # a problem we wrote (extends) poses dbl alone, but no outside problem asks for its result
        n = nodes([SUM, TWICE], item("p", "sum", trace(("dbl", []), ("add", []))),
                  item("p2", "sum", trace(("dbl", []), ("add", []))),
                  item("w", "twice", trace(("dbl", [])), extends="p"))
        self.assertEqual(list(n), ["sum(a, b)"])
        self.assertEqual(n["sum(a, b)"]["own_rules"], ["add", "dbl"])


class Edges(unittest.TestCase):
    def test_implied_edges_are_not_drawn(self):
        # twice is one call of "tw", which uses sum's skill and a step of its own; total calls tw and also adds:
        # sum -> twice -> total, so sum -> total is implied and not drawn
        tw = [("add", ["c0"]), ("dbl", ["c0"])]
        n = nodes([SUM, TWICE, TOTAL],
                  item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("t", "twice", trace(*tw, calls=[("c0", "tw", None)])),
                  item("t2", "twice", trace(*tw, calls=[("c0", "tw", None)])),
                  item("q", "total", trace(*tw, ("add", []), ("z", []), calls=[("c0", "tw", None)])),
                  item("q2", "total", trace(*tw, ("add", []), ("z", []), calls=[("c0", "tw", None)])))
        self.assertEqual(n["twice(a)"]["prereqs"], ["sum(a, b)"])
        self.assertEqual(n["total(a, b, c)"]["prereqs"], ["twice(a)"])

    def test_choosing_between_ways(self):
        # one problem of total is solved either way; another of the same form only one way: choosing is a skill
        n = nodes([SUM, TWICE, TOTAL],
                  item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("t", "twice", trace(("dbl", []))), item("t2", "twice", trace(("dbl", []))),
                  item("q", "total", trace(("add", []), ("z", [])), trace(("dbl", []), ("z", []), taken=["doubling"])),
                  item("r", "total", trace(("add", []), ("z", []))))
        self.assertIn("choose:total(a, b, c)", n)
        self.assertEqual(sorted(n["choose:total(a, b, c)"]["prereqs"]), sorted(k for k in n if k.startswith("total(")))

    def test_no_choice_where_every_problem_has_both_ways(self):
        n = nodes([SUM, TWICE, TOTAL],
                  item("p", "sum", trace(("add", []))), item("p2", "sum", trace(("add", []))),
                  item("t", "twice", trace(("dbl", []))), item("t2", "twice", trace(("dbl", []))),
                  item("q", "total", trace(("add", []), ("z", [])), trace(("dbl", []), ("z", []))),
                  item("r", "total", trace(("add", []), ("z", [])), trace(("dbl", []), ("z", []))))
        self.assertNotIn("choose:total(a, b, c)", n)


    def test_a_form_used_as_a_whole_with_several_ways_does_not_split_its_user(self):
        # cmp is solved by a call of "c" that uses way x or way y; one problem of cmp has only way x, so choosing is a
        # skill; a list problem calls "c" in its solution, one way or the other, and is one skill that uses the choice
        CMP, LST, X, Y = fam("cmp", "cmp", ["a", "b"]), fam("lst", "lst", ["xs"]), fam("fx", "fx", ["a"]), fam("fy", "fy", ["a"])
        wx = [("x", ["c0"]), ("w", ["c0"])]
        wy = [("y", ["c0"]), ("w", ["c0"])]
        c, cy = [("c0", "c", None)], [("c0", "c", None, ["way y"])]
        n = nodes([CMP, LST, X, Y],
                  item("ex", "fx", trace(("x", []))), item("ex2", "fx", trace(("x", []))),
                  item("ey", "fy", trace(("y", []))), item("ey2", "fy", trace(("y", []))),
                  item("p", "cmp", trace(*wx, calls=c), trace(*wy, calls=cy)), item("p2", "cmp", trace(*wx, calls=c)),
                  item("q", "lst", trace(*wx, ("z", []), calls=c), trace(*wy, ("z", []), calls=cy)),
                  item("q2", "lst", trace(*wx, ("z", []), calls=c), trace(*wy, ("z", []), calls=cy)))
        self.assertEqual(sorted(k for k in n if k.startswith("lst")), ["lst(xs)"])
        self.assertEqual(n["lst(xs)"]["prereqs"], ["choose:cmp(a, b)"])
        self.assertEqual(sorted(n["choose:cmp(a, b)"]["prereqs"]), ["cmp(a, b)", "cmp(a, b) by way y"])


class Refusals(unittest.TestCase):
    def test_unsolved_collected_problem_refuses(self):
        with self.assertRaises(dag.DagError) as e:
            dag.build({"sum": SUM}, dict([item("p", "sum")]), P)
        self.assertIn("no stored worked solution", e.exception.args[0][0])

    def test_unknown_family_refuses(self):
        with self.assertRaises(dag.DagError) as e:
            dag.build({}, dict([item("p", "sum", trace(("add", [])))]), P)
        self.assertIn("no statement", e.exception.args[0][0])


if __name__ == "__main__":
    unittest.main()


class OneMoreProblem(unittest.TestCase):
    """dag.build.classifier sorts a problem written later by the graph's own steps, without changing the graph."""

    def setUp(self):
        self.fams = [SUM, TOTAL]
        self.items = dict([item("p", "sum", trace(("add", []))), item("q", "sum", trace(("add", []))),
                           item("r", "total", trace(("add", [0]), ("add2", []), calls=((0, "sum", None),))),
                           item("s", "total", trace(("add", [0]), ("add2", []), calls=((0, "sum", None),)))])
        self.graph = dag.build({f["id"]: f for f in self.fams}, self.items, P, "fx")[0]
        self.C = dag.build.classifier

    def test_collected_problems_sort_onto_their_own_skills(self):
        self.assertEqual(self.C.sort(SUM, self.items["p"]["traces"])[0]["skill"], "sum(a, b)")
        r = self.C.sort(TOTAL, self.items["r"]["traces"])[0]
        self.assertEqual((r["skill"], r["uses"], r["unknown"]), ("total(a, b, c)", ["sum(a, b)"], []))

    def test_a_new_form_that_only_uses_skills_is_practice_of_them(self):
        r = self.C.sort(fam("once", "once", ["a"]), [trace(("add", []))])[0]
        self.assertEqual((r["skill"], r["uses"], r["practice"], r["unknown"]), (None, ["sum(a, b)"], True, []))

    def test_own_steps_no_skill_has_are_reported(self):
        r = self.C.sort(fam("once", "once", ["a"]), [trace(("add", []), ("halve", []))])[0]
        self.assertEqual((r["skill"], r["practice"]), (None, False))
        self.assertTrue(r["unknown"])
