"""A problem's own prerequisites (procedure/prereqs.py). Run: python3 -m unittest discover procedure/tests"""
import pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import prereqs as PR  # noqa: E402

# a to e are steps (each a skill's own unit); x is the base. B contains A; D contains C; E contains B
NODES = {
    "A": {"id": "A", "newUnit": "a", "prereqs": [], "components": ["a"], "composite": False},
    "B": {"id": "B", "newUnit": "b", "prereqs": ["A"], "components": ["a", "b"], "composite": False},
    "C": {"id": "C", "newUnit": "c", "prereqs": [], "components": ["c"], "composite": False},
    "D": {"id": "D", "newUnit": "d", "prereqs": ["C"], "components": ["c", "d"], "composite": False},
    "E": {"id": "E", "newUnit": "e", "prereqs": ["B"], "components": ["a", "b", "e"], "composite": False},
}
BASE = {"x"}


class Needs(unittest.TestCase):
    def test_none_beyond_the_skills_own(self):
        self.assertEqual(PR.needs_of(NODES, BASE, "B", {"a", "b", "x"}), ([], {"A"}))

    def test_another_skill_used_is_needed(self):
        need, inside = PR.needs_of(NODES, BASE, "B", {"b", "c"})
        self.assertEqual(need, ["C"])
        self.assertEqual(inside, {"A", "C"})

    def test_only_the_skills_no_other_needed_one_contains(self):
        need, inside = PR.needs_of(NODES, BASE, "A", {"a", "c", "d"})
        self.assertEqual(need, ["D"])
        self.assertEqual(inside, {"C", "D"})

    def test_a_skill_that_contains_this_one_is_refused(self):
        with self.assertRaisesRegex(PR.Refused, "contains this skill"):
            PR.needs_of(NODES, BASE, "B", {"b", "e"})

    def test_a_unit_no_skill_teaches_is_refused(self):
        with self.assertRaisesRegex(PR.Refused, "no skill teaches"):
            PR.needs_of(NODES, BASE, "A", {"a", "z"})


class Opening(unittest.TestCase):
    def test_a_problem_needing_nothing_opens_with_the_prerequisites(self):
        needs = [None, ["C"], [], ["C", "D"]]
        self.assertEqual(PR.least(needs), [0, 2])
        self.assertEqual(PR.floor(needs), 2)

    def test_a_choice_opens_on_each_least_set_and_counts_the_fewest(self):
        # every problem serves some other step: on C, on D, on C and D
        needs = [["C"], ["C"], ["D"], ["C", "D"], ["C"]]
        self.assertEqual(PR.least(needs), [0, 1, 2, 4])
        # a player holding only D can be posed one problem; only C, three
        self.assertEqual(PR.floor(needs), 1)


if __name__ == "__main__":
    unittest.main()
