"""The bounded route search (procedure/routes.py; note 158): the closure, shortcuts, the answer step, the seeds,
and what may and may not certify."""
import pathlib, sys, types, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import routes  # noqa: E402

num = lambda v: isinstance(v, int) and not isinstance(v, bool)
P = types.SimpleNamespace(
    BASE={"copy", "ans"},
    SORTS={"number": num, "numbers": lambda v: isinstance(v, list) and all(num(x) for x in v)},
    PRODUCTIONS={
        "copy": {"role": "execute", "arity": 1, "run": lambda v: v[0], "ports": [["number"]], "base": "moving a value"},
        "ans": {"role": "execute", "arity": None, "run": lambda v: v[0] if len(v) == 1 else list(v),
                "ports": [["number*"]], "base": "writing the answer", "ends": "the answer is the end state"},
        "add": {"role": "execute", "arity": 2, "run": lambda v: v[0] + v[1], "ports": [["number", "number"]],
                "in_bounds": lambda v: all(0 <= x <= 9 for x in v)},
        "inc": {"role": "execute", "arity": 1, "run": lambda v: v[0] + 1, "ports": [["number"]],
                "in_bounds": lambda v: 0 <= v[0] <= 20},
        "dbl": {"role": "execute", "arity": 1, "run": lambda v: 2 * v[0], "ports": [["number"]],
                "in_bounds": lambda v: 0 <= v[0] <= 9},
        "pick": {"role": "recognize", "arity": 1, "check": lambda v, r: r == v[0] % 2, "ports": [["number"]]},
    },
    CHECKERS={"is7": lambda g, p, r: r == 7, "pair": lambda g, p, r: r == [3, 4],
              "bysteps": lambda g, p, r, family=None, steps=None: True},
)


def problem(givens, *steps):
    return {"id": "q", "family": "F", "givens": givens, "traces": [{"method": "m", "steps": list(steps)}]}


ADD = {"id": "s1", "rule": "add", "inputs": ["given:a", "given:b"], "result": 7}
BANK = [problem({"a": 3, "b": 4}, ADD), problem({"x": 1}, {"id": "s1", "rule": "ans", "inputs": ["given:x", "given:x"], "result": [1, 1]})]


class Search(unittest.TestCase):
    def setUp(self):
        self.lib = routes.Library(P, BANK)

    def sep(self, givens, allowed, made_by, checker="is7", traced=ADD, limit=routes.LIMIT):
        return routes.separation(self.lib, P, None, problem(givens, traced), {"id": "F", "checker": checker},
                                 allowed, made_by, limit)

    def test_separated_when_the_closure_finishes_without_a_pass(self):
        r = self.sep({"a": 3, "b": 4}, {"copy", "ans", "add"}, {"add"})
        self.assertEqual(r["status"], "separated")

    def test_shortcut_through_held_steps(self):
        # 3 + 4 by counting on from 3 four times: a player without `add` passes
        r = self.sep({"a": 3, "b": 4}, {"copy", "ans", "add", "inc"}, {"add"})
        self.assertEqual(r["status"], "shortcut")
        self.assertEqual(r["route"][-1]["result"], 7)
        self.assertFalse(routes.stored(r["route"], problem({"a": 3, "b": 4}, ADD)))

    def _zero(self, others):
        q = problem({"a": 7, "b": 0}, ADD)
        P2 = types.SimpleNamespace(**{**vars(P), "CHECKERS": {**P.CHECKERS, "sum": lambda g, p, r: r == g["a"] + g["b"]}})
        return routes.separation(routes.Library(P2, BANK), P2, None, q, {"id": "F", "checker": "sum"},
                                 {"copy", "ans", "add"}, {"add"}, others=others)

    def test_moves_that_pass_every_instance_are_the_skill_repeated(self):
        # n + 0: copying n passes every instance; repeating that move on new values is exactly what the skill is
        # (P, "It must take the skill to pass"; note 158 §3), so it does not count
        r = self._zero([{"a": k, "b": 0} for k in range(1, 12)])
        self.assertEqual(r["status"], "separated")
        self.assertEqual(r["repeated"][0]["rule"], "copy")

    def test_moves_on_no_new_values_are_not_the_skill_repeated(self):
        # every instance is the gate's own problem: nothing shows the moves on new values
        self.assertEqual(self._zero([{"a": 7, "b": 0}] * 3)["status"], "shortcut")

    def test_moves_that_pass_some_instances_are_a_shortcut(self):
        # copying a is right where b is 0 (half the instances): a wrong method past the guess bound
        r = self._zero([{"a": k, "b": k % 2} for k in range(1, 12)])
        self.assertEqual(r["status"], "shortcut")
        self.assertNotIn("repeated", r)

    def test_copying_a_value_that_is_right_by_chance_is_not(self):
        # 7 + 0 copied from a: on instances whose b is not 0 the copy fails; at 1 in 12 it is within the guess bound
        q = problem({"a": 7, "b": 0}, ADD)
        P2 = types.SimpleNamespace(**{**vars(P), "CHECKERS": {**P.CHECKERS, "sum": lambda g, p, r: r == g["a"] + g["b"]}})
        r = routes.separation(routes.Library(P2, BANK), P2, None, q, {"id": "F", "checker": "sum"},
                              {"copy", "ans", "add"}, {"add"}, others=[{"a": k, "b": 1} for k in range(1, 12)])
        self.assertEqual(r["status"], "separated")

    def test_answer_written_from_the_page_passes_the_gate_as_posed(self):
        # with no other instance, the answer written straight from the givens passes the gate as posed
        two = {"id": "s1", "rule": "ans", "inputs": ["given:a", "given:b"], "result": [3, 4]}
        r = self.sep({"a": 3, "b": 4}, {"copy", "ans", "add"}, {"add"}, checker="pair", traced=two)
        self.assertEqual(r["status"], "shortcut")

    def test_answer_step_with_a_derived_part_is_a_route(self):
        # one box derived (2 + 2 = 4 needs `dbl` or `add`), the other copied: the parts written together derive it
        two = {"id": "s1", "rule": "ans", "inputs": ["given:a", "given:b"], "result": [3, 4]}
        r = self.sep({"a": 3, "b": 2}, {"copy", "ans", "dbl"}, {"add"}, checker="pair", traced=two)
        self.assertEqual(r["status"], "shortcut")
        self.assertEqual(r["route"][-1]["rule"], "ans")

    def test_a_coincidence_of_one_problem_is_not_a_shortcut(self):
        # on 3 + 4, double 3 then one more is 7; on other sums the same steps fail. Passing 1 of 12 instances is
        # within the guess bound (1 in 10); passing 1 of 2 is not
        P2 = types.SimpleNamespace(**{**vars(P), "CHECKERS": {**P.CHECKERS, "sum": lambda g, p, r: r == g["a"] + g["b"]}})
        lib = routes.Library(P2, BANK)
        many = [{"a": 2, "b": k} for k in range(5, 9)] + [{"a": 1, "b": k} for k in range(5, 9)] + [{"a": 4, "b": k} for k in range(1, 4)]
        r = routes.separation(lib, P2, None, problem({"a": 3, "b": 4}, ADD), {"id": "F", "checker": "sum"},
                              {"copy", "ans", "dbl", "inc"}, {"add"}, others=many)
        self.assertNotEqual(r["status"], "shortcut")
        r = routes.separation(lib, P2, None, problem({"a": 3, "b": 4}, ADD), {"id": "F", "checker": "sum"},
                              {"copy", "ans", "dbl", "inc"}, {"add"}, others=[{"a": 2, "b": 5}])
        self.assertEqual(r["status"], "shortcut")

    def test_a_route_on_every_instance_is_a_shortcut(self):
        # where the two addends are always equal, a + a by doubling passes every instance without `add`
        P2 = types.SimpleNamespace(**{**vars(P), "PRODUCTIONS": {**P.PRODUCTIONS, "twice": {
            "role": "execute", "arity": 2, "run": lambda v: v[0] * 2, "ports": [["number", "number"]],
            "in_bounds": lambda v: v[0] == v[1]}}, "CHECKERS": {**P.CHECKERS, "sum": lambda g, p, r: r == g["a"] + g["b"]}})
        lib = routes.Library(P2, BANK)
        q = problem({"a": 3, "b": 3}, {"id": "s1", "rule": "add", "inputs": ["given:a", "given:b"], "result": 6})
        r = routes.separation(lib, P2, None, q, {"id": "F", "checker": "sum"}, {"copy", "ans", "twice"}, {"add"},
                              others=[{"a": 2, "b": 2}, {"a": 4, "b": 4}])
        self.assertEqual(r["status"], "shortcut")
        self.assertEqual(r["route"][-1]["rule"], "twice")

    def test_one_answer_on_every_instance_is_a_shortcut(self):
        # every instance's answer is 7: a route making 7 passes all of them (an answer sheet does too, note 136)
        r = routes.separation(self.lib, P, None, problem({"a": 3, "b": 4}, ADD), {"id": "F", "checker": "is7"},
                              {"copy", "ans", "inc"}, {"add"}, others=[{"a": 2, "b": 5}, {"a": 6, "b": 1}])
        self.assertEqual(r["status"], "shortcut")

    def test_a_chosen_result_is_replayed_as_the_same_choice(self):
        # a step that accepts any of several results (a number to try) chooses one; replayed, it chooses the same
        # place among its results, so writing 7 by it passes only where 7 is the answer
        P2 = types.SimpleNamespace(**{**vars(P), "PRODUCTIONS": {**P.PRODUCTIONS, "try": {
            "role": "recognize", "arity": 1, "check": lambda v, r: 2 <= r <= 9, "options": lambda v: list(range(2, 10)),
            "ports": [["number"]]}}, "CHECKERS": {**P.CHECKERS, "sum": lambda g, p, r: r == g["a"] + g["b"]}})
        many = [{"a": 1, "b": k} for k in range(1, 6)] + [{"a": 2, "b": k} for k in range(6, 9)] + [{"a": 9, "b": 0}] * 3
        r = routes.separation(routes.Library(P2, BANK), P2, None, problem({"a": 3, "b": 4}, ADD),
                              {"id": "F", "checker": "sum"}, {"copy", "ans", "try"}, {"add"}, others=many)
        self.assertNotEqual(r["status"], "shortcut")

    def test_an_act_is_typed_by_the_subjects_canonical(self):
        # `inc` on 6 is typed `add` here (a law the subject declares): it makes the unit, so it is not a route
        P2 = types.SimpleNamespace(**{**vars(P), "canonical": lambda rule, v: "add" if rule == "inc" and v == [6] else rule})
        r = routes.separation(routes.Library(P2, BANK), P2, None, problem({"a": 6, "b": 1}, ADD),
                              {"id": "F", "checker": "is7"}, {"copy", "ans", "inc"}, {"add"})
        self.assertEqual(r["status"], "separated")

    def test_limit_stops_without_certifying(self):
        r = self.sep({"a": 1, "b": 1}, {"copy", "ans", "inc"}, {"add"}, limit=3)
        self.assertEqual(r["status"], "stopped")

    def test_checker_reading_the_steps_is_not_searched(self):
        r = self.sep({"a": 3, "b": 4}, {"copy", "ans", "add"}, {"add"}, checker="bysteps")
        self.assertEqual(r["status"], "unsearched")

    def test_unlisted_results_do_not_certify(self):
        # `pick` checks a result it does not compute and lists none: only its stored results are tried
        r = self.sep({"a": 3, "b": 4}, {"copy", "ans", "add", "pick"}, {"add"})
        self.assertEqual(r["status"], "unsearched")

    def test_scoped_traces_do_not_certify(self):
        bank = BANK + [problem({"x": 1}, {"id": "s1", "rule": "suppose", "kind": "suppose", "inputs": [], "expansion": []})]
        r = routes.separation(routes.Library(P, bank), P, None, problem({"a": 3, "b": 4}, ADD),
                              {"id": "F", "checker": "is7"}, {"copy", "ans", "add"}, {"add"})
        self.assertEqual(r["status"], "unsearched")

    def test_free_productions_in_the_hook_do_not_certify(self):
        hook = types.SimpleNamespace(FREE={"inc"})
        lib = routes.Library(P, BANK, hook)
        r = routes.separation(lib, P, hook, problem({"a": 3, "b": 4}, ADD), {"id": "F", "checker": "is7"},
                              {"copy", "ans", "add", "dbl"}, {"add"})
        self.assertEqual(r["status"], "separated")         # inc not in the mask: certifies
        hook.FREE = {"dbl"}
        r = routes.separation(lib, P, hook, problem({"a": 3, "b": 4}, ADD), {"id": "F", "checker": "is7"},
                              {"copy", "ans", "add", "dbl"}, {"add"})
        self.assertEqual(r["status"], "unsearched")

    def test_cells_are_read_once(self):
        cl = routes.Closure(self.lib, {"g": [[1, 2], 3]}, {"copy"})
        self.assertIn(routes._key([1, 2]), cl.keys)
        self.assertNotIn(routes._key(1), cl.keys)        # a cell of a cell is not on the page

    def test_unit_steps(self):
        split = {"atoms": {"add": {"steps": ["add"]}}}
        self.assertEqual(routes.unit_steps("add", split, []), {"add"})
        self.assertEqual(routes.unit_steps("pick:any:I.4", split, []), {"I.4"})
        st = [{"id": "s1", "rule": "copy", "inputs": [], "result": 1, "aux": [{"op": "add"}]}]
        self.assertEqual(routes.unit_steps("aux:add", split, st), {"add"})


if __name__ == "__main__":
    unittest.main()
