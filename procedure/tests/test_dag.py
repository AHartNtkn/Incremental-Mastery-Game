"""Steps 3 and 4 on divided, labelled solutions (procedure/dag.py), one rule under P step 3 per test.

A toy subject: adding single digits is base; column addition (`add`), carrying (`carry`), borrowing (`borrow`), multiplying (`mul`).
Each problem has one solution "a" unless a test says otherwise."""
import json
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import dag  # noqa: E402
import lookup  # noqa: E402
import solutions  # noqa: E402

SKILLS = {s: {"takes": f"what {s} takes", "produces": f"what {s} makes"}
          for s in ("add", "carry", "borrow", "mul", "twice", "order", "sum3", "half", "quirky")}


class Subject:
    def __init__(self):
        self.collected, self.divided = {}, {}
        self.labels = {"skills": SKILLS, "solutions": {}, "steps": {}}
        self.answers = {}

    def problem(self, pid, skill, steps, sol="a", ours=False, gives=("x", "y")):
        """steps: [(label, works_on, extra)] in order; the last step is the answer."""
        p = self.collected.setdefault(pid, {"id": pid, "gives": {g: 1 for g in gives}, "asks": "?", "solutions": []})
        p["solutions"].append({"id": sol, "ours": ours, "text": "..."})
        recs = []
        for i, (lab, on, *extra) in enumerate(steps):
            recs.append({"id": f"s{i}", "works_on": list(on), "produces": i, **(extra[0] if extra else {})})
            self.labels["steps"][f"{pid}.{sol}.s{i}"] = lab
        self.divided[f"{pid}.{sol}"] = {"problem": pid, "solution": sol, "steps": recs, "answer": [f"s{len(steps) - 1}"]}
        self.labels["solutions"][f"{pid}.{sol}"] = skill

    def answer(self, kind, *parts, yes=True):
        self.answers[lookup.qid(kind, *parts)] = yes

    def build(self):
        return dag.build(self.collected, self.divided, self.labels, self.answers, [])

    def nodes(self):
        return {n["id"]: n for n in self.build()[0]["nodes"]}


def add_problem(s, pid, carry=False):
    steps = [("base", ["given:x", "given:y"])]
    if carry:
        steps.append(("carry", ["s0"]))
    steps.append(("add", [f"s{len(steps) - 1}"]))
    s.problem(pid, "add", steps)


class WhichStepsAreSkills(unittest.TestCase):
    def test_a_skill_some_problem_asks_for_is_used(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        s.problem("t1", "twice", [("add", ["given:x", "given:x"]), ("twice", ["s0"])])
        s.problem("t2", "twice", [("add", ["given:x", "given:x"]), ("twice", ["s0"])])
        self.assertEqual(s.nodes()["twice"]["prereqs"], ["add"])

    def test_a_step_no_source_asks_for_is_the_solution_s_own(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        s.problem("m1", "mul", [("half", ["given:x"]), ("mul", ["s0", "given:y"])])
        s.problem("m2", "mul", [("half", ["given:x"]), ("mul", ["s0", "given:y"])])
        s.answer("asked", "half", yes=False)
        n = s.nodes()
        self.assertNotIn("half", n)
        self.assertEqual(n["mul"]["own_steps"], ["half"])

    def test_a_deciding_step_whose_result_nothing_reads_is_own(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("add", ["given:x"], {"decides": ["s1"]}), ("mul", ["given:x", "given:y"])])
        self.assertEqual(s.nodes()["mul"]["prereqs"], [])

    def test_a_skill_sources_ask_for_but_solve_only_as_a_step_stays_with_no_problems(self):
        s = Subject()
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("half", ["given:x"]), ("mul", ["s0"])])
        s.answer("asked", "half", yes=True)
        n = s.nodes()
        self.assertEqual(n["half"]["problems"], 0)
        self.assertEqual(n["mul"]["prereqs"], ["half"])

    def test_unanswered_lookup_refuses(self):
        s = Subject()
        s.problem("m1", "mul", [("half", ["given:x"]), ("mul", ["s0"])])
        s.problem("m2", "mul", [("half", ["given:x"]), ("mul", ["s0"])])
        with self.assertRaises(dag.DagError):
            s.build()


class Cases(unittest.TestCase):
    def setUp(self):
        self.s = Subject()
        add_problem(self.s, "p1"); add_problem(self.s, "p2", carry=True)
        self.s.problem("c1", "carry", [("carry", ["given:x"])])
        self.s.problem("c2", "carry", [("carry", ["given:x"])])
        self.s.labels["method_case_steps"] = {"add": ["carry"]}

    def test_a_case_not_taught_separately_stays_in_the_skill(self):
        self.s.answer("case", "add", "carry", yes=False)
        n = self.s.nodes()
        self.assertEqual(n["add"]["problems"], 2)
        self.assertEqual(n["add"]["case_uses"], ["carry"])
        self.assertEqual(n["add"]["prereqs"], ["carry"])  # its problems must include the carrying case

    def test_a_case_taught_separately_is_its_own_skill(self):
        self.s.answer("case", "add", "carry", yes=True)
        n = self.s.nodes()
        self.assertEqual(n["add"]["problems"], 1)
        self.assertEqual(n["add+carry"]["prereqs"], ["add", "carry"])

    def test_a_solution_needing_two_taught_cases_is_a_problem_of_each(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2", carry=True)
        s.problem("p3", "add", [("carry", ["given:x"]), ("borrow", ["given:y"]), ("add", ["s0", "s1"])])
        for p in ("c1", "c2"):
            s.problem(p, "carry", [("carry", ["given:x"])])
        for p in ("b1", "b2"):
            s.problem(p, "borrow", [("borrow", ["given:x"])])
        s.labels["method_case_steps"] = {"add": ["borrow", "carry"]}
        s.answer("case", "add", "carry", yes=True)
        s.answer("case", "add", "borrow", yes=True)
        n = s.nodes()
        self.assertEqual(n["add"]["problems"], 1)
        self.assertEqual(n["add+carry"]["problems"], 2)
        self.assertEqual(n["add+borrow"]["problems"], 1)

    def test_a_skill_whose_solutions_all_need_a_taught_case_stays_with_no_problems(self):
        s = Subject()
        add_problem(s, "p1", carry=True); add_problem(s, "p2", carry=True)
        for p in ("c1", "c2"):
            s.problem(p, "carry", [("carry", ["given:x"])])
        s.labels["method_case_steps"] = {"add": ["carry"]}
        s.answer("case", "add", "carry", yes=True)
        n = s.nodes()
        self.assertEqual(n["add"]["problems"], 0)
        self.assertEqual(n["add+carry"]["prereqs"], ["add", "carry"])


class MethodsAndQuestions(unittest.TestCase):
    def test_answer_fixed_by_one_skill_s_results_belongs_to_it(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        s.problem("o1", "order", [("add", ["given:x"]), ("add", ["given:y"])], )
        s.divided["o1.a"]["answer"] = ["s0", "s1"]
        s.problem("o2", "order", [("add", ["given:x"]), ("add", ["given:y"])])
        s.divided["o2.a"]["answer"] = ["s0", "s1"]
        n = s.nodes()
        self.assertNotIn("order", n)
        self.assertEqual(n["add"]["problems"], 4)

    def test_choosing_is_a_skill_only_where_some_problem_of_the_form_takes_one_method(self):
        s = Subject()
        for p in ("a1", "a2"):
            s.problem(p, "add", [("base", ["given:x"]), ("add", ["s0"])])
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("base", ["given:x"]), ("mul", ["s0"])])
        s.problem("both", "add", [("base", ["given:x"]), ("add", ["s0"])])
        s.problem("both", "mul", [("base", ["given:x"]), ("mul", ["s0"])], sol="b")
        s.labels["forms"] = {"both": "F", "a1": "F"}
        s.labels["solvable"] = {"a1": ["add"]}
        self.assertEqual(s.nodes()["choose:F"]["prereqs"], ["add", "mul"])
        s.labels["solvable"] = {"a1": ["add", "mul"]}
        self.assertNotIn("choose:F", s.nodes())


class Base(unittest.TestCase):
    def test_a_problem_solved_in_the_base_is_no_skill_and_its_use_needs_nothing(self):
        s = Subject()
        s.labels["skills"] = {**SKILLS, "base:fact": {"takes": "two digits", "produces": "their product"}}
        s.problem("f1", "base:fact", [("base:fact", ["given:x", "given:y"])])
        for p in ("t1", "t2"):
            s.problem(p, "twice", [("base:fact", ["given:x"]), ("twice", ["s0"])])
        g = dag.build(s.collected, s.divided, s.labels, s.answers, [{"id": "fact"}])[0]
        n = {x["id"]: x for x in g["nodes"]}
        self.assertNotIn("base:fact", n)
        self.assertEqual(n["twice"]["prereqs"], [])


class Combinations(unittest.TestCase):
    def test_a_method_with_no_step_of_its_own_is_practice(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("base", ["given:x"]), ("mul", ["s0"])])
        for p in ("q1", "q2"):
            s.problem(p, "sum3", [("add", ["given:x"]), ("mul", ["s0"])])
        n = s.nodes()
        self.assertNotIn("sum3", n)
        # a step using the combination uses what all its solutions use
        s.problem("t1", "twice", [("sum3", ["given:x"]), ("twice", ["s0"])])
        s.problem("t2", "twice", [("sum3", ["given:x"]), ("twice", ["s0"])])
        self.assertEqual(s.nodes()["twice"]["prereqs"], ["add", "mul"])


class Quirks(unittest.TestCase):
    def test_one_problem_s_skill_not_taught_in_its_own_right_is_left_out(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        s.problem("z", "quirky", [("add", ["given:x"]), ("quirky", ["s0"])])
        s.answer("own_right", "quirky", yes=False)
        self.assertNotIn("quirky", s.nodes())
        s.answer("own_right", "quirky", yes=True)
        self.assertEqual(s.nodes()["quirky"]["prereqs"], ["add"])


class Edges(unittest.TestCase):
    def test_a_use_some_cases_need_is_an_edge_and_implied_edges_are_not_drawn(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("add", ["given:x"]), ("mul", ["s0"])])
        s.problem("t1", "twice", [("add", ["given:x"]), ("mul", ["s0"]), ("twice", ["s1"])])
        s.problem("t2", "twice", [("mul", ["given:x"]), ("twice", ["s0"])])
        n = s.nodes()
        self.assertEqual(n["twice"]["prereqs"], ["mul"])
        self.assertEqual(n["twice"]["case_uses"], ["add"])

    def test_a_problem_needs_only_what_every_one_of_its_solutions_uses(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("mul", ["given:x", "given:y"])])
        s.problem("t1", "twice", [("add", ["given:x", "given:x"]), ("twice", ["s0"])], sol="a")
        s.problem("t1", "twice", [("mul", ["given:x"]), ("twice", ["s0"])], sol="b")
        s.problem("t2", "twice", [("twice", ["given:x"])])
        self.assertEqual(s.nodes()["twice"]["prereqs"], [])


class SeveralMethods(unittest.TestCase):
    def test_a_use_of_a_result_several_methods_produce_needs_the_method_with_fewest_before_it(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):  # mul by its own method
            s.problem(p, "mul", [("mul", ["given:x", "given:y"])])
        for p in ("h1", "h2"):  # mul by repeated adding: same question, more before it
            s.problem(p, "sum3", [("add", ["given:x", "given:y"]), ("sum3", ["s0"])])
        s.labels["method_of"] = {"mul": "times", "sum3": "times"}
        s.problem("t1", "twice", [("times", ["given:x"]), ("twice", ["s0"])])
        s.problem("t2", "twice", [("times", ["given:x"]), ("twice", ["s0"])])
        self.assertEqual(s.nodes()["twice"]["prereqs"], ["mul"])

    def test_a_method_that_could_only_come_after_the_skill_using_it_is_never_picked(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):  # mul plainly
            s.problem(p, "mul", [("mul", ["given:x", "given:y"])])
        for p in ("h1", "h2"):  # mul through twice, which itself uses times
            s.problem(p, "sum3", [("twice", ["given:x"]), ("sum3", ["s0"])])
        s.labels["method_of"] = {"mul": "times", "sum3": "times"}
        for p in ("t1", "t2"):
            s.problem(p, "twice", [("times", ["given:x"]), ("twice", ["s0"])])
        n = s.nodes()
        self.assertEqual(n["twice"]["prereqs"], ["mul"])
        self.assertEqual(n["sum3"]["prereqs"], ["twice"])

    def test_a_step_naming_one_of_several_methods_is_refused(self):
        s = Subject()
        add_problem(s, "p1")
        s.problem("m1", "mul", [("mul", ["given:x", "given:y"])])
        s.problem("h1", "sum3", [("sum3", ["given:x"])])
        s.labels["method_of"] = {"mul": "times", "sum3": "times"}
        s.problem("t1", "twice", [("sum3", ["given:x"]), ("twice", ["s0"])])
        self.assertTrue(any("one of the methods of times" in f
                            for f in solutions.check_labels(s.labels, s.collected, s.divided)))


class Format(unittest.TestCase):
    def test_reader_refuses_unused_results_and_unknown_inputs(self):
        s = Subject()
        add_problem(s, "p1")
        s.divided["p1.a"]["steps"].append({"id": "s9", "works_on": ["given:nope"], "produces": 0})
        faults = solutions.check_divided(s.divided["p1.a"], s.collected)
        self.assertTrue(any("doesn't give" in f for f in faults))
        self.assertTrue(any("used by nothing" in f for f in faults))

    def test_files_round_trip(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        with tempfile.TemporaryDirectory() as d:
            proc = pathlib.Path(d) / "procedure"
            (proc / "domain/collect").mkdir(parents=True)
            (proc / "divided").mkdir()
            (proc / "domain/collect/collected.json").write_text(json.dumps(list(s.collected.values())))
            for k, v in s.divided.items():
                (proc / "divided" / f"{k}.json").write_text(json.dumps(v))
            (proc / "labels.json").write_text(json.dumps(s.labels))
            c, dv, lab = solutions.read(d)
            self.assertEqual(len(dv), 2)
            ans = lookup.answers(proc, lookup.questions(c, dv, lab))
            self.assertEqual(dag.build(c, dv, lab, ans, [])[0]["nodes"][0]["id"], "add")

    def test_lookup_answers_must_be_yes_or_no(self):
        with tempfile.TemporaryDirectory() as d:
            proc = pathlib.Path(d)
            (proc / "lookup").mkdir()
            (proc / "lookup/answers.json").write_text(json.dumps({"asked:x": "it's in chapter 3"}))
            with self.assertRaises(solutions.FormatError):
                lookup.answers(proc, {"asked:x": {}})


if __name__ == "__main__":
    unittest.main()
