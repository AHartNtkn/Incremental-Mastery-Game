"""procedure/rules.py: a rule's verdict, and which rule a step uses."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import rules  # noqa: E402

PAIRS = {"run": lambda xs: [[a, b] for a in xs for b in xs if a < b], "same": lambda v: sorted(map(sorted, v))}
ANY_FACTOR = {"check": lambda r, n: n % r == 0}


class Verdict(unittest.TestCase):
    def test_a_result_equal_up_to_what_doesnt_matter_is_right(self):
        self.assertEqual(rules.verdict(PAIRS, {"xs": [1, 2, 3]}, [[3, 2], [1, 2], [1, 3]]), "right")
        self.assertEqual(rules.verdict(PAIRS, {"xs": [1, 2, 3]}, [[1, 2]]), "wrong")

    def test_a_rule_with_several_right_results_checks_each(self):
        self.assertEqual(rules.verdict(ANY_FACTOR, {"n": 12}, 4), "right")
        self.assertEqual(rules.verdict(ANY_FACTOR, {"n": 12}, 5), "wrong")

    def test_inputs_the_rule_doesnt_take_are_out(self):
        self.assertEqual(rules.verdict(ANY_FACTOR, {"m": 12}, 4), "out")


class RuleOf(unittest.TestCase):
    R = {"s": {"result": PAIRS, "pair": PAIRS}, "t": {"result": PAIRS, "a": PAIRS, "b": PAIRS}}
    L = {"solutions": {"p.a": "s", "q.a": "t", "r.a": "u"}, "rules": {"q.a.s2": "b"}}

    def test_a_step_of_the_skill_s_own_solution_uses_its_one_own_rule(self):
        self.assertEqual(rules.rule_of(self.R, self.L, "p.a.s1", "s"), "pair")

    def test_a_step_using_the_skill_in_another_solution_uses_its_result(self):
        self.assertEqual(rules.rule_of(self.R, self.L, "r.a.s1", "s"), "result")

    def test_several_own_rules_need_the_step_s_rule_named(self):
        self.assertIsNone(rules.rule_of(self.R, self.L, "q.a.s1", "t"))
        self.assertEqual(rules.rule_of(self.R, self.L, "q.a.s2", "t"), "b")


if __name__ == "__main__":
    unittest.main()
