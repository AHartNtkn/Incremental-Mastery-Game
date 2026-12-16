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

    def test_a_step_not_practiced_on_its_own_is_the_solution_s_own(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        s.problem("m1", "mul", [("half", ["given:x"]), ("mul", ["s0", "given:y"])])
        s.problem("m2", "mul", [("half", ["given:x"]), ("mul", ["s0", "given:y"])])
        s.answer("standalone", "half", yes=False)
        n = s.nodes()
        self.assertNotIn("half", n)
        self.assertEqual(n["mul"]["own_steps"], ["half"])

    def test_a_deciding_step_whose_result_nothing_reads_is_own(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("add", ["given:x"], {"decides": ["s1"]}), ("mul", ["given:x", "given:y"])])
        self.assertEqual(s.nodes()["mul"]["prereqs"], [])

    def test_a_skill_practiced_on_its_own_but_solved_only_as_a_step_stays_with_no_problems(self):
        s = Subject()
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("half", ["given:x"]), ("mul", ["s0"])])
        s.answer("standalone", "half", yes=True)
        n = s.nodes()
        self.assertEqual(n["half"]["problems"], 0)
        self.assertEqual(n["mul"]["prereqs"], ["half"])

    def test_unanswered_lookup_refuses(self):
        s = Subject()
        s.problem("m1", "mul", [("half", ["given:x"]), ("mul", ["s0"])])
        s.problem("m2", "mul", [("half", ["given:x"]), ("mul", ["s0"])])
        with self.assertRaises(dag.DagError):
            s.build()


class Variations(unittest.TestCase):
    def setUp(self):
        self.s = Subject()
        add_problem(self.s, "p1"); add_problem(self.s, "p2", carry=True)
        self.s.problem("c1", "carry", [("carry", ["given:x"])])
        self.s.problem("c2", "carry", [("carry", ["given:x"])])

    def test_a_variation_within_one_form_stays_in_the_skill_and_comes_before_it(self):
        self.s.labels["forms"] = {"p1": "F", "p2": "F"}
        n = self.s.nodes()
        self.assertEqual(n["add"]["problems"], 2)
        self.assertEqual(n["add"]["prereqs"], ["carry"])  # the form's hard problem carries
        self.assertEqual(n["add"]["extras"], [])

    def test_a_skill_only_some_forms_need_is_an_extra(self):
        self.s.labels["forms"] = {"p1": "F", "p2": "G"}
        n = self.s.nodes()
        self.assertEqual(n["add"]["prereqs"], [])
        self.assertEqual(n["add"]["extras"], ["carry"])
        # nothing shows whether form F's hard problem carries: step 1 is asked for one
        self.assertEqual(self.s.build()[2], [{"skill": "add", "form": "F", "uses": "carry", "example": [0, 1]}])
        # once a hard problem of form F is written, it settles F: nothing more is asked
        self.s.labels["hard_problems"] = ["p1.a"]
        self.assertEqual(self.s.build()[2], [])

    def test_a_form_whose_hard_problem_only_another_method_solves_goes_to_that_method(self):
        self.s.labels["forms"] = {"p1": "F", "p2": "G", "h1": "F", "h2": "F"}
        self.s.labels["method_of"] = {"add": "total", "sum3": "total"}
        for h in ("h1", "h2"):
            self.s.problem(h, "sum3", [("base", ["given:x"]), ("sum3", ["s0"])], ours=True)
        self.s.labels["hard_problems"] = ["h1.a"]
        for q in lookup.questions(self.s.collected, self.s.divided, self.s.labels):
            self.s.answers.setdefault(q, True)
        dag_, problems, requests = self.s.build()
        self.assertEqual(requests, [])
        self.assertEqual(problems["add"], ["p2"])
        self.assertIn("p1", problems["sum3"])

    def test_variations_no_hard_problem_covers_together_refuse(self):
        self.s.labels["exclusive_cases"] = {"add": [["carry", "borrow"]]}
        with self.assertRaises(dag.DagError):
            self.s.build()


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

    def test_a_method_of_other_skills_whose_next_skill_differs_between_problems_is_a_skill(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("base", ["given:x"]), ("mul", ["s0"])])
        s.problem("q1", "sum3", [("add", ["given:x"]), ("mul", ["s0"])])
        s.problem("q2", "sum3", [("mul", ["given:x"]), ("add", ["s0"]), ("mul", ["s1"])])
        s.labels["forms"] = {"q1": "F", "q2": "F"}
        n = s.nodes()
        self.assertEqual(n["sum3"]["prereqs"], ["add", "mul"])
        self.assertEqual(n["sum3"]["problems"], 2)

    def test_steps_listed_in_another_order_are_no_decision(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("base", ["given:x"]), ("mul", ["s0"])])
        s.problem("q1", "sum3", [("add", ["given:x"]), ("mul", ["given:y"]), ("base", ["s0", "s1"])])
        s.problem("q2", "sum3", [("mul", ["given:y"]), ("add", ["given:x"]), ("base", ["s0", "s1"])])
        s.labels["forms"] = {"q1": "F", "q2": "F"}
        self.assertNotIn("sum3", s.nodes())

    def test_a_next_skill_that_differs_only_between_forms_is_no_decision(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("base", ["given:x"]), ("mul", ["s0"])])
        s.problem("q1", "sum3", [("add", ["given:x"]), ("mul", ["s0"])])
        s.problem("q2", "sum3", [("mul", ["given:x"]), ("add", ["s0"]), ("mul", ["s1"])])
        s.labels["forms"] = {"q1": "F", "q2": "G"}
        self.assertNotIn("sum3", s.nodes())


class StepsThatRecurTogether(unittest.TestCase):
    def subject(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("base", ["given:x"]), ("mul", ["s0"])])
        s.problem("q1", "sum3", [("add", ["given:x"]), ("mul", ["s0"])])
        s.problem("q3", "sum3", [("add", ["given:x"]), ("mul", ["s0"])])
        s.problem("q2", "sum3", [("mul", ["given:x"]), ("add", ["s0"]), ("mul", ["s1"])])
        s.labels["forms"] = {"q1": "F", "q2": "F", "q3": "F"}
        return s

    def test_steps_doing_what_a_listed_skill_does_are_one_step_of_it(self):
        s = self.subject()
        for p in ("t1", "t2"):
            s.problem(p, "twice", [("add", ["given:x"]), ("mul", ["s0"]), ("twice", ["s1"])])
        self.assertEqual(s.nodes()["twice"]["prereqs"], ["sum3"])

    def test_a_group_with_a_step_giving_an_answer_of_its_own_is_not_one_step(self):
        s = self.subject()
        for p in ("t1", "t2"):
            s.problem(p, "twice", [("add", ["given:x"]), ("mul", ["s0"]), ("twice", ["s1"])])
            s.divided[f"{p}.a"]["answer"] = ["s0", "s2"]
        self.assertEqual(s.nodes()["twice"]["prereqs"], ["add", "mul"])

    def test_a_step_listed_inside_a_group_but_not_feeding_it_is_no_part_of_it(self):
        s = self.subject()
        for p in ("t1", "t2"):
            s.problem(p, "twice", [("add", ["given:x"]), ("add", ["given:y"]), ("mul", ["s0"]), ("twice", ["s2"])])
            s.divided[f"{p}.a"]["answer"] = ["s1", "s3"]
        self.assertEqual(s.nodes()["twice"]["prereqs"], ["sum3"])

    def test_the_order_steps_are_listed_in_changes_nothing(self):
        s = self.subject()
        for p in ("t1", "t2"):
            s.problem(p, "twice", [("add", ["given:x"]), ("mul", ["given:y"]), ("twice", ["s0", "s1"])])
        a = s.build()[0]
        for p in ("t1", "t2"):
            st = s.divided[f"{p}.a"]["steps"]
            st[0]["works_on"], st[1]["works_on"] = ["given:y"], ["given:x"]
            s.labels["steps"][f"{p}.a.s0"], s.labels["steps"][f"{p}.a.s1"] = "mul", "add"
        self.assertEqual(s.build()[0], a)

    def test_a_group_that_is_the_whole_method_is_not_one_step(self):
        s = self.subject()
        for p in ("t1", "t2"):
            s.problem(p, "twice", [("add", ["given:x"]), ("mul", ["s0"])])
        for p in ("u1", "u2"):
            s.problem(p, "order", [("twice", ["given:x"]), ("order", ["s0"])])
        self.assertEqual(s.nodes()["order"]["prereqs"], ["add", "mul"])


class VersionsOfAStep(unittest.TestCase):
    def test_a_step_each_form_does_by_its_own_skill_needs_the_version_with_fewest_before(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("c1", "c2"):
            s.problem(p, "carry", [("add", ["given:x"]), ("carry", ["s0"])])
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("base", ["given:x"]), ("mul", ["s0"])])
        # twice: form F adds then doubles, form G carries then doubles; carry has add before it
        s.problem("t1", "twice", [("add", ["given:x"]), ("mul", ["s0"]), ("twice", ["s1"])])
        s.problem("t2", "twice", [("carry", ["given:x"]), ("mul", ["s0"]), ("twice", ["s1"])])
        s.labels["forms"] = {"t1": "F", "t2": "G"}
        n = s.nodes()
        self.assertEqual(n["twice"]["prereqs"], ["add", "mul"])
        self.assertEqual(n["twice"]["extras"], ["carry"])


class Quirks(unittest.TestCase):
    def test_one_problem_s_skill_not_taught_in_its_own_right_is_left_out(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        s.problem("z", "quirky", [("add", ["given:x"]), ("quirky", ["s0"])])
        s.answer("own_right", "quirky", yes=False)
        self.assertNotIn("quirky", s.nodes())
        s.answer("own_right", "quirky", yes=True)
        self.assertEqual(s.nodes()["quirky"]["prereqs"], ["add"])


    def test_one_problem_s_method_of_a_question_is_kept_only_if_the_method_is_taught(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("mul", ["given:x", "given:y"])])
        s.problem("z", "quirky", [("add", ["given:x"]), ("quirky", ["s0"])])
        s.labels["method_of"] = {"mul": "times", "quirky": "times"}
        s.answer("own_right_method", "quirky", yes=False)
        self.assertNotIn("quirky", s.nodes())
        s.answer("own_right_method", "quirky", yes=True)
        self.assertIn("quirky", s.nodes())


class Edges(unittest.TestCase):
    def test_a_use_only_some_problems_need_is_an_extra_and_implied_edges_are_not_drawn(self):
        s = Subject()
        add_problem(s, "p1"); add_problem(s, "p2")
        for p in ("m1", "m2"):
            s.problem(p, "mul", [("add", ["given:x"]), ("mul", ["s0"])])
        s.problem("t1", "twice", [("add", ["given:x"]), ("mul", ["s0"]), ("sum3", ["s1"]), ("twice", ["s2"])])
        s.problem("t2", "twice", [("add", ["given:x"]), ("mul", ["s0"]), ("twice", ["s1"])])
        s.problem("u1", "sum3", [("base", ["given:x"]), ("sum3", ["s0"])])
        s.problem("u2", "sum3", [("base", ["given:x"]), ("sum3", ["s0"])])
        n = s.nodes()
        self.assertEqual(n["twice"]["prereqs"], ["mul"])  # add is implied through mul
        self.assertEqual(n["twice"]["extras"], ["sum3"])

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
